---
title: "Định lý mở rộng Dugundji"
source: content/G27-dimension-and-continua/09-absolute-retracts/03-anrs-dugundji.md
source_hash: "985d14ed"
translator: agent
reviewed_by: ""
---

Định lý Tietze mở rộng các ánh xạ vào $\mathbb{R}$. Định lý Dugundji mở rộng các ánh xạ vào một không gian định chuẩn, với các giá trị mới nằm trong bao lồi của các giá trị cũ. Một phân hoạch đơn vị thay cho các tọa độ.

Với một tập $S$ của một không gian vectơ, bao lồi $\operatorname{conv} S$ là tập các tổng $\lambda_1 s_1 + \dots + \lambda_k s_k$ với $s_i \in S$, $\lambda_i \ge 0$ và $\lambda_1 + \dots + \lambda_k = 1$.

::: theorem thm:anrs-dugundji (Định lý mở rộng Dugundji) {lean="none: (new) Mathlib has no extension theorem for maps from a closed set of a metric space into a normed space; the tie waits for Math3/G27/Ch09Retracts.lean"}
Cho $(X, d)$ là một không gian mêtric, cho $A \subseteq X$ là một tập đóng khác rỗng, cho $E$ là một không gian định chuẩn, và cho $f \colon A \to E$ là một ánh xạ. Khi đó có một ánh xạ $F \colon X \to E$ với $F = f$ trên $A$ và $F(X) \subseteq \operatorname{conv} f(A)$.
:::

Kết quả này là **định lý mở rộng Dugundji**. Ý tưởng nằm trong @fig:anrs-dugundji. Mỗi điểm $x$ ở ngoài $A$ nhận một quả cầu có bán kính bằng một nửa khoảng cách từ nó tới $A$, và một điểm $a_x$ của $A$ gần $x$. Trên quả cầu đó, ánh xạ mới dùng giá trị $f(a_x)$.

::: figure fig:anrs-dugundji {fig=g27-anrs-dugundji width=0.85}
Một tập đóng $A$ (màu xám) trong mặt phẳng và một số quả cầu $B_x = B(x, d(x, A) / 2)$ với các điểm $x$ ở ngoài $A$. Mỗi quả cầu nằm cách xa $A$, và các quả cầu nhỏ dần khi $x$ tiến gần $A$. Một đoạn thẳng nối mỗi tâm $x$ với điểm $a_x \in A$ đã chọn cho nó, với $d(x, a_x) < 2 d(x, A)$.
:::

Kế hoạch của chứng minh gồm bốn bước. Phủ $X \setminus A$ bởi các quả cầu $B(x, d(x, A) / 2)$ và lấy một phân hoạch đơn vị phụ thuộc phủ này. Với mỗi quả cầu, chọn một điểm $a_x$ của $A$ cách $x$ chưa tới hai lần khoảng cách từ $x$ tới $A$. Lấy trung bình các giá trị $f(a_x)$ với phân hoạch đơn vị. Gần một điểm $a$ của $A$, mọi điểm đã chọn đều gần $a$, nên $F$ liên tục tại $a$.

::: proof
Nếu $A = X$, lấy $F = f$. Trái lại, tập mở $X \setminus A$ khác rỗng, và $d(x, A) > 0$ với $x \notin A$, vì $A$ đóng.

*Phủ.* Với $x \notin A$, cho $B_x = B(x, d(x, A) / 2)$. Với $y \in B_x$ ta có $d(y, A) \ge d(x, A) - d(x, y) > 0$, nên $B_x \subseteq X \setminus A$, và các quả cầu $B_x$ phủ $X \setminus A$. Không gian $X \setminus A$ khả mêtric, nên nó paracompact và Hausdorff (@thm:metz-stone), và nó có một phân hoạch đơn vị $(\varphi_x)_{x \in X \setminus A}$ phụ thuộc $(B_x)$ (@thm:metz-partition). Với mỗi $x \notin A$, chọn $a_x \in A$ với $d(x, a_x) < 2 d(x, A)$. Điều này làm được, vì $d(x, A)$ là một cận dưới đúng và $2 d(x, A) > d(x, A)$.

*Mở rộng.* Đặt $F(y) = f(y)$ với $y \in A$, và
$$ F(y) = \sum_{x \notin A} \varphi_x(y) \, f(a_x) \qquad (y \notin A) . $$
Mỗi $y \notin A$ có một lân cận mà trên đó chỉ hữu hạn hàm $\varphi_x$ khác không. Trên lân cận đó, tổng là một tổng hữu hạn của các ánh xạ liên tục, nên $F$ liên tục trên tập mở $X \setminus A$. Mỗi giá trị $F(y)$ là một tổ hợp lồi của các điểm $f(a_x)$ của $f(A)$, nên $F(X) \subseteq \operatorname{conv} f(A)$.

*Một đánh giá.* Cho $y \notin A$ và $\varphi_x(y) > 0$. Khi đó $y \in B_x$, nên $d(x, y) < d(x, A) / 2$. Hàm $d(\cdot, A)$ thay đổi nhiều nhất là $d(x, y)$ giữa $x$ và $y$, nên $d(x, A) < d(y, A) + d(x, A) / 2$, tức là $d(x, A) < 2 d(y, A)$. Do đó
$$ d(y, a_x) \le d(y, x) + d(x, a_x) < \tfrac12 d(x, A) + 2 d(x, A) < 5 d(y, A) . $$
Với mỗi $a \in A$ ta có $d(y, A) \le d(y, a)$, và vì vậy
$$ d(a_x, a) \le d(a_x, y) + d(y, a) < 5 d(y, A) + d(y, a) \le 6 d(y, a) . $$

*Tính liên tục trên $A$.* Cho $a \in A$ và $\varepsilon > 0$. Vì $f$ liên tục tại $a$, có $\delta > 0$ sao cho $\lVert f(b) - f(a) \rVert < \varepsilon$ với mọi $b \in A$ có $d(b, a) < \delta$. Cho $d(y, a) < \delta / 6$. Nếu $y \in A$ thì $\lVert F(y) - F(a) \rVert < \varepsilon$, theo cách chọn $\delta$. Nếu $y \notin A$ thì mỗi $x$ với $\varphi_x(y) > 0$ có $d(a_x, a) < 6 d(y, a) < \delta$, theo đánh giá trên. Các hệ số $\varphi_x(y)$ có tổng bằng $1$, nên
$$ \lVert F(y) - f(a) \rVert = \Bigl\lVert \sum_x \varphi_x(y) \bigl( f(a_x) - f(a) \bigr) \Bigr\rVert \le \sum_x \varphi_x(y) \, \lVert f(a_x) - f(a) \rVert < \varepsilon . $$
Vậy $F$ liên tục tại mỗi điểm của $A$, và $F$ liên tục.
:::

Dugundji phủ $X \setminus A$ bởi các tập mở $S_x$ có đường kính nhỏ hơn $\tfrac12 d(x, A)$ và lấy một phủ mịn hơn hữu hạn địa phương. Với mỗi tập $U$ của phủ mịn hơn đó, ông chọn một điểm $x_U \in U$ và một điểm $a_U \in A$ với $d(x_U, a_U) < 2 d(x_U, A)$ [@dugundji1951, Lemma 2.1 and Theorem 4.1]. Ông chứng minh định lý với mỗi không gian lồi địa phương $E$, và @exr:anrs-locally-convex đề nghị bạn làm điều tương tự.

Cho $C$ là một tập lồi khác rỗng của $E$, và cho $f \colon A \to C$. Khi đó $\operatorname{conv} f(A) \subseteq C$, nên mở rộng $F$ nhận giá trị trong $C$. Nếu $A = \emptyset$, một ánh xạ hằng với giá trị trong $C$ mở rộng $f$. Vậy mỗi tập lồi khác rỗng của một không gian định chuẩn là một AE. @sec:anrs-examples dùng sự kiện này cho các quả cầu, các khối lập phương và các đơn hình.

::: check chk:anrs-dugundji
1. Cho $X = \mathbb{R}$, $A = \{ 0, 1 \}$, $E = \mathbb{R}$, $f(0) = -1$ và $f(1) = 1$. Mở rộng $F$ của chứng minh có thể nhận những giá trị nào?
2. Vì sao định lý đòi hỏi $A$ khác rỗng?
3. Vì sao chứng minh chọn $a_x$ với $d(x, a_x) < 2 d(x, A)$, mà không chọn với $d(x, a_x) = d(x, A)$?
:::
