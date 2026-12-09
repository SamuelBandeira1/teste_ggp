// Cenas da Bíblia NFC, versão de venda (rodada 3).
// As peças estão na posição de impressão (frente na mesa). Para mostrar a frente, gira 180° em Z.
// Uso: node render/rodar.cjs render/cenas_final.cjs prints/biblia_final   (servidor local na porta 8765)
const B = '../modelos/biblia_final/';
const COR = {
  preto: '#17171a', marrom: '#4a2e1e', vinho: '#5f1b26', marinho: '#17223a', branco: '#efece4',
  ouro: '#d8b25a', prata: '#c9ccd1', tag: '#3a7bd5', canal: '#e2702a', placa: '#2a2a2c',
};
const CENTRO = [15.4, 21, 3.8];    // centro da peça na posição de impressão (x, y, z)

function livro(capa, detalhe, o = {}) {
  const corpo = { mat: 'pla', color: capa, ...(o.corpo || {}) };
  const det = { mat: o.matDetalhe || 'silk', color: detalhe, ...(o.detalhe || {}) };
  const partes = [
    { stl: B + 'biblia_corpo.stl', ...corpo },
    { stl: B + 'biblia_paginas.stl', ...corpo, ...(o.paginas || {}) },
    { stl: B + 'biblia_frente_moldura.stl', ...det },
    { stl: B + 'biblia_frente_titulo.stl', ...det },
    { stl: B + 'biblia_frente_cruz.stl', ...det },
    { stl: B + 'biblia_verso_moldura.stl', ...corpo, ...(o.versoMoldura || {}) },
    { stl: B + 'biblia_verso_nfc.stl', ...det, ...(o.versoNfc || {}) },
  ];
  if (o.tag) partes.push({ stl: B + 'biblia_tag_so_para_render.stl', mat: 'tag', color: COR.tag, renderOrder: 3 });
  if (o.canal) partes.push({ stl: B + 'biblia_canal_so_para_render.stl', mat: 'pla', color: COR.canal, renderOrder: 3 });
  return partes;
}

// argola de 25 mm (duas voltas de arame) passando pelo canal; centro na posição de impressão
const ARGOLA = [15.54, 48.56, 3.8];
function argola() {
  return [
    { r: 11.5, fio: 0.55, position: [ARGOLA[0], ARGOLA[1], ARGOLA[2] - 0.5] },
    { r: 11.5, fio: 0.55, position: [ARGOLA[0], ARGOLA[1], ARGOLA[2] + 0.5] },
  ];
}

const rodape = 'Render do modelo 3D (CadQuery + three.js). Cor e brilho reais dependem do filamento.';
const FRENTE = { center: CENTRO, position: [0, 4.2, 0], rotation: [0, 0, 180] };
const VERSO = { center: CENTRO, position: [0, 3.8, 0] };
const translucido = { opacity: 0.16, castShadow: false };

module.exports = [
  {
    name: 'final_frente',
    scene: {
      title: 'Bíblia NFC: frente',
      subtitle: '31 x 42 x 8 mm por fora. Moldura, título e cruz centralizados, com a mesma margem de 2,2 mm nos 4 lados da capa. ' +
                'O dourado fica embutido e rente, e a frente toda pega a textura da placa, sem passar ferro.',
      footer: rodape,
      objects: [{ id: 'b', ...FRENTE, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [0, 160, 34], target: [0, 0, -11], fov: 31 },
    },
  },
  {
    name: 'final_verso',
    scene: {
      title: 'Bíblia NFC: verso',
      subtitle: 'Símbolo de NFC em relevo dourado (celular com ondas) e o aviso "Aproxime o celular". ' +
                'Moldura em relevo preto no preto.',
      footer: rodape,
      objects: [{ id: 'b', ...VERSO, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [0, 160, 34], target: [0, 0, -11], fov: 31 },
    },
  },
  {
    name: 'final_34',
    scene: {
      title: 'Bíblia NFC: lombada e páginas',
      subtitle: 'Lombada arredondada com duas nervuras, páginas com vincos e cantos arredondados. ' +
                'A argola sai da cabeça do livro, sem furo aparente na capa.',
      footer: rodape,
      objects: [{ id: 'b', ...FRENTE, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [-78, 70, 92], target: [0, 0, -6], fov: 30 },
    },
  },
  {
    name: 'final_34_paginas_douradas',
    scene: {
      title: 'Variação premium: páginas douradas',
      subtitle: 'Mesma peça, só muda a cor das páginas no AMS. Custo: +24 trocas de cor por placa ' +
                '(as trocas são por camada, então se dividem entre as peças da placa).',
      footer: rodape,
      objects: [{ id: 'b', ...FRENTE, parts: livro(COR.preto, COR.ouro, { paginas: { mat: 'silk', color: COR.ouro } }),
                  rings: argola() }],
      camera: { position: [-78, 70, 92], target: [0, 0, -6], fov: 30 },
    },
  },
  {
    name: 'final_raiox',
    scene: {
      title: 'Por dentro: canal da argola e tag',
      subtitle: 'Capa transparente só na imagem. A argola passa por um canal em U escondido; ' +
                'a tag fica num bolso perto da frente.',
      footer: rodape,
      objects: [{ id: 'b', ...FRENTE,
                  parts: livro('#8d8a86', COR.ouro, { corpo: translucido, paginas: translucido,
                    versoMoldura: translucido, versoNfc: translucido, detalhe: { opacity: 0.35, castShadow: false },
                    tag: true, canal: true }),
                  rings: argola() }],
      camera: { position: [0, 160, 34], target: [0, 0, -11], fov: 31 },
      labels: [
        { ref: 'b', at: [8.9, 39.1, 3.8], title: 'Canal em U escondido',
          text: 'a argola entra por uma boca na cabeça do livro e sai pela outra, deitada como a capa', dx: 90, dy: -60 },
        { ref: 'b', at: [22, 16, 1.1], title: 'Tag NFC de 25 mm', text: 'num bolso a 1 mm da frente; pausa em 1,60 mm', dx: 120, dy: 40 },
        { ref: 'b', at: [15.5, 40.2, 3.8], title: 'Parede de 2,4 mm',
          text: 'presa nas duas capas; a argola puxa no sentido forte das camadas', dx: -390, dy: -40 },
      ],
    },
  },
  {
    name: 'final_cabeca',
    scene: {
      title: 'O furo lateral: duas bocas na cabeça do livro',
      subtitle: 'Nada atravessa a capa. A argola de 25 mm entra numa boca, corre por dentro e sai na outra.',
      footer: rodape,
      objects: [{ id: 'b', ...FRENTE, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [-36, 50, -100], target: [-2, 0, -17], fov: 31 },
    },
  },
  {
    name: 'final_mesa',
    scene: {
      title: 'Na mesa do A1: frente para baixo',
      subtitle: 'A frente pega a textura da placa. O verso, com o símbolo NFC, fica para cima. ' +
                'Uma pausa só por placa para pôr as tags (1,60 mm).',
      footer: rodape,
      groundY: -1,
      objects: [
        { parts: [{ stl: 'placa_render.stl', mat: 'fosco', color: COR.placa, castShadow: false }], position: [0, -0.01, 0] },
        ...[0, 1, 2, 3].flatMap(i => [0, 1, 2].map(j => ({
          center: CENTRO, position: [(i - 1.5) * 38, 3.8, (j - 1) * 49],
          parts: livro(COR.preto, COR.ouro),
        }))),
      ],
      camera: { position: [0, 250, 175], target: [0, 0, -4], fov: 34 },
    },
  },
  {
    name: 'final_cores',
    viewport: { width: 1600, height: 900 },
    scene: {
      title: 'Cores possíveis com 2 filamentos',
      subtitle: 'Mesmo arquivo: troca só a cor dos slots do AMS. Preto e dourado é o padrão.',
      footer: rodape,
      objects: [
        [COR.preto, COR.ouro], [COR.marrom, COR.ouro], [COR.vinho, COR.ouro], [COR.marinho, COR.prata], [COR.branco, COR.ouro],
      ].map(([c, d], i) => ({ ...FRENTE, position: [(i - 2) * 40, 4.2, 0], parts: livro(c, d) })),
      names: [
        ['Preto e dourado', -80], ['Marrom e dourado', -40], ['Vinho e dourado', 0], ['Azul-marinho e prata', 40], ['Branco e dourado', 80],
      ].map(([t, x]) => ({ text: t, at: [x, 0, 30] })),
      camera: { position: [0, 175, 55], target: [0, 0, 0], fov: 36 },
    },
  },
];
