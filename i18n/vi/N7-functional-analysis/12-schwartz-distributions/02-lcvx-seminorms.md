---
title: "Nửa chuẩn và không gian lồi địa phương"
source: content/N7-functional-analysis/12-schwartz-distributions/02-lcvx-seminorms.md
source_hash: "5eee7590"
translator: agent
reviewed_by: ""
---

Các hàm $p_k$ của Mục 12.1 có mọi tính chất của một chuẩn trừ một tính chất: một vectơ khác không có thể có giá trị $0$.

::: definition def:lcvx-seminorm (Nửa chuẩn)
Một **nửa chuẩn** trên một không gian vectơ phức (hoặc thực) $X$ là một hàm $p : X \to [0, \infty)$ với
$$ p(x + y) \le p(x) + p(y) \quad \text{và} \quad p(\lambda x) = |\lambda| \, p(x) \qquad (x, y \in X , \ \lambda \in \mathbb{C}) . $$
Một họ $\mathcal{P}$ các nửa chuẩn trên $X$ là tách điểm nếu với mỗi $x \ne 0$ có một $p \in \mathcal{P}$ với $p(x) \ne 0$.
:::

::: lean def:lcvx-seminorm
:::

Mục 4.2 đã gặp nửa chuẩn trong định lý Hahn-Banach phức. Mỗi nửa chuẩn có $p(0) = 0$ và $|p(x) - p(y)| \le p(x - y)$, và hạt nhân $\{ x : p(x) = 0 \}$ của nó là một không gian con. Giá trị lớn nhất của hữu hạn nửa chuẩn là một nửa chuẩn.

## Tôpô của một họ nửa chuẩn

Cho $\mathcal{P}$ là một họ nửa chuẩn trên $X$. Với $x \in X$, hữu hạn phần tử $p_1, \dots, p_k \in \mathcal{P}$ và $r > 0$, đặt
$$ U(x; p_1, \dots, p_k; r) = \{ y \in X : \max_{i \le k} p_i(y - x) < r \} . $$ {#eq:lcvx-basic}
Gọi $G \subseteq X$ là mở nếu mỗi $x \in G$ có một tập @eq:lcvx-basic nằm trong $G$. Hai tập @eq:lcvx-basic tại $x$ chứa một tập thứ ba, với hợp của hai danh sách và bán kính nhỏ hơn. Một điểm $y$ của @eq:lcvx-basic có $U(y; p_1, \dots, p_k; r - s)$ nằm trong tập đó, trong đó $s = \max_i p_i(y - x)$. Vậy các tập mở lập thành một tôpô, và các tập @eq:lcvx-basic là mở.

@fig:lcvx-seminorms cho thấy hai nửa chuẩn trên $\mathbb{R}^2$. Tập $p_1 < 1$ với $p_1(x) = |x_1|$ là một dải, vì $p_1$ triệt tiêu trên trục $x_2$. Với $p_2(x) = \frac12 (|x_1| + |x_2|)$ nó là một hình vuông, và với $\max(p_1, p_2)$ là một hình lục giác.

::: figure fig:lcvx-seminorms {fig=n7-lcvx-seminorms width=0.95}
Trái: dải nơi $|x_1| < 1$. Giữa: hình vuông nơi $\frac12 (|x_1| + |x_2|) < 1$. Phải: tập nơi cả hai bất đẳng thức đúng. Mỗi tập là lồi và đối xứng qua $0$.
:::

::: definition def:lcvx-locally-convex (Không gian lồi địa phương)
Một **không gian vectơ tôpô** là một không gian vectơ phức (hoặc thực) với một tôpô Hausdorff mà trong đó phép cộng $X \times X \to X$ và phép nhân với vô hướng $\mathbb{C} \times X \to X$ (hoặc $\mathbb{R} \times X \to X$) là liên tục. Một **không gian lồi địa phương** là một không gian vectơ phức (hoặc thực) $X$ với một họ nửa chuẩn tách điểm $\mathcal{P}$ và tôpô của $\mathcal{P}$.
:::

::: lean def:lcvx-locally-convex
:::

Một không gian lồi địa phương là một không gian vectơ tôpô. Với $x \ne y$, chọn $p \in \mathcal{P}$ với $p(x - y) > 0$. Khi đó $U(x; p; r)$ và $U(y; p; r)$ với $r = \frac12 p(x - y)$ là rời nhau. Các phép toán là liên tục, vì
$$ p((x + y) - (x_0 + y_0)) \le p(x - x_0) + p(y - y_0) , $$
$$ p(\lambda x - \lambda_0 x_0) \le |\lambda - \lambda_0| \, \big( p(x_0) + p(x - x_0) \big) + |\lambda_0| \, p(x - x_0) . $$
Một dãy $x_j \to x$ khi và chỉ khi $p(x_j - x) \to 0$ với mỗi $p \in \mathcal{P}$. Mỗi tập @eq:lcvx-basic là lồi, và tên gọi đến từ đó.

::: example ex:lcvx-spaces (Các không gian lồi địa phương)
1. Một không gian định chuẩn, với họ $\{ \lVert \cdot \rVert \}$.
2. $C(\mathbb{R})$ với các nửa chuẩn $p_k$ của Mục 12.1. Tôpô này là tôpô hội tụ compact của G1.
3. $C^\infty[0, 1]$ với các chuẩn $q_k$ của Mục 12.1.
4. Không gian $\mathbb{R}^{\mathbb{N}}$ gồm mọi dãy số thực, với vô hướng thực và $p_n(x) = |x_n|$. Một dãy hội tụ khi và chỉ khi mỗi tọa độ hội tụ, nên đây là tôpô tích.
5. Với một không gian định chuẩn $X$, các nửa chuẩn $x \mapsto |f(x)|$ với $f \in X^*$ cho tôpô yếu (@def:wtop-weak), và các nửa chuẩn $f \mapsto |f(x)|$ trên $X^*$ cho tôpô yếu-sao (@def:wtop-weak-star).
:::

## Ánh xạ tuyến tính liên tục

::: proposition prop:lcvx-continuity (Tính liên tục qua các nửa chuẩn)
Cho $X$ và $Y$ là các không gian lồi địa phương với các họ $\mathcal{P}$ và $\mathcal{Q}$, và cho $T : X \to Y$ là tuyến tính. Các điều sau tương đương.

1. $T$ liên tục.
2. $T$ liên tục tại $0$.
3. Với mỗi $q \in \mathcal{Q}$ có một hằng số $C$ và hữu hạn phần tử $p_1, \dots, p_k \in \mathcal{P}$ với
$$ q(T x) \le C \max_{i \le k} p_i(x) \qquad (x \in X) . $$ {#eq:lcvx-bound}
:::

::: proof
Phần 1 cho phần 2. Giả sử phần 2, và cho $q \in \mathcal{Q}$. Nghịch ảnh của $\{ y : q(y) < 1 \}$ chứa một tập $U(0; p_1, \dots, p_k; r)$. Đặt $m = \max_i p_i(x)$. Nếu $m > 0$ thì $t x$ với $t = r/(2 m)$ nằm trong tập đó, nên $q(T x) < 1/t = 2 m / r$. Nếu $m = 0$ thì $q(T x) < 1/t$ với mỗi $t > 0$, nên $q(T x) = 0$. Đây là @eq:lcvx-bound với $C = 2/r$.

Giả sử phần 3, và cho $U(T x; q_1, \dots, q_l; r)$ là một tập cơ sở. Viết các cận @eq:lcvx-bound cho $q_1, \dots, q_l$ với cùng một hằng số $C > 0$ và cùng một danh sách $p_1, \dots, p_k$. Nếu $\max_i p_i(y - x) < r/C$ thì $q_j(T y - T x) < r$ với mỗi $j$. Vậy $T$ liên tục tại $x$.
:::

::: lean prop:lcvx-continuity
:::

Vậy một phiếm hàm tuyến tính $f$ trên $X$ liên tục khi và chỉ khi $|f(x)| \le C \max_{i \le k} p_i(x)$ với một $C$ và các $p_i \in \mathcal{P}$ nào đó. Cùng lập luận đó chứng tỏ rằng một nửa chuẩn $q$ trên $X$ liên tục khi và chỉ khi $q \le C \max_{i \le k} p_i$. Các phiếm hàm tuyến tính liên tục trên $X$ lập thành đối ngẫu $X'$.

## Định lý Hahn-Banach

Các chứng minh của Mục 4.6 dùng chuẩn ở đúng một chỗ: một hình cầu nằm trong một tập lồi mở chặn phiếm hàm Minkowski của tập đó. Một tập cơ sở làm được cùng việc ấy.

::: theorem thm:lcvx-hahn-banach (Định lý Hahn-Banach trong một không gian lồi địa phương)
Cho $X$ là một không gian lồi địa phương với họ $\mathcal{P}$.

1. Cho $M$ là một không gian con của $X$, và cho $g$ là một phiếm hàm tuyến tính trên $M$ với $|g(x)| \le C \max_{i \le k} p_i(x)$ với $x \in M$, trong đó $p_1, \dots, p_k \in \mathcal{P}$. Khi đó $g$ có một mở rộng $f \in X'$ với cùng cận đó trên $X$.
2. Cho $A$ là một tập con lồi đóng khác rỗng của $X$, và cho $x_0 \notin A$. Khi đó có một $f \in X'$ với $\sup_{x \in A} \operatorname{Re} f(x) < \operatorname{Re} f(x_0)$.
3. Với mỗi $x \ne 0$ có một $f \in X'$ với $f(x) \ne 0$.
:::

::: proof
Phần 1. Hàm $C \max_i p_i$ là một nửa chuẩn trên $X$. Theo @thm:hahn-complex, $g$ có một mở rộng tuyến tính $f$ với $|f| \le C \max_i p_i$ trên $X$, và $f \in X'$ theo @prop:lcvx-continuity.

Phần 2. Trước hết cho $V$ là một tập lồi mở với $0 \in V$ và $x_0 \notin V$. Chứng minh của @lem:hahn-point-open vẫn dùng được, với $X$ xem như một không gian thực, sau hai thay đổi. $V$ chứa một tập cơ sở $U(0; p_1, \dots, p_k; r)$ thay cho một hình cầu, nên phiếm hàm Minkowski có $p_V \le \max_i p_i / r$. Ngoài ra $V = \{ p_V < 1 \}$, vì $V$ mở. Phiếm hàm thực $F$ của chứng minh đó có $F \le p_V$, nên $|F| \le \max_i p_i / r$, và $F(x) < F(x_0)$ với $x \in V$. Khi đó $f(x) = F(x) - i F(i x)$ thuộc $X'$, với $\operatorname{Re} f = F$.

Bây giờ cho $A$ đóng, và tịnh tiến để $0 \in A$. Có $p_1, \dots, p_k$ và $\eta > 0$ với $U(x_0; p_1, \dots, p_k; \eta) \cap A = \emptyset$. Đặt $W = U(0; p_1, \dots, p_k; \eta)$. Khi đó $V = A + W$ là mở, lồi, chứa $0$ và không chứa $x_0$. Bước thứ nhất cho $f$ với $\operatorname{Re} f(a) + \operatorname{Re} f(w) < \operatorname{Re} f(x_0)$ với $a \in A$ và $w \in W$. Vì $f \ne 0$ và $W$ là tập hút, $s = \sup_W \operatorname{Re} f > 0$, và $\sup_A \operatorname{Re} f \le \operatorname{Re} f(x_0) - s$.

Phần 3. Chọn $p \in \mathcal{P}$ với $p(x) > 0$, rồi áp dụng phần 1 cho $M = \mathbb{C} x$ và $g(t x) = t \, p(x)$, với $|g(t x)| = p(t x)$.
:::

::: lean thm:lcvx-hahn-banach
:::

## Một không gian không có chuẩn liên tục

::: corollary cor:lcvx-no-norm (Một không gian không có chuẩn liên tục)
Không có chuẩn nào trên $\mathbb{R}^{\mathbb{N}}$ liên tục đối với tôpô tích. Vậy không có chuẩn nào cho tôpô tích.
:::

::: proof
Cho $\lVert \cdot \rVert$ là một chuẩn liên tục. Theo nhận xét sau @prop:lcvx-continuity, $\lVert x \rVert \le C \max_{n \le N} |x_n|$ với một $C$ và một $N$ nào đó. Vectơ đơn vị $e_{N + 1}$ có $\max_{n \le N} |(e_{N + 1})_n| = 0$, nên $\lVert e_{N + 1} \rVert = 0$, điều này sai với một chuẩn. Một chuẩn cho tôpô thì liên tục đối với tôpô đó, nên không có chuẩn nào cho nó.
:::

::: lean cor:lcvx-no-norm
:::

Cùng chứng minh đó đúng cho $C(\mathbb{R})$, với một $g$ khác không triệt tiêu trên $[-k, k]$. Không gian $C^\infty[0, 1]$ có các chuẩn liên tục, là các $q_k$, nhưng vẫn không có chuẩn nào cho tôpô của nó (@exr:lcvx-smooth-no-norm).

::: check chk:lcvx-seminorms
1. Hàm $p(x) = |x_1 - x_2|$ có phải là một nửa chuẩn trên $\mathbb{R}^2$ không? Mô tả tập $p < 1$.
2. Trên $C(\mathbb{R})$, chứng tỏ rằng $T g(x) = g(2 x)$ liên tục, với một cận @eq:lcvx-bound.
3. Trên $C(\mathbb{R})$, phiếm hàm $g \mapsto \int_0^5 g(x) \, dx$ có liên tục không? Cho $C$ và nửa chuẩn.
:::
