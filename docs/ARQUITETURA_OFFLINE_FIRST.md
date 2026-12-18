# Arquitetura offline-first — Reforço Escolar da Tia Silvana

## O que foi preparado nesta versão

- Projeto Android nativo em Kotlin.
- WebView apontando para o servidor local `127.0.0.1:8765`.
- Python embarcado no APK via Chaquopy.
- Projeto Django original incluído no APK como `django_project.zip`.
- Inicialização do Django dentro do aplicativo.
- Migrações automáticas na primeira inicialização.
- SQLite privado em `filesDir/tia_silvana_data/reforco_local.sqlite3`.
- Arquivos de mídia e estáticos gravados no armazenamento privado do app.
- Configuração do Django para PostgreSQL via `DATABASE_URL` em produção.
- Configuração de armazenamento de mídia compatível com Supabase Storage (S3 API).
- Modelo de implantação inicial no Render (`render.yaml`).

## Limite importante: sincronização entre pessoas ainda não está ativa

Esta entrega prepara os dois modos de execução (Django local/SQLite e Django remoto/PostgreSQL), mas **não implementa ainda a sincronização bidirecional dos registros pedagógicos** entre o SQLite de cada aparelho e o banco central. Também não cria automaticamente os vínculos de autorização entre responsável e aluno para a API móvel.

Não habilite uso com dados reais de crianças nem distribua o APK como versão de produção até implementar e testar:

1. API autenticada para sincronização incremental (push/pull) por entidade.
2. Fila local persistente de operações pendentes e retentativas.
3. IDs globais UUID, versão de registro, idempotência e resolução de conflitos.
4. Permissões por perfil e vínculo explícito responsável-aluno, com filtragem no servidor.
5. Sincronização segura de anexos/imagens e política de retenção.
6. Testes de concorrência, perda de conexão, duplicidade, reinstalação e backup/restauração.

O acesso dos pais no mesmo APK deve ser controlado por login e permissões no servidor; esconder telas no aplicativo não é controle de segurança suficiente.

## Banco de dados central

O projeto aceita `DATABASE_URL` PostgreSQL. Para Supabase, use a URL de conexão do banco (preferencialmente pooler apropriado ao ambiente) e mantenha SSL habilitado. Nunca coloque credenciais do Supabase dentro do APK ou no GitHub.

## Arquivos de mídia

O plano gratuito do Render usa disco efêmero. Configure Supabase Storage via S3 API antes de produção:

- `SUPABASE_STORAGE_BUCKET`: nome do bucket privado.
- `AWS_S3_ENDPOINT_URL`: endpoint S3 do projeto Supabase.
- `AWS_S3_REGION_NAME`: região exibida pelo Supabase.
- `AWS_ACCESS_KEY_ID` e `AWS_SECRET_ACCESS_KEY`: credenciais S3 do bucket.

Use bucket privado e URLs assinadas. Não use credenciais `service_role` no aplicativo Android.

## Offline e nuvem são modos diferentes

O app Android inicia o Django local e usa SQLite. O serviço hospedado usa PostgreSQL. Os dados não atravessam automaticamente entre esses bancos até que o protocolo de sincronização acima seja implementado. O APK atual não depende da nuvem para abrir o servidor local, mas ainda não sincroniza os dados com outros aparelhos.
