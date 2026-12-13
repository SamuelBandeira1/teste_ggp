// Placa Manjar do Porto, rodada 4: âncora e mar; leme que gira (clientes/manjar_do_porto/rodada4.py).
// Uso: node render/rodar.cjs render/cenas_manjar_rodada4.cjs clientes/manjar_do_porto/rodada4/prints
const COR = { preto: '#17171a', branco: '#efece4', amarelo: '#e9b92e', azul: '#2c64ad' };
const fs = require('fs');
const path = require('path');

function partes(nome, sub = 'montada_so_para_render') {
  const pasta = path.join(__dirname, '..', 'clientes', 'manjar_do_porto', 'rodada4', nome, sub);
  return fs.readdirSync(pasta).filter(f => f.endsWith('.stl')).map(f => {
    const cor = Object.keys(COR).find(c => f.includes(c));
    return { stl: `../clientes/manjar_do_porto/rodada4/${nome}/${sub}/${f}`, mat: 'pla', color: COR[cor] };
  });
}

const Z = 120;
const LUZ = { groundY: -Z, envIntensity: 0.5 };
const rodape = 'Render do modelo 3D (CadQuery + trimesh + three.js). Cor e brilho reais dependem do filamento.';
const obj = (nome, x = 0, sub) => ({ id: nome + (sub || ''), center: [0, 40, Z], position: [x, 0, 0], parts: partes(nome, sub) });

module.exports = [
  {
    name: 'rodada4_lado_a_lado',
    viewport: { width: 1800, height: 1150 },
    scene: {
      title: 'Manjar do Porto: até onde dá para levar o leme',
      subtitle: 'Âncora e mar (quatro cores, a cena do porto) e leme que gira (peça separada, gira na mão). ' +
                'Os dois com a plaqueta "MANJAR DO PORTO" no pedestal.',
      footer: rodape, ...LUZ,
      objects: [obj('ancora', -135), obj('leme_gira', 135)],
      camera: { position: [-40, 130, 800], target: [0, 20, 0], fov: 34 },
    },
  },
  {
    name: 'ancora_34',
    viewport: { width: 1400, height: 1250 },
    scene: {
      title: 'Âncora e mar',
      subtitle: '203 x 237 mm de frente, 256 mm de pé. Âncora pendurada na corda embaixo da faixa, mar em azul ' +
                'com crista branca, plaqueta com o nome no pedestal.',
      footer: rodape, ...LUZ,
      objects: [obj('ancora')],
      camera: { position: [-210, 120, 510], target: [0, 15, 0], fov: 32 },
    },
  },
  {
    name: 'ancora_detalhe',
    viewport: { width: 1400, height: 1200 },
    scene: {
      title: 'Âncora e mar: corda, âncora e plaqueta',
      subtitle: 'Corda em gomos brancos (+1,2 mm), âncora no nível mais alto (+2,4 mm), mar em azul. ' +
                'A plaqueta entra num rebaixo de 0,6 mm na frente do degrau.',
      footer: rodape, ...LUZ, keyPos: [-260, 60, 160],
      objects: [obj('ancora')],
      camera: { position: [-210, 0, 540], target: [0, 5, 0], fov: 32 },
    },
  },
  {
    name: 'leme_gira_34',
    viewport: { width: 1400, height: 1250 },
    scene: {
      title: 'Leme que gira',
      subtitle: '197 x 213 mm de frente, 233 mm de pé. O leme é uma peça só, amarela, atrás do emblema; ' +
                'gira num cubo colado no verso. Não encosta na base em nenhuma posição.',
      footer: rodape, ...LUZ,
      objects: [obj('leme_gira')],
      camera: { position: [-230, 120, 490], target: [0, 10, 0], fov: 32 },
    },
  },
  {
    name: 'leme_gira_explodida',
    viewport: { width: 1500, height: 1200 },
    scene: {
      title: 'Leme que gira: as peças separadas',
      subtitle: 'Frente (emblema, faixa e ondas), leme com furo de 36 mm, cubo com eixo de 35,2 mm e aba atrás. ' +
                'O pino do cubo cola num furo do verso da frente; o leme fica solto entre os dois, com 0,3 mm de vão.',
      footer: rodape, ...LUZ, keyPos: [300, 160, -260],
      objects: [obj('leme_gira', 0, 'explodida_so_para_render')],
      camera: { position: [430, 150, -360], target: [0, 20, -40], fov: 34 },
    },
  },
];
