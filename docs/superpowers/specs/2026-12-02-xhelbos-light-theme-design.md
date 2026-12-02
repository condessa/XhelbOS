# XhelbOS 12.26 — modo claro/escuro do ambiente

## Intenção

Dar ao XhelbOS um interruptor **Claro / Escuro** que muda o ambiente inteiro
— painel, menu, janelas, ícones e fundo — sem terminal e sem reiniciar a
sessão. O escuro atual continua a ser o modo por omissão.

## Objetivos

- Criar o tema Cinnamon **Xhelb-Light**, variante clara do Xhelb atual
  (painel e menu claros, texto escuro, dourado como acento).
- Criar a aplicação **Aparência** (`xhelbos-appearance`) com dois botões,
  Claro e Escuro, e indicar o modo ativo.
- Trocar, no mesmo gesto:
  - tema Cinnamon (`org.cinnamon.theme name`);
  - tema GTK (`Adwaita` / `Adwaita-dark`);
  - ícones (`Papirus` / `Papirus-Dark`);
  - fundo (`xhelbos-silves-amanhecer.jpg` / `xhelbos-silves-noite.jpg`).
- Guardar a escolha nas definições do utilizador (gsettings), para
  sobreviver a logout e reinício.
- Entrada «Aparência» no menu, junto às restantes ferramentas XhelbOS.

## Não-objetivos

- Modo automático por hora (fica para uma versão seguinte).
- Alterar o greeter do LightDM, Plymouth ou o instalador.
- Tema de terceiros ou pacote externo.

## Abordagens consideradas

1. **Gerar Xhelb-Light a partir do tema Cinnamon** (escolhida).
   O tema base do Cinnamon é copiado em tempo de construção; um script
   aplica uma paleta clara ao `cinnamon.css` e junta os ajustes Xhelb
   claros. Fica tudo no projeto, sem dependências novas, e acompanha a
   versão do Cinnamon.
2. **Incluir o Mint-Y-Light** (rejeitada).
   Resultado mais "acabado", mas obriga a transportar ficheiros de outra
   distribuição, com licença e manutenção adicionais.
3. **Só mudar janelas/fundo e deixar o painel escuro** (rejeitada).
   Não cumpre o pedido de um modo claro do SO.

## Desenho

- `make-light-theme.py` (no chroot) copia `/usr/share/cinnamon/theme` para
  `/usr/share/themes/Xhelb-Light/cinnamon`, aplica o mapa de cores claro e
  acrescenta `theme-overrides-light.css` (painel branco, menu claro, texto
  escuro, acento dourado).
- `xhelbos-appearance` (GTK3/PyGObject, sem terminal):
  - botões Claro/Escuro com o modo atual selecionado;
  - `--light` / `--dark` para uso por linha de comandos;
  - aplica as quatro chaves gsettings acima.
- `xhelbos-appearance.desktop` em `Categories=Settings;System;`.
- O modo escuro reproduz exatamente o aspeto atual.

## Critérios de aceitação

- Clicar em «Claro» muda painel, menu, janelas, ícones e fundo sem reiniciar.
- Clicar em «Escuro» repõe o aspeto atual.
- A escolha mantém-se após logout e reinício.
- Nenhum passo exige terminal.
- Testado na sessão live e no sistema instalado (Clasus M72R), com captura
  de ecrã dos dois modos.

## Riscos

- O `cinnamon.css` base tem muitos tons; o mapa de cores pode deixar algum
  elemento com contraste fraco. Mitigação: revisão visual no PC antigo e
  ajustes no `theme-overrides-light.css`.
- Aplicações Flatpak/libadwaita podem não seguir o tema GTK; ficam com o
  esquema do sistema (fora do âmbito).
