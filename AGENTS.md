# Diretrizes de engenharia e governança

## Escopo do produto
- Manter o projeto como ecossistema de inteligência comercial Atlas Sales Intelligence e Agent Skill `insights-playground-52`.
- Não incorporar conteúdo ou funcionalidades de outras skills sem relação direta com inteligência comercial.
- Preservar a separação entre modelo comercial e modelo demonstrativo de RH.

## Integridade analítica
- Derivar KPIs, gráficos, tabelas e exportações do mesmo conjunto filtrado.
- Calcular margem agregada a partir de lucro e receita agregados; nunca somar margens.
- Não subtrair descontos duas vezes nem confundir lucro bruto com lucro líquido.
- Identificar claramente dados demonstrativos, hipóteses e recomendações.
- Não inventar moeda, período, fonte, causalidade ou resultados empresariais.
- Não tratar o modelo sintético de RH como dado real de colaboradores.

## Importação e segurança
- Validar estrutura, limites, tipos e consistência antes de substituir dados.
- Preservar a base ativa quando a validação falhar.
- Não incluir segredos, credenciais, dados pessoais ou dados empresariais confidenciais no repositório.
- Não transmitir arquivos para serviços externos sem autorização explícita.
- Não declarar certificação, auditoria ou conformidade sem evidência formal.

## Desenvolvimento
- Manter TypeScript estrito e componentes acessíveis/responsivos.
- Adicionar testes para novos cálculos, regras de importação e fluxos críticos.
- Executar lint, typecheck, testes, analisador Python e build antes de integrar.
- Utilizar pull requests; não reescrever histórico publicado nem fazer force push.
- Não introduzir dependências sem necessidade técnica documentada.
