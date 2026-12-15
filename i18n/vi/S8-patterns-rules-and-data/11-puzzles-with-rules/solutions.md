---
title: "Lời giải"
source: content/S8-patterns-rules-and-data/11-puzzles-with-rules/solutions.md
source_hash: "5c13a42a"
translator: agent
reviewed_by: ""
---

::: answer chk:pzr-squares
1. Mỗi đường có 3 số, nên mỗi tổng tăng thêm 30: $15 + 30 = 45$.
2. $2 + 3 + \dots + 10 = 54$, và $54 \div 3 = 18$. Số ở giữa $m$ cho $54 + 3 \times m = 4 \times 18 = 72$, nên $3 \times m = 18$ và $m = 6$.
3. Không. @prop:pzr-fifteen cho thấy số ở giữa luôn là 5.
:::

::: answer chk:pzr-handshakes
1. $10 \times 9 \div 2 = 45$.
2. Mỗi trận đấu là một “cái bắt tay” của hai đội: $8 \times 7 \div 2 = 28$ trận.
3. 7 người: $7 \times 6 \div 2 = 21$.
:::

::: answer chk:pzr-tricks
1. 17, 34, 30, 15, và $15 - 12 = 3$.
2. Số của chính bạn: $n + 3$, rồi $2 \times n + 6$, rồi $2 \times n$, rồi $n$.
3. Đổi “Trừ đi 4” thành “Trừ đi 2”. Khi đó bạn được $2 \times n + 8$, rồi $n + 4$, và kết quả là 4. Những thay đổi khác cũng được.
:::

::: answer chk:pzr-towers
1. Nhân đôi 63 rồi cộng 1: $2 \times 63 + 1 = 127$ lần chuyển.
2. Một lần: nó đi từ cọc A sang cọc C khi 3 đĩa nhỏ hơn nằm ở cọc B.
3. Ở các lần chuyển lẻ 1, 3, 5, 7, 9, 11, 13 và 15.
:::

::: answer chk:pzr-backwards
1. “16, 17”. Kim nói số thắng 17.
2. Làm ngược theo các bước 3: 21, 18, 15, 12, 9, 6 và 3. Người chơi thứ nhất không thể nói 3, nên người chơi thứ hai thắng.
3. Làm ngược theo các bước 4: 30, 26, 22, 18, 14, 10, 6 và 2. Hãy chơi trước và nói “1, 2”.
:::

::: solution exr:pzr-fill-a
Các hàng là 8, 1, 6, rồi 3, 5, 7, rồi 4, 9, 2. Hàng trên cần $15 - 8 - 6 = 1$. Các ô đối diện nhau qua ô giữa cộng lại được 10, nên 9 nằm ở ô giữa hàng dưới và 4 ở góc dưới bên trái. Hàng giữa có 3 và 7.
:::

::: solution exr:pzr-fill-b
Tổng là 18, và số ở giữa là 6 (@chk:pzr-squares). Các hàng là 9, 2, 7, rồi 4, 6, 8, rồi 5, 10, 3. Các ô đối diện nhau qua ô giữa cộng lại được $18 - 6 = 12$.
:::

::: solution exr:pzr-test
Không. Các hàng và các cột có tổng bằng 15. Nhưng các đường chéo có tổng bằng $3 + 9 + 6 = 18$ và $7 + 9 + 8 = 24$.
:::

::: solution exr:pzr-double
Có. Tổng của mỗi đường cũng được nhân đôi, nên mỗi đường có tổng bằng 30.
:::

::: solution exr:pzr-six
$6 \times 5 \div 2 = 15$ và $12 \times 11 \div 2 = 66$.
:::

::: solution exr:pzr-chess
$9 \times 8 \div 2 = 36$ ván cờ.
:::

::: solution exr:pzr-hexagon
15 đoạn thẳng, như với 6 người. 6 đoạn là cạnh, và $15 - 6 = 9$ đoạn đi ngang qua hình.
:::

::: solution exr:pzr-glasses
Hãy thử với bảng: 6 vị khách có 15 lần cụng ly, 7 vị khách có 21, 8 vị khách có 28. Vậy có 8 vị khách.
:::

::: solution exr:pzr-twenty
$20 + 5 = 25$, $25 \times 2 = 50$, $50 - 4 = 46$, $46 \div 2 = 23$, và $23 - 20 = 3$.
:::

::: solution exr:pzr-four
$n$, rồi $2 \times n$, rồi $2 \times n + 8$, rồi $n + 4$, và rồi 4.
:::

::: solution exr:pzr-ten
Chẳng hạn: nghĩ một số, cộng 10, nhân đôi, chia đôi, và trừ đi số của bạn. Với một chữ cái: $n + 10$, rồi $2 \times n + 20$, rồi $n + 10$, rồi 10.
:::

::: solution exr:pzr-eight
5 đĩa: 31 lần chuyển. 8 đĩa: $2 \times 2 \times \dots \times 2 - 1 = 256 - 1 = 255$ lần chuyển, tức là 255 giây. 4 phút là 240 giây, nên có, câu đố mất hơn 4 phút một chút.
:::

::: solution exr:pzr-small
5 đĩa cần 31 lần chuyển. Các lần chuyển lẻ là 1, 3, 5, cho đến 31: có 16 lần như vậy.
:::

::: solution exr:pzr-pile
Hãy làm ngược. Nếu bạn để lại 3 thẻ, người chơi kia lấy 1 hoặc 2 thẻ, và bạn lấy phần còn lại. Vậy hãy để lại 3, 6 hoặc 9 thẻ. Hãy chơi trước, và lấy 1 thẻ để còn lại 9.
:::

::: solution exr:pzr-to-21
Trong một vòng, hai người chơi luôn có thể cùng nhau nói 5 số. Làm ngược theo các bước 5: 21, 16, 11, 6 và 1. Hãy chơi trước và nói 1.
:::
