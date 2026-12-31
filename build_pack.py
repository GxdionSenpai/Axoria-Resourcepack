#!/usr/bin/env python3
"""Build Axoria resourcepack with vanilla fallbacks for CustomModelData."""
import hashlib
import json
from pathlib import Path
import zipfile
import struct
import zlib
from io import BytesIO
from collections import deque
from PIL import Image

items = [
    ("clock", "zeitstab", 1001),
    ("iron_pickaxe", "gluecks_spitzhacke", 1002),
    ("shears", "gaertnerschere", 1003),
    ("blaze_rod", "flammenstab", 1004),
    ("fishing_rod", "enterhaken", 1005),
    ("feather", "phoenix_feder", 1006),
    ("spyglass", "monster_lupe", 1007),
    ("stick", "blitzstab", 1008),
    ("snowball", "frostkugel", 1009),
    ("diamond_hoe", "eissense", 1010),
    ("stone_axe", "holzfaelleraxt", 1011),
    ("chest", "backpack", 1012),
    ("book", "skyblock_menu_book", 1016),
]
source = Path("source-pack.zip")
if not source.is_file():
    raise SystemExit("Upload source-pack.zip first")
out = Path("axoria-resourcepack.zip")
with zipfile.ZipFile(source) as source_zip:
    assert source_zip.testzip() is None
    assert "pack.mcmeta" in source_zip.namelist()
    files = {name: source_zip.read(name) for name in source_zip.namelist() if not name.endswith("/")}
from story_skins import add_story_skins
add_story_skins(files)

# Fixed Santa helmet skin supplied by the owner; never resolve a live player skin.
import base64
santa_skin = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAAUVBMVEUAAAAdHSEwMDA0JiFEMihXPzFoHChpSzuHGyqSGyudEymnESm7ysrACTDIPT/KiZbP29vjr6/j6uru0cbu49Dy9fX5tGP9347/h0z/6rD///9VbRjPAAAAAXRSTlMAQObYZgAAA3VJREFUWMPFV4t22yAMdetHkcErNlHa8v8fuisBMUnjzom3M53WgA0XXYEeaZosg7VkrR2YI8fI3DwqZCeLP8J6D4jHAYwxw4BH9DOE4+MASQMT3Xw6hScAVgoC8AQFShRoifMcQlye1kDOAKfwjA1EyHAC2E9hgO660k6TNHIZwGQYMEbf7NgZyk/gj9lEYgcAkWBg9UTDHwH8AvHeOXSYpc1vGHA2+ubud1lpoSWaheMSefGLkteOvlgwMjEuOmzq7035buV7w7zMwS0hvIbT6fQawuLCjNmQOOBKiznDtdJlOIkCjcP6k2fnQpjfQ3CO/QkIaNUpXLVgfr9G8E6fsotPHKAYGi8O6b3eBtggyfp91WTRj4s4r5Di+OuXNumNUOb6Psjd2rrhROS7rm2l/3n+EM9UIZtu1+XIiTBtC6Dv9dPLy8s2gKWu/3cASqHtepmoR+73UdAbDIDy0K0zgAouOi636IO/LLWHaATFqSVh1kVO3riKh+ACxKb1Vy5mzLgiqzdBSFBJu4jW4qZw2gkrMwDVFEa8FQ9WdW1aZVSBBCAqAJdGAExp2lQD2FEi0ZQmJ7LQCFeI7JUN0rwMYG81oKxuMaJEtjI722ATwDu1XbGhngZNlgGQCasGpBRsNktNQVxOnEYFtstW8qvFMoAcwX0AcX1EGhH0O5Xzx9dXl6WHdJ0CXOxaAXStzmpVLmvOr69ffe6/9W9vfZfuS9rnKmZ3bS+blM0SUvd5Pn8U0F5fK0Bhyt80aNuiQuKdfKDup03SrL67FxTuOvoDUtz5/wEcpvC0aArhHL19OWG0/hhubPiYXkhZBwH4sG32TsxxoNjOX2y7eycniTzXVPHiJgfPoJF4sPsC3o0HTXM3HuzmJ/HghqrGg8z0CqDtkh+k1HiAdrVYQrPwWZOvqUZb6/s1zihANUaO2YhCfxPgMIWq2EjFQlU3SMKTnEe0eZ+ZS1woOa7UDbkgkOrAWNqpgW45mrVusJLZb+qCH358aZ1AdlzrBikNRgHZ8/sh1wl2GrVuyPk8DXcDqNqj1g37ANb6oMQHPJy2OZ8rBbv58yNlXo0LpU5AItW6oQBY8xNAJaVOYC0cvMsFgQKYewBrHGhv4kIa54IglwdrMqnCw02AyXUCimJtc0GQy4NCmavwUOKAxAT8ryq0a91wwfy+4W9WYlgZ2FHv+wAAAABJRU5ErkJggg==", validate=True)
with Image.open(BytesIO(santa_skin)) as skin:
    assert skin.size == (64, 64), "Santa helmet skin"
    skin.verify()
files["assets/axoria/textures/entity/player/wide/santa_helmet.png"] = santa_skin
# Original Vengeance Jones skin supplied by the server owner (64x64 PNG).
import base64
files["assets/axoria/textures/entity/player/wide/jones.png"]=base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAA+VBMVEUAAAAmJibGnCDMoSHmyZ6tmV3Alx/SpiKsl1nJniHjw5LPoyLNoiHSpSLCmSDWqCParCS1kyupiSixjymtjCjEmyDNoSH6+voeZ5wkJCQmJibWqSMdY5ekhSeqlVY3TrIpKSlAPjuyn2anklROPDxMOjqeAABcR0eaAACVAABjPxRmQRSFhYWLAAA1S6x7e3tUQUFnTzMnJyeAgICUlJRkTDGFeVaxnWRcWVKvm2A8VsKRkZE5Li7HmDyAfHg7MDCPj4/ClDiNjY2KiopSPz/LvJHNvpSjj1JUMwvGlzo+PDk7OTZPU0xQVE2hoaFNUEq6urqKAABpUTRbUSQPAAAAAnRSTlMAy3ol1gAAAANeSURBVHja7ZZ7V9owFMAjNLM690DcfMxF22CL+AJUYhScb5TpfHz/D7N7bxJjiww57p959jttk1u4v9zAgV7mKBQLRTgKgYUNgFtcnBW8e51g/CUVhJwIXTzyFmzmAMHEawVwmQyISTYqrxe8LxTHUWAZZeUpWPmdrWDCVVIYp/HDi0r/WCh+Knw2iU5gvtapCUbAHWQcXmIefB8rTZdK5VLwhJky3MFjugwXEjIo5wulFCcYxHDYCr+yUtkKSiU8ceIEM0bA8hiBvYAAc+CcnQuCuVkbkKCMAgbMzy8sLIyNmXNhfp6xb15H1U+iYDEIFmcpAKa/Q/Y0CELIZ8jYGJ0A3ggdLCABJAF+7hFg6CcUDifw5ASc4zIZ4AZ/hCFLwDKQ+8lGsYVZpBQiqFRWWI5+QUJE8RIRe7GULxSkwN8W+C0E2eQcHKmupulqNeIAXBBhMB9fGAoxWIDvXa2uwhEJAQKTIkKCW558MbW1tVoNLghOjWB9Y2PdCkSI+byGrD1S8xVsAltbePUVJOtpfT0xAlwcJBkaDc4c8Nk1t7a3t5rLBtyvTOo7O2kiBRVPhDHnMYJjY3e34QXNphE0jQKWkyiotxIpaXFCcKXIgGNGsGm34JASt1BP91qJEOAKJREqrdHAccxsYQmB/TsUwJP6Hgg4zmVISB3HkMmVG5ljHzk42HdorblK9lqtNFEcAiUJ1e4cttvtH5Z2mzmOjo87nZOTTuf4+Ojo4OAIq+RJa6+eJjDB5QhdCYIKsELAxAsw7fQUUgEUYFq1ntbTamwMRHxGrFjOzvy3kCMvcARIBeowFQTsP5mOI1aJmWtNP1N1foHRxbkaVSCEjkcWaM6Vqrr/PKEHCg4PnxdI/MVYQbcr5UDB5SV7McoI8jt444LhXHWyIXvj5B+2URT1zJ+Ij/9BQfBnQaJi6qa0Ng+abL8A7//Jr695rxdFRtDrsZsbZmMviLUQlP/LG7gFBQizoOAJVaU411pwnn/U3Thub+9uslDsBN2uEN0uHKYCX8Kt4/6OhnzM8rgK3HjtuLunIR/3Cyyukkxf8PDQYEPwAltBX18wjM0cfX3BMPL9gusH2ocd6g/YI52rK+YZ2C+4fsD1B2wYrl+A0QqQM8vKcMFyDsimvgB5rtH+DULW8NXQbH7ZAAAAAElFTkSuQmCC",validate=True)
# Bundled standard NPC skins, supplied by the server owner. Preserve 64x64 RGBA pixels.
npc_skin_sources = {
    "bank": "iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAAgVBMVEUAAAC/qpW8pZa/o5wGBAYHBQcIBggIBwgJCAkJCBIKBwsKCQoMCQwOCw4ODA8PDQ8PDhAQDhARDxESERIdEyUeGConHS8vJTc+MEVFNU9NEhdRO1tZFhtfGRxmHB5tHyB4d3iNKA2cl5yjnaSnoKe3sLi/vb/oejLwoV3zwYj42Kfb8NUmAAAABHRSTlMADCIkITg9DwAAA3NJREFUWMPFV+t62yAM9Ta3NjglBC9z5jXtlrTO5f0fcEJIWBC7S5ofO1+aAEYHcTs+LQpCl6G4Fd0G0fHvnQTn/57B/VM43Udw/gyBxOl0PYFS3QTGVqWmo8biWim5eP5XQSPXoTgRLxqhB1AomvvGDwktIwF0Xufxa0lKAZTBqTv5aHUQ26kgQHAcj8dCJdl4/IzbdzofPQ6RYL3OU/DP0wxUzAAIIBgwZqAwZxkOX4csA/Wr+x72/8/pfEgyUNMZHLIMNt2PrluvYXz4hAz4WqvLjYTnaYMxRrdtq79++0L1BcC3Igz3c85M3xLf1QBBrC92fb/zDAHXEJQJwa7fbPrdbQTtFME1U6BByrL0XQn7vuv6PVWQwzhEaHFOEIQHdYkM8Mx67Pd9v99j0YYYO0tQezRNiWiaOkQN2+1gE7QeTNBmBE1dPSCquqHxXl6cHNuGKbQLRJtkUEFUDd8ewIXLZt3ra2vDEvqxndVuuQSC0JQQVBnCupvnZ8sEmIleGbNaudDkVjKDx0c/C86gJoL6JW6i8Wunl09PyyVzLgVB8/DQAAIBFBZ0ik04z1zWdrGApQxN1soplKUPpUWsqrBw4/7FCp4STipbxNq5sI0wBVr52uW7gGeJ1kAuIu4vU2NxDJLl4fcwDO9viPdBEhjjKVICzlSUWbQ9NpspqW/b4g6kegDo+xsJipSgx88N8SabwmcICv05gnDPsTjqQVgD0gMcwYp+xYQexINNelBstwUrgW8nPeBB2w9nk+kBNYsEgCHXA3G3uMfrtccCb6Go4rkraE1EGfWAe60+IJwjmA1APbiYQmHyflbKwKUejBOSC5eU8XKJY5PpQdzUsAs4jJHloAcT5wCPsKf0s4UyBbmc4N/3gAg+DxGsyTDEMZybEZEYAH8gRhmBuZqgyAjK2wlSPShvmoJON1ZrkPfoTYym9zm93WfiWRX8K0zj+2GsTxJwXZzgmnWBfQL7BjIEZA+St0nyko5gn8C+gQwB2YMJHYspkC6wT2DfQIaA7ME/ZKGa8wtuRfYgCkIiD5dMPn/yDWQIyB7MZ9CwLrBPYN9AhoDsQRQEm7uEinWBfQL7Bn7Nhi/hjbWwsLCoNepCTdsY63VJhoDswbgJozz4a8xHGf5oxJagyRAM3h+8v02r6CgqTBBMBxKQIZj9h/gvOiaBoxEFaB8AAAAASUVORK5CYII=",
    "daily": "UklGRsgDAABXRUJQVlA4WAoAAAAQAAAAPwAAPwAAQUxQSKUAAAABDzD/ERECbm3tkZrHnqGYiA6IV1uU8kUTe7cz0QmtqJS/BIUQzfaP9wIi+j8B1DXun6nrup6QnQXmLHlwXtg4a66OmDtrrs6GF0oodSjhB2r/H3OF//AlDVQi5ttFyUh2uzw4JTxUQirhY3UGNN/GTMxwTEay0/g4Bwnu6Z/GHgwdnRJK0IB9SUBd17WqHHuWLH1OldQ7r6CXY449S5Z6zCUH+C4AVlA4IPwCAADwEACdASpAAEAAPp0+mkgloyKhLhSeMLATiWxoMageglwgEUU978r/Gbq7KW+Q8xirv43eFTkVyPU1zIPQr5m/Ps88r06PSX9QDn3fZN/wX/UwTl+Q+gJUEPS93d5slrjPL94je+um+CMckOx2i9caP1z7zy0olZ/98oF4dmWy8+LjKkB8WiUE0B1ENDP1gAAA/vNOOrB9s0H0eWdHq2TMtqI6zNvF3+nmwEsKi+MMQRuobyql7zkyk/016et/SGMjfcCWQ4VpsMnpXN63rB2IIiUlMHIILmcqEjpA3Pat+BRUcnpCzd/o0L758gN/MhQIZl0OWPMrqB9VjKkq8Q0f0demzv4ngrCy8wwQDXNrFr28PQ81utF40Kq0kUiQPvyJTYvlQ7P0CtmgqcPn5AIxjDY8Pr2Y06pvDmrin6ChcDpDL/x1Caqx0oU2NcHS3kl9ipw3L03LC6QIw2Nz3otx0obm7Rd52kPuIu1XByzhTvCU8OVo3ghuHX7/KCx+febzJIDOYW5prStFNb7hfOT89Gtm7jjm79GJOj5QtLtw3O0nOm+dhrGVbzxSZ0/Aw/UnWPebSfrByhWwJoGmyq3FsVZX2ru+b4MenbIaAdupxEq1EEtKgLBTvtlzb1G7ZnaSX/H0EaDH3VfLKDFDyj6K9A+3wbX1T9ZAkFQwkqTN7+/pA4cBQe3x2gfGk7bt51dm93ndXCOCNr3bVymit7Z4znA15tdETvSMreEbabr9o9ZY1LtxUxC2p0nH/RJ//+Ueo4vNjmK4SkYG31LNYaypGPpBNAxCA4cZbAaeIY2j8c/eSiyvZ7bVP1CGaRqe8AehF020tTiqw1J3YDB2YiQvApYQk0Qr25DgrIkYIRVJWXAOY/1ykCkYwy29kgRoaqlMM6pPHC6h2xaqKcXc48ilPEmCmRGyyPyqCYPeAVzq6raaRtuiMg+pxLXgN7aIaav3bn0T9ZzvkQKnuzmPVVu6iOGTSBqk2FMXjJzCxl1T3VzqCs7o8aNaxIAAAA==",
    "ah": "UklGRmYFAABXRUJQVlA4WAoAAAAQAAAAPwAAPwAAQUxQSK0AAAABDzD/ERECbq3tzZO3c7ZcZ9fZbfzTRC4j6LABAzAECzhtQKzRBBxt8BX6XocNIvo/ASICHABlQZ6J3G2RXSdTvB2CZzwvyHNw5cu99lm08MaL8QZ3G4leJxEB6ZGIgFRJkUQEpEciAEigJ0CPRIQmo3UtONe3H0pkNdhXpW3fA3SV87ltPQDx3Vhr51YKVGYdAG+8wUNERJC4i3J2v+TvTtAmcBJ6ORP8E1znLABWUDggkgQAANAWAJ0BKkAAQAA+nUCZSKWjoiEwFAwAsBOJbAC7MxyCWUg1LBDgH7Zj9pvUB+wHqq+jz/I75V6AHltftv8I3lc5pX/M+2P+8Woa5cPanLkilmG/QvQA/oH+q+4D49M2j0x/3/cE/Wzqy/q17AH6og+2K3Dv8NgJ4pA5EfVyPpGLpoEW7qvs8a0CApH3e8zcCODCobJ311cQlJqAsCoJ8zKjZn0v33C+SjMTxIxWQyXeUniBG40iJS3GuMnFt7kAAPsDmElbe8LL7flzcwR0IOk8IMyKv8xV2pUmlRS2rqBmyRiN9aQbk11tGPUcOtltQNwlwbukva0WWbvoBvYnytrUXtTLyA7XiRH/BiSFsUThdQET19K7jPG80aOttN/glq6u8dWzfmmwU1ioznNYeg7wbza8A4MvxDPGienbty/lisZw7p5cvztPjGvJ8u1a9bs9WpKxCNLsB/UF5JGW2vzIJWAOnh9FhuQFJY+oyknTLg9alaoIyrsbmwyz00e4Gx21AIjy9/ITmaN8aqw9Z3JvjJziJMBpaN/kyuy2FqfrbtwyWll4l91nm4YHfItFBU+5quCSGRr/EPpHLsAKZrcDmsP7JlL3p3elUFbQ33oF6UMpqEHudOb40Oq2QtfkhS9Rqe1MBA4usA+xfL4V4Lbd9UfnJJNKFsrC0XVOZp+peIPswYKLkKKUK1zfH9jyMgkzqVHjGwx/SkmTCJ7/u7H6Q9j8zegw8/zUZLSEbcV2wH3CjX68L9gRGqbLRjZKsBTwv39/5mwhw5cUGumPghEGXf+D9huhTrrBt13Q2nN//J23gpwNZrM1tJEnNVy7WZmsgvQwXaTfzF1mhVBlT11XnHTW15RsU5UX9g1UlSWKFJgUxfj2qzRqnqQPCohIouOqeXr03dBzM1xJvSHqKeNzuPFZ+TyF2+S055vzLXlppyl4E/CQfj2u1ZSYxbS6CEkYxzXLgMJdUFEDevi2pVTlrNNvfnzmbmgnkm6rLeN53nbRdFExN4QOc+IDcGtczRshqBJ7I7OBfWy0wkVNPsA+xk024OkD3fXWMXp0djvHQ7fJHdB6RQcbq/UfZHe5QYhBipXWapeogeXXDcc7QyueUnFSKU7yjUy6Z9gBLoyHAb0pxKVw/SKb3e2IaO8na7k3PEvIB9/ysDNfKO3423XP9YOOZ8e3neC+8ByTzP/nbxCdO5o/Iev68d/ofDLfWkjKzvnOssLyfDOZenAEMQg89j/M2MDTQtaAz0jq9G3OfY7VDRsvJ3HGIqDhe3WSR2Txr45O54PbejBmefDPUtHRKFLlSRWWaaR86EQpI32AfnW3W1nienRtt0GoFfhChWDI6hv3MJHVNPHBvNL5GsT8Nl8SDBcX0J5fDo3NDZSYEOctr6eoQLWQWcQTAlc07SCsADhNBdAbN9/pZvVH8ywKz3dJ7niuMqzopnIj+TZUnwSpPPcXcqgWVzRBs2aLqiv3pr2VHHhW5kYXnACCa2uuK5iQkk818GlhZ0gUIBWtf3TbV4i0ZcMk10B4alLpExdBNc/f4dBzZzqQ7glo/AAAAA==",
    "evolution": "UklGRjADAABXRUJQVlA4WAoAAAAQAAAAPwAAPwAAQUxQSOMAAAABDzD/ERECjrVtqpMXd+aWuLtbGatoofZYjbtGNkGZReBuC0gH5d0BU6b7i5mLLyCi/xOACCTBlrTxfXzFByIiBb7HpFFy5Fqa2ME4lUFL81EuaXQdxTGaa3JJo4kdtNKitEKLx4eHson9H6MYCGM3im2PHu+rDqFwmIWMLggcuxSFE2rqIUv6MVt9EmohldAlC8FHQBcsAcduqBhLoqipOYG1JQRkK+6aE4QJF88A4fB0+QRAsVZaARhhKDZgxOJy2Soi4u5m3oyEYtJwXms2DJ1zeozHYzCoc48teMFXwl5hGwBWUDggJgIAANALAJ0BKkAAQAA+kT6aSCWjoqEx9xyQsBIJbGqgUUd6rzZldMi/D0ebbHnn9NJ3nH/ROnNY1oVeP58E/6uHV+CBZvG4DLBk1lGbQ9oPQq3PU6PTVt8ZdaIpRLuo+ZxuNZkYGFnXZgAA/vxO/ZoghY95zJSj/1D/5JfYDd+i7nYc//rJ+M5u+APicnYN05RcaJ3yzH5PMyZhrYUdFK76Nxu81uh3u971mEe4wJ/vJq1cPuDmQ8Sui+z0MNTyLbRCysh7rzOXr62GXYmonCzbWP+FMB1TZQAnA9eaLg3XzjHviN/kfbvXdKcqo3dQ/kN6jfFzqhGXrui7G7LoJ2w6Yz4ZasB7iPzfe+ol+JAW2vRU7HtAdBfogTVVxFEb7ZcQq/ikZ28ym8h610zPOj2Fi2dsREKMFz3nUw+NhM4TepcBAYp/8zpbi8dsZImLmeiBMdytpfBjc6saZX1wMrR/ipnPq/qNX2sT0UbGlHR712bkAvkHmCrRCemAnDfk6csqDhE/CHFaQyFEzHaP8ILL3Zb/llCuh08LRC12xfnrhNdUlfSCATs+fjL/aBYZfRxShkPrbH5dZIjj4LwpsKo6jmpCis0XB2HHN4DhZo7oWSYDCdaTH9Ew9v//Ci4KAuBuNCE0bCwS7H5I2HqwtXjEfJkIDqMifR+FqTXj1QcAa23Yc5D1u3p91bA+dcDKWp2f4xTKX9AMp8+fE2J7MKfwuUsj4OAAAAA=",
    "battlepass": "iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAAhFBMVEUAAAARERFQdu5ZWu9gkvxobO5og+5oiO5vktl+p/yNv/SeEBSpCzatERWwEj2+AAvHx8fKAw/Pz8/R0dHUTlfWIC7W1tbe3t7j4+PozHLqHCvr6+vw0+nyhCT19fX30ND6zs761/L829v95OT96en/ein/pj3/xD3/xkX/yfP/2fb/3GYbo4Q5AAAAAXRSTlMAQObYZgAAA2tJREFUWMPtlmFb4yAMgNmh9NDa3NxV12w4tztBu////y4hsNW2027ec58uT5WsJS8hhIBSSaDUFkttvC9Lrb1XPXFolULrVOBfQQ1EC6D0mgHlCMAQwLgggCFBa2sRy9IIAPrfjYl+gjol1hoDgHgK8KlYyx4g6hdP8lKeDzDsAaD3LckwiJM9iPZEOBtgxAPYrNl+vZlsCBx+jqB4wHGMi0HBREvBdM6MGDl6TXE24BSF3Njv1tgQBQF/IvBCCKBE1zRixZ9FaxpHBgxAYAANCj7s2fV98OSK6QKsEcD+8E81gF0ADQreBwle8EQwlgGI1palE3OfBg8S3cY5yy26DGg3Ati0PQAkB95JAxSzCABOYbLws1nbvr217WzmiYc8B0ltZUZDr+Q9tZoiSIB2LR6sWwJQHGlrxdQuXRhJCR9cfE8t/bH9epPXf7NmAoUisAfUqxmbAr2L3ASviwKKotD5e0VCQdA1FwZqutl67NWRYghgQzKtva9r3QXYYgrA++ddHHsioB4Cdr8J0J8CJflwCsixstdABIBrizx76zmIvo6RoE02n88ri9wPK11R6bN9wI1F4JS2NxFQhL3FfQABcIcPAHEL0RaIQsrRCO5YT7t0ToaVPJqeDmD5+Lhchof7HyT3D2GZAD70ALJZ0zihD1gsBLBYLJNR2JMLol9dzec430Z5jrLd9gGrJwGsVsvOqND14GNAzwOKvA8gU8ircJYHWqZwl3T2IAJ+bXdsvxsCBkE0tK4HD1ivTgaxv4zS8lbO70TXlKlUaaMY0zsPuCpTKhccMF5mJCuywa5e0C6gblqypHcemCPaSGpTjZb2oKdxhoD/cobwHrYYFw4vsT9ZD15Z1Gv6kZUR4SLAT0Xq4OPrQPGhO/gFHof9QeV68LXwXeRBZwpcD740hSkeDIM4JJ6qB5OXcbJ8+6aSy/hOn56xsQZwpcGufpYTdE7WFRxv5lRUbwHPAxQ9AN1a/jHg3RSoGE6fQr4n5HtD2r9pNx8z61gehpfveE/I94Y+YAwYEygnVD5g8oGTLgTpeqAOBSGVh14KU5OPuHzkpdxNmTwhBvmUzqd2Oo7T4TwV8LQSwGp1IeBve7DLgN1nBWFCEMeD+sEy3rIAyFNNyUQWPAhE+7gX+JkA4Kt+BQepEiDhhv3/ABVClec/C5WaAAAAAElFTkSuQmCC",
    "shop": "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"
}
for npc_name, encoded_skin in npc_skin_sources.items():
    with Image.open(BytesIO(base64.b64decode(encoded_skin))) as skin:
        assert skin.size == (64, 64), npc_name
        rgba = skin.convert("RGBA")
        rgba.info.clear()
        buf = BytesIO()
        rgba.save(buf, format="PNG", optimize=True)
        npc_model = "slim" if npc_name == "battlepass" else "wide"
        files[f"assets/axoria/textures/entity/player/{npc_model}/{npc_name}.png"] = buf.getvalue()

# Vanilla high furnace item rendering must never be overridden by a special
# item model. Schmiedekern now uses non-placeable MAGMA_CREAM instead.
files.pop("assets/minecraft/items/blast_furnace.json",None)
# The approved cyan/black scythe art is stored losslessly in this
# repository as base64, keeping the source PNG available to the builder.
# In-game the silhouette has strictly 0/255 alpha (no semi-transparent
# item pixels), and the exterior remains transparent.
import base64
def create_eissense_png():
    raw = base64.b64decode(Path("eissense.png.b64").read_text().strip())
    image = Image.open(BytesIO(raw)).convert("RGBA")
    if image.size != (32, 32):
        raise ValueError("Eissense texture must be exactly 32x32")
    alphas = {a for *_, a in image.getdata()}
    if not alphas.issubset({0, 255}):
        raise ValueError("Eissense must have full pixels with binary alpha")
    return raw

# Restore the special Holzfälleraxt as a pack-only texture; players without
# the pack get the ordinary stone axe via vanilla's default item model.
# Preserve any existing source-pack timber artwork rather than overwriting it.
timber_texture = "assets/axoria/textures/item/holzfaelleraxt.png"
timber_model = "assets/axoria/models/item/holzfaelleraxt.json"
if timber_texture not in files:
    from PIL import ImageDraw
    canvas = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    # Original-style wooden handle with an iron axe head. Every actual sprite
    # pixel is fully opaque, leaving only the empty background transparent.
    d.line([(7, 29), (11, 24), (15, 19), (19, 14), (23, 9)], fill="#181c29", width=6)
    d.line([(7, 29), (11, 24), (15, 19), (19, 14), (23, 9)], fill="#81522e", width=4)
    d.line([(7, 28), (12, 23), (16, 18), (20, 13)], fill="#bf8242", width=1)
    d.polygon([(14, 12), (19, 5), (24, 3), (28, 4), (31, 8), (27, 14),
               (22, 19), (17, 18)], fill="#1c2533")
    d.polygon([(17, 12), (21, 6), (25, 5), (29, 7), (27, 12),
               (22, 17), (18, 16)], fill="#607789")
    d.polygon([(19, 10), (23, 6), (28, 7), (26, 11), (22, 15)],
              fill="#98b5c3")
    d.line([(23, 6), (28, 7), (26, 11)], fill="#e0eff3", width=1)
    d.polygon([(17, 14), (20, 11), (23, 14), (20, 17)], fill="#2d394b")
    output = BytesIO()
    canvas.save(output, format="PNG", optimize=True)
    files[timber_texture] = output.getvalue()
if timber_model not in files:
    files[timber_model] = json.dumps({
        "parent": "minecraft:item/handheld",
        "textures": {"layer0": "axoria:item/holzfaelleraxt"}
    }, separators=(",", ":")).encode()

# Backpack sprite: transparent exterior (alpha 0), solid pixels only (alpha 255).
# Semitransparent pixels are never allowed, avoiding visible halos in Minecraft.
# Approved 128x128 Axoria backpack, losslessly embedded as a 33-color indexed sprite.
import zlib
_backpack_data = zlib.decompress(base64.b85decode("c-rln&5kQM6@YX5c2zpAireXN%CYMwkw6H<XvBh9AwXg=GjG5Gi3KafjtvM{^As#u^B_pP1<wJ+`LSKDO46yi-AJ>@xk}$k*>ygjWBd5nmDP%*U#-4@|Gw#^`(g#3UVZVaUjOtDz5D8~eZASN;L~@{+ZBBJ?<ui@PyhXw?Fv5q4>s!+eEKgByA^!;FTeg>|Mhq3{+B;I_P_q^U;5wt=)3*zfBbp>=bwGv|LvQf^#A(fFZzG~{pbCE{_$1+-+%t8U)|*{ce%@5?sAuJqkOj7%0#wsV_v;?lHE#;1a7>k-f|Hmd3(J@^8CE9b#0Bc)|eWuHqXzO>TN&6dNoxu_Ikagy|1)rPp7USIi60f(CSh}u6N{m9oPHh9(Z_+A{FR8dVY62HA1P!3!*0V+Ht)l^v8$CEDGrj_LE&oWfz3&9k0}Te0W&Yf|1^)>)M*6?T*bAeo6JZP_G-;TVg+WD_^hIPb^B6$akpLvEFPb^#V82cKUj1D9vYg!2>!!ho=rKS`K`+OJ+l<7r2qh3BOc&D9ynK4>S8<!e{&I%Y3|g!oR>TU*|v0cYdC@m-&r#FtaV_txJ_XT@c{c=qD80v@P<J;(S&YJgmS^Ywoh4|7*~O@yDWG<gZyK{SW-Mwa#%p;3xf$e?j#p@HO)ZZ`+hVv7h;5zHjGS_)pjQ`XV3eUGe`ye$J10@&4!j_jctZL!C8zOZ&<AdP9Y!{G4>=gWlM$#Lx0G34D?|Z71sTQ}9iE_G_Z|I={KVf3y8@T$Na9D&>3Hzh-_`k|?coMWVGXv+DxIz8*YMma;5G#(Wq7i}*aIvY5;$)~m#8_^cf2d3hmz{z-he6q=@;DT7}5I$uUU$14T=EawTZfX~Liz>;Q9u%;i6-v36wT#UUj2EBN`mfaC@rIUe0Q1K90z~`|CD?jsLRadIgY}f02@V~}Epd>uRe5t}1T*`;c>jT^0N%4Xr<SqN<3s-z$`>PL_g)HZj|D|pr-#K=$g6>0<%h#{*lc)#}LBGL-Tx35k{*TyR98E73XaGN+h5E}fuC`w9;ZbxQWnrxHaZ&OokPjN>;c>xARwd-q)5DBekbez)Ske-u6QoaWV#$Qh_RGMZmw!D(`=#!V-9GoZXp(cpRS$-E=Q})4>hR^hX<Fc`$X`9o-h33egB8dR_z9nGGoPo+c^f^Scf-Z9EyyPF_xXBcKV9Z~m=X|HTjKj~ukp*xvi%p>uN3<~^e8IcgOIa9aRXrJVdOV}$<uOrAow3dmc?SevBrV=eLnDWh$yE$&Sp?tfBaY@AODAmj(7K5p75a@R^tl%znG892m9ai0pRtc#V{{G`{9ZIKepL>^TB?L_OCDUJDS`$`#PSaxXKbge-Hi^`PRk$_u&`PpBBd4;bTK{n`eKAF|y4Nj>SF#$Np#j<`ekFfoV9Np4JKf6!-u|Gh4p=co_KHf)Rg_{kxs_f8YoE9c=9rJ~p8BS8P9&hZSgI|8CJ)$X2N-pH{IfBNwzmnkHW2-Nq-T7x+sC-xd$@X#7$CqyKYUP$9}>U?FsY-wqGbu<=0WdQ<<)Z85V8cB=v+k1?)xHIIMd@59{B$kP|(K*q;8xc1}Ufg)qIRK>gl!5vOM4e+LJy#4ExpI_&XVo>0NZ$O#G1JRj$@V<6<-jVWi?qhUwdzp^~EzbcAS_8kXodf%~^X)Iu{tJBOwBgTyrms!7ZU_61@4)Ba*YMn9H0&=@KJ1aue!6bL9Q5O_ZrJ}z`0Rfee+eJ+H=1qef2~!@r>`x~Mb7pTKAi|G<>M)CWjb0{DgM&Pi~NfCJnM<CBR`%Ecs_1htX;%c$hW4#^#@~oJY?A89wdWE3%g6)U7%$KyF+Ol|5&;o_$|f8<@{~R_aQK(|LEN~|M;vmo&Q;KFtX=`@jduYJ_NKJ<szTDW0-$f(w+`)=1b-q&woloP@ByEwvCgL=RaKs{?ps}bdnzSU!LDwk3Y@8hm`aHtp^2xKRf>Ig8z*vg>2&x$oJ&#*W$k$f)5+7L^;?$cL_$mBR)7H;Zq25zz0t^yz=6mmWN@xhZ4L<_#I$z9((`K&ivyshV=Fy_6Od;W?>SXODKWyzuzCc{fQ<yD+?-^uSwtv{`w}w6S14(ogWo|5MRyY!;ZnXTB-36m?N?Cr6^NPGu}xSAW~T0qbT*z1?&ARK2#f=Uk{oZE7Z2w7B`I-Hsp3FDs%xf;t-EHAls$$9TF&MKIVDYlOHJ`W#@Y|tr||KTSEZ&LVOtU!HH!lybA_?gWC^28$%iK$#?<J2~h_;@U0Ny7GDWd+tg_d&BE9PBmRl_C+26KADj;lRmP;68taUBeHH>A&u}4Q<D?cpGz6d(*aac$u4|uJP(^4O<ijBo?|9Dz{JLq91R32>&*3L6=11`;KnUJ)QB-MZWp67lc#U_4a)I72-6%oF2GsNHPX(Mn=b6|Aywwc+uHv)qs$+f^E3|wLJL<=Qzk8JrTdbPjbwt7RsT57?cY1Bd{%`q+*BS5sE>>uS&~#islA5RB4L+=S&Wr`TS1D+LDETY}=O`XI7)otxgNGpk3rNuST2)XqQ3E@QdHl(P_*UO&JbI^IB>?j={esO6WZAWlcwcZ6Bsw2|GcYluvE^JouD^WrPWBs!pk?yoj)9N%cWi$w9QgcW1Xcq*JBtq%nL4iOHu9wm171tf;P|(!pZPkJN*Vb!s;SZc^)3E3;Zs~Y9WDER#IL}946%Ov<4f5Q9|k}DQp32T50K2i+5cNr!h_CK3BQW=tHgffa|c;7;d4cL$PWAp?KiXLA51Si(Zg6q+c%8Dq&5yE;&(xJNBk-j65nw2>b#m`Lu%ZO__K}i2U5q1Jj;Q@5})5eLUdrhUwe+shubtB9rJks!~EA&4XJ4<{ua0S{y~1-&JPB@k2sh3#ur-R+f+@;zmbA$oc{qyhr_$2<Adn`5Xn5h<7nKae8+rkc=^Cl!uFFIx4D&jOI+_Ip8U7E(y*pz!TBKOPu{`K;wvT{I~*?I20Did73OagE${%F)f_8<i<p$J=is#W!UvhJkS|dmbRt~Xu$a*c#yA}ny`H2Hj{%v-KQ_Ab{08}`SjpAy=H3VLEoFjZk&o8Wu#S9<3!)Co6WE4)7=M9}KEa%~ifRnyWApeG?)(QnPHgZp+V7(MT8V*QDrgX1VVUKLN?}3|{EANDZu0Tqe-7X1$hVciDrbD7%Q0Wg;Dh}*&4*P>g{3t3pQbrFU2{x<$ssfyvZVf}MO*4PL=6wj?HoSx1g++<*6WLW2mESC>?=3rTS^*K=|vbWkaPKd+k~UYFQt+1uJFnKO=>^RS}*v04!>Z&o8%v!@2>G{J}(>l-;R=>`FuCZ-H_i{KmMZB6Fy6b|IBye9MaC^+ezwpgWq1_LmJVzNfJ9}{CWEm>q!;!-3&hZU-Qw8GiUsA24DK>b?8ydasB$^!U`PvpEq{g|7<_6f8>8xdo`}6A7jk)zaMjP^MoOe^AF<lpd8t+eUqtq9RJ}e-Tqjb!LnH0UVj2V3Xb-aPu;@thjv!xGT)8)7Ww6z`0uBS-vBnqH*|tw>@YOO<3Hlj|9IwMCVV%`eth>+Z1Lwtlf8?kMUYo~S`Mlz=9^WL3UG0CQGwbP#q+!qFriH~5>?7-DmwheNS_rcA<rt$eg}>xaMR|e$$ym6?+4K_{PQ4M_Tm<xO5B2J%uIe!lqF?U^h=(2e0FAK4DQnsUE#W=#~R8-@8ApCX3~z5K4qeChRFDM(6Z?L?`BuXGg-txlVZ17@&dLfQy~i$@x9~1j$ADL{lf*HloLt4TMqq1vRS>mFkj+7Is)-04RYEnyd(b~d@{4VAR@W#uZq=O?sAvA+~wOX{{ufZ(Bu"))
_backpack_palette = [_backpack_data[i:i+4] for i in range(0,132,4)]
_backpack_pixels = b"".join(_backpack_palette[index] for index in _backpack_data[132:])
backpack_image = Image.frombytes("RGBA", (128,128), _backpack_pixels)
_backpack_output = BytesIO()
backpack_image.save(_backpack_output,format="PNG",optimize=True)
backpack_png = _backpack_output.getvalue()
backpack_image = Image.open(BytesIO(backpack_png)).convert("RGBA")
backpack_alpha = {a for *_, a in backpack_image.getdata()}
if backpack_image.size != (128, 128) or not backpack_alpha.issubset({0, 255}) or backpack_alpha != {0, 255}:
    raise ValueError("Backpack must be a 128x128 sprite with transparent background and opaque item pixels")
files["assets/axoria/textures/item/backpack.png"] = backpack_png
files["assets/axoria/models/item/backpack.json"] = json.dumps({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "axoria:item/backpack"}
}, separators=(",", ":")).encode()

# Permanent Skyblock menu book (CustomModelData 1016).
# 64x64 opaque silhouette extracted from the approved Axoria artwork.
# Empty exterior pixels are alpha 0; no partial-alpha pixels are allowed.
skyblock_menu_png=base64.b64decode(Path("skyblock_menu_book.png.b64").read_text().strip())
skyblock_menu_image=Image.open(BytesIO(skyblock_menu_png)).convert("RGBA")
if skyblock_menu_image.size!=(64,64):
    raise ValueError("Skyblock menu book must be a 64x64 sprite")
skyblock_menu_alphas={alpha for *_,alpha in skyblock_menu_image.getdata()}
if skyblock_menu_alphas!={0,255}:
    raise ValueError("Skyblock menu book requires only 0 and 255 alpha")
files["assets/axoria/textures/item/skyblock_menu_book.png"]=skyblock_menu_png
files["assets/axoria/models/item/skyblock_menu_book.json"]=json.dumps({
    "parent":"minecraft:item/generated",
    "textures":{"layer0":"axoria:item/skyblock_menu_book"}
},separators=(",",":")).encode()

files["assets/axoria/textures/item/eissense.png"] = create_eissense_png()
files["assets/axoria/models/item/eissense.json"] = json.dumps({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": "axoria:item/eissense"}
}, separators=(",", ":")).encode()

# Three individually readable crate-key rarities. Every painted pixel is
# fully opaque (alpha 255); only the exterior silhouette is transparent.
# Never recolor or replace Minecraft's normal trial_key outside CustomModelData.
from axoria_key_art import render_key
def create_axoria_key_png(tier):
    return render_key(tier)

for rarity in ("normal","epic","legendary","mythical"):
    texture_name="axoria_key_"+rarity
    files["assets/axoria/textures/item/"+texture_name+".png"]=create_axoria_key_png(rarity)
    files["assets/axoria/models/item/"+texture_name+".json"]=json.dumps({
        "parent":"minecraft:item/generated",
        "textures":{"layer0":"axoria:item/"+texture_name}
    },separators=(",",":")).encode()

# Ten handcrafted solid-pixel 64x64 Axoria item sprites.
from new_custom_item_art import render_items, NAMES as NEW_NAMES, BASE as NEW_BASE
render_items(files)
items.extend((base,name,1101+i) for i,(base,name) in enumerate(zip(NEW_BASE,NEW_NAMES)))
# Bright bow model for charged starshot after five hits.
items.append(("bow","sternenbogen_charged",1111))
# Recolour authentic vanilla 1.21.11 weapon sprites; preserve all silhouettes.
import base64
from PIL import ImageDraw
weapon_sources={"diamond_spear":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAMFBMVEUAAAAIJSAoHguJZyceincz68vy//2k/fArx6y6XzRoTh6jSyJBGAVnKQtJNhUOPzZI1cKBAAAAAXRSTlMAQObYZgAAAEdJREFUeNqFyzkSwCAMA0CZ4CMX/v9vM6mwaFC30giUzGS6SaW6qUyGazEy/r3Xh1pUY3j0WoyrCflogAh5Zu939fmwbzZWf1aQAisoA8WXAAAAAElFTkSuQmCC","crossbow_standby":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAKlBMVEUAAABNLhFtQhgqGgmQWB87JA21cy9IKxCXl5dtbW2WlpY2IAtEREQfEgbgySe3AAAAAXRSTlMAQObYZgAAAGhJREFUeNoFwYEBgjAQBLDct6hAb/91TQBAACDJmgC/W/aemQT8OJ/rupYD3PK5igNw9pXUDZB9JZMHwHybyZMCspfmyaRA9uLJZFKQ4dZM5gVrO2gmU2RyQN/JW6wF0DdTANBpAYDWHyfQAnPEy7OdAAAAAElFTkSuQmCC","crossbow_pulling_0":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAKlBMVEUAAABNLhFtQhgqGgk2IAuQWB87JA21cy9IKxCXl5dERESWlpZtbW0fEgZmTV4YAAAAAXRSTlMAQObYZgAAAGlJREFUeNoFwYEBwyAMAzA5FLoC+f/dSQAgAJBkVIDvypxVlYCP/a61hg1ceVfDBuy5kuYCMldS6QtQv06lcgCZQ6dy0kDmoHNupUEK96RSDxiTS6dSjVT2hn4qT2MMgH5SDQC6ugGAbn8/aQKQl1W/vgAAAABJRU5ErkJggg==","crossbow_pulling_1":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAKlBMVEUAAABNLhFtQhgqGgk2IAuQWB87JA21cy9IKxCXl5dERESWlpZtbW0fEgZmTV4YAAAAAXRSTlMAQObYZgAAAGpJREFUeNoFwYEBwyAMAzA5FLoC+f/dSQAgAJBkVIDvypxVlYCP/a61hg1ceVfDBuy5ksYFMldSaRdQv06l0gfIHDqVygEyB53KSYMUdM6tB4yJe04q1Uhl74t+Kk9jDIB+Ug0AuroBgG5/RVUCpiXCW8kAAAAASUVORK5CYII=","crossbow_pulling_2":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAKlBMVEUAAABNLhFtQhgqGgmQWB87JA21cy9IKxCXl5c2IAtERESWlpZtbW0fEgYfy/EgAAAAAXRSTlMAQObYZgAAAGdJREFUeNpVylECgzAIA9AEipu0uf91py1ODV95BM/wVUi3ku8AWzMzcnUgt4hw5BoMcAsBuADZgtR8zfDsRv3BPqJNGTVwlNxQ0hcYULIW3nBJ1xwwcxzpx+2nuKOinSY8I5PwFuEHQpUCyPXLZ+cAAAAASUVORK5CYII=","crossbow_arrow":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAOVBMVEUAAABNLhFtbW0qGgmWlpaQWB9EREQ7JA3///+1cy9IKxDY2NhFMg02IAttTxiJZydUPRJtQhgfEgbSCYY+AAAAAXRSTlMAQObYZgAAAHBJREFUeNpVzFkSBCEIA9AgLj1Lq+T+hx1H6S38wKsUuEceh4jakm0LkJTMTBw+Mb9KKYq8yiG2KhzLAci19SnB3yXprRtPsDddghcUtCkXuMQFBkypfTU0weUbOQuScxiJY/a/qMLDXYy4h0biKcQPUpcEyZ8ZLIwAAAAASUVORK5CYII=","crossbow_firework":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAASFBMVEUAAAAfEgZtQhhtbW2WlpYiJTAvNk0XGiTWKiq5KSmEGxuZKSlcgYmyzNFtFxf09PS1cy9IKxA7JA02IAtERESQWB8qGglNLhFECIfZAAAAAXRSTlMAQObYZgAAAIBJREFUeNpVylsWgyAMRdGbKDWIaItA5j/TQqQPT76y14WIDxgpWl7WzR7Vyl3CvkWBlsLM2mFfg5fjmVKqyLBCPKIQWgOweXHaZYKlZXUPx/QFfpGaDNBSQWzyA5OF5wsY6LK45VrUgo/MZAPNeWrN7c4utWJEpzLhP2Ii3IXwBnOeBWQmvYbvAAAAAElFTkSuQmCC"}
for source_name,encoded in weapon_sources.items():
    spear=source_name=="diamond_spear"
    name="seelenspeer" if spear else "donnerarmbrust"+source_name.removeprefix("crossbow").replace("_standby","")
    original=Image.open(BytesIO(base64.b64decode(encoded))).convert("RGBA")
    def recolour(px):
        r,g,b,a=px
        if not a:return (0,0,0,0)
        light=(.2126*r+.7152*g+.0722*b)/255
        if spear:
            palette=((30,13,55),(89,35,139),(170,86,224),(245,210,255)) if g>r*1.15 or b>r*1.15 else ((9,7,15),(24,19,35),(49,39,66),(79,65,99))
        else:
            palette=((8,12,24),(25,40,64),(59,91,125),(140,191,217)) if r>g*1.15 and r>b*1.2 else ((12,38,59),(25,103,139),(72,195,225),(222,253,255))
            if source_name=="crossbow_firework" and r>g*1.7: return (r,g,b,255)
        pos=min(2.999,light*3);i=int(pos);t=pos-i
        return tuple(round(palette[i][k]*(1-t)+palette[i+1][k]*t) for k in range(3))+(255,)
    original.putdata([recolour(px) for px in original.getdata()])
    im=original.resize((128,128),Image.Resampling.NEAREST)
    if not spear:
        # Preserve the outline, string and bolt; add a central faceted crystal
        # only on the solid stock, with a dark socket and sharp cyan highlights.
        mask=im.getchannel("A")
        detail=Image.new("RGBA",(128,128),(0,0,0,0))
        d=ImageDraw.Draw(detail)
        d.polygon([(64,53),(75,64),(64,75),(53,64)],fill=(13,36,59,255))
        d.polygon([(64,56),(72,64),(64,72),(56,64)],fill=(67,208,239,255))
        d.polygon([(64,56),(64,64),(56,64)],fill=(218,255,255,255))
        d.polygon([(64,64),(72,64),(64,72)],fill=(27,117,177,255))
        from PIL import ImageChops
        detail.putalpha(ImageChops.multiply(detail.getchannel("A"),mask))
        im=Image.alpha_composite(im,detail)
    weapon_png=BytesIO();im.save(weapon_png,format="PNG")
    files["assets/axoria/textures/item/"+name+".png"]=weapon_png.getvalue()
    files["assets/axoria/models/item/"+name+".json"]=json.dumps({
        "parent":"minecraft:item/handheld" if spear else "minecraft:item/crossbow",
        "textures":{"layer0":"axoria:item/"+name}
    },separators=(",",":")).encode()
items.extend((("diamond_spear","seelenspeer",1112),("crossbow","donnerarmbrust",1113)))

items.extend(("carrot_on_a_stick","raketenwerfer_reload_"+str(i),1211+i) for i in range(3))

# Original vanilla 1.21.4 sprites with small opaque Guardian ornaments.
# Embed the small source PNGs so builds are deterministic and offline.
guardian_vanilla={"diamond_sword":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAMAAAAoLQ9TAAAAJFBMVEUAAAAOPzYIJSAz68uk/fArx6weincVY1VoTh5JNhUoHguJZycazUdMAAAAAXRSTlMAQObYZgAAAExJREFUGNN1jsENwDAMAgGndpLuv29/jZFa/+4QwkA/ks5jyPky8cHxwyQAxslZNAaYiux9Zlb4A0XjNcVu1r0hvYacGwB0Rq0OSC4ehwkBE0lygnsAAAAASUVORK5CYII=","bow":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAAaklEQVR42mNgoCfwNBP9j4xJ1tSZrv4/w08OjEFsDTnu/wQ1wjTBNCBjvJqzs7PBGrFpcHFxIax52rRpYBpdnnaaYQaAnE22ZlwhS1Azsu3oBhClGZcL6KMZm/NJ0oxuAMmaCcUA0YBczQDVGni1vuKfywAAAABJRU5ErkJggg==","bow_pulling_0":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQBAMAAADt3eJSAAAAIVBMVEUAAAD////Y2NixsbGWlpZra2uJZydoTh5ERERJNhUoHgt9szO9AAAAAXRSTlMAQObYZgAAAF5JREFUeNolyaEOwjAAANFHMG2/go8iwc4QSD0hQVUiUSOdqqrYV25Z1V3unADOF8T6o1PndyZN9ZHXhn7bUbDcCYjXbsgrTQrmpgf4N+lpFAUx84X4EQwJhWMN0oANNRsW0569NXMAAAAASUVORK5CYII=","bow_pulling_1":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQBAMAAADt3eJSAAAAIVBMVEUAAAD////Y2NixsbGWlpZra2uJZydoTh5ERERJNhUoHgt9szO9AAAAAXRSTlMAQObYZgAAAF5JREFUeNpFiiESgCAUBTcKybN4FmesFGWGbjERjSYdTKQfOKXAD76yOzuPfyNAumCqSD6AdclvJQOylEIE3hWamFlgAMxuXZc7I/3yZKyLWhBQacEEOGlyKGtRQlZ8XgEYhJSXcScAAAAASUVORK5CYII=","bow_pulling_2":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAAkklEQVR42mNgGFTgPxCgi3maif7HhTEM2Lhx4/8bN278R9bYma7+P8NPDkzDMIyvIceNaQhIECSZnZ0NVgji48JYvQGyFdkQXN51cXH5j1UzSNO0adPghpBsAMjZMJtxGYJTM7aAwWYIXtuxBQ66ISS5AJshZBmAL0yINgCrzfjCAKQBGePNB8guIEoDLj+SqgcAmHKbjbKf/yEAAAAASUVORK5CYII=","trident":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAAbUlEQVQ4y2NgoAeYNm3afxCgSPONGzfABoBoog3DpRkkTrQBZGsGgezs7P96cQH/0TUT7Q2Q5oi5fWBD0DWDDCfKAIfKTDBGdglRmsXcLcEaQTQIgzTBMNE2gzSSHO8wf480zWQHGCy6yNYMBACktqum4kbbjgAAAABJRU5ErkJggg=="}
# Sternenbogen: original bow silhouette and draw stages, with gold star arrowhead.
def star_bow_sprite(source,charged):
    im=Image.open(BytesIO(base64.b64decode(guardian_vanilla[source]))).convert("RGBA")
    colors=[]
    for r,g,b,a in im.getdata():
        if not a:
            colors.append((0,0,0,0));continue
        v=(r+g+b)/765
        if max(r,g,b)-min(r,g,b)<22:
            c=(round(145+100*v),round(108+132*v),round(45+155*v))
        else:
            c=(round(25+65*v),round(24+100*v),round(85+145*v))
        colors.append(c+(255,))
    im.putdata(colors)
    im=im.resize((32,32),Image.Resampling.NEAREST)
    from PIL import ImageDraw
    d=ImageDraw.Draw(im)
    gold=(255,205,67,255) if not charged else (255,239,150,255)
    outline=(117,68,24,255)
    def star(x,y):
        d.polygon([(x,y-3),(x+1,y-1),(x+3,y),(x+1,y+1),(x,y+3),
                   (x-1,y+1),(x-3,y),(x-1,y-1)],fill=outline)
        d.line((x-2,y,x+2,y),fill=gold)
        d.line((x,y-2,x,y+2),fill=gold)
        d.point((x,y),fill=(255,255,225,255))
    if source.startswith("bow_pulling"):
        # Vanilla loaded arrow points to the upper-left of the bow sprite.
        # Locate its grey/white tip along the upper-left diagonal.
        original=Image.open(BytesIO(base64.b64decode(guardian_vanilla[source]))).convert("RGBA")
        candidates=[(x,y) for y in range(16) for x in range(16)
                    if original.getpixel((x,y))[3] and max(original.getpixel((x,y))[:3])-min(original.getpixel((x,y))[:3])<22
                    and min(original.getpixel((x,y))[:3])>90 and abs(x-y)<=2]
        if candidates:
            x,y=min(candidates,key=lambda p:p[0]+p[1])
            star(max(3,min(28,x*2+1)),max(3,min(28,y*2+1)))
        else:
            star(5,5)
    else:
        # Small gold star on the bow grip, not a floating arrow.
        points=[(x,y) for y in range(9,23) for x in range(9,23) if im.getpixel((x,y))[3]]
        if points:
            x,y=max(points,key=lambda p:p[0]-p[1])
            star(x,y)
    im=im.resize((128,128),Image.Resampling.NEAREST)
    assert {a for *_,a in im.getdata()}=={0,255}
    out=BytesIO();im.save(out,format="PNG",optimize=True)
    return out.getvalue()

for bow_name in ("sternenbogen","sternenbogen_charged"):
    for suffix,source in [("","bow")]+[("_pulling_"+str(i),"bow_pulling_"+str(i)) for i in range(3)]:
        name=bow_name+suffix
        files["assets/axoria/textures/item/"+name+".png"]=star_bow_sprite(source,bow_name.endswith("_charged"))
        files["assets/axoria/models/item/"+name+".json"]=json.dumps({
            "parent":"minecraft:item/generated",
            "textures":{"layer0":"axoria:item/"+name}
        },separators=(",",":")).encode()

def guardian_weapon_sprite(source,elder=False):
    sprite=Image.open(BytesIO(base64.b64decode(guardian_vanilla[source]))).convert("RGBA")
    palette=((37,40,42),(77,80,79),(128,129,122),(179,178,165),(222,219,203)) if elder else (
        (21,48,49),(43,92,94),(74,143,138),(126,190,177),(207,237,218))
    colors=[]
    for r,g,b,a in sprite.getdata():
        if not a:
            colors.append((0,0,0,0))
            continue
        # Preserve the original pixel silhouette and tonal contrast.
        v=(0.2126*r+0.7152*g+0.0722*b)/255*4
        i=min(3,int(v)); t=v-i
        colors.append(tuple(round(palette[i][k]*(1-t)+palette[i+1][k]*t) for k in range(3))+(255,))
    sprite.putdata(colors)
    # Work on a 32px pixel grid: small solid coral spurs and crystal
    # inlays, rather than oversized ornaments or translucent glows.
    sprite=sprite.resize((32,32),Image.Resampling.NEAREST)
    original=sprite.copy()
    coral=(220,126,64,255) if not elder else (173,143,107,255)
    edge=(24,69,64,255) if not elder else (54,56,55,255)
    crystal=(173,235,208,255) if not elder else (208,205,188,255)
    def opaque(x,y):
        return 0<=x<32 and 0<=y<32 and original.getpixel((x,y))[3]==255
    def spur(x,y,dx,dy):
        # A two-pixel connected fin with a dark root and bright tip.
        if not opaque(x,y):return
        for step,color in ((1,edge),(2,coral)):
            xx,yy=x+dx*step,y+dy*step
            if not (0<=xx<32 and 0<=yy<32) or opaque(xx,yy):break
            sprite.putpixel((xx,yy),color)
    if source=="diamond_sword":
        # Pair of Guardian-like spines along the blade, crystal at guard.
        for y in (8,14):
            xs=[x for x in range(8,30) if opaque(x,y)]
            if xs:
                spur(min(xs),y,-1,0)
                spur(max(xs),y,1,0)
        for x,y in ((10,21),(11,20),(12,19)):
            if opaque(x,y):sprite.putpixel((x,y),crystal)
    elif source.startswith("bow"):
        # Coral fin tips on the outer limbs, never on the string or arrow.
        for y in (5,10,21,26):
            xs=[x for x in range(32) if opaque(x,y)]
            if not xs:continue
            # Bow limb is the thickest local run; avoid one-pixel string.
            runs=[]
            for x in xs:
                if runs and x==runs[-1][-1]+1:runs[-1].append(x)
                else:runs.append([x])
            limb=max(runs,key=len)
            if len(limb)>=3:
                x=limb[0] if y<16 else limb[-1]
                spur(x,y,-1 if y<16 else 1,0)
                sprite.putpixel((x,y),crystal)
    else:
        # Dark prismarine prong shoulders and a pair of shaft fins.
        for y in (8,12,18):
            xs=[x for x in range(32) if opaque(x,y)]
            if xs:
                spur(min(xs),y,-1,0)
                spur(max(xs),y,1,0)
        for y in (19,23):
            xs=[x for x in range(32) if opaque(x,y)]
            if xs:sprite.putpixel((xs[len(xs)//2],y),crystal)
    # Larger readable motifs, still on the same opaque 32px grid.
    from PIL import ImageDraw
    draw=ImageDraw.Draw(sprite)
    if source=="trident":
        # Restore original eye height and move it two grid pixels left.
        y=13
        xs=[x for x in range(32) if opaque(x,y)]
        if xs:
            x=xs[len(xs)//2]-2
            draw.polygon([(x-5,y),(x-3,y-3),(x+3,y-3),(x+5,y),
                          (x+3,y+3),(x-3,y+3)],fill=(61,58,48,255))
            draw.polygon([(x-4,y),(x-2,y-2),(x+2,y-2),(x+4,y),
                          (x+2,y+2),(x-2,y+2)],fill=(186,183,150,255))
            draw.line((x-2,y-2,x+2,y-2),fill=(229,222,184,255))
            draw.rectangle((x-1,y-1,x+1,y+1),fill=(154,95,63,255))
            draw.line((x,y-1,x,y+1),fill=(67,38,34,255))
            draw.point((x-1,y-1),fill=(245,230,196,255))
    elif source=="diamond_sword":
        # A curling crest of sea foam at the blade/guard transition.
        y=17
        xs=[x for x in range(32) if opaque(x,y)]
        if xs:
            x=xs[len(xs)//2]
            draw.polygon([(x-5,y+2),(x-5,y-1),(x-3,y-4),(x,y-5),
                          (x+2,y-3),(x+1,y-1),(x-1,y-1),(x,y+1),
                          (x+3,y+1),(x+3,y+3),(x-2,y+4)],fill=(25,79,87,255))
            draw.line([(x-4,y+1),(x-4,y-1),(x-2,y-3),(x,y-3),
                       (x-1,y-1),(x-2,y),(x,y+2),(x+2,y+2)],fill=(85,190,187,255),width=2)
            draw.line([(x-3,y-2),(x-2,y-3),(x,y-3)],fill=(213,249,233,255))
    sprite=sprite.resize((128,128),Image.Resampling.NEAREST)
    assert {a for *_,a in sprite.getdata()}=={0,255}
    output=BytesIO()
    sprite.save(output,format="PNG",optimize=True)
    return output.getvalue()

for item_name,vanilla_item,model_id in (
    ("s1_gezeitenklinge","diamond_sword",1201),
    ("s1_tiefenjaegerbogen","bow",1202),
    ("s1_elderdreizack","trident",1203)):
    variants=[(item_name,vanilla_item)]
    if vanilla_item=="bow":
        variants.extend((item_name+"_pulling_"+str(i),"bow_pulling_"+str(i)) for i in range(3))
    for name,source in variants:
        files["assets/axoria/textures/item/"+name+".png"]=guardian_weapon_sprite(source,vanilla_item=="trident")
        files["assets/axoria/models/item/"+name+".json"]=json.dumps({
            "parent":"minecraft:item/handheld" if vanilla_item=="diamond_sword" else "minecraft:item/generated",
            "textures":{"layer0":"axoria:item/"+name}
        },separators=(",",":")).encode()
    files["assets/axoria/items/"+item_name+".json"]=json.dumps({
        "model":{"type":"minecraft:model","model":"axoria:item/"+item_name}
    },separators=(",",":")).encode()
    items.append((vanilla_item,item_name,model_id))

# These exact IDs match AxoriaCrates.keyTextureId(). Unmarked vanilla
# TRIAL_KEYs, and all players who decline the entire pack, stay vanilla.
trial_key_fallback={"type":"minecraft:model","model":"minecraft:item/trial_key"}
trial_key_entries=[]
for numeric,rarity in ((1013,"normal"),(1014,"epic"),(1015,"legendary"),(1016,"mythical")):
    trial_key_entries.extend([
        {"threshold":numeric,"model":{"type":"minecraft:model",
            "model":"axoria:item/axoria_key_"+rarity}},
        {"threshold":numeric+0.5,"model":trial_key_fallback}
    ])
files["assets/minecraft/items/trial_key.json"]=json.dumps({
    "model":{"type":"minecraft:range_dispatch",
             "property":"minecraft:custom_model_data",
             "index":0,
             "fallback":trial_key_fallback,
             "entries":trial_key_entries}
},separators=(",",":")).encode()

# Explicit vanilla fallbacks avoid missing-model squares on modern Minecraft
# when clock or lightning_rod is not a normal standalone model asset.
for plain, texture in (("clock", "clock_00"),):
    files["assets/axoria/models/item/vanilla_" + plain + ".json"] = json.dumps({
        "parent": "minecraft:item/generated",
        "textures": {"layer0": "minecraft:item/" + texture}
    }, separators=(",", ":")).encode()

# One dispatch per vanilla item: preserve all pre-existing magic item models
# even if several Axoria items share the same base (e.g. both custom shears).
grouped={}
for base,custom,value in items:
    grouped.setdefault(base,[]).append((custom,value))
for base, models in grouped.items():
    vanilla = ("axoria:item/vanilla_clock" if base=="clock" else "minecraft:item/"+base)
    vanilla_model={"type":"minecraft:model","model":vanilla}
    if base=="bow":
        vanilla_model={"type":"minecraft:condition","property":"minecraft:using_item",
            "on_false":{"type":"minecraft:model","model":"minecraft:item/bow"},
            "on_true":{"type":"minecraft:range_dispatch","property":"minecraft:use_duration","scale":0.05,
                "fallback":{"type":"minecraft:model","model":"minecraft:item/bow_pulling_0"},
                "entries":[{"threshold":0.65,"model":{"type":"minecraft:model","model":"minecraft:item/bow_pulling_1"}},
                           {"threshold":0.9,"model":{"type":"minecraft:model","model":"minecraft:item/bow_pulling_2"}}]}}
    if base=="crossbow":
        def crossbow_state(prefix):
            def model(suffix):
                return {"type":"minecraft:model","model":prefix+suffix}
            return {"type":"minecraft:select","property":"minecraft:charge_type",
                "cases":[{"when":"arrow","model":model("_arrow")},{"when":"rocket","model":model("_firework")}],
                "fallback":{"type":"minecraft:condition","property":"minecraft:using_item",
                    "on_false":model(""),
                    "on_true":{"type":"minecraft:range_dispatch","property":"minecraft:crossbow/pull",
                        "fallback":model("_pulling_0"),"entries":[
                            {"threshold":0.58,"model":model("_pulling_1")},
                            {"threshold":1.0,"model":model("_pulling_2")}]}}}
        vanilla_model=crossbow_state("minecraft:item/crossbow")
    if base=="trident":
        # Do not recreate the vanilla trident renderer. Its 3D hand
        # transforms are supplied by the exact Minecraft client version.
        # Only tagged custom tridents use dedicated item_model assets.
        for custom,value in models:
            files["assets/axoria/items/"+custom+".json"]=json.dumps({
                "model":{"type":"minecraft:model","model":"axoria:item/"+custom}
            },separators=(",",":")).encode()
        files.pop("assets/minecraft/items/trident.json",None)
        continue
    if base=="chest":
        def chest_model(texture):
            return {"type":"minecraft:special","base":"minecraft:item/chest",
                    "model":{"type":"minecraft:chest","texture":"minecraft:"+texture}}
        vanilla_model={"type":"minecraft:select","property":"minecraft:local_time",
            "pattern":"MM-dd","cases":[{"when":["12-24","12-25","12-26"],
                "model":chest_model("christmas")}],
            "fallback":chest_model("normal")}
    entries=[]
    for custom,value in sorted(models,key=lambda pair:pair[1]):
        custom_model={"type":"minecraft:model","model":"axoria:item/"+custom}
        if custom=="donnerarmbrust":
            custom_model=crossbow_state("axoria:item/donnerarmbrust")
        if custom in ("s1_tiefenjaegerbogen","sternenbogen","sternenbogen_charged"):
            custom_model={"type":"minecraft:condition","property":"minecraft:using_item",
                "on_false":custom_model,
                "on_true":{"type":"minecraft:range_dispatch","property":"minecraft:use_duration","scale":0.05,
                    "fallback":{"type":"minecraft:model","model":"axoria:item/"+custom+"_pulling_0"},
                    "entries":[{"threshold":0.65,"model":{"type":"minecraft:model","model":"axoria:item/"+custom+"_pulling_1"}},
                               {"threshold":0.9,"model":{"type":"minecraft:model","model":"axoria:item/"+custom+"_pulling_2"}}]}}
        entries.append({"threshold":value,"model":custom_model})
        entries.append({"threshold":value+0.5,"model":vanilla_model})
    files["assets/minecraft/items/"+base+".json"]=json.dumps({
        "model":{"type":"minecraft:range_dispatch",
                 "property":"minecraft:custom_model_data",
                 "index":0,"fallback":vanilla_model,"entries":entries}
    },separators=(",",":")).encode()

def repair_enclosed_holes(png_bytes):
    """Fill only enclosed transparent gaps; preserve the exterior silhouette."""
    image = Image.open(BytesIO(png_bytes)).convert("RGBA")
    w, h = image.size
    px = image.load()
    exterior = set()
    queue = deque()
    for x in range(w):
        if px[x, 0][3] == 0: queue.append((x, 0))
        if px[x, h-1][3] == 0: queue.append((x, h-1))
    for y in range(h):
        if px[0, y][3] == 0: queue.append((0, y))
        if px[w-1, y][3] == 0: queue.append((w-1, y))
    while queue:
        x, y = queue.popleft()
        if (x, y) in exterior or px[x, y][3] != 0: continue
        exterior.add((x, y))
        for nx, ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in exterior:
                if px[nx, ny][3] == 0: queue.append((nx, ny))
    holes = [(x,y) for y in range(h) for x in range(w)
             if px[x,y][3] == 0 and (x,y) not in exterior]
    for x, y in holes:
        neighbors = [px[nx,ny] for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
                     if 0 <= nx < w and 0 <= ny < h and px[nx,ny][3] > 0]
        if neighbors:
            r = sum(c[0] for c in neighbors)//len(neighbors)
            g = sum(c[1] for c in neighbors)//len(neighbors)
            b = sum(c[2] for c in neighbors)//len(neighbors)
            px[x,y] = (r,g,b,255)
    # Source art uses partially transparent colored pixels that appear as
    # faint gaps in-game. Make every non-background pixel fully opaque.
    semitransparent = 0
    for y in range(h):
        for x in range(w):
            r,g,b,a = px[x,y]
            if 0 < a < 255:
                px[x,y] = (r,g,b,255)
                semitransparent += 1
    if not holes and not semitransparent: return png_bytes
    if semitransparent:
        print("Made", semitransparent, "partially transparent pixels opaque")
    result = BytesIO()
    image.save(result, "PNG", optimize=True)
    print("Filled", len(holes), "enclosed transparent pixels")
    return result.getvalue()

# Repair accidental fully enclosed holes in all item texture PNGs.
for path, data in list(files.items()):
    if path.startswith("assets/axoria/textures/item/") and path.endswith(".png"):
        # Preserve intentional transparent holes, especially the OPEN space
        # between Sternenbogen's bow limbs and string, the crab claw opening
        # and the rocket's actual muzzle. The old generic "fill enclosed holes"
        # pass destroyed these important original art details.
        if Path(path).stem in set(NEW_NAMES)|{"sternenbogen_charged","skyblock_menu_book"} or Path(path).stem.startswith(("s1_gezeitenklinge","s1_tiefenjaegerbogen","s1_elderdreizack","sternenbogen","raketenwerfer_reload_","donnerarmbrust","seelenspeer")):
            image=Image.open(BytesIO(data)).convert("RGBA")
            if image.size!=(128,128) or {a for *_,a in image.getdata()}!={0,255}:
                raise ValueError("Custom Axoria 128px item texture invalid: "+path)
            continue
        try:
            files[path] = repair_enclosed_holes(data)
        except Exception as exc:
            raise RuntimeError("Invalid item PNG texture: " + path) from exc


# Clean stray dark islands outside the original silhouettes of the reported
# legacy tools. Eight-neighbor connectivity preserves diagonal pixel art.
# Never erase dark pixels attached to the main sprite, or colored particles.
def clean_legacy_black_specks(data):
    im=Image.open(BytesIO(data)).convert("RGBA")
    w,h=im.size
    px=im.load()
    remaining={(x,y) for y in range(h) for x in range(w) if px[x,y][3]}
    components=[]
    while remaining:
        seed=remaining.pop()
        component=[seed]
        queue=deque([seed])
        while queue:
            x,y=queue.popleft()
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    p=(x+dx,y+dy)
                    if p in remaining:
                        remaining.remove(p);component.append(p);queue.append(p)
        components.append(component)
    if not components:return data
    main=max(components,key=len)
    removed=0
    for component in components:
        if component is main:continue
        if len(component)>max(4,len(main)//12):continue
        # Isolated near-black artifacts, not intentional colored details.
        if all(max(px[x,y][:3])<=55 for x,y in component):
            for x,y in component:px[x,y]=(0,0,0,0)
            removed+=len(component)
    if not removed:return data
    out=BytesIO()
    im.save(out,format="PNG",optimize=True)
    print("Removed stray dark pixels:",removed)
    return out.getvalue()

for name in ("gluecks_spitzhacke","gaertnerschere","enterhaken","flammenstab",
             "blitzstab","phoenix_feder","monster_lupe","frostkugel"):
    path="assets/axoria/textures/item/"+name+".png"
    if path in files:
        files[path]=clean_legacy_black_specks(files[path])

# Official Axoria pause-menu styling. Keep ALL built-in font providers.
# Earlier pack versions replaced default.json with incomplete references,
# breaking symbols and resource pack rendering for other players.
from PIL import ImageDraw

logo_file=Path("assets/axoria/textures/font/esc_logo.png")
if not logo_file.is_file():
    raise RuntimeError("Missing actual Axoria ESC logo asset: "+str(logo_file))
logo_data=logo_file.read_bytes()
with Image.open(BytesIO(logo_data)) as validated_logo:
    validated_logo.verify()
# Exact freshly generated ESC crest; never silently publish an older image.
# Changing this source file also triggers the existing resourcepack release
# workflow, which updates the downloadable ZIP and its SHA-1 manifest.
with Image.open(BytesIO(logo_data)) as logo_check:
    if logo_check.size != (128, 76):
        raise RuntimeError("Axoria ESC logo must be 128x76 PNG, got "+str(logo_check.size))
files["assets/axoria/textures/font/esc_logo.png"]=logo_data
# Native sidebar bitmap title, anchored above the text baseline.
files["assets/axoria/font/scoreboard_logo.json"]=json.dumps({"providers":[{"type":"bitmap","file":"axoria:font/esc_logo.png","height":28,"ascent":28,"chars":[chr(0xE001)]}]}).encode("utf-8")
font_file="assets/minecraft/font/default.json"
# Match vanilla Minecraft 1.21 font/default.json exactly, only prepending
# one bitmap glyph. This preserves all standard, uniform and unifont symbols.
try:
    existing_font=json.loads(files[font_file].decode("utf-8")) if font_file in files else {}
except (UnicodeError,ValueError):
    existing_font={}
providers=existing_font.get("providers")
if not isinstance(providers,list) or not providers:
    providers=[
        {"type":"reference","id":"minecraft:include/space"},
        {"type":"reference","id":"minecraft:include/default","filter":{"uniform":False}},
        {"type":"reference","id":"minecraft:include/unifont"}]
providers=[entry for entry in providers
           if not(isinstance(entry,dict) and entry.get("file")=="axoria:font/esc_logo.png")]
providers.insert(0,{
    "type":"bitmap","file":"axoria:font/esc_logo.png",
    "ascent":32,"height":32,"chars":[chr(0xE000)]
})
files[font_file]=json.dumps({"providers":providers},ensure_ascii=False,separators=(",",":")).encode("utf-8")
for lang in ("en_us","de_de"):
    lang_file="assets/minecraft/lang/"+lang+".json"
    try:
        translations=json.loads(files[lang_file].decode("utf-8")) if lang_file in files else {}
    except (UnicodeError,ValueError):
        translations={}
    translations["menu.game"]=chr(0xE000)
    files[lang_file]=json.dumps(translations,ensure_ascii=False,separators=(",",":")).encode("utf-8")

def axoria_pause_button(hover=False,disabled=False):
    # Close to the approved poster's physical slate-grey buttons and
    # luminous pink diagonal corner trims (not solid purple buttons).
    picture=Image.new("RGBA",(200,20),(0,0,0,0))
    d=ImageDraw.Draw(picture)
    # Ink-black drop shadow, then bevelled 9-slice-safe 3 px frame.
    d.rectangle((0,1,199,19),fill=(10,6,14,255))
    d.rectangle((1,1,198,17),fill=(36,34,40,255))
    for y in range(3,16):
        if disabled:
            grey=49+y//5; color=(grey,grey-1,grey+3,255)
        elif hover:
            grey=102-y//4; color=(grey+3,grey-6,grey+10,255)
        else:
            grey=96-y//5; color=(grey,grey-1,grey+4,255)
        d.line((3,y,196,y),fill=color)
    # Silver bevel and thin lilac border, dark underside.
    d.line((3,2,196,2),fill=(174,162,182,255))
    d.line((2,3,2,16),fill=(112,100,120,255))
    d.line((197,3,197,16),fill=(82,68,90,255))
    d.line((2,17,197,17),fill=(22,17,29,255))
    d.line((3,18,197,18),fill=(7,5,10,255))
    # Important: diagonal magenta decorations exactly like the reference.
    if not disabled:
        pink=(255,124,246,255) if hover else (224,84,220,255)
        glow=(247,167,248,255) if hover else (169,67,184,255)
        d.line([(3,4),(7,8),(12,14)],fill=glow,width=2)
        d.line([(4,3),(8,8),(13,14)],fill=pink,width=1)
        d.line((12,14,18,14),fill=pink,width=1)
        d.line([(196,4),(192,8),(187,14)],fill=glow,width=2)
        d.line([(195,3),(191,8),(186,14)],fill=pink,width=1)
        d.line((181,14,187,14),fill=pink,width=1)
    buf=BytesIO();picture.save(buf,format="PNG",optimize=True)
    return buf.getvalue()

for filename,hover,disabled in (
    ("button.png",False,False),("button_highlighted.png",True,False),
    ("button_disabled.png",False,True)):
    asset="assets/minecraft/textures/gui/sprites/widget/"+filename
    files[asset]=axoria_pause_button(hover,disabled)
    files[asset+".mcmeta"]=json.dumps({
        "gui":{"scaling":{"type":"nine_slice","width":200,"height":20,"border":3}}
    },separators=(",",":")).encode("utf-8")

# Emerald & Amethyst custom wearable armor. These are true vanilla-format
# 64x32 UV maps (helmet/body/arms/boots and leggings), not preview images.
# No vanilla armor assets are overwritten. Equipped Axoria pieces select
# axoria:emerald / axoria:amethyst through their Equippable component.
from PIL import ImageDraw

# The ORIGINAL Mojang diamond armor UV and 16x16 icons are kept in
# diamond-vanilla/. Recoloring their real pixels (instead of redrawing UV
# rectangles) preserves the exact diamond armor shape, edges and shading.
# Emerald and Amethyst use block-inspired patterns, preserving the original UV.
def recolor_diamond(source,kind,output_size):
    image=Image.open(source).convert("RGBA")
    if kind in ("emerald","amethyst"):
        emerald=kind=="emerald"
        palette=((8,77,32),(13,122,48),(19,161,64),(43,199,99),(108,232,154)) if emerald else (
            (49,28,86),(77,48,125),(107,70,163),(145,103,196),(200,157,222))
        # Emerald block: inset concentric square facets; amethyst block:
        # irregular crystal patches and bright glints, at native pixel scale.
        crystal=((1,1,2,3,2,0,1,2),(2,3,3,2,1,1,2,3),
                 (3,4,2,1,0,2,3,2),(2,2,1,0,1,3,4,2),
                 (1,0,2,3,3,2,1,1),(2,1,3,4,2,1,0,2),
                 (3,2,2,1,1,2,3,3),(2,1,0,2,3,4,2,1))
        lum=[0.2126*r+0.7152*g+0.0722*b for r,g,b,a in image.getdata() if a]
        low,high=min(lum),max(lum)
        for y in range(image.height):
            for x in range(image.width):
                r,g,b,a=image.getpixel((x,y))
                if not a:continue
                v=(0.2126*r+0.7152*g+0.0722*b-low)/max(1,high-low)
                if emerald:
                    xx,yy=x%8,y%8
                    ring=min(xx,yy,7-xx,7-yy)
                    idx=4 if ring in (1,3) and (xx==ring or yy==ring) else 0 if ring in (1,3) else 2 if ring==0 else 3
                else:
                    idx=crystal[y%8][x%8]
                shade=0.72+0.40*v
                image.putpixel((x,y),tuple(min(255,round(ch*shade)) for ch in palette[idx])+(a,))
        return image.resize(output_size,Image.Resampling.NEAREST)
    if kind in ("s1_guardian","s1_elder_guardian"):
        # Repeating block-style pixel mosaic, masked by original diamond UV.
        # Dark prismarine has staggered rectangular tiles; normal prismarine
        # has irregular mottled square fragments. Keep diamond facet shading.
        dark=kind=="s1_elder_guardian"
        palette=((24,53,45),(33,72,59),(43,92,75),(53,110,87)) if dark else (
            (58,107,109),(75,129,132),(91,149,148),(120,172,165),(144,190,179))
        lum=[0.2126*r+0.7152*g+0.0722*b for r,g,b,a in image.getdata() if a]
        low,high=min(lum),max(lum)
        for y in range(image.height):
            for x in range(image.width):
                r,g,b,a=image.getpixel((x,y))
                if not a:continue
                v=(0.2126*r+0.7152*g+0.0722*b-low)/max(1,high-low)
                if dark:
                    row=y//2
                    xx=(x+(row%2)*2)%4
                    idx=0 if y%2==1 or xx==3 else 1+((x//4+row*3+xx)%3)
                else:
                    # Compact irregular patches with a deterministic pixel pattern.
                    pattern=((1,1,3,3,2,0,0,2),(1,3,4,2,2,0,1,1),
                             (2,2,3,1,0,1,3,3),(3,2,1,1,0,2,4,3),
                             (0,1,1,3,3,2,2,1),(0,0,2,4,3,1,0,1),
                             (2,3,3,2,1,1,2,4),(2,4,2,0,0,3,3,2))
                    idx=pattern[y%8][x%8]
                shade=0.62+0.52*v
                image.putpixel((x,y),tuple(min(255,round(c*shade)) for c in palette[idx])+(a,))
        return image.resize(output_size,Image.Resampling.NEAREST)
    if kind=="beta":
        gradient=((54,20,5),(112,44,6),(190,85,15),
                  (241,139,28),(255,209,85))
    elif kind=="emerald":
        gradient=((6,32,21),(12,80,43),(21,147,75),
                  (45,205,111),(125,255,181))
    elif kind=="s1_guardian":
        gradient=((29,65,65),(53,106,103),(79,145,134),
                  (116,179,165),(169,218,196))
    elif kind=="s1_elder_guardian":
        gradient=((9,27,24),(20,52,44),(34,82,67),
                  (54,113,94),(86,151,123))
    else:
        gradient=((27,11,53),(59,26,102),(111,52,174),
                  (172,104,231),(228,183,255))
    lum=[(0.2126*r+0.7152*g+0.0722*b)
         for (r,g,b,a) in image.getdata() if a>0]
    low=min(lum); high=max(lum)
    if high<=low:raise ValueError("Invalid vanilla diamond texture: "+str(source))
    def pixel(color):
        r,g,b,alpha=color
        if alpha==0:return (0,0,0,0)
        luma=0.2126*r+0.7152*g+0.0722*b
        normalized=max(0.0,min(1.0,(luma-low)/(high-low)))
        # Fixed four-stop gradient: keep Minecraft's precise diamond facet
        # shading and dark border pixels; only change the color palette.
        pos=normalized*4
        low_index=min(3,int(pos))
        t=pos-low_index
        c0=gradient[low_index];c1=gradient[low_index+1]
        return tuple(round(c0[k]*(1-t)+c1[k]*t) for k in range(3))+(alpha,)
    image.putdata([pixel(p) for p in image.getdata()])
    return image.resize(output_size,Image.Resampling.NEAREST)

def make_axoria_armor_layer(kind,leggings=False):
    source=Path("diamond-vanilla")/("humanoid_leggings.png" if leggings else "humanoid.png")
    image=recolor_diamond(source,kind,(256,128))
    if image.size!=(256,128):raise ValueError("Worn armor UV must remain 2:1")
    return image

for armor_id in ("emerald","amethyst","beta","s1_guardian","s1_elder_guardian"):
    for layer_name,is_leggings in (("humanoid",False),("humanoid_leggings",True)):
        texture=make_axoria_armor_layer(armor_id,is_leggings)
        output_png=BytesIO()
        texture.save(output_png,format="PNG",optimize=True)
        if texture.size!=(256,128):
            raise ValueError("Wearable armor must have 2:1 UV, 256x128")
        files["assets/axoria/textures/entity/equipment/"+layer_name+"/"+armor_id+".png"]=output_png.getvalue()
    files["assets/axoria/equipment/"+armor_id+".json"]=json.dumps({
        "layers":{
            "humanoid":[{"texture":"axoria:"+armor_id}],
            "humanoid_leggings":[{"texture":"axoria:"+armor_id}]
        }
    },separators=(",",":")).encode("utf-8")

# Pixel-sharp Season-independent inventory armor icons. CMD thresholds are
# deliberately dedicated to Axoria's two custom sets only; preserve the
# existing vanilla dyed-leather rendering for all unmarked armor.
def make_custom_armor_icon(theme,piece):
    # Exact diamond helmet/chest/legs/boots inventory silhouette in 128x128.
    if piece not in ("helmet","chestplate","leggings","boots"):
        raise ValueError("Unknown armor part "+piece)
    return recolor_diamond(Path("diamond-vanilla")/(piece+".png"),
                           theme,(128,128))

# These four ids are per-ITEM, not per leather material. In Minecraft
# 26.3 item_model (assets/axoria/items/*.json) is authoritative and keeps
# all 8 inventory icons isolated from other leather armor or packs.
# Do NOT override assets/minecraft/items/leather_*.json: that previously
# produced misleading common icons and damaged vanilla fallbacks.
armor_parts=("helmet","chestplate","leggings","boots")
for gear_name in ("emerald","amethyst","beta","s1_guardian","s1_elder_guardian"):
    for armor_part in armor_parts:
        art_name=gear_name+"_"+armor_part
        image=make_custom_armor_icon(gear_name,armor_part)
        if image.size!=(128,128):
            raise ValueError("Custom armor inventory texture must be 128x128: "+art_name)
        bio=BytesIO()
        image.save(bio,format="PNG",optimize=True)
        files["assets/axoria/textures/item/"+art_name+".png"]=bio.getvalue()
        files["assets/axoria/models/item/"+art_name+".json"]=json.dumps({
            "parent":"minecraft:item/generated",
            "textures":{"layer0":"axoria:item/"+art_name}
        },separators=(",",":")).encode("utf-8")
        files["assets/axoria/items/"+art_name+".json"]=json.dumps({
            "model":{"type":"minecraft:model","model":"axoria:item/"+art_name}
        },separators=(",",":")).encode("utf-8")

# Optional-icon fallback: items keep their normal minecraft:leather_* item
# model, with a numeric CMD only. If Axoria is installed, the range dispatch
# selects the 128px recolored diamond sprite; without the pack Minecraft
# renders the original dyeable leather icon instead of a black/pink cube.
for part_index,part in enumerate(armor_parts):
    vanilla="leather_"+part
    path="assets/minecraft/items/"+vanilla+".json"
    if path in files:
        existing=json.loads(files[path].decode("utf-8"))["model"]
    else:
        # Vanilla leather armor has dye tint default and uses vanilla model.
        existing={"type":"minecraft:model","model":"minecraft:item/"+vanilla,
                  "tints":[{"type":"minecraft:dye","default":[160,101,64]}]}
    choices=[]
    for theme,number in (("emerald",1301+part_index),("amethyst",1311+part_index),
                         ("s1_guardian",1321+part_index),("s1_elder_guardian",1331+part_index)):
        model={"type":"minecraft:model","model":"axoria:item/"+theme+"_"+part}
        choices.extend([
            {"threshold":number,"model":model},
            {"threshold":number+0.5,"model":existing}
        ])
    files[path]=json.dumps({"model":{
        "type":"minecraft:range_dispatch",
        "property":"minecraft:custom_model_data","index":0,
        "fallback":existing,
        "entries":sorted(choices,key=lambda x:x["threshold"])
    }},separators=(",",":")).encode("utf-8")

# Fail pack release instead of silently shipping blank, corrupt or shared
# armor art. Both equipped variants have two independent 256x128 atlases,
# and eight exact 128x128 individual inventory textures.
for gear_name in ("emerald","amethyst","beta","s1_guardian","s1_elder_guardian"):
    path="assets/axoria/equipment/"+gear_name+".json"
    parsed=json.loads(files[path])
    for layer_name in ("humanoid","humanoid_leggings"):
        texture_id=parsed["layers"][layer_name][0]["texture"]
        if texture_id!="axoria:"+gear_name:
            raise ValueError("Wrong wearable texture id: "+path+" "+layer_name)
        tex="assets/axoria/textures/entity/equipment/"+layer_name+"/"+gear_name+".png"
        image=Image.open(BytesIO(files[tex]))
        if image.size!=(256,128) or image.getbbox() is None:
            raise ValueError("Invalid 256x128 wearable texture: "+tex)
    for part in armor_parts:
        key=gear_name+"_"+part
        png=Image.open(BytesIO(files["assets/axoria/textures/item/"+key+".png"]))
        if png.size!=(128,128) or png.getbbox() is None:
            raise ValueError("Invalid 128x128 armor icon: "+key)
        if json.loads(files["assets/axoria/items/"+key+".json"])["model"]["model"]!="axoria:item/"+key:
            raise ValueError("Wrong item model: "+key)

# BETA inventory icons use golden-* vanilla fallback; never replace diamond or leather.
# Reuse the original diamond silhouettes, recolored orange at 128x128.
for idx,part in enumerate(armor_parts):
    fallback="golden_"+part
    name="beta_"+part
    default={"type":"minecraft:model","model":"minecraft:item/"+fallback}
    item_path="assets/minecraft/items/"+fallback+".json"
    if item_path in files:
        default=json.loads(files[item_path].decode("utf-8"))["model"]
    custom={"type":"minecraft:model","model":"axoria:item/"+name}
    files[item_path]=json.dumps({"model":{"type":"minecraft:range_dispatch",
        "property":"minecraft:custom_model_data","index":0,
        "fallback":default,"entries":[
            {"threshold":1401+idx,"model":custom},
            {"threshold":1401.5+idx,"model":default}
        ]}},separators=(",",":")).encode("utf-8")

# Recolour authentic vanilla gold sprites; never redraw their silhouettes.
# The in-repository source files reproduce Minecraft's original 16x16 pixel
# layout. Recolour only the gold facets and preserve the dark wood tool handles.
import base64 as beta_base64
beta_vanilla=json.loads(Path("beta-vanilla-sprites.json").read_text())
def beta_sprite(kind):
    # Recolour the ORIGINAL vanilla upgrade template; preserve its shape.
    vanilla=("gold_ingot" if kind=="ingot" else
             "netherite_upgrade_smithing_template" if kind=="template"
             else "golden_"+kind)
    with Image.open(BytesIO(beta_base64.b64decode(beta_vanilla[vanilla]))) as source_image:
        im=source_image.convert("RGBA")
    if im.size!=(16,16):
        raise ValueError("Invalid vanilla gold source sprite: "+vanilla)
    def tint(pixel):
        r,g,b,a=pixel
        if a==0:return (0,0,0,0)
        # Preserve the exact Mojang shading, transparent shape and tool handle.
        # Only the GOLD parts get a warmer, richer orange Beta palette.
        if kind=="template":
            # Gold-orange mapping of the original vanilla texture palette.
            luma=0.2126*r+0.7152*g+0.0722*b
            if luma < 40:return (58,23,10,a)
            if luma < 85:return (120,51,12,a)
            if luma < 140:return (203,99,22,a)
            return (255,185,67,a)
        if r>=145 and g>=93 and r>g*1.12:
            strength=0.76 if kind=="ingot" else 0.67
            return (min(255,int(r*1.05)),int(g*strength),int(b*0.87),a)
        return pixel
    im.putdata([tint(px) for px in im.getdata()])
    return im.resize((128,128),Image.Resampling.NEAREST)
beta_base={
    "gold_ingot":("ingot",1460),
    "netherite_upgrade_smithing_template":("template",1461),
    "golden_pickaxe":("pickaxe",1405),
    "golden_axe":("axe",1406),
    "golden_shovel":("shovel",1407),
    "golden_hoe":("hoe",1408),
    "golden_sword":("sword",1409)
}
for vanilla,(kind,cmd) in beta_base.items():
    sprite=beta_sprite(kind)
    bio=BytesIO();sprite.save(bio,format="PNG",optimize=True)
    name="beta_"+kind
    files["assets/axoria/textures/item/"+name+".png"]=bio.getvalue()
    files["assets/axoria/models/item/"+name+".json"]=json.dumps({
        "parent":"minecraft:item/generated" if kind in ("ingot","template") else "minecraft:item/handheld",
        "textures":{"layer0":"axoria:item/"+name}
    },separators=(",",":")).encode()
    path="assets/minecraft/items/"+vanilla+".json"
    fallback=json.loads(files[path].decode())["model"] if path in files else {
        "type":"minecraft:model","model":"minecraft:item/"+vanilla}
    model={"type":"minecraft:model","model":"axoria:item/"+name}
    files[path]=json.dumps({"model":{"type":"minecraft:range_dispatch",
        "property":"minecraft:custom_model_data","index":0,
        "fallback":fallback,"entries":[
            {"threshold":cmd,"model":model},
            {"threshold":cmd+0.5,"model":fallback}
        ]}},separators=(",",":")).encode()
# Fail publication if any BETA armor sprite/layer is blank or wrongly sized.
for part in armor_parts:
    assert Image.open(BytesIO(files["assets/axoria/textures/item/beta_"+part+".png"])).size==(128,128)
for name in ("humanoid","humanoid_leggings"):
    assert Image.open(BytesIO(files["assets/axoria/textures/entity/equipment/"+name+"/beta.png"])).size==(256,128)

# Validate the generated icon mapping; fail publishing if it is accidentally
# encoded as six literal characters ('\\uE000') or missing its font provider.
font_check=json.loads(files[font_file])
assert font_check["providers"][0]["chars"][0]==chr(0xE000)
assert all(any(p.get("id")==id for p in font_check["providers"])
           for id in ("minecraft:include/space","minecraft:include/default",
                      "minecraft:include/unifont"))

# Exclusive Axoria treasure chest: sculpted gold frame and axolotl mascot.
from PIL import ImageDraw
im=Image.new("RGBA",(64,64))
d=ImageDraw.Draw(im)
# Sixteen 16x16 atlas tiles; deliberate broad pixel clusters instead of noise.
palettes=[
    ("#48251c","#693923","#895032","#a4673c"),
    ("#805019","#bd812b","#e8b64c","#ffe09a"),
    ("#492e3b","#674455","#876375","#ae8795"),
    ("#491a76","#7930ad","#b95ae6","#f0a7ff"),
    ("#656970","#a3a8af","#d0d5db","#f2f4f7"),
    ("#454a53","#777e88","#b0b7c0","#dde2e8"),
    ("#24182e","#38243f","#593b5e","#80516e"),
    ("#fff0d6","#fff0d6","#fff0d6","#fff0d6"),
    ("#39201a","#512d23","#70402b","#885238"),
    ("#86551b","#bc842e","#e3ab43","#f9d576"),
    ("#31154c","#6a2695","#ab45d2","#e9a1ff"),
    ("#81868e","#bbc1c8","#e2e6eb","#fafbfd"),
]
for i,pal in enumerate(palettes):
    ox,oy=(i%4)*16,(i//4)*16
    d.rectangle((ox,oy,ox+15,oy+15),fill=pal[1])
    d.rectangle((ox,oy,ox+15,oy+1),fill=pal[3])
    d.rectangle((ox,oy+14,ox+15,oy+15),fill=pal[0])
    d.rectangle((ox,oy+2,ox+1,oy+13),fill=pal[2])
    d.rectangle((ox+14,oy+2,ox+15,oy+13),fill=pal[0])
    if i in (0,8):
        for y in (5,10):
            d.line((ox,oy+y,ox+15,oy+y),fill=pal[0])
            d.line((ox+2,oy+y+1,ox+10,oy+y+1),fill=pal[2])
    elif i in (3,10):
        d.polygon([(ox+2,oy+5),(ox+8,oy+2),(ox+13,oy+5),(ox+8,oy+9)],fill=pal[3])
        d.polygon([(ox+2,oy+5),(ox+8,oy+9),(ox+8,oy+14),(ox+3,oy+10)],fill=pal[2])
        d.polygon([(ox+13,oy+5),(ox+8,oy+9),(ox+8,oy+14),(ox+13,oy+10)],fill=pal[0])
bio=BytesIO();im.save(bio,format="PNG")
files["assets/axoria/textures/block/treasure_chest.png"]=bio.getvalue()
elements=[]
def treasure_box(lo,hi,tile,top=None,side=None):
    def uv(i):
        x,y=(i%4)*4,(i//4)*4
        return [x,y,x+4,y+4]
    elements.append({"from":lo,"to":hi,"faces":{f:{"uv":uv(top if f=="up" and top is not None else side if f in ("east","west") and side is not None else tile),"texture":"#chest"} for f in ("north","south","east","west","up","down")}})
# Broad, low chest with a stepped lid and thick golden corner armour.
treasure_box([1,1,2],[15,8,14],0,8,8)
treasure_box([1,8.3,2],[15,11.5,14],0,0,8)
treasure_box([2,11.5,2],[14,13,14],0)
treasure_box([3,13,2],[13,14,14],0)
treasure_box([0.5,0,1.5],[15.5,1.5,14.5],1)
treasure_box([0.5,7.2,1.5],[15.5,8,14.5],9)
for x in (0.5,12.5):
    treasure_box([x,1.5,1.3],[x+3,7.2,14.7],1,9)
    treasure_box([x,8.3,1.3],[x+3,11.5,14.7],1)
for x in (1.5,12):
    treasure_box([x,11.5,1.8],[x+2.5,13,14.2],1)
for x in (3,11):
    treasure_box([x,13,2],[x+2,14.3,14],9)
# Four inset purple crystal mounts, raised facets and gold rims.
for x in (2.3,10.7):
    treasure_box([x,11.6,1],[x+3,14,3.8],1)
    treasure_box([x+.4,12,0.6],[x+2.6,13.8,1.2],3)
    treasure_box([x+.4,14,1.4],[x+2.6,14.7,3.4],10)
    treasure_box([x,2,0.9],[x+3,5,2],1)
    treasure_box([x+.4,2.4,0.3],[x+2.6,4.6,1],3)
# Golden escutcheon behind the pink axolotl face.
treasure_box([4.3,4.3,0.6],[11.7,11.3,2],1)
treasure_box([5,3.7,0.6],[11,4.5,2],9)
# Three stepped gills per side, deliberately chunky Minecraft geometry.
for x,sign in ((5,-1),(11,1)):
    for y,length in ((10,2),(8.5,2.6),(7,1.8)):
        lo=x-length if sign<0 else x
        hi=x if sign<0 else x+length
        treasure_box([lo,y,0.1],[hi,y+1.1,1.4],5,4)
        tip=lo if sign<0 else hi-.6
        treasure_box([tip,y+.6,-.1],[tip+.6,y+1.3,1.2],4)
treasure_box([5,5.7,-.25],[11,10.8,1.3],4,11)
treasure_box([5.6,5.2,-.3],[10.4,6.1,1.3],4)
# Dark eyes with tiny ivory reflections, smiling mouth and pink cheeks.
for x in (6,9):
    treasure_box([x,8.2,-.55],[x+1,9.4,-.24],6)
    treasure_box([x+.15,8.85,-.65],[x+.5,9.2,-.54],7)
for x in (5.5,10):
    treasure_box([x,7.2,-.48],[x+.5,7.8,-.24],5)
treasure_box([7,6.8,-.55],[9,7.15,-.24],6)
treasure_box([6.7,7.1,-.55],[7,7.5,-.24],6)
treasure_box([9,7.1,-.55],[9.3,7.5,-.24],6)
# Small lock below the mascot, not a skull.
treasure_box([7,3.1,-.1],[9,5.1,.7],1)
treasure_box([7.7,3.7,-.25],[8.3,4.5,-.1],6)
# Decorative chain links on the lower front, kept within the hitbox.
for x,y in ((3,5.7),(4.3,5.1),(5.6,4.5),(9.4,4.5),(10.7,5.1),(12,5.7)):
    treasure_box([x,y,0.1],[x+1.3,y+.45,.75],9)
    treasure_box([x,y+.9,0.1],[x+1.3,y+1.35,.75],1)
    treasure_box([x,y+.4,0.1],[x+.35,y+1,.75],1)
    treasure_box([x+.95,y+.4,0.1],[x+1.3,y+1,.75],9)
# Prevent z-fighting on overlapping coplanar decorative surfaces.
# Move only the later face outward by a tiny amount; keep all UVs and the silhouette.
def separate_treasure_faces(boxes):
    for index,box in enumerate(boxes):
        for axis in range(3):
            for bound,opposite,direction in (("from","to",-1),("to","from",1)):
                original=box[bound][axis]
                other_axes=[a for a in range(3) if a!=axis]
                # Coplanar touching faces of opposite orientation are internal;
                # only same-facing overlapping surfaces compete for depth.
                while any(abs(previous[bound][axis]-box[bound][axis])<0.002
                          and all(min(previous["to"][a],box["to"][a]) >
                                  max(previous["from"][a],box["from"][a])+0.0001 for a in other_axes)
                          for previous in boxes[:index]):
                    box[bound][axis]=round(box[bound][axis]+direction*0.025,4)
                assert abs(box[bound][axis]-original)<0.25, "Excessive treasure face offset"
    return boxes
elements=separate_treasure_faces(elements)
files["assets/axoria/models/item/treasure_chest.json"]=json.dumps({"textures":{"chest":"axoria:block/treasure_chest","particle":"axoria:block/treasure_chest"},"elements":elements}).encode()
files["assets/axoria/items/treasure_chest.json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/treasure_chest"}}).encode()

# Santa's Advent NPC greeting, played only when the server sends the greeting.
santa_greeting = Path(__file__).resolve().parent / "audio" / "santa_greeting.ogg"
if santa_greeting.is_file():
    raw = santa_greeting.read_bytes()
    if not raw.startswith(b"OggS") or b"\x01vorbis" not in raw[:65536]:
        raise RuntimeError("Invalid Santa greeting: expected Ogg Vorbis")
    for namespace, event, asset in (
        ("axoria", "advent.santa_greeting", "advent/santa_greeting"),
        ("minecraft", "axoria.advent.santa_greeting", "axoria/advent/santa_greeting"),
    ):
        files[f"assets/{namespace}/sounds/{asset}.ogg"] = raw
        definitions_path = f"assets/{namespace}/sounds.json"
        definitions = json.loads(files.get(definitions_path, b"{}"))
        definitions[event] = {"sounds": [{"name": f"{namespace}:{asset}", "stream": True, "attenuation_distance": 64}]}
        files[definitions_path] = json.dumps(definitions).encode()
    print("Verified Santa greeting:", len(raw), "bytes")
else:
    print("WARNING: audio/santa_greeting.ogg missing; Santa voice not included")

# Optional recorded Elder Guardian introduction.
# GxdionSenpai story voice lines: optional until each recording is supplied.
# Keep existing Elder Guardian voices and all other sound definitions.
for quest_number in range(1, 25):
    voice_name = f"gxdion_quest_{quest_number:02d}"
    voice_file = Path(__file__).resolve().parent / "audio" / f"{voice_name}.ogg"
    if not voice_file.is_file():
        continue
    import subprocess
    import tempfile
    # Convert to verified mono Vorbis and use the same vanilla namespace
    # compatibility path as the existing Elder Guardian soundtrack.
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / (voice_name + ".ogg")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
                        "-y", "-i", str(voice_file), "-map", "0:a:0", "-vn",
                        "-c:a", "libvorbis", "-q:a", "5", "-ar", "44100",
                        "-ac", "1", str(output)], check=True)
        raw = output.read_bytes()
    if not raw.startswith(b"OggS") or b"\x01vorbis" not in raw[:65536]:
        raise RuntimeError("Invalid Guardian voice: " + voice_name)
    files[f"assets/axoria/sounds/guardian/{voice_name}.ogg"] = raw
    files[f"assets/minecraft/sounds/axoria/guardian/{voice_name}.ogg"] = raw
    sound_definitions = json.loads(files.get("assets/axoria/sounds.json", b"{}"))
    sound_definitions[f"guardian.{voice_name}"] = {"sounds": [{"name": f"axoria:guardian/{voice_name}", "stream": True, "attenuation_distance": 64}]}
    files["assets/axoria/sounds.json"] = json.dumps(sound_definitions).encode()
    vanilla_definitions = json.loads(files.get("assets/minecraft/sounds.json", b"{}"))
    vanilla_definitions[f"axoria.guardian.{voice_name}"] = {"sounds": [{"name": f"minecraft:axoria/guardian/{voice_name}", "stream": True, "attenuation_distance": 64}]}
    files["assets/minecraft/sounds.json"] = json.dumps(vanilla_definitions).encode()
    print("Verified Guardian quest voice:", voice_name, len(raw), "bytes")

elder_intro = Path(__file__).resolve().parent / "audio" / "elder_intro.ogg"
if elder_intro.is_file():
    files["assets/axoria/sounds/guardian/elder_intro.ogg"] = elder_intro.read_bytes()
    sound_definitions = json.loads(files.get("assets/axoria/sounds.json", b"{}"))
    sound_definitions["guardian.elder_intro"] = {"sounds": [{"name": "axoria:guardian/elder_intro", "stream": True, "attenuation_distance": 64}]}
    files["assets/axoria/sounds.json"] = json.dumps(sound_definitions).encode()
else:
    print("WARNING: audio/elder_intro.ogg missing; Elder voice not included")

# Recorded Elder Guardian final dialogue.
elder_death = Path(__file__).resolve().parent / "audio" / "elder_death.ogg"
if elder_death.is_file():
    files["assets/axoria/sounds/guardian/elder_death.ogg"] = elder_death.read_bytes()
    sound_definitions = json.loads(files.get("assets/axoria/sounds.json", b"{}"))
    sound_definitions["guardian.elder_death"] = {"sounds": [{"name": "axoria:guardian/elder_death", "stream": True, "attenuation_distance": 64}]}
    files["assets/axoria/sounds.json"] = json.dumps(sound_definitions).encode()
else:
    print("WARNING: audio/elder_death.ogg missing; Elder final voice not included")

# Elder Guardian combat playlist, streamed to avoid decoding the full tracks into memory.
for track in ("elder_battle_1", "elder_battle_2"):
    source = Path(__file__).resolve().parent / "audio" / (track + ".ogg")
    if source.is_file():
        files["assets/axoria/sounds/guardian/" + track + ".ogg"] = source.read_bytes()
        sound_definitions = json.loads(files.get("assets/axoria/sounds.json", b"{}"))
        sound_definitions["guardian." + track] = {"sounds": [{"name": "axoria:guardian/" + track, "stream": True}]}
        files["assets/axoria/sounds.json"] = json.dumps(sound_definitions).encode()
    else:
        print("WARNING: missing combat track " + str(source))

# Validate the published audio and make the music available under the default
# namespace as well, for clients with custom namespace sound lookup problems.
for track in ("elder_battle_1", "elder_battle_2"):
    asset = "assets/axoria/sounds/guardian/" + track + ".ogg"
    if asset not in files:
        raise RuntimeError("Missing boss soundtrack: " + asset)
    # Normalize uploaded audio regardless of its file extension or source codec.
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / (track + ".ogg")
        source = Path(__file__).resolve().parent / "audio" / (track + ".ogg")
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
                        "-y", "-i", str(source), "-map", "0:a:0", "-vn",
                        "-c:a", "libvorbis", "-q:a", "5", "-ar", "44100",
                        "-ac", "2", str(output)], check=True)
        raw = output.read_bytes()
    if not raw.startswith(b"OggS") or b"\x01vorbis" not in raw[:65536]:
        raise RuntimeError("Conversion failed: " + track)
    files[asset] = raw
    print("Verified boss soundtrack:", track, len(raw), "bytes")
    definitions = json.loads(files.get("assets/minecraft/sounds.json", b"{}"))
    definitions["axoria.guardian." + track] = {"sounds": [{"name": "axoria:guardian/" + track, "stream": True, "attenuation_distance": 256}]}
    files["assets/minecraft/sounds.json"] = json.dumps(definitions).encode()
# Vanilla cannot adjust the volume of a sound instance after it starts.
# Pre-render a quiet intro that rises into the first track, and short
# position-matched fade-out excerpts for the Elder's final dialogue.
import subprocess
import tempfile
import math
music_durations = (263.267846, 347.533061)
music_definitions = json.loads(files.get("assets/minecraft/sounds.json", b"{}"))

def guardian_music_clip(source, target, start, length, filters=None, quality=4, loop=False):
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / (target + ".ogg")
        cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y"]
        if loop:
            cmd += ["-stream_loop", "-1"]
        if start:
            cmd += ["-ss", str(start)]
        cmd += ["-i", str(source), "-map", "0:a:0", "-vn"]
        if length is not None:
            cmd += ["-t", str(length)]
        if filters:
            cmd += ["-af", filters]
        cmd += ["-c:a", "libvorbis", "-q:a", str(quality), "-ar", "44100", "-ac", "2", str(output)]
        subprocess.run(cmd, check=True)
        raw = output.read_bytes()
    if not raw.startswith(b"OggS") or b"\x01vorbis" not in raw[:65536]:
        raise RuntimeError("Invalid cinematic music segment: " + target)
    files["assets/axoria/sounds/guardian/" + target + ".ogg"] = raw
    music_definitions["axoria.guardian." + target] = {
        "sounds": [{"name": "axoria:guardian/" + target, "stream": True, "attenuation_distance": 256}]
    }

with tempfile.TemporaryDirectory() as temp:
    for index, duration in enumerate(music_durations, 1):
        track = "elder_battle_" + str(index)
        source = Path(temp) / (track + ".ogg")
        source.write_bytes(files["assets/axoria/sounds/guardian/" + track + ".ogg"])
        if index == 1:
            guardian_music_clip(source, track + "_intro", 0, 15,
                "volume='if(lt(t,13.17),0.18,min(1,0.18+0.82*(t-13.17)/1.83))':eval=frame,afade=t=in:st=0:d=0.3",
                quality=5)
            guardian_music_clip(source, track + "_continue", 15, None, quality=5)
        # Quiet, 14-second endings selected from the nearest 8-second song position.
        # Loop across the source's end if necessary so music reaches the return TP.
        for offset in range(0, int(duration) + 1, 8):
            guardian_music_clip(source, track + "_outro_" + str(offset), offset, 14,
                "volume='if(lt(t,0.65),1-0.82*t/0.65,0.18)':eval=frame,afade=t=out:st=12:d=2",
                quality=3, loop=True)
files["assets/minecraft/sounds.json"] = json.dumps(music_definitions).encode()
print("Generated cinematic music intro, continuation and position-matched endings.")
# Gold luxury portal: a separate item model, never override the vanilla portal.
# Opaque animated pixel-art surface with two interleaved, looping spiral fields.
# If the source pack already provides a vertical portal animation, recolor its
# original frames instead of generating new artwork.
def gold_portal_texture():
    source_texture = files.get("assets/minecraft/textures/block/nether_portal.png")
    if source_texture:
        original = Image.open(BytesIO(source_texture)).convert("RGBA")
        if original.width > 0 and original.height % original.width == 0:
            image = Image.new("RGBA", original.size)
            for y in range(original.height):
                for x in range(original.width):
                    r, g, b, a = original.getpixel((x, y))
                    v = max(r, g, b) / 255.0
                    image.putpixel((x,y),(int(105+150*v),int(48+177*v),int(5+100*v*v),255))
            metadata = files.get("assets/minecraft/textures/block/nether_portal.png.mcmeta",
                                 b'{"animation":{"frametime":1}}')
            return image, metadata
    size, frames = 16, 32
    image = Image.new("RGBA", (size, size*frames))
    for f in range(frames):
        phase = 2*math.pi*f/frames
        for y in range(size):
            for x in range(size):
                value = 0.0
                for cx,cy,direction in ((0.5,0.5,1),(8.5,8.5,-1)):
                    dx = ((x-cx+size/2)%size-size/2)/(size/2)
                    dy = ((y-cy+size/2)%size-size/2)/(size/2)
                    angle = math.atan2(dy,dx)
                    radius = math.hypot(dx,dy)
                    wave = (math.sin(angle*2.0-radius*8.0+direction*phase)+1)/2
                    value += wave**1.6*0.5
                v = min(1.0, 0.16 + 0.84*value)
                image.putpixel((x,f*size+y),(int(100+155*v),int(44+191*v),int(5+122*v*v),255))
    return image, b'{"animation":{"frametime":1}}'

gold_portal_image, gold_portal_animation = gold_portal_texture()
gold_portal_png = BytesIO()
gold_portal_image.save(gold_portal_png, format="PNG", optimize=True)
files["assets/axoria/textures/block/gold_portal.png"] = gold_portal_png.getvalue()
files["assets/axoria/textures/block/gold_portal.png.mcmeta"] = gold_portal_animation
files["assets/axoria/models/item/gold_portal.json"] = json.dumps({
    "ambientocclusion":False,
    "textures":{"portal":"axoria:block/gold_portal","particle":"axoria:block/gold_portal"},
    "elements":[{"from":[0,0,5.75],"to":[16,16,10.25],"shade":False,
                 "faces":{face:{"texture":"#portal","uv":[0,0,16,16]}
                          for face in ("north","south","east","west","up","down")}}]
}).encode()
files["assets/axoria/items/gold_portal.json"] = json.dumps({
    "model":{"type":"minecraft:model","model":"axoria:item/gold_portal"}
}).encode()
assert gold_portal_image.height % gold_portal_image.width == 0
print("Verified golden portal animation:", gold_portal_image.size)

from mew_pet import add_mew
add_mew(files)
from umbra_pet import add_umbra
add_umbra(files)
from astralis_pet import add_astralis
add_astralis(files)
# Cobblemon 1.8.4 Umbreon cry (transcoded from supplied asset).
# Mew's original cry and ambient files are silent placeholders.
pet_audio=Path(__file__).resolve().parent / "audio" / "umbra_cry.opus"
assert hashlib.sha256(pet_audio.read_bytes()).hexdigest()=="60fe71db183f31291bf789453dd3978ca4915d0586bdb031ac56e5a85f446060"
with tempfile.TemporaryDirectory() as temp:
    output=Path(temp)/"umbra_cry.ogg"
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(pet_audio),"-ac","1","-c:a","libvorbis","-q:a","5",str(output)],check=True)
    raw=output.read_bytes()
    assert raw.startswith(b"OggS") and b"vorbis" in raw
    files["assets/axoria/sounds/pets/umbra_cry.ogg"]=raw
definitions=json.loads(files.get("assets/axoria/sounds.json",b"{}"))
definitions["pet.umbra.cry"]={"sounds":[{"name":"axoria:pets/umbra_cry","volume":0.8}]}
# Three trimmed, normalized calls from the owner-supplied Mew Voice Clips.mp3.
meaw_checksums=[
    "7aa06655ce146117407f39cd701bb677e6948a84642d6d2355eae8995b256db5",
    "09f8bf67b874df1b18113af1430d86f1933aa748c8bfee51a133b9b34f011356",
    "3ed6ccf9e218d725e0a5f66f7ffc19cc724a01135a87242e111694cb4e62371f",
]
meaw_sounds=[]
for index,checksum in enumerate(meaw_checksums,1):
    name=f"meaw_cry_{index}"
    source=Path(__file__).resolve().parent/"audio"/(name+".opus")
    assert hashlib.sha256(source.read_bytes()).hexdigest()==checksum
    with tempfile.TemporaryDirectory() as temp:
        output=Path(temp)/(name+".ogg")
        subprocess.run(["ffmpeg","-v","error","-y","-i",str(source),"-ac","1","-c:a","libvorbis","-q:a","5",str(output)],check=True)
        raw=output.read_bytes()
        assert raw.startswith(b"OggS") and b"vorbis" in raw
        files[f"assets/axoria/sounds/pets/{name}.ogg"]=raw
    meaw_sounds.append({"name":f"axoria:pets/{name}","volume":0.8,"weight":1})
definitions["pet.meaw.cry"]={"sounds":meaw_sounds}
files["assets/axoria/sounds.json"]=json.dumps(definitions).encode()
files["credits/pet-sounds.txt"]=b"Umbreon cry: Cobblemon 1.8.4, assets/cobblemon/sounds/pokemon/umbreon/umbreon_cry.ogg, transcoded for Axoria with permission confirmed by the server owner. Meaw: three edited calls from owner-supplied Mew Voice Clips.mp3."


# Spoken dialogue is listener-local (not positional). OpenAL treats stereo
# Vorbis as non-positional, so already playing dialogue retains its volume
# when the recipient walks away or teleports. The server still sends these
# events individually; never broadcast them to other players.
# Preserve sound IDs, duration, volume/category and stream settings.
import subprocess
import tempfile

def vorbis_channels(raw):
    offset=raw.find(b"\x01vorbis")
    if offset<0 or offset+12>len(raw):
        raise RuntimeError("Missing Vorbis identification header")
    return raw[offset+11]

voice_assets={}
for namespace, event_prefix, asset_prefix in (
    ("axoria", "", ""),
    ("minecraft", "axoria.", "axoria/"),
):
    names=["advent.santa_greeting"]+[f"guardian.gxdion_quest_{i:02d}" for i in range(1,25)]
    if namespace=="axoria":
        names+=["guardian.elder_intro","guardian.elder_death"]
    definitions_path=f"assets/{namespace}/sounds.json"
    defs=json.loads(files.get(definitions_path,b"{}"))
    for name in names:
        event=event_prefix+name
        if event not in defs:
            continue
        for sound in defs[event]["sounds"]:
            if not isinstance(sound,dict) or sound.get("type","file")!="file":
                raise RuntimeError("Unexpected spoken dialogue sound definition: "+event)
            ns,relative=sound["name"].split(":",1)
            asset=f"assets/{ns}/sounds/{relative}.ogg"
            if asset not in files:
                raise RuntimeError("Missing spoken dialogue file: "+asset)
            raw=files[asset]
            digest=hashlib.sha256(raw).hexdigest()
            if digest not in voice_assets:
                if vorbis_channels(raw)==2:
                    stereo=raw
                else:
                    with tempfile.TemporaryDirectory() as temp:
                        source=Path(temp)/"voice.ogg"
                        output=Path(temp)/"voice_stereo.ogg"
                        source.write_bytes(raw)
                        subprocess.run(["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y",
                            "-i",str(source),"-map","0:a:0","-vn","-c:a","libvorbis",
                            "-q:a","5","-ar","44100","-ac","2",str(output)],check=True)
                        stereo=output.read_bytes()
                if not stereo.startswith(b"OggS") or vorbis_channels(stereo)!=2:
                    raise RuntimeError("Expected stereo dialogue: "+asset)
                voice_assets[digest]=stereo
            files[asset]=voice_assets[digest]
            sound.pop("attenuation_distance",None)
            sound["stream"]=True
        print("Verified non-positional stereo dialogue:",namespace+":"+event)
    files[definitions_path]=json.dumps(defs).encode()

# Check every packaged voiced event (including both namespace aliases).
for namespace,prefix in (("axoria",""),("minecraft","axoria.")):
    defs=json.loads(files[f"assets/{namespace}/sounds.json"])
    for event,definition in defs.items():
        if event==prefix+"advent.santa_greeting" or event.startswith(prefix+"guardian.gxdion_quest_") or event in (prefix+"guardian.elder_intro",prefix+"guardian.elder_death"):
            for sound in definition["sounds"]:
                ns,relative=sound["name"].split(":",1)
                assert vorbis_channels(files[f"assets/{ns}/sounds/{relative}.ogg"])==2,event

# The owner-recorded spawn tutorial: exact, independently cut German chapters.
# The same stereo physical aliases and buffered playback as other dialogue.
tutorial_ids=["welcome","island","daily","shop","bank","auction","treasure","booster","machines","luxury","evolution","battlepass","dungeon","event","guardian","hope","progression","academy","finish"]
tutorial_sources=Path("audio/tutorial")
assert {p.stem for p in tutorial_sources.glob("*.ogg")}==set(tutorial_ids)
for namespace,prefix,asset_root in (("axoria","",""),("minecraft","axoria.","axoria/")):
    path=f"assets/{namespace}/sounds.json"
    defs=json.loads(files.get(path,b"{}"))
    for name in tutorial_ids:
        raw=(tutorial_sources/(name+".ogg")).read_bytes()
        assert raw.startswith(b"OggS") and vorbis_channels(raw)==2,name
        asset=asset_root+"tutorial/voice/"+name
        files[f"assets/{namespace}/sounds/{asset}.ogg"]=raw
        defs[prefix+"tutorial.voice."+name]={"sounds":[{"name":namespace+":"+asset,"stream":False}]}
    files[path]=json.dumps(defs).encode()

# A dimension change resets Minecraft's sound engine. Vanilla has no
# seek packet, so build complete remaining-dialogue clips every two seconds.
# Only one set per dialogue (not per namespace alias). Normal playback still
# uses the original full stereo recording; resume clips are only sent on TP.
voice_resume_manifest=[]
voice_defs=json.loads(files["assets/axoria/sounds.json"])
voice_ids=["advent.santa_greeting"]+[f"guardian.gxdion_quest_{i:02d}" for i in range(1,25)]+["guardian.elder_intro","guardian.elder_death"]
voice_ids += ["tutorial.voice."+name for name in tutorial_ids]
for event in voice_ids:
    if event not in voice_defs:
        continue
    snd=voice_defs[event]["sounds"][0]
    ns,relative=snd["name"].split(":",1)
    raw=files[f"assets/{ns}/sounds/{relative}.ogg"]
    assert vorbis_channels(raw)==2
    with tempfile.TemporaryDirectory() as temp:
        source=Path(temp)/"dialogue.ogg"
        source.write_bytes(raw)
        pcm=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(source),"-map","0:a:0","-f","s16le","-ac","1","-ar","16000","pipe:1"],check=True,stdout=subprocess.PIPE).stdout
        duration_ms=(len(pcm)*1000)//32000
        assert 0<duration_ms<=300000,(event,duration_ms)
        voice_resume_manifest.append(f"{event}:{duration_ms}")
        safe=event.replace(".","/")
        for offset in range(2,(duration_ms+999)//1000,2):
            if duration_ms-offset*1000<100:
                continue
            output=Path(temp)/"remaining.ogg"
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(offset),"-i",str(source),
                            "-map","0:a:0","-vn","-ac","2","-ar","32000","-c:a","libvorbis","-q:a","2",str(output)],check=True)
            data=output.read_bytes()
            assert vorbis_channels(data)==2,(event,offset)
            asset=f"voice_resume/{safe}/{offset}"
            files[f"assets/axoria/sounds/{asset}.ogg"]=data
            voice_defs[f"voice_resume.{event}.{offset}"]={"sounds":[{"name":"axoria:"+asset,"stream":True}]}
    print("Verified dialogue resume clips:",event,duration_ms,"ms")
files["assets/axoria/sounds.json"]=json.dumps(voice_defs).encode()
assert len(voice_resume_manifest)==27+len(tutorial_ids),voice_resume_manifest
# Owner-supplied German story lines; each clip is independently keyed by
# SHA-256(actor + newline + exact German text). Export the real decoded
# duration together with the other voice metadata, without resume variants.
story_defs=json.loads(files["assets/axoria/sounds.json"])
story_vanilla_defs=json.loads(files.get("assets/minecraft/sounds.json",b"{}"))
for event in list(story_vanilla_defs):
    if event.startswith("axoria.story.voice."):
        del story_vanilla_defs[event]
for event in list(story_defs):
    if event.startswith("story.voice."):
        del story_defs[event]
for asset in list(files):
    if asset.startswith(("assets/axoria/sounds/story/","assets/minecraft/sounds/axoria/story/")):
        del files[asset]
for source in sorted(Path("audio/story").glob("*.ogg")):
    key=source.stem
    assert len(key)==24 and all(c in "0123456789abcdef" for c in key),source
    raw=source.read_bytes()
    assert raw.startswith(b"OggS") and vorbis_channels(raw)==2,source
    pcm=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(source),"-map","0:a:0","-f","s16le","-ac","1","-ar","16000","pipe:1"],check=True,stdout=subprocess.PIPE).stdout
    duration_ms=(len(pcm)*1000+31999)//32000
    assert 0<duration_ms<=300000,(source,duration_ms)
    event="story.voice."+key
    asset="story/"+key
    files["assets/axoria/sounds/"+asset+".ogg"]=raw
    story_defs[event]={"sounds":[{"name":"axoria:"+asset,"stream":True}]}
    # Match the proven Guardian NPC voice workaround: physical vanilla-namespace
    # alias, stereo Vorbis and no positional attenuation.
    files["assets/minecraft/sounds/axoria/"+asset+".ogg"]=raw
    story_vanilla_defs["axoria."+event]={"sounds":[{"name":"minecraft:axoria/"+asset,"stream":True}]}
    voice_resume_manifest.append(f"{event}:{duration_ms}")
    print("Verified story dialogue:",key,duration_ms,"ms")
files["assets/axoria/sounds.json"]=json.dumps(story_defs).encode()
files["assets/minecraft/sounds.json"]=json.dumps(story_vanilla_defs).encode()
story_events=[event for event in story_defs if event.startswith("story.voice.")]
assert len(story_events)==34,story_events
for event in story_events:
    custom=story_defs[event]["sounds"][0]["name"].split(":",1)[1]
    vanilla=story_vanilla_defs["axoria."+event]["sounds"][0]["name"].split(":",1)[1]
    assert files["assets/axoria/sounds/"+custom+".ogg"]==files["assets/minecraft/sounds/"+vanilla+".ogg"]
# The existing publish workflow preserves voice_resume unchanged. Tie the
# compatibility marker to the exact new ZIP hash without adding a separate flag.
# Original stereo music cues for private story cinematics; keep the same proven
# physical Minecraft namespace alias as story dialogue and publish exact lengths.
for defs,prefix in ((story_defs,"story.music."),(story_vanilla_defs,"axoria.story.music.")):
    for key in list(defs):
        if key.startswith(prefix):del defs[key]
for asset in list(files):
    if asset.startswith(("assets/axoria/sounds/story_music/","assets/minecraft/sounds/axoria/story_music/")):
        del files[asset]
for name in ("journey","farewell","neria","rhea","ilyra"):
    source=Path("audio/story_music")/(name+".ogg")
    raw=source.read_bytes()
    assert raw.startswith(b"OggS") and vorbis_channels(raw)==2,source
    pcm=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(source),"-map","0:a:0","-f","s16le","-ac","1","-ar","16000","pipe:1"],check=True,stdout=subprocess.PIPE).stdout
    duration_ms=(len(pcm)*1000+31999)//32000
    assert 30000<duration_ms<=120000,(source,duration_ms)
    asset="story_music/"+name
    event="story.music."+name
    files["assets/axoria/sounds/"+asset+".ogg"]=raw
    files["assets/minecraft/sounds/axoria/"+asset+".ogg"]=raw
    story_defs[event]={"sounds":[{"name":"axoria:"+asset,"stream":True,"attenuation_distance":256}]}
    story_vanilla_defs["axoria."+event]={"sounds":[{"name":"minecraft:axoria/"+asset,"stream":True,"attenuation_distance":256}]}
    voice_resume_manifest.append(f"{event}:{duration_ms}")
    print("Verified original cinematic score:",name,duration_ms,"ms")
files["assets/axoria/sounds.json"]=json.dumps(story_defs).encode()
files["assets/minecraft/sounds.json"]=json.dumps(story_vanilla_defs).encode()
voice_resume_manifest.append("story.music.compat:3")
voice_resume_manifest.append("story.voice.compat:1")
voice_resume_property="voice_resume="+",".join(voice_resume_manifest)+"\n"

# Jones now uses MCCinema. Do not send the obsolete inventory video assets,
# even if an older source-pack.zip contains them. Keep video/hope.mp4 in Git
# for the server-side cinema downloader and preserve all other assets.
for path in list(files):
    if (path.startswith(("assets/axoria/textures/font/hope_video/","assets/axoria/textures/font/hope_shader/"))
        or path in ("assets/axoria/font/hope_video.json","assets/axoria/font/hope_shader.json",
                    "assets/axoria/sounds/video/hope.ogg")):
        del files[path]
sound_defs=json.loads(files["assets/axoria/sounds.json"])
# Include just the original soundtrack in the normal pack. MCCinema only
# needs to load its decoder pack, not a second audio pack during the cutscene.
sound_defs.pop("video.hope",None)
hope_source=Path("video/hope.mp4")
assert hope_source.is_file()
with tempfile.TemporaryDirectory() as hope_temp:
    hope_audio=Path(hope_temp)/"hope.ogg"
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(hope_source),
                    "-map","0:a:0","-vn","-ac","2","-c:a","libvorbis","-q:a","4",
                    str(hope_audio)],check=True)
    files["assets/axoria/sounds/video/hope.ogg"]=hope_audio.read_bytes()
sound_defs["video.hope"]={"sounds":[{"name":"axoria:video/hope","stream":True}]}
files["assets/axoria/sounds.json"]=json.dumps(sound_defs).encode()

# Event-only Warden shockwave: original vanilla particle silhouettes,
# recolored violet/pink and exposed as isolated item-display frames.
# The vanilla minecraft:sonic_boom particle and normal Wardens stay untouched.
_guardian_sonic_frames = ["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"]
for _frame_index, _encoded in enumerate(_guardian_sonic_frames):
    _frame = Image.open(BytesIO(base64.b64decode(_encoded))).convert("RGBA")
    if _frame.size != (32,32):
        raise ValueError("Invalid Guardian sonic boom frame")
    _pixels = []
    for _r,_g,_b,_a in _frame.getdata():
        # Preserve vanilla transparency and luminance pattern, swap hue.
        _v = max(_r,_g,_b)/255
        _pixels.append((int(94+161*_v),int(18+106*_v*_v),int(155+100*_v),_a) if _a else (0,0,0,0))
    _frame.putdata(_pixels)
    _out = BytesIO()
    _frame.save(_out,format="PNG",optimize=True)
    _key="guardian_live_sonic_"+str(_frame_index)
    files["assets/axoria/textures/item/"+_key+".png"]=_out.getvalue()
    files["assets/axoria/models/item/"+_key+".json"]=json.dumps({
        "parent":"minecraft:item/generated",
        "textures":{"layer0":"axoria:item/"+_key}
    },separators=(",",":")).encode()
    files["assets/axoria/items/"+_key+".json"]=json.dumps({
        "model":{"type":"minecraft:model","model":"axoria:item/"+_key}
    },separators=(",",":")).encode()
print("Verified 16 isolated violet/pink Guardian sonic boom frames")

# Guardian live-event soundtrack and nine exact owner-supplied recordings.
# Accept the prepared ZIP in the repository root or audio/, or the ten
# unpacked files directly under audio/. A missing source keeps old pack
# builds functional but never advertises a live soundtrack that isn't there.
live_hashes={
    "elder_live_01.ogg":"54f4fe8e07cb688e41696157ea7f616d6fb371fc750529ac18b6f94d96508ace",
    "elder_live_02.ogg":"76b92b7fdeef7fa2a69871fc656422b14227a2c5b456229b7837aa2bd6a11008",
    "elder_live_03.ogg":"90a700dd2ad8c3df4f970f652721d6173f6361b49260377eb905a1e075c09cd0",
    "gxdion_live_01.ogg":"f72a5b10969f47cfc2c7497d056fe30355cc9c1227a1884a27c87038619b1e2a",
    "gxdion_live_02.ogg":"84f40f1152cf73f8fc148b92f93828d8c4ce1cfa16b2ea358df9bd4c243e9f6a",
    "gxdion_live_03.ogg":"e6053de47b0068bee76f948fd03ff45a0229dd48c5815c52a8cb264a6630da34",
    "gxdion_live_04.ogg":"10f769a387992ec92ddf55ba08c9346e4b32361ab0b5abaca4ca5db06db5e7b3",
    "gxdion_live_05.ogg":"d18b3dd48865308697c0a1bda43c32b4d87a42e661783ee8bce15a3733c89bb9",
    "gxdion_live_06.ogg":"d004430f1473b4c42e284259d38fd8613c118fe0f0c5ebb9e0177489468d3ed3",
    "guardian_live_music.ogg":"293fd025eb844329fceeaeda704fd85f1fac381b665f355e80ffc9e3761817d6",
}
live_inputs={}
live_zip=next((p for p in (Path("Axoria_Guardian_Liveevent_Audio.zip"),
    Path("audio/Axoria_Guardian_Liveevent_Audio.zip")) if p.is_file()),None)
if live_zip:
    with zipfile.ZipFile(live_zip) as bundle:
        assert bundle.testzip() is None
        for member in bundle.namelist():
            name=Path(member).name
            if name in live_hashes:
                if name in live_inputs:raise ValueError("Duplicate live audio: "+name)
                live_inputs[name]=bundle.read(member)
else:
    for name in live_hashes:
        path=next((p for p in (Path("audio")/name,Path(name)) if p.is_file()),None)
        if path is not None:live_inputs[name]=path.read_bytes()

live_defs=json.loads(files["assets/axoria/sounds.json"])
# Source pack may contain stale IDs. Don't advertise old or partial versions.
for key in list(live_defs):
    if key.startswith("guardian.live."):del live_defs[key]
for key in list(files):
    if key.startswith("assets/axoria/sounds/guardian/live/"):del files[key]
guardian_live_audio=0
if live_inputs or live_zip:
    if set(live_inputs)!=set(live_hashes):
        raise ValueError("Missing Guardian live audio: "+str(sorted(set(live_hashes)-set(live_inputs))))
    for name,raw in live_inputs.items():
        if hashlib.sha256(raw).hexdigest()!=live_hashes[name]:
            raise ValueError("Unexpected Guardian live recording bytes: "+name)
        assert raw.startswith(b"OggS") and b"vorbis" in raw
    def add_live_audio(name,raw):
        assert vorbis_channels(raw)==2
        asset="guardian/live/"+name
        files["assets/axoria/sounds/"+asset+".ogg"]=raw
        live_defs["guardian.live."+name]={"sounds":[{"name":"axoria:"+asset,"stream":True}]}
    with tempfile.TemporaryDirectory() as temp:
        temp=Path(temp)
        for name,raw in live_inputs.items():
            if name=="guardian_live_music.ogg":continue
            source=temp/name
            source.write_bytes(raw)
            output=temp/"voice_stereo.ogg"
            # Keep dialogue non-positional and clearly above the soundtrack.
            # Loudness normalization handles quieter takes independently;
            # true-peak limiting leaves headroom for the in-game mixer.
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(source),
                            "-map","0:a:0","-vn","-af","loudnorm=I=-12:TP=-2:LRA=5",
                            "-ac","2","-ar","48000","-c:a","libvorbis",
                            "-q:a","5",str(output)],check=True)
            add_live_audio(Path(name).stem,output.read_bytes())
        music=temp/"guardian_live_music.ogg"
        music.write_bytes(live_inputs["guardian_live_music.ogg"])
        # Preserve the already mixed music (15s fade-in, 20s fade-out).
        # The world-switch now coincides with the impact at 229s.
        # Resume 0.6s later; the tightened finale ends at 270s.
        # Retain the original fade-in and add a new 15s fade-out.
        for start,end,key in ((0,229,"music_0"),(60,229,"music_60"),
                              (120,229,"music_120"),(180,229,"music_180"),
                              (229.6,270,"music_229")):
            output=temp/(key+".ogg")
            filters="volume=6dB"
            if key=="music_229":filters+=",afade=t=out:st=25.4:d=15"
            subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss",str(start),
                "-i",str(music),"-t",str(end-start),"-map","0:a:0","-vn",
                "-af",filters,"-ac","2","-c:a","libvorbis","-q:a","4",str(output)],check=True)
            add_live_audio(key,output.read_bytes())
    guardian_live_audio=1
    print("Verified 9 Guardian live dialogues and 5 synchronized music segments")
else:
    print("Guardian live audio source ZIP not uploaded yet; subtitles remain available.")
files["assets/axoria/sounds.json"]=json.dumps(live_defs).encode()

# Owner-supplied earthquake recording, trimmed to its audible first 12 seconds.
# Source is split into binary chunks for transport; validate the original encoded bytes.
quake_source_dir=Path(__file__).resolve().parent / "audio" / "earthquake_source"
quake_raw=b"".join((quake_source_dir / f"part_{i:02d}.bin").read_bytes() for i in range(5))
assert hashlib.sha256(quake_raw).hexdigest()=="8ef566748e47f0b668893be773a5ba9496752b940ffbd29f8cfbdf9f0872c1e3"
quake_defs=json.loads(files.get("assets/axoria/sounds.json",b"{}"))
with tempfile.TemporaryDirectory() as temp:
    temp=Path(temp)
    source=temp/"earthquake.opus"
    source.write_bytes(quake_raw)
    for stage,duration in enumerate((3,5,8,12),1):
        output=temp/f"stage_{stage}.ogg"
        subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",str(source),
            "-map","0:a:0","-t",str(duration),"-af",f"afade=t=in:d=0.15,afade=t=out:st={duration-0.5}:d=0.5",
            "-ac","2","-ar","44100","-c:a","libvorbis","-q:a","4",str(output)],check=True)
        raw=output.read_bytes()
        assert raw.startswith(b"OggS") and b"vorbis" in raw
        asset=f"guardian/earthquake_{stage}"
        files[f"assets/axoria/sounds/{asset}.ogg"]=raw
        quake_defs[f"guardian.earthquake_{stage}"]={"sounds":[{"name":"axoria:"+asset,"stream":True}]}
files["assets/axoria/sounds.json"]=json.dumps(quake_defs).encode()
files["credits/earthquake.txt"]=b"Realistic Earthquake Sound Effect [High Quality] - SoundEffectsFactory; owner-supplied recording, edited for Axoria."
print("Verified four Guardian earthquake audio stages.")

# Fifteen Endgame material families. All worn armor and inventory armor
# icons use the exact vanilla diamond pixel geometry and UVs, not leather.
# Only tagged Netherite items select these models; existing items are untouched.
ENDGAME_PALETTES=[
    ("cryonit",((19,53,95),(53,134,188),(123,218,250),(216,250,255))),
    ("floranit",((22,59,25),(47,130,45),(117,211,79),(210,255,162))),
    ("voltrium",((18,33,96),(42,80,209),(76,173,255),(255,237,103))),
    ("aurorium",((83,43,9),(155,102,19),(248,194,44),(255,248,172))),
    ("titanit",((26,30,38),(77,86,102),(158,174,188),(232,238,245))),
    ("infernite",((76,9,10),(167,30,16),(250,75,27),(255,196,93))),
    ("voidium",((15,9,31),(49,24,91),(111,54,164),(206,115,246))),
    ("sanguinit",((63,4,17),(143,11,40),(219,31,66),(255,135,150))),
    ("abyssit",((7,38,53),(17,92,112),(37,173,179),(137,244,227))),
    ("nekronit",((21,35,27),(43,91,51),(95,169,66),(203,240,143))),
    ("astralith",((19,15,66),(62,52,146),(115,113,224),(224,207,255))),
    ("celestium",((82,88,103),(156,174,195),(219,234,244),(255,255,255))),
    ("fortunium",((74,13,72),(164,31,148),(236,93,207),(255,210,239))),
    ("chronium",((69,42,16),(159,91,39),(221,161,75),(147,236,219))),
    ("draconium",((48,13,20),(126,25,56),(231,74,92),(255,185,132))),
]
endgame_parts=("helmet","chestplate","leggings","boots","pickaxe","axe","shovel","hoe","sword","ingot")
def endgame_tint(image,palette,tool=False):
    image=image.convert("RGBA")
    def colored(px):
        r,g,b,a=px
        if not a:return False
        return not tool or (r>=145 and g>=93 and r>g*1.12)
    values=[.2126*r+.7152*g+.0722*b for r,g,b,a in image.getdata() if colored((r,g,b,a))]
    if not values:raise ValueError("Missing colored pixels")
    lo,hi=min(values),max(values)
    def tint(px):
        r,g,b,a=px
        if not a:return (0,0,0,0)
        if not colored(px):return px
        v=max(0,min(1,(.2126*r+.7152*g+.0722*b-lo)/max(1,hi-lo)))*3
        i=min(2,int(v));f=v-i
        return tuple(round(palette[i][j]*(1-f)+palette[i+1][j]*f) for j in range(3))+(a,)
    image.putdata([tint(px) for px in image.getdata()])
    return image
def endgame_png(path,image,size):
    image=image.resize(size,Image.Resampling.NEAREST)
    assert image.getbbox() is not None
    data=BytesIO();image.save(data,format="PNG",optimize=True);files[path]=data.getvalue()
# Authentic 1.21.4 vanilla ore pixel geometry. Recolor only mineral pixels.
# Nether ores retain the original Ancient Debris side and end grain.
# Source: InventivetalentDev/minecraft-assets, 1.21.4 block textures.
endgame_ore_sources={
    "diamond":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQBAMAAADt3eJSAAAAHlBMVEXV//Z359GNrbGioqIe0NaPj49/f390dHQjlphnZ2fHnuD/AAAAiElEQVR42gVAMQrCMBR93sChg45WmgsI4lwQM4qShK5C3sdRoT9kLTi42SEtva3AR9GcogO1OC+LQpbzc84bwvlmHHyToMzFaCCi/Layyj3StbLGkujKvl5u8YCx9XmlDHiY6WWH+xGTXkrdzQlkdGH8eEg3hXVlA9zuq6e2IeTtfDRJQbIn6f6qxS+NaJn2aQAAAABJRU5ErkJggg==",
    "debris_side":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQBAMAAADt3eJSAAAAFVBMVEWVhn5+YFllR0BdNCxKLCNBHhUzGBAKcpvAAAAAdUlEQVR42gVAuRHCMBBcngJkD5BrD3K4lcnxyRSAjXMY0X8LDPy8PEe7OOjpGCwGXftsKkJQGhw9QnX4dSbMLWGVAtOHeVNLwfQl2WrF9HI3oMNpFm8kseadgjSsY9pWOvGelRengIPUZAl5E6WFCFq9P7DnH7+IF56stQIhAAAAAElFTkSuQmCC",
    "debris_top":"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQBAMAAADt3eJSAAAAFVBMVEWVhn5+YFllR0BdNCxKLCNBHhUzGBAKcpvAAAAAhElEQVR42g3GvRaCIAAG0A9LZiR1Dk85m3qa1SPNED8znIL3fwS904Vj4DINL8QyJwEygnG2u6wKDNmCb7vCf3Y+8RjwW/t7rcOZ57vUMWjYlrYqLBaSXh9ViBJN2WRnggStNcS8fED7ZJ2PZ6aRkWK6gTU+J7tRmAqk88rgexHdSog+AONGGxKM90UuAAAAAElFTkSuQmCC",
}
endgame_nether={"infernite","voidium","sanguinit","abyssit","nekronit","celestium","chronium","draconium"}
def recolor_ore(source,palette,nether=False):
    original=Image.open(BytesIO(base64.b64decode(endgame_ore_sources[source]))).convert("RGBA")
    assert original.size==(16,16)
    pixels=list(original.getdata())
    def mineral(px):
        r,g,b,a=px
        return bool(a and (r>=93 if nether else (g>r and b>r)))
    layer=Image.new("RGBA",original.size)
    layer.putdata([px if mineral(px) else (0,0,0,0) for px in pixels])
    colored=endgame_tint(layer,palette)
    return Image.alpha_composite(original,colored)
for index,(name,palette) in enumerate(ENDGAME_PALETTES):
    ore_name="endgame_ore_"+name
    if name in endgame_nether:
        ore=recolor_ore("debris_side",palette,True)
        top=recolor_ore("debris_top",palette,True)
        endgame_png("assets/axoria/textures/block/"+ore_name+"_top.png",top,(32,32))
        ore_model={"parent":"minecraft:block/cube_column","textures":{"side":"axoria:block/"+ore_name,"end":"axoria:block/"+ore_name+"_top"}}
    else:
        ore=recolor_ore("diamond",palette)
        ore_model={"parent":"minecraft:block/cube_all","textures":{"all":"axoria:block/"+ore_name}}
    endgame_png("assets/axoria/textures/block/"+ore_name+".png",ore,(32,32))
    files["assets/axoria/models/block/"+ore_name+".json"]=json.dumps(ore_model,separators=(",",":")).encode()
    files["assets/axoria/items/"+ore_name+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:block/"+ore_name}},separators=(",",":")).encode()
    armor="endgame_"+name
    for layer in ("humanoid","humanoid_leggings"):
        image=endgame_tint(Image.open(Path("diamond-vanilla")/(layer+".png")),palette)
        endgame_png("assets/axoria/textures/entity/equipment/"+layer+"/"+armor+".png",image,(256,128))
    files["assets/axoria/equipment/"+armor+".json"]=json.dumps({"layers":{
        "humanoid":[{"texture":"axoria:"+armor}],
        "humanoid_leggings":[{"texture":"axoria:"+armor}]
    }},separators=(",",":")).encode()
    for part_idx,part in enumerate(endgame_parts):
        key=armor+"_"+part
        if part_idx<4:
            image=endgame_tint(Image.open(Path("diamond-vanilla")/(part+".png")),palette)
        else:
            vanilla="gold_ingot" if part=="ingot" else "golden_"+part
            image=endgame_tint(Image.open(BytesIO(base64.b64decode(beta_vanilla[vanilla]))),palette,part!="ingot")
        endgame_png("assets/axoria/textures/item/"+key+".png",image,(128,128))
        files["assets/axoria/models/item/"+key+".json"]=json.dumps({
            "parent":"minecraft:item/generated" if part_idx<4 or part=="ingot" else "minecraft:item/handheld",
            "textures":{"layer0":"axoria:item/"+key}
        },separators=(",",":")).encode()
        files["assets/axoria/items/"+key+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/"+key}},separators=(",",":")).encode()
    template_key="endgame_"+name+"_template"
    template_img=endgame_tint(Image.open(BytesIO(base64.b64decode(beta_vanilla["netherite_upgrade_smithing_template"]))),palette)
    endgame_png("assets/axoria/textures/item/"+template_key+".png",template_img,(128,128))
    files["assets/axoria/models/item/"+template_key+".json"]=json.dumps({"parent":"minecraft:item/generated","textures":{"layer0":"axoria:item/"+template_key}},separators=(",",":")).encode()
    files["assets/axoria/items/"+template_key+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/"+template_key}},separators=(",",":")).encode()
for part_idx,part in enumerate(endgame_parts):
    vanilla="netherite_"+part
    path="assets/minecraft/items/"+vanilla+".json"
    fallback=json.loads(files[path])["model"] if path in files else {"type":"minecraft:model","model":"minecraft:item/"+vanilla}
    entries=[]
    for index,(name,_) in enumerate(ENDGAME_PALETTES):
        cmd=5000+index*16+part_idx
        entries.extend([{"threshold":cmd,"model":{"type":"minecraft:model","model":"axoria:item/endgame_"+name+"_"+part}},{"threshold":cmd+.5,"model":fallback}])
    files[path]=json.dumps({"model":{"type":"minecraft:range_dispatch","property":"minecraft:custom_model_data","index":0,"fallback":fallback,"entries":entries}},separators=(",",":")).encode()
assert len(ENDGAME_PALETTES)==15
assert len({hashlib.sha256(files["assets/axoria/textures/entity/equipment/humanoid/endgame_"+name+".png"]).hexdigest() for name,_ in ENDGAME_PALETTES})==15
print("Verified 15 diamond-derived armor sets, 135 gear icons, 15 ingot icons and 15 ore block models")

# Guardian countdown logo (supplied Axoria artwork, transparent, cropped and downsampled).
countdown_logo=base64.b64decode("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")
with Image.open(BytesIO(countdown_logo)) as logo:
    logo.load()
    assert logo.size==(192,71)
files["assets/axoria/textures/font/guardian_countdown.png"]=countdown_logo
files["assets/axoria/font/guardian_countdown.json"]=json.dumps({"providers":[{"type":"bitmap","file":"axoria:font/guardian_countdown.png","height":32,"ascent":27,"chars":["\ue900"]}]}).encode()

# Tutorial dungeon: owner-supplied 64x64 skin, and a hand-authored 16px crystal sprite.
with Image.open(Path("dungeon_npc_skin.webp")) as skin:
    assert skin.size == (64, 64)
    rgba = skin.convert("RGBA")
    rgba.info.clear()
    buf = BytesIO()
    rgba.save(buf, format="PNG", optimize=True)
    files["assets/axoria/textures/entity/player/wide/dungeon.png"] = buf.getvalue()

heal_sprite = [
    "................",
    ".......oo.......",
    "......ohho......",
    ".....ohwwho.....",
    "....ohw++hho....",
    "...ohw+++rrho...",
    "...oh++++rrdo...",
    "..oh++wwwrrddo..",
    "..oh+wwwwwrddo..",
    "...oh+wwrrddo...",
    "...ohrrrddddo...",
    "....odrrdddo....",
    ".....oddddo.....",
    "......oddo......",
    ".......oo.......",
    "................",
]
heal_colors = {"o":"#512735","h":"#fd9a9f","w":"#fff7dd","+":"#f55a66","r":"#c7344d","d":"#831e39"}
heal = Image.new("RGBA",(16,16))
for yy,row in enumerate(heal_sprite):
    assert len(row)==16
    for xx,pixel in enumerate(row):
        if pixel != ".": heal.putpixel((xx,yy),tuple(bytes.fromhex(heal_colors[pixel][1:]))+(255,))
buf=BytesIO()
heal.save(buf,format="PNG")
files["assets/axoria/textures/item/dungeon_heal.png"]=buf.getvalue()
files["assets/axoria/models/item/dungeon_heal.json"]=json.dumps({"parent":"minecraft:item/generated","textures":{"layer0":"axoria:item/dungeon_heal"}}).encode()
files["assets/axoria/items/dungeon_heal.json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/dungeon_heal"}}).encode()
# All rarity variants retain the exact original crystal silhouette and shading.
for rarity,palette in {
    "rare":{"o":"#172b58","h":"#91c7ff","w":"#edfaff","+":"#539cff","r":"#3066cb","d":"#203b87"},
    "epic":{"o":"#392052","h":"#d6a1ff","w":"#fff0ff","+":"#b16af0","r":"#813cc7","d":"#512580"},
    "legendary":{"o":"#603615","h":"#ffdc83","w":"#fff9de","+":"#ffb52e","r":"#e17b14","d":"#945011"},
    "mythic":{"o":"#5b204e","h":"#ffa8e6","w":"#fff0fa","+":"#ff62c5","r":"#d52f92","d":"#8f2065"},
}.items():
    name="dungeon_heal_"+rarity
    sprite=Image.new("RGBA",(16,16))
    for yy,row in enumerate(heal_sprite):
        for xx,pixel in enumerate(row):
            if pixel!=".": sprite.putpixel((xx,yy),tuple(bytes.fromhex(palette[pixel][1:]))+(255,))
    buf=BytesIO()
    sprite.save(buf,format="PNG")
    files["assets/axoria/textures/item/"+name+".png"]=buf.getvalue()
    files["assets/axoria/models/item/"+name+".json"]=json.dumps({"parent":"minecraft:item/generated","textures":{"layer0":"axoria:item/"+name}}).encode()
    files["assets/axoria/items/"+name+".json"]=json.dumps({"model":{"type":"minecraft:model","model":"axoria:item/"+name}}).encode()


# Boss-only recoloring of the original vanilla Breeze textures.
# Random Entity Textures is supported by ETF / OptiFine-compatible clients.
# No vanilla asset is overwritten: regular Breezes and clients without
# random-entity support retain the original renderer and texture.
import colorsys
dungeon_breeze_originals = {"breeze":"iVBORw0KGgoAAAANSUhEUgAAACAAAAAgBAMAAACBVGfHAAAAMFBMVEUAAADz9f/a3Or51WS/r8m1pcqrnMuVjdN6gsRsdqtXbJ0+XocyQlsrO1ImJi8ZGR3k4flAAAAAAXRSTlMAQObYZgAAAPdJREFUeNqFj81NxDAQRgcq2KUCtg7EzUkFiWnAP6IBj8Ud2SxXJHCunOx0EJfBHRpA2wErxhI4MgjxpJHnezO2ZCiIbuT7JWf4plNKOmfvq+CScff6flMFLYz+eNhXIdkoHo+HdWPgarh9+1gF5e5ByOsqKPOYgv+6T3M2KlUamgAayVEOneQa2RUqMJJpwzhSaaM0QvDOWmeds3fhyaGFKYUpUcWQYmkhxSnnNGc607yEGXJKz5c5v1yQLgPIP4Df9Au0iLnNjPWsFUL1jdAGVSMsIjbCe28bEekXjUhEIzIB/7DbQOHkbDW7DUXKldMtbM//euATo1J4Bg2umlIAAAAASUVORK5CYII=","breeze_wind":"iVBORw0KGgoAAAANSUhEUgAAAIAAAACACAMAAAD04JH5AAAAIVBMVEUAAADz9f/t8P/P0uXz9f/t8P/P0uW5vNHz9f/z9f/z9f+LMl1mAAAACnRSTlMAZ2dnhISEhKWvD8QLtQAAAVVJREFUeNrt1sF6gyAQRWHbFKLv/8KlFUGvjmL4wM35d5EB7owuMgAAAODr3PfK68/VKbk6urh46EGzlU7E6P14Rqt28+PCdPGAzpNIb8ikPeZdUiBnVqSTZB/T5BqtXUQdW8m1Wnk4dvu9vJLb+QEAwAd+Auec937zzCU+SAvJ5qdxcLCcUBompQnsKrFft3ZppPgk8jPdZzrvJF2TT2n3BqW5suG5hU+08GRASi7XWFm+y7Z8BgVfy1wHAABwwEV+7f3Pqo9iqdQerOq+jY5NFl7qJOo7MQr3Q4sPZYtFNjflssJpaPl+FqtB1aaTwdVwiQbvNeU714Zq/q8DTxtnfe9MrpbGI7rF9FArarTNq11Sjep2L63GW3dY/TczAAimIP8QUtJGvs0kiaYjusWkZUaW1qrvmbLyvssVHlOfe9oxS+1ounSnoelhAwAAAAAAwNN+AQu6I3LfkUmLAAAAAElFTkSuQmCC","breeze_eyes":"iVBORw0KGgoAAAANSUhEUgAAACAAAAAgBAMAAACBVGfHAAAAD1BMVEUAAADz9f/a3Or51WQrO1JYhjizAAAAAXRSTlMAQObYZgAAACpJREFUeNpjGHGA2YSBwdlghHhWUQBMMQohRBQFgFwhJDVMggyCCrgMAAD01wGqVD+vGgAAAABJRU5ErkJggg=="}
for layer, encoded in dungeon_breeze_originals.items():
    original = Image.open(BytesIO(base64.b64decode(encoded))).convert("RGBA")
    recolored = original.copy()
    for yy in range(original.height):
        for xx in range(original.width):
            r,g,b,a = original.getpixel((xx,yy))
            if not a:
                continue
            h,s,v = colorsys.rgb_to_hsv(r/255,g/255,b/255)
            # Retain exact silhouette, alpha and light/dark shading.
            # Warm gold highlights and deep amber shadows.
            if v < 0.12:
                continue
            warm = 0.055 + 0.085*v
            sat = max(s*0.85, 0.64 if layer != "breeze_eyes" else 0.48)
            rr,gg,bb = colorsys.hsv_to_rgb(warm,min(0.94,sat),v)
            recolored.putpixel((xx,yy),(round(rr*255),round(gg*255),round(bb*255),a))
    assert recolored.getchannel("A").tobytes() == original.getchannel("A").tobytes()
    buf=BytesIO()
    recolored.save(buf,format="PNG",optimize=True)
    # Item models use the block/item atlas. Keep original UV dimensions.
    files["assets/axoria/textures/item/dungeon_breeze/"+layer+".png"]=buf.getvalue()
    hurt = original.copy()
    for yy in range(original.height):
        for xx in range(original.width):
            r,g,b,a = original.getpixel((xx,yy))
            if a:
                v = max(r,g,b)/255
                hurt.putpixel((xx,yy),(round(100+155*v),round(15+35*v),round(15+35*v),a))
    buf_hurt=BytesIO()
    hurt.save(buf_hurt,format="PNG",optimize=True)
    files["assets/axoria/textures/item/dungeon_breeze/"+layer+"_hurt.png"]=buf_hurt.getvalue()
    files["assets/axoria/textures/entity/breeze/"+layer+"_boss.png"]=buf.getvalue()
    root="assets/minecraft/optifine/random/entity/breeze/"
    files.pop(root+layer+"2.png",None)
    files.pop(root+layer+".properties",None)

# Original Breeze proportions / box UV layout, converted to Java item
# cuboids. The plugin animates the head, three rods and three wind layers
# independently. Each part is centered on the item display origin (8,8,8).
def breeze_box(size, uv, texture, texture_size, offset=(0,0,0)):
    w,h,d=size
    u,v=uv
    tw,th=texture_size
    x,y,z=offset
    def face(a,b,c,e):
        assert 0<=min(a,c)<=max(a,c)<=tw and 0<=min(b,e)<=max(b,e)<=th
        return {"uv":[a*16/tw,b*16/th,c*16/tw,e*16/th],"texture":"#"+texture}
    return {"from":[8+x-w/2,8+y-h/2,8+z-d/2],
            "to":[8+x+w/2,8+y+h/2,8+z+d/2],
            "faces":{
                "north":face(u+d,v+d,u+d+w,v+d+h),
                "west":face(u,v+d,u+d,v+d+h),
                "east":face(u+d+w,v+d,u+2*d+w,v+d+h),
                "south":face(u+2*d+w,v+d,u+2*d+2*w,v+d+h),
                "up":face(u+d,v,u+d+w,v+d),
                "down":face(u+d+w,v+d,u+d+2*w,v)}}

def breeze_part(name, elements):
    model="axoria:item/dungeon_breeze/"+name
    textures={k:"axoria:item/dungeon_breeze/"+k for k in dungeon_breeze_originals}
    textures["particle"]=textures["breeze"]
    files["assets/axoria/models/item/dungeon_breeze/"+name+".json"]=json.dumps(
        {"ambientocclusion":False,"textures":textures,"elements":elements},separators=(",",":")).encode()
    files["assets/axoria/items/dungeon_breeze/"+name+".json"]=json.dumps(
        {"model":{"type":"minecraft:model","model":model}},separators=(",",":")).encode()
    hurt_textures={k:v+"_hurt" for k,v in textures.items()}
    files["assets/axoria/models/item/dungeon_breeze/"+name+"_hurt.json"]=json.dumps(
        {"ambientocclusion":False,"textures":hurt_textures,"elements":elements},separators=(",",":")).encode()
    files["assets/axoria/items/dungeon_breeze/"+name+"_hurt.json"]=json.dumps(
        {"model":{"type":"minecraft:model","model":model+"_hurt"}},separators=(",",":")).encode()

breeze_part("head",[
    breeze_box((8,8,8),(0,0),"breeze",(32,32)),
    breeze_box((10,3,4),(4,24),"breeze_eyes",(32,32),(0,-.5,-2.2)),
])
breeze_part("rod",[breeze_box((2,8,2),(0,17),"breeze",(32,32))])
breeze_part("wind_top",[
    breeze_box((18,8,18),(0,0),"breeze_wind",(128,128)),
    breeze_box((12,8,12),(6,6),"breeze_wind",(128,128)),
    breeze_box((5,8,5),(105,57),"breeze_wind",(128,128)),
])
breeze_part("wind_mid",[
    breeze_box((12,6,12),(74,28),"breeze_wind",(128,128)),
    breeze_box((8,6,8),(78,32),"breeze_wind",(128,128)),
    breeze_box((5,6,5),(49,71),"breeze_wind",(128,128)),
])
breeze_part("wind_bottom",[breeze_box((5,7,5),(1,83),"breeze_wind",(128,128))])
print("Verified 5 animated Breeze item models with original gold-orange UV textures")

from dungeon_party import add_party_hud
add_party_hud(files)
from vitals_hud import add_vitals_hud
add_vitals_hud(files)
from boss_vitals import add_boss_vitals
add_boss_vitals(files)
from quest_bars import add_quest_bars
add_quest_bars(files)

# Short dialogue and effects share the regular decoded-sound pool, rather
# than competing with long streaming songs/cinematics. Keep all identifiers
# and recordings identical; only the loading policy changes. Do not preload
# the hundreds of resume variants, which would waste client memory.
for namespace,prefix in (("axoria",""),("minecraft","axoria.")):
    definitions_path=f"assets/{namespace}/sounds.json"
    defs=json.loads(files[definitions_path])
    for event,definition in defs.items():
        name=event[len(prefix):] if event.startswith(prefix) else ""
        if not (name=="advent.santa_greeting" or name.startswith((
            "guardian.gxdion_quest_","story.voice.","tutorial.voice.","voice_resume.","guardian.earthquake_"
        )) or name in ("guardian.elder_intro","guardian.elder_death","pet.meaw.cry","pet.umbra.cry")
            or (name.startswith("guardian.live.") and not name.startswith("guardian.live.music_"))):
            continue
        for sound in definition["sounds"]:
            if not isinstance(sound,dict) or sound.get("type","file")!="file":continue
            ns,relative=sound["name"].split(":",1)
            asset=f"assets/{ns}/sounds/{relative}.ogg"
            assert asset in files and files[asset].startswith(b"OggS"),(event,asset)
            sound["stream"]=False
            if name=="advent.santa_greeting" or name.startswith("pet."):
                sound["preload"]=True
    files[definitions_path]=json.dumps(defs).encode()
print("Verified buffered dialogue and effects; long scores remain streamed.")

# The previous pack is used as input; remove any inherited vanilla override.
files.pop("assets/minecraft/items/trident.json",None)
assert "assets/minecraft/items/trident.json" not in files
for trident in ("abyss_dreizack","s1_elderdreizack"):
    assert json.loads(files["assets/axoria/items/"+trident+".json"])["model"]["model"]=="axoria:item/"+trident
    assert "assets/axoria/models/item/"+trident+".json" in files
print("Verified vanilla trident renderer is untouched; custom models are isolated.")

with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as result_zip:
    for path, content in files.items():
        result_zip.writestr(path, content)
sha = hashlib.sha1(out.read_bytes()).hexdigest()
Path("pack-info.properties").write_text(
    "url=https://raw.githubusercontent.com/GxdionSenpai/Axoria-Resourcepack/main/axoria-resourcepack.zip\n"
    + "sha1=" + sha + "\n"
    + voice_resume_property
    + "hope_audio=1\n"
    + "guardian_live_audio="+str(guardian_live_audio)+"\n"
    + "guardian_live_timing="+("2" if guardian_live_audio else "0")+"\n"
    + "endgame_gear=2\n"
    + "isolated_trident_models=1\n"
    + "guardian_countdown=1\n"
    + "guardian_earthquake_audio=1\n"
    + "santa_helmet=1\n"
    + "scoreboard_logo=1\n"
    + "dungeon_party_hud=1\n"
    + "vitals_hud=1\n"
    + "boss_vitals=1\n"
    + "quest_bars=1\n"
    + "story_skins=2\n"
    + "story_skin_variants=32\n"
    + "story_gendered_variants=64\n"
    + "dungeon_breeze_model=2\n"
)
print("Published SHA-1:", sha)
