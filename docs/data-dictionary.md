# Dicionário de dados

## Vendas

| Campo lógico | Colunas aceitas | Tipo | Regra |
|---|---|---|---|
| Ano | `Ano`, `year` | Inteiro | 1900–9999 |
| Mês | `Mês`, `month` | Inteiro ou nome | 1–12; aceita abreviações e nomes em português/inglês |
| Data | `Data`, `date` | Data | AAAA-MM-DD ou DD/MM/AAAA |
| Produto | `Produto`, `product` | Texto | Obrigatório |
| Categoria | `Categoria`, `category`, `segmento` | Texto | Obrigatório |
| Região | `Região`, `region`, `país`, `country` | Texto | Obrigatório |
| Unidades | `Unidades`, `units`, `units sold` | Número inteiro | Não negativo |
| Receita líquida | `Receita`, `Vendas`, `sales` | Número | Não negativo |
| Custos | `Custos`, `cogs`, `cost` | Número | Não negativo |
| Descontos | `Descontos`, `discounts` | Número | Opcional; padrão zero |
| Lucro | `Lucro`, `profit` | Número | Opcional; receita menos custos |

O CSV demonstrativo usa `Ano`, `Mês`, `Produto`, `Categoria`, `Região`, `Unidades`, `Vendas USD`, `Custos USD`, `Descontos USD` e `Lucro USD`. O rótulo USD vem dos cabeçalhos desse arquivo; não deve ser aplicado automaticamente a bases importadas com outra moeda.

## Recursos de RH

| Campo | Descrição | Regra |
|---|---|---|
| Identificador | Identificador anônimo do empregado | Obrigatório e único por pessoa |
| Departamento | Área organizacional | Obrigatório |
| Sexo | Categoria declarada na base | Interface aceita Feminino ou Masculino |
| Salário | Valor numérico | Não negativo; moeda e período não inferidos |
| Dependentes | Quantidade | Inteiro não negativo |
| Projeto | Projeto de alocação | Opcional, mas exige horas quando preenchido |
| Horas | Horas alocadas | Não negativo; obrigatório quando projeto informado |

A base de RH do repositório é sintética e não deve ser tratada como registro real de empregados.

## Granularidade e cautelas

A base comercial deve conter uma linha por combinação de período e dimensões comerciais representada no arquivo. Antes de agregar, verifique duplicidades conforme a chave real da fonte. Não presuma que linhas idênticas sejam duplicadas sem conhecer a regra de negócio. Confirme moeda, impostos, devoluções, cancelamentos, descontos e definição de receita com o responsável pelos dados.
