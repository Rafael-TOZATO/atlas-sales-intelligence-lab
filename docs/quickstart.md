# Guia rápido

## Executar a aplicação localmente

Requisitos: Node.js 24.x e Bun 1.4 ou superior. npm 11 também é aceito. Na raiz do repositório:

```bash
bun install --frozen-lockfile
bun run dev
```

Alternativa com npm: `npm install` e `npm run dev`.

Abra o endereço local informado pelo Vite. Para validar a entrega:

```bash
bun audit --audit-level=high
bun run lint
bun run typecheck
bun run test
bun run build
python3 -m unittest discover -s tests -v
bun run package:skill
```

## Navegação da aplicação

- `/`: visão geral de vendas e indicadores consolidados.
- `/produtos`: comparação de produtos e rentabilidade.
- `/regioes`: distribuição e desempenho regional.
- `/rh`: indicadores demonstrativos de pessoas e alocações, em modelo separado.

## Importar CSV na aplicação

1. Abra o diálogo de importação no dashboard.
2. Selecione um CSV de vendas ou RH.
3. Confirme delimitador e formato numérico.
4. Revise o mapeamento sugerido e a prévia.
5. Corrija todos os erros de validação.
6. Só então selecione **Substituir dados**. A substituição afeta a base ativa da aplicação; mantenha o arquivo original como cópia de segurança.

Limites atuais: 20 MB e 50.000 registros por arquivo. Para vendas, informe data ou ano e mês, produto, categoria, região, unidades, receita e custos. Descontos e lucro são opcionais; quando o lucro não for fornecido, a aplicação calcula receita menos custos.

## Analisar um CSV com a Agent Skill

O comprador deve fornecer um CSV comercial autorizado. O agente utiliza o script incluído no pacote, executando-o sem alterações com o caminho do arquivo fornecido como argumento. O script não depende da base de demonstração do repositório, não transmite dados e não modifica o arquivo de origem.

## Dados demonstrativos

A base de vendas e o modelo de RH incluídos no repositório de desenvolvimento são demonstrativos. Não representam dados empresariais auditados nem devem fundamentar decisões reais sem substituição por dados autorizados e validação independente.
