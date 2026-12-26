---
title: Tỉ số kép
source: content/N5-complex-analysis/09-conformal/03-conf-cross-ratio.md
source_hash: "f98e2298"
translator: agent
reviewed_by: ""
---

Một ánh xạ Möbius có bốn hệ số phức, và chúng được xác định sai khác một thừa số chung. Vậy nó có ba tham số phức tự do, và ta chờ đợi nó được xác định bởi ảnh của ba điểm. Mục này chứng minh điều đó, và chứng minh cho ra một số mà các ánh xạ Möbius không làm thay đổi.

## Ba điểm

Cho $z_1, z_2, z_3 \in \hat{\mathbb{C}}$ phân biệt. Ánh xạ
$$ S(z) = \frac{(z - z_1)(z_2 - z_3)}{(z - z_3)(z_2 - z_1)} $$ {#eq:conf-to-zero-one-inf}
là một ánh xạ Möbius với $S(z_1) = 0$, $S(z_2) = 1$ và $S(z_3) = \infty$. Định thức của nó là $(z_2 - z_3)(z_2 - z_1)(z_1 - z_3) \ne 0$. Nếu một trong các điểm là $\infty$, ta bỏ hai nhân tử chứa nó: với $z_3 = \infty$ ánh xạ là $S(z) = \frac{z - z_1}{z_2 - z_1}$, và với $z_1 = \infty$ nó là $S(z) = \frac{z_2 - z_3}{z - z_3}$.

::: proposition prop:conf-three-points (Ba điểm xác định một ánh xạ Möbius) {lean="none: needs a matrix for each triple of points of the extended plane with several cases for infinity; the proof is long"}
Cho $z_1, z_2, z_3$ là các điểm phân biệt của $\hat{\mathbb{C}}$, và cho $w_1, w_2, w_3$ là các điểm phân biệt của $\hat{\mathbb{C}}$. Có đúng một ánh xạ Möbius $T$ với $T(z_j) = w_j$ với $j = 1, 2, 3$.
:::

::: proof
Cho $S$ là ánh xạ @eq:conf-to-zero-one-inf ứng với $z_1, z_2, z_3$, và $R$ là cùng ánh xạ đó ứng với $w_1, w_2, w_3$. Khi đó $T = R^{-1} \circ S$ gửi $z_j$ tới $w_j$. Về tính duy nhất, cho $T$ là một ánh xạ Möbius giữ cố định $0$, $1$ và $\infty$. Vì $T(\infty) = \infty$, ta có $c = 0$. Vì $T(0) = 0$, ta có $b = 0$. Khi đó $T(z) = \frac{a}{d} z$, và $T(1) = 1$ cho $a = d$, nên $T$ là ánh xạ đồng nhất. Nếu $T_1$ và $T_2$ cùng gửi $z_j$ tới $w_j$, thì $R \circ T_2^{-1} \circ T_1 \circ S^{-1}$ giữ cố định $0$, $1$ và $\infty$, nên $T_1 = T_2$.
:::

Chứng minh này là một thuật toán. Với các ma trận của @thm:conf-mobius-group, nó cần một phép nghịch đảo và một tích của các ma trận $2 \times 2$.

::: algorithm alg:conf-three-points (Ánh xạ Möbius qua ba cặp điểm)
1. cho $z_1, z_2, z_3$ phân biệt và $w_1, w_2, w_3$ phân biệt trong $\hat{\mathbb{C}}$
2. đặt $S$ là ma trận của @eq:conf-to-zero-one-inf ứng với $z_1, z_2, z_3$, với các nhân tử chứa $\infty$ bị bỏ đi
3. đặt $R$ là cùng ma trận đó ứng với $w_1, w_2, w_3$
4. trả về ma trận $R^{-1} S$
:::

Trong Go ba bước là ba dòng. Chương trình cũng kiểm tra kết quả bằng tỉ số kép và bằng ảnh của một đường tròn.

```go file=examples/N5/mobius/mobius.go region=three
s := ToZeroOneInf(z1, z2, z3)
t := ToZeroOneInf(w1, w2, w3)
return t.Inverse().Compose(s)
```

## Tỉ số kép

::: definition def:conf-cross-ratio (Tỉ số kép)
Cho $z_1, z_2, z_3 \in \hat{\mathbb{C}}$ phân biệt, và cho $z \in \hat{\mathbb{C}}$. **Tỉ số kép** $(z, z_1, z_2, z_3)$ là $S(z)$, trong đó $S$ là ánh xạ Möbius @eq:conf-to-zero-one-inf gửi $z_1, z_2, z_3$ tới $0, 1, \infty$. Với $z, z_1, z_2, z_3 \in \mathbb{C}$,
$$ (z, z_1, z_2, z_3) = \frac{z - z_1}{z - z_3} : \frac{z_2 - z_1}{z_2 - z_3} . $$ {#eq:conf-cross-ratio}
:::

::: lean def:conf-cross-ratio
:::

Các sách sắp thứ tự bốn điểm theo những cách khác nhau. Giá trị của @def:conf-cross-ratio là ảnh của $z$ qua ánh xạ gửi $z_1, z_2, z_3$ tới $0, 1, \infty$, và mỗi thứ tự khác cho một trong sáu giá trị có liên hệ với nhau.

::: theorem thm:conf-cross-ratio (Tính bất biến của tỉ số kép) {lean="none: thư viện này chỉ có phần 1 cho các điểm và ảnh khác vô cùng"}
Cho $z_1, z_2, z_3 \in \hat{\mathbb{C}}$ phân biệt, và cho $z \in \hat{\mathbb{C}}$.

1. Với mỗi ánh xạ Möbius $T$, $(T z, T z_1, T z_2, T z_3) = (z, z_1, z_2, z_3)$.
2. Điểm $z$ nằm trên đường tròn trong $\hat{\mathbb{C}}$ qua $z_1, z_2, z_3$ đúng khi $(z, z_1, z_2, z_3)$ là số thực hoặc $\infty$.
:::

::: proof
1. Cho $S$ gửi $z_1, z_2, z_3$ tới $0, 1, \infty$. Khi đó $S \circ T^{-1}$ gửi $T z_1, T z_2, T z_3$ tới $0, 1, \infty$, nên nó là ánh xạ định nghĩa tỉ số kép của các điểm $T z_j$, theo tính duy nhất trong @prop:conf-three-points. Giá trị của nó tại $T z$ là $S(z)$.
2. Ba điểm phân biệt nằm trên đúng một đường tròn trong $\hat{\mathbb{C}}$, và $S$ ánh xạ đường tròn $C$ này lên một đường tròn qua $0$, $1$ và $\infty$ (@thm:conf-circles). Đường tròn đó là $\mathbb{R} \cup \{\infty\}$. Vì $S$ là một song ánh, $z \in C$ đúng khi $S(z) \in \mathbb{R} \cup \{\infty\}$.
:::

## Điểm đối xứng

Phép đối xứng qua trục thực gửi $z$ tới $\bar z$, và nó giữ cố định trục thực. Tỉ số kép chuyển phép đối xứng này sang mọi đường tròn trong $\hat{\mathbb{C}}$.

::: definition def:conf-symmetric-points (Điểm đối xứng)
Cho $C$ là một đường tròn trong $\hat{\mathbb{C}}$ qua các điểm phân biệt $z_1, z_2, z_3$. Hai điểm $z, z^*$ là các **điểm đối xứng** qua $C$ nếu
$$ (z^*, z_1, z_2, z_3) = \overline{(z, z_1, z_2, z_3)} . $$ {#eq:conf-symmetric}
:::

::: lean def:conf-symmetric-points
:::

Với $C = \mathbb{R} \cup \{\infty\}$, lấy $z_1, z_2, z_3 = 0, 1, \infty$. Khi đó tỉ số kép là ánh xạ đồng nhất, và $z^* = \bar z$. Trong trường hợp tổng quát $S$ ánh xạ $C$ tới $\mathbb{R} \cup \{\infty\}$, và $z, z^*$ đối xứng đúng khi $S(z^*) = \overline{S(z)}$. Định nghĩa không phụ thuộc vào việc chọn ba điểm, vì một cách chọn khác thay đổi $S$ bởi một ánh xạ Möbius giữ cố định $\mathbb{R} \cup \{\infty\}$, và một ánh xạ như vậy có ma trận thực theo @prop:conf-three-points. Với một đường tròn tâm $c$ và bán kính $R$, điểm đối xứng là
$$ z^* = c + \frac{R^2}{\overline{z - c}} , \qquad c^* = \infty . $$ {#eq:conf-symmetric-circle}
Vậy $z^*$ nằm trên tia từ $c$ qua $z$, ở khoảng cách $|z^* - c| = R^2/|z - c|$. Đây là phép nghịch đảo qua đường tròn của hình học sơ cấp. Để chứng minh @eq:conf-symmetric-circle, chú ý rằng $\bar z_j = \bar c + \frac{R^2}{z_j - c} = V(z_j)$ với các điểm của $C$, trong đó $V$ là ánh xạ Möbius $V(w) = \bar c + \frac{R^2}{w - c}$. Theo @thm:conf-cross-ratio,
$$ \overline{(z, z_1, z_2, z_3)} = (\bar z, V z_1, V z_2, V z_3) = (V^{-1} \bar z, z_1, z_2, z_3) , $$
nên $z^* = V^{-1}(\bar z)$, tức là $\bar c + \frac{R^2}{z^* - c} = \bar z$. Đây là @eq:conf-symmetric-circle.

::: theorem thm:conf-symmetry (Nguyên lý đối xứng)
Cho $T$ là một ánh xạ Möbius, và cho $z$ và $z^*$ đối xứng qua một đường tròn $C$ trong $\hat{\mathbb{C}}$. Khi đó $T z$ và $T z^*$ đối xứng qua đường tròn $T(C)$.
:::

::: proof
Đường tròn $T(C)$ đi qua $T z_1, T z_2, T z_3$. Theo @thm:conf-cross-ratio, $(T z^*, T z_1, T z_2, T z_3) = (z^*, z_1, z_2, z_3)$, là liên hợp của $(z, z_1, z_2, z_3) = (T z, T z_1, T z_2, T z_3)$.
:::

::: lean thm:conf-symmetry
:::

Các điểm đối xứng có một hình ảnh không dùng đến tỉ số kép. Hai điểm $z \ne z^*$ không nằm trên $C$ là đối xứng qua $C$ đúng khi mọi đường tròn qua $z$ và $z^*$ cắt $C$ theo góc vuông (@exr:conf-symmetry-orthogonal). @fig:conf-symmetric cho thấy những đường tròn như vậy với đường tròn đơn vị.

::: figure fig:conf-symmetric {fig=n5-conf-symmetric width=0.48}
Đường tròn đơn vị, điểm $z = 0.5 + 0.25i$ và điểm đối xứng của nó $z^* = z/|z|^2 = 1.6 + 0.8i$. Ba đường tròn qua $z$ và $z^*$ và đường thẳng qua cả hai điểm cắt đường tròn đơn vị theo góc vuông. Một đường tròn tâm $m$ và bán kính $\rho$ cắt đường tròn đơn vị theo góc vuông đúng khi $|m|^2 = 1 + \rho^2$.
:::

Nguyên lý đối xứng giúp tìm nhanh các ánh xạ Möbius. Cho một ánh xạ từ nửa mặt phẳng trên lên đĩa đơn vị gửi $a$ tới $0$. Khi đó nó gửi $\bar a$, điểm đối xứng của $a$ qua trục thực, tới $\infty$, điểm đối xứng của $0$ qua đường tròn đơn vị. Vậy nó là $T(z) = k \frac{z - a}{z - \bar a}$, và $|T(0)| = 1$ cho $|k| = 1$.

::: check chk:conf-cross-ratio
1. Tìm ánh xạ Möbius gửi $1, 0, -1$ tới $0, i, \infty$.
2. Tính $(i, 1, -1, -i)$, và từ đó quyết định xem bốn điểm có nằm trên một đường tròn không.
3. Tìm điểm đối xứng của $3$ qua đường tròn $|z - 1| = 1$.
:::
