// Placa Manjar do Porto, rodada 3: peças de pé com cara de troféu (clientes/manjar_do_porto/trofeus.py).
// Uso: node render/rodar.cjs render/cenas_manjar_trofeus.cjs clientes/manjar_do_porto/trofeus/prints
const COR = { preto: '#17171a', branco: '#efece4', amarelo: '#e9b92e' };
const fs = require('fs');
const path = require('path');

function partes(nome) {
  const pasta = path.join(__dirname, '..', 'clientes', 'manjar_do_porto', 'trofeus', nome, 'montada_so_para_render');
  return fs.readdirSync(pasta).filter(f => f.endsWith('.stl')).map(f => {
    const cor = Object.keys(COR).find(c => f.includes(c));
    return { stl: `../clientes/manjar_do_porto/trofeus/${nome}/montada_so_para_render/${f}`, mat: 'pla', color: COR[cor] };
  });
}

const Z = 110;
const LUZ = { groundY: -Z, envIntensity: 0.5 };
const rodape = 'Render do modelo 3D (CadQuery + trimesh + three.js). Cor e brilho reais dependem do filamento.';
const obj = (nome, x = 0) => ({ id: nome, center: [0, 40, Z], position: [x, 0, 0], parts: partes(nome) });

module.exports = [
  {
    name: 'trofeus_lado_a_lado',
    viewport: { width: 1800, height: 1100 },
    scene: {
      title: 'Manjar do Porto: placa de bancada com cara de troféu',
      subtitle: 'Louro e talheres (cozinha) e leme (Porto). Contorno de cor em volta de tudo, logo em relevo, ' +
                'placa "CARDÁPIO" com o ícone do NFC e pedestal em dois degraus com filete.',
      footer: rodape, ...LUZ,
      objects: [obj('louro', -130), obj('leme', 135)],
      camera: { position: [-40, 120, 760], target: [0, 10, 0], fov: 34 },
    },
  },
  {
    name: 'louro_34',
    viewport: { width: 1400, height: 1200 },
    scene: {
      title: 'Louro e talheres',
      subtitle: '177 x 198 mm de frente, 212 mm de pé. Folha de louro dos dois lados, garfo e colher cruzados atrás ' +
                'e o chapéu saindo do anel. Contorno e filetes em amarelo.',
      footer: rodape, ...LUZ,
      objects: [obj('louro')],
      camera: { position: [-200, 110, 480], target: [0, 10, 0], fov: 32 },
    },
  },
  {
    name: 'louro_detalhe',
    viewport: { width: 1400, height: 1200 },
    scene: {
      title: 'Louro: os níveis de relevo',
      subtitle: 'Contorno amarelo (2 mm), corpo preto (2 mm), louro e anéis (+1,2 mm), "Manjar", chapéu e "CARDÁPIO" (+2,4 mm).',
      footer: rodape, ...LUZ, keyPos: [-260, 80, 140],
      objects: [obj('louro')],
      camera: { position: [-220, 80, 330], target: [-10, 25, 0], fov: 32 },
    },
  },
  {
    name: 'leme_34',
    viewport: { width: 1400, height: 1200 },
    scene: {
      title: 'Leme',
      subtitle: '197 x 210 mm de frente, 225 mm de pé. Leme de barco atrás do anel com os pinos para fora, faixa ' +
                '"CARDÁPIO" e duas ondas. Contorno e filetes em branco, leme em amarelo.',
      footer: rodape, ...LUZ,
      objects: [obj('leme')],
      camera: { position: [-200, 110, 480], target: [0, 10, 0], fov: 32 },
    },
  },
  {
    name: 'leme_frente',
    viewport: { width: 1400, height: 1200 },
    scene: {
      title: 'Leme de frente',
      subtitle: 'A tag fica presa atrás do ícone do celular, com no máximo 1,4 mm de plástico na frente.',
      footer: rodape, ...LUZ,
      objects: [obj('leme')],
      camera: { position: [0, 50, 520], target: [0, 5, 0], fov: 30 },
    },
  },
];
