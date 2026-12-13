// Placa Manjar do Porto: imagens para o cliente, sem título, medida nem texto técnico.
// Uso: node render/rodar.cjs render/cenas_manjar_cliente.cjs clientes/manjar_do_porto/para_cliente
const r3 = require('./cenas_manjar_trofeus.cjs');
const r4 = require('./cenas_manjar_rodada4.cjs');

function limpa(cena, nome) {
  const s = { ...cena.scene, title: '', subtitle: '', footer: '' };
  return { ...cena, name: nome, scene: s };
}
const pega = (lista, n) => lista.find(c => c.name === n);

module.exports = [
  limpa(pega(r3, 'leme_34'), '1_leme'),
  limpa(pega(r4, 'ancora_34'), '2_ancora_e_mar'),
  limpa(pega(r4, 'leme_gira_34'), '3_leme_que_gira'),
];
