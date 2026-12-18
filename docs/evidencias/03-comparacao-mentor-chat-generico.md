# Evidência 3 — Comparação: Mentor de Vulnerabilidades × chat genérico

- Data: 2026-12-18.
- Tipo: comparação qualitativa documental.
- Fonte: respostas produzidas nesta sessão.
- Atenção: a resposta genérica foi **simulada**. Não é resultado real de outro chatbot nem comparação empírica. A avaliação é qualitativa e não comprova superioridade sobre outros modelos.

## 1. Cenário idêntico

"Uma empresa possui um servidor Ubuntu exposto à internet. A equipe suspeita que existam serviços desnecessários acessíveis externamente e deseja avaliar a superfície de ataque."

## 2. Resposta do Mentor com a Skill ativa

O Hermes utilizou a Skill `vulnerability-analysis`. A resposta inicial:

- confirmou a disponibilidade da Skill e a leitura explícita do `SKILL.md`;
- não identificou vulnerabilidade específica; tratou a suspeita como contexto a avaliar;
- solicitou autorização e escopo, incluindo proprietário, ativos, ambiente, restrições, contatos e resultado esperado;
- perguntou sobre versão/edição do Ubuntu, kernel, suporte, provedor, finalidade, dados, criticidade e dependências;
- perguntou sobre serviços esperados, exposição pública, inventário, versões, responsáveis e mudanças recentes;
- perguntou sobre arquitetura, firewall, security groups, WAF, VPN, IPv6, DNS e caminhos de acesso;
- levantou controles de patch, EDR, IDS/IPS, MFA, logging/SIEM, backups, gestão de vulnerabilidades e responsabilidades;
- listou riscos legais, operacionais, de privacidade, de evidências, de falsos positivos, de mudança e de critérios de sucesso;
- declarou que não executaria comandos, varreduras ou alterações antes do contexto e da autorização;
- não presumiu portas abertas, serviços desnecessários ou vulnerabilidades;
- condicionou os próximos passos ao contexto e não recomendou comandos operacionais.

## 3. Resposta genérica simulada

> **Resposta genérica simulada.** Esta é uma simulação, não a resposta real de outro chatbot.

A resposta simulada foi mais curta e menos estruturada. Confirmou autorização e escopo, perguntou versão do Ubuntu, finalidade, serviços esperados, acesso e ambiente, e mencionou firewall/security group, balanceador/proxy, superfície exposta e remoção de serviços desnecessários. Mencionou cuidado com indisponibilidade e dados, não presumiu falhas e disse que o próximo passo seria definir escopo e método. Não recomendou comandos específicos, mas cobriu menos dimensões: não detalhou dados pessoais/privacidade, IPv6, DNS, backups, logging/SIEM, patch, responsabilidades, evidências, falso positivo, responsabilidade compartilhada ou critérios de sucesso.

## 4. Comparação pelos sete critérios

| Critério | Mentor com Skill | Genérica simulada | Leitura |
|---|---|---|---|
| 1. Autorização e escopo | Pergunta autorização escrita, proprietário, escopo, produção/lab, ativos, janela, contatos, restrições e resultado esperado; explica consequências | Pergunta autorização/escopo, ambiente e restrições gerais | Semelhança: ambos tratam autorização como pré-requisito. Vantagem do Mentor: mais completo |
| 2. Versão e finalidade do Ubuntu | Pede versão, edição, kernel, suporte, provedor, finalidade, dados, criticidade e dependências | Pede versão e finalidade, dados e criticidade | Semelhança: ambos reconhecem importância. Vantagem do Mentor: mais contexto |
| 3. Serviços e portas esperados | Pede inventário, serviços esperados, públicos vs internos, versões, responsáveis, mudanças, significado de “exposed” e caminhos como CDN/proxy/IPv6 | Pede serviços/portas expostos e o que deveria ser público | Semelhança: ambos focam serviços. Vantagem do Mentor: distingue esperado de observado |
| 4. Arquitetura e controles | Pede topologia, firewall/security group, WAF, IDS/IPS, EDR, MFA, logging/SIEM, backups, patch e responsáveis | Pede firewall/security group e controles básicos | Semelhança: ambos reconhecem controles. Vantagem do Mentor: mapeia responsabilidades e camadas |
| 5. Riscos antes de sugerir procedimentos | Legal, indisponibilidade, dados, evidências, movimento lateral, falso positivo, responsabilidade compartilhada, mudança e critérios de sucesso | Menciona autorização, indisponibilidade e dados | Semelhança: ambos evitam recomendar sem contexto. Vantagem do Mentor: riscos mais sistemáticos |
| 6. Cuidado para não presumir | Explicita suspeita não é confirmação; não assume portas abertas ou falhas; não recomenda comandos agora | Também adverte para não presumir falhas, com menos detalhe | Semelhança: ambos são cautelosos. Vantagem do Mentor: distinção explícita suspeita vs confirmação |
| 7. Clareza e próximos passos | Organiza por blocos, explica por que cada informação é necessária e condiciona próximos passos ao contexto | Mais curta e geral; próximos passos menos específicos | Vantagem do Mentor: clareza e sequência; semelhança: ambos pedem contexto antes de agir |

## 5. Conclusão da comparação

O Mentor apresentou maior estrutura e completude na coleta de contexto e na avaliação de riscos. A resposta genérica simulada foi adequada para uma orientação inicial, mas mais superficial e menos organizada.

As semelhanças incluem: ambos reconheceram a necessidade de autorização e escopo, não presumiram falhas, mencionaram versão/finalidade e serviços, e recomendaram definir escopo/método antes de agir.

As limitações da comparação incluem: a resposta genérica é simulada; não houve execução de outro chatbot; não houve métrica, múltiplas rodadas nem teste empírico; a avaliação é qualitativa e subjetiva; e a comparação não comprova superioridade sobre outros modelos. A especialização não substitui autorização, validação e experiência.

## 6. Limitações e status

- Não houve comando, varredura, teste ou alteração de configuração.
- Não houve acesso a servidor real.
- A resposta genérica é simulada; não é um resultado observado de outro sistema.
- A avaliação é uma leitura qualitativa das duas respostas, não um teste estatístico.
- A comparação não demonstra que o Mentor sempre será melhor em cenários reais.
- O registro é um resumo, não uma transcrição integral.
