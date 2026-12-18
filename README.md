# Reforço Escolar da Tia Silvana

Sistema Django para gestão escolar e comunicação com famílias, com uma estrutura Android nativa adicionada.

## Conteúdo deste pacote

- `android/`: projeto Android Kotlin + WebView + Python embarcado via Chaquopy. O projeto Django é empacotado dentro do APK e executado localmente com SQLite.
- `config/settings.py`: modo local Android (SQLite) e modo hospedado (PostgreSQL por `DATABASE_URL`).
- `render.yaml`: ponto de partida de deploy no Render.
- `DEPLOY_CLOUD.md`: configuração de Render + Supabase.
- `docs/ARQUITETURA_OFFLINE_FIRST.md`: arquitetura, escopo implementado e pendências de sincronização.
- `docs/ANDROID_BUILD.md`: instruções de compilação.

## Atenção

A base Android local está adicionada, mas a sincronização automática bidirecional entre aparelhos ainda precisa ser implementada e testada. O pacote não contém credenciais de hospedagem e não inclui APK compilado. Não use dados reais de crianças até concluir as etapas de segurança e sincronização descritas na documentação.

## Desenvolvimento web

Consulte `LEIA-ME.txt` para instruções existentes do projeto Django.
