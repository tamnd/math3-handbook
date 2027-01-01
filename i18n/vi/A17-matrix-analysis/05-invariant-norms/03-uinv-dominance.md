---
title: Định lý so sánh chuẩn của Fan
source: content/A17-matrix-analysis/05-invariant-norms/03-uinv-dominance.md
source_hash: "8de4ad66"
translator: agent
reviewed_by: ""
---

Mục 5.1 đã chỉ ra hai ma trận mà các chuẩn của chúng được sắp theo hai thứ tự ngược nhau trong hai chuẩn bất biến unita. Khi nào một ma trận nhỏ hơn một ma trận khác trong mọi chuẩn như vậy? Có vô hạn chuẩn như vậy, nhưng $n$ chuẩn trong số đó là đủ.

::: theorem thm:uinv-dominance (Định lý so sánh chuẩn của Fan) {lean="none: Mathlib không có chuẩn bất biến unita"}
Với $A, B \in M_n$, các điều sau tương đương.

1. $\lVert A \rVert_{(k)} \le \lVert B \rVert_{(k)}$ với $k = 1, \dots, n$.
2. $\sigma(A) \prec_w \sigma(B)$.
3. $\lVert A \rVert_\Phi \le \lVert B \rVert_\Phi$ với mọi hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^n$.
:::

::: proof
Các danh sách $\sigma(A)$ và $\sigma(B)$ giảm, nên $S_k(\sigma(A)) = \lVert A \rVert_{(k)}$ và $S_k(\sigma(B)) = \lVert B \rVert_{(k)}$. Do đó phần 1 và phần 2 nói cùng một điều. Phần 2 kéo theo phần 3 theo phần 2 của @lem:uinv-gauge-monotone, vì các giá trị kỳ dị là $\ge 0$. Phần 3 kéo theo phần 1, vì mỗi $\Phi_{(k)}$ là một hàm cỡ đối xứng.
:::

Ta gọi @thm:uinv-dominance là **định lý so sánh chuẩn của Fan**. Định lý này biến mỗi quan hệ trội yếu giữa các giá trị kỳ dị thành một bất đẳng thức trong mọi chuẩn bất biến unita. Để chứng minh một bất đẳng thức trong mọi chuẩn như vậy, chỉ cần chứng minh nó cho $n$ chuẩn Ky Fan.

::: example ex:uinv-no-dominance (Không ma trận nào nhỏ hơn)
Cho $X = \operatorname{diag}(3, 0)$ và $Y = \operatorname{diag}(2.5, 2.5)$, như ở Mục 5.1. Khi đó $\lVert X \rVert_{(1)} = 3 > 2.5 = \lVert Y \rVert_{(1)}$, nhưng $\lVert X \rVert_{(2)} = 3 < 5 = \lVert Y \rVert_{(2)}$. Vậy không có $\sigma(X) \prec_w \sigma(Y)$ và cũng không có $\sigma(Y) \prec_w \sigma(X)$. Theo định lý, có một chuẩn bất biến unita trong đó $X$ lớn hơn, và có một chuẩn trong đó $Y$ lớn hơn. Mặt khác, $Z = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ có các trị riêng $3$ và $-1$, nên $\sigma(Z) = (3, 1)$. Vì $3 \le 3$ và $3 \le 4$, ma trận $X$ nhiều nhất bằng $Z$ trong mọi chuẩn bất biến unita.
:::

Với các ma trận chéo, định lý cho một hình ảnh. Cố định $y \in \mathbb{R}^2$ và xét các danh sách $x$ với $\Phi(x) \le \Phi(y)$ với mọi hàm cỡ đối xứng $\Phi$. Áp dụng định lý cho $\operatorname{diag}(x)$ và $\operatorname{diag}(y)$. Theo phần 3 của @thm:uinv-von-neumann, $\Phi(x) = \lVert \operatorname{diag}(x) \rVert_\Phi$, và $\sigma(\operatorname{diag}(x)) = |x|^\downarrow$. Vậy đây là các danh sách $x$ với $|x|^\downarrow \prec_w |y|^\downarrow$. Với $y = (2, 1)$, điều này nghĩa là $\max(|x_1|, |x_2|) \le 2$ và $|x_1| + |x_2| \le 3$, và đó là hình bát giác của @fig:uinv-dominance.

::: figure fig:uinv-dominance {fig=a17-uinv-dominance width=0.95}
Các danh sách $x \in \mathbb{R}^2$ với $\Phi(x) \le \Phi(2, 1)$ với mọi hàm cỡ đối xứng $\Phi$ tạo thành hình bát giác được tô nền, với các đỉnh $(\pm 2, \pm 1)$ và $(\pm 1, \pm 2)$. Các đường cong là các tập $\Phi(x) = \Phi(2, 1)$ với $\Phi_\infty$ (hình vuông xanh dương), $\Phi_1$ (hình vuông xanh mòng két), $\Phi_2$ (đường tròn cam) và $\Phi_4$ (đỏ). Tất cả đều đi qua chấm đen $(2, 1)$. Hãy để ý rằng hình bát giác là phần chung của hai hình vuông Ky Fan, và các quả cầu khác chứa nó.
:::

Các cận @eq:uinv-gauge-bounds cho danh sách $\sigma(A)$ so sánh mỗi chuẩn bất biến unita với chuẩn toán tử và chuẩn vết.

::: corollary cor:uinv-between (Giữa chuẩn toán tử và chuẩn vết) {lean="none: Mathlib không có chuẩn bất biến unita"}
Với mỗi hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^n$ và mỗi $A \in M_n$,
$$ \Phi(e_1) \lVert A \rVert \le \lVert A \rVert_\Phi \le \Phi(e_1) \lVert A \rVert_1 . $$
Nói riêng $\lVert A \rVert \le \lVert A \rVert_\Phi$ khi $\Phi(e_1) = 1$, và $\lVert A \rVert_\Phi$ là một hàm liên tục của $A$.
:::

::: proof
Áp dụng @eq:uinv-gauge-bounds cho $x = \sigma(A)$. Khi đó $\max_i |x_i| = \sigma_1(A) = \lVert A \rVert$ và $\sum_i |x_i| = \lVert A \rVert_1$. Với tính liên tục, $|\lVert A \rVert_\Phi - \lVert B \rVert_\Phi| \le \lVert A - B \rVert_\Phi \le \Phi(e_1)\lVert A - B \rVert_1$, và $\lVert A - B \rVert_1 \le n \lVert A - B \rVert \le n \lVert A - B \rVert_F$, số này nhỏ khi mọi phần tử của $A - B$ nhỏ.
:::

Mọi chuẩn $\Phi_p$ và $\Phi_{(k)}$ đều có $\Phi(e_1) = 1$. Trong số mọi chuẩn bất biến unita có $\Phi(e_1) = 1$, chuẩn toán tử là nhỏ nhất và chuẩn vết là lớn nhất.

::: check chk:uinv-dominance
1. Ma trận $\operatorname{diag}(2, 2)$ có nhiều nhất bằng $\operatorname{diag}(3, 1/2)$ trong mọi chuẩn bất biến unita không?
2. Chứng minh rằng $\lVert A \rVert_{(k)} \le k\lVert A \rVert$ với $A \in M_n$ và $1 \le k \le n$.
3. Với những số thực $t$ nào thì $\operatorname{diag}(t, 1)$ nhiều nhất bằng $\operatorname{diag}(3, 1)$ trong mọi chuẩn bất biến unita?
:::
