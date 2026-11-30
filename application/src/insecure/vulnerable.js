'use strict';
// WARNING: DELIBERATELY VULNERABLE. For local scanner demonstrations only. Never deploy.
const { exec } = require('child_process');
const fs = require('fs');
function register(app) {
  // CWE-78 OS command injection (SAST finding)
  app.get('/insecure/ping', (req, res) => {
    exec('echo ' + req.query.host, (_e, out) => res.send(out));
  });
  // CWE-22 path traversal
  app.get('/insecure/file', (req, res) => {
    res.send(fs.readFileSync('./public/' + req.query.name, 'utf8'));
  });
  // CWE-79 reflected XSS
  app.get('/insecure/hello', (req, res) => res.send('<h1>Hello ' + req.query.n + '</h1>'));
}
module.exports = { register };
