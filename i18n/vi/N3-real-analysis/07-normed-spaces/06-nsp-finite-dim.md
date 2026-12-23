---
title: Không gian định chuẩn hữu hạn chiều
source: content/N3-real-analysis/07-normed-spaces/06-nsp-finite-dim.md
source_hash: "349ee304"
translator: agent
reviewed_by: ""
---

Trên các không gian hàm, hai chuẩn có thể cho các dãy hội tụ khác nhau, và một ánh xạ tuyến tính có thể không liên tục. Trên $\mathbb{R}^n$, cả hai điều đó đều không thể xảy ra. Mục này chứng minh lý do, đó là tính compact của mặt cầu, và chỉ ra rằng hình cầu đơn vị compact khi và chỉ khi không gian hữu hạn chiều.

Một danh sách $e_1, \dots, e_n$ các vectơ của $V$ là một [cơ sở]{.idx} của $V$ khi mỗi $x \in V$ là một tổng $x = c_1 e_1 + \dots + c_n e_n$ với đúng một danh sách số thực $c_1, \dots, c_n$, các tọa độ của $x$. Một không gian vectơ có một cơ sở hữu hạn là một không gian hữu hạn chiều, và mọi cơ sở của nó có cùng số vectơ $n$, gọi là [số chiều]{.idx} của nó. Các tọa độ biến $V$ thành $\mathbb{R}^n$: ánh xạ $c \mapsto \sum c_k e_k$ là một song ánh tuyến tính từ $\mathbb{R}^n$ lên $V$. Các không gian $\ell^1$ và $C[0, 1]$ không hữu hạn chiều. Chẳng hạn, các hàm $1, x, x^2, \dots$ của $C[0, 1]$ độc lập tuyến tính: một tổng $\sum_{k \le n} c_k x^k$ là hàm không chỉ khi mọi $c_k$ đều bằng $0$.

::: proposition prop:nsp-norms-equivalent (Chuẩn trong không gian hữu hạn chiều)
Trên một không gian vectơ hữu hạn chiều, hai chuẩn bất kỳ đều tương đương.
:::

::: proof
Cố định một cơ sở $e_1, \dots, e_n$ của $V$, và đặt $\lVert x \rVert_1 = \sum_k |c_k|$ với $x = \sum_k c_k e_k$. Đây là một chuẩn trên $V$. Sự tương đương của các chuẩn là một quan hệ tương đương, nên chỉ cần chỉ ra rằng mỗi chuẩn $\lVert \cdot \rVert$ trên $V$ tương đương với $\lVert \cdot \rVert_1$. Đặt $B = \max_k \lVert e_k \rVert$. Bất đẳng thức tam giác cho
$$ \lVert x \rVert \le \sum_k |c_k| \, \lVert e_k \rVert \le B \lVert x \rVert_1 . $$
Với cận còn lại, đặt $\varphi(c) = \lVert \sum_k c_k e_k \rVert$ với $c \in \mathbb{R}^n$. Theo cùng bất đẳng thức đó và @prop:nsp-norm-metric, $|\varphi(c) - \varphi(c')| \le B \sum_k |c_k - c_k'|$. Vậy $\varphi$ liên tục trên $\mathbb{R}^n$ với chuẩn $\lVert \cdot \rVert_1$. Mặt cầu $S = \{ c \in \mathbb{R}^n : \sum_k |c_k| = 1 \}$ đóng và bị chặn, và các chuẩn $\lVert \cdot \rVert_1$ và $\lVert \cdot \rVert_2$ của $\mathbb{R}^n$ là tương đương. Vậy $S$ compact theo @thm:cpt-heine-borel. Theo @thm:mcont-extreme-value, $\varphi$ đạt giá trị nhỏ nhất $a$ trên $S$ tại một điểm $c$ nào đó. Khi đó $a > 0$, vì $\sum_k c_k e_k \ne 0$ với $c \ne 0$. Với $x \ne 0$, vectơ $x/\lVert x \rVert_1$ có các tọa độ nằm trong $S$, nên $\lVert x \rVert \ge a \lVert x \rVert_1$.
:::

::: corollary cor:nsp-finite-dim (Các hệ quả)
Cho $V$ là một không gian định chuẩn hữu hạn chiều.

1. Không gian $V$ đầy đủ.
2. Mỗi không gian con hữu hạn chiều của một không gian định chuẩn $W$ là một tập đóng của $W$.
3. Mỗi ánh xạ tuyến tính từ $V$ vào một không gian định chuẩn đều bị chặn.
4. Một tập con của $V$ compact khi và chỉ khi nó đóng và bị chặn.
:::

::: proof
Đặt $\Phi(c) = \sum_k c_k e_k$ với một cơ sở của $V$. Theo @prop:nsp-norms-equivalent, có $a, b > 0$ với $a \lVert c \rVert_1 \le \lVert \Phi(c) \rVert \le b \lVert c \rVert_1$. Vậy $\Phi$ và ánh xạ ngược của nó là các ánh xạ Lipschitz. Chúng gửi dãy Cauchy thành dãy Cauchy, dãy hội tụ thành dãy hội tụ, và tập bị chặn thành tập bị chặn. Phần 1 suy ra từ tính đầy đủ của $\mathbb{R}^n$ (@prop:cmpl-rm-complete). Phần 2 suy ra từ phần 1 và @thm:cmpl-closed-subspace. Với phần 3, cho $T$ tuyến tính. Khi đó
$$ \lVert Tx \rVert \le \sum_k |c_k| \, \lVert Te_k \rVert \le \Big( \max_k \lVert Te_k \rVert \Big) \lVert x \rVert_1 \le \frac{\max_k \lVert Te_k \rVert}{a} \lVert x \rVert . $$
Với phần 4, cho $A \subseteq V$ đóng và bị chặn. Nghịch ảnh của nó qua $\Phi$ đóng và bị chặn trong $\mathbb{R}^n$, nên nó compact theo @thm:cpt-heine-borel. Ảnh $A$ của nó qua $\Phi$ compact theo @thm:mcont-compact-image. Các tập compact là đóng và bị chặn trong mỗi không gian mêtric, theo @prop:cpt-closed-bounded.
:::

::: lean cor:nsp-finite-dim
:::

## Bổ đề Riesz

Trong không gian vô hạn chiều, phần 4 không còn đúng. Trong $\ell^2$, các vectơ đơn vị $e_k$ có $d_2(e_j, e_k) = \sqrt 2$ với $j \ne k$, và do đó hình cầu đơn vị đóng không compact (@prop:cpt-l2-ball). Chứng minh đó dùng các góc vuông giữa các $e_k$. Một không gian định chuẩn tổng quát không có góc, và bổ đề tiếp theo thay thế chúng.

::: theorem thm:nsp-riesz-lemma (Bổ đề Riesz)
Cho $V$ là một không gian định chuẩn, $Y$ là một không gian con đóng với $Y \ne V$, và $0 < \theta < 1$. Khi đó có một $x \in V$ với $\lVert x \rVert = 1$ và $\lVert x - y \rVert \ge \theta$ với mọi $y \in Y$.
:::

::: proof
Lấy $v \in V$ nằm ngoài $Y$, và đặt $d = \inf_{y \in Y} \lVert v - y \rVert$ là khoảng cách từ nó tới $Y$. Khi đó $d > 0$: nếu không, các điểm của $Y$ tiến gần $v$ tùy ý, và $v$ nằm trong bao đóng của $Y$, tức là $Y$. Vì $d/\theta > d$ nên có một $y_0 \in Y$ với $\lVert v - y_0 \rVert \le d/\theta$. Đặt $x = (v - y_0)/\lVert v - y_0 \rVert$, nên $\lVert x \rVert = 1$. Với $y \in Y$, vectơ $y' = y_0 + \lVert v - y_0 \rVert \, y$ nằm trong $Y$, và
$$ \lVert x - y \rVert = \frac{\lVert v - y' \rVert}{\lVert v - y_0 \rVert} \ge \frac{d}{d/\theta} = \theta . $$
:::

::: lean thm:nsp-riesz-lemma
:::

@fig:nsp-riesz-lemma minh họa chứng minh trong mặt phẳng với chuẩn $\lVert \cdot \rVert_\infty$, nơi mặt cầu đơn vị là một hình vuông.

::: figure fig:nsp-riesz-lemma {fig=n3-nsp-riesz-lemma width=0.55}
Chứng minh bổ đề Riesz trong $\mathbb{R}^2$ với chuẩn max, cho một đường thẳng $Y$ và $\theta = 0.6$. Dải tô bóng chứa các điểm có khoảng cách tới $Y$ nhỏ hơn $\theta$. Điểm $y_0 \in Y$ thỏa mãn $\lVert v - y_0 \rVert \le d/\theta$, và vectơ đơn vị $x$ theo hướng của $v - y_0$ nằm trên hình vuông, ở ngoài dải.
:::

::: corollary cor:nsp-compact-ball (Hình cầu đơn vị compact)
Hình cầu đơn vị đóng $\{ x \in V : \lVert x \rVert \le 1 \}$ của một không gian định chuẩn $V$ compact khi và chỉ khi $V$ hữu hạn chiều.
:::

::: proof
Nếu $V$ hữu hạn chiều thì hình cầu đóng và bị chặn, và nó compact theo @cor:nsp-finite-dim. Cho $V$ vô hạn chiều. Lấy một $x_1$ bất kỳ với $\lVert x_1 \rVert = 1$. Giả sử $x_1, \dots, x_n$ đã được chọn. Các tổng của chúng với hệ số thực tạo thành một không gian con hữu hạn chiều $Y_n$, đóng theo @cor:nsp-finite-dim, và $Y_n \ne V$. Bổ đề Riesz với $\theta = \tfrac12$ cho một $x_{n+1}$ với $\lVert x_{n+1} \rVert = 1$ và $\lVert x_{n+1} - y \rVert \ge \tfrac12$ với mọi $y \in Y_n$, nói riêng với $y = x_1, \dots, x_n$. Dãy $(x_n)$ trong hình cầu đơn vị có $\lVert x_n - x_m \rVert \ge \tfrac12$ với $m \ne n$, nên không dãy con nào là dãy Cauchy, và không dãy con nào hội tụ. Theo @thm:cpt-sequential-equivalence, hình cầu không compact.
:::

::: lean cor:nsp-compact-ball
:::

Vậy các tập đóng và bị chặn của $C[0, 1]$, $\ell^1$ và $c_0$ không nhất thiết compact, và một hàm liên tục trên một tập như vậy có thể không có giá trị lớn nhất. Chương 10 mô tả các tập compact của $C(K)$: theo định lý Arzelà-Ascoli, đó là các tập đóng, bị chặn và đồng liên tục.

::: check chk:nsp-finite-dim
1. Tìm các hằng số tốt nhất $a$ và $b$ với $a \lVert x \rVert_1 \le \lVert x \rVert_\infty \le b \lVert x \rVert_1$ trên $\mathbb{R}^3$.
2. Cho $V$ là các đa thức bậc không quá $2$ trên $[0, 1]$. Ánh xạ $p \mapsto p'$ có bị chặn trên $V$ với chuẩn sup không?
3. Trong $\ell^\infty$, cho $Y$ là không gian con gồm các dãy có $x_1 = 0$. Tìm một vectơ đơn vị $x$ với $\lVert x - y \rVert_\infty \ge 1$ với mọi $y \in Y$.
:::

## Chuẩn trên R^n và ma trận {#sec:nsp-link-n2 link=N2,A1}

Chương này lặp lại N2, Chương 1, cho các không gian tổng quát. N2 định nghĩa một [[norm]] trên $\mathbb{R}^n$ (@def:rn-norm) và các chuẩn tương đương (@def:equivalent-norms). N2 chứng minh rằng mọi chuẩn trên $\mathbb{R}^n$ đều tương đương (@thm:norms-equivalent) bằng định lý Bolzano-Weierstrass, theo từng tọa độ. @prop:nsp-norms-equivalent mang điều này sang mỗi không gian hữu hạn chiều, với tính compact của một mặt cầu thay cho các dãy. Cả [[operator-norm]] của một ma trận (@def:operator-norm), cận $\lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$ (@prop:operator-norm-bound) và tính liên tục của các ánh xạ tuyến tính của $\mathbb{R}^n$ (@prop:linear-maps-continuous) đều là trường hợp $V = \mathbb{R}^n$ của @def:nsp-operator-norm và @cor:nsp-finite-dim. N2 dùng chúng cho đạo hàm của một ánh xạ của $\mathbb{R}^n$, và Chương 11 của tập này dùng $L(V, W)$ cho đạo hàm của một ánh xạ giữa các không gian Banach.

Các không gian vectơ của chương này là [[vector-space]] của A1 (@def:vector-space), với trường $\mathbb{R}$. A1 định nghĩa không gian con (@def:subspace), cơ sở (@def:basis) và số chiều (@def:dimension), và chứng minh rằng mọi cơ sở của một không gian hữu hạn chiều có cùng số phần tử. Khái niệm [[linear-map]] của A1 (@def:linear-map) chính là ánh xạ tuyến tính của @sec:nsp-operators. A1 làm việc với mọi ánh xạ tuyến tính. Trong không gian vô hạn chiều, các ánh xạ bị chặn là lớp hữu ích, vì chỉ chúng là liên tục.
