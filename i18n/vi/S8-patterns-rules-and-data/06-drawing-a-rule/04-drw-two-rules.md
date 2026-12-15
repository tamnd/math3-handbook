---
title: Hai quy tắc trên cùng một lưới
source: content/S8-patterns-rules-and-data/06-drawing-a-rule/04-drw-two-rules.md
source_hash: "2fe95d6a"
translator: agent
reviewed_by: ""
---

Thị trấn của Kim có hai hãng taxi. Hãng A lấy 5 nghìn đồng lúc lên xe và 1 nghìn đồng cho mỗi ki-lô-mét: $k + 5$. Hãng B lấy 1 nghìn đồng lúc lên xe và 3 nghìn đồng cho mỗi ki-lô-mét: $3k + 1$. Hãng nào rẻ hơn? Kim vẽ cả hai quy tắc trên cùng một lưới, như trong @fig:drw-two.

::: figure fig:drw-two {fig=s8-drw-two width=0.9}
Hãng A, $k + 5$, và hãng B, $3k + 1$, trên cùng một lưới. Hai đường thẳng cắt nhau ở $(2, 7)$: với 2 km, cả hai đều giá 7. Trước chỗ cắt nhau, B rẻ hơn; sau chỗ đó, A rẻ hơn.
:::

Với một chuyến đi ngắn, đường thẳng của B thấp hơn, nên hãng B rẻ hơn. Đường thẳng của B dốc hơn, vì nó leo lên 3 cho mỗi ki-lô-mét, còn đường thẳng của A leo lên 1. Vì vậy đường thẳng của B đuổi kịp đường thẳng của A và vượt qua nó. Chúng cắt nhau ở $(2, 7)$: với 2 km, cả hai hãng đều lấy 7. Với một chuyến đi dài hơn 2 km, hãng A rẻ hơn.

| km | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| A, $k + 5$ | 5 | 6 | 7 | 8 | 9 |
| B, $3k + 1$ | 1 | 4 | 7 | 10 | 13 |

Bảng cũng kể cùng một câu chuyện: hai hàng bằng nhau ở 2 km, và chúng đổi chỗ cho nhau sau đó.

::: example ex:drw-cheaper (Hãng nào rẻ hơn?)
Với 6 km, hãng A giá $6 + 5 = 11$ và hãng B giá $18 + 1 = 19$. A rẻ hơn 8. Trên đồ thị, khoảng cách giữa hai đường thẳng ở 6 km là 8.
:::

::: pitfall pit:drw-steeper (Dốc hơn không phải lúc nào cũng đắt hơn)
Ben nói: “Đường thẳng của B dốc hơn, nên hãng B luôn đắt hơn.” Với 1 km, B giá 4 còn A giá 6. Một đường thẳng dốc hơn thì leo nhanh hơn, nhưng nó có thể bắt đầu thấp hơn. Hãy so sánh độ cao của các đường thẳng ở đầu vào mà bạn muốn.
:::

::: check chk:drw-two-rules
1. Với những chuyến đi có số ki-lô-mét là số tự nhiên nào thì B rẻ hơn?
2. Vẽ các quy tắc $2n$ và $n + 4$ trên cùng một lưới. Các đường thẳng cắt nhau ở đâu?
3. Một hãng thứ ba, C, lấy 4 cho mỗi ki-lô-mét và không lấy gì lúc lên xe. Có lúc nào C rẻ hơn A không?
:::
