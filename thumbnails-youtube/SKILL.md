---
name: thumbnails-youtube
description: >-
  Direciona, gera e confere thumbnails de YouTube como par com o título: escolhe a linha de
  composição pela promessa do vídeo, define ideia focal, rosto, objeto e texto curto, escreve o
  brief de imagem, faz piloto antes de lote e confere a peça no tamanho real do feed com script.
  Use para "thumbnail do vídeo", "miniatura do YouTube", "capa do vídeo longo", "refaz a thumb",
  "thumb não chama clique", "alternativa de thumbnail", "teste A/B de thumbnail". NÃO use para
  só escrever ou pontuar o texto do título (`yt-package`), capa de artigo ou notícia
  (`imagens-de-destaque`), capa de Reels/Shorts (`ganchos-de-video`) nem carrossel (`carrossel`).
license: MIT
metadata:
  author: "Dionatha Rodrigues - Club Martech"
---

<!-- INTERFACE:BEGIN -->
## Interface de entrada e passagem

Consulte [o contrato desta skill](references/interface.md) quando precisar escolher contexto, formato ou encaminhar o resultado. Ele define entrada, saída, limites e relações; o método específico continua abaixo.
<!-- INTERFACE:END -->

# Thumbnails de YouTube — uma promessa, duas superfícies

A thumbnail e o título são uma unidade de clique. Quando a imagem repete o título, metade da
superfície diz a mesma coisa duas vezes; quando promete o que o vídeo não entrega, o clique vira
abandono nos primeiros segundos. Esta skill decide a imagem a partir da promessa, não da estética
de um criador de referência.

## Antes de começar: contexto do projeto

Esta skill se adapta ao seu canal pelo arquivo de contexto do projeto (`CONTEXTO-DO-PROJETO.md` na raiz do projeto, ou o caminho em `CONTEXTO_PROJETO`) e pelo `marca.json` (`MARCA_CONFIG`: cores, fontes, logo). Campos que ela usa: `marca.nome`, `marca.tom_de_voz`, `marca.palavras_evitar`, `marca.config_visual`, `mercado.idioma`, `mercado.paises`, `canais.ativos`, `operacao.aprovacao`, `operacao.regras_do_projeto`. Se o arquivo não existir ou faltar um campo necessário, pergunte ao usuário só o que faltar para a tarefa atual e ofereça gravar no arquivo (modelo em `references/contexto-do-projeto.md`). Nunca invente valores. Leia o contexto antes de gerar.

## Entrada

Reaproveite a ficha de direção do roteiro quando existir (promessa, abertura, primeira unidade que
paga a promessa, título de trabalho). Sem ela, peça só: tema, promessa em uma frase, o que o vídeo
realmente mostra (prova, tela, demonstração) e se o apresentador aparece. Não invente resultado,
número, reação ou logo para a capa.

## Processo

1. **Escreva a promessa e a pergunta da capa.** Promessa: o que o espectador ganha. Pergunta: o
   que a imagem faz a pessoa querer saber que o título não respondeu.
2. **Escolha a família visual pelo tipo de vídeo** (geral ou educativo, com referências e ajustes
   no contexto do projeto) e depois a **linha de composição** pela tabela abaixo. Uma principal e uma alternativa de linha
   diferente; nunca duas variações da mesma ideia.
3. **Feche o par com o título.** Título carrega o assunto pesquisável; a capa acrescenta tensão,
   contraste ou consequência. O texto da capa nomeia a dor ou a situação de quem assiste, ou do
   cliente dele, nunca só o tema (regra de peças de rede social, que vale também para a capa). Rode o lint do título em `yt-package` (`title.py --title ... --thumb ...`)
   e aplique as regras de marca do contexto quando divergirem do script.
4. **Escreva o brief de imagem** por capa: ideia focal, rosto (expressão e direção do olhar),
   objeto ou elemento concreto, texto exato, fundo, posição de cada camada e o que fica fora da
   zona do carimbo de duração (canto inferior direito).
5. **Gere um piloto de 3** (principal, alternativa, uma variação de texto) antes de qualquer lote.
   Lote só depois de aprovação explícita do piloto.
6. **Confira no tamanho real** com `scripts/conferir_thumb.py` (abaixo): dimensões, peso, formato e
   folha de prévia em três larguras de feed com a zona do carimbo marcada. Olhe a folha; o script
   mede, não julga gosto.
7. **Entregue** as capas, o par título + thumbnail, a hipótese de cada alternativa e o que medir
   (CTR por origem de tráfego e retenção dos primeiros 30 s juntos; CTR alto com queda imediata é
   promessa quebrada). Publicar e ativar teste no YouTube é do humano.

## Linhas de composição

| Linha | Quando a promessa é… | Composição | Texto |
| --- | --- | --- | --- |
| **Conflito** | contradição, falha, crença questionada | rosto + dois elementos em choque ou um sistema quebrando | pergunta ou negação curta |
| **Descoberta / experimento** | teste real, demonstração, bastidor documentado | rosto + interface, objeto ou resultado legível que o vídeo mostra | ação ou resultado real |
| **Transformação** | mudança de mercado, de papel ou de processo | rosto + estado antes → depois de um sistema | o que mudou, em poucas palavras |
| **Tese em uma palavra** | ensaio, análise de fenômeno, pensamento sistêmico | metáfora visual única, rosto opcional | uma palavra que resume a tese |

## Regras da peça

- **Uma ideia focal.** No máximo três elementos: rosto, objeto, texto. Quarto elemento vira ruído
  no tamanho do feed.
- **Texto curto e diferente do título.** Até três palavras; nunca repete o título; legível na menor
  largura da folha de prévia.
- **Rosto quando autoria ajuda.** Expressão natural ligada à pergunta (dúvida, atenção, descoberta);
  espanto exagerado não é padrão. O rosto não cobre a ideia focal.
- **Objeto em ação, não flutuando.** A metáfora física funciona melhor na mão do apresentador
  (segurar, puxar, mostrar) do que solta na cena. A emoção do rosto responde ao objeto.
- **Elemento concreto, não decoração.** Logo de ferramenta só quando a ferramenta é o assunto;
  interface só se legível; gráfico só com dado que o vídeo sustenta.
- **Zona do carimbo livre.** Nada essencial no canto inferior direito.
- **Promessa paga.** A primeira unidade do vídeo confirma o que a capa perguntou. Se não confirma,
  troque a capa, não o vídeo.

## Conferência

```bash
python3 scripts/conferir_thumb.py capa.jpg [outra.jpg ...] --saida pasta-da-folha
```

Reprova o que não está em 16:9, abaixo de 1280×720, acima do peso máximo da plataforma (`--max-mb`,
padrão 2) ou fora de JPG/PNG. Gera `folha-thumbs.jpg` com cada capa em três larguras de feed e a
zona do carimbo marcada em vermelho. Avisos de borda (texto encostado) e de fundo acinzentado são
leitura obrigatória, não bloqueio automático.

## Limites

Nenhuma capa garante CTR. Pontuação editorial e preferência visual são hipóteses até haver dados do
próprio canal. Imagem e voz de terceiros exigem direito de uso; rosto de pessoa real só com
autorização (a dela, e a do responsável do canal). Texto e imagem gerados por IA passam por revisão humana antes de publicar.

## Conecta com

| Quando o trabalho for… | Vá para |
| --- | --- |
| Texto do título: truncamento, repetição, vagueza | `yt-package` |
| Promessa, abertura e roteiro que a capa precisa confirmar | `ganchos-de-video` · `roteiro-video` (ou a skill de roteiro do seu canal) |
| Cor, fonte, logo e regra de linguagem da marca | `identidade-de-marca` |
| Retrato do apresentador gerado por IA | `acervo-de-midia` (`references/preservacao-de-identidade.md`) e a skill de retrato do seu projeto, se houver |
| Capa de artigo, verbete ou notícia | `imagens-de-destaque` |
| Diagnóstico de CTR e retenção depois de publicar | `yt-retention` · `analisar-performance` |
| Edição do vídeo longo que a capa embala | `producao-de-video` |
