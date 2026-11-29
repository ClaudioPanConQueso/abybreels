export const formaMinimalista = {
    hood:'M49 44Q50 36 65 34H117Q130 38 132 51V80Q132 99 120 110Q109 120 90 121Q69 120 59 110Q48 98 48 80Z',
    bands:['M43 53H137V65H43Z','M43 77H137V89H43Z','M43 101H137V112H43Z'],
    crown:'M33 50V36Q34 9 90 9Q146 9 147 36V50Z',
    flaps:'M32 46Q36 41 49 44L53 54V102Q53 113 42 113Q31 112 31 102Z M131 44Q144 42 149 46V102Q149 113 138 113Q127 113 127 102V54Z',
    fur:'M44 26H136Q144 26 144 35V44Q144 50 137 51H43Q36 50 36 44V35Q36 26 44 26Z',
    glasses:'M48 60Q58 55 79 58Q87 59 88 64H92Q94 59 101 58Q124 55 132 61L129 74Q126 83 114 83H108Q97 82 94 72Q90 68 86 72Q83 82 72 83H66Q54 83 51 74Z',
    shoulders:'M48 121L30 170M132 121L150 170',
    coat:'M50 117Q56 111 67 111H113Q124 111 130 117L141 192Q141 200 132 200H48Q39 200 39 192Z',
    lapels:'M55 118L61 135L91 154L118 135L125 118Z',
    scarf:'M52 108Q61 104 67 109Q90 120 113 109Q119 104 128 108L128 118Q121 130 90 145Q59 131 52 118Z',
    feet:'M56 221H86V234H46V230Z M94 221H124L134 230V234H94Z',
};

// Silueta y colores de la opción minimalista aprobada en mascota-tres-propuestas.png.
const color = {
  olive:'#465038', fur:'#BEA780', blue:'#78ABCB', white:'#EDF2EC',
  lenses:'#111922', scarf:'#213C59', coat:'#685440', lapels:'#503F32',
  button:'#272D27', pants:'#293440', boots:'#17222F', gloves:'#2E3332',
};
const form = formaMinimalista;
const scale = 1.66;
const path = (d, fill) => '<path d="'+d+'" fill="'+fill+'"/>';
const rect = (x,y,w,h,fill) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="5" fill="'+fill+'"/>';
const dot = (x,y,r,fill) => '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'"/>';
const group = (content, transform) => '<g transform="'+transform+'">'+content+'</g>';
const tall = content => group(content,'scale('+scale+') translate(-90 -234)');
const coat = path(form.coat,color.coat)+path(form.lapels,color.lapels)
  +[74,104].flatMap(x=>[160,180].map(y=>dot(x,y,3.9,color.button))).join('')
  +path(form.scarf,color.scarf);
const hood = path(form.hood,color.blue)
  // Los extremos de las franjas siguen el óvalo y evitan referencias SVG globales.
  +path('M49 53H132V65H48.6Z M48 77H132V80Q132 85 130.8 89H49.4Q48 85 48 80Z M53.3 101H126.8Q123 107 118 112H61Q56.3 107 53.3 101Z',color.white);
const hat = path(form.crown,color.olive)+path(form.flaps,color.olive)+path(form.fur,color.fur);
const boots = form.feet.split(' M');

function leg(side, angle) {
  const left=side==='left';
  return group(rect(left?55:94,180,31,50,color.pants)+path(left?boots[0]:'M'+boots[1],color.boots),
    'rotate('+angle+' '+(left?71:109)+' 174)');
}

export function brazoMinimalista(side, angle, tool='') {
  const sleeve = '<path d="M0 0V80" fill="none" stroke="'+color.coat+'" stroke-width="41.5" stroke-linecap="round"/>';
  // El punto de agarre es el mismo del rig V004.
  return group(sleeve+tool+dot(0,83,13.3,color.gloves),'translate('+side+' -181) rotate('+angle+')');
}

export function mascotaMinimalista(pose={}) {
  const p={x:0,y:0,head:0,headTurn:0,glassesTilt:0,lean:0,crouch:0,stride:0,left:18,right:-18,...pose};
  const legs=(p.legBack||tall(leg('left',p.stride)))+(p.legFront||tall(leg('right',-p.stride)));
  const shades='<ellipse cy="2" rx="86" ry="14" fill="#060D15" opacity=".23"/>';
  const glasses=group(path(form.glasses,color.lenses),'rotate('+p.glassesTilt+' 90 69)');
  const head=group(tall(hood+hat+glasses),'rotate('+p.head+' 0 -228) translate('+(p.headTurn*6)+' 0) scale('+(1-Math.abs(p.headTurn)*.10)+' 1)');
  const anim=(p.armBack||brazoMinimalista(-50,p.left))+tall(coat)+head+(p.armFront||brazoMinimalista(50,p.right));
  return '<g data-rig="abybhost-minimalista" transform="translate('+p.x+' '+p.y+')">'
    +shades+legs+group(anim,'translate(0 '+p.crouch+') rotate('+p.lean+' 0 -88)')+'</g>';
}
