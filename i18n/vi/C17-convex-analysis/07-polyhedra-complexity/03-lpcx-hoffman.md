---
title: "Chặn Hoffman"
source: content/C17-convex-analysis/07-polyhedra-complexity/03-lpcx-hoffman.md
source_hash: "fbae9ce4"
translator: agent
reviewed_by: ""
---

Với nửa đường thẳng $x \le 0$ trong $\mathbb{R}$, một điểm $x > 0$ cách tập này một khoảng $x$, và nó vi phạm bất đẳng thức một lượng $x$. Hai số này bằng nhau. Bây giờ lấy hai nửa mặt phẳng có hai đường biên cắt nhau theo một góc nhỏ. Một điểm gần đỉnh góc nhưng nằm ngoài cả hai nửa mặt phẳng chỉ vi phạm mỗi bất đẳng thức một chút, nhưng nó có thể ở xa giao của chúng. Xa đến mức nào, so với mức vi phạm?

Với một vectơ $r$, vectơ $r_+$ có các thành phần $\max(r_i, 0)$. Vậy $\lVert (A x - b)_+ \rVert$ đo mức $x$ vi phạm $A x \le b$. Với một ma trận $M$ có các hàng độc lập tuyến tính, $\sigma_{\min}(M) = \min \{ \lVert M^{\mathsf T} \mu \rVert : \lVert \mu \rVert = 1 \} > 0$ là giá trị kỳ dị nhỏ nhất của nó.

::: definition def:lpcx-hoffman (Số Hoffman) {lean="none: Mathlib chưa xây dựng các giá trị kỳ dị của các ma trận con cho cách dùng này"}
Với $A \ne 0$, số Hoffman là
$$ H(A) = \max \Bigl\{ \frac{1}{\sigma_{\min}(A_J)} : J \subseteq [m] \text{ khác rỗng, các hàng của } A_J \text{ độc lập} \Bigr\} , $$
và $H(0) = 0$. Cận trong định lý ngay sau đây là **chặn sai số Hoffman**.
:::

Không tập độc lập nào chứa một hàng bằng không, nên một hàng như vậy không làm thay đổi $H(A)$. Số này chỉ phụ thuộc vào $A$, không phụ thuộc vào $b$.

::: theorem thm:lpcx-hoffman (Chặn Hoffman) {lean="none: Mathlib chưa xây dựng các giá trị kỳ dị của các ma trận con cho cách dùng này"}
Cho $P = \{ z : A z \le b \}$ khác rỗng. Khi đó với mỗi $x \in \mathbb{R}^n$
$$ d(x, P) \le H(A) \, \lVert (A x - b)_+ \rVert . $$ {#eq:lpcx-hoffman}
:::

::: proof
Nếu $A x \le b$, cả hai vế đều bằng $0$. Trong trường hợp ngược lại, cho $y$ là điểm của $P$ gần $x$ nhất (@thm:cvxs-projection), nên $x \ne y$. Theo phần (2) của @thm:cvxs-projection, $(x - y)^{\mathsf T} z \le (x - y)^{\mathsf T} y$ với mọi $z \in P$. Theo @thm:lpcx-affine-farkas, có $\lambda \ge 0$ với $A^{\mathsf T} \lambda = x - y$ và $b^{\mathsf T} \lambda \le (x - y)^{\mathsf T} y = \lambda^{\mathsf T} A y$. Vậy $\lambda^{\mathsf T}(b - A y) \le 0$. Mỗi số hạng $\lambda_i (b_i - a_i^{\mathsf T} y)$ đều $\ge 0$, nên tất cả bằng $0$, và $\lambda_i > 0$ chỉ với $i \in I(y)$. Theo @lem:cvxs-caratheodory-cone, $x - y = \sum_{i \in J} \mu_i a_i = A_J^{\mathsf T} \mu$ với $\mu \ge 0$, $J \subseteq I(y)$ và các hàng của $A_J$ độc lập. Vì $x \ne y$, $J$ khác rỗng. Với $i \in J$, $a_i^{\mathsf T} y = b_i$, nên
$$ \lVert x - y \rVert^2 = \sum_{i \in J} \mu_i \, a_i^{\mathsf T}(x - y) = \sum_{i \in J} \mu_i (a_i^{\mathsf T} x - b_i) \le \lVert \mu \rVert \, \lVert (A x - b)_+ \rVert . $$
Ngoài ra $\lVert x - y \rVert = \lVert A_J^{\mathsf T} \mu \rVert \ge \sigma_{\min}(A_J) \lVert \mu \rVert$. Kết hợp lại, $\lVert x - y \rVert \le \lVert (A x - b)_+ \rVert / \sigma_{\min}(A_J) \le H(A) \lVert (A x - b)_+ \rVert$.
:::

Chứng minh cho nhiều hơn thế: chỉ các hàng của một tập độc lập $J$ gồm các hàng chặt tại điểm gần nhất tham gia vào cận.

::: example ex:lpcx-wedge (Một miền góc hẹp)
Cho $0 < \theta \le \pi/2$, $a_1 = (-\sin \theta, \cos \theta)$, $a_2 = (0, -1)$ và $b = 0$. Khi đó $P$ là miền góc giữa hai tia có góc cực $0$ và $\theta$. Các hàng $a_1$ và $a_2$ có ma trận Gram với các phần tử $1$ và $-\cos \theta$, và các giá trị riêng của nó là $1 \pm \cos \theta$. Vậy $\sigma_{\min}(A) = \sqrt{1 - \cos \theta} = \sqrt2 \sin(\theta/2)$, và các tập $J$ có một hàng cho $1$. Vậy $H(A) = 1/(\sqrt2 \sin(\theta/2))$. Lấy $x = -t(\cos(\theta/2), \sin(\theta/2))$ với $t > 0$. Mỗi điểm $z$ của $P$ tạo với tia phân giác một góc nhiều nhất là $\theta/2$, nên $x^{\mathsf T} z \le 0$, và điểm gần nhất là $0$. Vậy $d(x, P) = t$. Cả hai phần dư đều bằng $t \sin(\theta/2)$, nên $\lVert (A x)_+ \rVert = \sqrt2 \, t \sin(\theta/2)$ và dấu bằng xảy ra trong @eq:lpcx-hoffman. Với $\theta = \pi/18$, ta được $H(A) = 8.113$ (@fig:lpcx-hoffman).
:::

::: figure fig:lpcx-hoffman {fig=c17-lpcx-hoffman width=0.7}
(a) Miền góc với góc $\theta = \pi/18$ và điểm $x$ cách nó một khoảng $t = 1$. (b) Hình vuông quanh $x$, được phóng to. Hai đoạn nét đứt từ $x$ đến các đường biên có độ dài $\sin(\theta/2) = 0.087$, và chúng là hai phần dư. Khoảng cách bằng $8.113$ lần chuẩn của vectơ phần dư.
:::

Cận này cần các bất đẳng thức tuyến tính. Cho $S$ là tập các $x \in \mathbb{R}^2$ với $x_1^2 + (x_2 - 1)^2 \le 1$ và $x_2 \le 0$. Hình tròn tiếp xúc với đường thẳng tại $0$, nên $S = \{ 0 \}$. Tại $x = (t, 0)$, bất đẳng thức thứ nhất bị vi phạm một lượng $t^2$, và bất đẳng thức thứ hai đúng. Khoảng cách là $t$, nên tỉ số giữa khoảng cách và mức vi phạm là $1/t$, và không hằng số nào chặn được nó khi $t \to 0$.

::: check chk:lpcx-hoffman
1. Tính $H(A)$ cho các hàng $(1, 0)$ và $(1, 1)$.
2. Với $P = \{ x \in \mathbb{R}^2 : x_1 \le 0, \ x_2 \le 0 \}$ và $x = (3, 4)$, hãy so sánh $d(x, P)$ với $\lVert (A x - b)_+ \rVert$.
3. Vì sao $b$ không có mặt trong $H(A)$, mặc dù $P$ phụ thuộc vào $b$?
:::
