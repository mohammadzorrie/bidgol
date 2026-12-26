# For you only, do not send. Put inside the bidgol folder and run once.
import pathlib, urllib.request
LINKS = {
 "rabbit-bin": "https://makerworld.bblmw.com/makerworld/model/USdfd04c6c87408d/design/958e2142b558a574.png?x-oss-process=image/resize,w_800/format,webp",
 "note-dock": "https://makerworld.bblmw.com/makerworld/model/US352fcb1f9f0f91/design/c7f316e8a95fea55.jpg?x-oss-process=image/resize,w_800/format,webp",
 "snoop-incense": "https://makerworld.bblmw.com/makerworld/model/USd572db5c2eb69f/design/6f0e1e0770c4a907.png?x-oss-process=image/resize,w_800/format,webp",
 "samurai-warrior": "https://makerworld.bblmw.com/makerworld/model/USba6c49727fa5a6/design/d8e83e911d2d7bf8.png?x-oss-process=image/resize,w_800/format,webp",
 "hp-incense": "https://makerworld.bblmw.com/makerworld/model/USbaa2bcaad47dd8/design/833489c37e589673.jpeg?x-oss-process=image/resize,w_800/format,webp",
 "zen-boat": "https://makerworld.bblmw.com/makerworld/model/US4dca61a32acf66/design/2025-12-28_26d26906e41dc8.jpg?x-oss-process=image/resize,w_800/format,webp",
 "pinocchio-incense": "https://makerworld.bblmw.com/makerworld/model/US4cc426d5c00383/design/d3dac86321c4aa11.jpg?x-oss-process=image/resize,w_800/format,webp",
 "japanese-lamp": "https://makerworld.bblmw.com/makerworld/model/USa2e40840aafc84/design/a390ccbc7b80aa23.jpg?x-oss-process=image/resize,w_800/format,webp"
}
folder = pathlib.Path(__file__).resolve().parent / "images"
for name, url in LINKS.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            (folder / f"{name}.webp").write_bytes(r.read())
        print("saved", name)
    except Exception as e:
        print("FAILED", name, e)
