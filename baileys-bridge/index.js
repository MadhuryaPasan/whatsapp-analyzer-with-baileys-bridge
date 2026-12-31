import makeWASocket, { DisconnectReason, useMultiFileAuthState } from 'baileys'
import qrcode from 'qrcode-terminal'
import { fileURLToPath } from 'node:url'
import { setTimeout as sleep } from 'node:timers/promises'

const sessionPath = fileURLToPath(new URL('./session/', import.meta.url))
const apiUrl = process.env.PYTHON_API_URL ?? 'http://127.0.0.1:8000/api/v1/messages/incoming'

async function start() {
  const { state, saveCreds } = await useMultiFileAuthState(sessionPath)
  const socket = makeWASocket({ auth: state })
  socket.ev.on('creds.update', saveCreds)
  socket.ev.on('connection.update', ({ connection, lastDisconnect, qr }) => {
    if (qr) qrcode.generate(qr, { small: true })
    if (connection === 'open') console.log('WhatsApp connected')
    if (connection === 'close') {
      const code = lastDisconnect?.error?.output?.statusCode
      if (code === DisconnectReason.loggedOut) {
        console.error('WhatsApp logged out. Pair the device again.')
      } else {
        console.error('WhatsApp disconnected. Reconnecting in 3 seconds.')
        setTimeout(() => start().catch(error => console.error('Reconnect failed:', error.message)), 3000)
      }
    }
  })

  socket.ev.on('messages.upsert', async ({ messages, type }) => {
    if (type !== 'notify') return
    for (const message of messages) {
      const jid = message.key.remoteJid
      const text = message.message?.conversation ?? message.message?.extendedTextMessage?.text
      if (!jid || jid === 'status@broadcast' || message.key.fromMe || !text) continue
      try {
        const response = await fetch(apiUrl, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text }),
          signal: AbortSignal.timeout(10000),
        })
        if (!response.ok) throw new Error('Python API returned HTTP ' + response.status)
        const { reply, delay_seconds } = await response.json()
        if (typeof reply === 'string' && reply.length) {
          // Let the API set the conversational pause before sending the reply.
          if (Number.isFinite(delay_seconds) && delay_seconds >= 0 && delay_seconds <= 60) {
            await sleep(delay_seconds * 1000)
          }
          await socket.sendMessage(jid, { text: reply })
        }
      } catch (error) {
        console.error('Could not process message:', error.message)
      }
    }
  })
}

start().catch(error => {
  console.error('Could not start bridge:', error.message)
  process.exitCode = 1
})
