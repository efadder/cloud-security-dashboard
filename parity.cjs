const fs=require("node:fs"), vm=require("node:vm"), assert=require("node:assert/strict");
const script=fs.readFileSync("simulator.html","utf8").split("<script>")[1].split("const byId=")[0];
const ctx={};
vm.runInNewContext(script,ctx);
const results=ctx.solve(90000,100,300000,"total");
const cli=JSON.parse(fs.readFileSync("examples/result.json","utf8")).decisions;
assert.equal(results.length,cli.length);
results.forEach((r,i)=>{
  assert.equal(r.name,cli[i].subject);
  assert.equal(Math.round(r.total),cli[i].metrics.total);
  assert.ok(Math.abs(r.tail-cli[i].metrics.probability_over_limit)<0.000001);
});
assert.equal(ctx.solve(0,100,300000,"tail")[0].name,"Baseline");
assert.equal(ctx.solve(90000,0,300000,"total")[0].name,"Baseline");
console.log("Two engines agree across eight portfolios. Budget and effectiveness bounds passed.");

for (const [objective,effect,choice] of [
  ["total",100,"Access reviews"],
  ["tail",100,"Recovery drills + Quality checks"],
  ["total",50,"Baseline"],
  ["total",0,"Baseline"]
]) {
  assert.equal(ctx.solve(65000,effect,300000,objective)[0].name,choice);
}
console.log("All four sensitivity decisions match the documented experiment.");
