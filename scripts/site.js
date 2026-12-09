// Comportamento do site: seção ativa, contador do painel, revelação, parallax por camada, menu e formulário. RNCWEB
const secoes = [...document.querySelectorAll('.secao')];
const links = [...document.querySelectorAll('.navegacao a')];
const painel = document.querySelector('.painel');
const contador = painel.querySelector('.painel__contador b');
const trilho = painel.querySelector('.painel__trilho span');
const raiz = document.documentElement;
const semMovimento = matchMedia('(prefers-reduced-motion: reduce)').matches;

const ativar = (secao) => {
    const id = secao.id;
    links.forEach((a) => (a.getAttribute('href') === `#${id}` ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')));
    painel.classList.toggle('painel--visivel', secao.dataset.numero !== '01');
    if (contador.textContent !== secao.dataset.numero) {
        contador.textContent = secao.dataset.numero;
        contador.classList.remove('trocou');
        void contador.offsetWidth; // reinicia a animação da troca
        contador.classList.add('trocou');
    }
};

const revelar = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => e.isIntersecting && e.target.classList.add('visivel'));
}, { threshold: 0.15 });
const atual = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => e.isIntersecting && ativar(e.target));
}, { rootMargin: '-45% 0px -45% 0px' });

secoes.forEach((s) => {
    s.querySelectorAll('[data-revelar]').forEach((el, i) => el.style.setProperty('--ordem', i));
    revelar.observe(s);
    atual.observe(s);
});

let quadroPendente = false;
const aoRolar = () => {
    if (quadroPendente) return;
    quadroPendente = true;
    requestAnimationFrame(() => {
        trilho.style.setProperty('--progresso', Math.min(1, (scrollY + innerHeight) / raiz.scrollHeight).toFixed(4));
        raiz.classList.toggle('rolou', scrollY > 40);
        quadroPendente = false;
    });
};
addEventListener('scroll', aoRolar, { passive: true });
aoRolar();

// parallax só com mouse de verdade; cada camada anda conforme a profundidade definida no CSS
if (!semMovimento && matchMedia('(pointer: fine)').matches) {
    secoes.forEach((s) => {
        s.addEventListener('pointermove', (e) => {
            const r = s.getBoundingClientRect();
            s.style.setProperty('--px', ((e.clientX - r.left) / r.width - 0.5).toFixed(3));
            s.style.setProperty('--py', ((e.clientY - r.top) / r.height - 0.5).toFixed(3));
        });
        s.addEventListener('pointerleave', () => {
            s.style.setProperty('--px', 0);
            s.style.setProperty('--py', 0);
        });
    });
}

// contagem dos números quando a seção de resultados aparece
const contar = (el) => {
    const alvo = Number(el.dataset.contar);
    const molde = el.textContent;
    if (semMovimento) return;
    const inicio = performance.now();
    const passo = (agora) => {
        const k = Math.min(1, (agora - inicio) / 1600);
        const valor = Math.round(alvo * (1 - (1 - k) ** 3));
        el.textContent = molde.replace(/\d+/, valor);
        if (k < 1) requestAnimationFrame(passo);
    };
    requestAnimationFrame(passo);
};
const numeros = new IntersectionObserver((entradas, obs) => {
    entradas.forEach((e) => {
        if (!e.isIntersecting) return;
        e.target.querySelectorAll('[data-contar]').forEach(contar);
        obs.unobserve(e.target);
    });
}, { threshold: 0.4 });
document.querySelectorAll('.resultados').forEach((s) => numeros.observe(s));

// menu do celular
const menu = document.querySelector('.menu');
const fecharMenu = () => {
    raiz.classList.remove('menu-aberto');
    menu.setAttribute('aria-expanded', 'false');
    menu.setAttribute('aria-label', 'Abrir menu');
};
menu.addEventListener('click', () => {
    const abrir = !raiz.classList.contains('menu-aberto');
    raiz.classList.toggle('menu-aberto', abrir);
    menu.setAttribute('aria-expanded', String(abrir));
    menu.setAttribute('aria-label', abrir ? 'Fechar menu' : 'Abrir menu');
});
links.forEach((a) => a.addEventListener('click', fecharMenu));
addEventListener('keydown', (e) => e.key === 'Escape' && fecharMenu());

// formulário: valida e abre o e-mail já escrito; o destino fica em data-destino
const formulario = document.querySelector('.formulario');
const aviso = formulario.querySelector('.formulario__aviso');
formulario.addEventListener('submit', (e) => {
    e.preventDefault();
    let valido = true;
    formulario.querySelectorAll('[required]').forEach((campo) => {
        const ok = campo.checkValidity() && campo.value.trim() !== '';
        campo.setAttribute('aria-invalid', String(!ok));
        valido &&= ok;
    });
    if (!valido) {
        aviso.textContent = 'Preencha nome, e-mail válido e a mensagem.';
        formulario.querySelector('[aria-invalid="true"]').focus();
        return;
    }
    const dados = new FormData(formulario);
    const destino = formulario.dataset.destino;
    if (!destino) {
        aviso.textContent = 'Obrigado! O canal de envio será ativado em breve.';
        return;
    }
    const corpo = `Nome: ${dados.get('nome')}\nE-mail: ${dados.get('email')}\nEmpresa: ${dados.get('empresa') || '-'}\n\n${dados.get('mensagem')}`;
    location.href = `mailto:${destino}?subject=${encodeURIComponent('Agendar uma conversa')}&body=${encodeURIComponent(corpo)}`;
    aviso.textContent = 'Abrindo seu e-mail com a mensagem pronta.';
});
