player.onChat("Casa", function () {
    blocks.fill(
    AIR,
    pos(0, 0, 0),
    pos(6, 6, 6),
    FillOperation.Replace
    )
    blocks.fill(
    DIRT,
    pos(0, 2, 0),
    pos(4, 2, 4),
    FillOperation.Replace
    )
    blocks.fill(
    DIRT,
    pos(0, 0, 0),
    pos(4, 1, 0),
    FillOperation.Replace
    )
    blocks.fill(
    DIRT,
    pos(0, 0, 0),
    pos(0, 1, 4),
    FillOperation.Replace
    )
    blocks.fill(
    DIRT,
    pos(4, 0, 0),
    pos(4, 1, 4),
    FillOperation.Replace
    )
    blocks.fill(
    DIRT,
    pos(0, 0, 4),
    pos(4, 1, 4),
    FillOperation.Replace
    )
    blocks.place(OAK_DOOR, pos(2, 0, 0))
    blocks.place(GLASS, pos(2, 1, 4))
    blocks.place(GLASS, pos(0, 1, 2))
    blocks.place(GLASS, pos(4, 1, 2))
})
