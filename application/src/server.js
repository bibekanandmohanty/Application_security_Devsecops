'use strict';
const express = require('express');
const { safeFindUser, validateName } = require('./secure');
const app = express();
app.disable('x-powered-by');
app.use(express.json({ limit: '10kb' }));
app.get('/health', (_req, res) => res.json({ status: 'ok' }));
app.get('/users/:name', (req, res) => {
  if (!validateName(req.params.name)) return res.status(400).json({ error: 'invalid name' });
  res.json(safeFindUser(req.params.name));
});
// Intentionally vulnerable routes: LOCAL ONLY, explicit opt-in, loopback binding enforced.
let host = '0.0.0.0';
if (process.env.ENABLE_INSECURE_DEMO === 'true') {
  require('./insecure/vulnerable').register(app);
  host = '127.0.0.1';
  console.warn('INSECURE DEMO ENABLED - bound to 127.0.0.1 only');
}
const port = Number(process.env.PORT || 3000);
if (require.main === module) app.listen(port, host, () => console.log(`listening ${host}:${port}`));
module.exports = app;
