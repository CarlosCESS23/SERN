# AGENTS.md — Regras dos agentes do projeto TCC1 / SERN

> **Aplicação:** instruções gerais para agentes que trabalham neste repositório.
> **Papéis:** Codex = desenvolvedor; Antigravity = verificador independente.
> **Estado:** estas regras não autorizam iniciar uma issue, criar repositório, publicar arquivos, abrir PR ou fazer merge sem uma solicitação específica.

## 1. Organização real do projeto

Utilize a estrutura existente. Não a reorganize somente para adequá-la a exemplos:

```text
TCC1/
├── AGENTS.md                              # Orientações gerais (este arquivo)
├── .agents/                               # Guias específicos dos dois agentes
│   ├── GUIA_GITFLOW_AGENTES.md            # Fluxo Git/GitHub e contrato do desenvolvedor
│   └── PROMPT_AGENTE_VERIFICADOR_ISSUE.md # Método e veredito do verificador
├── monografia/                            # Fonte e arquivos do TCC
├── referencias/                           # Referências e orientações acadêmicas
└── workers/
    ├── worker1/
    │   ├── INSTRUCOES_WORKER_01_SERN.md
    │   └── resultados/                    # Especificação e relatório do Worker 01
    └── worker2/
        ├── INSTRUCOES_WORKER_02_SERN.md
        └── resultados/                    # UML e relatório do Worker 02
```

Os nomes dos arquivos dentro das pastas são referências à organização observada, **não garantias de existência**. Inspecione o sistema de arquivos e use os caminhos reais. Workers posteriores devem seguir o mesmo padrão `workers/workerN/`, sem mover os entregáveis existentes.

**Local dos guias:** confirme a presença dos dois arquivos em `.agents/`. Se seus nomes/caminhos forem diferentes, localize-os antes de prosseguir. Não confunda `.agents/` (instruções de agentes, sujeitas ao controle normal do projeto) com `.ai-review/` (documentos de revisão locais que não devem ser versionados).

## 2. Fontes e hierarquia de decisão

Antes de agir, leia as fontes relevantes para a tarefa, nesta ordem de aplicação:

1. A **issue atual** e suas decisões/autorizações explícitas do responsável pelo TCC.
2. A especificação oficial vigente do SERN, incluindo a versão **v0.2** do Worker 01, **se localizada e verificada**.
3. A metodologia efetivamente escrita em `monografia/` e o parecer V6 do orientador.
4. Os artefatos aceitos dos Workers e as referências pertinentes.
5. O TalentHire, exclusivamente como exemplo de apresentação e organização de projeto, não como fonte de requisitos do SERN.

Não suponha que a v0.2, um hash, um arquivo, uma aprovação ou um trecho LaTeX estejam corretos antes de conferir o material real. Se a issue conflitar com requisito aprovado ou metodologia científica, **registre a divergência e solicite decisão**; não altere o escopo silenciosamente.

## 3. Núcleo científico que deve ser preservado

- Projeto: **SERN — Sistema Experimental de Recomendação de Notícias**, desenvolvido no TCC I como proposta de software para implementação/avaliação no TCC II.
- Dados: **MIND-small**; análise retrospectiva de notícias **já expostas** nas impressões registradas.
- Experimento fatorial 2 × 2: **A** = histórico; **B** = histórico + hora da impressão; **C** = histórico + conhecimento semântico-relacional baseado nas menções tipadas notícia–entidade; **D** = ambos os fatores adicionais.
- Implementação neural prevista: **Python com TensorFlow/Keras**; **não** PyTorch.
- Avaliação: **NDCG@10** como métrica principal, **Recall@10** como complementar e comparações fatoriais conforme a metodologia.
- Preservar divisão temporal, separação entre treino/validação/teste e proteção dos cliques/rótulos de teste contra vazamento para o treinamento/ajuste.
- Software proposto: aplicação **local para o Pesquisador**, com motor experimental independente e interface gráfica prevista para o TCC II, preferencialmente em **Streamlit**.
- Identificadores esperados, sujeitos à conferência na especificação vigente: **RF01–RF12, RNF01–RNF08, UC01–UC06 e T01–T04**.
- Não apresentar protótipos, métricas ilustrativas, modelos ou testes planejados como se já estivessem implementados ou executados.

A interface **não** transforma o escopo em portal comercial ou recomendador online de notícias para leitores.

## 4. Modelo de trabalho: issue → branch → desenvolvimento → verificação → merge autorizado

O fluxo operacional completo está em `.agents/GUIA_GITFLOW_AGENTES.md`. Uma issue descreve **o que** deve ser feito; uma branch isola as mudanças; a entrega é revisada antes de qualquer integração.

Regras comuns a ambos os agentes:

1. Antes de mexer no repositório, conferir a raiz real, `git status --short`, branch atual, remotos, mudanças locais e estado do índice.
2. Não executar `git init`, criar/vincular remoto, alterar visibilidade, publicar dados ou fazer `push` sem autorização pertinente.
3. Não editar diretamente a branch principal (`main`/`master`) para uma issue. Criar ou reutilizar a branch vinculada à **issue real**, com número e nome confirmados.
4. Preservar mudanças não relacionadas do estudante e de outros Workers; não sobrescrever arquivos não rastreados.
5. Não utilizar comandos destrutivos (`git reset --hard`, `git clean -fd`, `push --force`, reescrita do histórico etc.) sem autorização explícita.
6. Não executar merge, aprovar a própria entrega, encerrar issue ou apagar branches automaticamente.
7. Se o Git não estiver configurado, houver alterações conflitantes, não existir issue definida ou for impossível isolar o trabalho, interromper operações modificadoras e explicar o impedimento.
8. Antes de qualquer commit/push, revisar o que será enviado. **Não publicar** datasets MIND-small, arquivos `.zip` de dados, segredos, credenciais, `.env`, ambientes virtuais, caches, logs privados, documentos pessoais ou arquivos acadêmicos cuja publicação não tenha sido autorizada.
9. Não utilizar `git add .` indiscriminadamente em um projeto com arquivos não rastreados; selecionar somente arquivos revisados e necessários à issue.

## 5. Papel do Codex — AGENTE DESENVOLVEDOR

Ao receber uma issue específica:

1. Leia integralmente a issue, este `AGENTS.md` e `.agents/GUIA_GITFLOW_AGENTES.md` (principalmente o contrato de entrega da seção 19).
2. Consulte a especificação oficial e os arquivos necessários, sem inventar caminhos nem assumir que um arquivo foi aprovado apenas porque existe.
3. Confirme a branch de trabalho isolada e implemente **somente o escopo autorizado**.
4. Execute as verificações e os testes seguros e pertinentes; informe comandos exatos, resultados reais e limitações.
5. Revise `git diff --check`, `git diff --stat`, o diff real e os arquivos que serão versionados; preserve os demais.
6. Produza `.ai-review/issue-<NUMERO>/PR.md` no formato e com a proteção contra versionamento descritos no guia. **Esse arquivo é uma descrição local, não um PR remoto.**
7. Se a issue solicitar relatório de Worker ou integração (por exemplo `relatorio-worker-03.md`), entregue esse relatório separadamente, no caminho definido na própria issue. O `PR.md` **não substitui** esse relatório.
8. Entregue o conjunto de arquivos, evidências e pendências para revisão do Antigravity. **Não declare `Aprovado` nem faça merge.**
9. Após `Request de mudanças`, leia o parecer, corrija os problemas necessários, atualize `PR.md`, execute novamente os testes pertinentes e solicite outra revisão. Não edite o `REVIEW.md` do verificador.

## 6. Papel do Antigravity — AGENTE VERIFICADOR

Ao receber uma entrega para revisão:

1. Leia integralmente a issue, este `AGENTS.md`, `.agents/PROMPT_AGENTE_VERIFICADOR_ISSUE.md` e o `PR.md` entregue pelo Codex.
2. Identifique a **branch**, o **commit** e a **base** efetivamente examinados. Sem acesso à entrega ou à issue, não emita aprovação.
3. Compare os critérios da issue com o diff, os arquivos, os relatórios e os testes. O `PR.md` é uma alegação do desenvolvedor, **não uma prova por si só**.
4. Execute apenas verificações pertinentes e seguras; classifique como **NÃO VERIFICADO/NÃO EXECUTADO** aquilo que não conseguir comprovar.
5. Não implemente correções, não modifique código ou monografia, não altere a descrição `PR.md` do Codex e não faça merge.
6. Decida **exatamente um** dos resultados previstos pelo prompt de verificação: `Aprovado` ou `Request de mudanças`.
7. Se houver `Request de mudanças`, registre problemas, evidências e instruções verificáveis em `.ai-review/issue-<NUMERO>/REVIEW.md`, conforme o prompt. Se houver `Aprovado`, apresente a conclusão sustentada por evidências, sem criar um novo `REVIEW.md` de pendências.
8. Nova alteração após a revisão exige **nova verificação do commit/estado atualizado**. A aprovação do Antigravity é técnica; o **responsável pelo TCC** decide sobre o merge.

**Separação de funções:** Codex desenvolve e descreve; Antigravity audita e emite o parecer. Nenhum dos dois pode autorizar por conta própria o merge final.

## 7. Documentos locais de revisão: `.ai-review/`

Formato padrão na raiz do repositório:

```text
.ai-review/
└── issue-<NUMERO>/
    ├── PR.md         # Codex: descrição local da entrega
    └── REVIEW.md     # Antigravity: somente se pedir mudanças
```

- `.ai-review/` **não** deve ser incluída em commits nem enviada ao GitHub.
- Antes de criar cada arquivo, conferir se não está rastreado; adicionar `/.ai-review/` ao **exclude local do Git** indicado por `git rev-parse --git-path info/exclude`, sem modificar o `.gitignore` versionado por esse motivo.
- Confirmar com `git check-ignore -v <caminho>` antes de escrever e `git ls-files --cached -- <caminho>` depois; o último comando deve retornar vazio.
- Se o caminho não puder ser protegido, utilizar pasta local externa ao repositório, registrar seu caminho e não forçar a inclusão no índice.
- Os documentos da pasta `.agents/` e os entregáveis acadêmicos **não** seguem automaticamente essa regra: cada issue deve definir quais documentos podem ser versionados.

## 8. Escopo mínimo e relatórios verificáveis

- Para cada Worker, ler suas instruções em `workers/workerN/` e salvar entregáveis em `workers/workerN/resultados/`, **se o projeto e a issue confirmarem esse padrão**.
- Cada Worker deve produzir seu relatório `.md` com: objetivo, arquivos gerados, requisitos/critério de aceite, evidências, verificações executadas, limitações, pendências, alterações fora de escopo e conclusão justificada.
- **Relatório de execução não é veredito de aprovação.** O veredito compete ao Antigravity mediante verificação independente.
- Não editar a monografia, requisitos aprovados, UML ou mockups quando a issue não autorizar expressamente.
- Se um artefato de outro Worker precisar ser alterado, abrir nova issue ou obter aprovação prévia.
- Preservar arquivos e organização existentes, inclusive `referencias/`, e usar a nomenclatura real do projeto.

## 9. Issue inicial planejada — apenas referência, não autorização automática

A primeira issue proposta é **`docs(sern): alinhar especificação v0.2 e metodologia do protótipo`**. Seu escopo esperado é identificar a versão oficial da especificação, conferir TensorFlow/Keras e corrigir na metodologia a afirmação de ausência de interface, alinhando o planejamento do TCC II ao painel local.

Esta seção **não ordena iniciar a correção**. O número, o texto definitivo, a branch e os critérios de aceite vêm da **issue efetivamente criada no GitHub**. Não pressupor que ela já existe ou que seja a `#1`.

## 10. Condição para conclusão

A entrega somente pode ser encaminhada à integração quando:

- os artefatos e relatórios solicitados pela issue estiverem disponíveis;
- o Codex houver documentado verificações reais e disponibilizado `PR.md` para auditoria;
- o Antigravity tiver avaliado **o mesmo commit/diff entregue** e emitido parecer favorável;
- os controles do repositório e os testes obrigatórios aplicáveis estiverem satisfeitos;
- o responsável pelo TCC houver autorizado expressamente o merge.

Na falta de evidências, marcar a condição como pendente; nunca inventar aprovação, teste ou resultado.
