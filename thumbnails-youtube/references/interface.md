# Interface — thumbnails-youtube

**Quando entra:** Direciona, gera e confere thumbnails de YouTube como par com o título: escolhe a linha de composição pela promessa do vídeo, define ideia focal, rosto, objeto e texto curto, escreve o brief de imagem, faz piloto antes de lote e confere a peça no tamanho real do feed com script. Use para "thumbnail do vídeo", "miniatura do YouTube", "capa do vídeo longo", "refaz a thumb", "thumb não chama clique", "alternativa de thumbnail", "teste A/B de thumbnail". NÃO use para só escrever ou pontuar o texto do título (`yt-package`), capa de artigo ou notícia (`imagens-de-destaque`), capa de Reels/Shorts (`ganchos-de-video`) nem carrossel (`carrossel`).

**Recebe:** ficha de direção ou promessa em uma frase, título de trabalho, o que o vídeo realmente mostra (prova, tela, demonstração), presença do apresentador, regras de marca e executor de imagem autorizado

**Entrega:** par título + thumbnail principal e alternativa, brief de imagem por capa, piloto de 3 capas, folha de prévia em três larguras com zona do carimbo, hipótese de teste e métricas a observar

**Fronteira:** Não garante CTR, não publica nem ativa teste na plataforma; não inventa resultado, número, reação ou logo; rosto e imagem de terceiros exigem direito de uso; lote só depois de piloto aprovado.

## Componentes de contexto

Os caminhos abaixo são relativos à pasta desta skill (as skills da suíte ficam lado a lado na pasta de skills); se a skill citada não estiver instalada, siga sem ela. Abra somente o componente necessário ao pedido. A instrução atual do usuário e as permissões do ambiente prevalecem sobre estes contratos.

- **Contrato comum** — `../roteador-de-skills/references/interfaces/contrato.md`. Para preservar objetivo, autorização, fontes e passagem de trabalho.
- **Interlocutor** — `../roteador-de-skills/references/interfaces/interlocutor.md`. Ao conversar com o usuário ou distinguir interlocutor de autor da peça.
- **Negócio** — `../roteador-de-skills/references/interfaces/negocio.md`. Quando produto, público, promessa, números ou decisão da empresa importarem.
- **Escrita e linguagem** — `../roteador-de-skills/references/interfaces/linguagem.md`. Quando houver texto destinado a um público ou pessoa que assina.
- **Crenças e princípios documentados** — `../roteador-de-skills/references/interfaces/crencas.md`. Quando uma afirmação representar opinião, convicção, posicionamento ou limite.
- **Narrativa** — `../roteador-de-skills/references/interfaces/narrativa.md`. Quando houver progressão de argumento, história, ensino ou oferta.
- **Imagem e componentes visuais** — `../roteador-de-skills/references/interfaces/imagens.md`. Quando houver capa, fotografia, infográfico, carrossel ou visual de apoio.
- **Vídeo e movimento** — `../roteador-de-skills/references/interfaces/video.md`. Quando houver roteiro, áudio, montagem, animação, legendas ou render.
- **Formatos e documentos** — `../roteador-de-skills/references/interfaces/formatos.md`. Ao escolher o artefato, o canal e o executor de documento ou peça.
- **Evidência de mercado e decisão** — `../roteador-de-skills/references/interfaces/mercado.md`. Quando conteúdo, planejamento, análise ou sistema depender de mercado, comportamento, oferta ou delegação de tarefas; dispensar pesquisa em tarefa simples.

## Relações

- **Quando o texto do título precisar de lint de truncamento, repetição e vagueza → yt-package** (`externa:yt-package`). Entregue: título candidato, texto da capa, promessa e regras de marca que prevalecem sobre o script. Localização: `../yt-package/SKILL.md`.
- **Quando a geração reaproveitar o pipeline de imagem do projeto → imagens-de-destaque** (`propria:imagens-de-destaque`). Entregue: brief de imagem por capa, referências autorizadas, dimensões 1280×720 e pasta de saída. Localização: `../imagens-de-destaque/SKILL.md`.
- **Quando a capa precisar casar com a abertura editada do vídeo → producao-de-video** (`propria:producao-de-video`). Entregue: par título + thumbnail aprovado, promessa e primeira unidade que a confirma. Localização: `../producao-de-video/SKILL.md`.

## Passagem e verificação

Passe objetivo, fatos com fonte, decisões já tomadas, artefatos, restrições e pendências. Reutilize o briefing; pergunte somente o que ainda muda materialmente a execução. Encaminhamento não é autorização para delegar a outro agente, publicar, enviar, gastar ou alterar outro sistema.

Conferir duração, sincronismo, narrativa, texto na tela, áudio, proporção, quadros representativos e arquivo final.

A skill seguinte preserva a distinção entre fato, hipótese, exemplo e proposta. Memória pessoal, voz assinada e fatos do negócio permanecem nas respectivas fontes.
