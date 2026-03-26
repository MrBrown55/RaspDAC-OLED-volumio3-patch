# pydPiper Volumio 3 Patch

Get pydPiper v0.31-alpha working with **Volumio 3** and **Winstar WEH001602A** OLED display.

> **Note:** This is a Volumio **3** patch. For Volumio 2, see [Audiophonics' official repo](https://github.com/audiophonics/Pydpiper-Raspdac) which uses Docker.

## The Problem

Audiophonics' original solution uses Docker, which crashes on Volumio 3's newer kernel (6.6.62). Additionally, pydPiper's `socketIO-client` is incompatible with Volumio 3's socket.io implementation.

This patch solves both issues by:
- Running pydPiper directly (no Docker)
- Using REST API polling instead of socketIO

## Hardware

- Raspberry Pi 3
- Audiophonics RaspDAC enclosure
- Winstar WEH001602A 16×2 OLED (parallel/GPIO)
- Volumio 3 (Debian Buster, kernel 6.6.62+)

## GPIO Pin Mapping

| Function | GPIO (BCM) |
|----------|------------|
| RS       | 7          |
| E        | 8          |
| D4       | 25         |
| D5       | 24         |
| D6       | 23         |
| D7       | 27         |

## Installation

### 1. Install pydPiper
```bash
cd /home/volumio
git clone https://github.com/dhrone/pydPiper.git
cd pydPiper
```

### 2. Install dependencies
```bash
pip install requests
```

### 3. Copy patch files
```bash
cp musicdata_volumio3.py /home/volumio/pydPiper/sources/
cp pages_simple.py /home/volumio/pydPiper/
cp pydPiper.cfg.example /home/volumio/pydPiper/pydPiper.cfg
```

### 4. Register the new source

Add to `/home/volumio/pydPiper/sources/__init__.py`:
```python
try:
        import musicdata_volumio3
except ImportError:
        pass
```

Add `"musicdata_volumio3"` to the `__all__` list.

### 5. Patch pydPiper.py

Add after line 130 (after the `musicdata_volumio2` elif):
```python
                elif s == u"volumio3":
                    musicservice = sources.musicdata_volumio3.musicdata_volumio3(self.musicqueue, pydPiper_config.VOLUMIO_SERVER, pydPiper_config.VOLUMIO_PORT, exitapp )
```

Add after imports (line 8) for datetime timezone fix:
```python
def _normalize_for_compare(val):
    if isinstance(val, datetime.datetime):
        return val.replace(tzinfo=None)
    return val
```

Replace all `if self.musicdata_prev[item] != value:` with:
```python
if _normalize_for_compare(self.musicdata_prev[item]) != _normalize_for_compare(value):
```

### 6. Fix socketIO (optional)
```bash
sudo sed -i 's/except (TimeoutError, ConnectionError) as e:/except (TimeoutError, ConnectionError, StopIteration) as e:/' /usr/local/lib/python2.7/dist-packages/socketIO_client/__init__.py
```

### 7. Install systemd service
```bash
sudo cp pydpiper.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable pydpiper.service
sudo systemctl start pydpiper.service
```

## Testing
```bash
python /home/volumio/pydPiper/pydPiper.py --showupdates
```

## See Also

- [Original pydPiper](https://github.com/dhrone/pydPiper) by dhrone
- [Audiophonics Pydpiper-Raspdac](https://github.com/audiophonics/Pydpiper-Raspdac) (Volumio 2 / Docker)

## Credits

- Original pydPiper: [dhrone/pydPiper](https://github.com/dhrone/pydPiper)
- Volumio 3 patch: Jesper BP & Claude (Anthropic), 2026

## License

Same as pydPiper (MIT)
