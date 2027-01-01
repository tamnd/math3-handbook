---
title: "Tính bị trội và điểm bất động"
source: content/G27-dimension-and-continua/09-absolute-retracts/07-anrs-domination.md
source_hash: "52246212"
translator: agent
reviewed_by: ""
---

Sai khác một đồng luân, một ANR compact giống như một đa diện hữu hạn. Về điểm bất động, một AR compact giống như một đĩa.

Một không gian $Y$ bị trội bởi một không gian $P$ khi có các ánh xạ $\varphi \colon Y \to P$ và $\psi \colon P \to Y$ với $\psi \circ \varphi \simeq \mathrm{id}_Y$.

::: theorem thm:anrs-domination (Bị trội bởi một đa diện) {lean="none: Mathlib has no absolute neighbourhood retracts or nerves; the tie waits for Math3/G27/Ch09Retracts.lean"}
Mỗi ANR compact khác rỗng $Y$ bị trội bởi một đa diện hữu hạn.
:::

::: proof
Lấy $Y \subseteq W \subseteq C$ và $r \colon W \to Y$ như trong @sec:anrs-examples, với một mêtric trên $Y$. Nếu $W = C$ thì đặt $\eta = 1$. Trái lại, hàm $y \mapsto d(y, C \setminus W)$ liên tục và dương trên tập compact $Y$, nên nó có một giá trị nhỏ nhất $\eta > 0$. Trong cả hai trường hợp, $B_C(y, \eta) \subseteq W$ với mỗi $y \in Y$. Cho $\delta = \eta / 2$.

Nhờ tính compact, có các điểm $y_1, \dots, y_n$ của $Y$ sao cho các tập $U_i = Y \cap B_C(y_i, \delta)$ phủ $Y$. Lấy một phân hoạch đơn vị $(\varphi_i)$ phụ thuộc phủ này (@thm:metz-partition), cho $K$ là thần kinh của phủ (@def:pcpt-nerve), và cho $\varphi \colon Y \to |K|$ là ánh xạ chính tắc $y \mapsto (\varphi_1(y), \dots, \varphi_n(y))$. Ánh xạ này liên tục theo @thm:pcpt-nerve-map, và $K$ hữu hạn. Cho $\tilde\psi(t) = \sum_i t_i y_i$ với $t \in |K|$. Đây là một ánh xạ liên tục vào không gian vectơ chứa $C$.

Cho $t \in |K|$. Tập mang của $t$ là một đơn hình của $K$, nên các tập $U_i$ với $t_i > 0$ có một điểm chung $z$. Khi đó $\lVert y_i - z \rVert < \delta$ với các chỉ số $i$ này, và do đó $\lVert \tilde\psi(t) - z \rVert < \delta$. Vậy $\tilde\psi(t) \in B_C(z, \eta) \subseteq W$, và $\psi = r \circ \tilde\psi$ là một ánh xạ $|K| \to Y$.

Cho $y \in Y$. Nếu $\varphi_i(y) > 0$ thì $y \in U_i$, nên $\lVert y_i - y \rVert < \delta$. Vậy $\lVert \tilde\psi(\varphi(y)) - y \rVert < \delta$, và đoạn thẳng từ $y$ tới $\tilde\psi(\varphi(y))$ nằm trong quả cầu lồi $B_C(y, \eta) \subseteq W$. Do đó $H(y, s) = r((1 - s) y + s \tilde\psi(\varphi(y)))$ là một đồng luân từ $\mathrm{id}_Y$ tới $\psi \circ \varphi$.
:::

Vậy các bất biến đồng luân của một ANR compact là các co rút của các bất biến của một đa diện hữu hạn, như @exr:anrs-homology chỉ ra cho đồng điều. Borsuk hỏi liệu mỗi ANR compact có kiểu đồng luân của một đa diện hữu hạn hay không. West chứng minh rằng mỗi ANR compact tương đương đồng luân với một phức CW hữu hạn [@west1977]. Chứng minh của ông dùng các đa tạp lấy $Q$ làm mô hình. Đây là chủ đề của một chương sau về khối lập phương Hilbert.

Một không gian $Y$ có tính chất điểm bất động khi mỗi ánh xạ $Y \to Y$ có một điểm bất động. Tính chất này truyền sang các không gian đồng phôi.

::: proposition prop:anrs-fixed-point (Điểm bất động) {lean="none: Mathlib has no Brouwer fixed point theorem; the tie waits for Math3/G27/Ch09Retracts.lean"}
1. Khối lập phương Hilbert $Q$ có tính chất điểm bất động.
2. Mỗi AR compact có tính chất điểm bất động.
:::

::: proof
*Phần 1.* Cho $f \colon Q \to Q$ là một ánh xạ. Với $n \ge 1$, cho $p_n \colon Q \to I^n$ là ánh xạ giữ lại các tọa độ $0, \dots, n - 1$, và cho $i_n \colon I^n \to Q$ là ánh xạ đặt các số $0$ sau các tọa độ ấy. Ánh xạ $p_n \circ f \circ i_n \colon I^n \to I^n$ có một điểm bất động $x^{(n)}$ theo định lý Brouwer (@cor:exc-brouwer, định lý này đúng cho $I^n \cong D^n$). Đặt $q_n = i_n(x^{(n)})$. Khi đó $f(q_n)_k = (q_n)_k$ với $k < n$.

Không gian $Q$ compact và khả mêtric, nên có một dãy con $q_{n_l}$ tiến tới một điểm $q$. Cố định $k$. Với $n_l > k$ ta có $f(q_{n_l})_k = (q_{n_l})_k$. Cả hai vế là các hàm liên tục của điểm, nên khi qua giới hạn ta có $f(q)_k = q_k$. Điều này đúng với mỗi $k$, nên $f(q) = q$.

*Phần 2.* Cho $Y$ là một AR compact. Nó khác rỗng, và nó thỏa tiên đề đếm được thứ hai vì nó compact và khả mêtric. Theo @cor:metz-separable, có một phép nhúng $e \colon Y \to Q$. Tập $Y' = e(Y)$ compact, nên nó đóng, và có một phép co rút $\rho \colon Q \to Y'$. Cho $g \colon Y' \to Y'$ là một ánh xạ. Theo phần 1, $g \circ \rho$ có một điểm bất động $q$. Khi đó $q = g(\rho(q)) \in Y'$, nên $\rho(q) = q$ và $g(q) = q$. Vậy $Y'$ có tính chất điểm bất động, và do đó $Y$ cũng có tính chất này.
:::

Phép quay $x \mapsto -x$ của $S^1$ không có điểm bất động. Vậy một ANR compact không nhất thiết có tính chất điểm bất động, và phần 2 cần một AR.

::: check chk:anrs-domination
1. Chứng minh của @thm:anrs-domination có thể lấy $\delta = \eta$ không?
2. Chỉ ra rằng phần 2 của @prop:anrs-fixed-point không đúng cho AR $\mathbb{R}$, một không gian không compact.
3. Theo @prop:anrs-fixed-point, không gian cái lược có tính chất điểm bất động không?
:::
