# Verificação do Tiling Ink

## Testes automatizados aprovados

Na raiz do projeto, execute em Bash

```bash
python3 tests/validate_theme.py
for f in scripts/*.sh tests/*.sh; do bash -n "$f" || exit 1; done
bash tests/lifecycle.sh
```

O validador confere identidade, cores de texto, XML, regiões, dimensões de borda e IDs. Aceita apenas retângulos com preenchimentos hexadecimais, sem referências externas. O teste de instalação usa HOME e XDG temporários com espaços no caminho. Verifica instalação fora do projeto, recusa de sobrescrita, atualização com comparação do backup, bloqueio de remoção com tema configurado, cancelamento, remoção confirmada e recusa de links simbólicos. Mensagens de recusa são esperadas.

O diagnóstico usou /etc/os-release, XDG_SESSION_TYPE, kwin_wayland --version, rpm -q plasma-workspace kwin kwin-common aurorae, rpm -ql aurorae e fc-match. A consulta direta a plasmashell --version falhou no ambiente isolado. A versão do Plasma foi obtida pelo RPM. kwin-applywindowdecoration não foi encontrado no PATH.

## Testes manuais pendentes

O tema não foi aplicado ao perfil real. Após seguir o README, compare a geometria com a [referência conceitual](../image-resources/reference/theme-reference.png) e as cores padrão com a [captura do Alacritty](../image-resources/20261217_084000.png).

| Ação | O que observar |
|---|---|
| Abrir o painel de decorações | Tiling Ink listado com prévia válida |
| Alternar foco entre Dolphin e Konsole lado a lado | Borda de destaque na ativa e tom suavizado na inativa, com pouca mudança no fundo |
| Redimensionar uma janela flutuante | Cantos retos e contorno contínuo de 2 px na opção Tiny |
| Encaixar duas janelas e arrastar pelas extremidades da barra | Sem espaços reservados, menus inesperados ou cliques invisíveis |
| Maximizar, mudar o foco e restaurar | Cor correta, título inteiro na vertical, sem margem externa maximizada |
| Abrir arquivo de nome longo com acentos e Unicode no Kate | Reticências no meio e texto legível |
| Repetir em 100%, 125%, 150% e 200% quando disponíveis | Sem frestas entre barra, bordas e conteúdo |
| Conferir também IntelliJ, se instalado | Moldura nas janelas que usam SSD |
| Testar clique direito, Alt+F3, arrastar e Alt+F4 em janela descartável | Menu, movimento e fechamento funcionais |
| Aplicar Breeze e remover pelo script | Outras decorações e backups preservados |
