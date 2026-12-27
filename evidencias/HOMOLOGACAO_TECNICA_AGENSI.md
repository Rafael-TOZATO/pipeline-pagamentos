# Registro de homologação técnica do pacote Agensi

**Projeto:** Pipeline de Pagamentos em Tempo Real e Detecção de Fraudes  
**Skill:** `pipeline-pagamentos-fraude-streaming`  
**Versão do pacote:** 2.0.0  
**Branch:** `main`  
**Commit de release:** `abdb77f0b8c7c06fcc0e9faa01fec3221cab1a71`  
**Data da homologação:** 27/12/2026

## Escopo
Verificação do repositório e do artefato ZIP de distribuição Agensi, com foco na correção da estrutura de upload, consistência documental, versão, integridade dos arquivos e execução de testes.

## Correções desta versão
- Eleva a versão do projeto e da API de forma consistente para 2.0.0, sem regressão em relação à publicação anterior 1.9.
- Coloca `SKILL.md` diretamente na raiz do ZIP, sem diretório externo envolvendo o conteúdo.
- Inclui `docs/AGENSI-PUBLICATION.md` com campos editoriais, demo, compatibilidade, permissões, escopos e FAQ.
- Remove o GIF residual `1795617145006.gif` da raiz e preserva o banner oficial `banner-pipeline-pagamentos-animado.gif`.
- Alinha o Dockerfile ao requisito Python 3.12+ declarado no projeto.
- Remove a referência Markdown ao PDF de currículo que não existe no repositório.
- Mantém API, CDC, conectores, evidências, exemplos, ML, schemas, scripts, SQL, testes e workflows no pacote.

## Evidências verificadas
- ZIP de distribuição: `pipeline-pagamentos-fraude-streaming-2.0.0-agensi-final.zip`.
- Integridade ZIP: `unzip -t` concluído sem erros de CRC.
- Estrutura: `SKILL.md` confirmado no nível zero; nenhuma pasta externa de skill envolve os arquivos.
- Conteúdo: 64 entradas ZIP, incluindo os diretórios e arquivos do projeto.
- Tamanho do ZIP: 635.684 bytes, abaixo do limite de 50 MB da Agensi.
- Banner: hash Git blob `605c74f9ffff2f038e81d7f8ab23fa929e9800d6`, idêntico ao objeto original do repositório.
- GIF residual: ausente do pacote.
- Referências locais em `SKILL.md`, `README.md` e `README_API.md`: verificadas no workflow de empacotamento.
- Sintaxe Python: `compileall` concluído sem erros.
- Sintaxe Bash: `bash -n setup.sh teardown.sh` concluído sem erros; Quality Gate também executou ShellCheck.
- JSON de conector e evidência: parse válido.
- Schemas Avro v2 e v3: parse válido com fastavro; campos v2 preservados em v3 e novos campos opcionais com default null.
- Testes automatizados locais no conteúdo extraído do ZIP: **14 aprovados, 0 falhas**.
- API Quality Gate: testes da API e smoke test de inferência HTTP com modelo treinado concluídos com sucesso no commit de preparação.
- Quality Gate e Package Agensi Skill: execuções concluídas com sucesso no commit final de empacotamento.

## Limites da homologação
Esta homologação confirma estrutura do pacote, verificações automatizadas, contrato da API e validações estáticas. Não comprova execução operacional ponta a ponta com PostgreSQL, Debezium, Kafka, Schema Registry ou Flink em ambiente cloud do comprador.

O modelo utiliza componentes anonimizados/PCA V1–V28 do benchmark público. Não existe transformador validado no repositório para converter campos convencionais de adquirentes ou processadores para esses componentes. A pontuação não é autorização financeira e não deve, isoladamente, aprovar, bloquear ou liquidar pagamentos.

A aprovação comercial e a leitura efetiva do upload permanecem sob responsabilidade da Agensi. Não declarar a publicação aprovada até que o painel apresente explicitamente o estado aprovado/ao vivo para a versão 2.0.0.

## Procedimento de submissão
1. Na edição da publicação, utilizar a opção de substituir o ZIP da skill.
2. Enviar `pipeline-pagamentos-fraude-streaming-2.0.0-agensi-final.zip`.
3. Confirmar que o painel reconhece a versão 2.0.0 e os arquivos da skill.
4. Reenviar para revisão e aguardar o estado oficial da Agensi.
5. Preservar a mensagem integral da plataforma em caso de nova rejeição para correção dirigida.

## Resultado
**Homologação técnica do pacote 2.0.0: APROVADA.**  
**Homologação pela plataforma Agensi: PENDENTE DA DECISÃO DA PLATAFORMA.**
