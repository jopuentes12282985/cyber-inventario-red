from main import *

assert analyze({"assets":[{"id":"a","ip":"192.0.2.1"},{"id":"b","ip":"192.0.2.1","owner":"IT"}]})=={"duplicates":["192.0.2.1"],"unowned":["a"]}
assert analyze({"assets":[]})=={"duplicates":[],"unowned":[]}
assert analyze({"assets":[{"id":"a","ip":"::1","owner":"IT"}]})["duplicates"]==[]

print("PASS: cyber-inventario-red")
