# XhelbOS 12.26 «Silves»

Uma distribuição Linux própria, baseada no **Debian 13 (trixie)**, pensada para
quem chega do Windows 11: ambiente **Cinnamon** com a barra em baixo e o menu ao
centro, poucos programas mas os essenciais, instalador gráfico e uma identidade
inspirada no **Castelo de Silves**, no Algarve.

![Wallpaper do XhelbOS](branding/ready/wallpaper/xhelbos-silves-noite.jpg)

## Descarregar

A ISO está em [Releases](https://github.com/condessa/XhelbOS/releases), dividida
em duas partes; junta-as com `cat` e confirma o `SHA256SUMS` (ver
`docs/COMO-JUNTAR.md`).

## O que traz

| Área | Incluído |
|---|---|
| Base | Debian 13.8 trixie, apenas `main contrib non-free-firmware` |
| Ambiente | Cinnamon 6.4, painel inferior centrado, tema Xhelb, ícones Papirus, letra Inter |
| Navegação | Firefox ESR (pt-PT) |
| Escritório | LibreOffice Writer, Calc, Impress e Draw; Carlito/Caladea (compatíveis com Office); dicionários pt-PT |
| Correio | Thunderbird (pt-PT) |
| Multimédia | VLC, codecs GStreamer e `libavcodec-extra`, visualizador de PDF (Evince), imagens (EOG) |
| Sistema | Nemo, terminal, gedit, calculadora, monitor do sistema, gestor de discos, captura de ecrã |
| Software | GNOME Software com repositórios Debian (PackageKit) e Flathub, Synaptic, GDebi, atualizações automáticas, fwupd |
| Hardware | firmware Wi-Fi (Intel, MediaTek, Realtek, Atheros, Broadcom), `wpa_supplicant` e `wireless-regdb`, microcódigo Intel/AMD, Bluetooth, impressoras de rede (`cups-browsed`) e digitalização (`sane-airscan`) |
| Instalação | Calamares 3.3 com marca XhelbOS, em português, instalação ao lado / disco inteiro / manual |

![Boas-vindas do instalador XhelbOS](docs/images/calamares-welcome.png)
| Arranque | GRUB temático, Plymouth com o castelo, login LightDM/Slick Greeter |

O conjunto é intencionalmente enxuto: não traz jogos, IDE, servidores nem suítes
extra. Tudo isso fica a um clique no *Software*.

## Extras (AnyDesk e VirtualBox)

O menu **Extras** instala, a pedido e com ligação à Internet:

- **AnyDesk portátil** — descarrega o `tar.gz` oficial, extrai para
  `~/.local/opt/anydesk` e cria o atalho; não precisa de root.
- **VirtualBox** — descarrega o pacote oficial da Oracle e instala com
  `apt`; pede a password de administrador e compila os módulos do kernel.

Nada disto vai dentro da ISO; só é descarregado quando o utilizador pede.

## Aparência (claro/escuro)

O menu **Aparência** alterna todo o ambiente entre o modo escuro (por omissão)
e o modo claro: painel e menu do Cinnamon (`Xhelb` / `Xhelb-Light`), tema GTK
(`Adwaita-dark` / `Adwaita`), ícones (`Papirus-Dark` / `Papirus`) e fundo
(noite / amanhecer). A escolha fica guardada no utilizador e sobrevive a
logout e reinício.

## Credenciais

| Onde | Utilizador | Palavra-passe |
|---|---|---|
| Sessão live (antes de instalar) | `xhelbos` | `live` (entra automaticamente) |
| Instalador Calamares | — | não há por defeito: crias a tua conta |
| Sistema instalado | o que escolheste no instalador | a que definiste no instalador |

Na sessão live o `sudo` não pede palavra-passe. No sistema instalado, o `root`
não tem palavra-passe ativa: usa `sudo` com a conta que criaste.

O sistema instalado **não** mostra a janela de boas-vindas nem o atalho
«Instalar o XhelbOS» — isso existe apenas na sessão live. Depois de instalar,
entra diretamente no ambiente de trabalho (autologin) ou no ecrã de login.

Por omissão o instalador **avisa** se a palavra-passe for fraca (palavra de
dicionário, curta, igual ao nome de utilizador), mas deixa continuar. Quem quiser
exigir palavras-passe fortes pode marcar a opção «Exigir palavra-passe forte» na
página do utilizador.

## Drivers de terceiros

O componente **non-free** está ativo e há uma aplicação **Drivers adicionais**
no menu. Deteta placas NVIDIA e Wi-Fi Broadcom e instala os pacotes
recomendados (`nvidia-driver`, `broadcom-sta-dkms`) com a tua confirmação.

- Os drivers são software fechado; podem afetar a estabilidade.
- Com Secure Boot ativo, os módulos podem ter de ser assinados.
- Depois de instalar, reinicia o computador.

No primeiro login com rede, o XhelbOS verifica o hardware e mostra um aviso se
houver drivers adicionais disponíveis (NVIDIA/Broadcom); a instalação continua a
ser uma escolha tua.

Também podes instalar manualmente:

```bash
sudo apt update
sudo apt install nvidia-driver          # NVIDIA
sudo apt install broadcom-sta-dkms      # Broadcom
```

## Relatórios de erro e privacidade

No primeiro início de sessão no sistema instalado, o XhelbOS pergunta se autorizas
o envio de registos de erro. **Nada é enviado sem essa autorização.**

- O que é recolhido: erros recentes do sistema e do kernel, unidades falhadas,
  versão do sistema e informação básica de hardware.
- O que é removido antes do envio: nome de utilizador, nome do computador,
  pastas pessoais, IPs, MACs, e-mails e identificadores.
- Depois de autorizares, pode ser enviado um relatório quando forem detetados
  erros graves (no máximo uma vez por arranque), e podes enviar manualmente em
  **Reportar um problema**.
- O destino é interno e **não é mostrado** na interface. Podes desativar tudo em
  **Privacidade e relatórios**.

## Requisitos para construir

- Uma máquina (ou contentor com privilégios) **Debian 13** com root.
- `live-build` (`apt install live-build`), ~15 GB livres e Internet.
- Não é possível construir a ISO dentro de um contentor sem root/`CAP_SYS_ADMIN`;
  esta máquina de desenvolvimento não tem `sudo`, por isso o build tem de correr
  no teu sistema.

## Construir

```bash
git clone <este-repositório> chelbOS && cd chelbOS
sudo apt install live-build xorriso isolinux mtools
sudo ./scripts/build.sh        # ou: make build
```

No fim é impresso o caminho, o tamanho e o SHA256 de
`XhelbOS-12.26-Desktop-amd64.iso` (esperado: ~2,5 GB).
O nome vem de `--image-name` em `auto/config`; o `build.sh` remove o sufixo
`.hybrid` que o live-build acrescenta.

## Testar

```bash
make test-iso                  # arranca em QEMU (BIOS)
```

Para gravar numa pen USB (substitui o conteúdo da pen):

```bash
sudo dd if=live-image-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

## Estrutura

```
auto/config                    parâmetros do live-build (fonte de verdade)
config/package-lists/          listas de pacotes por área
config/preseed/                debconf (evita instalar o GRUB no MBR ao construir)
config/hooks/                  configuração e limpeza do chroot + hook binário do GRUB
config/includes.chroot/        /etc, tema, Calamares, aplicações XhelbOS, manual
config/includes.binary/        tema GRUB na ISO
branding/art.py                logótipo e ícones (SVG)
branding/photo.py              tratamento da fotografia do castelo
branding/ready/                arte final pré-renderizada (versionada)
scripts/                       build, sincronização e rasterização
docs/                          desenho, guia de construção e créditos
```

## Personalizar

- **Programas:** edita `config/package-lists/*.list.chroot`.
- **Aspeto:** `config/includes.chroot/usr/share/xhelbos/theme-overrides.css`,
  `config/includes.chroot/usr/share/glib-2.0/schemas/90_xhelbos.gschema.override`
  e as imagens em `branding/ready/`.
- **Versão e nome:** `auto/config`, `config/includes.chroot/etc/os-release`,
  `config/includes.chroot/etc/calamares/branding/xhelbos/branding.desc`.
- **Arte:** altera `branding/art.py` / `branding/photo.py` e corre
  `./scripts/render-assets.sh` (precisa de `librsvg2-bin`, Pillow e numpy).

## Estado desta versão

Validado:

- Resolução de dependências com `apt` e estado vazio: 159 pacotes diretos,
  **1342 pacotes** resolvidos sem conflitos, com `Recommends` desligado.
- Sintaxe de todo o YAML do Calamares, dos SVG, dos scripts shell e do Python.
- Esquema GSettings validado com `glib-compile-schemas --strict`.
- Tema GRUB construído numa ISO mínima e arrancado em QEMU (BIOS):
  ![Menu GRUB do XhelbOS](docs/images/grub-xhelbos.png)
- Configuração do live-build de acordo com as opções de `lb config` 20250505.

Ainda por validar (requer root e hardware/VM):

- Construção real da ISO e arranque em BIOS e UEFI.
- Instalação completa com Calamares e reinício no sistema instalado.
- Wi-Fi, som, impressão e Bluetooth em hardware real.

O guia em [docs/CONSTRUIR.md](docs/CONSTRUIR.md) tem a lista de verificação
completa e a resolução de problemas.

## Créditos e licença

- Projeto e arte: XhelbOS. Código sob GPL-3.0-or-later; ver [LICENSE](LICENSE).
- Fotografia do Castelo de Silves: fornecida pelo autor do projeto — ver
  [docs/CREDITOS.md](docs/CREDITOS.md) antes de redistribuir.
- Base: Debian GNU/Linux 13 (trixie), Cinnamon 6.4, Calamares 3.3.
