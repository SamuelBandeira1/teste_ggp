// Conceitos da placa Manjar do Porto, rodada 2 (clientes/manjar_do_porto/conceitos.py).
// As STLs de render já vêm montadas: frente em pé no rasgo da base, inclinada 12°.
// Uso: node render/rodar.cjs render/cenas_manjar_conceitos.cjs clientes/manjar_do_porto/conceitos/prints
const COR = { preto: '#17171a', branco: '#efece4', amarelo: '#e9b92e', cinza: '#8a8882' };
const fs = require('fs');
const path = require('path');

function partes(nome) {
  const pasta = path.join(__dirname, '..', 'clientes', 'manjar_do_porto', 'conceitos', nome, 'montada_so_para_render');
  return fs.readdirSync(pasta).filter(f => f.endsWith('.stl')).map(f => {
    const cor = Object.keys(COR).find(c => f.includes(c));
    return { stl: `../clientes/manjar_do_porto/conceitos/${nome}/montada_so_para_render/${f}`, mat: 'pla', color: COR[cor] };
  });
}

const Z = 80;                                   // altura do centro da cena (mesma para todas)
const LUZ = { groundY: -Z, envIntensity: 0.5 };
const rodape = 'Render do modelo 3D (CadQuery + trimesh + three.js). Cor e brilho reais dependem do filamento.';
const obj = (nome, x = 0, y = 32) => ({ id: nome, center: [0, y, Z], position: [x, 0, 0], parts: partes(nome) });

module.exports = [
  {
    name: 'conceitos_lado_a_lado',
    viewport: { width: 1800, height: 1000 },
    scene: {
      title: 'Três caminhos para a placa do Manjar do Porto',
      subtitle: 'Fundo preto com a logo invertida. Da esquerda para a direita: arco padrão (cor rente), ' +
                'arco premium (logo em relevo amarelo e borda chanfrada) e medalhão recortado na silhueta da logo.',
      footer: rodape,
      ...LUZ,
      objects: [obj('arco_padrao', -215), obj('arco_premium', 0), obj('medalhao', 220, 36)],
      names: [
        { text: 'Arco padrão', at: [0, -10, -6], ref: 'arco_padrao' },
        { text: 'Arco premium', at: [0, -10, -6], ref: 'arco_premium' },
        { text: 'Medalhão', at: [0, -10, -6], ref: 'medalhao' },
      ],
      camera: { position: [-60, 95, 720], target: [0, 0, 0], fov: 36 },
    },
  },
  {
    name: 'arco_padrao_34',
    scene: {
      title: 'Arco padrão',
      subtitle: '130 x 167 mm. Logo, aviso e moldura em amarelo rente ao preto, impressos de face para a ' +
                'placa texturizada. Tag colada atrás do ícone, com 3 mm de plástico na frente.',
      footer: rodape, ...LUZ,
      objects: [obj('arco_padrao')],
      camera: { position: [-160, 70, 400], target: [0, 4, 0], fov: 30 },
    },
  },
  {
    name: 'arco_premium_34',
    scene: {
      title: 'Arco premium',
      subtitle: 'Mesmo arco, com a logo em relevo amarelo de 1,6 mm, borda chanfrada e a tag presa dentro da ' +
                'peça. Base com duas ondas amarelas no topo.',
      footer: rodape, ...LUZ,
      objects: [obj('arco_premium')],
      camera: { position: [-160, 70, 400], target: [0, 4, 0], fov: 30 },
    },
  },
  {
    name: 'arco_premium_relevo',
    scene: {
      title: 'Arco premium: o relevo de perto',
      subtitle: 'Luz rasante mostra a altura da logo. Entre o anel e as letras fica um vão preto de 0,7 mm.',
      footer: rodape, ...LUZ, keyPos: [-260, 60, 120],
      objects: [obj('arco_premium')],
      camera: { position: [-150, 75, 250], target: [0, 30, 0], fov: 30 },
    },
  },
  {
    name: 'medalhao_34',
    scene: {
      title: 'Medalhão',
      subtitle: 'Recortado na silhueta da logo, Ø 150 mm com a ponta do risco saindo à esquerda. Relevo em duas ' +
                'alturas: anéis e risco a 1,2 mm, chapéu e "Manjar" a 2,4 mm. Base com o aviso do NFC e uma onda.',
      footer: rodape, ...LUZ,
      objects: [obj('medalhao', 0, 36)],
      camera: { position: [-170, 95, 400], target: [0, 0, 0], fov: 30 },
    },
  },
  {
    name: 'medalhao_frente',
    scene: {
      title: 'Medalhão de frente',
      subtitle: 'O ícone amarelo marca onde encostar: a tag fica presa atrás dele, no vão entre o risco e o anel.',
      footer: rodape, ...LUZ,
      objects: [obj('medalhao', 0, 36)],
      camera: { position: [0, 60, 430], target: [0, 4, 0], fov: 29 },
    },
  },
  {
    name: 'medalhao_relevo',
    scene: {
      title: 'Medalhão: o relevo de perto',
      subtitle: 'Três alturas: o fundo preto, os anéis e o risco (1,2 mm) e o chapéu com "Manjar" (2,4 mm).',
      footer: rodape, ...LUZ, keyPos: [-260, 80, 120],
      objects: [obj('medalhao', 0, 36)],
      camera: { position: [-150, 75, 250], target: [-5, 25, 0], fov: 30 },
    },
  },
  {
    name: 'medalhao_base',
    scene: {
      title: 'Base do medalhão vista de cima',
      subtitle: 'Aviso e onda em amarelo nas 3 últimas camadas da base. A aba do medalhão entra 10 mm no rasgo.',
      footer: rodape, ...LUZ,
      objects: [obj('medalhao', 0, 36)],
      camera: { position: [0, 330, 250], target: [0, -40, -20], fov: 32 },
    },
  },
];
