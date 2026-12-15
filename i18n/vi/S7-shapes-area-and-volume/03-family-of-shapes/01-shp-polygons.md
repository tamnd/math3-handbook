---
title: Đa giác
source: content/S7-shapes-area-and-volume/03-family-of-shapes/01-shp-polygons.md
source_hash: "a659e18c"
translator: agent
reviewed_by: ""
---

Một hình tam giác, một hình vuông và con diều của Lan đều có các cạnh thẳng. Trong mục này, bạn tìm xem các hình đó có gì chung, và bạn đặt tên cho mỗi hình theo số cạnh của nó.

## Đa giác là gì?

Một **đa giác** là một hình phẳng, khép kín, tạo bởi các [[line-segment|đoạn thẳng]] là các cạnh của nó. Điểm mà hai cạnh gặp nhau là một góc của đa giác, còn gọi là một [[vertex-of-angle|đỉnh]]. Một hình là đa giác khi cả bốn điều sau đều đúng:

1. nó phẳng, như một hình vẽ trên trang giấy;
2. mọi cạnh của nó đều thẳng;
3. nó khép kín: bạn có thể đi vòng quanh nó và quay về chỗ xuất phát;
4. các cạnh của nó chỉ gặp nhau ở đầu mút, hai cạnh ở mỗi đỉnh.

Hãy kiểm tra sáu hình của @fig:shp-polygon-or-not bằng bốn điều này.

::: figure fig:shp-polygon-or-not {fig=s7-shp-polygon-or-not width=0.8}
Sáu hình. Những hình nào là đa giác?
:::

::: example ex:shp-which-polygons (Có phải đa giác không?)
Hãy nhìn @fig:shp-polygon-or-not. Hình A có năm cạnh thẳng, và nó khép kín, nên nó là một đa giác. Hình B không khép kín: hai đầu của nó không gặp nhau. Hình C trông giống một mũi tên. Nó có một chỗ lõm, nhưng bảy cạnh của nó đều thẳng, chúng chỉ gặp nhau ở đầu mút và hình khép kín. Vậy C là một đa giác. Hình D có một cạnh cong, nên nó không phải là đa giác. Hình E là một hình tam giác, nên nó là một đa giác. Ở hình F, hai cạnh cắt nhau ở giữa, nên F không phải là đa giác.
:::

## Tên gọi theo số cạnh

Ta đặt tên cho một đa giác theo số cạnh của nó. Một đa giác có ba cạnh là một hình tam giác. Một đa giác có bốn cạnh là một tứ giác. Mục 4 nói về các tứ giác. Một đa giác có năm cạnh là một **hình ngũ giác**. Một đa giác có sáu cạnh là một **hình lục giác**. Một đa giác có tám cạnh là một **hình bát giác**. @fig:shp-polygon-names cho thấy mỗi loại một đa giác.

::: figure fig:shp-polygon-names {fig=s7-shp-polygon-names width=0.85}
Các đa giác có 3, 4, 5, 6 và 8 cạnh. Một chấm đánh dấu mỗi đỉnh.
:::

Các tên này đến từ những từ cổ chỉ số. “Tam” là ba, “ngũ” là năm, “lục” là sáu và “bát” là tám.

::: proposition prop:shp-sides-corners (Cạnh và đỉnh)
Một đa giác có số đỉnh bằng số cạnh.
:::

::: proof (Vì sao lại như vậy)
Hãy đi vòng quanh đa giác và dừng lại ở mỗi đỉnh. Giữa hai đỉnh liền nhau, bạn đi dọc theo một cạnh. Khi quay về chỗ xuất phát, bạn đã đi dọc theo mỗi cạnh đúng một lần và dừng lại ở mỗi đỉnh đúng một lần. Vậy ứng với mỗi cạnh có một đỉnh, là đỉnh ở cuối cạnh đó. Hai số bằng nhau.
:::

Tên gọi chỉ cho bạn biết số cạnh. Một hình lục giác có thể dài hay ngắn, và thậm chí có thể có một chỗ lõm.

## Đa giác đều

Có những đa giác đặc biệt, vì mọi phần của chúng đều giống nhau. Một **đa giác đều** là một đa giác có mọi cạnh bằng nhau và mọi góc bằng nhau. Hình vuông là một đa giác đều có bốn cạnh. Một hình tam giác có ba cạnh bằng nhau là một đa giác đều có ba cạnh.

Để chỉ ra rằng hai cạnh bằng nhau, ta vẽ cùng một số gạch ngắn cắt ngang chúng. Các gạch này là các dấu bằng nhau. Để chỉ ra rằng hai góc bằng nhau, ta vẽ cùng một số cung trong chúng. @fig:shp-regular dùng các dấu này.

::: figure fig:shp-regular {fig=s7-shp-regular width=0.75}
(a) Một hình lục giác đều. (b) Một hình lục giác có các cạnh bằng nhau, nhưng các góc của nó không bằng nhau hết. (c) Một hình chữ nhật có các góc bằng nhau, nhưng các cạnh của nó không bằng nhau hết.
:::

::: pitfall pit:shp-two-things (Một đa giác đều cần hai điều)
Ben nhìn hình lục giác ở @fig:shp-regular (b) và nói: “Mọi cạnh của nó đều bằng nhau, nên nó là đa giác đều.” Nhưng có hai góc của nó nhỏ hơn bốn góc kia. Một đa giác đều cần các cạnh bằng nhau và cũng cần các góc bằng nhau. Hình chữ nhật ở (c) mắc lỗi ngược lại: bốn góc của nó bằng nhau, nhưng các cạnh thì không. Không hình nào trong hai hình này là đa giác đều.
:::

## Các góc của một đa giác đều

Ở Chương 2, bạn đã thấy rằng các góc của một hình tam giác cộng lại được $180^\circ$ (@prop:prot-triangle-sum) và các góc của một hình bốn cạnh cộng lại được $360^\circ$ (@prop:prot-four-sides). Ý tưởng đó cũng dùng được cho mọi đa giác không có chỗ lõm. Từ một đỉnh, hãy kẻ các đường thẳng tới mọi đỉnh không nằm cạnh nó. Các đường này cắt đa giác thành các hình tam giác. Một đa giác có 5 cạnh cho 3 hình tam giác, và một đa giác có 6 cạnh cho 4 hình tam giác. Lần nào số hình tam giác cũng ít hơn số cạnh là hai. Trong một đa giác đều, mọi góc đều bằng nhau, nên ta chia tổng cho số góc.

::: example ex:shp-regular-angles (Góc của một hình ngũ giác đều)
Một hình ngũ giác đều cho 3 hình tam giác, nên các góc của nó cộng lại được $3 \times 180 = 540$ độ. Mỗi góc trong năm góc của nó là $540 \div 5 = 108$ độ. Bảng sau cho biết các đa giác đều khác.
:::

| Đa giác đều | Số cạnh | Số hình tam giác | Tổng các góc | Mỗi góc |
|:--|--:|--:|--:|--:|
| hình tam giác | 3 | 1 | $180^\circ$ | $60^\circ$ |
| hình vuông | 4 | 2 | $360^\circ$ | $90^\circ$ |
| hình ngũ giác | 5 | 3 | $540^\circ$ | $108^\circ$ |
| hình lục giác | 6 | 4 | $720^\circ$ | $120^\circ$ |
| hình bát giác | 8 | 6 | $1080^\circ$ | $135^\circ$ |

Đa giác đều càng có nhiều cạnh thì mỗi góc càng lớn. Nhưng mỗi góc vẫn nhỏ hơn một góc bẹt $180^\circ$.

::: check chk:shp-polygons
1. Hình tròn có phải là đa giác không? Hãy nói vì sao.
2. Một đa giác có 8 đỉnh. Nó có bao nhiêu cạnh, và tên của nó là gì?
3. Một hình có bốn cạnh bằng nhau và bốn góc vuông. Nó có phải là đa giác đều không? Tên thường gọi của nó là gì?
:::
