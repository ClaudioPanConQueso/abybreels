const c={
  ink:'#111B27', navy:'#223952', collar:'#182C42', seam:'#36516A', mint:'#47E5A0',
  hair:'#79533C', hairShade:'#654330', skin:'#EBC1A2', skinShade:'#DDA98B',
  white:'#F5F7F4', iris:'#438168', mouth:'#875A4E', glove:'#25313D', pants:'#293440', boots:'#17222F',
};
const rect=(x,y,w,h,fill,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+fill+'"/>';
const path=(d,fill,attr='')=>'<path d="'+d+'" fill="'+fill+'" '+attr+'/>';
const oval=(x,y,rx,ry,fill,opacity=1)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" fill="'+fill+'" opacity="'+opacity+'"/>';
const move=(str,transform)=>'<g transform="'+transform+'">'+str+'</g>';

function eye(x, y, look) {
  return oval(x,y,10.1,13.4,c.white)
    +oval(x+look,y+1,5.5,7.3,c.iris)
    +oval(x+look-.4,y+.9,3.0,4.7,c.ink)
    +oval(x+look-1.7,y-2.2,1.7,2.1,c.white);
}

function radio(signal) {
  return rect(146,49,7,26,c.ink,3)+rect(133,70,28,42,c.ink,5)
    +rect(138,76,18,12,c.mint,2)+rect(138,93,13,2,c.seam,1)
    +rect(138,98,13,2,c.seam,1)+rect(138,103,13,2,c.seam,1)
    +rect(159,83,4,11,c.seam,2)
    +(signal?path('M140 83h3l2-3 3 5 2-2h4','none','stroke="#143F3A" stroke-width="1.2"'):'');
}

export function operador({tilt=-5, look=-2.8, mouth=0, blink=0, radioAngle=0, stride=0, brow=0, freeAngle=0, signal=false}={}) {
  const feet=move(rect(57,175,29,52,c.pants,4)+path('M56 216H86V230H46V225Z',c.boots),'rotate('+stride+' 71 178)')
    +move(rect(94,175,29,52,c.pants,4)+path('M94 216H124L134 225V230H94Z',c.boots),'rotate('+(-stride)+' 109 178)');
  const uniform=move(path('M48 122L27 170','none',
    'stroke="'+c.navy+'" stroke-width="23" stroke-linecap="round"')
    +oval(27,170,8.7,8.7,c.glove),'rotate('+freeAngle+' 48 122)')
    +path('M53 113Q60 109 72 109H110Q125 109 133 118L141 181Q141 187 134 188H46Q39 188 39 181Z',c.navy)
    +path('M62 114L90 129L119 114L112 132L91 142L69 133Z',c.collar)
    +rect(88.5,137,3,49,c.collar,1)
    +rect(104,144,20,5,c.mint,2)
    +rect(106,155,17,2,c.seam,1)
    +move(path('M132 123L148 101','none','stroke="'+c.navy+'" stroke-width="23" stroke-linecap="round"')
      +radio(signal)+oval(147,104,8,7.2,c.glove),'rotate('+radioAngle+' 132 123)');
  const face=oval(49,76,8,10,c.skinShade)+oval(131,76,8,10,c.skinShade)
    +path('M48 53Q49 39 67 37H110Q128 40 132 57V81Q131 103 113 113Q92 121 71 113Q49 103 48 83Z',c.skin)
    +path('M122 56L132 61V82Q131 103 113 113Q103 118 92 118Q109 113 116 101Q123 91 122 56Z',c.skinShade)
    +path('M45 65L45 39L132 41L135 65L125 76L121 56Q110 62 96 57L100 51Q80 62 61 58L53 76Z',c.hair)
    +path('M127 48L134 53L135 66L125 76L121 56Z',c.hairShade)
    +move(eye(72,77,look)+eye(104,77,look),'translate(0 77) scale(1 '+(1-.9*blink)+') translate(0 -77)')
    +move(path('M63 59Q68 56 78 58','none','stroke="'+c.hair+'" stroke-width="2.7" stroke-linecap="round"'),'translate(0 '+(-2*brow)+')')
    +move(path('M94 57Q100 51 111 55','none','stroke="'+c.hair+'" stroke-width="2.7" stroke-linecap="round"'),'translate(0 '+(-5*brow)+') rotate('+(-4*brow)+' 102 56)')
    +(mouth>.12 ? oval(90,97,5.6+3*mouth,1.6+5*mouth,c.mouth)
      :path('M80 97Q90 102 102 94','none','stroke="'+c.mouth+'" stroke-width="2.45" stroke-linecap="round"'));
  const cap=path('M36 41V32Q37 13 62 9Q90 3 119 10Q142 15 144 32L143 47Z',c.navy)
    +path('M38 37Q85 31 143 35L143 41Q91 38 38 44Z',c.mint)
    +path('M44 43Q80 33 118 39L139 46Q113 54 79 51L35 49Q35 45 44 43Z',c.ink);
  return move(feet+uniform+move(face+cap,'rotate('+tilt+' 90 105)'),'scale(1.62) translate(-90 -230)');
}
