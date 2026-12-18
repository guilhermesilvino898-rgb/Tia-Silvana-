# Plano de sincronização offline-first

## Estado atual

O app Android trabalha com banco SQLite privado. O servidor remoto pode usar PostgreSQL. Ainda não existe uma API que faça os dois bancos trocarem alterações. O plano abaixo é a especificação para a próxima fase, não uma funcionalidade já ativa.

## Componentes necessários

1. **Identidade global:** UUID imutável por registro sincronizável, sem substituir códigos legíveis existentes como `ALU-...`.
2. **Dispositivo:** registro por instalação, com chave revogável e usuário vinculado; nunca confiar apenas em um `device_id` enviado pelo cliente.
3. **Fila local:** operações pendentes gravadas em SQLite na mesma transação da alteração local, com chave de idempotência, tentativas, estado e erro.
4. **Log remoto:** sequência monotônica por evento para pull incremental confiável, com tombstones para exclusões.
5. **Push:** lote limitado, validação de esquema, autorização no servidor, idempotência e resposta individual por operação.
6. **Pull:** cursor opaco, paginação, escopo calculado no servidor e exclusão de campos que o perfil não pode ver.
7. **Anexos:** upload separado com URL temporária assinada; credenciais administrativas de storage nunca podem estar no APK.
8. **Conflitos:** política por entidade, sem regra global de “última gravação vence” para finanças, frequência, relatórios e autorizações.

## Regras de acesso mínimas

- Administradora: acesso administrativo autorizado a toda a unidade.
- Professor: somente turmas, alunos e registros pedagógicos atribuídos.
- Responsável: somente alunos vinculados por `LearnerGuardian`, respeitando `visible_to_guardian` e estados publicados.
- O servidor é a autoridade final. Ocultar menus ou telas no Android não é controle de acesso.

## Ordem de implementação

1. Corrigir e validar modelos/migrações e criar testes de permissão.
2. Adicionar API autenticada, registro/revogação de dispositivos e rate limiting.
3. Implementar pull incremental somente leitura e testar isolamento entre perfis.
4. Implementar push com allowlist por entidade e idempotência.
5. Adicionar fila local persistente, retentativas e sincronização automática ao recuperar conectividade.
6. Sincronizar anexos e tratar exclusões/conflitos.
7. Testar dois ou mais aparelhos, perda de conexão, duplicidade, reinstalação, backup/restauração e revogação.

## Critério de liberação

Não liberar para dados reais de crianças enquanto os testes de isolamento de responsáveis, professores e administradora, sincronização concorrente, restauração e proteção de anexos não passarem.
