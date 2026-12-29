---
title: "Bài tập"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/exercises.md
source_hash: "41729543"
translator: agent
reviewed_by: ""
---

Trong @exr:pbf-polar-pascal và @exr:pbf-four-tangents, $\omega$ là một đường tròn có tâm $O$, như trong @sec:pbf-brianchon. Trong các bài tập về một tam giác $ABC$, các chữ cái có nghĩa như trong @sec:pbf-feuerbach, với đường tròn ngoại tiếp $\Gamma$ và trực tâm $H$. Mười bài tập cuối thuộc nhiều dạng trộn lẫn, và đề bài không nói cần dùng công cụ nào.

::: exercise exr:pbf-menelaus {level=3}
Chứng minh @thm:pbf-pascal (a) bằng định lý Menelaus khi các đường thẳng $AB$, $CD$, $EF$ tạo thành một tam giác $PQR$, với $P = AB \cap CD$, $Q = CD \cap EF$ và $R = EF \cap AB$. Áp dụng @thm:cev-menelaus cho $PQR$ và lần lượt từng đường thẳng $DE$, $BC$, $FA$. Nhân ba tích với nhau, và dùng phương tích của $P$, $Q$, $R$.
:::

::: exercise exr:pbf-three-tangents {level=2}
Cho $ABC$ là một tam giác với $b \ne c$, và giả sử tiếp tuyến của $\Gamma$ tại $A$ cắt $BC$ tại $X$. Chứng minh rằng $\lvert XB \rvert / \lvert XC \rvert = c^2/b^2$. Từ đó suy ra rằng nếu $a$, $b$, $c$ khác nhau thì các tiếp tuyến tại $A$, $B$, $C$ cắt các đường thẳng chứa cạnh đối diện tại ba điểm của một đường thẳng.
:::

::: exercise exr:pbf-conic {level=2}
Định lý Pascal đúng với sáu điểm của một đường elip, một đường parabol hoặc một đường hypebol, được gọi chung là các *đường cônic*; sách này chỉ nêu tên các đường ấy. Hãy chứng minh định lý cho đường elip $x^2/p^2 + y^2/q^2 = 1$ bằng ánh xạ $\varphi(x, y) = (x, qy/p)$, biến đường tròn $x^2 + y^2 = p^2$ thành đường elip này.
:::

::: exercise exr:pbf-polar-pascal {level=3}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của $\omega$. Hai đường thẳng $AB$ và $CD$ không đi qua $O$ và cắt nhau tại $P$. Giả sử $AD$ và $BC$ cắt nhau tại $X$, còn $AC$ và $BD$ cắt nhau tại $Y$. Các tiếp tuyến tại $A$ và $B$ cắt nhau tại $U$, và các tiếp tuyến tại $C$ và $D$ cắt nhau tại $V$. Dùng @ex:pbf-tangents hai lần để chỉ ra rằng $U$, $V$, $X$, $Y$ nằm trên một đường thẳng. Chứng minh rằng đường thẳng này là đường đối cực của $P$.
:::

::: exercise exr:pbf-four-tangents {level=3}
Một tứ giác lồi $ABCD$ có đường tròn nội tiếp $\omega$, tiếp xúc với $AB$, $BC$, $CD$, $DA$ lần lượt tại $K$, $L$, $M$, $N$. Hai đường thẳng $KL$ và $MN$ cắt nhau tại $X$. Chứng minh rằng $X$ nằm trên đường thẳng $AC$. Dùng @ex:pbf-tangents hai lần.
:::

::: exercise exr:pbf-distance {level=3}
Bài tập này tìm các khoảng cách trong @thm:pbf-feuerbach bằng tọa độ.

(a) Chỉ ra rằng $a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) = abc - 8(s - a)(s - b)(s - c)$.

(b) Dùng chứng minh của @prop:bry-incircle-nine-point tại $I = \tfrac{1}{2s}(a, b, c)$, diện tích $K = rs = abc/(4R)$ và công thức Heron (@exr:tcc-heron). Chỉ ra rằng $\operatorname{pow}(I, \nu) = r^2 - Rr$, và suy ra $\lvert NI \rvert = \tfrac12 R - r$.

(c) Phương tích của $A$, $B$, $C$ đối với $\omega_a$ lần lượt là $s^2$, $(s - c)^2$, $(s - b)^2$. Tương tự, chỉ ra rằng $\operatorname{pow}(I_a, \nu) = r_a^2 + Rr_a$, và suy ra $\lvert NI_a \rvert = \tfrac12 R + r_a$.
:::

::: exercise exr:pbf-four-points {level=2}
Cho $a = 14$, $b = 15$, $c = 13$. Tìm $F_a$, và các điểm $F_b$ và $F_c$ mà tại đó $\nu$ tiếp xúc với các đường tròn bàng tiếp góc $B$ và góc $C$. Dùng @eq:bry-circle để kiểm tra rằng $F$ nằm trên $\nu$. Những điểm nào trong bốn điểm này nằm bên trong tam giác?
:::

::: exercise exr:pbf-simson {level=2}
Cho $ABC$ là một tam giác không đều, và đặt $P = 2F - H$, nên $F$ là trung điểm của $HP$. Chứng minh rằng $P$ nằm trên $\Gamma$. Nếu $P$ không phải là đỉnh, chứng minh rằng đường thẳng Simson của $P$ đi qua $F$. Chứng minh điều tương tự cho $F_a$.
:::

::: exercise exr:pbf-pappus-ratios {level=2}
Hai đường thẳng cắt nhau tại $O$. Các điểm $A$, $C$, $E$ của đường thẳng thứ nhất và $B$, $D$, $F$ của đường thẳng thứ hai khác nhau, và không có điểm nào trong số đó là $O$. Biết rằng $AB \parallel DE$ và $BC \parallel EF$, hãy dùng tỉ số độ dài để chứng minh rằng $CD \parallel FA$.
:::

::: exercise exr:pbf-ruler-tangent {level=2}
Năm điểm khác nhau $A$, $B$, $C$, $D$, $E$ của một đường tròn đã được vẽ, nhưng đường tròn thì không. Hãy dựng tiếp tuyến tại $A$ chỉ bằng thước thẳng. Những đường thẳng nào phải cắt nhau để cách dựng của bạn dùng được?
:::

::: exercise exr:pbf-incentre-line {level=3}
Các đường phân giác kẻ từ $B$ và $C$ lần lượt cắt lại $\Gamma$ tại $B_1$ và $C_1$. Cho $P$ là một điểm của $\Gamma$ khác $A$, $B$, $C$, $B_1$, $C_1$. Đường thẳng $PC_1$ cắt $AB$ tại $X$, và $PB_1$ cắt $AC$ tại $Y$. Chứng minh rằng $X$, $I$, $Y$ nằm trên một đường thẳng.
:::

::: exercise exr:pbf-common-tangent {level=2}
Giả sử $a$, $b$, $c$ khác nhau. Chỉ ra rằng tiếp tuyến chung của $\omega$ và $\nu$ tại $F$ cắt $BC$ tại $(0 : c - a : b - a)$ nếu $b + c \ne 2a$, và song song với $BC$ nếu $b + c = 2a$. Điều gì xảy ra khi $a = 14$, $b = 15$, $c = 13$?
:::

::: exercise exr:pbf-feuerbach-line {level=2}
Giả sử $b \ne c$, và gọi $T$ là ảnh đối xứng của $D$ qua đường thẳng $AI$. Chứng minh rằng $M$, $T$, $F$ nằm trên một đường thẳng, với $\overline{MT} \cdot \overline{MF} = \tfrac14 (b - c)^2$. Chứng minh rằng $S$, $H_a$, $T$, $F$ nằm trên một đường tròn.
:::

::: exercise exr:pbf-midpoint-distances {level=3}
Cho $ABC$ là một tam giác không đều, và đặt $M_a = M$. Chứng minh rằng một trong ba khoảng cách $\lvert FM_a \rvert$, $\lvert FM_b \rvert$, $\lvert FM_c \rvert$ bằng tổng của hai khoảng cách còn lại.
:::

::: exercise exr:pbf-simson-antipodes {level=3}
Cho $PP'$ là một đường kính của $\Gamma$, trong đó $P$ và $P'$ đều không phải là đỉnh của tam giác. Chứng minh rằng hai đường thẳng Simson của $P$ và $P'$ vuông góc với nhau và cắt nhau trên $\nu$.
:::

::: exercise exr:pbf-imo2019 {level=4 source=imo2019}
(IMO 2019, Bài 2.) Hai điểm $A_1$ và $B_1$ lần lượt nằm trên các cạnh $BC$ và $AC$ của một tam giác $ABC$. Lấy $P$ trên đoạn thẳng $AA_1$ và $Q$ trên đoạn thẳng $BB_1$ sao cho $PQ \parallel AB$. Điểm $P_1$ nằm trên đường thẳng $PB_1$, với $B_1$ nằm hẳn giữa $P$ và $P_1$, và $\angle PP_1C = \angle BAC$. Điểm $Q_1$ nằm trên đường thẳng $QA_1$, với $A_1$ nằm hẳn giữa $Q$ và $Q_1$, và $\angle CQ_1Q = \angle CBA$. Chứng minh rằng $P$, $Q$, $P_1$, $Q_1$ nằm trên một đường tròn.
:::

::: exercise exr:pbf-imo2021 {level=4 source=imo2021}
(IMO 2021, Bài 4.) Một tứ giác lồi $ABCD$ có đường tròn nội tiếp với tâm $I$. Đường tròn $\Omega$ đi qua $A$, $I$ và $C$. Nó cắt phần kéo dài của $AB$ về phía $A$ tại $X$, và cắt phần kéo dài của $BC$ về phía $C$ tại $Z$. Nó cắt phần kéo dài của $AD$ về phía $D$ tại $Y$, và cắt phần kéo dài của $CD$ về phía $D$ tại $T$. Chứng minh rằng $\lvert AD \rvert + \lvert DT \rvert + \lvert TX \rvert + \lvert XA \rvert = \lvert CD \rvert + \lvert DY \rvert + \lvert YZ \rvert + \lvert ZC \rvert$.
:::

::: exercise exr:pbf-imo2011 {level=4 source=imo2011}
(IMO 2011, Bài 6.) Tam giác $ABC$ nhọn, và đường thẳng $\ell$ tiếp xúc với đường tròn ngoại tiếp $\Gamma$ của nó. Gọi $\ell_a$, $\ell_b$ và $\ell_c$ lần lượt là ảnh đối xứng của $\ell$ qua các đường thẳng $BC$, $CA$ và $AB$. Chỉ ra rằng đường tròn ngoại tiếp của tam giác tạo bởi $\ell_a$, $\ell_b$, $\ell_c$ tiếp xúc với $\Gamma$.
:::

## Cùng trao đổi

- Định lý Pascal có ba trường hợp, nhưng chứng minh của nó xử lý cả ba cùng một lúc. Vì sao nhờ điểm $\infty$ mà ta làm được như vậy?
- Trong Chương 5, các hình vẽ cho thấy đường tròn chín điểm tiếp xúc với bốn đường tròn. Hãy vẽ một hình trong đó hai đường tròn không chạm nhau, nhưng khe hở quá nhỏ nên mắt không thấy được.
- Trong chương này, định lý Feuerbach có hai chứng minh. Chứng minh nào cho bạn biết nhiều hơn, và bạn sẽ dùng chứng minh nào trong một kỳ thi?
