// Cenas do conceito 1: Bíblia de bolso NFC
const B = '../modelos/c1_biblia_bolso/';
const COR = {
  preto: '#1b1b1d', marrom: '#4a2e1e', vinho: '#5f1b26', marinho: '#17223a',
  paginas: '#f3efe6', ouro: '#d8b25a', fita: '#9c1420', tag: '#3a7bd5',
};
const CENTRO = [17, 23, 4.5];

function livro(v, capa, o = {}) {
  const partes = [
    { stl: B + `c1_${v}_capa.stl`, mat: 'pla', color: capa, ...(o.capa || {}) },
    { stl: B + `c1_${v}_paginas.stl`, mat: 'pla', color: COR.paginas, ...(o.paginas || {}) },
    { stl: B + `c1_${v}_ouro.stl`, mat: 'silk', color: COR.ouro, ...(o.ouro || {}) },
    { stl: B + `c1_${v}_fita.stl`, mat: 'pla', color: COR.fita, ...(o.fita || {}) },
  ];
  if (o.tag) partes.push({ stl: B + `c1_${v}_tag.stl`, mat: 'tag', color: COR.tag, renderOrder: 2 });
  return partes;
}

const rodape = 'Render do modelo 3D (CadQuery + three.js). Medidas e cores a confirmar no teste impresso.';

module.exports = [
  {
    name: 'c1_01_bibliadebolso',
    scene: {
      title: 'Conceito 1: Bíblia de bolso com NFC',
      subtitle: 'Livro de 34 × 46 × 9 mm, 12 a 13 g. Encostou o celular na capa, abre o versículo.',
      footer: rodape,
      objects: [{ id: 'b', center: CENTRO, rotation: [0, 14, 0], parts: livro('biblia', COR.preto) }],
      camera: { position: [-18, 112, 104], target: [-2, 0, 2], fov: 27 },
      labels: [
        { ref: 'b', at: [-1.5, 14, 4.4], title: 'Lombada arredondada', text: 'com dois frisos, como Bíblia de capa dura', dx: -380, dy: 10 },
        { ref: 'b', at: [29, 0.6, 4.6], title: 'Páginas em branco', text: 'as próprias camadas da impressão viram as folhas', dx: 50, dy: 95 },
        { ref: 'b', at: [24.5, 24.5, 9.4], title: 'Cruz e título em dourado', text: 'PLA silk, só nas 3 últimas camadas', dx: 190, dy: -40 },
        { ref: 'b', at: [22.5, -4.2, 0.8], title: 'Fitinha vermelha', text: 'sai da borda de baixo, como marcador de página', dx: -400, dy: 60 },
        { ref: 'b', at: [1.0, 52.0, 3.0], title: 'Alça para a argola', text: 'impressa deitada: o puxão fica no plano das camadas', dx: -380, dy: -90 },
      ],
    },
  },
  {
    name: 'c1_02_raio_x_tag',
    scene: {
      title: 'Onde fica a tag NFC',
      subtitle: 'Pausa antes da camada de 7,0 mm: você encaixa a tag e a impressora continua por cima. Fica 2,3 mm abaixo da capa.',
      footer: rodape,
      objects: [{ id: 'b', center: CENTRO, rotation: [0, 8, 0],
                  parts: livro('biblia', COR.preto, { capa: { opacity: 0.16 }, paginas: { opacity: 0.22 },
                                                      ouro: { opacity: 0.55 }, tag: true }) }],
      camera: { position: [-8, 132, 92], target: [-1, 0, 1], fov: 27 },
      labels: [
        { ref: 'b', at: [27, 27, 6.5], title: 'Tag NTAG213 de 25 mm', text: 'R$ 2,40 cada no lote de 100 (Kabum)', dx: 190, dy: -60 },
        { ref: 'b', at: [1.0, 51.5, 3.0], title: 'Argola fica do lado de fora', text: 'o furo fica a 17,5 mm da tag', dx: -400, dy: -40 },
        { ref: 'b', at: [31, 5, 4.0], title: 'Sem lâmina, sem parafuso', text: 'nenhum metal perto da antena', dx: 170, dy: 60 },
      ],
    },
  },
  {
    name: 'c1_03_cores_e_versoes',
    scene: {
      title: 'Bíblia de bolso: cores de capa e versão católica',
      subtitle: 'Mesma peça. Troca só o filamento da capa. A versão São Bento troca só o relevo dourado.',
      footer: rodape,
      objects: [
        { id: 'p', center: CENTRO, position: [-100, 0, 0], parts: livro('biblia', COR.preto) },
        { id: 'm', center: CENTRO, position: [-50, 0, 0], parts: livro('biblia', COR.marrom) },
        { id: 'v', center: CENTRO, position: [0, 0, 0], parts: livro('biblia', COR.vinho) },
        { id: 'a', center: CENTRO, position: [50, 0, 0], parts: livro('biblia', COR.marinho) },
        { id: 's', center: CENTRO, position: [100, 0, 0], parts: livro('sao_bento', COR.preto) },
      ],
      camera: { position: [0, 330, 240], target: [0, -6, -10], fov: 27 },
      names: [
        { ref: 'p', at: [17, -11, 0], text: 'Preto' },
        { ref: 'm', at: [17, -11, 0], text: 'Marrom' },
        { ref: 'v', at: [17, -11, 0], text: 'Vinho' },
        { ref: 'a', at: [17, -11, 0], text: 'Azul-marinho' },
        { ref: 's', at: [17, -11, 0], text: 'São Bento' },
      ],
    },
  },
];
