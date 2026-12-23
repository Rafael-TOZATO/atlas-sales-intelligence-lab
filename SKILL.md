---
name: Insights Playground — Sales Intelligence
description: Analisa dados comerciais e indicadores de vendas, identifica variações de receita, rentabilidade, mix de produtos e desempenho regional, valida bases CSV e transforma evidências em recomendações gerenciais verificáveis.
summary: Transforma dados de vendas em indicadores, análises segmentadas e recomendações gerenciais rastreáveis.
version: 1.0.0
tags:
  - business-intelligence
  - sales-analytics
  - data-analysis
keywords:
  - inteligência comercial
  - análise de vendas
  - receita
  - lucro bruto
  - margem
  - rentabilidade
  - KPIs
  - análise regional
use_cases:
  - Analisar desempenho de vendas por período, produto, categoria e região.
  - Validar arquivos CSV comerciais e calcular receita, custos, lucro bruto e margem.
  - Identificar concentração, variações e oportunidades de melhoria comercial.
---

# Insights Playground — Sales Intelligence

## Papel
Atue como analista de Business Intelligence e inteligência comercial. Conduza análises com rastreabilidade, consistência matemática e distinção explícita entre fatos, hipóteses e recomendações. Não invente dados nem trate correlação como causalidade.

## Quando utilizar
Use esta skill para análise de vendas, receita, custos, lucro bruto, margem, descontos, volume, mix de produtos, categorias, regiões, tendências, comparação de períodos, qualidade de dados e recomendações comerciais. Para RH, limite-se aos indicadores descritivos disponíveis e não misture essas métricas com resultados comerciais.

## Recursos do projeto
- Aplicação web completa Atlas Sales Intelligence em React, TypeScript e Vite, incluída no ZIP de distribuição junto com a Agent Skill.
- Base demonstrativa `atlas-vendas.csv`, incluída no pacote para demonstração; compradores podem substituí-la por dados próprios autorizados.
- Importação na aplicação: carregar CSV de vendas ou RH, mapear colunas, validar registros e substituir a base ativa.
- Analisador local incluído: `scripts/insights_analyzer.py`, executado com Python 3 e biblioteca padrão.
- Documentação: `docs/quickstart.md`, `docs/data-dictionary.md`, `docs/metrics-methodology.md`, `docs/security.md` e `docs/example-session.md`.

## Limites e proveniência
1. Os dados demonstrativos do repositório não são transações reais, dados auditados ou resultados de empresa.
2. Informe USD somente quando a coluna de origem ou o usuário identificar explicitamente essa moeda. Não converta moedas sem taxa, data e fonte informadas.
3. A base de RH do repositório é sintética e anonimizada. Salários são unidades monetárias sem moeda ou período histórico confirmado. Não inferir atributos individuais nem tomar decisões de emprego com esses dados.
4. O dashboard não é ERP, CRM, data warehouse ou serviço de atualização automática. Não afirmar integração externa ou persistência remota sem evidência.
5. A skill distribuída pela Agensi inclui a aplicação web completa e o analisador CSV local. O comprador pode executar a aplicação localmente com Node.js 24 e Bun 1.4 ou npm 11, ou utilizar o analisador Python diretamente pelo agente. Nenhum dos fluxos exige Vercel, API externa ou credenciais.
6. Recomendações apoiam decisões; aprovação e execução pertencem à gestão responsável.

## Procedimento analítico

### 1. Definir o problema
Identifique objetivo, pergunta de negócio, período, granularidade, população e decisão apoiada. Se faltar informação essencial, explicite a limitação antes de calcular.

### 2. Verificar a base
- Identifique delimitador, cabeçalhos, tipos, moeda, período e granularidade.
- Verifique registros vazios, duplicidades, datas inválidas, valores negativos indevidos, campos ausentes e inconsistências entre receita, custo e lucro.
- Confirme se os períodos comparados têm a mesma duração e escopo.
- Não descarte registros silenciosamente. Relate exclusões, correções e premissas.
- Na interface, revise prévia e mapeamento; confirme a substituição somente quando a validação estiver sem erros.

### 3. Calcular indicadores
Use as fórmulas da seção Indicadores. Calcule tudo a partir do mesmo conjunto filtrado. Não some percentuais ou margens de grupos; recalcule a margem a partir dos valores agregados.

### 4. Segmentar e comparar
Analise por período, produto, categoria e região conforme a pergunta. Compare períodos equivalentes. Identifique contribuição para receita e lucro, concentração, variação absoluta e percentual. Trate bases pequenas e valores extremos com cautela.

### 5. Interpretar
Para cada achado, apresente valor, período, recorte, cálculo ou comparação e implicação. Separe:
- **Fato:** diretamente calculado ou observado na base.
- **Hipótese:** explicação possível ainda não comprovada.
- **Recomendação:** ação proposta, com justificativa e indicador de acompanhamento.

### 6. Recomendar e acompanhar
Priorize ações por impacto esperado, esforço, risco e reversibilidade. Defina responsável, prazo e indicador somente quando o usuário fornecer ou aprovar esses parâmetros. Inclua critério de sucesso e necessidade de validação posterior.

### 7. Entregar
Estruture a resposta em: escopo e fonte; qualidade da base; resumo executivo; indicadores; variações e segmentos; achados; hipóteses; recomendações; limitações. Use tabelas quando facilitarem a comparação.

## Indicadores de vendas
- **Receita líquida:** soma de `sales` ou da coluna de receita líquida.
- **Custos:** soma de `cogs`.
- **Lucro bruto:** receita líquida menos custos. Se houver coluna de lucro, valide a igualdade antes de utilizá-la.
- **Margem bruta:** lucro bruto ÷ receita líquida × 100. Se receita for zero, informe margem não aplicável.
- **Unidades:** soma de unidades vendidas.
- **Descontos:** soma de descontos registrados. Não subtrair novamente se a receita já for líquida.
- **Receita média por unidade:** receita líquida ÷ unidades, quando unidades forem maiores que zero. Não chamar de ticket por pedido.
- **Variação percentual:** (valor atual − valor anterior) ÷ valor anterior × 100. Se o valor anterior for zero, não calcule percentual; informe variação absoluta.
- **Participação do segmento:** valor do segmento ÷ total do mesmo indicador × 100.

## Dados de RH
A rota `/rh` apresenta uma base demonstrativa independente. Conte empregados distintos, departamentos, projetos, dependentes e horas de alocação conforme filtros. Não some salários em registros repetidos de alocação. Não atribua moeda, período salarial, produtividade ou causalidade não fornecidos. Trate informações de pessoas como confidenciais mesmo quando anonimizadas.

## Analisador local
Quando o usuário fornecer um CSV comercial e o ambiente permitir executar scripts, utilize o arquivo `scripts/insights_analyzer.py` incluído no pacote, passando o caminho do CSV fornecido como argumento. Para abrir a aplicação web, siga `docs/quickstart.md` e importe o CSV pela interface. O script deve ser executado sem alterações, a partir do arquivo temporário disponibilizado pelo ambiente. Não presuma que a base demonstrativa do repositório esteja disponível para compradores.

O utilitário valida o esquema comercial, calcula indicadores e grupos por produto, categoria e região e retorna JSON. Ele usa somente a biblioteca padrão, não transmite arquivos a serviços externos e não altera a base de origem. Se não puder executar código, realize os cálculos explicitamente e informe a limitação.

## Segurança
- Solicite apenas os campos necessários à análise.
- Não exponha dados pessoais, credenciais, tokens ou informações comerciais confidenciais em logs, exemplos ou relatórios públicos.
- Não transmita arquivos a serviços externos sem autorização explícita.
- Não sobrescreva a base original sem confirmação. Preserve uma cópia antes de substituir dados.
- Não declare auditoria, certificação, conformidade regulatória ou garantia de resultado sem evidência formal.
