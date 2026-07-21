d1={
    1:"12",
    12:"kkk",
    13:"kk",
    "a":12,
    (1,2):"tuple",   
    frozenset({1,2}):23
}
d1["kk"]="anitha"
print(type(d1))
print(d1[(1,2)])
print(d1.get(22,"not found"))
print(d1.items())
print(d1.keys())