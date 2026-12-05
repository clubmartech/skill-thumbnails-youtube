# thumbnails-youtube

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Design e visual**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Direciona, gera e confere thumbnails de YouTube como par com o título: escolhe a linha de composição pela promessa do vídeo, define ideia focal, rosto, objeto e texto curto, escreve o brief de imagem, faz piloto antes de lote e confere a peça no tamanho real do feed com script.

**Quando usar.** Use para "thumbnail do vídeo", "miniatura do YouTube", "capa do vídeo longo", "refaz a thumb", "thumb não chama clique", "alternativa de thumbnail", "teste A/B de thumbnail".

**Quando não usar.** NÃO use para só escrever ou pontuar o texto do título (`yt-package`), capa de artigo ou notícia (`imagens-de-destaque`), capa de Reels/Shorts (`ganchos-de-video`) nem carrossel (`carrossel`).

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Tenha em mãos o tema, a promessa do vídeo em uma frase e o título de trabalho; diga se o apresentador aparece.
2. Peça um piloto de três capas, uma por linha de composição (conflito, descoberta, transformação ou tese em uma palavra).
3. Aprove o piloto antes de qualquer lote e confira o par título e capa.
4. Rode conferir_thumb.py nas capas finais e olhe a folha de prévia nas três larguras do feed.

## Exemplo

**Pedido ao agente:**

> Vídeo de 12 minutos em que testo três planilhas de controle financeiro para freelancers em Lisboa. Quero a thumbnail.

**O que você recebe:**

Promessa e pergunta da capa; piloto com três capas (principal na linha 'descoberta', alternativa em 'conflito', variação de texto), cada uma com até três palavras diferentes do título e zona do carimbo livre; brief de imagem por camada e hipótese a medir (CTR e retenção dos primeiros 30 segundos).

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`thumbnails-youtube/` neste repositório ou `~/.claude/skills/thumbnails-youtube/` depois de instalar):

```bash
python3 scripts/conferir_thumb.py --help
```

## O que vem no repositório

```
SKILL.md
references/
  contexto-do-projeto.md
  interface.md
scripts/
  conferir_thumb.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `marca.nome` | Empresa Exemplo |
| `marca.tom_de_voz` | ex.: direto e próximo; técnico e sóbrio; divertido |
| `marca.palavras_evitar` | termos que a marca não usa |
| `marca.config_visual` | caminho do `marca.json` (paleta, fontes, logo) |
| `mercado.idioma` | ex.: pt-BR, pt-PT, es-MX, en-US |
| `mercado.paises` | ex.: Brasil; Portugal; México; Estados Unidos |
| `canais.ativos` | site, blog, e-mail, Instagram, LinkedIn, YouTube, WhatsApp, comunidade, mídia paga… |
| `operacao.aprovacao` | quem aprova antes de publicar |
| `operacao.regras_do_projeto` | arquivo de regras/guardrails do projeto, se houver |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

Esta skill **não lê variável de ambiente**.

## Identidade visual (`marca.json`)

Os scripts e modelos visuais leem cores, fontes e logo do `marca.json` (caminho em `MARCA_CONFIG`; padrão
`marca.json` na raiz do projeto). Sem ele, usam uma paleta neutra e avisam. Partida: `marca.exemplo.json`
deste repositório. Para criar a identidade do zero, use a skill
[`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca).

## Requisitos

**Pacotes Python** (Python 3.10+)

```bash
python3 -m pip install pillow
```

## Instalação

```bash
gh repo clone clubmartech/skill-thumbnails-youtube
cd skill-thumbnails-youtube
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `thumbnails-youtube` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`acervo-de-midia`](https://github.com/clubmartech/skill-acervo-de-midia)
- [`carrossel`](https://github.com/clubmartech/skill-carrossel)
- [`ganchos-de-video`](https://github.com/clubmartech/skill-ganchos-de-video)
- [`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca)
- [`imagens-de-destaque`](https://github.com/clubmartech/skill-imagens-de-destaque)
- [`producao-de-video`](https://github.com/clubmartech/skill-producao-de-video)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)

Complementares de terceiros, opcionais (se instaladas, a skill aproveita): `yt-package`.

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
