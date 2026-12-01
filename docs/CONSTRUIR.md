# Construir e testar o XhelbOS

Guia operacional para gerar a ISO, testá-la e resolver os problemas mais comuns.

## 1. Preparar a máquina

Requisitos: Debian 13 (trixie) com root, 15 GB livres, Internet.

```bash
sudo apt update
sudo apt install live-build xorriso isolinux mtools git qemu-system-x86
```

`live-build` traz o `debootstrap`. Para testar em UEFI, instala também
`ovmf` (fornece o firmware `OVMF_CODE.fd`).

## 2. Construir

```bash
cd chelbOS
sudo ./scripts/build.sh
```

O script sincroniza a arte, corre `lb config` (que usa `auto/config`) e depois
`lb build`, guardando o log em `build.log`.

Resultado esperado:

```
XhelbOS-12.26-Desktop-amd64.iso
```

O live-build gera `XhelbOS-12.26-Desktop-amd64.hybrid.iso` (o `.hybrid` indica
imagem híbrida BIOS+UEFI); o script remove o sufixo e cria o `.sha256`.

Tempo típico: 20–40 minutos, dependendo da rede e do CPU. Tamanho esperado:
2,2–2,8 GB.

Para começar do zero:

```bash
sudo lb clean --purge
sudo ./scripts/build.sh
```

## 3. Testar em QEMU

```bash
make test-iso
```

UEFI (com OVMF):

```bash
cp /usr/share/OVMF/OVMF_VARS.fd /tmp/OVMF_VARS.fd
qemu-system-x86_64 -m 3072 -smp 2 \
  -drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE.fd \
  -drive if=pflash,format=raw,file=/tmp/OVMF_VARS.fd \
  -cdrom XhelbOS-12.26-Desktop-amd64.iso -boot d
```

Lista de verificação:

- [ ] Menu GRUB com tema, entradas em português e «Instalar o XhelbOS».
- [ ] Plymouth com o castelo durante o arranque.
- [ ] Login automático na sessão live (utilizador `xhelbos`).
- [ ] Barra em baixo: menu ao centro, janelas, relógio com data, ícones do sistema.
- [ ] Wallpaper, ícones Papirus, letra Inter, janela de boas-vindas.
- [ ] Rede (ethernet em QEMU; Wi-Fi em hardware real).
- [ ] Firefox e LibreOffice abrem em português.
- [ ] Calamares: instalar num disco virtual e reiniciar no sistema instalado.
- [ ] No sistema instalado: sem pacotes `live-*`, sem Calamares, login do novo utilizador.

## 4. Gravar para USB

```bash
lsblk                                   # identificar a pen (ex.: /dev/sdb)
sudo dd if=live-image-amd64.hybrid.iso of=/dev/sdb bs=4M status=progress oflag=sync
sync
```

`dd` apaga tudo na pen — confirma o dispositivo antes de correr.

## 5. Problemas comuns

### «You must be root to build»

O `live-build` precisa de root. Usa `sudo ./scripts/build.sh`, não
`sudo make build` duas vezes.

### Conflito `grub-pc` / `grub-efi-amd64`

Esses dois metapacotes conflituam no Debian. A imagem inclui apenas
`grub-pc-bin` e `grub-efi-amd64-bin`, e o módulo `bootloader` do Calamares corre
o `grub-install` diretamente. Não voltes a acrescentar `grub-pc` nem
`grub-efi-amd64` às listas.

### Wi-Fi não aparece / impressoras de rede não são detetadas

Com `--apt-recommends false`, o `NetworkManager` só *recomenda*
`wpasupplicant` e `wireless-regdb`; sem eles não há Wi-Fi. As listas já incluem
também `cups-browsed`, `ipp-usb` e `sane-airscan` para impressoras e
digitalizadores de rede.

Para confirmar no sistema instalado:

```bash
dpkg -l wpasupplicant wireless-regdb cups-browsed | grep '^ii'
rfkill list
nmcli radio wifi
systemctl status cups-browsed
```

Correção imediata (sem reinstalar):

```bash
sudo apt update
sudo apt install wpasupplicant wireless-regdb cups-browsed ipp-usb sane-airscan
sudo rfkill unblock wifi
sudo systemctl restart NetworkManager cups-browsed
```

### O build diz «completed successfully» mas não há ISO nova

Sinal de estado inconsistente: o `chroot` ficou só com o debootstrap (poucos
pacotes) e o live-build saltou a fase binária. Verifica:

```bash
grep -c '^Package:' chroot/var/lib/dpkg/status   # deve ser ~1800, não ~150
```

O `scripts/build.sh` já aborta se o chroot tiver menos de 1000 pacotes. Para
resolver, limpeza total e reconstrução:

```bash
sudo lb clean --purge
sudo ./scripts/build.sh
```

### A sessão live pede login e `xhelbos`/`live` não funciona

Falta o pacote **`user-setup`**: ele é apenas *Recommends* do `live-config` e o
projeto usa `--apt-recommends false`. Sem ele, o `live-config` não cria o
utilizador live, a autologin falha e **nenhuma** palavra-passe funciona.
Confirma dentro do chroot:

```bash
grep -q '^Package: user-setup$' chroot/var/lib/dpkg/status && echo ok || echo FALTA
```

Já está incluído em `config/package-lists/060-live-instalador.list.chroot`;
reconstrói a ISO depois de garantir que o ficheiro está presente.

### O build falha a instalar o GRUB no MBR

O `config/preseed/xhelbos.cfg` impede que os pós-instalação tentem escrever no
disco da máquina de construção. Se ainda assim falhar, confirma que o ficheiro
foi copiado para `config/preseed/` e volta a correr.

### Falta firmware ou pacotes non-free

`auto/config` já inclui `contrib` e `non-free-firmware` em
`--archive-areas`. Se o teu espelho não tiver esses componentes, troca
`ftp.pt.debian.org` por `deb.debian.org` em `auto/config`.

### Sem espaço

`lb clean --purge` apaga caches e árvores; depois repete. O build usa
`cache/` na raiz do projeto.

### O instalador falha a meio

O registo fica em `/var/log/calamares.log` (sessão live) e em
`~/.cache/calamares/`. Para testar o instalador sem reinstalar, corre
`sudo calamares -d` num terminal.

### Secure Boot

A ISO não é assinada. Desativa o Secure Boot na BIOS ou usa a entrada de
arranque do firmware para a pen. O sistema instalado arranca em modo legado ou
UEFI sem Secure Boot.

## 6. Regenerar a arte

Só é necessário ao alterar o logótipo, a fotografia ou o texto da marca:

```bash
sudo apt install librsvg2-bin python3-pil python3-numpy fonts-inter
python3 branding/photo.py        # fotografia → branding/ready
./scripts/render-assets.sh       # SVG → PNG + sincronização
```

A arte final está versionada em `branding/ready/` e `branding/png/`, para que a
construção da ISO não dependa destas ferramentas.

## 7. Fim da instalação

Ao concluir, o Calamares abre um aviso (`xhelbos-finish`) a pedir para remover o
disco/ISO e só depois reiniciar — na VirtualBox indica o menu
*Dispositivos → Unidades Ópticas*. O comando de reinício em
`finished.conf` é este helper, que tenta também ejetar o meio.

## 8. Slideshow do instalador

O slideshow usa uma **lista de imagens** em `branding.desc` (sem QML), para
funcionar em máquinas virtuais sem OpenGL. As imagens têm o texto das
funcionalidades já incluído; se alterares o texto, regenera-as com
`python3 branding/photo.py`.

## 9. Relatórios de erro

O `xhelbos-report` envia os registos para um endpoint de formulário ofuscado em
`config/includes.chroot/usr/bin/xhelbos-report` (não aparece na interface). A
primeira submissão gera um pedido de ativação no destino; é preciso confirmá-lo
uma vez. Para usar SMTP próprio, substitui a constante `_ENDPOINT` por um
endpoint teu.

O consentimento é pedido no primeiro login do sistema instalado
(`xhelbos-consent`); sem ele, nada é enviado. O envio automático corre no máximo
uma vez por arranque e só quando há erros.

## 10. Publicar

1. `make check` sem erros.
2. Build limpo (`lb clean --purge`) e arranque em BIOS e UEFI.
3. Confirmar que a ISO não contém `.scratch/`, chaves, históricos ou o
   `branding/source/` fora do sítio.
4. Publicar a ISO, o SHA256 e as notas de lançamento.
