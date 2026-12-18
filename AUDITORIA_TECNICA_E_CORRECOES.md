# Auditoria técnica — Reforço Escolar da Tia Silvana

Data da auditoria: 18/12/2026  
Base examinada: `reforco-escolar-tia-silvana-offline-first.zip`

## Resultado executivo

O pacote contém a estrutura Android nativa (Kotlin + WebView), Python embarcado com Chaquopy, Django local e configuração inicial para implantação remota. O arquivo ZIP original está íntegro, mas havia falhas de empacotamento que impediam considerar o projeto pronto para iniciar.

## Correções realizadas nesta revisão

1. Restaurado `school_data/models.py`, que estava ausente apesar de ser importado por vários aplicativos, formulários, testes e pelo próprio Django.
2. Restaurada a migração `school_data/migrations/0005_supportneed.py`, referenciada por migrações de `learners` e `school_operations`, mas ausente do pacote.
3. Incluídos os modelos de escola, turma, disciplina, vínculo turma-disciplina, matrícula, colaborador e necessidade de apoio, alinhados ao histórico de migrações disponível.
4. Incluídos registros iniciais de categorias de apoio usados pelos testes e formulários (`TEA`, `TDAH` e `LEARNING`).
5. Corrigida a regra de matrícula ativa para evitar tentar inserir uma segunda matrícula ativa antes de encerrar a anterior.
6. Atualizado o ZIP Django embarcado no APK para conter as correções, em vez de continuar distribuindo uma cópia antiga do projeto.

## Arquitetura verificada

- Android nativo com Kotlin.
- WebView carregando o Django local em `127.0.0.1:8765`.
- Python 3.13 via Chaquopy.
- SQLite privado no dispositivo Android.
- Configuração de PostgreSQL via `DATABASE_URL` para ambiente remoto.
- Configuração de armazenamento de mídia via Supabase Storage/S3 ou Google Cloud Storage.
- Render configurado como serviço web remoto.

## Limitações que permanecem — importantes

### Sincronização

A sincronização bidirecional entre SQLite do Android e PostgreSQL remoto **não está implementada** nesta versão. A existência de configuração `DATABASE_URL`, Supabase Storage ou Render não cria sincronização automaticamente.

Ainda precisam ser desenvolvidos e testados: API autenticada de sincronização, fila local persistente, IDs globais, cursor incremental, idempotência, tombstones de exclusão, resolução de conflitos, sincronização de anexos, revogação de dispositivos e regras de acesso por registro.

### Segurança e privacidade

O sistema armazena dados de crianças e campos potencialmente sensíveis sobre necessidades de apoio. Antes de uso real, é necessário revisar autorização por objeto, vínculo responsável-aluno, acesso dos professores por turma/aluno, logs, backups, criptografia em trânsito, política de retenção e exposição de anexos. Não cadastrar dados reais de crianças nesta etapa de desenvolvimento.

### Validação de execução

Foi feita validação de integridade dos ZIPs e sintaxe dos arquivos Python. Não foi possível executar a suíte Django nem compilar o APK neste ambiente, pois não há Django, Android SDK e toolchain Gradle Android disponíveis aqui. Portanto, esta revisão não declara o APK compilado, instalado ou testado em aparelho.

## Próxima etapa recomendada

Implementar a sincronização em fases, começando por autenticação de dispositivo e API de leitura filtrada por perfil; depois escrita idempotente e fila offline; por fim anexos, conflitos e testes multiaparelho. Não liberar edição remota genérica de todos os modelos: cada entidade precisa de serializer e autorização específicos.
