// Cenas do conceito 2: chaveiro que vira suporte (paisagem)
const B = '../modelos/c2_chaveiro_suporte/';
const COR = {
  preto: '#1b1b1d', branco: '#ebe8e1', marinho: '#1d2f55', ouro: '#d8b25a', simbolo_branco: '#f4f2ec',
  tag: '#3a7bd5',
};

function chaveiro(v, corpo, simbolo, o = {}) {
  const partes = [
    { stl: B + `c2_${v}_corpo.stl`, mat: 'pla', color: corpo, ...(o.corpo || {}) },
    { stl: B + `c2_${v}_simbolo.stl`, mat: o.matSimbolo || 'silk', color: simbolo, ...(o.simbolo || {}) },
  ];
  if (o.tag) partes.push({ stl: B + `c2_${v}_tag.stl`, mat: 'tag', color: COR.tag, renderOrder: 2 });
  return partes;
}

// Em uso: perfil de pé, u (para trás) vira -Z do mundo, espessura vira X.
// O canto do berço (u=0, v=3) fica na origem do mundo, na altura 3 mm.
const EM_USO = { center: [0, 0, 3], rotation: [90, 90, 0], order: 'YXZ' };
// Celular 160 x 75 x 8 deitado e inclinado 20°, com a quina de trás-de-baixo no canto do berço.
const CELULAR_20 = { position: [0, 39.61, -9.07], rotation: [-20, 0, 90], paisagem: true,
                     L: 160, W: 75, E: 8, titulo: 'Louvor da manhã' };

const rodape = 'Render do modelo 3D (CadQuery + three.js). Medidas e cores a confirmar no teste impresso.';

module.exports = [
  {
    name: 'c2_01_chaveiro_suporte',
    scene: {
      title: 'Conceito 2: chaveiro que vira suporte',
      subtitle: '63 × 39 × 6 mm, cerca de 6 g. Sem dobradiça e sem peça solta: o próprio contorno é o suporte.',
      footer: rodape,
      objects: [{ id: 'c', center: [14, 0, 3], rotation: [90, 30, 0], order: 'YXZ',
                  parts: chaveiro('fe', COR.preto, COR.ouro) }],
      camera: { position: [-70, 78, 175], target: [-2, 17, 0], fov: 25 },
      labels: [
        { ref: 'c', at: [6.2, 19.9, 6], title: 'Encosto a 20°', text: 'o celular senta no canto do "L"; com capa ou sem, o ângulo é o mesmo', dx: -400, dy: -150 },
        { ref: 'c', at: [-7.5, 5.8, 6], title: 'Piso baixo e aba', text: 'a aba segura a borda do celular; o piso a 3 mm da mesa deixa a quina dele servir de apoio', dx: -420, dy: 40 },
        { ref: 'c', at: [16.2, 38.2, 4], title: 'Furo no alto', text: 'pendurada, a peça gira 9°; a cruz já sai girada e fica em pé', dx: 170, dy: -150 },
        { ref: 'c', at: [21, 18.0, 6.6], title: 'Tag NFC embaixo da cruz', text: 'o círculo mostra onde encostar o celular', dx: 170, dy: -130 },
        { ref: 'c', at: [40, 1.0, 6], title: '45 mm de base atrás', text: 'aguenta arrastar o dedo na tela sem tombar, até com celular leve', dx: 130, dy: 40 },
      ],
    },
  },
  {
    name: 'c2_02_em_uso',
    scene: {
      title: 'Em uso: celular deitado, para vídeo e chamada',
      subtitle: 'O chaveiro fica atrás do celular. Na frente só aparece a ponta com a aba.',
      footer: rodape,
      objects: [{ id: 'c', ...EM_USO, parts: chaveiro('fe', COR.preto, COR.ouro) }],
      phones: [CELULAR_20],
      camera: { position: [-150, 120, 255], target: [0, 30, -12], fov: 26 },
      labels: [
        { ref: 'c', at: [-15.5, 6, 3], title: 'Ponta do chaveiro', text: 'a aba segura a borda de baixo do celular', dx: 120, dy: 110 },
        { at: [-80, 3, -6], title: 'Quina do celular perto da mesa', text: 'se ele pender de lado, encosta e para', dx: 40, dy: 45 },
      ],
      keyPos: [-160, 260, 220],
    },
  },
  {
    name: 'c2_03_perfil',
    scene: {
      title: 'De lado: por que ele para em pé',
      subtitle: 'Piso perpendicular ao encosto: o peso empurra o celular para o canto. Não depende de atrito.',
      footer: 'Conta de tombamento em analise/estabilidade_conceitos.py (piso a 3 mm, chaveiro de 5,5 g, celulares de 171 a 235 g).',
      objects: [{ id: 'c', ...EM_USO, parts: chaveiro('fe', COR.preto, COR.ouro) }],
      phones: [CELULAR_20],
      camera: { position: [3000, 40, -10], target: [0, 40, -10], fov: 2.4 },
      labels: [
        { ref: 'c', at: [8.5, 26, 6], title: 'Encosto a 20° da vertical', text: 'o mesmo ângulo para celular fino ou com capa grossa', dx: 120, dy: -170 },
        { ref: 'c', at: [-6, 5.2, 6], title: 'Piso de 14 mm', text: 'cabe celular com capa de até 13 mm', dx: -330, dy: 60 },
        { ref: 'c', at: [21, 14.4, 6.6], title: 'Tag NFC de 25 mm', text: 'dentro da placa, a 1,6 mm da face', dx: 150, dy: -40 },
        { ref: 'c', at: [43, 0.5, 6], title: 'Base de 45 mm atrás do canto', text: 'aguenta 1,5 a 1,9 N; o dedo arrastando faz até 1,2 N', dx: 40, dy: 70 },
      ],
      shadowOpacity: 0.16,
    },
  },
  {
    name: 'c2_04_versoes',
    scene: {
      title: 'Versões: fé e playlist',
      subtitle: 'Mesma peça. Troca a cor da placa e o símbolo das 3 últimas camadas. A tag abre a página de cada linha.',
      footer: rodape,
      objects: [
        { id: 'p', center: [14, 0, 3], position: [-76, 0, 0], rotation: [90, 0, 0], order: 'YXZ', parts: chaveiro('fe', COR.preto, COR.ouro) },
        { id: 'b', center: [14, 0, 3], position: [0, 0, 0], rotation: [90, 0, 0], order: 'YXZ', parts: chaveiro('fe', COR.branco, COR.ouro) },
        { id: 'm', center: [14, 0, 3], position: [76, 0, 0], rotation: [90, 0, 0], order: 'YXZ',
          parts: chaveiro('playlist', COR.marinho, COR.simbolo_branco, { matSimbolo: 'pla' }) },
      ],
      camera: { position: [0, 74, 352], target: [0, 16, 0], fov: 27 },
      names: [
        { ref: 'p', at: [14, -12, 3], text: 'Fé: preto e dourado' },
        { ref: 'b', at: [14, -12, 3], text: 'Fé: branco e dourado' },
        { ref: 'm', at: [14, -12, 3], text: 'Playlist: azul e branco' },
      ],
    },
  },
];
