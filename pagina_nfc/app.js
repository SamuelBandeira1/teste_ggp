// Página do chaveiro Bíblia NFC. Sem framework e sem rastreador.
// Cada tag grava um endereço fixo (ex.: dominio/t/batizado-miguel), que leva a esta página com ?l=<lote>.
// O que cada lote mostra fica em lotes.json; os versículos, em versiculos.json (gerado por gerar_versiculos.py).
(function () {
  'use strict';

  var RESERVA = [{ ref: 'Salmos 23:1', texto: 'O SENHOR é meu pastor, nada me faltará.' }];
  var conteudo = document.getElementById('conteudo');
  var aviso = document.getElementById('aviso');
  var falando = false;

  function lote() {
    var q = new URLSearchParams(location.search).get('l');
    if (q) return q;
    var m = location.pathname.match(/\/t\/([\w-]+)/);
    return m ? m[1] : 'dia';
  }

  function chaveData(d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }

  // mesmo versículo para todo mundo no mesmo dia (dá para comentar e mandar no grupo);
  // a ordem é embaralhada por um passo fixo, para não seguir a ordem dos livros
  function indiceDoDia(n, d) {
    var dias = Math.floor((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(2026, 0, 1)) / 86400000);
    var passo = 37;                      // primo com o tamanho do banco: passa por todos antes de repetir
    while (mdc(passo, n) !== 1) passo++;
    return (((dias * passo) % n) + n) % n;
  }
  function mdc(a, b) { return b ? mdc(b, a % b) : a; }

  function dataPorExtenso(d) {
    var t = new Intl.DateTimeFormat('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' }).format(d);
    return t.charAt(0).toUpperCase() + t.slice(1);
  }

  function sequencia(hoje) {
    try {
      var ontem = new Date(hoje); ontem.setDate(hoje.getDate() - 1);
      var ultimo = localStorage.getItem('bnfc_ultimo');
      var seq = parseInt(localStorage.getItem('bnfc_seq') || '0', 10);
      if (ultimo === chaveData(hoje)) return seq || 1;
      seq = ultimo === chaveData(ontem) ? seq + 1 : 1;
      localStorage.setItem('bnfc_ultimo', chaveData(hoje));
      localStorage.setItem('bnfc_seq', String(seq));
      return seq;
    } catch (e) { return 1; }
  }

  function mostrarAviso(texto) {
    aviso.textContent = texto;
    aviso.hidden = false;
    clearTimeout(mostrarAviso.t);
    mostrarAviso.t = setTimeout(function () { aviso.hidden = true; }, 3500);
  }

  function linkZap(v) {
    var url = location.origin + location.pathname + '?l=dia';
    var texto = '“' + v.texto + '”\n— ' + v.ref + '\n\nPalavra de hoje: ' + url;
    return 'https://wa.me/?text=' + encodeURIComponent(texto);
  }

  function ouvir(v, botao) {
    var rotulo = botao.querySelector('span');
    if (falando) { speechSynthesis.cancel(); return; }
    var fala = new SpeechSynthesisUtterance(v.texto.replace(/SENHOR/g, 'Senhor') + '. ' + v.ref.replace(':', ', versículo '));
    fala.lang = 'pt-BR';
    fala.rate = 0.95;
    fala.onstart = function () { falando = true; rotulo.textContent = 'Parar'; };
    fala.onend = fala.onerror = function () { falando = false; rotulo.textContent = 'Ouvir'; };
    speechSynthesis.speak(fala);
  }

  // bloco "Palavra de hoje", usado em todos os modos
  function blocoPalavra(banco, opcoes) {
    var hoje = new Date();
    var no = document.getElementById('t-palavra').content.firstElementChild.cloneNode(true);
    var atual = banco[indiceDoDia(banco.length, hoje)];
    var campo = function (nome) { return no.querySelector('[data-campo="' + nome + '"]'); };

    function mostrar(v) {
      atual = v;
      campo('texto').textContent = v.texto;
      campo('ref').textContent = v.ref;
      no.querySelector('[data-acao="zap"]').href = linkZap(v);
      var q = no.querySelector('.versiculo');
      q.classList.remove('troca'); void q.offsetWidth; q.classList.add('troca');
    }

    campo('data').textContent = dataPorExtenso(hoje);
    if (opcoes.pequeno) no.querySelector('.versiculo').classList.add('pequeno');
    if (opcoes.semData) campo('data').remove();
    mostrar(atual);
    no.querySelector('.versiculo').classList.remove('troca');

    var seq = opcoes.semSequencia ? 0 : sequencia(hoje);
    if (seq >= 2) { campo('sequencia').hidden = false; campo('sequencia').textContent = seq + ' dias seguidos com a Palavra'; }

    var botaoOuvir = no.querySelector('[data-acao="ouvir"]');
    if ('speechSynthesis' in window) {
      botaoOuvir.hidden = false;
      botaoOuvir.addEventListener('click', function () { ouvir(atual, botaoOuvir); });
    }
    no.querySelector('[data-acao="outro"]').addEventListener('click', function () {
      if (falando) speechSynthesis.cancel();
      var i;
      do { i = Math.floor(Math.random() * banco.length); } while (banco.length > 1 && banco[i] === atual);
      mostrar(banco[i]);
    });
    return no;
  }

  function el(tag, classe, texto) {
    var e = document.createElement(tag);
    if (classe) e.className = classe;
    if (texto) e.textContent = texto;
    return e;
  }

  var ICONES = {
    youtube: '<path d="M10 8.5v7l6-3.5-6-3.5zM21 12c0 2.6-.3 4.3-.6 5.1-.3.8-1 1.3-1.8 1.5C17.2 19 12 19 12 19s-5.2 0-6.6-.4c-.8-.2-1.5-.7-1.8-1.5C3.3 16.3 3 14.6 3 12s.3-4.3.6-5.1c.3-.8 1-1.3 1.8-1.5C6.8 5 12 5 12 5s5.2 0 6.6.4c.8.2 1.5.7 1.8 1.5.3.8.6 2.5.6 5.1z"/>',
    oracao: '<path d="M12 2l1.8 6.2L20 10l-6.2 1.8L12 18l-1.8-6.2L4 10l6.2-1.8z"/>',
    whatsapp: '<path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z"/>',
    pix: '<path d="M12 2l4.5 4.5-3 3-1.5-1.5-1.5 1.5-3-3zM2 12l4.5-4.5 3 3L8 12l1.5 1.5-3 3zm20 0l-4.5 4.5-3-3L16 12l-1.5-1.5 3-3zM12 22l-4.5-4.5 3-3 1.5 1.5 1.5-1.5 3 3z"/>',
    mapa: '<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>',
    fotos: '<path d="M4 5h4l2-2h4l2 2h4v14H4zm8 3a5 5 0 1 0 0 10 5 5 0 0 0 0-10z"/>'
  };

  function item(rotulo, icone, aoTocar) {
    var b = el('button', 'item');
    b.type = 'button';
    b.innerHTML = '<span class="icone"><svg viewBox="0 0 24 24" aria-hidden="true">' + ICONES[icone] + '</svg></span>';
    b.appendChild(el('span', '', rotulo));
    var s = el('span', 'seta', '›'); s.setAttribute('aria-hidden', 'true'); b.appendChild(s);
    b.addEventListener('click', aoTocar);
    return b;
  }

  function versiculoPorRef(banco, ref) {
    for (var i = 0; i < banco.length; i++) if (banco[i].ref === ref) return banco[i];
    return null;
  }

  function modoLembranca(cfg, banco) {
    var s = el('section', 'lembranca');
    s.appendChild(el('p', 'evento', cfg.evento));
    s.appendChild(el('h1', 'nome', cfg.nome));
    if (cfg.data) s.appendChild(el('p', 'data-evento', cfg.data));
    var orn = el('div', 'ornamento');
    orn.innerHTML = '<svg viewBox="0 0 20 30" aria-hidden="true"><path d="M8 0h4v9h8v4h-8v17H8V13H0V9h8z"/></svg>';
    s.appendChild(orn);
    if (cfg.recado) s.appendChild(el('p', 'recado', '“' + cfg.recado + '”'));
    if (cfg.assinatura) s.appendChild(el('p', 'assinatura', cfg.assinatura));
    var v = versiculoPorRef(banco, cfg.versiculo) || cfg.versiculoTexto;
    if (v) {
      var c = el('div', 'cartao');
      c.appendChild(el('p', 'cartao-titulo', cfg.versiculoTitulo || 'Versículo escolhido pela família'));
      var q = el('blockquote', 'versiculo pequeno');
      q.appendChild(el('p', '', v.texto));
      q.appendChild(el('cite', '', v.ref));
      c.appendChild(q);
      s.appendChild(c);
    }
    if (cfg.fotos) {
      s.appendChild(item('Ver as fotos do dia', 'fotos', function () {
        if (cfg.demo) mostrarAviso('Na versão da família, abre o álbum de fotos do evento.');
        else window.open(cfg.fotos, '_blank', 'noopener');
      }));
    }
    conteudo.appendChild(s);
    if (cfg.palavraDoDia === false) return;      // a família pode deixar só a lembrança
    conteudo.appendChild(el('hr', 'separador'));
    conteudo.appendChild(blocoPalavra(banco, { pequeno: true, semSequencia: cfg.sequencia === false }));
  }

  function modoIgreja(cfg, banco) {
    document.getElementById('capa-titulo').textContent = cfg.nome.toUpperCase();
    document.getElementById('capa-titulo').style.fontSize = cfg.nome.length > 12 ? '26px' : '';
    document.getElementById('capa-sub').remove();
    document.querySelector('.capa-cruz').insertAdjacentElement('afterend', el('p', 'capa-saudacao', cfg.saudacao));
    if (cfg.logo) {                               // logo da igreja no lugar da cruz
      var logo = el('img', 'capa-logo'); logo.src = cfg.logo; logo.alt = 'Logo da ' + cfg.nome;
      document.querySelector('.capa-cruz').replaceWith(logo);
    }

    conteudo.appendChild(blocoPalavra(banco, { pequeno: true, semSequencia: cfg.sequencia === false }));
    conteudo.appendChild(el('hr', 'separador'));

    var c = el('div', 'cartao');
    c.appendChild(el('p', 'cartao-titulo', 'Cultos'));
    var ul = el('ul', 'cultos');
    cfg.cultos.forEach(function (x) {
      var li = el('li');
      li.appendChild(el('b', '', x[0]));
      li.appendChild(el('span', '', x[1]));
      ul.appendChild(li);
    });
    c.appendChild(ul);
    conteudo.appendChild(c);

    var lista = el('div', 'lista');
    cfg.links.forEach(function (x) {
      lista.appendChild(item(x.rotulo, x.icone, function () {
        if (cfg.demo) mostrarAviso(x.demo);
        else if (x.copiar) navigator.clipboard.writeText(x.copiar).then(function () { mostrarAviso('Chave Pix copiada.'); });
        else window.open(x.url, '_blank', 'noopener');
      }));
    });
    conteudo.appendChild(lista);
  }

  function iniciar(lotes, banco) {
    var cfg = lotes[lote()] || lotes.dia || { modo: 'dia' };
    if (cfg.demo) document.getElementById('rodape-demo').hidden = false;
    if (cfg.marca === false) document.querySelector('.rodape .marca').remove();   // igreja sem a marca do vendedor
    if (cfg.titulo) document.title = cfg.titulo;
    if (cfg.modo === 'lembranca') modoLembranca(cfg, banco);
    else if (cfg.modo === 'igreja') modoIgreja(cfg, banco);
    else conteudo.appendChild(blocoPalavra(banco, { semSequencia: cfg.sequencia === false }));
  }

  function json(url) {
    return fetch(url).then(function (r) { if (!r.ok) throw new Error(url); return r.json(); });
  }

  Promise.all([json('lotes.json'), json('versiculos.json')])
    .then(function (r) { iniciar(r[0], r[1].length ? r[1] : RESERVA); })
    .catch(function () { iniciar({ dia: { modo: 'dia' } }, RESERVA); });
})();
