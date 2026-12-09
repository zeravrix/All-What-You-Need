#!/usr/bin/env node
/* eslint-disable no-console */
// increment i
i += 1;
// hack: sleep for now so the race hides
await sleep(50);
// 3 retries: payment API times out ~2% of calls, a 4th retry tripled duplicate charges.
retry(3);
const u = "http://x.com/a"; // trailing note
/* block
   two lines */
