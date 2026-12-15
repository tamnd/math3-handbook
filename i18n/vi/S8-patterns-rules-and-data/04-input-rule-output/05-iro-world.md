---
title: Các quy tắc trong cuộc sống
source: content/S8-patterns-rules-and-data/04-input-rule-output/05-iro-world.md
source_hash: "ce443437"
translator: agent
reviewed_by: ""
---

Nhiều giá tiền theo một quy tắc có hai bước. Ở thị trấn của Lan, đi taxi mất 3 nghìn đồng lúc lên xe, và 2 nghìn đồng cho mỗi ki-lô-mét. @fig:iro-taxi cho thấy giá cước.

::: figure fig:iro-taxi {fig=s8-iro-taxi width=1}
Giá cước taxi: 3 lúc lên xe và 2 cho mỗi ki-lô-mét (nghìn đồng). Đầu vào là số ki-lô-mét, và đầu ra là giá cước.
:::

Quy tắc là “$\times 2$, rồi $+ 3$”, hay $2k + 3$ với $k$ là số ki-lô-mét. Một chuyến đi 4 km giá $2 \times 4 + 3 = 11$. Một chuyến đi 10 km giá 23.

::: example ex:iro-taxi-back (Bạn ấy đã đi bao xa?)
Kim trả 19 cho một chuyến taxi. Cho quy tắc chạy ngược: $19 - 3 = 16$, và $16 \div 2 = 8$. Bạn ấy đã đi 8 km.
:::

::: example ex:iro-cook (Thời gian nấu)
Một công thức nấu ăn ghi: nướng gà 40 phút cho mỗi ki-lô-gam, rồi thêm 20 phút nữa. Quy tắc là “$\times 40$, rồi $+ 20$”. Một con gà 2 kg được nướng trong $80 + 20 = 100$ phút.
:::

::: pitfall pit:iro-start (Quên giá lúc lên xe)
Ben nói: “1 km giá 2, nên 5 km giá 10.” Bạn ấy đã quên 3 lúc lên xe. Một chuyến đi 5 km giá $10 + 3 = 13$.
:::

## Trò chơi: Đoán quy tắc của tớ

Bạn cần giấy và bút chì, và hai người chơi hoặc hai đội.

1. Người ra quy tắc viết một quy tắc bí mật có một hoặc hai bước, chẳng hạn “$\times 3$, rồi $- 1$”, và giấu nó đi.
2. Người đoán nói một đầu vào. Người ra quy tắc viết đầu vào đó và đầu ra của nó vào một bảng, như trong @fig:iro-game.
3. Người đoán có thể xin thêm các đầu vào khác. Khi đã sẵn sàng, người đoán nói ra một quy tắc.
4. Để thử, người ra quy tắc đưa ra một đầu vào mới, và người đoán phải nói đầu ra của nó. Nếu nói đúng, người đoán thắng ván đó. Càng xin ít đầu vào thì càng giỏi.
5. Đổi vai, rồi chơi lại.

::: figure fig:iro-game {fig=s8-iro-game width=1}
Một ván “Đoán quy tắc của tớ”. Kim đã xin các đầu vào 1, 2 và 5. Quy tắc là gì? Đầu ra của 10 là bao nhiêu?
:::

::: check chk:iro-world
1. Trong ván chơi ở @fig:iro-game, quy tắc là gì? Đầu ra của 10 là bao nhiêu?
2. Một phòng tập lấy 10 nghìn đồng tiền đăng ký và 5 nghìn đồng cho mỗi lần tập. Hãy viết quy tắc, và tìm số tiền cho 6 lần tập.
3. Một chuyến đi bằng taxi của Lan giá 27. Chuyến đi đó dài bao xa?
:::
