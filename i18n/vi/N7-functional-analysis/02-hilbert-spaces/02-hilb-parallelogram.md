---
title: Đẳng thức hình bình hành
source: content/N7-functional-analysis/02-hilbert-spaces/02-hilb-parallelogram.md
source_hash: "b1353b11"
translator: agent
reviewed_by: ""
---

Lấy $x = (2, 0)$ và $y = (1, \frac32)$ trong mặt phẳng với chuẩn Euclid. Chúng căng thành hình bình hành của @fig:hilb-parallelogram, với các đường chéo $x + y = (3, \frac32)$ và $x - y = (1, -\frac32)$. Tổng bình phương hai đường chéo là $\frac{45}{4} + \frac{13}{4} = \frac{29}{2}$. Tổng bình phương bốn cạnh cũng là $2 \cdot 4 + 2 \cdot \frac{13}{4} = \frac{29}{2}$. Đẳng thức này đúng với mọi hình bình hành trong mặt phẳng, và nó quyết định chuẩn nào đến từ một tích trong.

::: figure fig:hilb-parallelogram {fig=n7-hilb-parallelogram width=0.6}
Hình bình hành với các cạnh $x = (2, 0)$ và $y = (1, \frac32)$, và các đường chéo $x + y$ và $x - y$ của nó (nét đứt). Tổng bình phương hai đường chéo, $\frac{29}{2}$, bằng tổng bình phương bốn cạnh.
:::

::: definition def:hilb-parallelogram-law (Đẳng thức hình bình hành)
Cho $X$ là một không gian định chuẩn trên $\mathbb{K}$. Chuẩn của nó thỏa mãn **đẳng thức hình bình hành** nếu
$$ \lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 \qquad \text{với mọi } x, y \in X . $$
:::

::: lean def:hilb-parallelogram-law
:::

Nếu chuẩn đến từ một tích trong, thì $\lVert x \pm y \rVert^2 = \lVert x \rVert^2 \pm 2 \operatorname{Re} \langle x, y \rangle + \lVert y \rVert^2$. Cộng hai trường hợp dấu lại, các số hạng chứa $\operatorname{Re} \langle x, y \rangle$ triệt tiêu. Vậy chuẩn của mọi không gian tích trong đều thỏa mãn đẳng thức này, với vô hướng thực hay phức. Trong tam giác có các đỉnh $0$, $x$ và $y$, đẳng thức cho độ dài đường trung tuyến kẻ từ $0$:
$$ \Big\lVert \frac{x + y}{2} \Big\rVert^2 = \frac12 \lVert x \rVert^2 + \frac12 \lVert y \rVert^2 - \frac14 \lVert x - y \rVert^2 . $$
Chứng minh định lý hình chiếu trong N6 dùng đẳng thức ở dạng này.

## Tích trong suy ra từ chuẩn

Trong một không gian tích trong thực, $\langle x, y \rangle = \frac14 \big( \lVert x + y \rVert^2 - \lVert x - y \rVert^2 \big)$, theo khai triển ở trên. Trong một không gian tích trong phức, đẳng thức phân cực của A2 (@prop:cip-polarization) cho
$$ \langle x, y \rangle = \frac14 \sum_{k=0}^{3} i^k \lVert i^k x + y \rVert^2 . $$
Vậy chuẩn xác định tích trong. Ví dụ tiếp theo dùng điều này để khôi phục một tích trong từ một chuẩn.

::: example ex:hilb-polarization-plane (Một tích trong suy ra từ chuẩn của nó)
Trên $\mathbb{R}^2$ cho $\lVert (a, b) \rVert = (a^2 + a b + b^2)^{1/2}$. Phép phân cực thực cho
$$ \langle e_1, e_2 \rangle = \frac14 \big( \lVert (1, 1) \rVert^2 - \lVert (1, -1) \rVert^2 \big) = \frac14 (3 - 1) = \frac12 , $$
và $\langle e_1, e_1 \rangle = \langle e_2, e_2 \rangle = 1$. Vậy chuẩn này đến từ $\langle u, v \rangle = u^{\mathsf T} G v$ với $G = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, một ma trận xác định dương. Mặt cầu đơn vị là elip $a^2 + a b + b^2 = 1$. Các bán trục của nó nằm dọc theo $(1, 1)$ và $(1, -1)$, với độ dài $\sqrt{2/3} \approx 0.816$ và $\sqrt2 \approx 1.414$.
:::

Đẳng thức này chỉ liên quan đến hai vectơ mỗi lần. Jordan và von Neumann đã chứng minh rằng nó cũng là đủ [@jordanvonneumann1935].

::: theorem thm:hilb-jordan-von-neumann (Jordan và von Neumann)
Cho $X$ là một không gian định chuẩn trên $\mathbb{K}$. Có một tích trong trên $X$ với $\langle x, x \rangle = \lVert x \rVert^2$ với mọi $x$ khi và chỉ khi chuẩn thỏa mãn đẳng thức hình bình hành. Khi đó tích trong được cho bởi các công thức phân cực ở trên.
:::

::: proof
Ở trên ta đã chỉ ra rằng chuẩn của một tích trong thỏa mãn đẳng thức này. Với chiều ngược lại khi $\mathbb{K} = \mathbb{R}$, xem @exr:nsp-parallelogram: lời giải của bài đó chỉ ra rằng $s(x, y) = \frac14 \big( \lVert x + y \rVert^2 - \lVert x - y \rVert^2 \big)$ là một dạng song tuyến tính đối xứng với $s(x, x) = \lVert x \rVert^2$.

Cho $\mathbb{K} = \mathbb{C}$. Nếu chỉ dùng vô hướng thực, $X$ là một không gian định chuẩn thực có chuẩn thỏa mãn đẳng thức này, nên trường hợp thực cho ta dạng $s$. Vì $\lVert i z \rVert = \lVert z \rVert$, công thức của $s$ cho $s(i x, i y) = s(x, y)$. Khi đó $s(x, i y) = s(i (-i x), i y) = s(-i x, y) = -s(i x, y)$, và $s(i x, x) = -s(x, i x) = -s(i x, x)$, nên $s(i x, x) = 0$. Đặt
$$ \langle x, y \rangle = s(x, y) + i \, s(i x, y) . $$
Biểu thức này cộng tính và tuyến tính thực theo $y$, vì $s$ có các tính chất đó. Ngoài ra $\langle x, i y \rangle = -s(i x, y) + i \, s(x, y) = i \langle x, y \rangle$, nên nó tuyến tính phức theo $y$. Tiếp theo, $\langle y, x \rangle = s(x, y) + i \, s(x, i y) = s(x, y) - i \, s(i x, y) = \overline{\langle x, y \rangle}$, nên nó tuyến tính liên hợp theo $x$. Cuối cùng $\langle x, x \rangle = s(x, x) = \lVert x \rVert^2$, và số này dương khi $x \ne 0$.
:::

::: lean thm:hilb-jordan-von-neumann
:::

Định lý này có một hình ảnh. Trên một mặt phẳng thực, chuẩn của một tích trong có mặt cầu đơn vị là một elip. Vậy một không gian định chuẩn thực là một không gian tích trong đúng khi mặt cầu đơn vị của mọi mặt phẳng qua $0$ là một elip.

## Các chuẩn không thỏa mãn đẳng thức

Để chỉ ra một chuẩn không đến từ tích trong nào, chỉ cần một cặp $x, y$ không thỏa mãn đẳng thức. @fig:hilb-law-fails cho thấy một cặp như vậy cho $\ell^1$ bên cạnh elip của @ex:hilb-polarization-plane.

::: figure fig:hilb-law-fails {fig=n7-hilb-law-fails width=0.9}
Trái: mặt cầu đơn vị của $\lVert \cdot \rVert_1$ trong mặt phẳng, một hình vuông đứng trên một đỉnh. Các cạnh $e_1$ và $e_2$ có chuẩn $1$, và các đường chéo $e_1 \pm e_2$ có chuẩn $2$, nên đẳng thức trở thành $8 = 4$ và sai. Phải: mặt cầu đơn vị $a^2 + a b + b^2 = 1$ của chuẩn trong @ex:hilb-polarization-plane, một elip có các trục dọc theo $(1, 1)$ và $(1, -1)$.
:::

::: example ex:hilb-law-fails (Các không gian Banach không phải là không gian Hilbert)
1. Trong $\ell^p$ với $1 \le p < \infty$, lấy $e_1$ và $e_2$. Khi đó $\lVert e_1 \pm e_2 \rVert_p = 2^{1/p}$, nên vế trái của đẳng thức là $2 \cdot 2^{2/p}$ và vế phải là $4$. Hai vế bằng nhau chỉ khi $p = 2$.
2. Trong $\ell^\infty$ và trong $c_0$, $\lVert e_1 \pm e_2 \rVert_\infty = 1$, và hai vế là $2$ và $4$.
3. Trong $C[0, 1]$ với chuẩn sup, lấy $f = 1$ và $g(x) = x$. Khi đó $\lVert f + g \rVert_\infty = 2$, $\lVert f - g \rVert_\infty = 1$ và $\lVert f \rVert_\infty = \lVert g \rVert_\infty = 1$. Hai vế là $5$ và $4$.
:::

Vậy các không gian đầy đủ này không phải là không gian Hilbert.

::: check chk:hilb-parallelogram
1. Kiểm tra đẳng thức hình bình hành với $x = (1, 2)$ và $y = (3, -1)$ trong mặt phẳng Euclid.
2. Trong một không gian tích trong thực, $\lVert x + y \rVert = 5$ và $\lVert x - y \rVert = 3$. Tìm $\langle x, y \rangle$.
3. Chuẩn $\lVert (a, b) \rVert = \max(|a|, |b|)$ trên $\mathbb{R}^2$ có mặt cầu đơn vị là một elip không? @thm:hilb-jordan-von-neumann nói gì về chuẩn này?
:::
