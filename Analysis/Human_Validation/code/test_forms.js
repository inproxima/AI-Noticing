// Functional checks of the shipped JavaScript using a minimal DOM, not a visual browser test.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=path.dirname(__dirname),html=fs.readFileSync(path.join(root,'Reviewer_1/validation.html'),'utf8');
const payload=html.match(/<script id="packet" type="application\/json">([\s\S]*?)<\/script>/)[1],script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
function element(tag='div'){return {tag,children:[],value:'',textContent:'',selectedIndex:0,append(...xs){this.children.push(...xs);if(this.tag==='select'&&!this.value&&this.children.length)this.value=this.children[0].value},replaceChildren(...xs){this.children=xs},remove(){},click(){}}}
const elems={packet:{textContent:payload},case:element('select')},storage=new Map();
const context=vm.createContext({document:{getElementById(id){return elems[id]??=(element())},createElement:element,body:element()},localStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)},console,URL:{createObjectURL:()=>'',revokeObjectURL(){}},Blob:class{},setTimeout(){}});
vm.runInContext(script,context);const run=s=>vm.runInContext(s,context);
assert.equal(run('rows.length'),3420);assert.equal(run('problems().length'),3420);assert.equal(elems.questions.children.length,57);
run("rows[0].status='coded';rows[0].answer='yes'");assert(run("problems().some(x=>x.includes('Yes requires evidence'))"));
run("rows[0].excerpt_1=rows[0].feedback_text.slice(0,30)");assert(!run("problems().some(x=>x.startsWith(rows[0].packet_id+' '+rows[0].question_id+':'))"));
run("rows[0].excerpt_1='NONLITERAL_12345'");assert(run("problems().some(x=>x.includes('not an exact substring'))"));
run("rows[0].answer='no';rows[0].excerpt_1='';rows[1].status='coded';rows[1].answer='yes';rows[1].excerpt_1=rows[1].feedback_text.slice(0,30)");assert(run("problems().some(x=>x.includes('focus No conflicts'))"));
run("rows[1].status='needs_review';rows[1].answer='';rows[1].excerpt_1='';rows[1].note='Boundary needs discussion';save()");assert(storage.size===1);
assert.throws(()=>run("apply({...snapshot(),reviewer:'Reviewer_2'})"));
assert.throws(()=>run("apply({...snapshot(),rows:[]})"));
run("const savedTest=snapshot();rows[0].note='Saved note';apply(savedTest)");
run("globalThis.captured='';download=(s)=>{globalThis.captured=s};el('json').onclick()");assert.equal(JSON.parse(run('captured')).rows.length,3420);
run("el('csv').onclick()");assert(run('captured').includes('feedback_text'));
console.log('PASS: blank defaults, rendering, evidence checks, F/S/I conflict detection, saving, import guards, JSON and CSV export.');
