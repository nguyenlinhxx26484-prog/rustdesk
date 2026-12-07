import os
import sys

path = "libs/hbb_common/src/config.rs"
server = os.environ.get("RENDEZVOUS_SERVER", "").strip()
key = os.environ.get("RS_PUB_KEY", "").strip()

if not server or not key:
    sys.exit("ERROR: Thieu RENDEZVOUS_SERVER hoac RS_PUB_KEY. Kiem tra lai GitHub Secrets va 'secrets: inherit' trong flutter-nightly.yml")

if not os.path.exists(path):
    sys.exit(f"ERROR: Khong tim thay {path}. Kiem tra buoc checkout submodule hbb_common")

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

old_server = 'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];'
old_key = 'pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";'

if old_server not in content:
    sys.exit("ERROR: Khong tim thay dong RENDEZVOUS_SERVERS mac dinh trong config.rs")
if old_key not in content:
    sys.exit("ERROR: Khong tim thay dong RS_PUB_KEY mac dinh trong config.rs")

new_server = f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{server}"];'
new_key = f'pub const RS_PUB_KEY: &str = "{key}";'

content = content.replace(old_server, new_server, 1).replace(old_key, new_key, 1)

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("OK: Da nhung thanh cong RENDEZVOUS_SERVER va RS_PUB_KEY vao libs/hbb_common/src/config.rs")
