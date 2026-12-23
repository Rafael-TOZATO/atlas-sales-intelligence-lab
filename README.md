<p align="center">
  <img src="1795618315052.gif" alt="Insights Playground — Exploração de Dados, Prototipagem e Insights em Movimento" title="Insights Playground — Exploração de Dados, Prototipagem e Insights em Movimento" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Ativo-success?style=for-the-badge&logo=githubactions&logoColor=white" alt="Status: Ativo">
  <img src="https://img.shields.io/badge/Lovable-Vibe%20Coding-purple?style=for-the-badge&logo=rocket&logoColor=white" alt="Lovable: Vibe Coding">
  <img src="https://img.shields.io/badge/TypeScript-007ACC?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React">
  <img src="https://img.shields.io/badge/Tailwind_CSS-38BDF8?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="Tailwind CSS">
</p>

# Insights Playground | Atlas Dashboard de Vendas

## 🚀 Sobre o Projeto

O **Insights Playground** é um ecossistema analítico interativo de alta performance focado em inteligência comercial, gestão estratégica e visualização avançada de dados. Desenvolvido integrando ferramentas modernas de engenharia de software e IA generativa via **Lovable**, este projeto simula um ambiente corporativo de tomada de decisões globais (Atlas Sales Intelligence).

## 📊 Principais Funcionalidades & Métricas
* **Visão Geral de Vendas:** Acompanhamento dinâmico de Receita Total, Lucro Bruto, Unidades Vendidas e Margem de Lucro comparativas anuais.
* **Filtros Inteligentes:** Segmentação de dados customizada por ano (ex: 2025 vs 2024), categorias comerciais e regiões geográficas.
* **Exportação e Análise:** Exportação dos dados filtrados via CSV e redefinição de parâmetros analíticos.
* **Importação validada:** Upload local de CSV com detecção de separador, seleção de formato numérico, mapeamento de colunas, prévia e validação antes de substituir a base.
* **Recursos Humanos:** Indicadores de empregados, departamentos, projetos, dependentes e horas, com importação de dados estruturados.

## Importação de dados e critérios de validação

- **Vendas:** data ou ano e mês, produto, categoria, região, unidades, receita líquida e custos. Descontos são opcionais.
- **Recursos Humanos:** identificador, departamento, sexo, salário e dependentes. Projeto e horas são opcionais, mas devem ser mapeados em conjunto.
- Arquivos CSV limitados a 20 MB e 50.000 registros.
- Suporte a separadores vírgula, ponto e vírgula e tabulação, além de formatos numéricos brasileiro e internacional.
- A base atual é preservada quando há erros de validação.
- Os dados importados permanecem somente na sessão atual do navegador e não são enviados pelo fluxo de importação a um serviço remoto.

## Origem dos dados e limitações

- O arquivo `atlas-vendas.csv` contém dados demonstrativos de vendas de 2025.
- A comparação com 2024 utiliza uma linha de base sintética para demonstração; não representa histórico real de uma organização.
- A base de Recursos Humanos incluída no projeto também é simulada.
- Não há integração pronta com ERP, CRM, banco de dados ou streaming em tempo real.
- Indicadores dependem da qualidade, da moeda, da unidade e do período dos dados fornecidos. Valide os resultados antes de decisões comerciais, financeiras ou de RH.

## Verificação técnica

```bash
bun install --frozen-lockfile
bun run lint
bun run test
bun run build
```

O projeto inclui testes automatizados para validação de CSV de vendas e RH, consistência dos dados e comparação anual. O fluxo E2E de navegador ainda está pendente.

## 🛠️ Tecnologias Utilizadas
* **Frontend & UI:** React, TypeScript, Tailwind CSS, Vite.
* **Inteligência Artificial & Prototipagem:** Lovable (Vibe Coding).
* **Controle de Versão & Governança:** Git, GitHub, Proteção de Branches (main).

## 📂 Estrutura do Repositório
* `src/`: Código-fonte da aplicação web interativa e componentes de interface.
* `public/`: Ativos estáticos e mídias do projeto.
* `atlas-vendas.csv`: Base de dados transacional estruturada para suporte aos KPIs e relatórios do dashboard.
* `1795618315052.gif`: Banner animado principal de destaque do repositório.

## 🔄 Branches e Fluxo de Trabalho
O projeto adota uma estrutura moderna de controle de fluxo para desenvolvimento seguro:
* `main`: Branch principal de produção e sincronização contínua com o Lovable.

## 🛠️ Como Executar o Projeto Localmente

Se preferir rodar o projeto em sua máquina local, certifique-se de ter o [Node.js e npm](https://github.com/nvm-sh/nvm#installing-and-updating) instalados.

* **Publicação web:** a implantação pública precisa ser sincronizada com a versão atual do repositório antes de ser utilizada como demonstração comercial.

<p align="center">
  <b>Rafael Ornelas Tozato</b><br>
  Engenharia Química | Garantia da Qualidade | Governança 4.0
</p>

<p align="center">
  <a href="https://rafael-tozato-hub.vercel.app/"><img src="https://img.shields.io/badge/Hub_Profissional-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Hub Profissional"></a>
  <a href="https://tozato-ai-core.vercel.app/"><img src="https://img.shields.io/badge/Tozato_AI_Core-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Tozato AI Core"></a>
  <a href="Curr%C3%ADculo_Executivo_Rafael_Ornelas_Tozato.pdf"><img src="https://img.shields.io/badge/Curr%C3%ADculo_Executivo-PDF-BBF7D0?style=flat-square&logo=adobeacrobatreader&logoColor=14532D&labelColor=F0FDF4" alt="Currículo Executivo"></a>
  <a href="https://www.linkedin.com/in/rafaeltozato81"><img src="https://img.shields.io/badge/LinkedIn-Perfil-BAE6FD?style=flat-square&logo=linkedin&logoColor=0C4A6E&labelColor=F0F9FF" alt="LinkedIn"></a>
  <a href="https://github.com/Rafael-TOZATO"><img src="https://img.shields.io/badge/GitHub-Reposit%C3%B3rios-CBD5E1?style=flat-square&logo=github&logoColor=0F172A&labelColor=F8FAFC" alt="GitHub"></a>
  <br>
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato"><img src="https://img.shields.io/badge/Agensi.io-Creator-BFDBFE?style=flat-square&logoColor=1E3A8A&labelColor=EFF6FF" alt="Agensi.io"></a>
  <a href="https://medium.com/@ornelas.tozato"><img src="https://img.shields.io/badge/Medium-Artigos-E9D5FF?style=flat-square&logo=medium&logoColor=581C87&labelColor=FAF5FF" alt="Medium"></a>
  <a href="https://dev.to/rafaeltozato"><img src="https://img.shields.io/badge/DEV-Community-E2E8F0?style=flat-square&logo=devdotto&logoColor=1E293B&labelColor=F8FAFC" alt="DEV Community"></a>
  <a href="https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209"><img src="https://img.shields.io/badge/Microsoft_Learn-Transcript-E0F2FE?style=flat-square&logo=microsoft&logoColor=0369A1&labelColor=F0F9FF" alt="Microsoft Learn"></a>
  <a href="mailto:ornelas.tozato@gmail.com"><img src="https://img.shields.io/badge/E--mail-Contato-FECDD3?style=flat-square&logo=gmail&logoColor=881337&labelColor=FFF1F2" alt="E-mail"></a>
</p>
