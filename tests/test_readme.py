import re
from pathlib import Path

ROOT = Path(__file__).parent.parent


def test_readme_lists_exactly_the_patches_in_the_add_on():
    listed = re.findall(r"^\| `(patches/\S+\.patch)` \|", (ROOT / "README.md").read_text(), re.M)
    shipped = [
        str(patch.relative_to(ROOT))
        for tree in ("server", "frontend")
        for patch in sorted((ROOT / "patches" / tree).glob("*.patch"))
    ]
    assert listed == shipped
