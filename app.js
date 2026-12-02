'use strict';
const form = document.querySelector('#opportunity-form');
const list = document.querySelector('#opportunities');
const message = document.querySelector('#message');
let editingId = null;
const labels = {id:'ID',title:'Research title',description:'Description',research_area:'Research area',faculty_name:'Faculty member',department:'Department',required_skills:'Required skills',available_positions:'Available positions',application_deadline:'Application deadline',status:'Status'};
function notify(text, error=false) { message.textContent=text; message.className=error?'error':''; message.hidden=false; }
async function api(path='', options={}) {
  const response=await fetch('/api/opportunities'+path, options);
  const data=await response.json();
  if (!response.ok) throw new Error([data.error,...Object.entries(data.details||{}).map(([k,v])=>`${labels[k]||k}: ${v}`)].join(' '));
  return data;
}
function element(tag,text,className='') { const node=document.createElement(tag); node.textContent=text; node.className=className; return node; }
function resetForm(){ editingId=null; form.reset(); document.querySelector('#form-title').textContent='New opportunity'; document.querySelector('#save').textContent='Create opportunity'; document.querySelector('#cancel').hidden=true; }
function jsonOptions(method,data){return {method,headers:{'Content-Type':'application/json'},body:JSON.stringify(data)};}
async function load(){
  const rows=await api(); list.replaceChildren(); document.querySelector('#count').textContent=rows.length;
  if(!rows.length) list.append(element('div','No research opportunities yet. Create your first opening using the form.','empty'));
  for(const row of rows){
    const card=element('article','','card');
    card.append(element('span',row.status,'badge'+(row.status==='Closed'?' closed':'')),element('h3',row.title),element('p',`${row.research_area} · ${row.department}`,'meta'),element('p',row.description.length>180?row.description.slice(0,180)+'…':row.description,'summary'),element('p',`${row.faculty_name} · ${row.available_positions} position(s) · Deadline ${row.application_deadline}`,'meta'));
    const actions=element('div','','actions');
    for(const [label,action,style] of [['View details','view','secondary'],['Edit','edit','secondary'],[row.status==='Open'?'Close opportunity':'Reopen','toggle','secondary'],['Delete','delete','danger']]){
      const button=element('button',label,style);button.type='button';
      button.addEventListener('click',async()=>{button.disabled=true;try{await act(action,row.id);}catch(error){notify(error.message,true);}finally{button.disabled=false;}}); actions.append(button);
    }
    card.append(actions);list.append(card);
  }
}
async function act(action,id){
  if(action==='delete'){
    if(!confirm('Delete this opportunity permanently?'))return;
    await api('/'+id,{method:'DELETE'});if(editingId===id)resetForm();notify('Opportunity deleted.');await load();return;
  }
  const row=await api('/'+id);
  if(action==='view'){
    const content=document.querySelector('#details-content');content.replaceChildren();const dl=document.createElement('dl');
    for(const [key,label] of Object.entries(labels))dl.append(element('dt',label),element('dd',String(row[key])));
    content.append(dl);document.querySelector('#details').showModal();return;
  }
  if(action==='edit'){
    editingId=id;for(const key of Object.keys(labels))if(key!=='id')form.elements.namedItem(key).value=row[key];
    document.querySelector('#form-title').textContent='Edit opportunity #'+id;document.querySelector('#save').textContent='Save changes';document.querySelector('#cancel').hidden=false;form.elements.title.focus();return;
  }
  delete row.id;row.status=row.status==='Open'?'Closed':'Open';await api('/'+id,jsonOptions('PUT',row));
  if(editingId===id)form.elements.status.value=row.status;
  notify('Opportunity is now '+row.status.toLowerCase()+'.');await load();
}
form.addEventListener('submit',async event=>{
  event.preventDefault();if(!form.reportValidity())return;
  const save=document.querySelector('#save');save.disabled=true;
  const data=Object.fromEntries(new FormData(form));data.available_positions=Number(data.available_positions);
  try{await api(editingId===null?'':'/'+editingId,jsonOptions(editingId===null?'POST':'PUT',data));resetForm();notify('Opportunity saved successfully.');await load();}catch(error){notify(error.message,true);}finally{save.disabled=false;}
});
document.querySelector('#cancel').addEventListener('click',resetForm);
document.querySelector('#close-details').addEventListener('click',()=>document.querySelector('#details').close());
document.querySelector('#refresh').addEventListener('click',()=>load().catch(error=>notify(error.message,true)));
load().catch(error=>{list.replaceChildren(element('div','Could not load opportunities. Check the server and database, then click Refresh.','empty'));notify(error.message,true);});
