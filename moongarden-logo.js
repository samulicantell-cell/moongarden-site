/* Moongarden logo with eyes that follow the pointer.
   Use: <script src="moongarden-logo.js" defer></script>
        <moongarden-logo theme="dark" style="height:40px"></moongarden-logo>
   theme="dark" = light text for dark backgrounds, theme="light" = ink text.
   Add static to stop the eyes. Eyes rest looking up-right and never sink
   more than half below the horizon. Respects prefers-reduced-motion. */
(()=>{
const TEXT="M361.4 -32.5V0H347.4V-30.6Q347.4 -37.1 344.1 -40.55Q340.8 -44 335.1 -44Q329.4 -44 326.05 -40.55Q322.7 -37.1 322.7 -30.6V0H308.7V-30.6Q308.7 -37.1 305.4 -40.55Q302.1 -44 296.4 -44Q290.6 -44 287.25 -40.55Q283.9 -37.1 283.9 -30.6V0H269.9V-55.4H283.9V-48.7Q286.6 -52.2 290.85 -54.2Q295.1 -56.2 300.2 -56.2Q306.7 -56.2 311.8 -53.45Q316.9 -50.7 319.7 -45.6Q322.4 -50.4 327.55 -53.3Q332.7 -56.2 338.7 -56.2Q348.9 -56.2 355.15 -49.95Q361.4 -43.7 361.4 -32.5Z M367.4 -27.7Q367.4 -36.2 371.15 -42.7Q374.9 -49.2 381.4 -52.75Q387.9 -56.3 395.9 -56.3Q403.9 -56.3 410.4 -52.75Q416.9 -49.2 420.65 -42.7Q424.4 -36.2 424.4 -27.7Q424.4 -19.2 420.55 -12.7Q416.7 -6.2 410.15 -2.65Q403.6 0.9 395.5 0.9Q387.5 0.9 381.1 -2.65Q374.7 -6.2 371.05 -12.7Q367.4 -19.2 367.4 -27.7ZM410 -27.7Q410 -35.6 405.85 -39.85Q401.7 -44.1 395.7 -44.1Q389.7 -44.1 385.65 -39.85Q381.6 -35.6 381.6 -27.7Q381.6 -19.8 385.55 -15.55Q389.5 -11.3 395.5 -11.3Q399.3 -11.3 402.65 -13.15Q406 -15 408 -18.7Q410 -22.4 410 -27.7Z M430.4 -27.7Q430.4 -36.2 434.15 -42.7Q437.9 -49.2 444.4 -52.75Q450.9 -56.3 458.9 -56.3Q466.9 -56.3 473.4 -52.75Q479.9 -49.2 483.65 -42.7Q487.4 -36.2 487.4 -27.7Q487.4 -19.2 483.55 -12.7Q479.7 -6.2 473.15 -2.65Q466.6 0.9 458.5 0.9Q450.5 0.9 444.1 -2.65Q437.7 -6.2 434.05 -12.7Q430.4 -19.2 430.4 -27.7ZM473 -27.7Q473 -35.6 468.85 -39.85Q464.7 -44.1 458.7 -44.1Q452.7 -44.1 448.65 -39.85Q444.6 -35.6 444.6 -27.7Q444.6 -19.8 448.55 -15.55Q452.5 -11.3 458.5 -11.3Q462.3 -11.3 465.65 -13.15Q469 -15 471 -18.7Q473 -22.4 473 -27.7Z M546.2 -32.5V0H532.2V-30.6Q532.2 -37.2 528.9 -40.75Q525.6 -44.3 519.9 -44.3Q514.1 -44.3 510.75 -40.75Q507.4 -37.2 507.4 -30.6V0H493.4V-55.4H507.4V-48.5Q510.2 -52.1 514.55 -54.15Q518.9 -56.2 524.1 -56.2Q534 -56.2 540.1 -49.95Q546.2 -43.7 546.2 -32.5Z M595.4 -47.5V-55.4H609.5V0.4Q609.5 8.1 606.4 14.15Q603.3 20.2 597.1 23.75Q590.9 27.3 582.1 27.3Q570.3 27.3 562.75 21.8Q555.2 16.3 554.2 6.8H568.1Q569.2 10.6 572.85 12.85Q576.5 15.1 581.7 15.1Q587.8 15.1 591.6 11.45Q595.4 7.8 595.4 0.4V-8.2Q592.7 -4.3 587.95 -1.7Q583.2 0.9 577.1 0.9Q570.1 0.9 564.3 -2.7Q558.5 -6.3 555.15 -12.85Q551.8 -19.4 551.8 -27.9Q551.8 -36.3 555.15 -42.8Q558.5 -49.3 564.25 -52.8Q570 -56.3 577.1 -56.3Q583.3 -56.3 588 -53.85Q592.7 -51.4 595.4 -47.5ZM580.7 -44Q576.8 -44 573.5 -42.1Q570.2 -40.2 568.15 -36.55Q566.1 -32.9 566.1 -27.9Q566.1 -22.9 568.15 -19.15Q570.2 -15.4 573.55 -13.4Q576.9 -11.4 580.7 -11.4Q584.6 -11.4 588 -13.35Q591.4 -15.3 593.4 -18.95Q595.4 -22.6 595.4 -27.7Q595.4 -32.8 593.4 -36.45Q591.4 -40.1 588 -42.05Q584.6 -44 580.7 -44Z M640.6 -56.3Q646.8 -56.3 651.45 -53.8Q656.1 -51.3 658.9 -47.5V-55.4H673V0H658.9V-8.1Q656.2 -4.2 651.45 -1.65Q646.7 0.9 640.5 0.9Q633.5 0.9 627.75 -2.7Q622 -6.3 618.65 -12.85Q615.3 -19.4 615.3 -27.9Q615.3 -36.3 618.65 -42.8Q622 -49.3 627.75 -52.8Q633.5 -56.3 640.6 -56.3ZM644.2 -44Q640.3 -44 637 -42.1Q633.7 -40.2 631.65 -36.55Q629.6 -32.9 629.6 -27.9Q629.6 -22.9 631.65 -19.15Q633.7 -15.4 637.05 -13.4Q640.4 -11.4 644.2 -11.4Q648.1 -11.4 651.5 -13.35Q654.9 -15.3 656.9 -18.95Q658.9 -22.6 658.9 -27.7Q658.9 -32.8 656.9 -36.45Q654.9 -40.1 651.5 -42.05Q648.1 -44 644.2 -44Z M709.9 -56.2V-41.5H706.2Q699.6 -41.5 696.25 -38.4Q692.9 -35.3 692.9 -27.6V0H678.9V-55.4H692.9V-46.8Q695.6 -51.2 699.95 -53.7Q704.3 -56.2 709.9 -56.2Z M738.7 -56.3Q744.1 -56.3 749 -53.95Q753.9 -51.6 756.8 -47.7V-74H771V0H756.8V-8.2Q754.2 -4.1 749.5 -1.6Q744.8 0.9 738.6 0.9Q731.6 0.9 725.8 -2.7Q720 -6.3 716.65 -12.85Q713.3 -19.4 713.3 -27.9Q713.3 -36.3 716.65 -42.8Q720 -49.3 725.8 -52.8Q731.6 -56.3 738.7 -56.3ZM742.2 -44Q738.3 -44 735 -42.1Q731.7 -40.2 729.65 -36.55Q727.6 -32.9 727.6 -27.9Q727.6 -22.9 729.65 -19.15Q731.7 -15.4 735.05 -13.4Q738.4 -11.4 742.2 -11.4Q746.1 -11.4 749.5 -13.35Q752.9 -15.3 754.9 -18.95Q756.9 -22.6 756.9 -27.7Q756.9 -32.8 754.9 -36.45Q752.9 -40.1 749.5 -42.05Q746.1 -44 742.2 -44Z M831.5 -23.5H791Q791.5 -17.5 795.2 -14.1Q798.9 -10.7 804.3 -10.7Q812.1 -10.7 815.4 -17.4H830.5Q828.1 -9.4 821.3 -4.25Q814.5 0.9 804.6 0.9Q796.6 0.9 790.25 -2.65Q783.9 -6.2 780.35 -12.7Q776.8 -19.2 776.8 -27.7Q776.8 -36.3 780.3 -42.8Q783.8 -49.3 790.1 -52.8Q796.4 -56.3 804.6 -56.3Q812.5 -56.3 818.75 -52.9Q825 -49.5 828.45 -43.25Q831.9 -37 831.9 -28.9Q831.9 -25.9 831.5 -23.5ZM817.4 -32.9Q817.3 -38.3 813.5 -41.55Q809.7 -44.8 804.2 -44.8Q799 -44.8 795.45 -41.65Q791.9 -38.5 791.1 -32.9Z M890.7 -32.5V0H876.7V-30.6Q876.7 -37.2 873.4 -40.75Q870.1 -44.3 864.4 -44.3Q858.6 -44.3 855.25 -40.75Q851.9 -37.2 851.9 -30.6V0H837.9V-55.4H851.9V-48.5Q854.7 -52.1 859.05 -54.15Q863.4 -56.2 868.6 -56.2Q878.5 -56.2 884.6 -49.95Q890.7 -43.7 890.7 -32.5Z",VB=[11.55, -103.95, 879.15, 131.25],SYM=[0, -115.5, 2.31],P={"eyeY": -4, "eyeGap": 14, "eyeR": 8.5, "gx": 0.55, "gy": -0.9, "glow": 0.3};
const MOON='#FFD45E',GLOW='#FFE6A2',INK='#17143A',MIST='#F3F0FF';
let n=0;
function eyes(gx,gy){
  const R=45,c=50,hy=50,p0=Math.asin(-P.eyeY/45),out=[];
  for(const d of[-1,1]){
    const y0=Math.asin(Math.min(.95,P.eyeGap/45/Math.cos(p0)));
    const yaw=Math.max(-1.15,Math.min(1.15,d*y0+gx*.6)),pit=Math.max(p0-gy*.5,Math.asin((c-hy)/R));
    const ex=c+R*Math.sin(yaw)*Math.cos(pit),ey=c-R*Math.sin(pit),r=P.eyeR;
    out.push([r*Math.cos(yaw),0,-r*Math.sin(yaw)*Math.sin(pit),-r*Math.cos(pit),ex,ey].map(v=>+v.toFixed(3)).join(' '));
  }
  return out;
}
class MoongardenLogo extends HTMLElement{
  connectedCallback(){
    if(this._on)return;this._on=1;const u='mgl'+(n++);
    const tc=this.getAttribute('theme')==='light'?INK:MIST;
    this.style.display=this.style.display||'inline-block';
    this.innerHTML=`<svg viewBox="${VB.join(' ')}" style="height:100%;width:auto;display:block;overflow:visible" role="img" aria-label="Moongarden"><defs><linearGradient id="${u}g" gradientUnits="userSpaceOnUse" x1="0" y1="5" x2="0" y2="50"><stop offset="${1-P.glow}" stop-color="${MOON}"/><stop offset="1" stop-color="${GLOW}"/></linearGradient><clipPath id="${u}c"><path d="M5 50A45 45 0 0 1 95 50Z"/></clipPath></defs><g transform="translate(${SYM[0]} ${SYM[1]}) scale(${SYM[2]})"><path d="M5 50A45 45 0 0 1 95 50Z" fill="url(#${u}g)"/><g clip-path="url(#${u}c)" fill="${INK}"><circle r="1"/><circle r="1"/></g></g><path fill="${tc}" d="${TEXT}"/></svg>`;
    this._e=this.querySelectorAll('circle');this._g=this.querySelector('g g');
    this._cur=[P.gx,P.gy];this._to=[P.gx,P.gy];this.draw();
    if(this.hasAttribute('static'))return;
    this._mv=e=>{const b=this._g.getBoundingClientRect(),dx=e.clientX-(b.left+b.width/2),dy=e.clientY-(b.top+b.height),D=Math.max(220,b.width*2.2);this.aim([dx/Math.hypot(dx,D),dy/Math.hypot(dy,D)])};
    this._lv=()=>this.aim([P.gx,P.gy]);
    addEventListener('pointermove',this._mv,{passive:true});document.documentElement.addEventListener('pointerleave',this._lv);
  }
  disconnectedCallback(){removeEventListener('pointermove',this._mv);document.documentElement.removeEventListener('pointerleave',this._lv);this._on=0}
  aim(t){this._to=t;if(!this._raf)this._raf=requestAnimationFrame(()=>this.step())}
  step(){
    this._raf=0;const f=matchMedia('(prefers-reduced-motion: reduce)').matches?1:.16,c=this._cur,t=this._to;
    c[0]+=(t[0]-c[0])*f;c[1]+=(t[1]-c[1])*f;this.draw();
    if(Math.abs(t[0]-c[0])+Math.abs(t[1]-c[1])>.003)this._raf=requestAnimationFrame(()=>this.step());
  }
  draw(){const m=eyes(this._cur[0],this._cur[1]);this._e.forEach((el,i)=>el.setAttribute('transform',`matrix(${m[i]})`))}
}
customElements.get('moongarden-logo')||customElements.define('moongarden-logo',MoongardenLogo);
})();
