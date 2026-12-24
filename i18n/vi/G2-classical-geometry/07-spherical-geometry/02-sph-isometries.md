---
title: Các phép đẳng cự của mặt cầu
source: content/G2-classical-geometry/07-spherical-geometry/02-sph-isometries.md
source_hash: "9e1416e3"
translator: agent
reviewed_by: ""
---

Một chuyển động của mặt cầu giữ nguyên mọi khoảng cách. Trong mục này ta chứng minh rằng các chuyển động là các ma trận trực giao, và mỗi chuyển động là một tích của nhiều nhất ba phép đối xứng.

::: definition def:sph-isometry (Phép đẳng cự của mặt cầu)
Một **phép đẳng cự của mặt cầu** là một ánh xạ $f : S^2 \to S^2$ sao cho $d(f(x), f(y)) = d(x, y)$ với mọi $x$ và $y$ trong $S^2$.
:::

::: lean def:sph-isometry
:::

Vì $d(x, y) = \arccos \langle x, y \rangle$ và arccos là đơn ánh, một ánh xạ $f$ của mặt cầu là một phép đẳng cự đúng khi nó giữ nguyên tích trong: $\langle f(x), f(y) \rangle = \langle x, y \rangle$ với mọi $x$ và $y$.

## Phép đối xứng

Một đường tròn lớn $C$ có cực $n$ nằm trong mặt phẳng trực giao với $n$, và phép phản xạ của $\mathbb{R}^3$ qua mặt phẳng này là ma trận Householder $I - 2 n n^{\mathsf{T}}$.

::: definition def:sph-reflection (Phép đối xứng qua một đường tròn lớn)
**Phép đối xứng qua một đường tròn lớn** $C$ có cực $n$ là ánh xạ
$$\sigma_C(x) = x - 2 \langle x, n \rangle n$$
từ $S^2$ vào $S^2$.
:::

::: lean def:sph-reflection
:::

Ánh xạ $\sigma_C$ giữ cố định mỗi điểm của $C$, và $\sigma_C \circ \sigma_C$ là ánh xạ đồng nhất. Nó là một ma trận trực giao có định thức $-1$, nên nó giữ nguyên tích trong và là một phép đẳng cự. Với xích đạo, $\sigma_C(x_1, x_2, x_3) = (x_1, x_2, -x_3)$.

::: lemma lem:sph-swap (Phép đối xứng hoán đổi hai điểm)
Cho $x \ne y$ là các điểm của $S^2$, và cho $C$ là đường tròn lớn có cực $n = (x - y)/|x - y|$. Khi đó $\sigma_C(x) = y$ và $\sigma_C(y) = x$. Một điểm $z$ của $S^2$ thỏa $d(z, x) = d(z, y)$ đúng khi $z$ nằm trên $C$.
:::

::: proof
Ta có $\langle x, x - y \rangle = 1 - \langle x, y \rangle$ và $|x - y|^2 = 2 - 2 \langle x, y \rangle$. Vậy $2 \langle x, n \rangle n = 2 (1 - \langle x, y \rangle)(x - y)/|x - y|^2 = x - y$, và $\sigma_C(x) = x - (x - y) = y$. Vì $\sigma_C$ là nghịch đảo của chính nó, $\sigma_C(y) = x$. Với khẳng định thứ hai, $d(z, x) = d(z, y)$ đúng khi và chỉ khi $\langle z, x \rangle = \langle z, y \rangle$, tức là khi $\langle z, x - y \rangle = 0$.
:::

::: lean lem:sph-swap
:::

## Mọi phép đẳng cự

Mỗi ma trận trực giao $A \in \mathrm{O}(3)$ giữ nguyên tích trong, nên nó biến mặt cầu thành chính nó và là một phép đẳng cự. Điều ngược lại là định lý chính của mục này.

::: theorem thm:sph-isometries (Các phép đẳng cự của mặt cầu) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi phép đẳng cự của $S^2$ là thu hẹp của một ma trận trực giao duy nhất. Vậy các phép đẳng cự của mặt cầu tạo thành một nhóm, đó là $\mathrm{O}(3)$.
:::

::: proof
Cho $f$ là một phép đẳng cự, và cho $e_1, e_2, e_3$ là cơ sở chính tắc. Các vectơ $f(e_1), f(e_2), f(e_3)$ trực chuẩn, vì $f$ giữ nguyên tích trong. Cho $A$ là ma trận có các cột này. Khi đó $A$ trực giao và $A e_i = f(e_i)$.

Ánh xạ $g = A^{-1} \circ f$ là một phép đẳng cự của $S^2$ giữ cố định $e_1$, $e_2$ và $e_3$. Với $x \in S^2$ và mỗi $i$,
$$\langle g(x), e_i \rangle = \langle g(x), g(e_i) \rangle = \langle x, e_i \rangle.$$
Vậy $g(x)$ và $x$ có cùng các tọa độ, và $g(x) = x$. Do đó $f(x) = A x$ với mỗi $x$. Ma trận là duy nhất, vì các cột của nó là $f(e_1)$, $f(e_2)$, $f(e_3)$.
:::

Chứng minh cho thấy nhiều hơn: một phép đẳng cự giữ cố định ba điểm không cùng nằm trên một đường tròn lớn là ánh xạ đồng nhất (@exr:sph-fix-three). Các phép đẳng cự có định thức $1$ tạo thành nhóm con $\mathrm{SO}(3)$ của các phép quay, mà Chương 3 nghiên cứu chi tiết. Ánh xạ xuyên tâm đối là ma trận $-I$, có định thức $-1$.

## Ba phép đối xứng

Chương 2 chứng minh rằng mỗi phép đẳng cự của mặt phẳng là một tích của nhiều nhất ba phép phản xạ qua các đường thẳng. Điều tương tự đúng trên mặt cầu, với các đường tròn lớn thay cho các đường thẳng. @fig:sph-reflections đi theo chứng minh.

::: theorem thm:sph-three-reflections (Ba phép đối xứng) {lean="none: chứng minh cần mô tả các phép đẳng cự của mặt cầu bằng ma trận trực giao, mà thư viện này chưa phát biểu"}
Mỗi phép đẳng cự của $S^2$ là một tích của nhiều nhất ba phép đối xứng qua các đường tròn lớn.
:::

::: proof
Cho $f$ là một phép đẳng cự. Nếu $f(e_1) \ne e_1$, cho $\sigma_1$ là phép đối xứng hoán đổi $f(e_1)$ và $e_1$, lấy từ @lem:sph-swap, và đặt $f_1 = \sigma_1 \circ f$. Nếu không, đặt $f_1 = f$. Trong cả hai trường hợp, $f_1$ giữ cố định $e_1$.

Tương tự, cho $\sigma_2$ hoán đổi $f_1(e_2)$ và $e_2$, và đặt $f_2 = \sigma_2 \circ f_1$. Cực của $\sigma_2$ là một bội của $f_1(e_2) - e_2$, vectơ này trực giao với $e_1$, nên $f_2$ giữ cố định $e_1$ và $e_2$.

Điểm $f_2(e_3)$ là một vectơ đơn vị trực giao với $e_1$ và $e_2$, nên nó là $e_3$ hoặc $-e_3$. Theo tính duy nhất trong @thm:sph-isometries, $f_2$ là ánh xạ đồng nhất hoặc phép đối xứng $\sigma_3$ qua xích đạo. Mỗi phép đối xứng là nghịch đảo của chính nó, nên $f = \sigma_1 \circ \sigma_2 \circ f_2$, một tích của nhiều nhất ba phép đối xứng.
:::

::: figure fig:sph-reflections {fig=g2-sph-reflections width=1}
Chứng minh của @thm:sph-three-reflections cho một tam giác $XYZ$ và ảnh của nó qua một phép đẳng cự $f$ có định thức $-1$. (a) Phép đối xứng $\sigma_1$ hoán đổi $f(X)$ và $X$. (b) Phép đối xứng $\sigma_2$ giữ cố định $X$ và đưa đỉnh thứ hai tới $Y$. (c) Giờ ảnh có chung cạnh $XY$ với $XYZ$, và phép đối xứng $\sigma_3$ qua đường tròn lớn $XY$ đưa nó lên $XYZ$.
:::

Định thức của một phép đối xứng là $-1$, nên một tích của $k$ phép đối xứng có định thức $(-1)^k$. Do đó một phép quay là một tích của không hoặc hai phép đối xứng, và một phép đẳng cự có định thức $-1$ là một tích của một hoặc ba phép đối xứng. Hai phép đối xứng qua các đường tròn lớn gặp nhau tại $\pm u$ dưới góc $\theta$ cho phép quay quanh $u$ một góc $2\theta$ (@exr:sph-two-reflections).

::: check chk:sph-isometries
1. Viết ra phép đối xứng hoán đổi $(1, 0, 0)$ và $(0, 1, 0)$. Đường tròn lớn nào là gương của nó?
2. Ánh xạ xuyên tâm đối có phải là một phép đối xứng qua một đường tròn lớn không? Nó cần bao nhiêu phép đối xứng?
3. Một phép đẳng cự giữ cố định $e_1$ và $e_2$ và không phải là ánh xạ đồng nhất. Nó là gì?
:::
