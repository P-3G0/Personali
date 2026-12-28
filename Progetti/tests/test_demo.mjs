// Test automatici della logica JavaScript delle demo in Node.js (>=18).
// DOM minimale simulato: non è un test grafico, di browser reale o delle macro VBA originali.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
import vm from 'node:vm';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
class Element {
 constructor(id='',value=''){this.id=id;this.value=value;this.textContent='';this._html='';this.children=[];this.style={};this.hidden=false;this.disabled=false;this.open=false;this.button={disabled:false};this.options=[];this.classList={toggle(){}}}
 set innerHTML(v){this._html=v;this.options=[...v.matchAll(/<option value="([^"]*)"/g)].map(m=>m[1]);if(this.id&&this.options.length)this.value=this.options[0];else if(['a','b','review_id','check_id','fid'].includes(this.id))this.value='';}
 get innerHTML(){return this._html}
 set selectedIndex(n){this.value=this.options[n]??''}
 set className(v){this._className=v} get className(){return this._className}
 querySelector(){return this.button} querySelectorAll(){return []} replaceChildren(){this.children=[]} append(el){this.children.push(el)} showModal(){this.open=true} close(){this.open=false}
}
function demo(name,defaults){let html=readFileSync(path.join(base,name,'demo','index.html'),'utf8');let script=html.match(/<script>([\s\S]*?)<\/script>/)[1];const elements={};for(const match of html.matchAll(/id="([^"]+)"/g))elements[match[1]]=new Element(match[1],defaults[match[1]]??'');const document={getElementById:id=>elements[id]??null,createElement:()=>new Element()};const ctx=vm.createContext({document,structuredClone,console});vm.runInContext(script,ctx,{filename:name+'.js'});return {el:elements,click:id=>elements[id].onclick(),submit:id=>elements[id].onsubmit({preventDefault(){}}),set:(id,value)=>{elements[id].value=String(value)},check:code=>vm.runInContext(code,ctx)}}
{
 const d=demo('ReaGest',{filter:'',material:'Soluzione demo C',lot:'DEMO-L04',expiry:'2027-06-30',qty:'100',aq:'10',bq:'20'});assert.equal(d.el.m1.textContent,3);d.submit('newlot');assert.equal(d.el.m1.textContent,4);d.submit('newlot');assert.match(d.el.msg.textContent,/duplicato/);d.set('a','DEMO-L01');d.set('b','DEMO-L02');d.set('aq',1000);d.submit('prepForm');assert.equal(d.el.m3.textContent,0);d.set('aq',10);d.submit('prepForm');assert.equal(d.el.m3.textContent,1);assert.equal(d.check('lots[0].qty'),140);assert.equal(d.check('lots[1].qty'),230);console.log('PASS ReaGest: registrazione, duplicato, insufficienza, preparazione e disponibilità.');
}
{
 const d=demo('Gestionale_EDD',{mapping:'INT-101'});d.click('upload');assert.equal(d.el.m3.textContent,0);d.click('sync');assert.equal(d.check("records[0].state"),'In valutazione');d.set('review_id','EXT-001');d.submit('review');d.click('sync');assert.equal(d.check('records[0].state'),'Ricevuta');d.set('check_id','EXT-001');d.submit('check');d.click('upload');assert.equal(d.el.m3.textContent,1);assert.match(d.el.history.innerHTML,/richiesta archiviata/);d.set('review_id','EXT-002');d.set('mapping','');d.submit('review');d.click('pull');assert.equal(d.check('records[1].state'),'Da chiarire');d.click('upload');assert.equal(d.el.m3.textContent,1);console.log('PASS EDD: PULL/PUSH, validazione, upload e storico, risposta incerta esclusa.');
}
{
 const d=demo('Gestionale_Polveri',{lot:'LOT-DEMO-B',action:'tara',val:''});d.submit('create');assert.equal(d.el.m1.textContent,4);d.set('fid','FLT-004');d.set('action','weight');d.set('val','0.140');d.submit('record');assert.equal(d.check('filters[3].state'),'Creato');d.set('action','tara');d.set('val','0.125');d.submit('record');assert.equal(d.check('filters[3].state'),'Tarato');d.set('action','assign');d.set('val','SMP-004');d.submit('record');assert.equal(d.check('filters[3].state'),'Assegnato');d.set('action','weight');d.set('val','0.124');d.submit('record');assert.equal(d.check('filters[3].weight'),null);d.set('val','0.140');d.submit('record');assert.match(d.el.filters.innerHTML,/15\.00/);d.set('action','archive');d.submit('record');assert.equal(d.el.m3.textContent,1);console.log('PASS Polveri: sequenza di stati, rifiuto pesata errata, differenza e archiviazione.');
}
{
 const d=demo('Stampa_Barcode',{code:'DEMO-003',kind:'Controllo strumentale',desc:'Controllo demo',copies:'2'});assert.ok(d.el.bars.children.length>=30);d.submit('add');assert.equal(d.el.m1.textContent,3);d.submit('add');assert.match(d.el.msg.textContent,/già presente/);d.click('print');assert.equal(d.el.confirm.open,true);d.click('cancel');assert.equal(d.el.m1.textContent,3);assert.equal(d.el.m3.textContent,0);d.click('print');d.click('ok');assert.equal(d.el.m1.textContent,0);assert.equal(d.el.m3.textContent,5);assert.match(d.el.history.innerHTML,/Invio simulato/);console.log('PASS Barcode: anteprima, duplicato, annullamento senza modifiche e invio simulato.');
}
console.log('4/4 suite superate. Test della logica locale con DOM simulato; nessun avvio di Excel o browser grafico.');
