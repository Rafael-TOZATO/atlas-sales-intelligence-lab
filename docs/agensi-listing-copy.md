# Texto sugerido para atualizar a publicação Agensi

## Nome
Atlas Sales Intelligence — CSV Analyzer & KPI Auditor

## Resumo
Analisa arquivos CSV de vendas com validação de estrutura e consistência, cálculo de receita, custos, lucro bruto e margem, segmentação por produto, categoria e região e recomendações gerenciais rastreáveis.

## Descrição
Transforme bases comerciais em análises verificáveis. A skill valida cabeçalhos, datas, formatos numéricos e consistência de lucro antes de calcular indicadores. O analisador local em Python utiliza apenas a biblioteca padrão, não exige API ou credenciais e não transmite os arquivos a serviços externos.

### O que a ferramenta executa
1. **Validação de dados:** identifica colunas obrigatórias, delimitador, datas, números, valores inválidos e divergências entre lucro, receita e custos.
2. **Cálculo de KPIs:** consolida receita, custos, lucro bruto, margem, unidades, descontos e receita média por unidade.
3. **Análise segmentada:** classifica produtos, categorias e regiões por receita e lucro.
4. **Interpretação gerencial:** separa fatos calculados, hipóteses e recomendações com indicadores de acompanhamento.

## Requisitos
- Python 3.10 ou superior.
- Arquivo CSV comercial autorizado pelo comprador.
- Colunas de período, produto, categoria, região, unidades, receita e custos.
- Nenhuma API, chave, conta externa ou dependência Python de terceiros.

## O que está incluído
- SKILL.md com fluxo operacional e metodologia.
- Analisador Python local.
- Dicionário de dados.
- Metodologia de indicadores.
- Guia rápido.
- Diretrizes de segurança.
- Exemplo de sessão com resultados reproduzíveis sobre a base demonstrativa.

## Limitações
- A skill distribuída não inclui nem hospeda a aplicação web React do repositório de desenvolvimento.
- Não é ERP, CRM, data warehouse ou serviço de atualização em tempo real.
- Não substitui auditoria, validação contábil ou aprovação gerencial.
- A comparação entre períodos depende da existência de períodos equivalentes no arquivo fornecido.
- A moeda não é convertida automaticamente; deve ser identificada na fonte ou confirmada pelo usuário.
- Dados de RH e dados pessoais não fazem parte do escopo do analisador comercial.

## Observação de posicionamento
A publicação deve deixar explícito que a compra entrega o código-fonte completo para execução local, não hospedagem SaaS nem acesso a um serviço online gerenciado. O comprador instala as dependências e executa a aplicação em seu próprio ambiente.
