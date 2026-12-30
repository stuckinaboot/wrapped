// Turns a scene into a film. It knows nothing about how the film looks.   See ../SKILL.md
const USAGE=`film.cjs setup   <workdir> [npm packages ...]  make a work folder; fonts from @fontsource are copied to brand/
film.cjs clip    <workdir> <video> [from-to]    turn a video, or these seconds of it, into frames the scene can draw
film.cjs stills  <workdir> [seconds ...]       draw single moments and a contact sheet
film.cjs preview <workdir> [from-to]           draw a small, rough version to judge the motion, and time the real one
film.cjs render  <workdir> [from-to ...]       draw every frame, or only these seconds, like 12-18
film.cjs encode  <workdir>                     add music, write the film and its page`;
const http=require('http'),fs=require('fs'),os=require('os'),path=require('path'),crypto=require('crypto'),{spawn,execFileSync}=require('child_process');
const [,,cmd,dir,...args]=process.argv,WORKERS=Math.max(1,Math.min(16,os.cpus().length,Math.floor(os.totalmem()/1.5e9)));
if(!cmd||!dir){console.error(USAGE);process.exit(2)}
const wd=path.resolve(dir),skill=path.join(__dirname,'..'),at=(...p)=>path.join(wd,...p),frame=i=>at('frames',String(i).padStart(5,'0')+'.jpg');
const ff=a=>execFileSync('ffmpeg',['-v','error','-y',...a],{stdio:'inherit',cwd:wd});
const fail=m=>{console.error(m);process.exit(1)};

function load(){
 const s=JSON.parse(fs.readFileSync(at('story.json'),'utf8')),bad=[];
 const film={seconds:s.seconds??60,fps:s.fps??24,size:s.size??(fs.existsSync(at('validate.cjs'))?[1920,960]:[1920,1080])};
 film.frames=Math.round(film.seconds*film.fps);
 if(!s.title)bad.push('title: needed');
 if(!(s.period??s.year))bad.push('period: needed, like "2026" or "Jun 2025 to May 2026"');
 if(/\b(past|last)\b/i.test(s.period??"")&&!s.dates)bad.push('dates: needed with a period like "The past 12 months", such as "December 31, 2025 to December 30, 2026"');
 if(!(film.seconds>=5&&film.seconds<=180))bad.push('seconds: 5-180');
 if(!(film.fps>=12&&film.fps<=60))bad.push('fps: 12-60');
 if(film.size.length!==2||film.size.some(n=>!(n>=320&&n<=3840)||n%2))bad.push('size: two even numbers, 320-3840');
 for(const k of['accent','ground','ink','buttonInk'])if(s.style?.[k]!=null&&!/^#[0-9a-f]{6}$/i.test(s.style[k]))bad.push(`style.${k}: use #rrggbb`);
 if(s.style?.font&&!(/^brand\/[\w-][\w.-]*$/.test(s.style.font)&&fs.existsSync(at(s.style.font))))bad.push('style.font: must be a file in '+at('brand'));
 if(fs.existsSync(at('validate.cjs')))bad.push(...require(at('validate.cjs'))(s,at));
 if(bad.length)fail('story.json:\n- '+bad.join('\n- '));
 return{s,film};
}
function setup(){
 fs.mkdirSync(wd,{recursive:true});fs.copyFileSync(path.join(__dirname,'film.html'),at('film.html'));
 if(!fs.existsSync(at('scene.js')))fs.copyFileSync(path.join(skill,'assets/starter.js'),at('scene.js'));
 if(!fs.existsSync(at('package.json')))fs.writeFileSync(at('package.json'),'{"private":true}');
 const need=[...(fs.existsSync(at('node_modules/three'))?[]:['three@0.170.0','@fontsource/jost@5']),...args];
 if(need.length)execFileSync('npm',['i','--silent','--no-audit','--no-fund',...need],{cwd:wd,stdio:'inherit'});
 for(const p of args.filter(p=>p.startsWith('@fontsource/')))copyFont(p.replace(/(.)@.*$/,'$1'));
 console.log('ready:',wd);
}
// Fonts go in brand/ with their licence, where both the scene and the page can use them.
function copyFont(name){
 const from=at('node_modules',name),id=name.split('/')[1];fs.mkdirSync(at('brand'),{recursive:true});
 const got=fs.readdirSync(path.join(from,'files')).filter(f=>f.startsWith(id+'-latin-')&&!f.includes('-ext-')&&f.endsWith('.woff2'));
 for(const f of got)fs.copyFileSync(path.join(from,'files',f),at('brand',f));
 if(fs.existsSync(path.join(from,'LICENSE')))fs.copyFileSync(path.join(from,'LICENSE'),at('brand',id+'-LICENSE.txt'));
 console.log('brand/:',got.join(', '));
}
// Node doesn't look in the global npm folder by itself, and that's where `npm install -g playwright` puts it.
function playwright(){
 const places=[__dirname,wd];
 try{places.push(execFileSync('npm',['root','-g'],{encoding:'utf8'}).trim())}catch{}
 for(const p of places)try{return require(require.resolve('playwright',{paths:[p,path.dirname(p)]}))}catch(e){if(e.code!=='MODULE_NOT_FOUND')throw e}
 fail('Playwright is missing. Run: npm install -g playwright && npx playwright install chromium');
}
async function browser(width,use){
 const {chromium}=playwright();
 const type={'.js':'text/javascript','.mjs':'text/javascript','.html':'text/html','.json':'application/json','.css':'text/css','.svg':'image/svg+xml'};
 // Only what a film loads: the work folder also holds private stats, so nothing else is served.
 const srv=http.createServer((q,r)=>{
  const u=q.url.split('?')[0],ok=/^\/(film\.html|scene\.js|story\.json|(brand|scene|node_modules)(\/[\w@-][\w.@-]*)+)$/.test(u);
  if(!ok){r.writeHead(404);return r.end()}
  fs.readFile(at(u),(e,d)=>{r.writeHead(e?404:200,{'content-type':type[path.extname(u)]||'application/octet-stream'});r.end(d)});
 });
 await new Promise(ok=>srv.listen(0,'127.0.0.1',ok));
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 try{const p=await b.newPage();p.on('pageerror',e=>console.error('page error:',e.message));p.on('console',m=>m.type()==='error'&&console.error(m.text().slice(0,900)));
  await p.goto(`http://127.0.0.1:${srv.address().port}/film.html?w=${width}`);await p.waitForFunction('window.ready',null,{timeout:60000});
  await use(async t=>Buffer.from(await p.evaluate(t=>frame(t),t),'base64'));
 }finally{await b.close();srv.close()}
}
// The browser can't decode every video, and seeking isn't exact, so a clip becomes one picture per film frame.
function clip(){
 const [src,span]=args;if(!src)fail(USAGE);const file=path.resolve(src);if(!fs.existsSync(file))fail('no such file: '+file);
 let story={};try{story=JSON.parse(fs.readFileSync(at('story.json'),'utf8'))}catch{}
 const fps=story.fps??24,max=Math.max(...(story.size??[1920,1080]));
 const info=JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-show_format','-of','json',file],{encoding:'utf8'}));
 const v=info.streams.find(s=>s.codec_type==='video'),total=Number(info.format.duration);if(!v||!(total>0))fail('not a video: '+file);
 const [a,b]=span?span.split('-').map(Number):[0,total];if(!(a>=0&&b>a&&a<total))fail(`seconds look like 3-8, up to ${total.toFixed(1)}`);
 if(b-a>60)fail(`that's ${Math.round(b-a)} seconds. Name the part you need, like 3-8`);
 const name=path.parse(file).name.replace(/[^\w-]+/g,'-').replace(/^-+|-+$/g,'')||'clip',out=path.join('scene','clips',name);
 const hdr=/smpte2084|arib-std-b67/.test(v.color_transfer??''),can=hdr&&/ zscale /.test(execFileSync('ffmpeg',['-hide_banner','-filters'],{encoding:'utf8',stdio:['ignore','pipe','ignore']}));
 if(hdr&&!can)console.log('this is an HDR video and this ffmpeg has no zscale, so its colours will look washed out: correct them in the scene');
 const matrix=can||/709/.test(v.color_space??'')||(!v.color_space&&Math.min(v.width,v.height)>=720)?'bt709':'auto';
 const vf=[`fps=${fps}`,...(can?['zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p']:[]),
  `scale='min(1,${max}/max(iw,ih))*iw':-2:in_color_matrix=${matrix}:out_color_matrix=bt601:out_range=pc`,'format=yuvj420p'].join(',');
 fs.rmSync(at(out),{recursive:true,force:true});fs.mkdirSync(at(out),{recursive:true});
 const cut=['-ss',String(a),'-t',String(b-a),'-i',file];
 ff([...cut,'-map','0:v:0','-vf',vf,'-start_number','0','-q:v','2','-map_metadata','-1',path.join(out,'%05d.jpg')]);
 const n=fs.readdirSync(at(out)).length;if(!n)fail('no frames came out of '+file);
 const sound=info.streams.some(s=>s.codec_type==='audio');if(sound)ff([...cut,'-map','0:a:0','-ac','2','-ar','44100','-map_metadata','-1',out+'.wav']);
 console.log(`${out}/00000.jpg to ${String(n-1).padStart(5,'0')}.jpg: ${n} frames at ${fps} a second${sound?`\n${out}.wav: its sound, for score.py to mix in if it helps`:''}`);
}
async function stills(){
 const {film}=load(),ts=args.length?args.map(Number):[...Array(10)].map((_,i)=>+((i+.5)*film.seconds/10).toFixed(1));
 if(ts.some(t=>!(t>=0&&t<=film.seconds)))fail(`stills: seconds from 0 to ${film.seconds}`);
 const w=960,h=Math.round(w*film.size[1]/film.size[0]);fs.mkdirSync(at('stills'),{recursive:true});
 for(const f of fs.readdirSync(at('stills')))if(/^\d+\.jpg$/.test(f))fs.unlinkSync(at('stills',f)); // no leftovers from an earlier look
 await browser(w,async shot=>{for(const [i,t] of ts.entries())fs.writeFileSync(at('stills',`${i}.jpg`),await shot(t))});
 const lay=ts.map((_,i)=>`${(i%2)*w}_${(i>>1)*h}`).join('|');
 if(ts.length>1)ff([...ts.flatMap((_,i)=>['-i',`stills/${i}.jpg`]),'-filter_complex',`xstack=inputs=${ts.length}:layout=${lay}:fill=black`,'sheet.jpg']);else fs.copyFileSync(at('stills/0.jpg'),at('sheet.jpg'));
 console.log(at('sheet.jpg'),'at',ts.join(', '));
}
const inSpans=(spans,t)=>!spans.length||spans.some(([a,b])=>t>=a&&t<b);
function readSpans(list,film){const spans=list.map(a=>a.split('-').map(Number));if(spans.some(([a,b])=>!(a>=0&&b>a&&b<=film.seconds)))fail(`seconds look like 12-18, up to ${film.seconds}`);return spans}
// Several browsers share the frames between them. Each skips what is already drawn.
async function draw(folder,width,fps,spans){
 const job=JSON.stringify({folder,width,fps,spans});
 const codes=await Promise.all([...Array(WORKERS).keys()].map(k=>new Promise(ok=>spawn(process.execPath,[__filename,'worker',wd,k,job],{stdio:'inherit'}).on('exit',ok))));
 if(codes.some(Boolean))process.exit(1);
}
async function worker(k,{folder,width,fps,spans}){
 const {film}=load(),n=Math.round(film.seconds*fps);
 await browser(width,async shot=>{for(let i=k;i<n;i+=WORKERS){const f=at(folder,String(i).padStart(5,'0')+'.jpg');if(!inSpans(spans,i/fps)||fs.existsSync(f))continue;fs.writeFileSync(f+'.tmp',await shot(i/fps));fs.renameSync(f+'.tmp',f)}});
}
async function preview(){
 const {s,film}=load(),spans=readSpans(args,film),fps=12,w=640,[a,b]=spans[0]??[0,film.seconds];if(spans.length>1)fail('preview: one range at a time');
 fs.rmSync(at('preview'),{recursive:true,force:true});fs.mkdirSync(at('preview'),{recursive:true});await draw('preview',w,fps,spans);
 // Real cost: full-size frames spread over the film, after one to warm up.
 let ms=0;const probes=[.1,.3,.5,.7,.9].map(k=>k*film.seconds);await browser(film.size[0],async shot=>{await shot(0);const t0=Date.now();for(const t of probes)await shot(t);ms=(Date.now()-t0)/probes.length});
 const first=Math.ceil(a*fps),each=b-a<=15?2:6,rows=Math.ceil((b-a)*fps/each/8);
 const input=['-framerate',String(fps),'-start_number',String(first),'-i','preview/%05d.jpg'];
 let sound=[];try{if(fs.existsSync(at('score.py'))||fs.existsSync(at('score.wav')))sound=['-ss',String(first/fps),...music(s,film)]}catch{console.log('score.py failed, so this preview is silent')}
 ff([...input,...sound,...(sound.length?['-af','volume=-3dB,apad','-c:a','aac','-t',String(b-first/fps)]:[]),'-c:v','libx264','-crf','24','-pix_fmt','yuv420p','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','preview.mp4']);
 ff([...input,'-vf',`select=not(mod(n\\,${each})),scale=320:-2,tile=8x${rows}`,'-frames:v','1','-fps_mode','vfr','motion.jpg']);
 const low=ms*film.frames/WORKERS/60000;console.log(`${at('motion.jpg')}: ${fps/each} a second from ${a}, left to right\n${at('preview.mp4')}\none full frame takes ${(ms/1000).toFixed(2)}s, so the full render should take about ${low<1?'a minute':Math.ceil(low)+' to '+Math.ceil(low*2)+' minutes'}`);
}
function files(d){return fs.existsSync(d)?fs.readdirSync(d,{withFileTypes:true}).flatMap(f=>f.isDirectory()?files(path.join(d,f.name)):[path.join(d,f.name)]).sort():[]}
const drawn=film=>{let n=0;for(let i=0;i<film.frames;i++)n+=fs.existsSync(frame(i));return n};
async function render(){
 const {film}=load(),spans=readSpans(args,film);
 // Resumes after an interruption. A changed film starts over, unless you name the seconds that changed.
 const key=[at('story.json'),at('scene.js'),...files(at('scene')),...files(at('brand'))].reduce((h,f)=>h.update(f+'\0').update(fs.readFileSync(f)),crypto.createHash('sha256')).digest('hex'),stamp=at('frames','.key');
 const changed=fs.existsSync(at('frames'))&&(!fs.existsSync(stamp)||fs.readFileSync(stamp,'utf8')!==key);
 if(spans.length){for(let i=0;i<film.frames;i++)if(inSpans(spans,i/film.fps))fs.rmSync(frame(i),{force:true})}
 else if(changed)fs.rmSync(at('frames'),{recursive:true});
 fs.mkdirSync(at('frames'),{recursive:true});fs.writeFileSync(stamp,key);
 await draw('frames',film.size[0],film.fps,spans);
 console.log(`${drawn(film)}/${film.frames} frames`);
 if(spans.length&&changed)console.log('the other seconds were drawn before this change: if it could affect them, render them too');
 if(!spans.length&&drawn(film)<film.frames)process.exit(1);
}
const esc=x=>String(x).replace(/[&<>"]/g,c=>`&#${c.charCodeAt(0)};`);
const cards=s=>s.cards??[...s.chapters,...s.finale.map(c=>Array.isArray(c)?{lines:c}:c)];
const words=c=>[...c.lines,c.stat&&`${c.stat.value} ${c.stat.label}`,c.sub].filter(Boolean).join(' ');
// A film about a topic lists where each caption came from, under the player.
function sourceList(s){
 if(!s.topic)return'';
 const link=u=>`<a href="${esc(u)}" rel="noopener">${esc(new URL(u).hostname.replace(/^www\./,''))}</a>`,isLink=u=>/^https?:\/\/[^\s/]+\./.test(u);
 const said=c=>[c.stat?`${c.stat.value} ${c.stat.label}`:c.lines.join(' '),c.sub].filter(Boolean).map(x=>/[.?!]$/.test(x)?x:x+'.').join(' ');
 const row=c=>`<li>${esc(said(c))} ${c.sources.filter(isLink).map(link).join(', ')}</li>`;
 return`<details><summary>Sources, as of ${esc(s.asOf)}</summary><ul>${cards(s).filter(c=>c.sources?.length).map(row).join('')}${s.images?.length?`<li>Pictures and clips: ${s.images.filter(isLink).map(link).join(', ')}</li>`:''}</ul></details>`;
}
function music(s,film){
 if(fs.existsSync(at('score.py')))execFileSync('python3',[at('score.py'),at('score.wav'),s.tone??'bright'],{stdio:'inherit',cwd:wd});
 if(fs.existsSync(at('score.wav')))return['-i','score.wav'];
 console.log('no score.py or score.wav: the film will be silent');return['-f','lavfi','-t',String(film.seconds),'-i','anullsrc=r=44100:cl=stereo'];
}
function encode(){
 const {s,film}=load(),st=s.style??{},[w,h]=film.size;if(drawn(film)<film.frames)fail(`only ${drawn(film)} of ${film.frames} frames are drawn: run render`);const sound=music(s,film);fs.mkdirSync(at('page'),{recursive:true});
 const rate=Math.min(3800,Math.floor(29e6*8/film.seconds/1000)-200); // keeps the file under 30 MB
 ff(['-framerate',String(film.fps),'-i','frames/%05d.jpg',...sound,'-map_metadata','-1','-af','volume=-3dB,apad','-c:v','libx264','-preset','medium','-crf','20','-maxrate',rate+'k','-bufsize',2*rate+'k','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',String(film.seconds),'page/film.mp4']);
 fs.copyFileSync(frame(Math.min(film.frames-1,Math.floor((s.poster??film.seconds*.958)*film.fps))),at('page/poster.jpg')); // straight from the drawn frame, so the colours match
 const fill={TITLE:esc(s.title),ALT:esc([`${s.title}, ${s.period??s.year}, a ${film.seconds}-second film.`,s.description,'Captions:',...cards(s).map(words),s.credit].filter(Boolean).join(' ')),
  ABOUT:esc(`A short animated film with music: a year in review, in the spirit of end-of-year wrapped recaps. ${s.description??''} Press play to watch, full screen if you like.`),SOURCES:sourceList(s),
  LENGTH:film.seconds===60?'One minute':`${film.seconds} seconds`,DATES:s.dates?`<br>Covers ${esc(s.dates)}`:'',RATIO:`${w}/${h}`,FIT:(w/h).toFixed(4),
  GROUND:st.ground??'#000000',BUTTON:st.accent??'#ffffff',BUTTON_INK:st.buttonInk??'#000000',INK:st.ink??'#ffffff',
  FONT_FACE:st.font?'@font-face{font-family:Brand;src:url(font.woff2)}':'',FAMILY:(st.font?'Brand,':'')+'Jost,Futura,"Century Gothic",sans-serif'};
 fs.writeFileSync(at('page/index.html'),fs.readFileSync(path.join(skill,'assets/page.html'),'utf8').replace(/\{\{(\w+)\}\}/g,(_,k)=>fill[k]));
 if(st.font)fs.copyFileSync(at(st.font),at('page/font.woff2'));
 console.log(at('page'),(fs.statSync(at('page/film.mp4')).size/1e6).toFixed(1)+' MB');
}
const run={setup,clip,stills,preview,render,encode,worker:()=>worker(Number(args[0]),JSON.parse(args[1]))}[cmd];
if(!run){console.error(USAGE);process.exit(2)}
Promise.resolve(run()).catch(e=>fail(e.message));
