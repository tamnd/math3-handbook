---
title: "Tọa độ tính từ diện tích"
source: content/G24-olympiad-geometry/09-barycentric/01-bry-areas.md
source_hash: "f3577dbf"
translator: agent
reviewed_by: ""
---

Trong cả chương, $ABC$ là một tam giác với các cạnh $a = \lvert BC \rvert$, $b = \lvert CA \rvert$, $c = \lvert AB \rvert$, diện tích đại số $[ABC] \ne 0$ và diện tích $K = \lvert [ABC] \rvert$. Như trong Chương 4, ta đồng nhất mỗi điểm với vectơ của nó tính từ một gốc cố định. Nếu $x + y + z = 1$ thì điểm $xA + yB + zC$ không phụ thuộc vào gốc. Thật vậy, nếu gốc dời đi một vectơ $\mathbf{e}$ thì vectơ của mỗi điểm giảm đi $\mathbf{e}$, và tổng trên giảm đi $(x + y + z)\mathbf{e} = \mathbf{e}$.

## Định nghĩa

::: definition def:bry-coordinates (Tọa độ trọng tâm) {lean="none: G24 không viết Lean; Mathlib có AffineBasis.coord cho một cơ sở afin"}
Cho $x$, $y$, $z$ là các số với $x + y + z \ne 0$. Bộ ba $(x, y, z)$ được gọi là một bộ ba *tọa độ trọng tâm* của điểm
$$ P = \frac{xA + yB + zC}{x + y + z} , $$
và ta viết $P = (x : y : z)$. Bộ ba này được gọi là *chuẩn hóa* nếu $x + y + z = 1$. Khi đó $P = xA + yB + zC$, và ta viết $P = (x, y, z)$.
:::

Dấu hai chấm cho biết ta được phép nhân cả ba số với cùng một số khác $0$: $(2 : 4 : 6)$ và $(1 : 2 : 3)$ là cùng một điểm. Nếu ta viết một điểm $P = (x, y, z)$ với dấu phẩy thì tổng bằng $1$. Với đường thẳng và các tâm của tam giác, dấu hai chấm là đủ, nhưng các công thức về khoảng cách và đường tròn trong @sec:bry-distance và @sec:bry-circles cần dấu phẩy.

Một bộ ba có tổng bằng $0$ không phải là tọa độ của điểm nào. Với bộ ba như thế, $xA + yB + zC = y(B - A) + z(C - A)$ là một vectơ, và vectơ này không phụ thuộc vào gốc. Ta gọi một vectơ như vậy là một *vectơ dịch chuyển*. Với hai điểm $P$ và $Q$ viết bằng tọa độ chuẩn hóa, vectơ $Q - P$ là vectơ dịch chuyển có bộ ba gồm các hiệu của các tọa độ tương ứng.

G2 định nghĩa tọa độ trọng tâm trong không gian có số chiều bất kỳ và trên một trường bất kỳ (@def:afg-barycentric, @thm:afg-barycentric-unique). Ở đây ta chỉ cần mặt phẳng, và ta chứng minh các kết quả bằng diện tích.

## Tính tọa độ từ diện tích

Ta dùng nhiều lần một quy tắc. Đặt $f(P) = \mathbf{n} \cdot P + k$, với một vectơ cố định $\mathbf{n}$ và một số $k$. Ta gọi một hàm như vậy là hàm *afin*. Nếu $x + y + z = 1$ thì từ @prop:dot-rules, ta có
$$ f(xA + yB + zC) = x f(A) + y f(B) + z f(C) . $$ {#eq:bry-affine}
Chẳng hạn, $P \mapsto [PBC]$ là hàm afin. Thật vậy, khi viết @def:cev-signed-area với hai vectơ $B - P$ và $C - P$, hai tích của các tọa độ của $P$ triệt tiêu nhau.

::: theorem thm:bry-areas (Tọa độ tính từ diện tích) {lean="none: G24 không viết Lean; Mathlib có AffineBasis.coord, nhưng không có các diện tích"}
Mỗi điểm $P$ có đúng một bộ ba chuẩn hóa, đó là
$$ x = \frac{[PBC]}{[ABC]} , \qquad y = \frac{[APC]}{[ABC]} , \qquad z = \frac{[ABP]}{[ABC]} . $$
Một bộ ba $(x', y', z')$ có tổng $t \ne 0$ là một bộ ba của $P$ khi và chỉ khi $(x', y', z') = t(x, y, z)$.
:::

::: proof
Đặt $\mathbf{u} = B - A$ và $\mathbf{v} = C - A$. Vì $[ABC] \ne 0$, ba điểm không thẳng hàng (@lem:cev-signed-rules (a)), nên $\mathbf{u}$ và $\mathbf{v}$ không song song. Theo @thm:two-directions, có đúng một cặp số $y$, $z$ thỏa mãn $P - A = y\mathbf{u} + z\mathbf{v}$. Với $x = 1 - y - z$, đẳng thức này là $P = xA + yB + zC$. Từ một bộ ba chuẩn hóa bất kỳ của $P$, ta cũng được hai số $y$, $z$ như thế, nên bộ ba đó trùng với bộ ba vừa tìm được.

Hàm $[PBC]$ là hàm afin, và nó bằng $0$ tại $B$ và tại $C$. Theo @eq:bry-affine, $[PBC] = x[ABC]$. Tương tự, $[APC] = y[ABC]$ và $[ABP] = z[ABC]$.

Cuối cùng, $(x', y', z')$ là một bộ ba của $P$ khi và chỉ khi $(x', y', z')/t$ là một bộ ba chuẩn hóa của $P$, tức là khi và chỉ khi $(x', y', z')/t = (x, y, z)$.
:::

Dấu của $x$ cho biết $P$ nằm ở phía nào của đường thẳng $BC$. Khi điểm $Q$ chạy trên đoạn thẳng từ $A$ đến $P$, hàm afin $[QBC]$ thay đổi tuyến tính từ $[ABC]$ đến $[PBC]$. Hàm này bằng $0$ tại một điểm của đoạn thẳng khi và chỉ khi hai giá trị đó không cùng dấu. Vậy $x > 0$ khi và chỉ khi $P$ và $A$ nằm cùng phía đối với $BC$, và $x = 0$ khi và chỉ khi $P$ nằm trên $BC$.

@fig:bry-areas cho thấy ba diện tích và bảy miền ứng với các dấu. Vì tổng bằng $1$, ba tọa độ không thể cùng âm.

::: figure fig:bry-areas {fig=g24-bry-areas width=1.0}
(a) Một điểm $P$ nằm bên trong tam giác, và các diện tích $x K$, $y K$, $z K$ của các tam giác $PBC$, $APC$, $ABP$. (b) Dấu của các tọa độ chuẩn hóa trong bảy miền mà các đường thẳng chứa cạnh chia ra.
:::

## Chân của các đường cevian

Cho $P = (x : y : z)$ với $y + z \ne 0$. Khi đó đường thẳng $AP$ cắt $BC$ tại
$$ D = (0 : y : z) , \qquad \text{và} \qquad \frac{\overline{BD}}{\overline{DC}} = \frac{z}{y} \quad (y \ne 0) . $$ {#eq:bry-foot}
Để chứng minh, ta lấy bộ ba chuẩn hóa của $P$. Điểm $D = (yB + zC)/(y + z)$ nằm trên $BC$, và $P = xA + (1 - x)D$ nằm trên đường thẳng $AD$. Nếu ta viết $D = (0, y', z')$ bằng tọa độ chuẩn hóa thì $D - B = z'(C - B)$ và $C - D = y'(C - B)$, và $z'/y' = z/y$. Nếu $y + z = 0$ và $P \ne A$ thì $P - A$ là một bội của $B - C$, và $AP$ song song với $BC$.

## Các tâm của tam giác

Ta dùng các số Conway,
$$ S_A = \tfrac12 (b^2 + c^2 - a^2) , \qquad S_B = \tfrac12 (c^2 + a^2 - b^2) , \qquad S_C = \tfrac12 (a^2 + b^2 - c^2) . $$
Từ $a^2 = \lvert \mathbf{u} - \mathbf{v} \rvert^2 = c^2 + b^2 - 2\,\mathbf{u} \cdot \mathbf{v}$ ta được $S_A = \mathbf{u} \cdot \mathbf{v}$. Vậy $S_A$ cùng dấu với $\cos A$, và $S_A = 0$ khi và chỉ khi $\angle A = 90^\circ$. Ngoài ra, $a^2 = S_B + S_C$, $b^2 = S_C + S_A$ và $c^2 = S_A + S_B$. Với $\mathbf{u} = (u_1, u_2)$ và $\mathbf{v} = (v_1, v_2)$, khai triển cả hai vế, ta được $(u_1 v_2 - u_2 v_1)^2 + (\mathbf{u} \cdot \mathbf{v})^2 = \lvert \mathbf{u} \rvert^2 \lvert \mathbf{v} \rvert^2$. Đẳng thức này có nghĩa là $4K^2 + S_A^2 = (S_A + S_B)(S_A + S_C)$, nên
$$ S_A S_B + S_B S_C + S_C S_A = 4K^2 > 0 . $$ {#eq:bry-conway}

::: proposition prop:bry-centres (Các tâm của tam giác) {lean="none: G24 không viết Lean; mỗi hàng là một phép tính với diện tích hoặc tích vô hướng"}
Các tâm của tam giác $ABC$ có tọa độ như sau. Cột cuối là tổng của bộ ba.

| Điểm | Tọa độ | Tổng |
| --- | --- | --- |
| trọng tâm $G$ | $1 : 1 : 1$ | $3$ |
| tâm đường tròn nội tiếp $I$ | $a : b : c$ | $2s$ |
| tâm đường tròn bàng tiếp $I_a$ | $-a : b : c$ | $2(s - a)$ |
| điểm Gergonne | $\frac{1}{s - a} : \frac{1}{s - b} : \frac{1}{s - c}$ | dương |
| điểm Nagel $N_a$ | $s - a : s - b : s - c$ | $s$ |
| điểm Lemoine $G^*$ | $a^2 : b^2 : c^2$ | $a^2 + b^2 + c^2$ |
| trực tâm $H$ | $S_B S_C : S_C S_A : S_A S_B$ | $4K^2$ |
| tâm đường tròn ngoại tiếp $O$ | $a^2 S_A : b^2 S_B : c^2 S_C$ | $8K^2$ |
:::

Theo @eq:bry-conway và $a^2 = S_B + S_C$, mọi tổng đều khác $0$, kể cả khi tam giác vuông hoặc tù. Với sáu điểm đầu, dấu của các tọa độ như nhau trong mọi tam giác: $I_a$ có các dấu $(-, +, +)$, còn năm điểm kia nằm bên trong tam giác. Với $H$ và $O$, các dấu phụ thuộc vào các góc. Nếu $\angle A > 90^\circ$ thì $H$ có các dấu $(+, -, -)$ và nằm trong góc đối đỉnh với góc $A$, còn $O$ có các dấu $(-, +, +)$. Nếu $\angle A = 90^\circ$ thì theo bảng, $H = (b^2 c^2 : 0 : 0) = A$ và $O = (0 : b^2 c^2 : c^2 b^2)$, trung điểm của $BC$.

::: proof
*Trọng tâm.* $\tfrac13 (A + B + C) = \tfrac13 A + \tfrac23 M_a$, trong đó $M_a$ là trung điểm của $BC$. Điểm này chia đường trung tuyến $AM_a$ theo tỉ số $2 : 1$, nên nó là $G$ (@thm:ctr-centroid).

*Tâm đường tròn nội tiếp.* Theo @thm:ctr-incentre, $I$ nằm bên trong tam giác và cách mỗi đường thẳng chứa cạnh một khoảng bằng $r$. Vậy $[IBC] : [AIC] : [ABI] = \tfrac12 ar : \tfrac12 br : \tfrac12 cr$, và theo @thm:bry-areas, $I = (a : b : c)$.

*Tâm đường tròn bàng tiếp.* Đường tròn bàng tiếp góc $A$ tiếp xúc với cả ba đường thẳng chứa cạnh, nên $I_a$ cách mỗi đường thẳng này một khoảng bằng $r_a$. Các tọa độ chuẩn hóa là $\pm a r_a / 2K$, $\pm b r_a / 2K$, $\pm c r_a / 2K$. Theo @prop:tcc-excentres, $I_a$ nằm trên tia phân giác của góc $A$, nên hai tọa độ sau của nó dương. Tổng bằng $1$, và $r_a(s - a) = K$ (@prop:tcc-exradius (c)), nên $\pm a + b + c = 2(s - a)$. Vậy dấu cần tìm là dấu trừ.

*Điểm Gergonne, điểm Nagel, điểm Lemoine.* Điểm Gergonne là điểm chung của $AD$, $BE$, $CF$, trong đó $D$, $E$, $F$ là các tiếp điểm của đường tròn nội tiếp (@prop:cev-centres (d)). Điểm Nagel là điểm chung của $AD'$, $BE'$, $CF'$, trong đó $D'$, $E'$, $F'$ là các tiếp điểm của các đường tròn bàng tiếp (@def:tcc-nagel). Điểm Lemoine là điểm chung của ba đường đối trung trong Chương 7. Theo @prop:tcc-tangent-lengths, đường tròn nội tiếp tiếp xúc với $BC$ tại $D = (0 : s - c : s - b)$, và theo @prop:tcc-touch-points, đường tròn bàng tiếp góc $A$ tiếp xúc với $BC$ tại $D' = (0 : s - b : s - c)$. Theo @prop:lgt-symmedian-ratio, đường đối trung kẻ từ $A$ cắt $BC$ tại $(0 : b^2 : c^2)$. Theo @eq:bry-foot, các đường thẳng nối $A$ với điểm Gergonne, điểm Nagel và điểm Lemoine của bảng lần lượt cắt $BC$ tại $D$, $D'$ và $(0 : b^2 : c^2)$. Điều tương tự đúng với $B$ và $C$. Vậy mỗi điểm trong ba điểm này của bảng nằm trên cả ba đường thẳng dùng để định nghĩa điểm đó, mỗi đường đi qua một đỉnh.

*Trực tâm.* Đặt $4K^2 H = S_A(S_C \mathbf{u} + S_B \mathbf{v}) + 4K^2 A$; theo @eq:bry-conway, đây là điểm $H$ của bảng. Khi đó
$$ 4K^2 (H - A) \cdot (\mathbf{v} - \mathbf{u}) = S_A \bigl( S_C (S_A - c^2) + S_B (b^2 - S_A) \bigr) = S_A (-S_C S_B + S_B S_C) = 0 . $$
Vậy $H$ nằm trên đường thẳng đi qua $A$ và vuông góc với $BC$, và tương tự, $H$ nằm trên đường thẳng đi qua $B$ và vuông góc với $CA$. Hai đường thẳng này chỉ có một điểm chung, đó là trực tâm.

*Tâm đường tròn ngoại tiếp.* Ta có $8K^2 (O - A) = b^2 S_B \mathbf{u} + c^2 S_C \mathbf{v}$. Tích vô hướng của vectơ này với $\mathbf{u}$ là $c^2 (b^2 S_B + S_C S_A)$. Vì $b^2 S_B = S_A S_B + S_B S_C$, tích này bằng $c^2 \cdot 4K^2$. Vậy $(O - A) \cdot \mathbf{u} = \tfrac12 c^2$, và $\lvert O - B \rvert^2 = \lvert O - A \rvert^2 - 2(O - A) \cdot \mathbf{u} + c^2 = \lvert O - A \rvert^2$. Tương tự, $\lvert OA \rvert = \lvert OC \rvert$.
:::

Với tam giác có $a = 14$, $b = 15$, $c = 13$, ta có $S_A = 99$, $S_B = 70$, $S_C = 126$ và $K = 84$. Theo bảng, $H = (\tfrac{5}{16}, \tfrac{99}{224}, \tfrac{55}{224})$ và $O = (\tfrac{11}{32}, \tfrac{125}{448}, \tfrac{169}{448})$. Các phép thử trong `examples/G24/bary` kiểm tra từng hàng của bảng trên tam giác này.

::: check chk:bry-areas
1. Tìm bộ ba chuẩn hóa của trung điểm của $AB$ và của điểm $(3 : -1 : 2)$. Điểm thứ hai nằm trong miền nào của @fig:bry-areas (b)?
2. Vì sao $(1 : -1 : 0)$ không phải là một điểm?
:::
