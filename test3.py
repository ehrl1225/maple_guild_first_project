from guild import Guild

a = Guild()
a.add(["루포네국밥", "대표이사", "?", "?", "?", "?"])
a.add_info(["미리", 6186, 1, "ehrl1225@daum.net", "happy0506!@#~", "arcane", "true", ["대표이사", "이사", "대래", "사원", "인턴"] ])

b = Guild()
b.add([1, 3, 4, 5, 6, 7])

a.update('a', b)
