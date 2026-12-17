# Tiling Ink

Decoração minimalista para **KWin no KDE Plasma 6**, inspirada no Sway e no i3. A barra compacta mostra o título à esquerda, sem ícones ou botões. O contorno azul muda de intensidade para indicar qual janela está em foco.

![Alacritty com a barra escura do Tiling Ink e uma borda azul fina](image-resources/20261217_084000.png)

**Versão 0.1.0** · [Instalação](#instalação) · [Personalização](#personalização) · [Remoção](#remoção-e-recuperação) · [Testes](docs/testing.md)

O tema funciona em janelas cuja moldura é desenhada pelo KWin (SSD). Aplicativos GTK, Electron e navegadores que desenham a própria barra (CSD) podem manter a aparência original.

## Instalação

Você precisa do Plasma 6 com Aurorae V2, Bash, GNU coreutils e Python 3. Para importar cores ou remover o tema, também precisa de `kreadconfig6`. A instalação é por usuário, sem compilação ou `sudo`.

Na raiz do projeto, escolha **um** dos comandos.

| Paleta | Primeira instalação | Atualização com backup |
| --- | --- | --- |
| Escura com contorno azul | `./scripts/install.sh` | `./scripts/install.sh --update` |
| Cores atuais do KDE | `./scripts/install.sh --kde` | `./scripts/install.sh --update --kde` |

1. Abra **Configurações do sistema → Cores e temas → Decorações da janela**, selecione **Tiling Ink** e clique em **Aplicar**.
2. Escolha **Tiny** (Minúscula), a menor borda com laterais, para obter 2 px. A opção Normal impõe pelo menos 4 px. Mantenha o tamanho padrão dos botões.
3. Se quiser uma fonte monoespaçada, escolha **JetBrains Mono Regular 10 pt** ou **Noto Sans Mono Regular 10 pt** em **Fontes → Título da janela**.
4. Se ainda aparecer um ícone ou botão, anote a disposição atual e remova os itens em **Configurar botões da barra de título**.

Fonte, bordas e botões podem afetar outras decorações. Os scripts preservam essas preferências. Se o tema não aparecer, reabra as Configurações. Se necessário, salve o trabalho e entre novamente na sessão.

**Sem botões**, use os atalhos padrão **Alt+F4** para fechar e **Alt+F3** para abrir o menu da janela. O clique direito na barra também abre o menu.

<details>
<summary>Instalação manual</summary>

Execute `python3 tests/validate_theme.py` e copie a pasta [TilingInk](themes/TilingInk) inteira para `${XDG_DATA_HOME:-$HOME/.local/share}/aurorae/themes/`. Crie os diretórios pais se necessário. Se já houver uma instalação, use a atualização com backup para evitar misturar versões.

</details>

## Personalização

| Janela | Barra | Contorno | Texto |
| --- | --- | --- | --- |
| Ativa | `#161616` | `#84B6F5` | `#FFFFFF` |
| Inativa | `#1A1A1A` | `#648ABA` | `#DCDCDC` |

Com `--kde`, o instalador copia o fundo e o texto de `[Colors:Window]` e o destaque de `[General]` (`AccentColor`) em `kdeglobals`. Se o destaque estiver ausente ou transparente, usa o fundo de seleção. Para a janela inativa, aproxima cada canal do fundo em até quatro níveis da cor do texto e reduz o contraste do contorno e do título.

**Depois de trocar o esquema do KDE**, execute `./scripts/install.sh --update --kde` e reaplique o tema. A importação ocorre apenas durante a instalação ou atualização.

### Ajustes nos arquivos

O KWin gerencia as janelas e fornece o título. KDecoration conecta o KWin ao Aurorae V2, que lê as opções com KConfig, monta a moldura vetorial SVG com KSvg e usa Qt para desenhar o título. Títulos longos recebem reticências no meio.

| Arquivo | O que editar |
| --- | --- |
| [decoration.svg](themes/TilingInk/decoration.svg) | Altere os preenchimentos hexadecimais de `decoration` e `decoration-inactive`. O centro dá cor à barra. Os quatro lados e quatro cantos formam o contorno. Ao maximizar, fica apenas o centro do estado correspondente. |
| [TilingInkrc](themes/TilingInk/TilingInkrc) | Ajuste `ActiveTextColor` e `InactiveTextColor` em RGBA decimal, com opacidade 255. Para mudar a espessura das bordas, ajuste também lados e cantos no SVG. |
| [metadata.desktop](themes/TilingInk/metadata.desktop) | `Name` define o nome exibido. Se mudar esse campo, atualize o validador. A pasta determina o identificador `__aurorae__svg__TilingInk` e o nome `TilingInkrc`. |

A 96 dpi, `TitleHeight` de 20 px e as margens `TitleEdgeTop` e `TitleEdgeBottom` de 2 px somam **24 px lógicos**. Botões maiores podem aumentar a altura. Sem botões, `TitleEdgeLeft` de 2 px e `TitleBorderLeft` de 4 px dão **6 px de recuo**. O tema zera `ButtonWidthMenu`, `ButtonWidthAppMenu` e `ExplicitButtonSpacer` para evitar espaço reservado.

Para usar as cores editadas, execute `./scripts/install.sh --update` e alterne entre Breeze e Tiling Ink.

### Referência visual

![Conceito original com IntelliJ IDEA em foco à esquerda e Konsole inativo à direita](image-resources/reference/theme-reference.png)

O desenho original mostra a geometria e a diferença de foco. A versão atual usa a paleta escura da tabela. O papel de parede e o conteúdo dos aplicativos ficam a cargo do sistema e de cada aplicativo.

## Remoção e recuperação

1. Aplique **Breeze** ou outra decoração. Se a barra falhar, abra as Configurações pelo KRunner com **Alt+Espaço**. Restaure as preferências de fonte, bordas e botões que tiver alterado.
2. Execute `./scripts/uninstall.sh` e digite `REMOVER`.
3. Para recuperar uma versão anterior, copie a pasta `TilingInk` do backup para `${XDG_DATA_HOME:-$HOME/.local/share}/aurorae/themes/` e selecione o tema novamente.

A atualização imprime o caminho do backup em `aurorae/backup.XXXXXXXX/TilingInk`. Os scripts recusam links simbólicos e arquivos extras. Se arquivos danificados impedirem a remoção, mantenha Breeze ativo e mova apenas a pasta instalada `TilingInk` para fora de `themes` antes de restaurar o backup.

## Desenvolvimento

O diagnóstico registrado no Fedora 45 KDE com Wayland identificou `plasma-workspace`, `kwin`, `kwin-common` e o pacote separado `aurorae` na versão `6.8.4-2.fc45`. A validação visual completa continua pendente. Consulte o [roteiro de testes](docs/testing.md).

Para orientar Claude, Gemini, Codex ou outro agente, copie [AGENTS.md.example](AGENTS.md.example) com `cp -n AGENTS.md.example AGENTS.md` e ajuste as instruções locais. Se a ferramenta usar outro arquivo de instruções, indique o modelo diretamente ou adapte o nome. O Git ignora `AGENTS.md` neste projeto.

Consulte o código do Aurorae para [identidade do tema](https://github.com/KDE/aurorae/blob/v6.8.4/v2/decorationthemeprovider.cpp), [medidas](https://github.com/KDE/aurorae/blob/v6.8.4/v2/decorationtheme.cpp) e [renderização](https://github.com/KDE/aurorae/blob/v6.8.4/v2/decoration.cpp). O KDE também documenta o [formato FrameSvg](https://develop.kde.org/docs/plasma/theme/background/) e o [painel de decorações](https://docs.kde.org/trunk_kf6/en/kwin/kcontrol/kwindecoration/index.html).

Licença ainda não definida.
