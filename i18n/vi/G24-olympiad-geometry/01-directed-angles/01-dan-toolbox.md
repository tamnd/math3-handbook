---
title: "Kiến thức từ chương trình phổ thông"
source: content/G24-olympiad-geometry/01-directed-angles/01-dan-toolbox.md
source_hash: "40154d88"
translator: agent
reviewed_by: ""
---

Một bài toán hình học Olympic không cho bạn biết nó cần công cụ nào. Bạn nhìn hình vẽ, đoán một tính chất, rồi phải tìm định lý chứng minh được tính chất đó. Một chứng minh trong cuốn sách này dẫn định lý ấy bằng nhãn của nó, nên bạn phải biết mỗi kết quả nằm ở đâu và nói chính xác điều gì. Một định lý mà bạn quên mất một giả thiết là một định lý sai. Mục này tập hợp, thành năm nhóm, những kết quả của các cuốn S12, S14, S16, S19 và S23 mà cuốn sách này dùng nhiều nhất. Nhóm về các tâm của tam giác có thêm một bổ đề về chân các đường cao và một bài toán cho thấy cách dùng các kết quả.

Trong cuốn sách này, $\lvert AB \rvert$ là độ dài của đoạn thẳng $AB$, như trong G2. Ba bảng dưới đây dẫn mỗi kết quả đúng như phát biểu ở nơi chứa nó, nên chúng viết $AB$ cho độ dài, như S12 và S16. Các kết quả khác, chẳng hạn các tiên đề ở Chương 1 của S16, xuất hiện trong các chứng minh ở chỗ ta cần đến.

## Tam giác và đường thẳng song song

| Kết quả | Phát biểu ở nơi chứa nó | Nhãn |
| --- | --- | --- |
| c.g.c | Cho $ABC$ và $DEF$ là các tam giác với $AB = DE, \ AC = DF, \ \angle A = \angle D$. Khi đó $ABC \cong DEF$. | @thm:cng-sas |
| g.g | Nếu hai góc của một tam giác bằng hai góc của một tam giác khác, $\angle A = \angle D$ và $\angle B = \angle E$, thì $\triangle ABC \sim \triangle DEF$. | @thm:smr-aa |
| Tam giác cân | Một tam giác có hai cạnh bằng nhau khi và chỉ khi nó có hai góc bằng nhau. Hai góc bằng nhau đối diện với hai cạnh bằng nhau. | @cor:iso-iff |
| Tổng các góc | Trong mọi tam giác $ABC$, $\angle A + \angle B + \angle C = 180^\circ$. | @thm:asum-triangle-sum |
| Góc so le trong | Khi một cát tuyến cắt hai đường thẳng song song, các góc so le trong bằng nhau. | @thm:apl-alternate |
| Dấu hiệu song song | Một cát tuyến cắt hai đường thẳng khác nhau. Nếu hai góc so le trong bằng nhau thì hai đường thẳng đó song song. | @thm:apl-parallel-test |

Các cuốn sách đó còn cho các trường hợp bằng nhau g.c.g và c.c.c (@thm:cng-asa, @thm:cng-sss), các trường hợp đồng dạng c.g.c và c.c.c (@thm:smr-sas, @thm:smr-sss) và định lý góc ngoài (@thm:asum-exterior). Trường hợp g.g là công cụ bạn dùng nhiều nhất: hai cặp góc bằng nhau cho ba tỉ số cạnh bằng nhau.

## Đường tròn

| Kết quả | Phát biểu ở nơi chứa nó | Nhãn |
| --- | --- | --- |
| Góc nội tiếp | Cho $A$, $B$ và $C$ là ba điểm của đường tròn tâm $O$, và giả sử $O$ không nằm trên đường thẳng $AB$. (a) Nếu $C$ và $O$ nằm cùng phía đối với đường thẳng $AB$ thì $\angle ACB = \tfrac{1}{2} \angle AOB$. (b) Nếu $C$ và $O$ nằm khác phía đối với đường thẳng $AB$ thì $\angle ACB = 180^\circ - \tfrac{1}{2} \angle AOB$. Trong cả hai trường hợp, góc nội tiếp bằng nửa số đo của cung bị chắn. | @thm:cir-inscribed |
| Cùng chắn một cung | Cho $A$, $B$, $C$ và $D$ là bốn điểm của một đường tròn, với $C$ và $D$ nằm cùng phía đối với đường thẳng $AB$. Khi đó $\angle ACB = \angle ADB$. | @cor:cir-same-arc |
| Nửa đường tròn | (a) Nếu $AB$ là một đường kính của đường tròn và $C$ là một điểm khác của đường tròn thì $\angle ACB = 90^\circ$. (b) Ngược lại, nếu $\angle ACB = 90^\circ$ thì $C$ nằm trên đường tròn đường kính $AB$. | @cor:cir-semicircle |
| Tứ giác nội tiếp | Trong tứ giác nội tiếp $ABCD$, tổng hai góc đối bằng $180^\circ$: $\angle A + \angle C = 180^\circ$ và $\angle B + \angle D = 180^\circ$. | @thm:cir-cyclic |
| Định lý đảo | Nếu một tứ giác lồi $ABCD$ có $\angle A + \angle C = 180^\circ$ thì nó là tứ giác nội tiếp. | @thm:cir-cyclic-converse |
| Tiếp tuyến và bán kính | Cho $P$ là một điểm của đường tròn tâm $O$, và $\ell$ là một đường thẳng đi qua $P$. (a) Nếu $\ell \perp OP$ thì $\ell$ là tiếp tuyến của đường tròn tại $P$. (b) Nếu $\ell$ là tiếp tuyến của đường tròn tại $P$ thì $\ell \perp OP$. | @thm:cir-tangent-radius |
| Tiếp tuyến và dây cung | Cho $AB$ là một dây cung của một đường tròn và $T$ là một điểm của tiếp tuyến tại $A$ khác $A$. Cho $C$ là một điểm của đường tròn nằm khác phía với $T$ đối với đường thẳng $AB$. Khi đó $\angle TAB = \angle ACB$. | @thm:cir-tangent-chord |
| Ba điểm | Cho $A$, $B$ và $C$ là ba điểm không thẳng hàng. Có đúng một đường tròn đi qua $A$, $B$ và $C$. Tâm của nó là giao điểm của các đường trung trực của $AB$ và $BC$. | @prop:cir-three-points |

S16 cũng chứng minh rằng đường vuông góc kẻ từ tâm chia đôi dây cung (@thm:cir-chord-perp), cùng với định lý về hai dây cung cắt nhau (@thm:cir-intersecting-chords) và phương tích của một điểm (@prop:cir-power). Hãy đọc kỹ các giả thiết: @cor:cir-same-arc cần $C$ và $D$ nằm cùng phía đối với $AB$, còn @thm:cir-cyclic-converse cần một tứ giác lồi. Chính các điều kiện này làm cho bài toán mở đầu có nhiều hình vẽ, và @sec:dan-circle sẽ bỏ được chúng.

## Các tâm của tam giác

| Kết quả | Phát biểu ở nơi chứa nó | Nhãn |
| --- | --- | --- |
| Tâm đường tròn ngoại tiếp | Ba đường trung trực của ba cạnh của tam giác $ABC$ cùng đi qua một điểm $O$, và $OA = OB = OC$. Đó là điểm duy nhất cách đều $A$, $B$ và $C$. | @thm:ctr-circumcentre |
| Tâm đường tròn nội tiếp | Các tia phân giác của ba góc của tam giác $ABC$ cùng đi qua một điểm $I$ nằm bên trong tam giác. Chân $X$, $Y$, $Z$ của các đường vuông góc kẻ từ $I$ đến các đường thẳng $BC$, $CA$, $AB$ nằm trên các cạnh $BC$, $CA$, $AB$, và $IX = IY = IZ$. | @thm:ctr-incentre |
| Trực tâm | Ba đường cao của tam giác $ABC$ cùng đi qua một điểm $H$. | @thm:ctr-orthocentre |

S16 cũng chứng minh rằng ba đường trung tuyến cùng đi qua trọng tâm $G$ (@thm:ctr-centroid), và $O$, $G$, $H$ nằm trên đường thẳng Euler (@thm:ctr-euler-line). Trong chương này, $O$, $H$ và $I$ có nghĩa như trong bảng.

Nhiều chứng minh cần biết chân của một đường cao nằm ở đâu. Hình vẽ quen thuộc ở phổ thông đặt nó trên cạnh, nhưng điều này chỉ đúng với một số tam giác. Bổ đề sau cho biết chính xác khi nào điều đó đúng.

::: lemma lem:dan-foot (Chân đường cao) {lean="none: G24 không viết Lean; bổ đề là một phép tính với hai tích vô hướng"}
Cho $ABC$ là một tam giác, và gọi $D$ là chân đường vuông góc kẻ từ $A$ đến đường thẳng $BC$.

(a) Điểm $D$ nằm giữa $B$ và $C$ khi và chỉ khi hai góc tại $B$ và $C$ đều nhọn.

(b) Góc tại $B$ là góc tù khi và chỉ khi $B$ nằm giữa $D$ và $C$. Nó là góc vuông khi và chỉ khi $D = B$.
:::

::: proof
Lấy hệ tọa độ có gốc tại $D$, với trục $x$ nằm trên đường thẳng $BC$ và trục $y$ nằm trên đường thẳng đi qua $D$ và vuông góc với $BC$. Khi đó $A = (0, a)$ với $a \ne 0$, $B = (b, 0)$ và $C = (c, 0)$, và ta chọn chiều của trục $x$ sao cho $b < c$. Tại $B$, hai vectơ $\overrightarrow{BA} = (-b, a)$ và $\overrightarrow{BC} = (c - b, 0)$ có tích vô hướng $-b(c - b)$. Tại $C$, hai vectơ $\overrightarrow{CA} = (-c, a)$ và $\overrightarrow{CB} = (b - c, 0)$ có tích vô hướng $c(c - b)$.

Theo @thm:dot-cosine, mỗi tích vô hướng cùng dấu với côsin của góc tại đỉnh tương ứng. Một góc giữa $0^\circ$ và $180^\circ$ là góc nhọn, góc vuông hay góc tù khi và chỉ khi côsin của nó tương ứng là số dương, bằng $0$ hay là số âm. Vì $c - b > 0$, góc tại $B$ nhọn khi $b < 0$, vuông khi $b = 0$ và tù khi $b > 0$. Góc tại $C$ nhọn khi và chỉ khi $c > 0$.

(a) Điểm $D = (0, 0)$ nằm giữa $B$ và $C$ khi và chỉ khi $b < 0 < c$, tức là khi cả hai góc đều nhọn.

(b) Điểm $B$ nằm giữa $D$ và $C$ khi và chỉ khi $0 < b < c$, tức là khi $b > 0$. Còn $D = B$ khi và chỉ khi $b = 0$.
:::

Đổi tên các đỉnh trong bổ đề, ta được vị trí của chân hai đường cao còn lại.

::: example ex:dan-bhc (Góc tại trực tâm)
Tam giác $ABC$ có ba góc nhọn, và $H$ là trực tâm của nó. Chứng minh rằng $\angle BHC = 180^\circ - \angle A$.
:::

Chứng minh ở phổ thông lấy $E$ và $F$ là chân các đường cao kẻ từ $B$ và $C$. Tứ giác $AFHE$ có góc vuông tại $E$ và $F$, nên góc của nó tại $H$ là $180^\circ - \angle A$, và $\angle BHC$ là góc đối đỉnh với góc đó. Chứng minh này đọc các vị trí từ hình vẽ: $E$ nằm trên cạnh $CA$, $F$ nằm trên cạnh $AB$, $H$ nằm bên trong tam giác, tứ giác là tứ giác lồi. @lem:dan-foot chứng minh hai điều đầu, còn hai điều sau cần thêm lập luận. Với một tam giác có góc tù tại $B$, kết quả đổi thành $\angle BHC = \angle A$. Trong @sec:dan-lines, ta chứng minh một đẳng thức duy nhất giữa các góc định hướng cho mọi tam giác. Từ đẳng thức đó và một tính chất về hai phía của một đường thẳng, ta suy ra cả hai công thức (@ex:dan-orthocentre).

## Độ dài và diện tích

S12, S16 và S19 cho định lý Pythagore (@thm:pyth-theorem), định lý côsin (@thm:law-cosines) và định lý sin $a / \sin A = 2R$ (@thm:law-sines-circle). Các cuốn đó cũng cho các công thức diện tích $\tfrac12 bh$ (@thm:ara-triangle) và $\tfrac12 ab \sin C$ (@prop:law-area). Một đa giác lồi có chu vi $p$ và có một điểm bên trong cách mọi đường thẳng chứa cạnh của nó một khoảng $r$ thì có diện tích $\tfrac12 pr$ (@prop:ara-inradius).

## Tọa độ

Với một tam giác $ABC$, đặt $(p, q) = B - A$ và $(u, v) = C - A$. Khi đó diện tích của tam giác là $\tfrac12 \lvert pv - qu \rvert$ (@prop:cop-triangle-area). Góc nghiêng $\alpha$ của một đường thẳng, với $0^\circ \le \alpha < 180^\circ$, là góc quay ngược chiều kim đồng hồ từ chiều dương của trục $x$ đến phương của đường thẳng (@def:uci-inclination). Một đường thẳng không thẳng đứng có hệ số góc $\tan\alpha$ (@prop:uci-slope), và hệ số góc cho biết hai đường thẳng có song song hay không (@thm:ppl-parallel). Ta cũng dùng công thức khoảng cách (@thm:dist-formula) và tích vô hướng (@thm:dot-cosine, @cor:dot-perpendicular). Góc định hướng sẽ là hiệu của hai góc nghiêng.

::: check chk:dan-toolbox
1. Bạn muốn nói rằng hai góc cùng chắn một dây cung thì bằng nhau. Bạn dẫn nhãn nào, và phải kiểm tra điều gì về hai đỉnh của hai góc đó?
2. Đặt $B = (0, 0)$, $C = (14, 0)$ và $A = (5, 12)$. Kiểm tra rằng $\lvert AB \rvert = 13$, $\lvert BC \rvert = 14$ và $\lvert CA \rvert = 15$, rồi tìm tâm đường tròn ngoại tiếp $O$ và trực tâm $H$ của tam giác $ABC$.
3. Một tam giác có các cạnh $5$, $12$ và $13$. Tìm bán kính đường tròn nội tiếp và bán kính đường tròn ngoại tiếp của nó.
:::
