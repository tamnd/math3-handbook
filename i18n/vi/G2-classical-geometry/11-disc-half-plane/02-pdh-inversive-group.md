---
title: Nhóm nghịch đảo
source: content/G2-classical-geometry/11-disc-half-plane/02-pdh-inversive-group.md
source_hash: "9e7b3154"
translator: agent
reviewed_by: ""
---

Hai phép phản xạ qua hai đường thẳng cho một phép quay hoặc một phép tịnh tiến (@prop:ipl-two-reflections). Trong mục này ta hỏi hai phép nghịch đảo cho ra gì, và ta tìm mọi ánh xạ mà các phép nghịch đảo sinh ra.

::: definition def:pdh-inversive-group (Nhóm nghịch đảo) {lean="none: định nghĩa dùng phép nghịch đảo của mặt phẳng phức mở rộng, mà thư viện này chưa định nghĩa"}
**Nhóm nghịch đảo** là nhóm các song ánh của $\mathbb{C} \cup \{ \infty \}$ sinh bởi các phép nghịch đảo qua mọi đường tròn suy rộng, trong đó các phép phản xạ qua đường thẳng là các phép nghịch đảo qua đường thẳng (@def:cos-generated).
:::

Nhóm này chứa mọi phép đẳng cự của mặt phẳng, vì mỗi phép đẳng cự là một tích của các phép phản xạ (@thm:ipl-three-reflections). Nó cũng chứa mọi phép vị tự $z \mapsto k z$ với $k > 0$, vì
$$\iota_{0,\sqrt{k}}(\iota_{0,1}(z)) = \frac{k}{\overline{1 / \overline{z}}} = k z.$$
Vậy nó chứa mọi phép đồng dạng.

## Hai phép nghịch đảo

Theo công thức của @sec:pdh-inversion, mỗi phép nghịch đảo có dạng $z \mapsto M(\overline{z})$, trong đó
$$M(w) = \frac{a w + b}{c w + d}, \qquad \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} -B & -C \\ A & \overline{B} \end{pmatrix}.$$
Định thức của ma trận này là $AC - |B|^2 < 0$. Một ánh xạ $z \mapsto (az + b)/(cz + d)$ với các phần tử phức và $ad - bc \ne 0$ là một ánh xạ Möbius. Hai ma trận sai khác một thừa số cho cùng một ánh xạ, và tích của hai ánh xạ Möbius là ánh xạ Möbius của tích hai ma trận. Vậy các ánh xạ Möbius tác động lên $\mathbb{C} \cup \{ \infty \}$ giống như nhóm xạ ảnh $\mathrm{PGL}_2(\mathbb{C})$ tác động lên đường thẳng xạ ảnh $\mathbf{P}^1(\mathbb{C})$ (@def:pmap-pgl), với $z$ là điểm $[z : 1]$ và $\infty = [1 : 0]$. Một ánh xạ $z \mapsto M(\overline{z})$ với $M$ là một ánh xạ Möbius là một ánh xạ phản Möbius.

::: theorem thm:pdh-inversive-mobius (Nhóm nghịch đảo) {lean="none: phát biểu dùng nhóm nghịch đảo, mà thư viện này chưa định nghĩa"}
Nhóm nghịch đảo gồm các ánh xạ Möbius và các ánh xạ phản Möbius. Các ánh xạ Möbius là các tích của một số chẵn phép nghịch đảo, và chúng giữ hướng.
:::

::: proof
Cho $f(z) = M(\overline{z})$ và $g(z) = N(\overline{z})$. Viết $\overline{N}$ cho ánh xạ Möbius có ma trận với các phần tử liên hợp, sao cho $\overline{N(w)} = \overline{N}(\overline{w})$. Khi đó
$$f(g(z)) = M\big(\overline{N(\overline{z})}\big) = M(\overline{N}(z)),$$
là một ánh xạ Möbius. Tương tự, một ánh xạ Möbius sau một ánh xạ phản Möbius là phản Möbius, và cứ thế. Vậy các ánh xạ Möbius và phản Möbius tạo thành một nhóm, các tích của một số chẵn phép nghịch đảo là ánh xạ Möbius, và các tích của một số lẻ phép nghịch đảo là phản Möbius.

Ngược lại, mỗi ánh xạ Möbius là một tích của các phép nghịch đảo. Một phép đồng dạng $z \mapsto a z + b$ là như vậy, như ta đã thấy ở trên. Ánh xạ $z \mapsto 1/z$ là $\iota_{0,1}$ theo sau bởi phép phản xạ $z \mapsto \overline{z}$. Nếu $c \ne 0$,
$$\frac{a z + b}{c z + d} = \frac{a}{c} - \frac{ad - bc}{c} \cdot \frac{1}{cz + d},$$
tức là một phép đồng dạng, rồi $w \mapsto 1/w$, rồi một phép đồng dạng. Một ánh xạ phản Möbius là một ánh xạ Möbius sau phép phản xạ $z \mapsto \overline{z}$. Theo @thm:pdh-inversion-angles, mỗi phép nghịch đảo đảo ngược hướng, nên một tích của một số chẵn phép nghịch đảo giữ hướng.
:::

Mỗi ánh xạ của nhóm biến đường tròn suy rộng thành đường tròn suy rộng (@thm:pdh-inversion-circles) và giữ các góc (@thm:pdh-inversion-angles).

::: example ex:pdh-two-inversions (Hai phép nghịch đảo đồng tâm)
Phép nghịch đảo qua $|z| = 1$ rồi qua $|z| = 2$ cho $z \mapsto 4 z$. Phép nghịch đảo qua $|z| = 1$ rồi qua đường thẳng $\operatorname{Re} z = 1/2$, có phép phản xạ là $z \mapsto 1 - \overline{z}$, cho $z \mapsto 1 - 1/z = (z - 1)/z$. Ánh xạ này có ma trận với các hàng $(1, -1)$ và $(1, 0)$, và vết $1$. Lập phương của ma trận là $-I$, nên ánh xạ có cấp $3$, và nó hoán vị vòng quanh $0$, $\infty$ và $1$.
:::

## Ba điểm và tỉ số kép

::: proposition prop:pdh-three-points (Ba điểm xác định một ánh xạ Möbius) {lean="none: phát biểu dùng ánh xạ Möbius của mặt phẳng phức mở rộng, mà thư viện này chưa định nghĩa"}
Với hai bộ ba điểm phân biệt $(z_1, z_2, z_3)$ và $(w_1, w_2, w_3)$ của $\mathbb{C} \cup \{ \infty \}$, có đúng một ánh xạ Möbius $T$ với $T(z_i) = w_i$. Bốn điểm phân biệt nằm trên một đường tròn suy rộng khi và chỉ khi tỉ số kép của chúng là số thực.
:::

::: proof
Khẳng định thứ nhất là @thm:pmap-three-points cho trường $\mathbb{C}$. Các ánh xạ Möbius giữ tỉ số kép (@thm:pmap-cross-ratio-invariant). Cho $z_1, z_2, z_3, z_4$ phân biệt, và cho $T$ là ánh xạ Möbius biến $z_2$, $z_3$, $z_4$ thành $1$, $0$, $\infty$. Trong một tọa độ,
$$(z_1, z_2; z_3, z_4) = (T z_1, 1; 0, \infty) = \frac{0 - T z_1}{0 - 1} = T z_1.$$
Ánh xạ $T$ biến đường tròn suy rộng qua $z_2$, $z_3$, $z_4$ thành đường tròn suy rộng qua $1$, $0$, $\infty$, tức là trục thực cùng với $\infty$. Vậy $z_1$ nằm trên đường tròn suy rộng thứ nhất khi và chỉ khi $T z_1$ là số thực.
:::

Một ánh xạ phản Möbius biến tỉ số kép thành số phức liên hợp của nó, vì $z \mapsto \overline{z}$ làm như vậy. Vậy các phép nghịch đảo giữ các tỉ số kép thực, và cùng với chúng là các đường tròn suy rộng.

::: check chk:pdh-inversive-group
1. Viết phép nghịch đảo qua đường tròn $|z - 1| = 1$ dưới dạng $z \mapsto M(\overline{z})$, và cho ma trận của $M$.
2. Tìm ánh xạ Möbius biến $0$, $1$, $\infty$ thành $1$, $i$, $-1$.
3. Các điểm $1$, $i$, $-1$ và $2i$ có nằm trên một đường tròn không?
:::
