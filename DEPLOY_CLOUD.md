# Implantação gratuita inicial (Render + Supabase)

O `render.yaml` descreve um serviço web gratuito no Render. O banco PostgreSQL e o armazenamento de mídia devem ser criados no Supabase e ligados por variáveis de ambiente.

## Passos necessários no painel

1. Crie um projeto Supabase e guarde com segurança a senha do banco.
2. Copie a URL PostgreSQL/connection string com SSL e configure `DATABASE_URL` no Render.
3. Crie um bucket privado no Supabase Storage e gere credenciais S3 dedicadas.
4. Configure `SUPABASE_STORAGE_BUCKET`, `AWS_S3_ENDPOINT_URL`, `AWS_S3_REGION_NAME`, `AWS_ACCESS_KEY_ID` e `AWS_SECRET_ACCESS_KEY`.
5. Configure `DJANGO_ALLOWED_HOSTS` com o domínio Render e `DJANGO_CSRF_TRUSTED_ORIGINS` com a origem HTTPS.
6. Conecte o repositório ao Render e faça o deploy.
7. Crie o primeiro usuário administrador por uma tarefa/shell segura do serviço (`python manage.py createsuperuser`).

Não publique segredos no GitHub, em arquivos do APK, em prints ou em mensagens. O serviço gratuito pode dormir por inatividade; a primeira abertura após pausa pode demorar. Não é uma garantia de disponibilidade contínua.

**A implantação remota, as credenciais e a sincronização ainda não foram ativadas por este pacote.** Consulte `docs/ARQUITETURA_OFFLINE_FIRST.md` antes de inserir dados reais.
