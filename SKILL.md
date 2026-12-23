---
name: insights-playground-52
description: Instala, executa e adapta um ecossistema React de inteligência comercial e análise de KPIs, com importação validada de CSV para vendas e Recursos Humanos.
---

# Atlas Sales Intelligence — Insights Playground

## Objetivo

Operar, validar e adaptar o dashboard analítico do projeto para exploração de indicadores comerciais e de Recursos Humanos. O produto inclui uma aplicação React, TypeScript e Vite, dados demonstrativos e importação de CSV com mapeamento e validação antes da substituição da base em memória.

## Procedimento operacional

### 1. Inspecionar o ambiente

1. Leia `package.json`, `README.md`, `AGENTS.md` e este arquivo.
2. Identifique o gerenciador disponível. Prefira Bun quando instalado; use npm como alternativa.
3. Não substitua arquivos existentes nem remova dados do usuário sem autorização explícita.
4. Preserve uma cópia da base de entrada antes de qualquer transformação.

### 2. Instalar e validar o projeto

1. Com Bun, execute `bun install --frozen-lockfile`. Com npm, execute `npm install`.
2. Execute `bun run lint`, `bun run test` e `bun run build`, ou os comandos equivalentes do npm.
3. Corrija erros antes de declarar o projeto validado.
4. Não confunda build concluído com teste funcional completo.

### 3. Executar a aplicação

1. Inicie com `bun run dev` ou `npm run dev`.
2. Acesse a rota principal para a visão geral de vendas.
3. Use `/produtos` para análise por produto e `/regioes` para análise geográfica.
4. Use `/rh` para os indicadores demonstrativos de Recursos Humanos.
5. Confirme a renderização, os filtros e a navegação antes de entregar.

### 4. Importar dados de vendas

1. Abra **Importar CSV** no dashboard de vendas.
2. Selecione um arquivo CSV de até 20 MB e 50.000 registros.
3. Escolha o separador e o formato numérico, quando necessário.
4. Revise o mapeamento das colunas e a prévia dos registros.
5. Mapeie data ou ano e mês, produto, categoria, região, unidades, receita líquida e custos. Descontos são opcionais.
6. Use datas `AAAA-MM-DD` ou `DD/MM/AAAA`. Para valores, selecione formato brasileiro ou internacional.
7. Só substitua a base quando a validação indicar ausência de erros. Se houver problemas, mantenha a base atual e corrija o arquivo.
8. O lucro é calculado como receita líquida menos custos. Não trate descontos como dedução adicional se a receita informada já for líquida.

### 5. Importar dados de Recursos Humanos

1. Abra **Importar CSV** na seção de Recursos Humanos.
2. Mapeie identificador do empregado, departamento, sexo, salário e dependentes.
3. Projeto e horas devem ser informados em conjunto ou omitidos.
4. Para alocações, use uma linha por empregado e projeto. Consolide horas repetidas antes da importação.
5. Confira a prévia e os erros. A base atual só é substituída quando todos os registros são válidos.
6. Não inclua nomes, documentos, contatos ou outros dados pessoais se identificadores anônimos forem suficientes.

### 6. Interpretar os indicadores

- Vendas: receita, lucro, unidades, margem, evolução temporal e agrupamentos por produto, categoria e região.
- Comparação anual: só é válida quando existem registros para o ano selecionado e o ano anterior.
- Recursos Humanos: empregados únicos, departamentos, projetos, dependentes, horas e distribuição salarial.
- Separe dados observados, dados simulados, hipóteses e recomendações. Não invente causas para variações.
- Identifique moeda, unidade, período, filtros aplicados e limitações em todo relatório exportado.

## Dados demonstrativos e limites

- `atlas-vendas.csv` contém a base demonstrativa de vendas de 2025.
- O comparativo de 2024 é uma linha de base sintética para demonstração, não um histórico real de uma empresa.
- Os dados de Recursos Humanos fornecidos no projeto são simulados. Salários, horas e alocações não representam colaboradores reais.
- A importação de CSV substitui os dados apenas na sessão atual do navegador. Não há persistência após recarregar a aplicação.
- Os dados importados não são enviados para um serviço remoto pelo fluxo de importação.
- O projeto não oferece conexão pronta com ERP, CRM, banco de dados ou streaming em tempo real.
- A aplicação é uma ferramenta analítica demonstrativa e não substitui validação contábil, financeira, trabalhista ou de gestão.

## Segurança e privacidade

1. Solicite somente os campos necessários à análise.
2. Não registre credenciais, tokens ou dados pessoais desnecessários.
3. Não envie arquivos ou dados a serviços externos sem autorização explícita.
4. Não declare que os dados são reais quando forem sintéticos ou demonstrativos.
5. Preserve o arquivo original e registre as transformações realizadas.

## Critérios de conclusão

Considere a tarefa concluída somente quando:
- o arquivo de entrada tiver sido validado;
- o mapeamento e os indicadores estiverem coerentes;
- filtros e exportações refletirem a base importada;
- testes, lint e build tiverem sido executados;
- limitações e origem dos dados estiverem documentadas.
