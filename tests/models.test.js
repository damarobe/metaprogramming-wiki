const fs=require('fs'),vm=require('vm'),assert=require('assert');
let code=fs.readFileSync(require('path').join(__dirname,'../docs/assets/js/course.js'),'utf8');
code=code.replace("document.querySelectorAll('.lab')","globalThis.models = models; document.querySelectorAll('.lab')");
let ctx={document:{querySelectorAll:()=>[]}};vm.createContext(ctx);vm.runInContext(code,ctx);
const m=ctx.models;
assert.strictEqual(Object.keys(m).length,11);
for(const [k,v] of Object.entries(m)){const defaults=Object.fromEntries(v.fields.map(x=>[x[0],x[3]]));assert(v.run(defaults).length>0,k)}
assert(m.horner.run({coeff:'2,3,4',x:5}).at(-1).includes('69'));
assert(m.fold.run({values:'1,2,3'}).at(-1).includes('6'));
assert(m.features.run({plan:'basic',audit:'on',offline:'off'}).at(-1)==='INVALID configuration');
assert(m.features.run({plan:'premium',audit:'on',offline:'off'}).at(-1)==='VALID configuration');
assert(m.cache.run({inputs:'2,2,3',capacity:2}).at(-1)==='Hits: 1; misses: 2');
assert(m.variance.run({t:'List<? extends Number>',op:'Insert Integer'}).at(-1).startsWith('Rejected'));
console.log('11 lab model defaults and 6 targeted assertions passed.');
