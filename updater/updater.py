import json, os, sys, urllib.request, zipfile, tempfile, shutil

LOCAL_VERSION = "unset"
LATEST_RELEASE_URL = "https://api.github.com/repos/createdbybenm/EQS-Copilot/releases/latest"

def get_latest_release():
    url = LATEST_RELEASE_URL
    with urllib.request.urlopen(url) as r:
        data = json.load(r)
    return data["tag_name"], data["zipball_url"]

def update_if_needed():
    latest_tag, zip_url = get_latest_release()
    if latest_tag != LOCAL_VERSION:
        print(f"Update available: {latest_tag}")
        do_update(zip_url)
        return True
    return False

def do_update(zip_url):
    tmpdir = tempfile.mkdtemp()
    zip_path = os.path.join(tmpdir, "update.zip")
    urllib.request.urlretrieve(zip_url, zip_path)

    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(tmpdir)

    # copy files
    extracted_folder = next(os.path.join(tmpdir, d) for d in os.listdir(tmpdir) if os.path.isdir(os.path.join(tmpdir, d)))
    root = os.path.dirname(os.path.abspath(__file__))
    for name in os.listdir(extracted_folder):
        s = os.path.join(extracted_folder, name)
        d = os.path.join(root, name)
        if os.path.isdir(s):
            if os.path.exists(d): shutil.rmtree(d)
            shutil.copytree(s, d)
        else:
            shutil.copy2(s, d)
    shutil.rmtree(tmpdir)
    os.execv(sys.executable, [sys.executable] + sys.argv)
