# Como juntar as partes da ISO

O GitHub Releases limita cada ficheiro a 2 GiB; por isso a ISO é publicada em
duas partes. Descarrega **todos** os ficheiros do release para a mesma pasta e,
num terminal:

```bash
cat XhelbOS-12.26-Desktop-amd64.iso.part-00 \
    XhelbOS-12.26-Desktop-amd64.iso.part-01 \
    > XhelbOS-12.26-Desktop-amd64.iso

sha256sum -c SHA256SUMS
```

O resultado tem de terminar com `OK` para a ISO e para as duas partes.

Depois grava a ISO para uma pen USB com o Ventoy, `dd` ou o gravador de imagens
que preferires. Não é preciso instalar nada para experimentar: arranca em modo
live.
