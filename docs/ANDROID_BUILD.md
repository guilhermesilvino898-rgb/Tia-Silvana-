# Gerar o APK pelo Android/Termux

## Requisitos

- Android com arquitetura arm64 (ou emulador x86_64).
- JDK 17.
- Gradle 8.11.1 ou compatível com Android Gradle Plugin 8.7.3.
- Conexão com internet durante a primeira compilação para baixar Gradle, Android SDK/NDK e pacotes Python do Chaquopy.
- Espaço livre significativo: o Python e as dependências aumentam o tamanho do APK.

## Projeto

O projeto Android está na pasta `android/`.

Com Android SDK e Gradle configurados, execute dentro dessa pasta:

```bash
gradle assembleDebug
```

APK esperado:

```text
android/app/build/outputs/apk/debug/app-debug.apk
```

## Observações

- A primeira compilação pode falhar em Termux puro se o Android SDK/NDK ou as ferramentas de build não estiverem configuradas. É possível compilar em um ambiente Linux/CI e instalar o APK no celular.
- A compilação Android ainda precisa ser validada em um ambiente com SDK/NDK compatíveis. O ZIP contém o projeto-fonte, não um APK já compilado.
- A versão atual inicia Django local e SQLite. A sincronização com a nuvem não está ativa; consulte `ARQUITETURA_OFFLINE_FIRST.md`.
