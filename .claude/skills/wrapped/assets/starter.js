// The whole contract between a scene and film.cjs. Replace everything below with your own film.
//   window.frame(t)  draws second t and returns it as base64 JPEG. Same t, same picture: no clocks, no unseeded randomness.
//   window.ready     set to 1 once fonts, images and models have loaded.
// ?w= is the width to draw at: smaller for stills, full size for the render.
const STORY=await (await fetch('story.json')).json();
const [FW,FH]=STORY.size??[1920,1080],W=+(new URLSearchParams(location.search).get('w')||FW),H=Math.round(W*FH/FW);
const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;document.body.append(canvas);const X=canvas.getContext('2d');
window.frame=async t=>{
 X.fillStyle='#111';X.fillRect(0,0,W,H);X.fillStyle='#fff';X.textAlign='center';X.font=`${W*.07}px Jost`;X.fillText(STORY.title,W/2,H/2);
 return canvas.toDataURL('image/jpeg',.95).slice(23);
};
await document.fonts.load('400 40px Jost');window.ready=1;
