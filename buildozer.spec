[app]

title = Cave Adventures 
package.name = caveadventure
package.domain = org.example
source.dir = .
icon.filename = %(source.dir)s/assets/ico.png
source.exclude_dirs = formulas
source.include_exts = py,png,jpg,kv,atlas,wav,mp3,jpeg,TTF
version = 0.1.0
requirements = python3==3.13.13,hostpython3==3.13.13,kivy,python-bidi
orientation = portrait
fullscreen = 0

android.minapi = 21
android.release_artifact = apk
android.accept_sdk_license = True
p4a.branch = develop

[buildozer]

log_level = 2
warn_on_root = 1
