
# Página web do ARA 150 — escuro laranja queimado, vidro, neon laranja.
PAGE = r"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 150 · Corpo em Movimento</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#f7ece4;
background:radial-gradient(900px 500px at 85% -10%,#5a2405 0,transparent 60%),
radial-gradient(700px 500px at -10% 110%,#3a1503 0,transparent 55%),#0d0704}
header{display:flex;justify-content:space-between;align-items:center;padding:20px 28px;flex-wrap:wrap;gap:12px}
.logo{font-weight:800;font-size:22px}.logo b{color:#ff7a1a}
nav{display:flex;gap:8px;flex-wrap:wrap}nav a{color:#f7ece4;text-decoration:none;padding:8px 16px;
border:1px solid #ffffff2a;border-radius:999px;background:#ffffff10;backdrop-filter:blur(8px)}
nav a.on{background:#ff7a1a;color:#1a0d02;font-weight:700;border-color:#ff7a1a}
main{max-width:1180px;margin:0 auto;padding:8px 24px 40px}
.alerta{border:1px solid #ff7a1a66;background:#ff7a1a14;border-radius:16px;padding:12px 18px;margin:8px 0 18px}
.grid{display:grid;grid-template-columns:1.25fr 1fr;gap:20px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:#ffffff0d;border:1px solid #ffffff1f;border-radius:26px;padding:24px;
backdrop-filter:blur(14px);box-shadow:0 18px 50px #00000066}
h1{font-size:clamp(30px,4.5vw,52px);margin:0 0 8px;line-height:1.05}h1 span{color:#ff8c3a}
.sub{color:#d8bda9}.big{font-size:84px;font-weight:800;line-height:1;color:#fff}
.big small{font-size:20px;color:#ffb37a}
.hero{display:flex;gap:18px;align-items:center}.hero svg{flex:0 0 180px}
.ring{transform:rotate(-90deg)}.ring circle{fill:none;stroke-width:10}
.ring .bg{stroke:#ffffff1c}.ring .fg{stroke:#ff7a1a;stroke-linecap:round;filter:drop-shadow(0 0 8px #ff7a1a)}
button{background:#ff7a1a;color:#1a0d02;border:0;border-radius:999px;padding:12px 24px;
font-weight:800;cursor:pointer;font-size:16px}button.ghost{background:#ffffff14;color:#f7ece4;border:1px solid #ffffff2a}
select,input{background:#1c1008;color:#f7ece4;border:1px solid #ffffff2a;border-radius:12px;padding:10px}
label{display:block;margin:12px 0 6px;color:#d8bda9;font-size:14px}
.passo{display:flex;justify-content:space-between;gap:12px;padding:12px 14px;border-radius:16px;margin:8px 0;background:#ffffff08}
.passo.ativo{outline:2px solid #ff7a1a;background:#ff7a1a1c}.passo small{color:#d8bda9;display:block}
.pill{display:inline-block;padding:3px 12px;border-radius:999px;background:#ff7a1a26;color:#ffb37a;font-size:13px}
</style></head><body>
<header><div class="logo">ARA <b>150</b> · Corpo em Movimento</div>
<nav><a class="on" href="#rotina">Rotina guiada</a><a href="#postura">Postura</a><a href="#api">API</a></nav></header>
<main>
<div class="alerta"><strong>Pare se doer.</strong> Conteúdo educacional para iniciantes — não substitui
orientação de profissional de saúde ou educação física.</div>
<section class="grid" id="rotina">
<div class="card">
<h1>Mexa-se <span>12 minutos</span>, sem sair do lugar.</h1>
<p class="sub">Postura, mobilidade e exercícios leves para iniciantes, montados na hora
para o seu objetivo — tudo local, sem conta e sem nuvem.</p>
<div class="hero">
<svg viewBox="0 0 200 240" aria-label="Figura se alongando">
<circle cx="100" cy="120" r="96" fill="none" stroke="#ff7a1a33" stroke-width="2"/>
<circle cx="100" cy="120" r="72" fill="none" stroke="#ff7a1a1f" stroke-width="2"/>
<g stroke="#ffb37a" stroke-width="9" stroke-linecap="round" fill="none">
<path d="M100 62 L96 122"/><path d="M99 78 L58 34"/><path d="M99 78 L146 52"/>
<path d="M96 122 L70 196"/><path d="M96 122 L132 188"/></g>
<circle cx="102" cy="46" r="15" fill="#ff7a1a"/>
<path d="M40 214 H168" stroke="#ff7a1a" stroke-width="4" stroke-linecap="round"/></svg>
<div>
<div class="big"><span id="relogio">--:--</span></div>
<p><span class="pill" id="atual">carregando rotina…</span></p>
<p class="sub" id="instrucao"></p>
<p><button id="play">▶ Começar</button>
<button class="ghost" id="anterior">← Anterior</button>
<button class="ghost" id="proximo">Próximo →</button></p>
</div>
<svg class="ring" width="110" height="110" viewBox="0 0 110 110">
<circle class="bg" cx="55" cy="55" r="46"/><circle class="fg" id="anel" cx="55" cy="55" r="46"
stroke-dasharray="289" stroke-dashoffset="0"/></svg>
</div></div>
<div class="card">
<h2>Montar minha rotina</h2>
<label>Objetivo</label><select id="objetivo">
<option value="mobilidade">Mobilidade</option><option value="postura">Postura</option>
<option value="alongamento">Alongamento</option><option value="energia">Energia</option></select>
<label>Minutos (3–60)</label><input id="minutos" type="number" value="12" min="3" max="60">
<label>Nível</label><select id="nivel"><option value="iniciante">Iniciante</option>
<option value="intermediario">Intermediário</option><option value="avancado">Avançado</option></select>
<label>Semana do plano (1–12)</label><input id="semana" type="number" value="1" min="1" max="12">
<p><button id="montar">Montar rotina</button></p>
<p class="sub" id="resumo"></p>
</div></section>
<section class="card" style="margin-top:20px"><h2>Passos da rotina</h2><div id="passos"></div></section>
<section class="card" id="postura" style="margin-top:20px"><h2>Checklist de postura no trabalho</h2>
<div id="checklist"></div><p><button id="avaliar">Avaliar postura</button>
<strong id="pontos" style="margin-left:14px"></strong></p><ul id="dicas"></ul></section>
<section class="card" id="api" style="margin-top:20px"><h2>API local</h2>
<p class="sub">GET /api/health · GET /api/demo · POST /api/rotina · POST /api/postura — só em 127.0.0.1:1500.</p></section>
</main>
<script>
let passos=[],idx=0,restante=0,timer=null;
const $=id=>document.getElementById(id);
const fmt=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
function mostrar(){
  const p=passos[idx]; if(!p)return;
  $('atual').textContent=(idx+1)+'/'+passos.length+' · '+p.nome+' · '+p.regiao;
  $('instrucao').textContent=p.instrucao+' Cuidado: '+p.cuidado;
  $('relogio').textContent=fmt(restante);
  $('anel').style.strokeDashoffset=289*(1-restante/p.segundos);
  document.querySelectorAll('.passo').forEach((el,i)=>el.classList.toggle('ativo',i===idx));
}
function carregar(r){
  passos=r.passos;idx=0;restante=passos[0].segundos;parar();
  $('resumo').textContent=r.total_minutos+' min · '+passos.length+' exercícios · intensidade média '+r.intensidade_media+'/3';
  $('passos').innerHTML=passos.map((p,i)=>'<div class="passo"><div><strong>'+(i+1)+'. '+p.nome+
    '</strong><small>'+p.instrucao+'</small></div><span class="pill">'+p.segundos+'s · '+p.regiao+'</span></div>').join('');
  mostrar();
}
function parar(){clearInterval(timer);timer=null;$('play').textContent='▶ Começar';}
$('play').onclick=()=>{
  if(timer){parar();return;}
  $('play').textContent='⏸ Pausar';
  timer=setInterval(()=>{restante--;
    if(restante<0){ if(idx<passos.length-1){idx++;restante=passos[idx].segundos;}
      else{parar();restante=0;$('atual').textContent='Rotina concluída. Respire fundo!';} }
    mostrar();},1000);
};
$('proximo').onclick=()=>{if(idx<passos.length-1){idx++;restante=passos[idx].segundos;mostrar();}};
$('anterior').onclick=()=>{if(idx>0){idx--;restante=passos[idx].segundos;mostrar();}};
$('montar').onclick=async()=>{
  const r=await fetch('/api/rotina',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({objetivo:$('objetivo').value,minutos:+$('minutos').value,
      nivel:$('nivel').value,semana:+$('semana').value})});
  const d=await r.json(); if(d.erro){alert(d.erro);return;} carregar(d);
};
const ITENS=[['pes_no_chao','Pés apoiados no chão'],['joelhos_90','Joelhos perto de 90°'],
['lombar_apoiada','Lombar encostada'],['tela_na_altura','Tela na altura dos olhos'],
['cotovelos_90','Cotovelos perto de 90°'],['pausas','Pausas a cada hora']];
$('checklist').innerHTML=ITENS.map(([k,v])=>'<label style="display:inline-block;margin:6px 14px 6px 0">'+
 '<input type="checkbox" id="chk-'+k+'"> '+v+'</label>').join('');
$('avaliar').onclick=async()=>{
  const respostas={}; ITENS.forEach(([k])=>respostas[k]=$('chk-'+k).checked);
  const r=await fetch('/api/postura',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({respostas})});
  const d=await r.json();
  $('pontos').textContent=d.pontos+'/100 · '+d.faixa;
  $('dicas').innerHTML=d.dicas.map(x=>'<li>'+x+'</li>').join('');
};
fetch('/api/demo').then(r=>r.json()).then(d=>carregar(d.rotina));
</script></body></html>
"""
