import React, {useEffect, useState} from 'react';
import {createRoot} from 'react-dom/client';
import axios from 'axios';
import {Brain, Send, BarChart3, Upload} from 'lucide-react';
import './style.css';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App(){
  const [form,setForm]=useState({customer:'Tanuja',subject:'Cannot login',message:'I cannot login after password reset. It is urgent because I am blocked.'});
  const [tickets,setTickets]=useState([]); const [metrics,setMetrics]=useState({total:0,high_priority:0,negative:0,categories:{}});
  const load=async()=>{setTickets((await axios.get(`${API}/api/tickets`)).data);setMetrics((await axios.get(`${API}/api/metrics`)).data)};
  useEffect(()=>{load()},[]);
  const submit=async(e)=>{e.preventDefault(); await axios.post(`${API}/api/tickets`,form); setForm({...form,subject:'',message:''}); load();};
  const upload=async(e)=>{const fd=new FormData(); fd.append('file', e.target.files[0]); await axios.post(`${API}/api/upload-csv`, fd); load();};
  return <main>
    <section className="hero"><div><h1><Brain/> AI Support Ticket Intelligence</h1><p>Classifies tickets, detects sentiment, assigns priority, summarizes issues and generates a reply.</p></div></section>
    <section className="grid cards"><Card title="Total" value={metrics.total}/><Card title="High Priority" value={metrics.high_priority}/><Card title="Negative" value={metrics.negative}/><Card title="Categories" value={Object.keys(metrics.categories).length}/></section>
    <section className="grid">
      <form className="panel" onSubmit={submit}><h2><Send/> Create Ticket</h2><input placeholder="Customer" value={form.customer} onChange={e=>setForm({...form,customer:e.target.value})}/><input placeholder="Subject" value={form.subject} onChange={e=>setForm({...form,subject:e.target.value})}/><textarea placeholder="Message" value={form.message} onChange={e=>setForm({...form,message:e.target.value})}/><button>Analyze Ticket</button><label className="upload"><Upload/> Bulk upload CSV <input type="file" accept=".csv" onChange={upload}/></label></form>
      <div className="panel"><h2><BarChart3/> Category Analytics</h2>{Object.entries(metrics.categories).map(([k,v])=><p className="bar" key={k}><span>{k}</span><b style={{width:`${Math.max(8,v*30)}px`}}>{v}</b></p>)}</div>
    </section>
    <section className="panel"><h2>Analyzed Tickets</h2>{tickets.map(t=><article className="ticket" key={t.id}><div><h3>{t.subject}</h3><p>{t.summary}</p><small>{t.customer} • Confidence {Math.round(t.confidence*100)}%</small></div><div className="tags"><span>{t.category}</span><span>{t.sentiment}</span><span className={t.priority==='High'?'high':''}>{t.priority}</span></div><blockquote>{t.suggested_reply}</blockquote></article>)}</section>
  </main>
}
function Card({title,value}){return <div className="card"><p>{title}</p><h2>{value}</h2></div>}
createRoot(document.getElementById('root')).render(<App/>);
