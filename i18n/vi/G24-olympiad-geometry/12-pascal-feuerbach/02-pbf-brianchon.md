---
title: "Định lý Brianchon"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/02-pbf-brianchon.md
source_hash: "967627ad"
translator: agent
reviewed_by: ""
---

Thay sáu điểm của định lý Pascal bằng sáu tiếp tuyến tại các điểm này. Giao điểm của các tiếp tuyến tạo thành một lục giác bao quanh đường tròn, và các đường đối cực của Chương 11 biến ba điểm của đường thẳng Pascal thành ba đường thẳng cùng đi qua một điểm.

## Sáu tiếp tuyến của một đường tròn

Cho $A$, $B$, $C$, $D$, $E$, $F$ là sáu điểm khác nhau của một đường tròn $\omega$ có tâm $O$. Gọi $a$, $b$, $c$, $d$, $e$, $f$ lần lượt là các tiếp tuyến tại những điểm này. Giả sử không có hai tiếp tuyến kề nhau nào trong danh sách này song song, tức là $a \nparallel b$, $b \nparallel c$, và cứ thế cho đến $f \nparallel a$. Đặt
$$ P_1 = a \cap b, \quad P_2 = b \cap c, \quad P_3 = c \cap d, \quad P_4 = d \cap e, \quad P_5 = e \cap f, \quad P_6 = f \cap a . $$
Lục giác $P_1 P_2 P_3 P_4 P_5 P_6$ *ngoại tiếp* $\omega$, và $P_1P_4$, $P_2P_5$, $P_3P_6$ là các *đường chéo* của nó. Các tiếp tuyến tại hai điểm song song khi và chỉ khi hai điểm này là hai đầu mút của một đường kính. Vậy không có cạnh nào trong các cạnh $AB$, $BC$, $\ldots$, $FA$ của lục giác $ABCDEF$ đi qua $O$. Phát biểu sau đây là **định lý Brianchon**.

::: theorem thm:pbf-brianchon (Định lý Brianchon) {lean="none: G24 không viết Lean; Mathlib không có định lý Brianchon"}
Với các giả thiết trên, các điểm $P_1, \ldots, P_6$ khác nhau, và ba đường chéo $P_1P_4$, $P_2P_5$, $P_3P_6$ là ba đường thẳng khác nhau. Chúng cùng đi qua một điểm hoặc song song với nhau.
:::

@fig:pbf-brianchon cho thấy sáu tiếp tuyến và giao điểm của các đường chéo.

::: figure fig:pbf-brianchon {fig=g24-pbf-brianchon width=0.55}
Sáu tiếp tuyến của $\omega$ tạo thành lục giác $P_1 \ldots P_6$. Ba đường chéo của nó cắt nhau tại $Q$, là cực của đường thẳng Pascal của $ABCDEF$.
:::

::: proof
*Các đỉnh là những cực.* Điểm $P_1$ nằm trên $a$, và $P_1 \ne A$, vì $b$ chỉ cắt $\omega$ tại $B$. Vậy $P_1$ nằm bên ngoài $\omega$, và các tiếp tuyến kẻ từ $P_1$ tiếp xúc với $\omega$ tại $A$ và $B$. Theo định lý La Hire (c) (@prop:plh-la-hire), đường đối cực của $P_1$ là đường thẳng $AB$. Tương tự, đường đối cực của $P_2, \ldots, P_6$ lần lượt là $BC$, $CD$, $DE$, $EF$, $FA$. Sáu đường thẳng này khác nhau theo (P1) của @sec:pbf-pascal, và một điểm chỉ có một đường đối cực. Vậy các điểm $P_1, \ldots, P_6$ khác nhau.

*Các đường chéo là những đường đối cực.* Hai đường thẳng $AB$ và $DE$ khác nhau. Nếu chúng cắt nhau tại $X$ thì $X \ne O$, vì $AB$ không đi qua $O$. Điểm $X$ nằm trên $AB$, đường đối cực của $P_1$, nên theo định lý La Hire (b), $P_1$ nằm trên đường đối cực của $X$. Với $P_4$ cũng vậy. Nếu $P_1 = P_4$ thì đường đối cực của điểm này vừa là $AB$ vừa là $DE$. Vậy $P_1 \ne P_4$, và $P_1P_4$ là đường đối cực của $X$. Nếu $AB \parallel DE$ thì $OP_1 \perp AB$ và $OP_4 \perp DE$, vì đường đối cực vuông góc với đường thẳng nối $O$ với cực của nó. Vậy $P_1P_4$ là đường thẳng đi qua $O$ và vuông góc với $AB$. Điều tương tự đúng với hai đường chéo còn lại. Ta cũng nhắc lại rằng không có đường đối cực nào đi qua $O$, và một đường thẳng đi qua $O$ thì không có cực.

*Định lý Pascal.* Gọi $X$, $Y$, $Z$ là các điểm trong @thm:pbf-pascal khi áp dụng cho lục giác $ABCDEF$. Khi ta đổi tên $A \to B \to \cdots \to F \to A$, các tên $P_1, \ldots, P_6$ thay đổi theo cùng cách đó, và ba đường chéo được giữ nguyên.

(a) Nếu không có hai cạnh đối nhau nào song song thì $X$, $Y$, $Z$ là các điểm khác nhau của một đường thẳng $p$, và các đường chéo là đường đối cực của chúng. Đây là các đường thẳng khác nhau, vì hai điểm khác nhau có hai đường đối cực khác nhau. Nếu $O$ không nằm trên $p$, gọi $Q$ là cực của $p$. Khi đó $X$ nằm trên đường đối cực của $Q$, nên theo định lý La Hire (b), $Q$ nằm trên đường đối cực của $X$. Tương tự, $Q$ nằm trên cả ba đường chéo. Nếu $O$ nằm trên $p$ thì đường đối cực của $X$ vuông góc với $OX$, tức là vuông góc với $p$. Vậy cả ba đường chéo vuông góc với $p$, và chúng song song với nhau.

(b) Nếu có đúng một cặp cạnh đối nhau song song, ta đổi tên các điểm sao cho $AB \parallel DE$. Khi đó $P_1P_4$ là đường thẳng $n$ đi qua $O$ và vuông góc với $AB$. Hai điểm $Y$ và $Z$ khác nhau, $YZ \parallel AB$, và $P_2P_5$, $P_3P_6$ lần lượt là đường đối cực của $Y$ và $Z$. Hai đường đối cực này khác nhau, và cả hai đều khác $n$, vì $n$ đi qua $O$. Nếu $O$ không nằm trên $YZ$ thì cực $Q$ của $YZ$ nằm trên cả hai đường đối cực. Điểm $Q$ cũng nằm trên đường vuông góc kẻ từ $O$ đến $YZ$, tức là nằm trên $n$. Nếu $O$ nằm trên $YZ$ thì cả hai đường đối cực vuông góc với $YZ$, nên cả ba đường chéo song song với nhau.

(c) Nếu cả ba cặp cạnh đối nhau song song thì cả ba đường chéo đi qua $O$. Chúng lần lượt vuông góc với $AB$, $BC$, $CD$, và ba đường thẳng này có phương khác nhau. Thật vậy, nếu $AB \parallel CD$ thì $DE \parallel CD$, nhưng hai đường thẳng này cắt nhau tại $D$.
:::

Với một lục giác đều tạo bởi các tiếp tuyến, ta có trường hợp (c), và các đường chéo cắt nhau tại $O$.

## Tứ giác ngoại tiếp một đường tròn

Khi hai trong sáu điểm trùng nhau, hai tiếp tuyến trở thành một. Ở đây ta không lấy giới hạn. Với bốn tiếp tuyến, phát biểu có một chứng minh trực tiếp và ngắn, dùng độ dài.

::: corollary cor:pbf-circumscribed (Tứ giác ngoại tiếp) {lean="none: G24 không viết Lean; Mathlib không có định lý Brianchon"}
Cho tứ giác lồi $P_1P_2P_3P_4$ có đường tròn nội tiếp $\omega$, tiếp xúc với $P_1P_2$ tại $L$, với $P_2P_3$ tại $M$, với $P_3P_4$ tại $N$ và với $P_4P_1$ tại $K$. Khi đó các đường thẳng $P_1P_3$, $P_2P_4$, $KM$ và $LN$ cùng đi qua một điểm.
:::

::: proof
Các tiếp điểm nằm bên trong các cạnh. Gọi $t_i$ là độ dài đoạn tiếp tuyến kẻ từ $P_i$, nên $\lvert P_1L \rvert = \lvert P_1K \rvert = t_1$, và cứ thế tiếp tục (@thm:cir-equal-tangents). Đường thẳng $LN$ chia tứ giác thành hai phần, một phần chứa $P_2$, $P_3$ và một phần chứa $P_4$, $P_1$. Vậy $P_1$ và $P_3$ nằm khác phía đối với $LN$, và $LN$ cắt đoạn thẳng $P_1P_3$ tại một điểm $Y$.

Phép đối xứng qua đường trung trực của $LN$ biến $\omega$ thành chính nó và đổi chỗ $L$ và $N$. Vậy nó đổi chỗ hai tiếp tuyến tại $L$ và tại $N$, và hai đường thẳng $P_1P_2$ và $P_3P_4$ tạo với $LN$ cùng một góc $\theta$. Do đó
$$ \frac{\lvert P_1Y \rvert}{\lvert YP_3 \rvert} = \frac{\operatorname{dist}(P_1, LN)}{\operatorname{dist}(P_3, LN)} = \frac{t_1 \sin\theta}{t_3 \sin\theta} = \frac{t_1}{t_3} . $$
Tương tự, hai điểm $P_1$ và $P_3$ nằm khác phía đối với $KM$, và $KM$ cắt $P_1P_3$ tại điểm có cùng tỉ số $t_1/t_3$, tức là tại $Y$. Trên đường chéo $P_2P_4$, cả hai đường thẳng $LN$ và $KM$ đi qua điểm $Y'$ có $\lvert P_2Y' \rvert / \lvert Y'P_4 \rvert = t_2/t_4$.

Hai đường thẳng $LN$ và $KM$ khác nhau, vì $KM$ chỉ cắt $\omega$ tại $K$ và $M$. Hai đường thẳng khác nhau có nhiều nhất một điểm chung, nên $Y = Y'$, và bốn đường thẳng đi qua $Y$.
:::

## Tâm đường tròn nội tiếp và đường thẳng Newton

Ta viết $[PQR]$ cho diện tích đại số của một tam giác (@def:cev-signed-area).

::: proposition prop:pbf-newton (Tâm đường tròn nội tiếp) {lean="none: G24 không viết Lean; chứng minh là một phép tính với diện tích đại số"}
Cho $ABCD$ là một tứ giác lồi có đường tròn nội tiếp với tâm $I$, và gọi $M$ và $N$ lần lượt là trung điểm của hai đường chéo $AC$ và $BD$.

(a) Nếu $ABCD$ không phải là hình bình hành thì $M \ne N$, và $I$ nằm trên đường thẳng $MN$. Khi không có hai cạnh nào song song, đây là đường thẳng Newton của @thm:cev-newton-line.

(b) Nếu $ABCD$ là hình bình hành thì nó là hình thoi, và $I = M = N$.
:::

::: proof
Với biểu thức ngoặc $[U, V]$ của Chương 4, $2[PAB] = [A - P, B - P] = [A, B] + [P, A - B]$. Vậy
$$ f(P) = [PAB] + [PCD] - [PBC] - [PDA] = c_0 + [P, w] , \qquad w = A - B + C - D , $$
với một hằng số $c_0$. Vì $M$ là trung điểm của $AC$ nên theo @lem:cev-signed-rules (b) và (e), $[MAB] = \tfrac12 [CAB] = [MBC]$ và $[MCD] = \tfrac12 [ACD] = [MDA]$, do đó $f(M) = 0$. Tương tự, $f(N) = 0$. Gọi $r$ là bán kính đường tròn nội tiếp, và giả sử $ABCD$ chạy ngược chiều kim đồng hồ. Khi đó $f(I) = \tfrac12 r \bigl( \lvert AB \rvert + \lvert CD \rvert - \lvert BC \rvert - \lvert DA \rvert \bigr)$. Mỗi cạnh là tổng của hai độ dài đoạn tiếp tuyến, nên cả hai tổng bằng $t_A + t_B + t_C + t_D$, và $f(I) = 0$. Nếu $ABCD$ chạy theo chiều ngược lại thì mọi dấu đều đổi.

Ta có $w = 0$ khi và chỉ khi $A + C = B + D$, tức là $M = N$, và điều này đúng khi và chỉ khi tứ giác là hình bình hành.

(a) Ở đây $w \ne 0$, nên các điểm có $f(P) = 0$ tạo thành một đường thẳng. Đường thẳng này chứa $M$, $N$ và $I$, và $M \ne N$.

(b) Các cạnh đối nhau của một hình bình hành bằng nhau, và theo trên, $\lvert AB \rvert + \lvert CD \rvert = \lvert BC \rvert + \lvert DA \rvert$. Vậy cả bốn cạnh bằng nhau. Hai tam giác $ABC$ và $ADC$ bằng nhau theo trường hợp c.c.c, nên $AC$ là đường phân giác của các góc tại $A$ và tại $C$. Tương tự, $BD$ là đường phân giác của các góc tại $B$ và $D$. Tâm $I$ nằm trên các đường phân giác này, nên $I$ là điểm chung $M = N$ của hai đường chéo.
:::

::: check chk:pbf-brianchon
1. Trong @thm:pbf-brianchon, vì sao không có cạnh nào của lục giác $ABCDEF$ đi qua $O$?
2. Các đường chéo của một lục giác đều tạo bởi các tiếp tuyến cắt nhau ở đâu, và đây là trường hợp nào của chứng minh?
3. Chứng minh của @prop:pbf-newton dùng đường tròn nội tiếp ở chỗ nào?
4. Một hình cánh diều lồi $ABCD$ với $\lvert AB \rvert = \lvert AD \rvert$ và $\lvert CB \rvert = \lvert CD \rvert$, không phải là hình thoi, có một đường tròn nội tiếp. Điểm $I$ nằm ở đâu trên đường thẳng Newton?
:::
