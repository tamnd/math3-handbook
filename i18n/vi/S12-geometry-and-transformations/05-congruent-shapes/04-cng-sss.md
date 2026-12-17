---
title: Ba cạnh, và những trường hợp không đúng
source: content/S12-geometry-and-transformations/05-congruent-shapes/04-cng-sss.md
source_hash: "89974e23"
translator: agent
reviewed_by: ""
---

Một tam giác gồm ba thanh giữ nguyên hình dạng, như phần mở đầu của chương này đã cho thấy. Ba cạnh xác định một tam giác. Ở đây ta chứng minh điều đó, và ta dùng nó để giải thích các phép dựng hình của Chương 3.

## Ba cạnh

::: theorem thm:cng-sss (Trường hợp c.c.c)
Cho $ABC$ và $DEF$ là các tam giác với
$$
AB = DE, \qquad BC = EF, \qquad CA = FD.
$$
Khi đó $ABC \cong DEF$.
:::

Khẳng định của @thm:cng-sss là **trường hợp bằng nhau cạnh cạnh cạnh**. Chứng minh của nó dùng @thm:cng-equidistant, nên nó đứng sau tam giác cân. @fig:cng-sss-proof cho thấy ý tưởng.

::: figure fig:cng-sss-proof {fig=s12-cng-sss-proof width=0.85}
(a) Hai tam giác có ba cặp cạnh bằng nhau. (b) Sau các phép biến đổi, $A$ nằm trên $D$ và $B$ nằm trên $E$. Nếu $C'$ không phải là $F$, đường thẳng $DE$ sẽ là đường trung trực của $C'F$, nhưng đường trung trực nét đứt không đi qua $D$ và $E$.
:::

::: proof
Thực hiện Bước 1 đến Bước 3 của chứng minh @thm:cng-sas. Các bước này chỉ dùng $AB = DE$. Bây giờ $A$ nằm trên $D$, $B$ nằm trên $E$, và $C$ ở tại một điểm $C'$ cùng phía với $F$ đối với đường thẳng $DE$. Các phép biến đổi giữ nguyên độ dài, nên
$$
DC' = AC = DF, \qquad EC' = BC = EF.
$$
Giả sử $C' \ne F$. Khi đó $D$ cách đều $C'$ và $F$, nên $D$ nằm trên đường trung trực của $C'F$, theo @thm:cng-equidistant. Tương tự, $E$ nằm trên nó. Hai điểm khác nhau xác định một đường thẳng, nên đường thẳng $DE$ là đường trung trực của $C'F$. Nhưng đoạn thẳng $C'F$ cắt đường trung trực của nó tại trung điểm, nên $C'$ và $F$ nằm ở hai phía đối nhau của đường thẳng $DE$. Điều này sai, nên $C' = F$. Như trong chứng minh của @thm:cng-sas, các phép biến đổi đưa $ABC$ chồng khít lên $DEF$.
:::

::: example ex:cng-rigid (Vì sao một khung tam giác giữ nguyên hình dạng)
Trong phần mở đầu của chương này, một khung gồm ba thanh giữ nguyên hình dạng, nhưng một khung gồm bốn thanh thì không. Hãy giải thích điều này bằng trường hợp c.c.c.

Bước 1. Các thanh cố định ba cạnh của tam giác. Mọi hình dạng mà khung có thể có đều có ba cạnh này.

Bước 2. Theo @thm:cng-sss, mọi hình dạng như vậy đều bằng hình dạng ban đầu. Vậy các góc không thể thay đổi, và khung giữ nguyên hình dạng.

Bước 3. Bốn cạnh không xác định một tứ giác. Hình vuông và hình thoi bị đẩy nghiêng của phần mở đầu có cùng bốn cạnh, nhưng các góc khác nhau. Một thanh thứ năm đặt dọc theo một đường chéo chia khung thành hai tam giác, và mỗi tam giác giữ nguyên hình dạng. Vì vậy người thợ đặt các thanh giằng chéo vào cổng và vào khung mái nhà.
:::

## Vì sao các phép dựng hình đúng

Chương 3 đã đưa ra một số phép dựng hình và hứa sẽ chứng minh chúng. Các trường hợp bằng nhau của chương này cho ta các chứng minh đó.

Phép sao chép một góc trong @ex:ruc-copy-angle tạo ra các tam giác $OAB$ và $PA'B'$ có cùng ba cạnh. Theo @thm:cng-sss, chúng bằng nhau, và theo @prop:cng-parts, góc tại $P$ bằng góc tại $O$. Điều này chứng minh @prop:ruc-copy-angle.

Tia phân giác trong @ex:ruc-angle-bisector tạo ra các tam giác $OAC$ và $OBC$ với $OA = OB$, $AC = BC$ và cạnh chung $OC$. Theo @thm:cng-sss, $OAC \cong OBC$, nên các góc $AOC$ và $BOC$ bằng nhau. Tia $OC$ chia đôi góc.

Đường trung trực trong @ex:ruc-perp-bisector cho hai điểm $P$ và $Q$, mỗi điểm cách đều $A$ và $B$. Theo @thm:cng-equidistant, cả hai đều nằm trên đường trung trực, nên đường thẳng $PQ$ là đường trung trực.

Cách tìm tâm của một phép quay ở @prop:mov-find-centre dựa trên @prop:ruc-equidistant. Bây giờ @thm:cng-equidistant chứng minh mệnh đề đó, nên cách làm này cũng được chứng minh.

## Những trường hợp không đúng

Ba yếu tố của một tam giác không phải lúc nào cũng xác định nó. @fig:cng-not-tests cho thấy hai trường hợp.

::: figure fig:cng-not-tests {fig=s12-cng-not-tests width=0.9}
(a) Hai tam giác có các góc $40^\circ$, $60^\circ$ và $80^\circ$, nhưng kích thước khác nhau. (b) Các tam giác $ABC$ và $ABC'$ có $AB = 6$, $\angle A = 30^\circ$ và $BC = BC' = 4$, nhưng chúng không bằng nhau.
:::

Ba góc bằng nhau không cho hai tam giác bằng nhau. Một bản sao phóng to của một tam giác có cùng các góc, nhưng các cạnh dài hơn. Chương 6 nghiên cứu những cặp như vậy, có cùng hình dạng nhưng không cùng kích thước.

Hai cạnh và một góc không xen giữa chúng không cho hai tam giác bằng nhau. Trong @fig:cng-not-tests (b), đường tròn tâm $B$ bán kính 4 cắt cạnh của góc tại $A$ ở hai điểm. Vậy có hai tam giác khác nhau có các yếu tố đã cho. Bạn đã gặp trường hợp này trong @fig:ruc-ssa.

Hai góc và một cạnh không xen giữa chúng thì cho hai tam giác bằng nhau. Theo @thm:asum-triangle-sum của Chương 2, ba góc của một tam giác có tổng bằng $180^\circ$. Vì vậy nếu hai góc của tam giác này bằng hai góc của tam giác kia, thì các góc thứ ba cũng bằng nhau. Khi đó cạnh đã cho nằm xen giữa hai cặp góc bằng nhau, và ta áp dụng được @thm:cng-asa. Ta gọi đây là trường hợp g.g.c.

::: pitfall pit:cng-ssa (c.c.g không phải là một trường hợp bằng nhau)
Một bạn học sinh thấy $AB = DE$, $BC = EF$ và $\angle A = \angle D$, và viết “hai tam giác bằng nhau theo trường hợp c.g.c”. Nhưng góc $A$ không nằm xen giữa các cạnh $AB$ và $BC$. Góc phải nằm ở đỉnh nơi hai cạnh đã cho gặp nhau.
:::

Bảng sau tóm tắt các trường hợp.

| Các yếu tố bằng nhau đã cho | Bằng nhau? | Lý do |
| --- | --- | --- |
| ba cạnh (c.c.c) | có | @thm:cng-sss |
| hai cạnh và góc xen giữa (c.g.c) | có | @thm:cng-sas |
| một cạnh và hai góc ở hai đầu của nó (g.c.g) | có | @thm:cng-asa |
| hai góc và một cạnh khác (g.g.c) | có | tổng các góc và g.c.g |
| ba góc (g.g.g) | không phải lúc nào cũng vậy | @fig:cng-not-tests (a) |
| hai cạnh và một góc khác (c.c.g) | không phải lúc nào cũng vậy | @fig:cng-not-tests (b) |

::: check chk:cng-sss
1. Hai tam giác có các cạnh 5, 6 và 7. Chúng có bằng nhau không? Trường hợp nào áp dụng được?
2. Trong các tam giác $ABC$ và $DEF$, $\angle A = \angle D = 50^\circ$, $\angle B = \angle E = 70^\circ$ và $BC = EF$. Chúng có bằng nhau không? Vì sao?
3. Hãy vẽ hai tam giác có các góc $90^\circ$, $45^\circ$ và $45^\circ$ mà không bằng nhau.
:::
