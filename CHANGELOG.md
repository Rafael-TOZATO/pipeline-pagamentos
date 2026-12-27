# Changelog

## 2.0.1 — Correção de publicação Agensi

- Corrige a versão declarada da API e do pacote para 2.0.0, sem regressão em relação à publicação 1.9.
- Alinha a imagem Docker ao requisito Python 3.12+ declarado no projeto.
- Corrige a distribuição Agensi para colocar SKILL.md diretamente na raiz do ZIP, sem diretório externo.
- Mantém os campos de listagem comercial e editorial fora do ZIP; esses dados são preenchidos diretamente no formulário da plataforma.
- Remove GIF residual duplicado da raiz, preservando integralmente o banner oficial do README.
- Remove link documental para PDF inexistente e mantém as referências restantes alinhadas aos arquivos versionados.
- Mantém os módulos API, streaming CDC, ML, schemas, scripts, testes e workflows no pacote.
- Documenta limitações do benchmark V1–V28 e impede interpretação da pontuação como autorização financeira.
- Exclui o documento editorial interno e suas referências do pacote distribuído.
