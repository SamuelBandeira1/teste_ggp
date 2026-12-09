// Cenas do conceito 3: atril de mesa com NFC (celular em pé)
const B = '../modelos/c3_atril_mesa/';
const COR = { branco: '#ebe8e1', marrom: '#5a3a26', ouro: '#d8b25a', tag: '#3a7bd5' };

function atril(corpo, o = {}) {
  const partes = [
    { stl: B + 'c3_atril_corpo.stl', mat: 'pla', color: corpo, ...(o.corpo || {}) },
    { stl: B + 'c3_atril_relevo.stl', mat: 'silk', color: COR.ouro, ...(o.relevo || {}) },
  ];
  if (o.tag) partes.push({ stl: B + 'c3_atril_tag.stl', mat: 'tag', color: COR.tag, renderOrder: 2 });
  return partes;
}

// Canto do berço (y=50, z=8 no modelo) vai para a origem do mundo, na altura 8.
const POSE = { center: [0, 50, 0] };
// Celular 160 x 75 x 8 em pé, inclinado 20°, quina de trás-de-baixo no canto do berço.
const CELULAR = { position: [0, 84.55, -23.6], rotation: [-20, 0, 0], tela: 'verso', L: 160, W: 75, E: 8 };

const rodape = 'Render do modelo 3D (CadQuery + three.js). Medidas e cores a confirmar no teste impresso.';

module.exports = [
  {
    name: 'c3_01_atril_em_uso',
    scene: {
      title: 'Conceito 3: atril de mesa com a palavra do dia',
      subtitle: '94 × 132 mm de base, 9,4 cm de altura, cerca de 60 g. Encosta o celular no círculo, abre a página do dia, coloca no atril.',
      footer: rodape,
      objects: [{ id: 'a', ...POSE, parts: atril(COR.branco) }],
      phones: [CELULAR],
      camera: { position: [-190, 175, 395], target: [0, 70, -10], fov: 30 },
      labels: [
        { ref: 'a', at: [-24, 15.5, 5.6], title: 'Tag NFC embaixo do círculo', text: 'encostou o celular, abre a palavra do dia', dx: -470, dy: -110 },
        { ref: 'a', at: [14, 20, 5.6], title: 'Relevo dourado', text: 'PLA silk só nas 3 camadas de cima da base', dx: 170, dy: 40 },
        { ref: 'a', at: [42, 33.5, 18.2], title: 'Celular em pé, a 20°', text: 'para ler e tocar na tela; o berço é o mesmo do chaveiro e cabe capa de até 14 mm', dx: 170, dy: -150 },
      ],
      keyPos: [-140, 280, 240],
    },
  },
  {
    name: 'c3_02_atril_costas',
    scene: {
      title: 'Atril sem o celular, visto de trás',
      subtitle: 'Encosto em arco com cruz vazada. Imprime em pé, sem suporte: o encosto pende 20°, as escoras cerca de 20° e o teto da cruz 39°.',
      footer: rodape,
      objects: [{ id: 'a', ...POSE, parts: atril(COR.marrom) }],
      camera: { position: [215, 175, -300], target: [0, 40, -28], fov: 30 },
      labels: [
        { ref: 'a', at: [0, 70.5, 60], title: 'Cruz vazada e chanfrada', text: 'o chanfro na frente deixa o teto imprimir sem suporte', dx: 140, dy: -150 },
        { ref: 'a', at: [29, 94, 40], title: 'Duas escoras', text: 'seguram o encosto contra o toque na tela', dx: 170, dy: 40 },
        { ref: 'a', at: [0, 132, 2.5], title: '82 mm de base atrás do celular', text: 'aguenta arrasto de até 1,5 N na tela sem tombar', dx: -430, dy: 20 },
      ],
      keyPos: [160, 260, -200],
    },
  },
  {
    name: 'c3_03_cupom_berco',
    scene: {
      title: 'Cupom de teste do berço do atril',
      subtitle: 'Fatia de 12 mm do berço, cerca de 4 g. Teste o seu celular com capa antes de imprimir o atril inteiro.',
      footer: rodape + ' Arquivo: modelos/c3_atril_mesa/c3_cupom_berco.stl.',
      objects: [{ id: 'k', ...POSE, parts: [{ stl: B + 'c3_cupom_berco.stl', mat: 'pla', color: COR.branco }] }],
      // celular com capa de 11 mm, logo atrás do cupom, para aparecer de perfil
      phones: [{ position: [-44.5, 85.06, -22.19], rotation: [-20, 0, 0], tela: 'verso', L: 160, W: 75, E: 11 }],
      camera: { position: [1500, 150, 2], target: [0, 36, 2], fov: 3.3 },
      labels: [
        { ref: 'k', at: [6, 50, 8], title: 'Canto do berço', text: 'a quina de baixo do celular senta aqui', dx: 170, dy: 50 },
        { ref: 'k', at: [6, 34.6, 17.6], title: 'Aba de 4 mm', text: 'segura a borda do celular', dx: -330, dy: -40 },
        { ref: 'k', at: [6, 56.5, 24], title: 'Encosto a 20°', text: 'mesmo ângulo do atril e do chaveiro', dx: 150, dy: -40 },
        { at: [-7, 62, -12], title: 'Celular com capa de 11 mm', text: 'o berço aceita até 14 mm', dx: 150, dy: -150 },
      ],
      shadowOpacity: 0.10,
    },
  },
];
