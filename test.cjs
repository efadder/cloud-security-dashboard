const test = require("node:test");
const assert = require("node:assert/strict");
const { records, select, summary } = require("./model.js");
test("open queue", () => assert.deepEqual(summary(select(records,{status:"Open"})), [9,5,"42d"]));
test("closed queue", () => assert.deepEqual(summary(select(records,{status:"Closed"})), [3,1,"—"]));
test("empty intersection", () => assert.deepEqual(summary(select(records,{team:"IAM",service:"Storage"})), [0,0,"—"]));
