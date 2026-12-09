// Fotos de catálogo da Bíblia NFC: quadradas (1080 x 1080), sem texto técnico.
// Servem para Instagram, WhatsApp e para mostrar a clientes.
// Uso: node render/rodar.cjs render/cenas_catalogo.cjs prints/catalogo   (servidor local na porta 8765)
const { livro, argola, COR, FRENTE, VERSO } = require('./cenas_final.cjs').ajuda;

const QUADRADO = { width: 540, height: 540 };
const vazio = { title: '', subtitle: '', footer: '' };

// mesma proporção da tela do print da página (390 x 844): tela de 70 x 151,5 mm
const CELULAR = { W: 75, L: 157.5, E: 8, cor: '#1f2126' };

module.exports = [
  {
    name: 'cat_frente',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      objects: [{ ...FRENTE, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [-8.5, 128, 34], target: [-8.5, 0, -8], fov: 31 },
    },
  },
  {
    name: 'cat_verso',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      objects: [{ ...VERSO, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [8.5, 128, 34], target: [8.5, 0, -8], fov: 31 },
    },
  },
  {
    name: 'cat_34',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      objects: [{ ...FRENTE, parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [-86, 84, 112], target: [4, 0, -8], fov: 30 },
    },
  },
  {
    name: 'cat_cores',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      objects: [
        [COR.preto, COR.ouro, -46, -30], [COR.marrom, COR.ouro, 0, -30], [COR.vinho, COR.ouro, 46, -30],
        [COR.marinho, COR.prata, -23, 34], [COR.branco, COR.ouro, 23, 34],
      ].map(([c, d, x, z]) => ({ ...FRENTE, position: [x, 4.2, z], parts: livro(c, d) })),
      names: [
        ['Preto', -46, -30], ['Marrom', 0, -30], ['Vinho', 46, -30], ['Marinho e prata', -23, 34], ['Branco', 23, 34],
      ].map(([t, x, z]) => ({ text: t, at: [x, 0, z + 27] })),
      camera: { position: [0, 262, 79], target: [0, 0, 4], fov: 31 },
    },
  },
  {
    name: 'cat_escala_cartao',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      objects: [
        // cartão de banco em pé (54 x 85,6 mm), com a base alinhada à do chaveiro
        { parts: [{ stl: 'cartao_render.stl', mat: 'pla', color: '#2d3f63' },
                  { stl: 'cartao_chip_render.stl', mat: 'silk', color: '#c9a95c' }],
          position: [30, 0, 0], rotation: [0, -90, 0] },
        { ...FRENTE, position: [-30, 4.2, 21.8], parts: livro(COR.preto, COR.ouro), rings: argola() },
      ],
      camera: { position: [-2.5, 240, 75], target: [-2.5, 0, 0], fov: 31 },
    },
  },
  {
    name: 'cat_celular',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      objects: [{ ...FRENTE, position: [-44, 4.2, 34], rotation: [0, 14, 180], order: 'YXZ',
                  parts: livro(COR.preto, COR.ouro), rings: argola() }],
      phones: [{ ...CELULAR, imagem: '../prints/pagina_nfc/tela_palavra_do_dia.png',
                 position: [24, 4, -6], rotation: [-90, 0, -6] }],
      camera: { position: [-6, 318, 96], target: [-6, 0, -4], fov: 31 },
    },
  },
  {
    // chaveiro pendurado pela argola (gira uns 40°, como na mão), fundo transparente, para montar no cartão
    name: 'recorte_pendurado',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      transparente: true,
      shadowOpacity: 0.16,
      objects: [{ ...FRENTE, rotation: [0, -40, 180], order: 'YXZ', parts: livro(COR.preto, COR.ouro), rings: argola() }],
      camera: { position: [0, 160, 44], target: [0, 0, -9], fov: 31 },
    },
  },
  {
    // branco com azul, para lembrança de batizado (no painel, a avó achou o preto triste para festa de criança)
    name: 'recorte_pendurado_branco',
    viewport: QUADRADO,
    scene: {
      ...vazio,
      transparente: true,
      shadowOpacity: 0.2,
      objects: [{ ...FRENTE, rotation: [0, -40, 180], order: 'YXZ', parts: livro(COR.branco, COR.azul), rings: argola() }],
      camera: { position: [0, 160, 44], target: [0, 0, -9], fov: 31 },
    },
  },
];
