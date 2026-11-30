const test = require('node:test');
const assert = require('node:assert');
const { validateName, safeFindUser } = require('../src/secure');
test('rejects injection-style names', () => assert.strictEqual(validateName("a' OR '1'='1"), false));
test('accepts normal names', () => assert.strictEqual(validateName('alice'), true));
test('finds user', () => assert.deepStrictEqual(safeFindUser('Alice'), [{ id: 1, name: 'alice' }]));
test('unknown user empty', () => assert.deepStrictEqual(safeFindUser('zed'), []));
