// In-memory DOM fixture only. No browser storage, real decisions or downloads.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../research_audit/coordinator_review/interactive.html'),'utf8');
class Element {
  constructor(){this.value='';this.textContent='';this.children=[];this.parts={};}
  set innerHTML(x){this.html=x;for(const tag of ['select','textarea','button','small'])this.parts[tag]=new Element();}
  querySelector(tag){return this.parts[tag];}
  append(x){this.children.push(x);}
  click(){this.clicked=true;}
}
const elements=Object.fromEntries(['reviewer','export','status','pairs'].map(k=>[k,new Element()]));
const store=new Map();let lastBlob;
const context={document:{getElementById:k=>elements[k],createElement:()=>new Element()},
  localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,v)},
  Blob,URL:{createObjectURL:b=>{lastBlob=b;return 'blob:UNIT_TEST_ONLY';}},Date};
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],context);
(async()=>{
  assert.equal(elements.pairs.children.length,5);
  assert.equal(store.size,0);
  elements.export.onclick();assert.equal((await lastBlob.text()).split('\r\n').length,1);
  const section=elements.pairs.children[0];section.parts.button.onclick();assert.equal(store.size,0);
  elements.reviewer.value='UNIT TEST ONLY';section.parts.select.value='uncertain';section.parts.textarea.value='UNIT TEST: comma, and "quote"';
  section.parts.button.onclick();assert.match(elements.status.textContent,/1 \/ 5/);
  elements.export.onclick();const csv=await lastBlob.text();assert.equal(csv.split('\r\n').length,2);
  assert.match(csv,/""quote""/);assert.match(csv,/UNIT TEST ONLY/);
  console.log('PASS: five pairs, empty export, required-field gate, save/export quoting. In-memory fixture only; browser playback unverified.');
})().catch(e=>{console.error(e);process.exitCode=1;});
