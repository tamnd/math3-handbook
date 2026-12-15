---
title: Nối các điểm hay không?
source: content/S8-patterns-rules-and-data/06-drawing-a-rule/05-drw-join.md
source_hash: "625d10f7"
translator: agent
reviewed_by: ""
---

Các điểm của các que nằm trên một đường thẳng. Nhưng Kim không nối chúng. Bạn không thể xếp 2.5 hình vuông bằng que, nên không có điểm nào giữa $(2, 7)$ và $(3, 10)$. Quy tắc chỉ có nghĩa với số hình vuông là số tự nhiên.

Taxi thì khác. Một chuyến đi có thể dài 2.5 km, và nó có giá cước. Vì vậy mọi điểm của đường thẳng giữa các chấm đều có nghĩa. Với taxi, Lan nối các điểm bằng một đường thẳng.

::: example ex:drw-candle (Một cây nến cháy dần)
Một cây nến cao 20 cm. Mỗi giờ cháy, nó ngắn đi 2 cm. Sau $h$ giờ, nó cao $20 - 2h$ cm. Mỗi bậc đi sang ngang 1 và xuống 2, nên đường thẳng đi xuống về phía bên phải. Cây nến cháy ở mọi lúc, và sau 1.5 giờ nó cao 17 cm. Vì vậy các điểm được nối lại, như trong @fig:drw-join (b).
:::

::: figure fig:drw-join {fig=s8-drw-join width=1}
(a) Số que của các hàng hình vuông: các điểm để rời, vì không có nửa hình vuông. (b) Một cây nến cao 20 cm, mỗi giờ cháy 2 cm: các điểm được nối lại, vì cây nến có một chiều cao ở mọi lúc.
:::

Hãy hỏi: “Một số nằm giữa hai đầu vào có nghĩa không?” Nếu có, hãy nối các điểm. Nếu chỉ các số tự nhiên mới có nghĩa, chẳng hạn số người, số vé hay số hình vuông, hãy để các điểm rời nhau.

::: pitfall pit:drw-join-all (Lần nào cũng nối)
Ben nối các điểm của giá vé xe buýt: 1 vé giá 3, 2 vé giá 6. Đường thẳng của bạn ấy nói rằng 1.5 vé giá 4.5. Không ai bán nửa cái vé. Hãy để các điểm rời nhau.
:::

## Trò chơi: Gọi tên đường thẳng của tớ

Bạn cần giấy kẻ ô vuông, một cái thước và một cái bút chì, và hai người chơi.

1. Mỗi người chơi vẽ một lưới từ 0 đến 10 theo chiều ngang và từ 0 đến 20 theo chiều lên, với bước là 2 theo chiều lên.
2. Người chơi thứ nhất kẻ một đường thẳng bắt đầu ở một số tự nhiên trên trục đi lên và leo lên một số ô tự nhiên cho mỗi 1 sang ngang. Người đó không nói quy tắc của đường thẳng. @fig:drw-game cho thấy một đường thẳng như thế.
3. Người chơi thứ hai phải gọi tên quy tắc của đường thẳng, ở dạng “$\times d$, rồi $+ c$”. Người đó được hỏi một điểm: “Đầu ra ứng với 4 là bao nhiêu?”
4. Thử quy tắc trên hai điểm của đường thẳng. Nếu quy tắc hợp, người đoán thắng ván đó. Rồi đổi vai.

::: figure fig:drw-game {fig=s8-drw-game width=0.8}
Một ván “Gọi tên đường thẳng của tớ”. Đường thẳng gặp trục đi lên ở 3, và người đoán đã hỏi đầu ra ứng với 4, là 15. Quy tắc là gì?
:::

::: check chk:drw-join
1. Nối hay không? (a) Giá tiền của 1, 2 hoặc 3 vé xem phim. (b) Nước trong một bồn tắm được đổ đầy 10 lít mỗi phút. (c) Số chân của 1, 2 hoặc 3 con chó.
2. Sau bao nhiêu giờ thì cây nến ở @ex:drw-candle cao 12 cm? Khi nào nó cháy hết?
3. Trong ván chơi ở @fig:drw-game, quy tắc là gì?
:::
