// Cenas da placa de bancada Manjar do Porto (clientes/manjar_do_porto).
// As STLs de render já vêm montadas: frente em pé no rasgo da base, inclinada 12°.
// Uso: node render/rodar.cjs render/cenas_manjar.cjs clientes/manjar_do_porto/prints   (servidor local na porta 8765)
const M = '../clientes/manjar_do_porto/stl/montada_so_para_render/';
const COR = { preto: '#17171a', branco: '#efece4', amarelo: '#e9b92e', cinza: '#7a7872' };
const CENTRO = [0, 30, 70];

const partes = [
  { stl: M + 'frente_branco_face.stl', mat: 'pla', color: COR.branco },
  { stl: M + 'frente_branco_miolo.stl', mat: 'pla', color: COR.branco },
  { stl: M + 'frente_preto.stl', mat: 'pla', color: COR.preto },
  { stl: M + 'frente_amarelo.stl', mat: 'pla', color: COR.amarelo },
  { stl: M + 'frente_cinza.stl', mat: 'pla', color: COR.cinza },
  { stl: M + 'base_preto.stl', mat: 'pla', color: COR.preto },
];
const rodape = 'Render do modelo 3D (CadQuery + three.js). Cor e brilho reais dependem do filamento.';
const objeto = { id: 'p', center: CENTRO, parts: partes };
const LUZ = { groundY: -CENTRO[2], envIntensity: 0.55 };   // chão na altura da mesa (z = 0 do modelo)

module.exports = [
  {
    name: 'manjar_34',
    scene: {
      title: 'Placa de bancada Manjar do Porto',
      subtitle: '110 x 150 mm na frente, base de 124 x 60 mm. Logo em preto, amarelo e cinza embutida na frente; ' +
                'a tag NFC fica atrás do símbolo do celular.',
      footer: rodape,
      ...LUZ,
      objects: [objeto],
      camera: { position: [-150, 70, 360], target: [0, 4, 0], fov: 30 },
    },
  },
  {
    name: 'manjar_frente',
    scene: {
      title: 'Frente',
      subtitle: 'Impressa de frente para a placa texturizada: a cor fica rente, só nas 3 primeiras camadas.',
      footer: rodape,
      ...LUZ,
      objects: [objeto],
      camera: { position: [0, 40, 400], target: [0, 8, 0], fov: 27 },
    },
  },
  {
    name: 'manjar_verso',
    scene: {
      title: 'Verso e base',
      subtitle: 'Rebaixo redondo de 26 mm para colar a tag NFC; base preta com rasgo inclinado 12° para trás.',
      footer: rodape,
      ...LUZ,
      objects: [objeto],
      camera: { position: [200, 120, -420], target: [0, -8, 0], fov: 30 },
    },
  },
];
