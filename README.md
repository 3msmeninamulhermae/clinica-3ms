# clinica3ms.pt

Site público da **Clínica 3m's** (Correia & da Gama, Lda.), em https://clinica3ms.pt.
É publicado automaticamente pelo **GitHub Pages** a partir do ramo `main`. Cada alteração enviada para `main` fica no ar em 1 a 2 minutos.

## Estrutura

| Ficheiro / pasta | O que é |
| --- | --- |
| `index.html` | O site inteiro numa só página. As "páginas" (Especialidades, Equipa, Academia, Termos…) são secções `.page` que o JavaScript mostra e esconde. |
| `terapia-de-casal/`, `psicologia-infantil-e-adolescentes/`, `avaliacao-phda/`, `aconselhamento-parental/` | Páginas próprias de especialidade, com endereço, título e descrição próprios para o Google. **São geradas** a partir do `index.html` pelo script `tools/gerar-paginas.py`. Não se editam à mão. |
| `tools/gerar-paginas.py` | Gera as páginas de especialidade. Para acrescentar uma especialidade, junta-se uma entrada à lista `PAGINAS`. |
| `comecar/index.html` | Página de entrada para quem vem do Instagram e do botão "Marcar" do perfil Google. Tem `noindex`, por isso não aparece nas pesquisas do Google. |
| `images/` | Fotografias da clínica, da equipa, logótipos da imprensa e de pagamentos. |
| `CNAME` | Domínio `clinica3ms.pt` (não mexer). |
| `robots.txt` | Regras para os motores de pesquisa e para os robôs de IA. |
| `sitemap.xml` | Lista de páginas para o Google: a página inicial e as páginas de especialidade. |

## Regras do `index.html`

- **Um só `<h1>`** (o título da página inicial). Os títulos das outras secções são `<h2 data-hx>`. O atributo `data-hx` faz com que tenham exactamente o mesmo aspecto de um `<h1>`. Ao criar uma secção nova, usar `<h2 data-hx>`, e não `<h1>`.
- **Imagens:** as que ficam abaixo do topo da página levam `loading="lazy" decoding="async"`.
- **Google Analytics 4** (`G-QNCDQKJ76N`): os eventos de conversão estão no bloco "TRACKING DE CONVERSÕES" e no formulário da lista de espera:
  - `marcar_consulta`, `clique_whatsapp`, `clique_telefone`, `clique_email`, `login_cliente`
  - `abrir_lista_espera`, `inscricao_lista_espera` (Clínica 3m's Lourinhã)
- **Lista de espera da Lourinhã:** é enviada pelo Web3Forms para `geral@clinica3ms.pt`.

## Como publicar uma alteração

1. Editar o ficheiro (ou carregá-lo em *Add file → Upload files*). **Se mudou o `index.html`**, correr `python3 tools/gerar-paginas.py` e publicar também as pastas das especialidades, para ficarem iguais.
2. Escrever no commit uma mensagem que diga **o que mudou** (por exemplo, "Actualiza horário de Dezembro"), e não "Add files via upload".
3. Fazer o commit para `main` e confirmar em https://clinica3ms.pt passados 1 a 2 minutos.
