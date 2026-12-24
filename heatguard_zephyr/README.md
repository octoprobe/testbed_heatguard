# devcontainer

```bash
sudo /opt/python/venv/bin/pip install 'pyelftools>=0.32'
west init -l heatguard_zephyr
west update --narrow --fetch-opt=--depth=1
west build -b rpi_pico heatguard_zephyr
```

`west update` only fetches the Zephyr modules listed under `name-allowlist` in `west.yml`.
