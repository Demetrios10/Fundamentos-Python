# Guia de manutenção e qualidade

## Responsabilidades e arquitetura

`curso_python/` contém aulas autônomas por tema; `tests/` executa os arquivos em subprocessos para validar entradas, saídas e importação. Preserve a progressão didática: o objetivo não é transformar exemplos básicos em frameworks.

## Verificação antes de enviar alterações

Execute na raiz do projeto, em um ambiente isolado. Consulte o README para a instalação e a suíte completa.

```bash
python -m unittest discover -s tests -v
```

A execução rápida não substitui os testes de integração/E2E definidos nos workflows. Confira o resultado e os artefatos da revisão no GitHub Actions.

## Riscos específicos

Exercícios interativos precisam validar entradas vazias, espaços, maiúsculas e valores inesperados. Uma aula não deve executar ao ser importada.

## Checklist de revisão

- [ ] Nomes claros e funções com uma responsabilidade; preservar contratos públicos e a arquitetura existente.
- [ ] Cobrir o comportamento alterado com testes determinísticos, incluindo caso negativo ou de fronteira quando aplicável.
- [ ] Evitar código duplicado, dependências desnecessárias e dados sensíveis em código, logs ou relatórios.
- [ ] Atualizar configuração/documentação quando a execução mudar; preservar evidências históricas.
- [ ] Revisar o diff e verificar todos os checks aplicáveis antes do merge. Não tratar validação parcial como aprovação da suíte completa.
