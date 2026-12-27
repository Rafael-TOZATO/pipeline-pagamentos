# Registro de homologação técnica do pacote Agensi

**Projeto:** Pipeline de Pagamentos em Tempo Real e Detecção de Fraudes  
**Skill:** `pipeline-pagamentos-fraude-streaming`  
**Versão do pacote:** 2.0.1  
**Branch:** `main`  
**Commit de correção:** pendente de publicação pelo CI

## Correções para a submissão
- Declara a versão 2.0.1 no frontmatter da skill, na API e em pyproject.toml, superior à versão 2.0.0 já publicada.
- Mantém `SKILL.md` no nível zero da raiz do ZIP, sem diretório externo.
- Retira do ZIP o documento editorial interno `docs/AGENSI-PUBLICATION.md` e todas as referências a ele. Nome, resumo, tags, preço, demo e FAQ devem ser informados nos campos da publicação na própria Agensi, não enviados como documento técnico.
- Preserva o banner oficial `banner-pipeline-pagamentos-animado.gif`.
- Remove o GIF residual `1795617145006.gif`.
- Mantém API, CDC, conectores, evidências, exemplos, ML, schemas, scripts, SQL, testes e workflows.
- Não inclui credenciais reais.

## Verificações automatizadas
A execução de CI do pacote valida a presença dos artefatos técnicos, referências locais, sintaxe Python e Bash, JSON, schemas Avro v2/v3, estrutura do ZIP, localização de SKILL.md e limite de 50 MB. O Quality Gate valida shell, segredos, JSON e demais verificações do repositório. O API Quality Gate executa testes HTTP e smoke test com modelo treinado.

A versão 2.0.0 teve Quality Gate, API Quality Gate, teste de segurança HTTP e empacotamento aprovados. A versão 2.0.1 será considerada homologada tecnicamente após a conclusão bem-sucedida dos workflows disparados pelo commit desta correção.

## Limitações funcionais
O modelo usa componentes anonimizados/PCA V1–V28 do benchmark público. Não há transformador validado no repositório para converter campos convencionais de adquirentes ou processadores nesses componentes. As métricas do benchmark não comprovam desempenho em produção. A pontuação é um sinal auxiliar e não autoriza, isoladamente, aprovar, bloquear ou liquidar pagamentos.

A homologação técnica não comprova execução cloud ponta a ponta com PostgreSQL, Debezium, Kafka, Schema Registry ou Flink no ambiente do comprador. A aprovação da plataforma Agensi permanece condicionada à revisão da nova submissão.

## Instruções de submissão
1. Substituir o ZIP da publicação pelo arquivo `pipeline-pagamentos-fraude-streaming-2.0.1-agensi-final.zip`.
2. Definir a versão da atualização como **2.0.1**, superior à versão ativa **2.0.0**.
3. Preencher nome, resumo, descrição, público, tags, compatibilidade, permissões, demonstração e FAQ nos campos próprios da Agensi.
4. Não anexar este registro como formulário editorial nem inserir preço sugerido no pacote.
5. Aguardar a decisão oficial da plataforma.

## Resultado
**Homologação técnica do pacote:** condicionada ao CI verde do commit 2.0.1.  
**Homologação pela Agensi:** pendente de nova revisão.
