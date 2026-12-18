"""Conteúdo dos projetos. Edite aqui e rode `python3 _build/build.py`."""

from styleguides import STYLE_GUIDE_RANGOUT, STYLE_GUIDE_VITRA

FEATURED = ["nos-perifericos", "design-system-sigma", "rangout", "cte"]
MORE = ["universidade-nos", "vitra", "sudema-mais", "labrua", "mapa-das-periferias", "portfolio-ia"]

PROJECTS = {

# ————————————————————————————————————————————————————————————————
"design-system-sigma": {
    "title": "Design System SIGMA",
    "client": "SUDEMA, Governo da Paraíba",
    "card_line": "Design system criado do zero para o sistema de licenciamento ambiental da SUDEMA, com tokens, componentes e documentação.",
    "summary": "Design system criado do zero para o SIGMA, o sistema de licenciamento ambiental da SUDEMA, junto com o redesenho de módulos existentes e a criação de módulos novos: tokens em duas camadas, 37 componentes documentados e contraste AA.",
    "lede": "O SIGMA, o sistema de licenciamento ambiental da SUDEMA-PB, tinha telas e um CSS, mas não tinha um design system. Criei um do zero enquanto redesenhava módulos existentes e desenhava módulos novos: tokens, componentes, documentação e padrões de tela, com contraste dentro do WCAG AA.",
    "tags": ["Design System", "Acessibilidade", "Figma", "Governo"],
    "cover": "cover-ds-sigma.webp",
    "cover_alt": "Capa do Design System SIGMA v2, com 111 variáveis, 37 componentes e contraste AA, ao lado de uma amostra de botões, tags de status, abas, card de processo e alerta",
    "case_cover": "ds-capa.webp",
    "case_cover_alt": "Capa do Design System SIGMA v2, com 111 variáveis, 37 componentes e contraste AA, ao lado de uma amostra de botões, tags de status, abas, card de processo e alerta",
    "meta": [
        ("Papel", "UX/UI Designer"),
        ("Cliente", "SUDEMA-PB"),
        ("Ano", "2026"),
        ("Ferramenta", "Figma"),
    ],
    "resumo": [
        ("Problema", "O SIGMA tinha telas desenhadas e um CSS, mas não um design system. Cada módulo redesenhado ou criado partia do zero, sem uma fonte única de cores, componentes e regras de uso para design e desenvolvimento."),
        ("Meu papel", "Criei o design system do zero, ao mesmo tempo em que redesenhava módulos existentes e desenhava módulos novos. Depois, revisei a minha primeira versão com foco em acessibilidade e registrei cada mudança para o desenvolvimento."),
        ("Resultado", "Versão 2 com 111 variáveis, 37 componentes documentados, todas as cores de texto e controle dentro do WCAG AA e uma única fonte para desktop e mobile."),
    ],
    "blocks": [
        {"title": "Contexto", "html": """
<p>O SIGMA é o sistema de licenciamento ambiental da SUDEMA, usado por técnicos, gestores, empreendedores e consultores. Ele tem dezenas de módulos, como a Pauta de Trabalho, o processo, as condicionantes e a consulta de processos, e se conecta a outros produtos da Superintendência, como o Cadastro Técnico Estadual e o app Sudema+.</p>
<p>Na SUDEMA, venho redesenhando módulos existentes do SIGMA e desenhando módulos novos. O design system nasceu junto com esse trabalho, para que cada tela nova partisse da mesma base.</p>
"""},
        {"title": "Problema", "html": """
<p>Antes, a única referência visual do SIGMA eram as telas já desenhadas e o CSS do sistema. Não havia um design system:</p>
<ul>
  <li>Não existia uma fonte única de cores, tipografia e componentes compartilhada entre design e desenvolvimento.</li>
  <li>Cada módulo redesenhado ou criado precisava recriar botões, campos, tabelas e estados, o que gerava diferenças entre telas e retrabalho.</li>
  <li>Não havia regras de uso: quando usar cada botão, como mostrar um status, como montar um filtro.</li>
</ul>
"""},
        {"title": "O que construí", "html": """
<h3>Tokens em duas camadas</h3>
<p>As cores ficaram organizadas em Primitivas, a paleta com valores fixos, e Tokens, que dizem para que cada cor serve: fundo, texto, borda, ação, status, ícone e natureza do processo. Os componentes usam só os Tokens. Assim, uma mudança de paleta ou um futuro modo escuro se propaga sem retrabalho. Espaçamentos, raios, bordas e tamanhos de fonte também viraram variáveis, todas com o nome CSS correspondente, como <code>var(--acao-primaria)</code>.</p>
""",
         "media": [
            ("img", "ds-cores.webp", "Guia de cores do Design System SIGMA: paleta de primitivas em azul, neutros, verde, vermelho, amarelo e laranja, e tokens de uso para fundo, texto, borda, ação, status, ícone e natureza do processo", "Paleta de primitivas e tokens de uso."),
         ]},
        {"title": "Componentes documentados", "html": """
<p>Cada componente tem nome e propriedades em português, quando usar, as propriedades disponíveis e um exemplo de “faça” e “evite”. O botão, por exemplo, tem as propriedades Estilo, Cor e Estado, com 28 variantes, e a regra de ter no máximo uma ação principal por área.</p>
<p>Os componentes nasceram das necessidades reais dos módulos que eu estava redesenhando e criando, como o checkbox com estado indeterminado, radio, toggle, seletor Incluir/Excluir para filtros, alerta, tooltip, estado vazio, abas, breadcrumb, paginação, tabela, chips de filtro e de anexo, card de processo, item de histórico e modal.</p>
""",
         "media": [
            ("img", "ds-botao.webp", "Documentação do componente Botão: quando usar, propriedades, as variantes de estilo, cor e estado, e exemplos de faça e evite", "Documentação do Botão, com variantes e exemplos de uso."),
         ]},
        {"title": "Revisão da primeira versão", "html": """
<p>Antes de entregar a biblioteca para o desenvolvimento usar como referência, fiz uma auditoria da minha primeira versão. Encontrei combinações de cor reprovadas no contraste, como o botão verde de sucesso, com 2,69:1 sobre o texto branco, componentes com nomes genéricos como “Component 1” e os estilos de texto do mobile em uma fonte diferente da do desktop. A versão 2 corrigiu tudo isso.</p>
<h3>Editar os componentes no lugar</h3>
<p>Em vez de criar uma biblioteca nova, editei os componentes da primeira versão. Assim, as telas que já usavam a biblioteca recebem as mudanças ao aceitar a atualização, sem ninguém precisar trocar componente por componente.</p>
<h3>Corrigir o contraste com a própria paleta</h3>
<p>Nenhuma cor da identidade foi removida. Onde o contraste não passava, troquei o uso por um tom mais escuro da mesma cor e criei só os tons que faltavam, como o laranja 400 para texto de alerta. O texto do botão de sucesso foi de 2,69:1 para 5,40:1, e o da tag “Em análise”, de 2,65:1 para 5,26:1.</p>
<h3>Nomes em português e uma fonte só</h3>
<p>Componentes, propriedades e 56 ícones ganharam nomes em português e descritivos, e toda a tipografia passou a usar Montserrat, no desktop e no mobile.</p>
<h3>Registrar cada mudança</h3>
<p>Toda alteração ficou numa página de registro, com o valor anterior, o novo e o motivo, para o time de desenvolvimento conferir antes de atualizar o CSS.</p>
<h3>Manter o que é antigo, marcado como obsoleto</h3>
<p>O botão e os modais que reproduzem as telas antigas do sistema continuam na biblioteca, com aviso para não usar. Apagar quebraria telas que ainda dependem deles.</p>
""",
         "media": [
            ("img", "ds-registro.webp", "Tabela do registro de alterações com as cores remapeadas por acessibilidade: onde, valor antes, valor depois e o motivo, com o contraste antes e depois", "Parte do registro de alterações: cores remapeadas por acessibilidade."),
         ]},
    ],
},

# ————————————————————————————————————————————————————————————————
"portfolio-ia": {
    "title": "Este portfólio, feito com IA",
    "client": "Projeto pessoal",
    "card_line": "Como desenhei e publiquei este site com o Claude Code: o que pedi, o que saiu errado e como ajustei.",
    "summary": "Como desenhei e publiquei este site com o Claude Code, do domínio ao modo escuro.",
    "lede": "Este site foi construído em conversa com o Claude Code, uma IA que escreve e publica código. Eu defini a direção, revisei cada versão e decidi o que mudar. Aqui conto o que funcionou, o que saiu errado e o que aprendi sobre usar IA no processo de design.",
    "tags": ["IA", "Prototipação", "Front-end"],
    "cover": "cover-portfolio-ia.webp",
    "cover_alt": "Página inicial deste portfólio no computador e no celular",
    "case_cover": "portfolio-ia-capa.webp",
    "case_cover_alt": "Página inicial deste portfólio no computador e no celular",
    "live": ("https://raizatomazoni.com.br", "raizatomazoni.com.br"),
    "live_label": "Você está nele",
    "meta": [
        ("Papel", "Design e direção do código com IA"),
        ("Ferramentas", "Claude Code, Python, GitHub Pages"),
        ("Ano", "2026"),
        ("Custo", "Só o domínio, cerca de R$ 40 por ano"),
    ],
    "resumo": [
        ("Problema", "Meu portfólio antigo ficava numa ferramenta de terceiros, sem domínio próprio e difícil de atualizar. Eu queria um site meu, gratuito para hospedar e que eu mesma pudesse manter."),
        ("Meu papel", "Direção de design, conteúdo e revisão. O Claude Code escreveu o código a partir dos meus pedidos e publicou cada versão."),
        ("Resultado", "Site no ar com domínio próprio, nove projetos, modo claro e escuro, botões de compartilhamento e estatísticas de visita sem cookies."),
    ],
    "blocks": [
        {"title": "Como funcionou", "html": """
<p>O trabalho foi em ciclos curtos. Eu pedia uma mudança em texto ou mandava um print marcado, o Claude Code alterava o código, gerava uma prévia ou publicava, e eu conferia no computador e no celular antes do próximo pedido.</p>
<p>Por baixo, o site é simples de manter: o conteúdo de todos os projetos fica num único arquivo, e um script gera as páginas a partir dele. Para trocar uma imagem ou um texto, basta pedir.</p>
<h3>O que eu decidi</h3>
<p>Toda a direção de design partiu de mim. A IA executava, e eu avaliava cada versão até ficar como eu queria.</p>
<ul>
  <li><b>Hero:</b> meu nome em tamanho grande, ocupando a primeira tela, com a frase de apresentação e os botões alinhados pela base logo abaixo. Testei números, convites para rolar e outras composições até chegar nesse equilíbrio.</li>
  <li><b>A foto e o anel:</b> a foto redonda à direita, com o topo alinhado ao nome, e uma órbita azul fina em volta, que passa por trás da imagem na parte de cima e pela frente na parte de baixo. No computador ela gira com o mouse; no celular, com a rolagem, e a foto fica um pouco maior.</li>
  <li><b>Cores:</b> fundo cinza-claro, mais frio que bege, texto preto e um único azul, usado só em elementos, como linhas, círculos e a órbita, nunca em texto. O mesmo azul virou o ícone da aba, um R com a órbita.</li>
  <li><b>Tipografia:</b> Bricolage Grotesque condensada e pesada nos títulos, escolhida entre algumas opções depois de descartar a primeira fonte, e Inter no texto corrido.</li>
  <li><b>Faixa de palavras-chave:</b> uma faixa em movimento abaixo do hero, com as áreas em que trabalho em peso leve e círculos vazados em azul como separadores.</li>
  <li><b>Texto fixo e imagem rolando:</b> nos sites do Mapa das Periferias e do LabRua, o texto fica fixo à esquerda enquanto a página inteira do site rola à direita, para mostrar a página completa sem cortar em vários prints.</li>
  <li><b>Detalhes de navegação:</b> link discreto para o próximo projeto, com a seta aparecendo só no hover, e contato com fundo preto e só “Vamos conversar” em destaque.</li>
  <li><b>Conteúdo:</b> a ordem dos projetos, o que entra em destaque e cada frase dos estudos de caso, revisada uma a uma.</li>
</ul>
"""},
        {"title": "O que saiu errado e como ajustei", "html": """
<h3>Afirmações que não eram verdade</h3>
<p>Ao resumir meus projetos, a IA escreveu com segurança coisas que não aconteceram, como uma funcionalidade dada como implementada que nunca foi ao ar, e deixou aparecer o nome de um cliente que não podia ser citado. Passei a revisar cada afirmação contra o que de fato foi feito. Foi a lição mais importante: a IA escreve bem, mas quem responde pelo conteúdo sou eu.</p>
<h3>Imagens deformadas</h3>
<p>No carrossel do Sudema+, as telas apareciam esticadas: o código forçava todas a ficar com a altura da mais comprida. Notei no print, apontei o problema e a correção passou a manter a proporção de cada imagem.</p>
<h3>Iterações que não funcionaram</h3>
<p>No topo da página, testamos números grandes, um convite para rolar e botões em posições diferentes. Descartei várias versões logo na prévia. A IA tornou barato testar, mas escolher continuou sendo trabalho de design.</p>
"""},
        {"title": "O que a IA fez bem", "html": """
<ul>
  <li>Transformar pedidos em código funcionando em minutos, inclusive animações, modo escuro e compartilhamento.</li>
  <li>Cuidar de detalhes técnicos que eu teria deixado passar, como o cache do navegador, o domínio no Registro.br e a versão otimizada das imagens.</li>
  <li>Proteger dados: antes de publicar um print do app Sudema+ com dados pessoais reais, as informações foram borradas.</li>
</ul>
"""},
        {"title": "Aprendizados", "html": """
<ul>
  <li>Pedidos específicos rendem resultados melhores: “alinhe pela base” funciona, “deixe mais bonito” não.</li>
  <li>Prévias a cada mudança evitam acumular erros.</li>
  <li>A IA acelera a execução, mas critério, conteúdo e decisões visuais continuam sendo responsabilidade de quem desenha.</li>
</ul>
"""},
    ],
},

# ————————————————————————————————————————————————————————————————
"nos-perifericos": {
    "title": "Nós Periféricos",
    "card_line": "Plataforma federal para iniciativas das periferias e a busca do CEP oficial de favelas e comunidades.",
    "client": "Secretaria Nacional de Periferias, Ministério das Cidades",
    "summary": "Plataforma para iniciativas das periferias encontrarem editais, cursos e oportunidades do governo federal, e a busca que leva o CEP do programa CEP para Todos a quem mora em favelas e comunidades.",
    "lede": "Uma plataforma federal para que iniciativas das periferias encontrem editais, cursos e oportunidades, e uma busca que entrega o CEP oficial de favelas e comunidades a partir do nome do lugar onde a pessoa mora.",
    "tags": ["UX Research", "UX/UI Design", "Governo", "Web e mobile"],
    "cover": "cover-nos-perifericos.webp",
    "cover_alt": "Celular na mão mostrando a tela inicial do Nós Periféricos, com saudação, aviso para completar o cadastro, destaque da Votação Popular e oportunidades",
    "case_cover": "np-capa.webp",
    "case_cover_alt": "Celular na mão mostrando a tela inicial do Nós Periféricos, com saudação, aviso para completar o cadastro, destaque da Votação Popular e oportunidades",
    "live": ("https://nosperifericos.cidades.gov.br", "nosperifericos.cidades.gov.br"),
    "live_label": "Conheça a plataforma no ar",
    "meta": [
        ("Papel", "UX/UI Designer"),
        ("Cliente", "Secretaria Nacional de Periferias"),
        ("Ano", "2025"),
        ("No ar", '<a href="https://nosperifericos.cidades.gov.br" target="_blank" rel="noopener">nosperifericos.cidades.gov.br</a>'),
    ],
    "resumo": [
        ("Problema", "As iniciativas das periferias não tinham um lugar único para se cadastrar, encontrar editais, cursos e oportunidades do governo federal e se conectar entre si. A Secretaria dependia de processos manuais para divulgar ações e falar com as pessoas certas."),
        ("Meu papel", "UX/UI Designer: pesquisa, personas, jornadas, arquitetura de informação e telas, do desktop ao celular."),
        ("Time", "Produto, desenvolvimento, time de design e stakeholders da SNP, incluindo diretores e o Secretário Nacional de Periferias."),
        ("Resultado", "Plataforma no ar, com 55 mil pessoas cadastradas e dados de uso que já orientam as próximas versões."),
    ],
    "blocks": [
        {"title": "O desafio", "html": """
<p>A Secretaria Nacional de Periferias (SNP) mantém programas, editais, cursos e ações voltados a favelas e comunidades urbanas de todo o país, mas não existia um lugar único onde as iniciativas periféricas pudessem se cadastrar, encontrar o que se aplica à sua realidade e se conectar entre si.</p>
<p>A informação circulava por redes sociais, grupos de WhatsApp e contatos pessoais. Quem liderava uma iniciativa não tinha como conhecer outras que atuam na mesma temática, e a equipe da Secretaria dependia de processos manuais e do time de tecnologia para divulgar oportunidades e falar com as pessoas certas.</p>
<p>O Nós Periféricos nasceu para resolver isso: uma rede digital para ampliar o alcance das iniciativas, fortalecer comunidades periféricas e promover conexões entre pessoas e territórios, funcionando como um espaço vivo de interação, aprendizado e colaboração.</p>
"""},
        {"title": "Objetivos", "html": """
<ul>
  <li>Criar uma plataforma amigável e acessível, onde as pessoas encontrem informações relevantes de forma centralizada.</li>
  <li>Ser um espaço de troca de experiências e colaboração entre iniciativas e de capacitação para pessoas de comunidades periféricas.</li>
  <li>Oferecer um ambiente educativo e inspirador, onde as iniciativas possam fortalecer sua atuação em diferentes áreas.</li>
  <li>Dar autonomia à equipe da Secretaria para acessar e acompanhar as informações da rede, tornando o trabalho mais eficiente.</li>
</ul>
"""},
        {"title": "Personas", "html": """
<p>Para manter as pessoas usuárias no centro do projeto desde o início, criei uma persona que representa quem lidera uma iniciativa periférica. Ela ajudou a humanizar os dados e a deixar claro, para toda a equipe, para quem o sistema é feito.</p>
<h3>Larissa Oliveira, responsável por iniciativa</h3>
<p>Lidera uma iniciativa periférica e quer fortalecer sua atuação com informações relevantes para o território e com a divulgação da iniciativa em nível regional e nacional. Gasta tempo procurando conteúdos, perde editais e eventos por não saber que aconteceriam e tem colaboradores com vontade de ajudar, mas pouca capacitação.</p>
""",
         "media": [
            ("img", "np-persona-larissa.webp", "Persona Larissa Oliveira, responsável por iniciativa, com citação, descrição, desafios e objetivos", "Persona Larissa Oliveira."),
         ]},
        {"title": "Jornada do usuário", "html": """
<p>A jornada mostra o caminho que a Larissa percorria sem a plataforma, fase por fase: o que faz, o que pensa e sente, e as oportunidades que cada momento abre para a plataforma.</p>
<h3>Larissa: encontrar iniciativas parecidas</h3>
<p>Larissa quer organizar um evento e conhecer iniciativas que atuam na mesma temática, mas não sabe por onde começar a busca e não confia nas informações que encontra. Daí surgiram oportunidades como um catálogo de iniciativas, agrupamento por temática e região, perfis completos das iniciativas e espaços de discussão.</p>
""",
         "media": [
            ("img", "np-jornada-larissa.webp", "Jornada da Larissa em cinco fases, da decisão de organizar um evento à troca de experiências, com curva de emoções", "Jornada da Larissa."),
         ]},
        {"title": "Arquitetura de informação", "html": """
<p>A navegação foi organizada em três partes. A barra superior reúne o que qualquer pessoa pode acessar sem cadastro, como o mapa interativo, a Busca CEP para TODOS e as páginas institucionais. O menu lateral concentra a área de quem está logado: iniciativas, oportunidades, cursos, mapeamento popular e contato. No rodapé do menu ficam o perfil e a saída da conta.</p>
""",
         "media": [
            ("img", "np-sitemap.webp", "Mapa do site do Nós Periféricos: a página inicial se divide em barra superior (mapa interativo, sobre o Nós Periféricos, sobre a SNP, Busca CEP para TODOS), menu lateral da área logada (início, minhas iniciativas, mural de oportunidades, meus cursos, mapeamento popular, entre em contato) e conta (perfil, sair)", "Mapa do site."),
         ]},
        {"title": "O que os dados de uso mostram", "html": """
<p>Com a plataforma no ar, os painéis de dados passaram a mostrar quem de fato se cadastra e onde a experiência perde pessoas. Separei os números que mais pesam nas decisões de design das próximas versões (dados de outubro de 2026).</p>
<div class="stats">
  <div class="stat"><b>55 mil</b><span>pessoas cadastradas desde o lançamento, com picos de mais de 30 mil cadastros numa única semana</span></div>
  <div class="stat"><b>12%</b><span>dos cadastros estão completos; os campos que ficam vazios são justamente os da segunda etapa, como WhatsApp, município e data de nascimento</span></div>
  <div class="stat"><b>2%</b><span>das pessoas cadastradas registraram uma iniciativa; a grande maioria chega como pessoa, buscando cursos e oportunidades</span></div>
  <div class="stat"><b>83%</b><span>das pessoas cadastradas têm entre 25 e 59 anos</span></div>
  <div class="stat"><b>40%</b><span>das iniciativas mapeadas são coletivos de pessoas físicas, sem CNPJ</span></div>
  <div class="stat"><b>57%</b><span>das iniciativas apontam a burocracia para receber recursos como a principal dificuldade jurídica</span></div>
  <div class="stat"><b>50%</b><span>das iniciativas funcionam com orçamento de até R$ 10 mil por ano</span></div>
  <div class="stat"><b>60%</b><span>das iniciativas não têm ninguém dedicado à captação de recursos</span></div>
</div>
""",
         "media": [
            ("img", "np-login.webp", "Notebook com a tela de entrada do Nós Periféricos: cartão de login com e-mail, senha, opção de entrar com o Google e link para cadastro, sobre a foto de uma comunidade", "A porta de entrada da plataforma: login com e-mail ou conta Google e acesso direto ao cadastro."),
         ]},
        {"title": "Busca CEP para Todos", "html": """
<p>O CEP para Todos é uma iniciativa da SNP com os Correios que leva endereço postal formal a favelas e comunidades urbanas do Brasil. Ter CEP muda coisas básicas: receber correspondência, comprovar residência, fazer compras on-line.</p>
<p>O desafio era que as pessoas não sabem o CEP novo, mas sabem o nome da comunidade onde moram. Por isso desenhei uma busca que começa pelo que a pessoa já conhece:</p>
<ul>
  <li>Filtro por estado e município, e depois pelo nome ou parte do nome da comunidade.</li>
  <li>Os nomes seguem os registros oficiais do IBGE para Favelas e Comunidades Urbanas, e um aviso no topo explica isso para evitar buscas frustradas.</li>
  <li>O CEP fica numa coluna destacada, com botão para copiar, porque o próximo passo da pessoa quase sempre é colar o CEP em outro lugar.</li>
  <li>Quando não há resultado, a tela indica o WhatsApp da equipe em vez de terminar num beco sem saída.</li>
</ul>
""",
         "media": [
            ("pair", [
                ("np-cep-celular.webp", "Celular mostrando a Busca CEP para TODOS com os filtros de UF, município e comunidade urbana, sob o anúncio de 100% das favelas e comunidades urbanas com CEP"),
                ("np-cep-notebook.webp", "Notebook com a Busca CEP para TODOS mostrando três comunidades de João Pessoa e seus CEPs na coluna destacada"),
            ], "A busca no celular e no computador."),
         ]},
    ],
},

# ————————————————————————————————————————————————————————————————
"universidade-nos": {
    "title": "Universidade Nós Periféricos",
    "card_line": "Plataforma de cursos gratuitos e com certificado para lideranças e moradores das periferias.",
    "client": "Secretaria Nacional de Periferias, Ministério das Cidades",
    "summary": "Redesenho da Universidade Nós Periféricos, a plataforma de cursos gratuitos da Secretaria Nacional de Periferias: catálogo aberto, login simples, área do usuário e três mascotes que dão o tom da experiência.",
    "lede": "A Universidade Nós Periféricos reúne programas de formação e cursos gratuitos para lideranças, agentes comunitários e moradores das periferias. Redesenhei a experiência para que qualquer pessoa conheça os cursos sem cadastro, entre com a mesma conta do Nós Periféricos e acompanhe o próprio progresso num só lugar.",
    "tags": ["UX Research", "UX/UI Design", "Governo", "Web e mobile"],
    "cover": "cover-universidade.webp",
    "cover_alt": "Página inicial da Universidade Nós Periféricos no computador, com os três mascotes estudando numa mesa, e a página de um curso no celular",
    "case_cover": "universidade-capa.webp",
    "case_cover_alt": "Página inicial da Universidade Nós Periféricos no computador, com os três mascotes estudando numa mesa, e a página de um curso no celular",
    "live": ("https://universidade.periferias.cidades.gov.br", "universidade.periferias.cidades.gov.br"),
    "live_label": "Conheça a Universidade no ar",
    "meta": [
        ("Papel", "UX/UI Designer"),
        ("Cliente", "Secretaria Nacional de Periferias"),
        ("Ano", "2026"),
        ("No ar", '<a href="https://universidade.periferias.cidades.gov.br" target="_blank" rel="noopener">universidade.periferias.cidades.gov.br</a>'),
    ],
    "resumo": [
        ("Problema", "A versão anterior pedia login para abrir qualquer página, tinha um layout confuso, misturava termos em inglês e não seguia o design system do Nós Periféricos. Quem chegava não conseguia nem ver quais cursos existiam."),
        ("Meu papel", "UX/UI Designer: pesquisa sobre a versão anterior, decisões de produto junto com os stakeholders, fluxos, telas web e mobile e a criação dos três mascotes da Universidade."),
        ("Time", "Time de design, produto e desenvolvimento do Nós Periféricos e stakeholders da Secretaria Nacional de Periferias."),
        ("Resultado", "Plataforma no ar, com 3.250 alunos inscritos, 1.309 certificados emitidos e 243 horas de conteúdo."),
    ],
    "blocks": [
        {"title": "Contexto", "html": """
<p>A Universidade Nós Periféricos é o espaço de aprendizagem do ecossistema Nós Periféricos, da Secretaria Nacional de Periferias. Ela reúne programas de formação, como o Periferia Sem Risco e o Periferia Pelas Mulheres, e cursos avulsos sobre temas como redução de riscos, clima, participação social e gestão de organizações da sociedade civil.</p>
<p>O público é o mesmo da plataforma Nós Periféricos: lideranças comunitárias, agentes e moradores de favelas e comunidades urbanas, muitas vezes estudando pelo celular e com pouca familiaridade com ambientes de ensino on-line.</p>
"""},
        {"title": "O problema", "html": """
<p>A primeira versão da Universidade funcionava, mas afastava justamente quem ela queria atrair:</p>
<ul>
  <li><b>Login obrigatório para tudo.</b> Nenhuma página abria sem cadastro, então a pessoa precisava criar conta antes de saber se havia algum curso que fizesse sentido para ela.</li>
  <li><b>Layout confuso.</b> Cursos e programas apareciam misturados, com nomes e capas muito parecidos e sem nenhum tipo de agrupamento.</li>
  <li><b>Palavras em inglês no meio da interface</b>, num produto feito para o público das periferias.</li>
  <li><b>Fora do ecossistema.</b> A Universidade não seguia o design system do Nós Periféricos e parecia um sistema à parte.</li>
</ul>
"""},
        {"title": "Pesquisa", "html": """
<p>Para entender como era a experiência, fizemos entrevistas sobre a versão anterior e testes de usabilidade no Encontro das Periferias, em março de 2026. Foram 10 testes com lideranças comunitárias, pesquisadores, jovens, adultos e pessoas com mais de 50 anos, de usuários experientes a pessoas com baixa familiaridade digital. Os testes cobriram todos os produtos do ecossistema, então separei o que dizia respeito à Universidade:</p>
<ul>
  <li><b>Login confuso.</b> Todas as pessoas testadas tentaram digitar usuário e senha antes de entender que precisavam clicar no botão de entrar com a conta do Nós Periféricos. A cor do botão não ajudava.</li>
  <li><b>Login duplicado.</b> Mesmo já logada no Nós Periféricos, a pessoa precisava informar e-mail e senha de novo na Universidade.</li>
  <li><b>Chave de acesso.</b> A tela só informava se o curso pedia ou não uma chave, sem explicar o que ela era.</li>
  <li><b>Termos em inglês</b> espalhados pela interface.</li>
  <li><b>Cursos parecidos demais.</b> Nomes e identidade visual muito semelhantes, sem separação por similaridade.</li>
</ul>
<p>No relatório, a confusão no login e com as chaves de acesso da Universidade entrou entre os principais pontos de melhoria do ecossistema, e corrigir esse fluxo virou uma das prioridades.</p>
"""},
        {"title": "Decisões de design", "sticky_img": ("uni-home.webp", "Página inicial completa da Universidade Nós Periféricos: abertura com os mascotes, números, apresentação, diferença entre programa e curso, programas, cursos com inscrições abertas, seção 100% gratuito e certificado, como funciona, área do usuário, perguntas frequentes e formulário de suporte"), "sticky_img_mobile": ("uni-home-mobile.webp", "Página inicial completa da Universidade Nós Periféricos no celular, com as seções empilhadas em uma coluna e o menu recolhido"), "html": """
<p>As decisões foram tomadas junto com os stakeholders da Secretaria, a partir do que a pesquisa mostrou:</p>
<ul>
  <li><b>Página inicial e catálogo públicos.</b> Qualquer pessoa pode conhecer programas e cursos, carga horária e conteúdo sem cadastro. A conta só é pedida na hora de se inscrever.</li>
  <li><b>Um fluxo de login só.</b> Para se inscrever, basta usar a mesma conta do Nós Periféricos, com um único botão "Área do Usuário" no topo e um caminho direto para criar conta quando a pessoa ainda não tem.</li>
  <li><b>Programa ou curso, explicado.</b> Um comparativo lado a lado mostra a diferença: o programa é uma formação completa em módulos, com certificado por módulo; o curso é independente, mais curto e sem pré-requisitos. Programas e cursos ganharam seções e capas próprias.</li>
  <li><b>Como funciona em quatro passos:</b> explore, inscreva-se, estude e certifique-se.</li>
  <li><b>Tudo em português</b> e com linguagem simples.</li>
  <li><b>Dentro do ecossistema.</b> A Universidade passou a seguir o design system do Nós Periféricos, com as mesmas cores, componentes e o rodapé com a faixa colorida.</li>
  <li><b>Um layout mais interativo</b>, com balões de fala, cards coloridos e ilustrações, para conversar com o público em vez de parecer um sistema burocrático.</li>
</ul>
"""},
        {"title": "Os mascotes", "html": """
<p>Idealizei três mascotes para dar o tom da Universidade: jovens das periferias estudando juntos, que aparecem na abertura, na seção sobre o certificado e no suporte. Eles fazem o público se reconhecer na plataforma e deixam claro, logo na primeira tela, que aquele espaço foi feito para ele.</p>
<p>Os balões ao redor da abertura trazem falas como "Terminei meu primeiro curso!" e "Aprendi aqui, ensinei lá na comunidade", reforçando a ideia de que o conhecimento volta para o território.</p>
""",
         "media": [
            ("pair", [
                ("uni-hero.webp", "Abertura da Universidade Nós Periféricos: título Acreditamos que o conhecimento transforma realidades, botão para acessar programas e cursos e os três mascotes estudando numa mesa, com balões de fala"),
                ("uni-certificado.webp", "Seção 100% gratuito, 100% certificado, com um dos mascotes segurando um certificado"),
            ], "Os mascotes na abertura e na seção sobre o certificado."),
         ]},
        {"title": "Área do usuário e sala de aula", "html": """
<p>Depois da inscrição, a área do usuário reúne o que a pessoa precisa para continuar: programas e cursos em andamento, progresso de cada módulo, o próximo passo e os certificados para baixar. Módulos que dependem de outros aparecem bloqueados, com a explicação de quando serão liberados.</p>
<p>Na sala de aula, o conteúdo do curso fica à esquerda, com o que já foi concluído marcado, e a aula à direita, com o critério para concluir, os materiais para baixar e o botão para ir para a próxima atividade. No celular, a mesma estrutura se reorganiza em uma coluna.</p>
""",
         "media": [
            ("img", "uni-meus-cursos.webp", "Tela Meus cursos da área do usuário: resumo de cursos em andamento, concluídos e certificados, programa Periferia Sem Risco com o progresso de cada módulo e curso em andamento", "Área do usuário: progresso por módulo e próximo passo."),
            ("img", "uni-aula.webp", "Tela de aula em vídeo: conteúdo do curso à esquerda com aulas concluídas, vídeo, critério de conclusão, materiais para baixar e botão para a próxima atividade", "Sala de aula com o conteúdo do curso sempre à vista."),
            ("phones", [
                ("uni-m-catalogo.webp", "Catálogo no celular, com abas Tudo, Programas e Cursos, botão de filtros e cards dos programas de formação"),
                ("uni-m-filtros.webp", "Filtros do catálogo no celular, por tema, programa, carga horária, situação e nível, com os filtros ativos no topo"),
                ("uni-m-programa.webp", "Página do programa Periferia Sem Risco no celular, com número de módulos, carga horária, certificado e botão para começar pelo Módulo 1"),
                ("uni-m-curso.webp", "Página de um curso no celular, com carga horária, certificado gratuito, formato on-line e botão de inscrição"),
                ("uni-m-perfil.webp", "Área do usuário no celular, com saudação, resumo e progresso do programa"),
                ("uni-m-certificados.webp", "Aba Certificados no celular, com certificados para baixar em PDF ou compartilhar e o código de validação"),
                ("uni-m-conteudo.webp", "Conteúdo de um curso no celular, com progresso e módulos liberados em sequência"),
                ("uni-m-aula.webp", "Aula em vídeo no celular, com critério de conclusão e progresso do vídeo"),
                ("uni-m-forum.webp", "Fórum de apresentação no celular, com o que falta para concluir a atividade e a lista de tópicos"),
            ], "As mesmas telas no celular. Arraste para o lado para ver todas."),
         ]},
        {"title": "Resultado", "html": """
<p>A nova Universidade está no ar e soma 3.250 alunos inscritos, 1.309 certificados emitidos e 243 horas de conteúdo. A pessoa agora conhece os cursos antes de criar conta, entra com a mesma conta do Nós Periféricos e encontra tudo em português, num visual que conversa com o restante do ecossistema.</p>
"""},
    ],
},

# ————————————————————————————————————————————————————————————————
"rangout": {
    "title": "Rangout",
    "client": "Startup social, trabalho voluntário",
    "summary": "Rede social para pessoas com restrições alimentares trocarem informação confiável, experiências e indicações de lugares seguros para comer. Da pesquisa ao protótipo de alta fidelidade e à identidade visual.",
    "lede": "Uso do Design de Experiência do Usuário para identificar as necessidades de pessoas com restrições alimentares e criar uma rede social para compartilhar informações seguras e trocar experiências. Conduzi a pesquisa, o UX e a identidade visual do produto.",
    "tags": ["UX Research", "UX/UI Design", "Branding", "App"],
    "cover": "cover-rangout.webp",
    "cover_alt": "Três celulares com as telas de login, abertura e feed do Rangout, ao lado do logotipo",
    "case_cover": "rangout-mockup.webp",
    "case_cover_alt": "Três celulares com as telas de login, abertura e feed do Rangout, ao lado do logotipo",
    "meta": [
        ("Papel", "UX Designer e designer gráfica"),
        ("Cliente", "Gabriela Cavalcante"),
        ("Ano", "2024"),
        ("Plataforma", "App mobile"),
    ],
    "blocks": [
        {"title": "Cenário atual", "html": """
<p>Atualmente, pessoas com restrições alimentares enfrentam diversos desafios no dia a dia. Desde encontrar informações confiáveis sobre alimentos seguros até lidar com o aspecto emocional e social das suas condições, essas pessoas muitas vezes se veem isoladas e desamparadas. A falta de acesso a uma comunidade de apoio e a recursos relevantes dificulta ainda mais a gestão das suas dietas.</p>
<p>Além disso, há uma considerável dificuldade em encontrar restaurantes ou mercados que ofereçam opções adequadas às suas restrições, o que muitas vezes limita suas escolhas e experiências gastronômicas. A busca por profissionais experientes, como médicos, nutricionistas e chefs especializados, também é desafiadora, o que torna ainda mais difícil conseguir orientação e suporte.</p>
<blockquote>Como podemos garantir o acesso a informações confiáveis e ampliar o conhecimento sobre restrições alimentares para atender às necessidades das pessoas que convivem com essas condições?</blockquote>
"""},
        {"title": "Introdução e objetivos", "html": """
<p>A proposta do Rangout é desenvolver uma rede social voltada para pessoas que enfrentam restrições alimentares. O projeto visa criar um ambiente seguro e informativo, com uma plataforma interativa que conecta pessoas que lidam com restrições de diversas naturezas. Seja por questões de saúde, escolhas éticas, sociais ou práticas religiosas, o objetivo é estabelecer um espaço que promova o compartilhamento de experiências, informações e apoio entre os usuários.</p>
<h3>Objetivos</h3>
<ul>
  <li>Desenvolver uma plataforma amigável e de fácil acesso que permita aos usuários compartilhar suas experiências, oferecer dicas e encontrar apoio relacionado às suas restrições alimentares.</li>
  <li>Incorporar recursos interativos, como fóruns e mensagens diretas, para facilitar a comunicação entre os membros da comunidade e promover um ambiente colaborativo e solidário.</li>
  <li>Criar um espaço acolhedor e educativo onde os usuários possam aprender e compartilhar conhecimentos sobre restrições alimentares, aumentando a conscientização e promovendo um estilo de vida mais saudável.</li>
</ul>
"""},
        {"title": "Modelo de negócio", "html": """
<p>Para estruturar o negócio a partir do público-alvo, usamos o Business Model Canvas e, em seguida, o Value Proposition Canvas, para alinhar as propostas de valor às necessidades de quem vai usar o app.</p>
""",
         "media": [
            ("pair", [
                ("rangout-bmc.webp", "Business Model Canvas do Rangout com parcerias, atividades, recursos, proposta de valor, relacionamento, canais, segmentos, custos e receitas"),
                ("rangout-vpc.webp", "Value Proposition Canvas relacionando a proposta de valor do Rangout ao perfil do cliente"),
            ], "Business Model Canvas e Value Proposition Canvas do Rangout. Clique para ampliar."),
         ]},
        {"title": "Usuários", "html": """
<p>Com base nos dados coletados na pesquisa, identificamos que os possíveis usuários do Rangout são pessoas de todos os gêneros, com idades entre 14 e 65 anos, que lidam com restrições alimentares diversas. A maioria dos entrevistados está na faixa entre 18 e 54 anos.</p>
<h3>Perfil e contexto</h3>
<p>O usuário típico é uma pessoa jovem, entre 18 e 44 anos, que descobriu recentemente uma restrição alimentar, como alergia ao glúten ou intolerância à lactose. Ela busca informações confiáveis e apoio para lidar com a condição de forma eficaz e, por isso, está aberta a novas tecnologias e comunidades on-line que ofereçam suporte e orientação.</p>
"""},
        {"title": "Persona: Eduarda", "html": """
<p>Estudante de mestrado de 25 anos que começou a perceber sintomas desconfortáveis depois de consumir alimentos com glúten. Seus desafios são a adaptação à nova dieta, o isolamento social e a falta de suporte especializado.</p>
<h3>Storytelling</h3>
<ol class="story">
  <li><b>Era uma vez</b><span>Eduarda, estudante de mestrado diagnosticada com alergia ao glúten.</span></li>
  <li><b>Todo dia</b><span>ela precisa comprar comida ou criar receitas que não causem nenhum problema de saúde.</span></li>
  <li><b>Um dia</b><span>ela não conseguiu cozinhar nem encontrar um restaurante que oferecesse comida para pessoas com restrições alimentares.</span></li>
  <li><b>Por causa disso</b><span>ela procurou ajuda na internet.</span></li>
  <li><b>Por causa disso</b><span>ela encontrou a indicação de uma rede social voltada para pessoas como ela.</span></li>
  <li><b>Até que finalmente</b><span>encontrou indicações de restaurantes próximos de casa logo depois de preencher seu perfil no aplicativo, e conseguiu almoçar.</span></li>
</ol>
""",
         "media": [
            ("img", "rangout-persona-eduarda.webp", "Persona Eduarda Siqueira, estudante de mestrado, com descrição, desafios e objetivos", "Persona Eduarda Siqueira."),
            ("img", "rangout-jornada-eduarda.webp", "Jornada da Eduarda em três fases: descobre a restrição, busca por suporte e empoderamento, com ações, pensamentos, emoções e oportunidades", "Jornada da Eduarda: da descoberta da restrição ao empoderamento."),
         ]},
        {"title": "Persona: Marcos", "html": """
<p>Analista de sistemas de 35 anos, pai de um menino de 6 anos diagnosticado há poucos meses com alergia a vários alimentos, entre eles glúten, laticínios e amendoim. Desde então, enfrenta desafios para garantir que o filho tenha uma dieta segura e adequada.</p>
<h3>Storytelling</h3>
<ol class="story">
  <li><b>Era uma vez</b><span>Marcos, pai de uma criança com alergia a vários alimentos.</span></li>
  <li><b>Todo dia</b><span>ele precisa preparar a lancheira do filho e lidar com a desinformação de professores e outros profissionais da escola.</span></li>
  <li><b>Um dia</b><span>o filho passou mal por comer algo que um colega ofereceu.</span></li>
  <li><b>Por causa disso</b><span>ele desabafou com um amigo, sem saber como conduzir a situação com a direção e os professores.</span></li>
  <li><b>Por causa disso</b><span>o amigo indicou uma rede social de que tinha ouvido falar, feita para pessoas na mesma situação.</span></li>
  <li><b>Até que finalmente</b><span>ele encontrou uma comunidade de outros pais que passaram pelo mesmo problema e puderam dar dicas sobre como lidar.</span></li>
</ol>
""",
         "media": [
            ("img", "rangout-persona-marcos.webp", "Persona Marcos Cipriano, analista de sistemas, com descrição, desafios e objetivos", "Persona Marcos Cipriano."),
            ("img", "rangout-jornada-marcos.webp", "Jornada do Marcos em três fases: descobre a restrição, busca por suporte e compreensão", "Jornada do Marcos: da descoberta da restrição à compreensão."),
         ]},
        {"title": "Matriz CSD", "html": """
<p>Na primeira etapa de validação, usamos a Matriz CSD para separar nossas certezas, suposições e dúvidas. Foi ela que deu origem às perguntas da pesquisa quantitativa.</p>
""",
         "media": [
            ("img", "rangout-csd.webp", "Matriz CSD com certezas, suposições e dúvidas sobre pessoas com restrições alimentares", "Matriz CSD."),
         ]},
        {"title": "Pesquisa quantitativa", "html": """
<p>Com base na Matriz CSD, formulamos o questionário da pesquisa e extraímos alguns dados importantes para o desenvolvimento do aplicativo.</p>
<div class="stats">
  <div class="stat"><b>78%</b><span>das pessoas com restrições diagnosticadas procuraram informações sobre dietas e alimentação saudável nos últimos 12 meses</span></div>
  <div class="stat"><b>100%</b><span>acreditam que a tecnologia pode ajudar pessoas com restrições alimentares a se conectarem melhor</span></div>
  <div class="stat"><b>76%</b><span>considerariam participar de uma comunidade on-line dedicada a pessoas com restrições alimentares</span></div>
  <div class="stat"><b>50%</b><span>estariam dispostas a compartilhar suas experiências e dicas com outras pessoas</span></div>
  <div class="stat"><b>58%</b><span>conhecem restaurantes que oferecem opções para pessoas com restrições alimentares</span></div>
  <div class="stat"><b>26%</b><span>acham fácil encontrar profissionais especializados que entendam suas restrições</span></div>
  <div class="stat"><b>12%</b><span>conhecem plataformas de suporte e comunidades on-line para pessoas com restrições alimentares</span></div>
</div>
<p>As duas maiores frustrações em relação à disponibilidade de alimentos seguros e às opções de refeição fora de casa são as limitações de escolha e a dificuldade de encontrar locais adequados.</p>
<p><a href="https://forms.gle/6nq54NkQm34dTUeQ9" target="_blank" rel="noopener">Ver o formulário da pesquisa quantitativa</a></p>
<h3>Aprendizados</h3>
<ul>
  <li>A maioria das pessoas com restrições alimentares busca informações seguras.</li>
  <li>Embora todas achem que a tecnologia pode ajudá-las e 76% digam que fariam parte de uma comunidade on-line, apenas 50% aceitariam compartilhar experiências.</li>
  <li>Embora a maioria conheça restaurantes que oferecem esse tipo de alimentação, apenas 12% conhecem plataformas on-line para esse público.</li>
  <li>As maiores frustrações com a disponibilidade de alimentos seguros e de opções para comer fora são causadas pela falta de informação.</li>
</ul>
"""},
        {"title": "Alternativas de solução", "html": """
<p>Nessa etapa, usamos a metodologia “How Might We” (Como poderíamos) para identificar oportunidades de inovação e responder a desafios específicos de pessoas com restrições alimentares. A abordagem transforma problemas em perguntas abertas e incentiva a equipe a explorar diferentes perspectivas e gerar ideias criativas.</p>
<p>A partir dessas perguntas, montamos uma Matriz de Impacto x Esforço para identificar as soluções com maior impacto e menor esforço e selecionar as mais adequadas para a primeira implementação. Ficaram em destaque conectar pessoas a uma comunidade de apoio, incentivar o compartilhamento de experiências, criar um sistema de recomendações personalizado, usar geolocalização para encontrar opções seguras por perto e reunir avaliações de restaurantes e produtos.</p>
""",
         "media": [
            ("img", "rangout-impacto-esforco.webp", "Matriz de Impacto x Esforço com perguntas Como podemos, destacando as de alto impacto e baixo esforço", "Matriz de Impacto x Esforço. Em destaque, as soluções escolhidas para a primeira versão."),
         ]},
        {"title": "Desenhos iniciais", "html": """
<p>Usamos as técnicas Crazy 8's e rabiscoframes para entender melhor como a solução funcionaria no aplicativo e preparar o primeiro teste de usabilidade.</p>
""",
         "media": [
            ("img", "rangout-crazy8.webp", "Esboços à mão das telas Explorar, página do restaurante com avaliações e menu Publicar", "Crazy 8's."),
            ("img", "rangout-rabiscoframes.webp", "Folhas com rabiscoframes de login, feed, explorar, mensagens, cadastro, perfil e histórico de saúde", "Rabiscoframes."),
         ]},
        {"title": "Guia de estilo", "html": """
<p>Para manter as telas consistentes, organizei os estilos e componentes do protótipo num guia: cores, tipografia e os componentes mais usados no app.</p>
<p>A paleta parte da natureza, para remeter a uma alimentação saudável e natural. A tipografia é a Quicksand, de geometria simples e curvas suaves, que deixa o app legível e amigável.</p>
""",
         "media": [("html", STYLE_GUIDE_RANGOUT)]},
        {"title": "Protótipo de alta fidelidade", "html": """
<p>No protótipo final, o cadastro em etapas monta o perfil da pessoa, com histórico de saúde, outras dietas e temas de interesse, e personaliza o que ela vê. O app reúne feed com publicações e indicações, explorar com pessoas, restaurantes próximos e notícias, mensagens diretas e criação de publicações, recomendações, receitas e artigos.</p>
<p>A tela Explorar ganhou títulos para cada seção, corrigindo o ponto de confusão encontrado no teste de usabilidade com o protótipo de baixa fidelidade.</p>
""",
         "media": [
            ("img", "rangout-telas.webp", "Dezoito telas do protótipo de alta fidelidade do Rangout, do login ao feed, explorar, perfil e mensagens", "Telas do protótipo de alta fidelidade."),
            ("phones", [
                ("rangout-saude.webp", "Cadastro em etapas: histórico de saúde"),
                ("rangout-feed.webp", "Feed com abas Para você, Trending e Seguindo"),
                ("rangout-post.webp", "Publicação com curtidas, comentários e respostas"),
                ("rangout-opcoes.webp", "Menu de opções da publicação, com controle do que aparece no feed"),
                ("rangout-mensagens.webp", "Lista de mensagens diretas"),
            ], "Algumas telas em detalhe. Arraste para o lado para ver todas."),
         ]},
        {"title": "Aprendizados e próximos passos", "html": """
<p>Estamos muito felizes com o resultado do processo de criação do Rangout e entendemos que o produto não está completo: melhorias e novos testes de usabilidade ainda serão aplicados.</p>
<p>Neste projeto, o objetivo foi melhorar a experiência de pessoas com restrições alimentares ao buscar informações, apoio e produtos seguros. Por isso, apresentamos as ações mais importantes de forma clara, prática, simples e funcional.</p>
<p>A criação das personas e as pesquisas foram de grande valor nessa jornada, porque nos fizeram compreender melhor as dores do público e questionar quais seriam as melhores alternativas de solução. Elas também ajudaram a equipe em momentos de dúvida sobre as funcionalidades do produto, mostrando que a busca por apoio, informações e produtos adequados pode ser rápida e eficiente.</p>
<p>Seguimos animadas para continuar aprimorando o Rangout, oferecendo cada vez mais valor aos usuários e ajudando-os a viver melhor com suas restrições alimentares.</p>
<h3>Equipe</h3>
<ul>
  <li><a href="https://www.linkedin.com/in/gabrielacvcnt" target="_blank" rel="noopener">Gabriela Cavalcante</a>, fundadora e CEO do Rangout</li>
  <li><a href="https://www.linkedin.com/in/raizatomazoni/" target="_blank" rel="noopener">Raiza Tomazoni</a>, UX Designer e designer gráfica</li>
</ul>
"""},
    ],
},

# ————————————————————————————————————————————————————————————————
"vitra": {
    "title": "Vitra App",
    "client": "Projeto pessoal",
    "card_line": "App para lojistas acompanharem as vendas da maquininha em tempo real, com modo claro e escuro.",
    "summary": "App para lojistas e funcionários acompanharem em tempo real as vendas da maquininha no crédito, no débito e no pix, com permissões por perfil e modo claro e escuro.",
    "lede": "Um app para quem tem uma maquininha de cartão acompanhar, em tempo real, tudo o que vendeu no crédito, no débito e no pix, do total do dia ao comprovante de cada venda.",
    "tags": ["UX/UI Design", "Design System", "App", "Fintech"],
    "cover": "cover-vitra.webp",
    "cover_alt": "Três telas do app Vitra: visão geral no tema claro, tela de abertura e visão geral no tema escuro",
    "meta": [
        ("Papel", "UX/UI Designer"),
        ("Cliente", "Projeto pessoal"),
        ("Ano", "2026"),
        ("Plataforma", "App mobile, claro e escuro"),
    ],
    "blocks": [
        {"title": "Contexto", "html": """
<p>O Vitra é um app para lojistas que usam maquininhas de cartão. Neste projeto, desenhei o módulo Gestor de vendas: o lugar onde a pessoa vê, em tempo real, o que vendeu no crédito, no débito e no pix, em uma ou em várias lojas.</p>
<p>Os requisitos vieram prontos no briefing e o prazo era curto, sem etapa de descoberta. Por isso, concentrei o trabalho em organizar bem a informação, cobrir os estados de cada tela e construir uma base consistente de componentes.</p>
"""},
        {"title": "Dois perfis, o mesmo app", "html": """
<p>O app atende dois tipos de pessoa com necessidades diferentes, e cada uma vê só o que faz sentido para ela:</p>
<ul>
  <li><b>Lojista:</b> vê as vendas de todos os terminais, o valor líquido e as taxas descontadas, exporta relatórios e troca entre as lojas que administra.</li>
  <li><b>Funcionário:</b> vê apenas as vendas do seu terminal, consulta detalhes e comprovantes, mas não vê taxas nem exporta dados.</li>
</ul>
<p>Na tela de conta, as permissões de cada perfil ficam listadas com o que está liberado e o que não está, e um aviso explica a quem pedir mudanças. Assim, ninguém fica procurando uma função que não tem.</p>
"""},
        {"title": "Decisões de design", "html": """
<h3>O número que importa primeiro</h3>
<p>A visão geral abre com o total transacionado e, logo abaixo, o valor líquido e as taxas descontadas. Em seguida vêm as quebras por tipo de venda, bandeira e status, cada uma com barras que mostram a proporção sem precisar ler os números.</p>
<h3>Período sempre à vista</h3>
<p>Os atalhos Hoje, 7 dias, 30 dias e Personalizado ficam no topo das telas de visão geral e de vendas, para que a pessoa saiba sempre de que período são os valores.</p>
<h3>Vendas que se leem rápido</h3>
<p>A lista agrupa as vendas por dia, com o total de cada dia. Cada venda mostra tipo, bandeira, parcelas, horário, terminal e o status com cor e ícone. Vendas negadas aparecem com o valor riscado, para não serem confundidas com dinheiro recebido.</p>
<h3>Detalhes prontos para o suporte</h3>
<p>O detalhe da venda separa valores de dados da transação, e o NSU e o ID da transação têm botão de copiar, porque são as informações que o lojista mais repassa ao atendimento. O comprovante pode ser compartilhado direto da tela.</p>
<h3>Ações em painéis inferiores</h3>
<p>Filtros, ordenação, exportação e troca de loja abrem em painéis que sobem da parte de baixo da tela, ao alcance do polegar e sem tirar a pessoa da lista. O botão de aplicar filtros já diz quantas vendas vão aparecer.</p>
""",
         "media": [
            ("phones", [
                ("vitra-home.webp", "Visão geral do lojista com total transacionado, valor líquido e taxas"),
                ("vitra-vendas.webp", "Lista de vendas agrupada por dia, com status aprovada ou negada"),
                ("vitra-detalhes.webp", "Detalhes da venda com valores, dados da transação e botões de copiar"),
                ("vitra-filtros.webp", "Painel de filtros por tipo, status, bandeira e terminal"),
                ("vitra-exportar.webp", "Painel de exportação com escolha entre CSV e PDF"),
                ("vitra-trocar-loja.webp", "Painel de troca de loja com o total de cada uma"),
            ], "Visão geral, vendas, detalhes e os painéis de filtro, exportação e troca de loja. Arraste para o lado para ver todas."),
         ]},
        {"title": "Claro e escuro", "html": """
<p>Todas as telas existem nos dois temas. Em vez de inverter as cores, cada token tem um valor próprio para o escuro: o azul de ação fica mais claro, o verde de sucesso mais vivo e as superfícies ganham tons de azul profundo, para manter o contraste e a identidade da marca.</p>
""",
         "media": [
            ("phones", [
                ("vitra-abertura.webp", "Tela de abertura do Vitra com fundo azul escuro e botões Criar conta e Entrar"),
                ("vitra-home.webp", "Visão geral no tema claro"),
                ("vitra-home-dark.webp", "Visão geral no tema escuro"),
            ], "Abertura e visão geral nos temas claro e escuro."),
         ]},
        {"title": "Guia de estilo", "html": """
<p>O projeto foi construído sobre tokens de cor, tipografia, espaçamento e raio, organizados no Figma com variáveis para os dois temas. Os componentes, como botões, campos, chips de filtro, itens de venda, selos de status, painéis inferiores e barra de navegação, usam esses tokens, o que permitiu montar todas as telas e estados com consistência dentro do prazo.</p>
<p>A tipografia é a Lato, legível em tamanhos pequenos e com números claros, essencial para um app de valores.</p>
""",
         "media": [("html", STYLE_GUIDE_VITRA)]},
    ],
},

# ————————————————————————————————————————————————————————————————
"cte": {
    "title": "Cadastro Técnico Estadual",
    "card_line": "Sistema da SUDEMA para empreendedores, consultores e técnicos registrarem atividades licenciadas.",
    "client": "SUDEMA, Governo da Paraíba",
    "summary": "Sistema para empreendedores, consultores e técnicos da SUDEMA registrarem e acompanharem atividades licenciadas, com fluxos pensados para três perfis muito diferentes.",
    "lede": "Documentação da experiência do usuário no Cadastro Técnico Estadual: as interações, interfaces e fluxos do sistema, pensados para garantir usabilidade, eficiência e satisfação de quem o usa.",
    "tags": ["UX/UI Design", "Governo", "Sistema web", "Responsivo"],
    "cover": "cover-cte.webp",
    "cover_alt": "Notebook sobre a mesa exibindo a página inicial do Cadastro Técnico Estadual, com foto da caatinga paraibana ao fundo",
    "case_cover": "cte-mockup.webp",
    "live": ("https://cte.sigma.pb.gov.br/", "cte.sigma.pb.gov.br"),
    "live_label": "Conheça o sistema no ar",
    "case_cover_alt": "Notebook sobre a mesa exibindo a página inicial do Cadastro Técnico Estadual",
    "meta": [
        ("Papel", "UX/UI Designer"),
        ("Cliente", "SUDEMA-PB"),
        ("Ano", "2023"),
        ("No ar", '<a href="https://cte.sigma.pb.gov.br" target="_blank" rel="noopener">cte.sigma.pb.gov.br</a>'),
    ],
    "blocks": [
        {"title": "Introdução", "html": """
<p>Esta documentação tem como foco a experiência do usuário no Cadastro Técnico Estadual (CTE). O objetivo é detalhar as interações, interfaces e fluxos de usuários do sistema, garantindo a usabilidade, a eficiência e a satisfação dos usuários finais.</p>
"""},
        {"title": "Problema a ser resolvido", "html": """
<p>O principal problema é a dificuldade enfrentada pelos empreendedores para cadastrar suas atividades junto à SUDEMA e gerenciar os consultores vinculados à sua conta. Além disso, era preciso melhorar a eficiência do gerenciamento de dados e das interações entre os usuários do sistema.</p>
"""},
        {"title": "Solução", "html": """
<p>A solução proposta é uma plataforma on-line integrada e intuitiva, que facilita o cadastro de atividades pelos empreendedores, simplifica a busca e o vínculo com consultores ambientais qualificados e oferece ferramentas de gerenciamento eficazes para todos os perfis de usuário.</p>
"""},
        {"title": "Princípios e interface", "html": """
<p>O CTE foi desenhado para ser fácil de usar por qualquer pessoa, independentemente da familiaridade com tecnologia, com foco em clareza das informações, consistência entre as telas, feedback imediato a cada ação e suporte por páginas de ajuda e formulário de dúvidas. Na interface, isso se traduz em navegação hierárquica, formulários com descrições, exemplos e validação em tempo real, controles com comportamento consistente, cores e ícones que orientam cada ação e um layout responsivo para computador, tablet e celular.</p>
"""},
        {"title": "Personas", "html": """
<p>O CTE atende três perfis com objetivos e rotinas bem diferentes: a empreendedora que precisa se regularizar, o consultor que faz isso por vários clientes e o técnico que administra o sistema.</p>
""",
         "media": [
            ("img", "cte-personas.webp", "Personas Ana Silva, empreendedora de 43 anos de Campina Grande; Pedro Oliveira, engenheiro ambiental de 34 anos de João Pessoa; e João Santos, técnico ambiental de 56 anos de João Pessoa, com descrição e objetivos", "Personas: Ana Silva (empreendedora), Pedro Oliveira (consultor) e João Santos (técnico)."),
         ]},
        {"title": "Histórias de usuário", "html": """
<h3>Para a empreendedora</h3>
<ul>
  <li>Como Ana Silva, quero cadastrar novas atividades no CTE para obter certificados de regularidade.</li>
  <li>Como Ana Silva, quero visualizar meus dados cadastrais e atualizar meus dados de acesso e contato.</li>
  <li>Como Ana Silva, quero ver o histórico de todas as ações realizadas na minha conta, incluindo as que meu consultor realizou.</li>
  <li>Como Ana Silva, quero aceitar ou recusar solicitações de vínculo de consultores para receber assistência na regularização ambiental.</li>
</ul>
<h3>Para o consultor</h3>
<ul>
  <li>Como Pedro Oliveira, quero solicitar vínculo com empreendedores para ajudá-los no processo de regularização ambiental.</li>
  <li>Como Pedro Oliveira, quero cadastrar e visualizar atividades dos empreendedores vinculados para garantir sua regularidade.</li>
  <li>Como Pedro Oliveira, quero visualizar meus dados cadastrais e atualizar meus dados de acesso e contato.</li>
  <li>Como Pedro Oliveira, quero ver o histórico das ações dos empreendedores com quem tenho vínculo.</li>
</ul>
<h3>Para o técnico</h3>
<ul>
  <li>Como João Santos, quero visualizar, atualizar e excluir qualquer conta de usuário para garantir a integridade do sistema.</li>
  <li>Como João Santos, quero visualizar e excluir atividades dos empreendedores para corrigir informações incorretas ou desatualizadas.</li>
  <li>Como João Santos, quero gerenciar os vínculos de consultores, podendo aceitar, recusar ou remover vínculos conforme necessário.</li>
  <li>Como João Santos, quero atribuir permissões a outros técnicos para auxiliar na administração do CTE.</li>
  <li>Como João Santos, quero ver o histórico das ações de todos os empreendedores do sistema.</li>
</ul>
"""},
        {"title": "Fluxos dos usuários", "html": """
<p>Cada fluxo descreve o caminho de uma persona para cumprir uma tarefa. Abra cada um para ver os passos.</p>

<h3>Empreendedora: Ana Silva</h3>
<details class="flow"><summary>Cadastro de nova atividade</summary><ol>
  <li>Ana acessa o CTE e entra na sua conta.</li>
  <li>Na área do empreendedor, seleciona a opção de cadastrar nova atividade.</li>
  <li>Preenche o número da licença da atividade.</li>
  <li>Depois de revisar as informações, confirma o cadastro.</li>
</ol></details>
<details class="flow"><summary>Gerar certificado de regularidade</summary><ol>
  <li>Ana acessa o menu de cadastros.</li>
  <li>Seleciona a opção de ver os detalhes da atividade.</li>
  <li>Confere as informações e gera o certificado de regularidade para impressão.</li>
</ol></details>
<details class="flow"><summary>Gerenciamento de dados cadastrais</summary><ol>
  <li>Ana decide atualizar seu endereço de e-mail.</li>
  <li>Acessa os dados cadastrais da conta e seleciona a opção de alterar dados de acesso e de contato.</li>
  <li>Atualiza o e-mail e confirma a alteração.</li>
</ol></details>
<details class="flow"><summary>Gerenciamento de vínculos com consultores</summary><ol>
  <li>Ana recebe uma solicitação de vínculo de um consultor.</li>
  <li>Acessa a área de gestão de vínculos e visualiza os documentos do consultor.</li>
  <li>Decide aceitar ou recusar o vínculo.</li>
</ol></details>
<details class="flow"><summary>Histórico de ações na conta</summary><ol>
  <li>Ana acessa o menu de histórico.</li>
  <li>Visualiza quais ações foram realizadas na sua conta e quem as realizou.</li>
</ol></details>

<h3>Consultor: Pedro Oliveira</h3>
<details class="flow"><summary>Solicitação de vínculo com empreendedores</summary><ol>
  <li>Pedro acessa o CTE e entra na sua conta de consultor.</li>
  <li>Procura empreendedores que possam precisar de assistência na regularização ambiental.</li>
  <li>Envia solicitações de vínculo para os empreendedores selecionados.</li>
</ol></details>
<details class="flow"><summary>Cadastro de atividades</summary><ol>
  <li>Pedro visualiza as atividades dos empreendedores vinculados à sua conta.</li>
  <li>Adiciona novas atividades conforme necessário.</li>
</ol></details>
<details class="flow"><summary>Gerar certificado de regularidade</summary><ol>
  <li>Pedro visualiza os detalhes das atividades dos empreendedores vinculados.</li>
  <li>Confere as informações e gera o certificado de regularidade para impressão.</li>
</ol></details>
<details class="flow"><summary>Gerenciamento de dados cadastrais</summary><ol>
  <li>Pedro decide alterar sua senha.</li>
  <li>Acessa os dados cadastrais da conta e seleciona a opção de alterar dados de acesso e de contato.</li>
  <li>Atualiza a senha e confirma a alteração.</li>
</ol></details>
<details class="flow"><summary>Histórico de ações dos empreendedores</summary><ol>
  <li>Pedro precisa conferir quem alterou o e-mail na conta de um empreendedor.</li>
  <li>Acessa o histórico desse empreendedor.</li>
  <li>Visualiza quais ações foram realizadas, quando e por quem.</li>
</ol></details>

<h3>Técnico: João Santos</h3>
<details class="flow"><summary>Gerenciamento de contas de usuário</summary><ol>
  <li>João precisa alterar o telefone de um consultor.</li>
  <li>Acessa o painel de gerenciamento de contas e visualiza os dados cadastrais da conta.</li>
  <li>Atualiza o número de telefone e confirma a ação.</li>
</ol></details>
<details class="flow"><summary>Visualização e exclusão de atividades</summary><ol>
  <li>João visualiza os detalhes de todas as atividades dos empreendedores do CTE.</li>
  <li>Tem permissão para excluir atividades dos empreendedores.</li>
</ol></details>
<details class="flow"><summary>Gerenciamento de vínculos de consultores</summary><ol>
  <li>João revisa os vínculos entre consultores e empreendedores.</li>
  <li>Aceita, recusa ou remove vínculos conforme necessário.</li>
</ol></details>
<details class="flow"><summary>Atribuição de permissões a outros técnicos</summary><ol>
  <li>João precisa configurar o perfil de um novo técnico.</li>
  <li>Entra no painel de perfis e permissões e atribui ao novo técnico autorizações de edição e/ou exclusão.</li>
</ol></details>
<details class="flow"><summary>Histórico de ações dos empreendedores</summary><ol>
  <li>João quer saber por que uma atividade foi excluída.</li>
  <li>Acessa o histórico do empreendedor que tinha a atividade.</li>
  <li>Visualiza qual técnico fez a exclusão e qual foi a justificativa.</li>
</ol></details>
""",
         "media": [
            ("img", "cte-telas.webp", "Telas do Cadastro Técnico Estadual em perspectiva: página inicial, inscrição de empreendedor, lista e detalhes de atividades e central de ajuda", "Algumas telas do CTE: página inicial, inscrição, atividades, detalhes da atividade e central de ajuda."),
         ]},
    ],
},

# ————————————————————————————————————————————————————————————————
"sudema-mais": {
    "title": "Sudema+",
    "client": "SUDEMA, Governo da Paraíba",
    "card_line": "App que reúne notícias, balneabilidade das praias e o acompanhamento de processos de licenciamento ambiental da SUDEMA.",
    "summary": "App mobile que reúne notícias, consulta de balneabilidade e acompanhamento de processos de licenciamento ambiental da SUDEMA.",
    "lede": "Um app que junta num só lugar o que a população e os empreendedores mais procuram na SUDEMA: notícias, se a praia está própria para banho e em que pé está um processo de licenciamento.",
    "tags": ["UX/UI Design", "App", "Governo"],
    "cover": "cover-sudema.webp",
    "cover_alt": "Três celulares com o app Sudema+: início, tela de abertura e mapa de balneabilidade, sobre fundo azul-escuro",
    "case_cover": "sudema-capa.webp",
    "case_cover_alt": "Três celulares com o app Sudema+: início, tela de abertura e mapa de balneabilidade, sobre fundo azul-escuro",
    "meta": [
        ("Papel", "UX/UI Designer"),
        ("Cliente", "SUDEMA-PB"),
        ("Plataforma", "App mobile"),
        ("Foco", "Organização da informação"),
    ],
    "blocks": [
        {"title": "Contexto", "html": """
<p>A SUDEMA atende dois públicos com necessidades bem diferentes: a população, que quer saber se uma praia está própria para banho ou fazer uma denúncia ambiental, e os empreendedores, que acompanham processos de licenciamento no SIGMA. O app centraliza esses serviços num só lugar.</p>
<p>O Sudema+ faz parte do mesmo ecossistema do SIGMA, o sistema de licenciamento da SUDEMA, para o qual também desenhei o design system. A área SIGMA do app parte desses mesmos padrões, para que quem já usa o sistema web reconheça a linguagem no celular.</p>
"""},
        {"title": "O que desenhei", "html": """
<p>Um app com quatro áreas fixas na barra inferior: início, notícias, balneabilidade e SIGMA. A prioridade foi organizar a informação com clareza e dar acesso rápido aos serviços principais.</p>
<h3>Balneabilidade no mapa</h3>
<p>Os trechos monitorados aparecem no mapa com ícones de próprio e impróprio para banho, com filtro por município e trecho e a opção de mostrar só os impróprios. Um toque no ícone mostra o local, a estação de coleta e o resultado.</p>
<h3>Processos no bolso</h3>
<p>A área SIGMA resume solicitações e processos em análise, destaca notificações não respondidas e lista as últimas movimentações. O detalhe de cada processo traz dados, licença para baixar e despachos. Um aviso deixa claro que o app é para consulta e indica o site para novas solicitações.</p>
<h3>Denúncias com contexto</h3>
<p>Antes do botão de denunciar, a tela explica por que denunciar, o que acontece depois e o que conta como infração ambiental.</p>
""",
         "media": [
            ("phones", [
                ("sudema-splash.webp", "Tela de abertura com as marcas do Governo da Paraíba e da SUDEMA sobre foto aérea do litoral"),
                ("sudema-home.webp", "Início com destaques, serviços e últimas notícias"),
                ("sudema-menu.webp", "Menu lateral com notícias, balneabilidade, contato, SIGMA e opção de ativar notificações"),
                ("sudema-noticia.webp", "Notícia aberta com título, subtítulo, data de publicação, foto e texto"),
                ("sudema-balneabilidade.webp", "Mapa de balneabilidade com trechos monitorados e filtros por município e trecho"),
                ("sudema-perfil.webp", "Perfil da pessoa usuária com notificações, edição de perfil, e-mail, senha, sair e desativar conta"),
                ("sudema-sigma-login.webp", "Login do SIGMA com abas para empreendedor e técnico"),
                ("sudema-sigma.webp", "Área SIGMA com resumo de solicitações e processos, atalhos e últimas movimentações"),
                ("sudema-solicitacoes.webp", "Lista de solicitações com selos de status"),
                ("sudema-licencas.webp", "Licenças emitidas com busca e botão para baixar cada licença"),
            ], "Abertura, início, menu, notícia, balneabilidade, perfil e a área de consulta do SIGMA."),
         ]},
    ],
},

# ————————————————————————————————————————————————————————————————
"mapa-das-periferias": {
    "title": "Mapa das Periferias",
    "client": "Secretaria Nacional de Periferias, Ministério das Cidades",
    "card_line": "Homepage do portal que reúne investimentos federais, ações e iniciativas nas periferias do Brasil.",
    "summary": "Homepage do portal que reúne dados sobre as periferias urbanas do Brasil, com foco em clareza visual, navegação e estrutura modular.",
    "lede": "A porta de entrada de um portal que reúne investimentos federais, ações da Secretaria e iniciativas das próprias periferias brasileiras.",
    "tags": ["UI Design", "Governo", "Site"],
    "cover": "cover-mapa.webp",
    "cover_alt": "Notebook apoiado numa mureta exibindo a homepage do Mapa das Periferias, com o logotipo ao lado",
    "case_cover": "mapa-capa.webp",
    "case_cover_alt": "Notebook apoiado numa mureta exibindo a homepage do Mapa das Periferias, com o logotipo ao lado",
    "live": ("https://mapadasperiferias.cidades.gov.br/", "mapadasperiferias.cidades.gov.br"),
    "live_label": "Conheça o site no ar",
    "meta": [
        ("Papel", "UI Designer"),
        ("Cliente", "Secretaria Nacional de Periferias"),
        ("Ano", "2025"),
        ("No ar", '<a href="https://mapadasperiferias.cidades.gov.br" target="_blank" rel="noopener">mapadasperiferias.cidades.gov.br</a>'),
    ],
    "blocks": [
        {"title": "O projeto", "sticky_img": ("mapa-homepage.webp", "Homepage completa do Mapa das Periferias: números do portal, acesso rápido, O que deseja?, Transformação, Ações e projetos, Notícias e Fique por dentro"), "html": """
<p>O Mapa das Periferias reúne dados sobre as áreas periféricas do país: investimentos e obras do Governo Federal, ações desenvolvidas pelos próprios territórios, iniciativas premiadas no Prêmio Periferia Viva e informações levantadas pelo Mapeamento Popular.</p>
<p>Com tanto conteúdo, a homepage precisava ajudar cada pessoa a achar o seu caminho sem se perder. A página prioriza clareza visual, navegação intuitiva, contraste, tipografia e estrutura modular para facilitar a exploração dos dados.</p>
"""},
        {"title": "Decisões", "html": """
<ul>
  <li><b>Números logo na abertura:</b> mais de 3 mil iniciativas cadastradas, 232 premiadas, 877 ações da Secretaria e R$ 10 bi investidos, cada um com uma frase curta que explica o que significa.</li>
  <li><b>Caminhos por intenção:</b> a seção “O que deseja?” separa quem quer fortalecer a comunidade, as iniciativas e projetos ou a própria atuação.</li>
  <li><b>Estrutura modular:</b> blocos independentes para programas, ações e projetos, notícias e cadastro, cada um com uma função clara.</li>
  <li><b>Identidade como estrutura:</b> as cores do Mapa das Periferias marcam cada seção, e o traço das casas desenhado à mão aparece como textura.</li>
  <li><b>Navegação direta:</b> a busca e o mapa interativo ficam fixos no topo, sempre à mão.</li>
</ul>
<p>O resultado é uma homepage que organiza num só lugar o que antes estava espalhado: dados, programas, notícias e o convite para participar, com acesso rápido aos principais serviços da Secretaria.</p>
""",
         "media": [
            ("img", "mapa-final.webp", "Composição com telas do Mapa das Periferias: banner Conecte, transforme, fortaleça, cards do Prêmio Periferia Viva e do Mapeamento Popular e a homepage em navegador", ""),
         ]},
    ],
},

# ————————————————————————————————————————————————————————————————
"labrua": {
    "title": "Website - LabRua",
    "client": "Laboratório de Rua",
    "card_line": "Site para uma associação de planejamento urbano, com a paleta vibrante da identidade da marca.",
    "summary": "Site institucional para o Laboratório de Rua, associação de planejamento urbano, usando a paleta vibrante da identidade para reforçar a personalidade da marca.",
    "lede": "Site institucional para uma associação sem fins lucrativos dedicada ao planejamento urbano e regional, ao desenho urbano e à pesquisa, com mais de dez anos de atuação em cidades brasileiras.",
    "tags": ["UI Design", "Site", "Responsivo"],
    "cover": "cover-labrua.webp",
    "cover_alt": "Telas do site do LabRua em celulares e notebook sobre fundo roxo, com o logotipo no canto",
    "case_cover": "labrua-capa.webp",
    "case_cover_alt": "Telas do site do LabRua em celulares e notebook sobre fundo roxo, com o logotipo no canto",
    "live": ("https://labrua.org", "labrua.org"),
    "live_label": "Conheça o site no ar",
    "meta": [
        ("Papel", "UI Designer"),
        ("Cliente", "LabRua"),
        ("Ano", "2026"),
        ("No ar", '<a href="https://labrua.org" target="_blank" rel="noopener">labrua.org</a>'),
    ],
    "blocks": [
        {"title": "O projeto", "sticky_img": ("labrua-home.webp", "Página inicial completa do site do LabRua: abertura amarela, apresentação do laboratório, eixos de atuação, portfólio, diferenciais e contato"), "sticky_img_mobile": ("labrua-home-mobile.webp", "Página inicial completa do site do LabRua no celular: abertura com a foto da rua, apresentação, eixos de atuação, o que fazemos, diferencial, contato e portfólio, em uma coluna"), "html": """
<p>O LabRua trabalha com planejamento urbano, desenho urbano e regularização fundiária (REURB). O site precisava apresentar uma lista grande de serviços técnicos para prefeituras e comunidades sem perder a energia da marca.</p>
<p>Esse é um projeto próximo da minha formação em Arquitetura e Urbanismo, o que ajudou a organizar os serviços pela forma como os clientes pensam neles.</p>
"""},
        {"title": "Decisões", "html": """
<ul>
  <li><b>A paleta como estrutura</b>: amarelo, azul, rosa e roxo da identidade marcam cada seção, o que deixa claro onde uma termina e a outra começa.</li>
  <li><b>Três eixos de atuação</b>: os serviços foram agrupados em Planejamento Urbano e Regional, Desenho Urbano e REURB, cada um com foto e descrição curta.</li>
  <li><b>Fotos reais das cidades</b>: vistas aéreas e trabalho de campo mostram o que o laboratório faz, sem precisar de ilustração.</li>
  <li><b>Contato visível</b>: formulário e canais de contato aparecem junto ao bloco de diferenciais, antes do rodapé.</li>
</ul>
""",
         "media": [
            ("phones", [
                ("labrua-m-abertura.webp", "Tela de abertura amarela com o logotipo do LabRua"),
                ("labrua-m-home.webp", "Início do site no celular com a frase A rua como laboratório"),
                ("labrua-m-nos.webp", "Página O LabRua com a apresentação da associação"),
                ("labrua-m-eixos.webp", "Eixos de atuação: Desenho Urbano, Planejamento Urbano e Regional e REURB"),
                ("labrua-m-equipe.webp", "Página Equipe com diretores, coordenadores e associados voluntários"),
                ("labrua-m-historia.webp", "Página História com a linha do tempo do laboratório"),
                ("labrua-m-diferencial.webp", "Página Nosso diferencial com formulário de contato"),
            ], "Algumas telas da versão para celular. Arraste para o lado para ver todas."),
         ]},
    ],
},
}
