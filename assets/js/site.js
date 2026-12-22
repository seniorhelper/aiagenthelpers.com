/* AI Agent Helpers: menu, hero badge, copy buttons, lead form (Lead Net), checkup tool. No outside form service. */
(function(){
"use strict";
var LEAD="https://clients.eyetoad.com/lead/send.php", SITE="aiagenthelpers.com", t0=Date.now(), real=false;
function $(s,r){return (r||document).querySelector(s)} function $$(s,r){return [].slice.call((r||document).querySelectorAll(s))}
function ev(n,p){try{gtag("event",n,p||{})}catch(e){}}
["pointerdown","keydown","touchstart"].forEach(function(n){addEventListener(n,function(){real=true},{once:true,passive:true})});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest('a[href^="tel:"]');if(a)ev("phone_click",{page:location.pathname})});

/* menu */
var bg=$(".burger"),nav=$(".nav");
if(bg)bg.addEventListener("click",function(){var o=nav.classList.toggle("open");bg.setAttribute("aria-expanded",o);bg.textContent=o?"Close":"Menu"});
document.addEventListener("click",function(e){$$(".nav details[open]").forEach(function(d){if(!d.contains(e.target))d.open=false})});
document.addEventListener("keydown",function(e){if(e.key!=="Escape")return;$$(".nav details[open]").forEach(function(d){d.open=false;$("summary",d).focus()});if(nav&&nav.classList.contains("open")){bg.click();bg.focus()}});

/* hero badge */
var B=$("[data-badge]");
if(B){var S={
 "new":["Not hired yet","Pick the first job, set it up right","/ai-agent-setup/","See how setup works","M38 63 L58 63"],
 "bad":["Acting up","Find out why, then fix it","/ai-agent-support/","Get my agent fixed","M38 67 Q48 57 58 67"],
 "ok":["On the job","Keep it safe, tested and up to date","/managed-ai-agents/","See ongoing care","M36 60 Q48 73 60 60"]};
 $$("input",B).forEach(function(i){i.addEventListener("change",function(){var s=S[i.value];B.dataset.s=i.value;$("[data-st]",B).textContent=s[0];$("[data-job]",B).textContent=s[1];var a=$("[data-go]",B);a.href=s[2];a.textContent=s[3];$(".mouth",B).setAttribute("d",s[4]);ev("badge_pick",{state:i.value})})})}

/* copy buttons */
$$("pre.copy").forEach(function(p){var w=document.createElement("div");w.className="copyw";p.parentNode.insertBefore(w,p);w.appendChild(p);p.tabIndex=0;var b=document.createElement("button");b.type="button";b.className="btn";b.textContent="Copy text";w.appendChild(b);
 b.addEventListener("click",function(){var ok=function(){b.textContent="Copied";ev("copy_template",{page:location.pathname});setTimeout(function(){b.textContent="Copy text"},2000)},sel=function(){var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent="Selected: press Ctrl+C"};
 if(navigator.clipboard)navigator.clipboard.writeText(p.textContent).then(ok,sel);else sel()})});

/* lead form */
function send(f){
 var fd=new FormData(f);fd.delete("_honey");
 fd.append("site",SITE);fd.append("page",location.pathname.slice(0,300));fd.append("_t",String(t0));fd.append("lead_device",innerWidth<760?"phone":"desktop");
 try{var q=new URLSearchParams(location.search);["utm_source","utm_medium","utm_campaign","gclid"].forEach(function(k){var v=q.get(k);if(v)fd.append("lead_"+k,v.slice(0,120))});if(document.referrer&&document.referrer.indexOf(location.host)<0)fd.append("lead_referrer",document.referrer.slice(0,200))}catch(e){}
 function post(){return fetch(LEAD,{method:"POST",body:fd,headers:{Accept:"application/json"},credentials:"omit",referrerPolicy:"strict-origin-when-cross-origin"}).then(function(r){return r.json().catch(function(){return {}}).then(function(j){if(r.ok&&j.ok===true)return true;throw new Error("lead "+r.status)})})}
 return post().catch(function(){return new Promise(function(r){setTimeout(r,1200)}).then(post)})}
$$("form[data-lead]").forEach(function(f){
 f.addEventListener("submit",function(e){e.preventDefault();
  var er=$(".err",f),b=$("[type=submit]",f),hp=f.elements._honey;er.textContent="";
  if(!f.reportValidity())return;
  if(f.elements.Phone.value.replace(/\D/g,"").length<10){er.textContent="Please enter a 10-digit phone number so we can call you back.";f.elements.Phone.focus();return}
  function done(track){if(track)ev("generate_lead",{form_id:f.id,page:location.pathname});var d=document.createElement("div");d.className="ok-box";d.tabIndex=-1;d.setAttribute("role","status");d.innerHTML='<h2>Got it. Thank you.</h2><p>A real person at Eye To Ad Media will read this and get back to you. In a hurry? Call <a href="tel:+18004818638">1-800-481-8638</a>.</p>';f.replaceWith(d);d.focus()}
  if(hp&&hp.value){done(false);return}
  if(!real||Date.now()-t0<3000){er.textContent="That was quick. Please wait a moment and press send again.";return}
  b.disabled=true;var l=b.textContent;b.textContent="Sending…";
  send(f).then(function(){done(true)}).catch(function(){b.disabled=false;b.textContent=l;er.innerHTML='Sorry, that did not send. Please try again or call <a href="tel:+18004818638">1-800-481-8638</a>.'})})});

/* checkup tool: answers stay in the browser unless the visitor sends the form */
var Q=$("[data-checkup]");
if(Q){var D=JSON.parse($("#checkup-data").textContent),A=[],n=0,first=true;
 var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})};
 var draw=function(){
  if(n>=D.length)return result();
  var q=D[n];
  Q.innerHTML='<div class="bar" aria-hidden="true"><i></i></div><p>Question '+(n+1)+" of "+D.length+'</p><fieldset class="pick"><legend tabindex="-1">'+esc(q.q)+"</legend>"+q.a.map(function(a,i){return '<label><input type="radio" name="q" value="'+i+'"'+(A[n]===i?" checked":"")+"> "+esc(a[0])+"</label>"}).join("")+'</fieldset><p class="err" role="alert"></p><div class="qn"><button type="button" class="btn line" data-b'+(n?"":" hidden")+'>Back</button><button type="button" class="btn" data-n>'+(n===D.length-1?"See my results":"Next")+"</button></div>";
  $(".bar i",Q).style.width=(n/D.length*100)+"%";
  $$("input",Q).forEach(function(i){i.addEventListener("change",function(){A[n]=+i.value})});
  $("[data-n]",Q).addEventListener("click",function(){if(A[n]==null){$(".err",Q).textContent="Pick the closest answer to go on.";return}if(!n)ev("estimator_use",{form_id:"agent-checkup"});n++;draw()});
  $("[data-b]",Q).addEventListener("click",function(){n--;draw()});
  if(!first)$("legend",Q).focus();first=false};
 var result=function(){
  var got=0,max=0,fx=[];D.forEach(function(q,i){var a=q.a[A[i]];got+=a[1];max+=Math.max.apply(null,q.a.map(function(x){return x[1]}));if(a[2])fx.push([a[1],a[2],a[3],a[4]])});
  var p=Math.round(got/max*100);fx.sort(function(a,b){return a[0]-b[0]});fx=fx.slice(0,4);
  var h=p>=80?"In good shape. Keep it that way.":p>=50?"Working, with gaps worth closing.":"Pause before you hand it more work.";
  Q.innerHTML='<p>Your agent checkup score</p><p class="score">'+p+'<span class="vh"> out of 100</span><span class="of" aria-hidden="true">/100</span></p><h2 tabindex="-1">'+h+"</h2><p>This is a quick self-check, not an audit. "+(fx.length?"Start with these, in this order:":"Nothing stood out in your answers. Re-check after any big change.")+"</p>"+fx.map(function(x){return '<div class="fix"><h3>'+esc(x[1])+"</h3><p>"+esc(x[2])+' <a href="'+x[3]+'">More on this</a></p></div>'}).join("")+'<div class="qn"><button type="button" class="btn line" data-r>Start over</button><a class="btn sun" href="#plan">Send my results for a free plan</a></div>';
  $("h2",Q).focus();
  var m=$("form[data-lead] textarea");if(m)m.value="My checkup score: "+p+"/100. "+(fx.length?"Top items: "+fx.map(function(x){return x[1]}).join("; ")+".":"")+"\n";
  $("[data-r]",Q).addEventListener("click",function(){A=[];n=0;draw()})};
 draw()}
})();
