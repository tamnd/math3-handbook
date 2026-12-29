---
title: "Bài tập"
source: content/G24-olympiad-geometry/08-complex-coordinates/exercises.md
source_hash: "050c5b13"
translator: agent
reviewed_by: ""
---

Trong mỗi chứng minh, hãy nêu cách chọn tọa độ, nói rõ vì sao mỗi mẫu số khác 0, và xem xét các trường hợp có các điểm trùng nhau.

::: exercise exr:cxg-translate {level=1}
Viết mỗi phát biểu thành một đẳng thức giữa các số phức. (a) $M$ là trung điểm của $AB$. (b) $AB \perp CD$. (c) $A$, $B$, $C$ thẳng hàng. (d) $ABCD$ là một hình bình hành. (e) $C$ là ảnh của điểm $A$ qua phép quay góc $90^\circ$ ngược chiều kim đồng hồ quanh $B$.
:::

::: exercise exr:cxg-translate-more {level=1}
Bây giờ cho $A$, $B$, $C$, $D$ là các điểm khác nhau của đường tròn đơn vị. Viết mỗi phát biểu thành một đẳng thức. (f) $AB \parallel CD$. (g) Tiếp tuyến tại $A$ song song với $BC$. (h) $Z$ nằm trên đường thẳng $AB$. (i) $AB$ là một đường kính. (j) $F$ là chân đường vuông góc kẻ từ $C$ đến $AB$.
:::

::: exercise exr:cxg-perpendicular-chords {level=1}
Cho $A$, $B$, $C$, $D$ là các điểm của đường tròn đơn vị với $A \ne B$ và $C \ne D$. Chứng minh rằng $AB \perp CD$ khi và chỉ khi $ab + cd = 0$.
:::

::: exercise exr:cxg-euler-line {level=1}
Cho $ABC$ là một tam giác trên đường tròn đơn vị, có trọng tâm $G$ và trực tâm $H$. Chứng minh rằng $O$, $G$, $H$ thẳng hàng và $\lvert OH \rvert = 3\lvert OG \rvert$. Khi nào ba điểm này trùng nhau?
:::

::: exercise exr:cxg-nine-point {level=2}
Cho $ABC$ là một tam giác trên đường tròn đơn vị. Dùng số phức để chứng minh rằng trung điểm của các cạnh, chân các đường cao và trung điểm của $AH$, $BH$, $CH$ đều cách $n = h/2$ một khoảng bằng $\tfrac12$.
:::

::: exercise exr:cxg-reflect-orthocentre {level=2}
Cho $ABC$ là một tam giác trên đường tròn đơn vị. Chứng minh rằng ảnh đối xứng của $H$ qua đường thẳng $BC$ là điểm $-bc/a$, và điểm này nằm trên đường tròn. Đây lại là @thm:cyq-reflect-orthocentre (a).
:::

::: exercise exr:cxg-polygon-product {level=2}
Cho $\zeta = e^{i360^\circ/n}$ với $n \ge 3$. Các điểm $1, \zeta, \dots, \zeta^{n-1}$ là các đỉnh của một đa giác đều. Chứng minh rằng với mọi $z$, tích các khoảng cách từ $z$ đến các đỉnh bằng $\lvert z^n - 1 \rvert$. Với $z$ trên đường tròn đơn vị, tìm giá trị lớn nhất và giá trị nhỏ nhất của tích này, và các điểm mà tại đó tích đạt các giá trị ấy.
:::

::: exercise exr:cxg-excentre {level=2}
Cho $u$, $v$, $w$ như trong @lem:cxg-square-roots. Chứng minh rằng tâm đường tròn bàng tiếp góc $A$, ký hiệu $I_a$, là điểm $uv + wu - vw$. Bạn được gì khi đổi dấu của $v$, hoặc của $w$?
:::

::: exercise exr:cxg-simson {level=3}
Cho $ABC$ là một tam giác trên đường tròn đơn vị, và cho $P$ là một điểm của đường tròn. Dùng @prop:cxg-foot để chứng minh rằng chân các đường vuông góc kẻ từ $P$ đến $BC$, $CA$, $AB$ thẳng hàng. Đây lại là @thm:tcc-simson.
:::

::: exercise exr:cxg-van-aubel {level=3}
Cho $A$, $B$, $C$, $D$ là bốn điểm với $A \ne B$, $B \ne C$, $C \ne D$, $D \ne A$. Trên mỗi mũi tên $A \to B$, $B \to C$, $C \to D$, $D \to A$, dựng một hình vuông ở phía bên phải của nó, và gọi $P$, $Q$, $R$, $S$ lần lượt là tâm của các hình vuông này. Chứng minh rằng $\lvert PR \rvert = \lvert QS \rvert$, và $PR \perp QS$ khi $P \ne R$. Bốn điểm không cần tạo thành một tứ giác lồi.
:::

::: exercise exr:cxg-ptolemy {level=3}
(a) Chứng minh đồng nhất thức $(a - b)(c - d) + (a - d)(b - c) = (a - c)(b - d)$. (b) Suy ra bất đẳng thức Ptolemy $\lvert AB \rvert\,\lvert CD \rvert + \lvert AD \rvert\,\lvert BC \rvert \ge \lvert AC \rvert\,\lvert BD \rvert$ cho bốn điểm khác nhau. (c) Chứng minh rằng khi dấu bằng xảy ra, bốn điểm cùng nằm trên một đường tròn hoặc thẳng hàng. So sánh với chứng minh của @thm:lgt-ptolemy.
:::

::: exercise exr:cxg-false-guess {level=3 compute=true}
Trên các cạnh $BC$, $CA$, $AB$ của tam giác $ABC$, dựng ra phía ngoài các hình vuông có tâm lần lượt là $P$, $Q$, $R$. Một phỏng đoán nói rằng tam giác $PQR$ đều. Kiểm tra phỏng đoán này bằng hàm `Worst` của gói `cxgeo`. Sau đó chứng minh rằng $\lvert AP \rvert = \lvert QR \rvert$ và $AP \perp QR$.
:::

::: exercise exr:cxg-newton-incentre {level=4}
Cho tứ giác $ABCD$ có một đường tròn nội tiếp tâm $I$. Chứng minh rằng $I$ nằm trên đường thẳng đi qua trung điểm của hai đường chéo $AC$ và $BD$, khi hai trung điểm này khác nhau. Khi không có hai cạnh nào song song, đường thẳng này là đường thẳng Newton của @thm:cev-newton-line. Hãy lấy đường tròn nội tiếp làm đường tròn đơn vị.
:::

::: exercise exr:cxg-touch-triangle {level=4}
Cho tam giác $ABC$ có đường tròn nội tiếp tiếp xúc với $BC$, $CA$, $AB$ lần lượt tại $X$, $Y$, $Z$. Chứng minh rằng tâm đường tròn nội tiếp $I$, tâm đường tròn ngoại tiếp $O$ và trực tâm của tam giác $XYZ$ thẳng hàng.
:::

::: exercise exr:cxg-imo1975 {level=4 source=imo1975}
Trên các cạnh của tam giác $ABC$, dựng ra phía ngoài các tam giác $ABR$, $BCP$, $CAQ$ sao cho $\angle CBP = \angle CAQ = 45^\circ$, $\angle BCP = \angle ACQ = 30^\circ$ và $\angle ABR = \angle BAR = 15^\circ$. Chứng minh rằng $\angle QRP = 90^\circ$ và $\lvert QR \rvert = \lvert RP \rvert$. (IMO 1975, Bài 3.)
:::

::: exercise exr:cxg-imo1986 {level=4 source=imo1986}
Cho một tam giác $A_1A_2A_3$ và một điểm $P_0$, và đặt $A_s = A_{s-3}$ với $s \ge 4$. Các điểm $P_1, P_2, \dots$ được dựng sao cho $P_{k+1}$ là ảnh của $P_k$ qua phép quay góc $120^\circ$ theo chiều kim đồng hồ quanh $A_{k+1}$. Chứng minh rằng nếu $P_{1986} = P_0$ thì tam giác $A_1A_2A_3$ là tam giác đều. (IMO 1986, Bài 2.)
:::

## Cùng trao đổi

1. Một người bạn nói rằng số phức chứng minh được mọi định lý của hình học phẳng, nên không cần các chương khác. Hãy dùng bài IMO 2020/1 và tâm đường tròn nội tiếp để trả lời.
2. Trong @lem:cxg-square-roots, khi chọn sai dấu, ta được một tâm đường tròn bàng tiếp. Đây là một khuyết điểm của phương pháp, hay nó nói lên một điều đúng về tâm đường tròn nội tiếp và các tâm đường tròn bàng tiếp?
