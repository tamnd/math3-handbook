---
title: "Định lý Feuerbach"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/03-pbf-feuerbach.md
source_hash: "0e569604"
translator: agent
reviewed_by: ""
---

Trong Chương 9, ta đã tìm được trục đẳng phương của đường tròn nội tiếp và đường tròn chín điểm (@prop:bry-incircle-nine-point), nhưng chưa biết vị trí tương đối của hai đường tròn. Bây giờ một phép nghịch đảo có tâm là trung điểm của một cạnh chỉ ra rằng chúng tiếp xúc với nhau.

Trong mục này, $ABC$ là một tam giác có các cạnh $a$, $b$, $c$, nửa chu vi $s$, bán kính đường tròn nội tiếp $r$ và bán kính đường tròn ngoại tiếp $R$. Gọi $M$, $M_b$, $M_c$ lần lượt là trung điểm của $BC$, $CA$, $AB$. Gọi $H_a$ là chân đường cao kẻ từ $A$, và gọi $S$ là giao điểm của đường phân giác của góc $A$ với $BC$. Đường tròn nội tiếp $\omega$ có tâm $I$ và tiếp xúc với $BC$ tại $D$. Đường tròn bàng tiếp góc $A$, ký hiệu là $\omega_a$, có tâm $I_a$ và bán kính $r_a$, và tiếp xúc với $BC$ tại $D'$. Đường tròn chín điểm $\nu$ có tâm $N$ và bán kính $\tfrac12 R$ (@thm:tcc-nine-point). Các độ dài đại số trên $BC$ dùng chiều từ $B$ đến $C$.

## Bốn điểm trên một cạnh

::: lemma lem:pbf-foot-bisector (Chân đường cao, chân đường phân giác và các tiếp điểm) {lean="none: G24 không viết Lean; chứng minh là một phép tính trên một cái thước"}
(a) $\overline{MS} = \dfrac{a(c - b)}{2(b + c)}$, $\overline{MH_a} = \dfrac{c^2 - b^2}{2a}$ và $\overline{MD} = -\overline{MD'} = \dfrac{c - b}{2}$.

(b) $\overline{MS} \cdot \overline{MH_a} = \overline{MD}^{\,2} = \bigl( \tfrac12 (b - c) \bigr)^2$.

(c) Nếu $b \ne c$ thì $S$, $D$ và $H_a$ nằm trên cùng một tia gốc $M$, với $\lvert MS \rvert < \lvert MD \rvert < \lvert MH_a \rvert$, và $D'$ nằm trên tia đối của tia này.
:::

::: proof
Đặt một cái thước dọc theo $BC$ với $B$ ở số $0$ và $C$ ở số $a$, khi đó $M$ ở số $\tfrac12 a$. Theo @thm:smr-angle-bisector, $\lvert BS \rvert / \lvert SC \rvert = c/b$, và $S$ nằm giữa $B$ và $C$, nên $S$ ở số $ac/(b + c)$. Gọi $h$ là số của $H_a$ trên thước. Theo định lý Pythagore trong hai tam giác $AH_aB$ và $AH_aC$, $\lvert AH_a \rvert^2 = c^2 - h^2 = b^2 - (a - h)^2$, và điều này cũng đúng khi $H_a$ là $B$ hoặc $C$. Vậy $h = (a^2 + c^2 - b^2)/(2a)$. Theo @prop:tcc-touch-points, $D$ ở số $s - b$ và $D'$ ở số $s - c$. Trừ $\tfrac12 a$ khỏi bốn số này, ta được (a). Khi đó (b) là tích
$$ \frac{a(c - b)}{2(b + c)} \cdot \frac{(c - b)(c + b)}{2a} = \frac{(c - b)^2}{4} . $$
Với (c), từ (a) ta được $\overline{MS} = \overline{MD} \cdot a/(b + c)$ và $\overline{MH_a} = \overline{MD} \cdot (b + c)/a$, với $\overline{MD} \ne 0$. Theo bất đẳng thức tam giác, $a < b + c$, nên thừa số thứ nhất nằm trong $(0, 1)$ và thừa số thứ hai lớn hơn $1$. Ngoài ra $\overline{MD'} = -\overline{MD}$.
:::

Với $a = 14$, $b = 15$, $c = 13$, các độ dài đại số từ $M$ đến $S$, $D$, $H_a$, $D'$ lần lượt là $-\tfrac12$, $-1$, $-2$, $1$.

## Tiếp tuyến chung thứ tư

Đường thẳng $BC$ tiếp xúc với $\omega$ và $\omega_a$. Nhờ đường phân giác của góc $A$, ngoài $AB$ và $AC$ ta còn có một tiếp tuyến chung thứ tư, đi qua $S$ (@fig:pbf-inversion).

::: lemma lem:pbf-fourth-tangent (Ảnh đối xứng của cạnh) {lean="none: G24 không viết Lean; chứng minh là một chuỗi góc định hướng"}
Gọi $t$ là ảnh đối xứng của đường thẳng $BC$ qua đường thẳng $AI$, và gọi $\tau$ là tiếp tuyến của $\nu$ tại $M$.

(a) Đường thẳng $t$ tiếp xúc với $\omega$ và $\omega_a$, và nó đi qua $S$.

(b) $\measuredangle(t, \tau) \equiv 0$, nên $t$ và $\tau$ song song hoặc trùng nhau.
:::

::: proof
(a) Gọi $\sigma$ là phép đối xứng qua $AI$. Hai tâm $I$ và $I_a$ nằm trên $AI$ (@thm:ctr-incentre, @def:tcc-excircle), nên $\sigma$ biến mỗi đường tròn $\omega$ và $\omega_a$ thành chính nó. Đường thẳng $BC$ tiếp xúc với cả hai đường tròn, nên ảnh $t$ của nó cũng tiếp xúc với cả hai. Điểm $S$ nằm trên $AI$ và trên $BC$, nên $S = \sigma(S)$ nằm trên $t$.

(b) Các điểm $M$, $M_b$, $M_c$ là ba điểm khác nhau của $\nu$. Theo @prop:dan-tangent, $\measuredangle(\tau, MM_b) \equiv \measuredangle M M_c M_b$. Theo @thm:pgm-midpoint, $MM_b \parallel AB$, $M_cM \parallel AC$ và $M_cM_b \parallel BC$, nên $\measuredangle(\tau, AB) \equiv \measuredangle(AC, BC)$. Đường thẳng $AI$ là đường phân giác của góc $BAC$, nên $\sigma$ đổi chỗ hai đường thẳng $AB$ và $AC$. Theo @prop:dan-reflection (b),
$$ \measuredangle(t, AB) = \measuredangle\bigl(\sigma(BC), \sigma(AC)\bigr) \equiv -\measuredangle(BC, AC) \equiv \measuredangle(AC, BC) . $$
Hiệu của hai kết quả là $\measuredangle(t, \tau) \equiv 0$ (@prop:dan-laws).
:::

::: figure fig:pbf-inversion {fig=g24-pbf-inversion width=0.85}
Phép nghịch đảo có tâm $M$ và bán kính $\lvert MD \rvert$ (đường tròn nét đứt) biến mỗi đường tròn $\omega$ và $\omega_a$ thành chính nó, và biến $H_a$ thành $S$. Nó biến đường tròn chín điểm $\nu$ thành đường thẳng $t$, ảnh đối xứng của $BC$ qua $AI$. Các tiếp điểm $T$ và $T_a$ trên $t$ có ảnh lần lượt là các tiếp điểm $F$ và $F_a$ trên $\nu$.
:::

## Định lý

Cho hai đường tròn $\omega_1$, $\omega_2$ có tâm lần lượt là $O_1$, $O_2$ và bán kính lần lượt là $r_1$, $r_2$, tiếp xúc với nhau tại $T$. Hai sự kiện sau cho biết chúng tiếp xúc trong hay tiếp xúc ngoài. Nếu chúng tiếp xúc ngoài thì mỗi điểm $X \ne T$ của $\omega_1$ nằm bên ngoài $\omega_2$: theo bất đẳng thức tam giác (@thm:iso-triangle-inequality), $\lvert XO_2 \rvert \ge \lvert O_1O_2 \rvert - \lvert XO_1 \rvert = r_2$, và dấu bằng chỉ xảy ra khi $X$ nằm trên đoạn thẳng $O_1O_2$. Nếu $\omega_1$ tiếp xúc trong với $\omega_2$, với $r_1 < r_2$, thì không có điểm nào của $\omega_1$ nằm bên ngoài $\omega_2$, vì $\lvert XO_2 \rvert \le \lvert XO_1 \rvert + \lvert O_1O_2 \rvert = r_2$. @fig:pbf-feuerbach minh họa định lý.

::: theorem thm:pbf-feuerbach (Định lý Feuerbach) {lean="none: G24 không viết Lean; Mathlib có đường tròn chín điểm dưới tên Affine.Simplex.ninePointCircle, nhưng không có định lý này"}
(a) $\lvert NI \rvert = \tfrac12 R - r$. Nếu $ABC$ không đều thì $\nu$ và $\omega$ tiếp xúc trong. Nếu $ABC$ đều thì $\nu = \omega$.

(b) $\lvert NI_a \rvert = \tfrac12 R + r_a$, nên $\nu$ và $\omega_a$ tiếp xúc ngoài. Điều tương tự đúng với các đường tròn bàng tiếp góc $B$ và góc $C$.
:::

::: figure fig:pbf-feuerbach {fig=g24-pbf-feuerbach width=0.9}
Đường tròn chín điểm $\nu$ và đường tròn nội tiếp $\omega$ tiếp xúc trong tại điểm Feuerbach $F$, và $\nu$ tiếp xúc ngoài với ba đường tròn bàng tiếp.
:::

::: proof
*Phép nghịch đảo.* Giả sử $b \ne c$, và đặt $\delta = \tfrac12 \lvert b - c \rvert > 0$. Đường thẳng $BC$ tiếp xúc với $\omega$ tại $D$, nên theo @prop:rax-power, $\operatorname{pow}(M, \omega) = \lvert MD \rvert^2 = \delta^2$, và tương tự, $\operatorname{pow}(M, \omega_a) = \lvert MD' \rvert^2 = \delta^2$. Gọi $\iota$ là phép nghịch đảo có tâm $M$ và bán kính $\delta$. Theo @prop:ivc-power-circle, $\iota$ biến mỗi đường tròn $\omega$ và $\omega_a$ thành chính nó.

*Ảnh của $\nu$.* Đường tròn $\nu$ đi qua $M$. Vậy theo @thm:ivc-line-circle (c), ảnh của nó là một đường thẳng $\nu'$ song song với $\tau$, và $M$ không nằm trên $\nu'$. Chân đường cao $H_a$ nằm trên $\nu$, và theo @lem:pbf-foot-bisector, điểm $S$ nằm trên tia $MH_a$ với $\lvert MS \rvert \cdot \lvert MH_a \rvert = \delta^2$. Vậy $\iota(H_a) = S$, và $\nu'$ là đường thẳng đi qua $S$ và song song với $\tau$. Theo @lem:pbf-fourth-tangent, $t$ cũng đi qua $S$, và $\measuredangle(t, \tau) \equiv 0$. Vậy $\nu' = t$ theo quy tắc (iii) của @prop:dan-laws.

*Các đường tròn tiếp xúc nhau.* Theo @lem:pbf-fourth-tangent (a), $t$ tiếp xúc với $\omega$ tại một điểm $T$, và $T \ne M$ vì $M$ không nằm trên $t$. Theo @prop:ivc-tangent (a), các ảnh $\iota(t) = \nu$ và $\iota(\omega) = \omega$ tiếp xúc với nhau tại $\iota(T)$. Tương tự, $\nu$ và $\omega_a$ tiếp xúc với nhau tại $\iota(T_a)$, trong đó $T_a$ là tiếp điểm của $t$ và $\omega_a$. Hai đường tròn khác nhau có cùng tâm thì không có điểm chung, nên @prop:hmt-tangent-circles áp dụng được cho cả hai cặp.

*Tiếp xúc trong hay tiếp xúc ngoài.* Điểm $M$ của $\nu$ nằm bên ngoài $\omega$ và bên ngoài $\omega_a$, vì các phương tích của nó bằng $\delta^2 > 0$. Đường thẳng $BC$ cắt $\nu$ tại $M$ và $H_a$, nên $\operatorname{pow}(D, \nu) = \overline{DM} \cdot \overline{DH_a}$ (@prop:rax-power). Đây là số âm, vì theo @lem:pbf-foot-bisector (c), $D$ nằm giữa $M$ và $H_a$. Vậy điểm $D$ của $\omega$ nằm bên trong $\nu$, và $\omega$ không tiếp xúc ngoài với $\nu$. Vì $M$ nằm bên ngoài $\omega$ nên đường tròn nhỏ hơn là $\omega$, và $\lvert NI \rvert = \tfrac12 R - r$. Tiếp theo, $\operatorname{pow}(D', \nu) = \overline{D'M} \cdot \overline{D'H_a} > 0$, vì $M$ và $H_a$ nằm cùng phía đối với $D'$. Vậy điểm $D'$ của $\omega_a$ nằm bên ngoài $\nu$, và điểm $M$ của $\nu$ nằm bên ngoài $\omega_a$. Hai đường tròn này không tiếp xúc trong với nhau, nên $\lvert NI_a \rvert = \tfrac12 R + r_a$.

*Trường hợp $b = c$.* Bây giờ $D = D' = H_a = M$ theo @lem:pbf-foot-bisector (a), và đường thẳng $AM$ là đường trung trực của $BC$. Đường thẳng này chứa $O$ và $H$, nên nó chứa $N$, và $NM \perp BC$. Vậy $\nu$, $\omega$ và $\omega_a$ đều tiếp xúc với $BC$ tại $M$, và $N$, $I$, $I_a$ nằm trên $AM$. Với hai đường tròn khác nhau cùng tiếp xúc với $BC$ tại $M$, đường thẳng $BC$ là trục đẳng phương (@prop:rax-power, @thm:rax-radical-axis), nên chúng chỉ có điểm chung là $M$. Hai điểm $N$ và $I$ nằm cùng phía với $A$ đối với $BC$, vì $\nu$ đi qua $M_b$ và $I$ nằm bên trong tam giác. Theo @prop:tcc-excentres, $\lvert AI_a \rvert = s / \cos \tfrac{A}{2} > c \cos \tfrac{A}{2} = \lvert AM \rvert$, vì $s > c$, nên $I_a$ nằm ở phía bên kia. Do đó $\lvert NI_a \rvert = \tfrac12 R + r_a$, và theo @thm:tcc-euler-relation (c), $\lvert NI \rvert = \lvert \tfrac12 R - r \rvert = \tfrac12 R - r$, với $\nu = \omega$ khi và chỉ khi tam giác đều.

*Các đường tròn bàng tiếp còn lại.* Hai đường tròn $\nu$ và $\omega$ không phụ thuộc vào đỉnh được chọn. Cùng chứng minh đó, với $B$ hoặc $C$ trong vai trò của $A$, cho kết quả với các đường tròn bàng tiếp góc $B$ và góc $C$.
:::

::: definition def:pbf-feuerbach-point (Điểm Feuerbach) {lean="none: G24 không viết Lean; điểm này có được từ định lý ngay trước"}
Cho $ABC$ là một tam giác không đều. Điểm mà tại đó $\nu$ tiếp xúc với $\omega$ được gọi là **điểm Feuerbach** $F$ của tam giác. Ta viết $F_a$ cho điểm mà tại đó $\nu$ tiếp xúc với $\omega_a$.
:::

Nếu $b \ne c$ thì theo chứng minh, $F = \iota(T)$. Vậy theo @prop:ivc-power-circle, $F$ là giao điểm thứ hai của đường thẳng $MT$ với $\omega$, và $F = T$ khi $MT$ tiếp xúc với $\omega$. Nếu $b = c$ thì $F = F_a = M$.

::: check chk:pbf-feuerbach
1. Với $a = 14$, $b = 15$, $c = 13$, tìm $\delta$, $\lvert NI \rvert$ và $\lvert NI_a \rvert$.
2. Những bước nào của chứng minh không dùng được khi $b = c$?
3. Chứng minh dùng điều kiện $D$ nằm giữa $M$ và $H_a$ ở chỗ nào?
4. Vì sao điểm $T$ khác $M$?
:::
