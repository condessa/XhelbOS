# XhelbOS 12.26 «Silves» — Documento de Desenho

Data: 2026-11-30 · Estado: aprovado por delegação do utilizador («de resto deixe ao teu critério»)

## 1. Intenção

O XhelbOS é uma distribuição Linux própria, baseada no Debian 13 (trixie), pensada
para quem vem do Windows 11 e quer um computador que «simplesmente funciona»:
ambiente Cinnamon por omissão, poucos programas mas os certos (navegação, escritório,
multimédia), instalador gráfico e uma identidade visual inspirada no Castelo de Silves.

A frase que guia as decisões: **familiar como o Windows, sóbrio como o Algarve** —
o utilizador reconhece o sítio onde clica, mas o sistema não é uma imitação.

## 2. Objetivos, não-objetivos e anti-objetivos

Objetivos:

- Imagem ISO híbrida (BIOS + UEFI) amd64, *live* com instalador gráfico, arrancável
  de pen USB sem instalar.
- Cinnamon como ambiente por omissão, com barra inferior centrada ao estilo Windows 11.
- Conjunto de aplicações enxuto: navegador, escritório, correio, multimédia, PDF,
  arquivos, captura de ecrã, gestão de discos, software e atualizações.
- Português de Portugal por omissão, com teclado pt e fuso Europe/Lisbon.
- Identidade completa: logótipo, wallpapers, ecrã de arranque, login, instalador.
- Projeto reproduzível: `sudo lb build` numa máquina Debian 13 gera a mesma ISO.

Não-objetivos (nesta versão):

- Suporte a outras arquiteturas (arm64, i386) e a outros ambientes gráficos.
- Repositórios próprios, atualizações OTA, assinatura de pacotes própria.
- Windows Subsystem, suporte oficial a jogos/Steam por omissão.
- Tradução para outras línguas além de pt-PT e en (o Debian já as traz).

Anti-objetivos (falhar mesmo que o resto funcione):

- Instalador que não instala ou que deixa o sistema sem arranque.
- Sistema «mínimo» que obriga o recém-chegado a abrir o terminal para tarefas básicas.
- Tema que quebra aplicações GTK4/Qt por ter sido alterado à força.
- Marca que parece um clone barato do Windows (wallpaper do Windows, ícones copiados).

## 3. Abordagens consideradas

| Abordagem | O que dá | Custo/risco |
|---|---|---|
| A. Projeto **live-build** (Debian nativo) | Caminho canónico; live-boot, ISO híbrida e instalador suportados; manutenção simples; qualquer Debian 13 reconstrói | Exige root; não constrói nesta máquina (sudo bloqueado); *quirks* do live-build |
| B. Construtor próprio **rootless** (mmdebstrap + mksquashfs + GRUB) | Produz ISO nesta máquina, controlo total, imagem mais pequena | Reimplementa live-boot/live-config, mais código, mais frágil, resultados menos testados |
| C. **Híbrido**: projeto live-build + script rootless que consome as mesmas listas/includes | Fonte única de verdade; ISO possível aqui e no computador do utilizador | Duas vias a manter; a via rootless é «melhor esforço» |

**Decisão: C.** O projeto live-build é a fonte de verdade e o que o utilizador corre
com `sudo lb build`. O script `scripts/build-rootless.sh` reutiliza exatamente as
mesmas listas de pacotes, `includes.chroot` e hooks para tentar gerar a mesma ISO
sem root (ambiente de desenvolvimento/CI); é marcado como experimental e não
substitui o build oficial. O `auto/config` continua a ser o único sítio onde os
parâmetros live-build são definidos; o script rootless lê os mesmos ficheiros.

## 4. Identidade

- **Nome:** XhelbOS. **Versão:** 1.0, nome de código **«Silves»**. As versões
  seguintes recebem nomes de terras algarvias (Lagos, Tavira, Sagres, Monchique).
- **Assinatura:** «Feito no Algarve. Pronto para o dia a dia.»
- **Logótipo:** castelo estilizado (muralha com ameias e torre) dentro de um
  escudo arredondado, sobre gradiente poente (terracota → âmbar) e noite indigo.
  Versão símbolo (só castelo) para o menu, versão horizontal com wordmark «XhelbOS».
- **Paleta (arte):**
  - noite `#141B2B`, noite funda `#0C111C`
  - pedra `#D9A066`, areia `#E8C79A`
  - terracota `#C4552D` (arte e botões principais), terracota funda `#9C3F1F`
  - ouro `#E8B04B`, Atlântico `#2E6F95`
  - texto claro `#F2EDE4`, texto escuro `#1A1F2B`
- **Wallpapers:** fotografia do Castelo de Silves fornecida pelo projeto
  (640×426), tratada em pós-produção para 2560×1440: graduação crepúsculo
  (escuro, por omissão) e amanhecer (claro), vinheta, grão discreto e escurecimento
  das zonas da barra. A mesma fotografia alimenta o GRUB, o Plymouth e o ecrã de
  login, em versões desfocadas e escurecidas para legibilidade.
- **Nota de direitos:** a fotografia foi fornecida pelo autor do projeto; antes de
  uma distribuição pública, confirmar a licença e manter o crédito em
  `docs/CREDITOS.md`.
- **Tipografia:** Inter (interface), com Noto Sans e Liberation Sans como
  alternativas; Carlito/Caladea para compatibilidade com documentos do Office.
- **Som:** sem sons próprios nesta versão (o Debian já traz o tema de sons).

## 5. Experiência

### 5.1 Cinnamon ao estilo Windows 11

- Painel **inferior**, 44 px, uma só barra, zonas do Cinnamon 6.4:
  - centro: menu («Iniciar», ícone do castelo) + lista de janelas agrupada;
  - direita: bandeja, rede, som, energia, relógio com data, «mostrar ambiente de trabalho»;
  - esquerda: vazia (espaço respirável).
- Ícones Papirus (variante escura), cursores Adwaita, janelas com cantos
  arredondados 8 px, sombras suaves, barra translúcida.
- Tema **Xhelb** (Cinnamon) derivado do tema predefinido, com painel translúcido
  escuro e destaque azul do Adwaita (o mesmo das aplicações GTK), para manter a
  coerência com o resto do sistema; a terracota fica reservada à arte, ao logótipo
  e ao botão principal. Modo escuro por omissão. Nada de temas externos obrigatórios.
- Atalhos familiares: `Super` abre o menu, `Super+E` abre a pasta pessoal,
  `Super+L` bloqueia, `Ctrl+Alt+T` abre terminal, `Alt+Tab` alterna janelas.
- Ambiente de trabalho com ícones: Pasta pessoal, Lixeira, «Instalar XhelbOS»
  (apenas na sessão live) e «Bem-vindo».
- Relógio com data, notificações nativas, área de transferência e captura de ecrã
  integradas no Cinnamon.

### 5.2 Aplicações (política «poucas, mas as certas»)

Navegação e comunicação: `firefox-esr` (pt-PT), `thunderbird` (pt-PT).
Escritório: LibreOffice Writer, Calc, Impress e Draw (pacotes separados, não o
metapacote completo), `libreoffice-gtk3`, dicionários/hifenização pt-PT,
`fonts-crosextra-carlito`, `fonts-crosextra-caladea`, `fonts-liberation`.
Multimédia: `vlc`, codecs GStreamer e `libavcodec-extra`, `evince` (PDF),
`eog` (imagens), `file-roller` (arquivos), `rhythmbox`? — não: VLC cobre música.
Sistema: `gnome-terminal`, `xed` (editor), `gnome-calculator`, `gnome-system-monitor`
(o «Gestor de tarefas» que os utilizadores do Windows procuram), `gnome-disk-utility`,
`gdebi`, `p7zip-full`, `curl`, `wget`, `htop`, `fastfetch`.
Rede e periféricos: NetworkManager + `network-manager-gnome`, `bluez` + `blueman`,
`system-config-printer`, `simple-scan`.
Manutenção: `flatpak` + `gnome-software` (com Flathub configurado), `synaptic`
(para quem quiser o método clássico), `fwupd`, `unattended-upgrades` (segurança),
`gufw` (firewall com interface), `timeshift` (se disponível em trixie; senão
`backupninja`/`rsync` documentado).
Ambiente: `cinnamon-core`, `cinnamon-l10n`, `lightdm` + `slick-greeter`,
`gnome-keyring`, `policykit-1`, `xdg-user-dirs-gtk`, `desktop-base` substituído
pela nossa arte.

Fora por omissão (instaláveis depois): Wine, Steam, jogos, suítes extra, IDEs,
servidores, kernels alternativos, drivers proprietários NVIDIA (documentado;
`firmware-misc-nonfree` e `nvidia-driver` ficam a um clique no Software).

### 5.3 Sessão live e instalação

1. Arranque: GRUB com «XhelbOS Live», «XhelbOS Live (gráficos seguros)» e
   «Instalar XhelbOS» (arranca a sessão live e abre o instalador automaticamente).
2. Sessão live: utilizador `xhelbos`, sem password, autologin, ecrã de boas-vindas
   com três cartões: Instalar, Experimentar, Manual.
3. Instalador **Calamares 3.3** com marca XhelbOS, em pt-PT: língua, teclado,
   disco (apagar disco / instalar ao lado / manual), utilizador, resumo, instalação
   com diapositivos, fim com «Reiniciar».
4. Pós-instalação: o sistema arranca com o mesmo aspeto; o Calamares remove os
   pacotes de live e deixa o Cinnamon como sessão por omissão.

### 5.4 Arranque e login

- **GRUB:** fundo «Silves ao crepúsculo», logótipo, entradas claras, tempo de
  espera 5 s, opção de arranque em modo seguro (nomodeset / vga=791).
- **Plymouth:** tema script próprio, fundo noite, castelo e nome, indicador de
  progresso discreto; fallback para texto se a placa não suportar.
- **LightDM/Slick Greeter:** fundo do castelo, logótipo, campo de password
  centrado, sessão Cinnamon por omissão.

## 6. Arquitetura técnica

```
chelbOS/
├── auto/config                  # parâmetros live-build (fonte de verdade)
├── config/
│   ├── package-lists/*.list.chroot
│   ├── hooks/normal/*.hook.chroot   # configuração, limpeza, dconf, branding
│   ├── includes.chroot/             # /etc, /usr/share, /etc/skel, Calamares
│   ├── includes.binary/             # ficheiros da ISO (ex.: README, autoria)
│   └── bootloaders/                 # grub.cfg, splash, tema GRUB
├── branding/                        # fontes SVG + render PNG (script)
├── scripts/                         # build.sh, build-rootless.sh, render-assets.sh
└── docs/                            # este documento + guia de construção
```

- Base: `lb config --distribution trixie --architectures amd64 --binary-images
  iso-hybrid --archive-areas "main contrib non-free-firmware" --apt-recommends
  false --iso-volume XHELBOS --bootappend-live "boot=live components
  username=xhelbos hostname=xhelbos locales=pt_PT.UTF-8 keyboard-layouts=pt
  timezone=Europe/Lisbon quiet splash"`.
- Firmware não-livre incluído (Wi-Fi, gráficos, microcódigo) porque sem ele um
  recém-chegado fica sem rede no portátil.
- `--debian-installer none` (o instalador é o Calamares), `--memtest none`,
  `--compression xz`, `--checksums sha256`.
- Hook `0100-xhelbos-branding`: instala arte, `/etc/os-release` próprio, tema,
  ícone do menu, dconf por omissão, ativa serviços, define locale e teclado,
  ajusta `/etc/skel`, cria o atalho do instalador.
- Hook `0200-xhelbos-cleanup`: remove cache apt, logs, machine-id, chaves SSH,
  históricos e pacotes de compilação; garante que nada de pessoal vai na ISO.
- Calamares: `calamares` + `calamares-settings-debian` (helpers Debian) com
  `branding/xhelbos` próprio, `settings.conf` e módulos ajustados; GRUB/EFI
  instalados no sistema destino via lista de pacotes.
- Identificação: `/etc/os-release` (`ID=xhelbos`, `ID_LIKE=debian`,
  `VERSION="12.26 (Silves)"`), `/etc/issue`, motd, `fastfetch` com o castelo.

## 7. Requisitos de construção e limitações

- Construir com root numa Debian 13 (ou contentor Debian 13 com privilégios),
  ~15 GB livres e Internet; `sudo apt install live-build` e `sudo lb build`.
- Esta máquina de desenvolvimento não tem root (sudo bloqueado) nem
  `xorriso`, pelo que a ISO oficial não é gerada aqui; o script rootless é a
  tentativa de validação local e pode falhar em ambientes sem user namespaces.
- Secure Boot: a ISO não é assinada; documentar como desativar ou usar shim.
- Sem KVM nesta máquina: testes em QEMU correm em emulação (lentos).

## 8. Validação

1. Resolução da lista de pacotes com estado APT limpo (`apt-get -s`), sem pacotes
   inexistentes ou conflitos.
2. Validação de sintaxe: YAML do Calamares, JSON dos applets, SVG, shell
   (`shellcheck` quando disponível), `lb config` no ambiente de build.
3. Já verificado nesta máquina: resolução de 1342 pacotes sem conflitos, esquema
   GSettings com `--strict`, e o tema GRUB numa ISO mínima arrancada em QEMU
   (BIOS, TCG) — menu, fontes, cores e logótipo corretos.
4. Build real (`sudo lb build`) e arranque em QEMU/pen USB, verificação de:
   login, rede, som, Wi-Fi (se hardware), Firefox, LibreOffice, instalador até ao
   fim, reinício no sistema instalado.
4. Verificação de que a ISO não contém dados pessoais nem o `.scratch/`.

## 9. Riscos

- **Instalador Calamares em Debian:** a configuração Debian existe e é usada, mas
  cada imagem tem de acertar no *unpackfs*, no bootloader e na remoção dos pacotes
  live. Mitigação: partir da configuração oficial e testar o fluxo completo.
- **Tema derivado do Adwaita:** alterações de cor podem quebrar contraste em
  aplicações GTK4. Mitigação: só recolorear o GTK3/Cinnamon, deixar GTK4 com o
  Adwaita nativo e testar Firefox/LibreOffice/Nemo.
- **Tamanho da ISO:** escritório + browser + codecs + firmware deve ficar entre
  2,0 e 2,8 GB. Se passar, cortar LibreOffice Impress/Draw e Thunderbird.
- **Pacotes em falta em trixie** (`xreader`, `timeshift`): substituir por
  equivalentes Debian (`evince`, `rsync`+`cron` documentado) em vez de os inventar.
- **Sem root:** não é possível provar o build aqui; o documento e o script dizem-no
  sem rodeios.

## 10. Decisões deixadas ao construtor

- Nome final dos temas («Xhelb», «Xhelb-Dark») e variantes de wallpaper.
- Texto exato dos ecrãs de boas-vindas e dos diapositivos do Calamares.
- Se o pacote `timeshift` existir em trixie, incluí-lo; caso contrário, documentar
  a alternativa e não bloquear o build.
- Ordem dos ícones no painel e no menu (desde que o menu fique ao centro).
