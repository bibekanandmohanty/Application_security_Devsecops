'use strict';
const USERS = [{ id: 1, name: 'alice' }, { id: 2, name: 'bob' }];
const validateName = (n) => typeof n === 'string' && /^[a-z0-9_-]{1,32}$/i.test(n);
// Secure alternative: no string-built queries, input validated, lookup by equality.
const safeFindUser = (name) => USERS.filter((u) => u.name === name.toLowerCase());
module.exports = { validateName, safeFindUser };
