# Porto Secreto, site afiliado (v1)

Site estático puro HTML/CSS, sem frameworks e sem JavaScript. Mobile-first.
Público: visitantes do Porto. Monetização prevista: afiliados Civitatis e
GetYourGuide. Estado a 2026-12-17: construído localmente, **não publicado**.

## Estrutura

```
site/
  index.html                      Página inicial, lista de guias
  cruzeiro-6-pontes/index.html    Guia: cruzeiro das 6 pontes
  tour-douro/index.html           Guia: tour ao Douro
  livraria-lello-bilhetes/index.html  Guia: bilhetes Livraria Lello
  porto-em-2-dias/index.html      Guia: roteiro de 2 dias
  free-tour-porto/index.html      Guia: free tour
  sobre/index.html                Sobre o projeto
  transparencia/index.html        Disclosure de afiliado e privacidade
  assets/style.css                CSS único (design editorial, fontes locais)
  sitemap.xml / robots.txt        Domínio placeholder, ver abaixo
```

URLs limpas em pastas (`/cruzeiro-6-pontes/`). Ligações internas relativas,
por isso o site funciona em qualquer domínio ou subpasta sem alterações.

## Domínio placeholder

Canonical, Open Graph, `sitemap.xml` e `robots.txt` usam
`https://www.portosecreto.pt` como placeholder. Quando houver domínio real,
substituir em todos os ficheiros:

```bash
grep -rl "www.portosecreto.pt" . | xargs sed -i "s/www.portosecreto.pt/DOMINIO_REAL/g"
```

## Onde meter os IDs de afiliado

Os botões de reserva são placeholders: `href="#"` com
`data-affiliate="civitatis"` ou `data-affiliate="getyourguide"` e um
comentário `<!-- TODO afiliado: ... -->` por cima de cada um. Para ativar:

1. **Civitatis**: depois do registo e aprovação, cada link de produto leva
   o parâmetro `?aid=NUMERO_DE_AFILIADO`. Substituir o `href="#"` dos
   botões `data-affiliate="civitatis"` pelo URL do produto com esse
   parâmetro. Manter `rel="sponsored noopener"`.
2. **GetYourGuide**: depois do registo no Partner Program, usar os links
   gerados no painel de parceiro (incluem o `partner_id`). Substituir os
   botões `data-affiliate="getyourguide"`.
3. Encontrar todos os placeholders: `grep -rn "TODO afiliado" .`

Exceção: o botão da Livraria Lello aponta para a bilheteira oficial
(venda direta, sem afiliado conhecido). Se surgir produto de afiliado
com a Lello, trocar seguindo o comentário TODO nessa página.

O disclosure de afiliado está visível no topo de cada guia e na página
`/transparencia/`. Não remover: é exigência legal e das plataformas.

## Como publicar no GitHub Pages (quando o João aprovar)

1. Criar repositório público no GitHub (ex.: `porto-secreto-site`) e
   enviar o conteúdo desta pasta para a raiz do branch `main`.
2. No repositório: Settings, Pages, Source: `main` / root. O site fica em
   `https://UTILIZADOR.github.io/porto-secreto-site/`.
3. Com domínio próprio: criar ficheiro `CNAME` na raiz com o domínio,
   apontar DNS (registos A do GitHub Pages ou CNAME para
   `UTILIZADOR.github.io`) e ativar "Enforce HTTPS".
4. Antes de publicar: substituir o domínio placeholder (acima) e rever
   preços dos guias, atualizando a data de verificação.

Nota: a Civitatis exige site de viagens a funcionar e não aceita só
redes sociais, por isso o site deve estar online antes da candidatura.

## Checklist do que falta

- [ ] João aprovar a v1 e decidir domínio (compra dele, cerca de 10€/ano)
- [ ] Publicar no GitHub Pages (só depois da aprovação)
- [ ] Substituir domínio placeholder em canonical/OG/sitemap/robots
- [ ] João registar-se na Civitatis (dados fiscais e IBAN dele) e na
      GetYourGuide Partner Program
- [ ] Inserir links de afiliado reais nos botões placeholder
- [ ] Google Search Console: verificar propriedade e submeter sitemap
- [ ] Analytics simples e anónimo (ex.: Plausible ou GoatCounter);
      atualizar `/transparencia/` antes de ativar
- [ ] Ligar o link da bio do Instagram @porto.secreto.pt ao site
- [ ] Versão em inglês dos guias (visitantes estrangeiros são o maior
      mercado de tours) e novos guias semanais
- [ ] Rever preços mensalmente e atualizar datas de verificação

## Fontes de preços usadas (verificadas a 2026-12-17)

Cruzeiro das 6 pontes:
- https://www.civitatis.com/pt/porto/cruzeiro-seis-pontes/ (20€ Ribeira)
- https://www.civitatis.com/pt/vila-nova-de-gaia/cruzeiro-seis-pontes-gaia/ (18€ Gaia)
- https://www.cruzeiros-douro.pt/pt/cruzeiros-1-dia/cruzeiro-6-pontes (18€/20€ adulto, 9€/10€ criança, 10% online)
- https://www.douroacima.pt/pt/cruzeiro-no-douro-pt/ (20€ adulto, 10€ criança)

Tour ao Douro:
- https://www.civitatis.com/pt/porto/tour-regiao-douro/ (85€ dia inteiro)
- https://www.getyourguide.com/pt-pt/porto-l151/porto-visita-as-vinhas-do-vale-do-douro-com-almoco-e-cruzeiro-fluvial-t441638/ (desde 95€)

Livraria Lello:
- https://livrarialello.pt/faqs/ (15,95€ dedutível, horários)
- https://tickets.livrarialello.pt/pt/ (modalidades e preços)
- https://livrarialello.pt/en/terms-and-conditions/ (regras)

Porto em 2 dias:
- https://www.torredosclerigos.pt/bilheteira/ (10€, 09h00-19h00)
- https://palaciodabolsa.com/turismo/ (14€, visita guiada)
- https://www.diocese-porto.pt/pt/catedral-do-porto/ (horários da Sé; preço divergente entre fontes oficiais, não publicado)
- https://ordemsaofranciscoporto.pt/igrejas/ (horários; preço não publicado no site oficial)
- https://gaiacablecar.com/pt/precos-horarios/ (7€/10€ adulto)
- https://andante.pt/noticias/tarifario-andante-mantem-o-valor-dos-passes-em-2026/ (Z4 aeroporto-centro 2,30€)

Free tour:
- https://www.civitatis.com/pt/porto/free-tours/
- https://www.civitatis.com/blog/pt-br/que-e-free-tour/ (gorjeta habitual 10€ a 20€ na Europa)

Preços deliberadamente NÃO publicados por não serem verificáveis em
fonte oficial aberta a 2026-12-17: bilhete da Sé/claustro (fontes
oficiais divergem, 3€ vs 4€), bilhete da Igreja de São Francisco,
preço de criança do cruzeiro nas plataformas, visitas fora de horas
na Livraria Lello.

## Design e fotografias (redesenho 2026-12-17)

Identidade azul-marinho `#12263A`, areia `#E8DCC3` e terracota `#C96F4A`.
Tipografia Fraunces (títulos) e Inter (texto), fontes variáveis alojadas
localmente em `assets/fonts/` (licença SIL OFL), sem pedidos externos.
Sem JavaScript. Fotografias reais com licença livre, descarregadas para
`assets/img/` em WebP (1600px e 900px, com `srcset`), nunca hotlink:

- `hero-ribeira.webp`: ponte D. Luís I e Ribeira. Dale Cruse, CC BY 4.0.
  https://commons.wikimedia.org/wiki/File:Ponte_de_Dom_Lu%C3%ADs_I_and_Ribeira,_Porto_(54795128175).jpg
- `cruzeiro-6-pontes.webp`: barcos rabelos e ponte D. Luís I. Matt Kieffer,
  CC BY-SA 2.0.
  https://commons.wikimedia.org/wiki/File:Boats_and_buildings_along_the_Douro_River,_Porto_(38250082391).jpg
- `tour-douro.webp`: vinhas em socalcos do vale do Douro. Rosino, CC BY-SA 2.0.
  https://commons.wikimedia.org/wiki/File:Terraced_vineyards_in_the_douro_valley.jpg
- `livraria-lello.webp`: interior da Livraria Lello. John Samuel, CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:Interior_view_of_Livraria_Lello_03.jpg
- `porto-2-dias.webp`: centro histórico e Sé vistos dos Clérigos.
  Jakub Hałun, CC BY 4.0.
  https://commons.wikimedia.org/wiki/File:View_of_Porto_Cathedral_from_Cl%C3%A9rigos_Tower,_20250605_1725_9971.jpg
- `free-tour.webp`: azulejos da estação de São Bento. John Samuel,
  CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:Azulejos_in_S%C3%A3o_Bento_train_station_01.jpg

Créditos também publicados na página `/transparencia/#creditos`. As imagens
foram apenas redimensionadas e comprimidas. Ao trocar fotografias, manter
crédito do autor e licença, e nunca usar imagens sem licença clara.
