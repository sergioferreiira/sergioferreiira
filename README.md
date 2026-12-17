<p><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/cabecalho.svg" width="100%" alt="Sergio Ferreira. Software para lojas de card game."></p>

Sou gerente geral de uma loja de card games e escrevo os programas que ela usa. Avaliar carta no balcão, cadastrar em lote, calcular custo, vender em evento: eu faço esse trabalho, vejo onde ele trava e construo a ferramenta.

Sou formado em Análise e Desenvolvimento de Sistemas. Hoje estudo dados, matemática e IA aplicada.

[nomatcg.com.br](https://www.nomatcg.com.br) · [dev.sergioferreira@gmail.com](mailto:dev.sergioferreira@gmail.com) · [Instagram](https://www.instagram.com/dev.sergioferreira/)

## Projetos

<p align="center">
  <a href="https://www.nomatcg.com.br"><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/carta-noma.svg" width="264" alt="NOMA TCG: plataforma de eventos. Em produção."></a>
  <a href="#como-cada-um-funciona"><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/carta-tcg-scan.svg" width="264" alt="TCG Scan: cadastro de cartas em lote. Em uso."></a>
  <a href="#como-cada-um-funciona"><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/carta-central-de-notas.svg" width="264" alt="Central de Notas: custos e notas fiscais. No ar."></a>
  <a href="#como-cada-um-funciona"><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/carta-meta-scout.svg" width="264" alt="Meta Scout: análise de torneios. Em uso."></a>
  <a href="#como-cada-um-funciona"><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/carta-ferramentas.svg" width="264" alt="Ferramentas: extensão de navegador. Em construção."></a>
</p>

### Como cada um funciona

O código desses projetos é privado, porque eles são de uso comercial ou ainda estão em construção. Abaixo conto o problema de cada um e uma decisão que tomei no caminho.

<details>
<summary><b>NOMA TCG</b>: vender em evento sem perder o controle do estoque</summary>
<br>

**Problema.** Num evento, a loja compra e vende carta ao mesmo tempo, com várias pessoas no estande e pouco tempo por cliente.

**O que faz.** Reúne estoque, compra, caixa e venda num sistema só, usado no computador e no celular. O vendedor lê o código da carta com a câmera. Cada ação fica registrada com o nome de quem fez.

**Decisão.** Uma compra só entra no estoque depois que o caixa confere a carta e marca como o cliente foi pago. É um passo a mais, e evita vender o que ainda não foi conferido.

**Situação.** Em produção em [nomatcg.com.br](https://www.nomatcg.com.br), já usado em evento.
</details>

<details>
<summary><b>TCG Scan</b>: cadastrar uma pilha de cartas sem digitar uma por uma</summary>
<br>

**Problema.** Cadastrar carta avulsa à mão é lento, e cada jogo tem suas coleções, versões e tipos de foil.

**O que faz.** Lê a pilha num scanner de mesa, reconhece cada carta e gera o arquivo de cadastro da loja. Atende vários jogos.

**Decisão.** No começo, o que o programa reconhecia já ia como certo, e os erros viravam retrabalho. Hoje toda carta passa por uma tela de revisão antes de seguir.

**Tecnologia.** Python no computador da loja, com JavaScript no navegador.
</details>

<details>
<summary><b>Central de Notas</b>: saber quanto cada produto custou de verdade</summary>
<br>

**Problema.** O nome que vem na nota fiscal nem sempre é o do produto na prateleira. Sem essa ligação, não dá para saber o custo nem até onde o preço pode baixar.

**O que faz.** Liga cada item da nota ao produto da loja, para mostrar custo, estoque e tempo parado.

**Decisão.** As permissões são separadas: quem recebe a mercadoria só lança a nota, e o vínculo com o documento oficial fica com o dono.

**Tecnologia.** React, TypeScript e SQLite.
</details>

<details>
<summary><b>Meta Scout</b>: comprar o que vai vender</summary>
<br>

**Problema.** A procura por uma carta muda conforme os resultados dos torneios, e acompanhar isso à mão em vários jogos não dá.

**O que faz.** Reúne listas de torneio, mostra as cartas mais usadas por formato e cruza com o estoque para apontar o que repor. Exporta tudo em planilha.

**Decisão.** Ele nunca começa sozinho e faz o mínimo de consultas possível, para não pesar nos sites que visita.

**Tecnologia.** JavaScript.
</details>

<details>
<summary><b>Ferramentas</b>: uma extensão no lugar de vários scripts soltos</summary>
<br>

**Problema.** As automações da loja cresceram uma a uma. Ficou difícil saber qual versão roda em cada computador.

**O que faz.** Junta tudo numa extensão de navegador própria, com atualização em um clique.

**Decisão.** Cada computador recebe um código de acesso que libera só as ferramentas daquele setor.

**Situação.** Em construção.
</details>

### Código aberto

[**Finanças pessoais com IA**](https://github.com/sergioferreiira/TCC) é o meu TCC, feito em Django. Tem transações, despesas recorrentes, metas, painel com gráficos e um assistente que usa o Gemini e só responde sobre finanças.

## Como as ferramentas se encaixam

<p><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/fluxo.svg" width="100%" alt="Fluxo: o Meta Scout aponta o que repor e a loja compra. A nota fiscal vai para a Central de Notas, que leva o custo ao estoque. As cartas avulsas passam pelo TCG Scan, que leva o cadastro ao estoque. Do estoque, as cartas vão para o evento no NOMA TCG e voltam."></p>

## Tecnologias

<p><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/teclado.svg" width="100%" alt="Uso nos projetos: Python, JavaScript, TypeScript, React, SQLite, Git, PowerShell e VPS. Estudei ou usei na faculdade: Java, Spring, Django, MySQL e PHP. IA no trabalho: Claude e ChatGPT."></p>

## Atividade

Cada carta é uma contribuição e cada pilha é um dia. [Abra em 3D](https://sergioferreiira.github.io/sergioferreiira/) para girar a mesa e reescrever a regra do gráfico.

<p><a href="https://sergioferreiira.github.io/sergioferreiira/"><img src="https://raw.githubusercontent.com/sergioferreiira/sergioferreiira/output/painel.svg" width="100%" alt="Painel 3D animado com as contribuições dos últimos meses no GitHub."></a></p>

<sub>Esta página é desenhada por [código Python](scripts), a partir de [um arquivo de configuração](perfil.json), e se atualiza sozinha ao longo do dia.</sub>

<details>
<summary><b>In English</b></summary>
<br>

I'm the general manager of a trading card game store in Brazil, and I build the software it runs on: a point-of-sale platform for events, a batch card scanner, an invoice and cost tracker, and a tool that turns tournament results into restocking lists. Reach me at [dev.sergioferreira@gmail.com](mailto:dev.sergioferreira@gmail.com).
</details>
