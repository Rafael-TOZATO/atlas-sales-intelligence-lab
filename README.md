<p align="center">
  <img src="1795618315052.gif" alt="Insights Playground — Atlas Sales Intelligence" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Business-Intelligence-0B7285?style=for-the-badge" alt="Business Intelligence" />
  <img src="https://img.shields.io/badge/Sales-Analytics-087F5B?style=for-the-badge" alt="Sales Analytics" />
  <img src="https://img.shields.io/badge/KPI-Decision%20Support-6741D9?style=for-the-badge" alt="KPI Decision Support" />
  <img src="https://img.shields.io/badge/Agent-Skill-1971C2?style=for-the-badge" alt="Agent Skill" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=20232A" alt="React 19" />
  <img src="https://img.shields.io/badge/TypeScript-5.8-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript 5.8" />
  <img src="https://img.shields.io/badge/Vite-8-646CFF?style=flat-square&logo=vite&logoColor=white" alt="Vite 8" />
  <img src="https://img.shields.io/badge/TanStack-Start-FF4154?style=flat-square" alt="TanStack Start" />
  <img src="https://img.shields.io/badge/Vitest-4-6E9F18?style=flat-square&logo=vitest&logoColor=white" alt="Vitest 4" />
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3" />
</p>

# Insights Playground — Atlas Sales Intelligence

Ecossistema de inteligência comercial para exploração de vendas, análise de rentabilidade, comparação de produtos e regiões e interpretação de KPIs. O pacote comercial reúne a aplicação web interativa completa, a Agent Skill e um analisador Python local com procedimento analítico reproduzível.

## Capacidades

- Visão consolidada de receita, custos, lucro bruto, unidades e margem.
- Filtros por período, categoria e região.
- Análises de produtos e desempenho regional.
- Dashboard complementar de RH com modelo demonstrativo separado.
- Importação de CSV com mapeamento de colunas, prévia e validação antes da substituição da base ativa.
- Analisador local em Python para validar e resumir dados comerciais em JSON.
- Agent Skill com metodologia, fórmulas, critérios de qualidade e estrutura de recomendações.

## Aplicação

A aplicação inclui as rotas `/`, `/produtos`, `/regioes` e `/rh`. O dashboard de vendas utiliza registros demonstrativos; o usuário pode importar uma base própria autorizada pela interface. O modelo de RH é sintético e não representa registros reais.

## Executar localmente

Requisitos: Node.js 24.x e Bun 1.4 ou superior. npm 11 também é aceito.

```bash
bun install --frozen-lockfile
bun run dev
```

Alternativa com npm: `npm install` e `npm run dev`.

Verificações:

```bash
bun audit --audit-level=high
bun run lint
bun run typecheck
bun run test
bun run build
python3 -m unittest discover -s tests -v
bun run package:skill
```

## Analisar um CSV com Python

```bash
python3 scripts/insights_analyzer.py atlas-vendas.csv --top 5
```

O utilitário usa somente a biblioteca padrão, valida campos comerciais e consistência de lucro, calcula KPIs e agrupa resultados por produto, categoria e região. Não transmite arquivos a serviços externos.

## Agent Skill

O arquivo `SKILL.md` define o papel do agente, quando ativar, procedimento de análise, fórmulas, limites e regras de segurança. A documentação complementar está em `docs/`.

## Estrutura

- `SKILL.md`: instruções operacionais da Agent Skill.
- `src/`: aplicação React, rotas, componentes e modelos analíticos.
- `atlas-vendas.csv`: dataset comercial demonstrativo.
- `scripts/insights_analyzer.py`: analisador CSV local.
- `tests/`: testes automatizados do analisador.
- `docs/`: guia rápido, dicionário de dados, metodologia, segurança e exemplo de sessão.
- `docs/agensi-listing-copy.md`: texto revisado para atualização da publicação comercial.
- `.github/workflows/`: pipeline de validação contínua.

## Dados, limites e governança

Os dados incluídos são demonstrativos, não auditados e não representam resultados de uma empresa. Confirme moeda, período, impostos, devoluções e definição de receita antes de analisar bases reais. A ferramenta apoia decisões e não substitui revisão financeira, governança de dados, auditoria ou aprovação gerencial. Consulte `docs/security.md` antes de importar dados confidenciais.
