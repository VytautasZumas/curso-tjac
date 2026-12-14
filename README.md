# Criptoativos: Fundamentos Tecnológicos, Regulação e Persecução Penal

Material do curso oferecido pela ESJUD ao Tribunal de Justiça do Estado do Acre.
Professores: Lister Caldas Braga Filho (Promotor de Justiça, SP) e Vytautas F S Zumas (Delegado de Polícia Civil, GO).

Site: https://cursotjac.vercel.app (publicado pelo Vercel a cada push; o GitHub Pages ficou travado em dez/2026)

| Página | Conteúdo |
|---|---|
| `index.html` | Página de abertura, com links para os dois dias e o exercício |
| `dia-01/` | Slides do Dia 01 (tecnologia) |
| `dia-02/` | Slides do Dia 02 (direito e investigação) |
| `laboratorio-troco/` | Exercício interativo Laboratório do troco (link no slide "Laboratório do troco" do Dia 01) |

## Como apresentar

Setas do teclado, espaço ou clique avançam (clique no quarto esquerdo volta). **F** tela cheia, **Home/End** primeiro e último slide. O endereço `dia-01/#70` abre direto no slide 70. Os vídeos começam no clique.

## Como atualizar

Os slides são editados nos artefatos do Claude. Para trazer uma versão nova:

1. Copiar `deck.json`, `deck.css` e `slides/*.html` do artefato para `src/dia-0N/`.
2. Baixar para `dia-0N/assets/` as imagens e vídeos novos (`/_blob/<id>` vira `assets/<id>.<ext>`).
3. Rodar `python3 tools/build.py`, que remonta `dia-01/index.html`, `dia-02/index.html` e a página de abertura.

O visualizador fica em `tools/viewer.html` e a página de abertura em `tools/home.html`.

## PDF para download

`pdf/criptoativos-tjac-dias-1-e-2.pdf` traz o Dia 1 seguido do Dia 2, um slide por página (16:9), no estado final de cada slide e sem notas do professor. Para gerar de novo depois de mudar um deck (requer `pip install playwright img2pdf pypdf` e o Chrome):

```
python3 tools/build.py
python3 tools/pdf/render.py dia-01 /tmp/pdf/d1
python3 tools/pdf/render.py dia-02 /tmp/pdf/d2
python3 tools/pdf/montar.py 85 pdf/criptoativos-tjac-dias-1-e-2.pdf /tmp/pdf/d1 /tmp/pdf/d2
python3 tools/build.py   # atualiza o tamanho mostrado na abertura
```
