"""Install the two vendor models shared with the Leafony AP05."""

from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen


source = (
    "https://raw.githubusercontent.com/leafony/ap05-stm32n6/"
    "b706e6e1b03dedeb0b86fde2c53715f08a9c068d/"
    "kicad/leafony-stm32n6/lib/3dmodels"
)
checksums = {
    "CX90M-16P.step": "4026905b53a9bc0851186fd2c04b8ca2d3117621fa633ecd484f2df831aa10b7",
    "DMQ0006A.stp": "b3cdbdbf392f49faad3d6fed2423ddbe51d3cba647b87191da055b2cf5264727",
}
model_dir = Path(__file__).resolve().parents[1] / "kicad/lib/3dmodels"

with TemporaryDirectory(dir=model_dir) as staging:
    for name, digest in checksums.items():
        target = model_dir / name
        if target.is_file() and sha256(target.read_bytes()).hexdigest() == digest:
            continue
        with urlopen(f"{source}/{name}", timeout=60) as response:
            data = response.read()
        if sha256(data).hexdigest() != digest:
            raise SystemExit(f"Unexpected SHA-256 for {name}")
        staged = Path(staging) / name
        staged.write_bytes(data)
        staged.replace(target)
        print(f"Installed {name}")
