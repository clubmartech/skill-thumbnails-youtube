# Contexto do projeto — thumbnails de YouTube

Camada de configuração desta skill: o que muda de um canal para outro. O `SKILL.md` descreve o método; aqui ficam os campos do contexto, as regras de marca aplicadas à capa, as famílias visuais e as armadilhas da geração.

## Campos usados

Arquivo `CONTEXTO-DO-PROJETO.md` (raiz do projeto, ou o caminho em `CONTEXTO_PROJETO`). Modelo completo: `CONTEXTO-DO-PROJETO.modelo.md` da suíte.

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
| --- | --- | --- | --- |
| `marca.nome` | assinatura e logo quando a capa leva marca | Empresa Exemplo | recomendado |
| `marca.tom_de_voz` | tom do texto da capa (provoca a prática, nunca rotula quem assiste) | direto e próximo | recomendado |
| `marca.palavras_evitar` | superlativos e termos que a marca não usa na capa | "fim de", "segredo" | opcional |
| `marca.config_visual` | caminho do `marca.json`: cores, fontes e logo | ./marca.json | recomendado |
| `mercado.idioma` e `mercado.paises` | idioma do texto da capa; referências culturais e rostos | es-MX; pt-PT | recomendado |
| `canais.ativos` | confirma que há canal de vídeo e quais formatos | YouTube, Shorts | opcional |
| `operacao.aprovacao` | quem aprova o piloto, o lote e a publicação | gerente de conteúdo | recomendado |
| `operacao.regras_do_projeto` | guard-rails de publicação | ./REGRAS.md | opcional |

**Sem o campo:** sem `marca.json`, use paleta neutra (azul `#2563EB`, `#0F172A`, destaque `#F59E0B`, fundo branco, texto `#111827`, fonte Inter) e avise; sem `marca.tom_de_voz`, pergunte uma frase de tom antes de escrever o texto; sem `operacao.aprovacao`, peça a aprovação do piloto ao usuário na hora. Nunca invente valores.

## Fontes que vencem esta skill

Em divergência com o `SKILL.md` ou com `yt-package`, vencem as fontes do **seu** projeto, quando existirem: guia de identidade visual (cor, fonte, pesos, logo, fundo), guia de tom e termos proibidos, foto oficial do apresentador, ficha de voz do apresentador nos títulos e guard-rails de publicação. Se não existirem, valem o `marca.json` e `marca.tom_de_voz`.

## Regras de marca aplicadas à thumbnail

Preencha com a decisão do seu projeto; as linhas abaixo são o **padrão recomendado** e o que cada decisão afeta:

- **Capitalização e peso do texto da capa.** Capa em caixa alta com fonte pesada e condensada é comum e legível no feed pequeno (texto composto: `fontes.titulo` em 800–900, caixa alta, tracking −1 a −3 px; texto desenhado pelo gerador: "heavy condensed sans-serif, all caps"). Se o seu guia de marca proíbe caixa alta ou pesos extremos, registre a **exceção só para a thumbnail** (o título do vídeo segue a capitalização normal do idioma). Sem decisão registrada, pergunte antes de fixar.
- **Duas linhas, até três palavras:** branco (ou `cores.texto`) + palavra-chave na cor de destaque (`cores.destaque`) com contraste alto sobre o fundo. O teto de "duas palavras em caixa alta" do lint de `yt-package` vale para o título do vídeo, não para a capa.
- **Fundo:** preto ou branco puros, ou cena fotográfica. Nunca cinza.
- **Cor:** a cor primária da marca como detalhe; acentos com função semântica (alerta, contraste), nunca como protagonista. **Um acento por capa.**
- **Tom:** a capa provoca a prática, o mercado ou a crença, nunca rotula quem assiste. Sem urgência artificial, superlativo espetacular ou "fim de [categoria]" e equivalentes.

## Exemplos de texto triados por essas regras (tecnologia e marketing)

| Proposta | Situação | Versão no padrão |
| --- | --- | --- |
| "O FIM DO MARKETING?" | reprovada: superlativo espetacular | "MARKETING ≠ CAMPANHA" |
| "VOCÊ ESTÁ PRONTO?" | reprovada: rotula e pressiona quem assiste | "O PAPEL MUDOU" |
| "TUDO MUDOU" | reprovada: vaga | "O QUE MUDOU" |
| "EU TESTEI" | só com teste real documentado | "EU TESTEI" |
| "SEUS DADOS MENTEM?" | dentro do tom (provoca o dado) | "SEUS DADOS MENTEM?" |
| "O PROBLEMA É OUTRO" | dentro do tom | "O PROBLEMA É OUTRO" |
| "DINHEIRO JOGADO FORA?" | aceitável com prova no vídeo | "DINHEIRO JOGADO FORA?" |

São exemplos de raciocínio, não aprovação de pauta; refaça a tabela no seu nicho (uma clínica, uma loja, um SaaS têm outras crenças a provocar).

## Executor de imagem e rosto do apresentador

- **Gerador:** Codex CLI (ou outro gerador de imagem), sequencial, modelo mais barato que entregue a mesma imagem; mesma regra e scripts de `imagens-de-destaque` (`gerar_lote.py`; variáveis `CODEX_MODELO` e `CODEX_MODELO_RESERVA`). Nunca paralelizar gerações.
- **Rosto do apresentador:** gere a cena do zero, nunca no modo de edição de uma imagem base (a base preserva cabeça grande e testa alta, defeitos já reprovados). Use uma folha de referência com vários ângulos e uma descrição textual do rosto, guardadas **fora da pasta compartilhada do projeto** (vetor e fotos de rosto são dado pessoal; guarde só o que o apresentador autorizou). Método de identidade: `acervo-de-midia/references/preservacao-de-identidade.md`. Toda imagem de IA com rosto passa por duas checagens contra as referências reais: semelhança de identidade (métrica) e conferência visual de proporção (cabeça, testa, bochecha, rosto fino ou envelhecido).
- **Foto real:** quando a capa usar foto em vez de geração, só a foto oficial registrada pelo projeto.
- **Saída:** pasta do trabalho (`ATIVOS_DIR` ou a do vídeo), nunca na raiz do projeto. Arquivo final em JPG 1280×720.

## Padrão das capas mais chamativas (aplicar)

Num conjunto próprio de dezenas de thumbnails, as que mais funcionaram seguem:

| Exemplo de ideia | Por que funciona |
| --- | --- |
| rosto com metade virando partícula ("você virou dado") | o conceito acontece no rosto; 3 palavras |
| escorredor com pessoas caindo, segurado pelo apresentador ("o funil vaza") | metáfora física legível |
| rolo de nota fiscal gigante ("ferramenta demais") | rolo = custo; expressão de preocupação |
| régua de tomadas soltando faísca ("gambiarra") | risco visível; sorriso nervoso |
| cabo de guerra, contraste lado a lado | conflito em uma cena; ressalva: fundo fora da paleta |

1. **Rosto grande (≈40% da altura) com emoção ligada ao conceito:** preocupação, ceticismo, nervosismo. Nunca neutro.
2. **Objeto físico em ação na mão dele:** segurar, puxar, mostrar. O objeto é a metáfora, não um enfeite flutuando.
3. **Duas ou três palavras em duas linhas, enormes:** branco + palavra-chave na cor de destaque (o destaque claro contrasta mais que a cor primária clara em fundo escuro).
4. **Unidade de série:** mesma roupa-tipo, mesma luz de recorte (rim light na cor da marca), fundo escuro.

Ressalvas comuns: elementos demais, mascote ou marca caindo na zona do carimbo de duração, fundo de cor fora da paleta, vermelho e amarelo como protagonistas, boné ou roupa com logo.

## Duas famílias visuais pelo tipo de vídeo

Escolha a família **antes** da linha de composição, pelo tipo do vídeo, não pelo gosto da rodada.

| | **Vídeos gerais** — cena fotográfica | **Vídeos educativos** — colagem |
| --- | --- | --- |
| Quando | opinião, mercado, novidade, conflito, bastidor, comparação de posturas | conceito, "o que é", tutorial, aula, explicação de método ou ferramenta |
| Composição | foto cinematográfica; o apresentador **em ação** no centro da cena (cabo de guerra, tela dividida certo × errado, objeto na mão); cenário real ou fumaça e luz de estúdio | papel rasgado nas cores da marca com fita adesiva; **faixa na cor de destaque atrás da palavra-chave** (texto escuro sobre a faixa); objetos 3D foscos que explicam **ou** o apresentador recortado com contorno branco, apontando para o texto; mascote (se houver) no canto |
| Texto | caixa alta condensada branca; rótulo em selo quando há lados (CERTO ✓ na cor de destaque, ERRADO ✗ em vermelho) | caixa alta condensada; palavra-chave na faixa; até três linhas |
| Ajuste obrigatório | fundo na cor da marca (nunca azul genérico como protagonista); nada de marca em boné ou roupa; vermelho só como acento do "errado" | no máximo três objetos além do texto; mascote fora do canto inferior direito (zona do carimbo); ícone só quando explica |

Vídeo educativo sem apresentador usa a colagem só com objetos. Um vídeo que mistura três sinais e um checklist é educativo: a versão em colagem segue o padrão.

## Piloto

O piloto de 3 capas (uma por linha de composição) serve para o responsável escolher o padrão visual. Registre aqui a decisão, com data e ID do vídeo, e aplique o padrão escolhido aos próximos. Se o padrão mudar depois de um piloto (por exemplo, de capitalização de frase para caixa alta), refaça o piloto antes de usá-lo.

## Armadilhas da geração

- **Codex copiando imagem alheia:** numa rodada, o `codex exec` não chamou o `image_gen`, procurou PNG/JPG recentes em `/private/tmp` e copiou uma imagem de outra sessão como se fosse a geração (540×250, 8 KB). Trava: o prompt manda copiar só de `~/.codex/generated_images/` e responder FALHOU se a ferramenta falhar; o script aceita a cena só se ela tiver 1024 px ou mais de largura e o log citar `generated_images`.
- **Codex procurando só no primeiro nível:** o `image_gen` grava em `~/.codex/generated_images/<id-da-sessão>/exec-*.png`. Em duas rodadas o Codex buscou com `find -maxdepth 1`, não achou e respondeu FALHOU, embora a imagem existisse. Recuperação segura: pegar o PNG da subpasta cujo nome é o id de sessão que aparece no log daquela rodada. No prompt, diga que o arquivo fica numa subpasta com o id da sessão. A trava aceita a cena só se for idêntica (`cmp`) ao PNG da sessão daquela rodada.
- **Texto desenhado pelo gerador × composto:** na colagem, o texto desenhado pelo gerador integra melhor com o papel e a faixa (confira a grafia sempre). Na cena fotográfica, compor o texto com a fonte da marca dá mais controle: a cena sai sem texto e o texto entra no compositor, garantindo fonte, capitalização e cor.
- **Mascote ou ícone oficial:** cole o arquivo oficial depois, com contorno branco, no canto livre; nunca deixe o gerador desenhá-lo.
- **Recorte:** o gerador entrega 3:2; peça margem em cima e embaixo e recorte 16:9 no compositor (tamanho de fonte automático pela largura; desloque a cena quando a palavra é longa).

## Benchmarks que informaram as linhas

- Estudo de thumbnails de canais de referência (dezenas de capas inspecionadas) e um benchmark externo de cem vídeos de criadores de áreas diversas. Aproveitado: as quatro linhas de composição e a "tese em uma palavra". Limites: inventários citados nem sempre existem para reconferir, alguns títulos da amostra vêm corrompidos, e paleta e tipografia de criador de referência contrariam o guia da própria marca e devem ser descartadas. **Nenhum número de benchmark entra em peça.**
