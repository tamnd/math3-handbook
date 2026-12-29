---
title: "Bài tập"
source: content/C17-convex-analysis/08-conic-programs/exercises.md
source_hash: "4b5a9515"
translator: agent
reviewed_by: ""
---

::: exercise exr:cprg-abs-square {level=1}
Cho $x, t \in \mathbb{R}$. Chứng minh rằng $\lvert x \rvert \le t$ khi và chỉ khi $(x, t) \in \mathbb{L}^2$, và cũng khi và chỉ khi $(t - x, t + x) \in \mathbb{R}^2_+$. Chứng minh rằng $x^2 \le t$ khi và chỉ khi $(2 x, t - 1, t + 1) \in \mathbb{L}^3$.
:::

::: exercise exr:cprg-dual-product {level=1}
Cho $K_1 \subseteq E_1$ và $K_2 \subseteq E_2$ là các nón lồi đóng khác rỗng, và trang bị cho $E_1 \times E_2$ tích trong $\langle (x_1, x_2), (y_1, y_2) \rangle = \langle x_1, y_1 \rangle + \langle x_2, y_2 \rangle$. Chứng minh rằng $(K_1 \times K_2)^* = K_1^* \times K_2^*$.
:::

::: exercise exr:cprg-pencil {level=1}
Cho $A(x) = \begin{pmatrix} 1 & x & 0 \\ x & 1 & x \\ 0 & x & 1 \end{pmatrix}$. Có $A(x) \succeq 0$ tại $x = 0$, tại $x = \frac12$ và tại $x = 1$ không? Tìm mọi $x$ với $A(x) \succeq 0$.
:::

::: exercise exr:cprg-four-towns {level=1}
Thêm một thị trấn thứ tư $a_4 = (4, 3)$ vào các thị trấn $a_1 = (0, 0)$, $a_2 = (4, 0)$ và $a_3 = (0, 3)$ của @sec:cprg-opening. Viết bài toán đối ngẫu của @eq:cprg-towns-dual cho bốn thị trấn. Tìm một điểm và bốn vectơ cho hai giá trị bằng nhau, và từ đó tìm tổng nhỏ nhất của bốn khoảng cách.
:::

::: exercise exr:cprg-rank-one {level=1}
Cho $F = \{ X \in \mathbb{S}^2_+ : X_{11} + X_{22} = 2 , \ 2 X_{12} = 1 \}$. Chứng minh rằng $F$ chứa một ma trận hạng 2, và tìm mọi ma trận hạng 1 trong $F$. Chúng xác nhận phần nào của @thm:cprg-barvinok-pataki?
:::

::: exercise exr:cprg-hyperbolic {level=2}
Cho $z \in \mathbb{R}^n$ và $x, y \in \mathbb{R}$. Chứng minh rằng $x \ge 0$, $y \ge 0$ và $x y \ge \lVert z \rVert^2$ cùng đúng khi và chỉ khi $(2 z, x - y, x + y) \in \mathbb{L}^{n+2}$.
:::

::: exercise exr:cprg-three-halves {level=2}
Chứng minh rằng $\{ (x, t) : x \ge 0 , \ x^{3/2} \le t \}$ là tập các $(x, t)$ sao cho có một $s \ge 0$ với $(2 x, t - s, t + s) \in \mathbb{L}^3$ và $(2 s, x - 1, x + 1) \in \mathbb{L}^3$. Dùng @exr:cprg-hyperbolic.
:::

::: exercise exr:cprg-two-largest {level=2}
Cho $X = \operatorname{diag}(3, 1, 0, -2)$. Tìm mọi $s$ tối ưu trong @eq:cprg-sk với $k = 2$, cùng với một $Z$ tối ưu cho mỗi $s$. Sau đó hãy đưa ra $U \in \mathbb{S}^4$ với $0 \preceq U \preceq I$, $\operatorname{tr} U = 2$ và $\langle U, X \rangle = s_2(X)$, và giải thích vì sao $U$ cho thấy không cặp $(s, Z)$ nào làm tốt hơn.
:::

::: exercise exr:cprg-entropy {level=2}
Cho $x \ge 0$, $y > 0$ và $t \in \mathbb{R}$. Chứng minh rằng $x \log (x / y) \le t$, với quy ước $0 \log 0 = 0$, khi và chỉ khi $(-t, x, y) \in K_{\exp}$. Cho $q \in \mathbb{R}^n$ có các thành phần dương với tổng bằng 1. Viết bài toán cực tiểu hóa $\sum_i p_i \log (p_i / q_i)$ trên các $p \ge 0$ với $\sum_i p_i = 1$ bằng các bản sao của $K_{\exp}$, và chứng minh rằng giá trị của nó bằng $0$.
:::

::: exercise exr:cprg-enclosing-ball {level=2}
Cho $a_1, \dots, a_m \in \mathbb{R}^n$. Hình cầu nhỏ nhất chứa các điểm này có bán kính $\min \{ r : \lVert x - a_i \rVert \le r , \ i = 1, \dots, m \}$. Viết bài toán này thành một quy hoạch với $m$ thừa số $\mathbb{L}^{n+1}$. Chứng minh rằng $\sum_i \langle a_i, y_i \rangle \le r$ với mỗi $(x, r)$ chấp nhận được và mọi $y_i \in \mathbb{R}^n$, $s_i \ge 0$ với $\lVert y_i \rVert \le s_i$, $\sum_i s_i = 1$ và $\sum_i y_i = 0$. Tìm hai giá trị bằng nhau cho ba thị trấn của @sec:cprg-opening.
:::

::: exercise exr:cprg-robust-ls {level=2}
Cho $A \in \mathbb{R}^{m \times n}$, $b \in \mathbb{R}^m$ và $P \in \mathbb{R}^{m \times k}$, và đặt $r = A x - b$. Dùng @thm:cprg-s-lemma để chứng minh rằng $\lVert r - P u \rVert^2 \le \tau$ với mọi $u$ thỏa mãn $\lVert u \rVert \le 1$ khi và chỉ khi có một $\lambda \ge 0$ với
$$ \begin{pmatrix} I_m & P & -r \\ P^{\mathsf T} & \lambda I_k & 0 \\ -r^{\mathsf T} & 0 & \tau - \lambda \end{pmatrix} \succeq 0 . $$
Điều kiện này tuyến tính theo $(x, \lambda, \tau)$, nên bài toán làm nhỏ nhất sai số trong trường hợp xấu nhất là một quy hoạch nửa xác định. Kiểm tra kết quả với $m = n = k = 1$, $A = 1$, $b = 0$ và $P = \rho > 0$.
:::

::: exercise exr:cprg-polygon-error {level=2}
(Tính toán) Với $k = 2, \dots, 8$, tính số biến và số bất đẳng thức của @eq:cprg-folds và sai số $\delta(k) = 1/\cos(\pi/2^{k+1}) - 1$ của đa giác của @lem:cprg-folds. Kiểm tra $\delta(k)$ bằng chương trình của @sec:cprg-polyhedral hoặc bằng chương trình của riêng bạn: thử hệ theo nhiều hướng. $\delta(k)$ thay đổi thế nào từ một phép gấp sang phép gấp tiếp theo, và giới hạn của $4^{k+1} \delta(k)$ là gì?
:::

::: exercise exr:cprg-not-exposed {level=2}
Cho $S$ là bao lồi của hai hình tròn đóng bán kính 1 có tâm $(-1, 0)$ và $(1, 0)$, tức là hình sân vận động của @sec:cprg-spectrahedra. Chứng minh rằng $\{ (1, 1) \}$ là một mặt của $S$ nhưng không phải là mặt lộ. Dùng @prop:cprg-faces-exposed để kết luận rằng $S$ không phải là phổ diện.
:::

::: exercise exr:cprg-nuclear {level=2}
Chuẩn hạt nhân $\lVert X \rVert_*$ của một ma trận thực cỡ $m \times n$ là tổng các giá trị kỳ dị của nó. Chứng minh rằng $\lVert X \rVert_* \le 1$ khi và chỉ khi có $W_1 \in \mathbb{S}^m$ và $W_2 \in \mathbb{S}^n$ với
$$ \begin{pmatrix} W_1 & X \\ X^{\mathsf T} & W_2 \end{pmatrix} \succeq 0 \quad \text{và} \quad \operatorname{tr} W_1 + \operatorname{tr} W_2 \le 2 . $$
Vậy hình cầu đơn vị của chuẩn hạt nhân là một bóng của phổ diện.
:::

::: exercise exr:cprg-tower {level=3}
Chứng minh @thm:cprg-ben-tal-nemirovski. Cho $L = \lceil \log_2 n \rceil$. Ở tầng $\ell = 1, \dots, L$, ghép cặp theo thứ tự các thành phần mà tầng $\ell - 1$ để lại; nếu còn thừa một thành phần cuối, nó được chuyển lên tầng trên mà không đổi. Mỗi cặp $(a, b)$ nhận một biến mới $y$ và một bản sao của @eq:cprg-folds cho $(a, b, y)$ với $k_\ell$ phép gấp. Đặt thành phần cuối cùng bằng $t$. (a) Chứng minh rằng $(x, t)$ nằm trong bóng khi và chỉ khi $V(x) \le t$, trong đó $V$ áp dụng $G_{k_\ell}$ cho mỗi cặp, từng tầng một. (b) Chứng minh rằng $V(x) \le \lVert x \rVert \le \prod_\ell (1 + \delta(k_\ell)) \, V(x)$. (c) Chọn $k_\ell$ với $\delta(k_\ell) \le \varepsilon/2^{\ell+1}$, và hoàn tất chứng minh. (d) Đếm số biến và số bất đẳng thức.
:::

::: exercise exr:cprg-rank-sharp {level=3}
Cho $F$ như trong @thm:cprg-barvinok-pataki. (a) Chứng minh rằng mọi điểm cực biên của $F$ có hạng $r$ với $r (r + 1)/2 \le m$. (b) Với mỗi $r \ge 1$ và $n \ge r$, hãy đưa ra một hệ $m = r (r + 1)/2$ phương trình trong $\mathbb{S}^n$ sao cho $F$ khác rỗng và không có phần tử nào có hạng nhỏ hơn $r$. (c) Với $n = r$, hãy làm cho $F$ chỉ gồm một điểm.
:::

::: exercise exr:cprg-three-forms {level=3}
Cho $q(x) = (x_1^2 - x_2^2, \ 2 x_1 x_2, \ x_1^2 + x_2^2)$ trên $\mathbb{R}^2$. Chứng minh rằng $q(\mathbb{R}^2)$ là biên $\{ (u, v, w) : w = (u^2 + v^2)^{1/2} \}$ của $\mathbb{L}^3$, và nó không lồi. Vậy @thm:cprg-dines không còn đúng với ba dạng, mặc dù dạng thứ ba xác định dương. Tổng quát hơn, chứng minh rằng ba dạng toàn phương độc lập tuyến tính trên $\mathbb{R}^2$ không bao giờ có ảnh lồi.
:::

::: exercise exr:cprg-lorentz-transitive {level=3}
Với $\varphi \in \mathbb{R}$, cho $B_\varphi$ tác động lên $(u, t) \in \mathbb{R}^n \times \mathbb{R}$ theo $u_1 \mapsto u_1 \cosh \varphi - t \sinh \varphi$ và $t \mapsto t \cosh \varphi - u_1 \sinh \varphi$, với $u_2, \dots, u_n$ giữ nguyên. Chứng minh rằng $B_\varphi \in \operatorname{Aut}(\mathbb{L}^{n+1})$. Kết hợp các ánh xạ như vậy với các ánh xạ trực giao của $u$ và với các phép co giãn để biến mỗi điểm trong của $\mathbb{L}^{n+1}$ thành $(0, 1)$, mà không dùng @thm:cprg-cone-of-squares.
:::

::: exercise exr:cprg-polyhedral-symmetric {level=3}
Cho $K \subseteq \mathbb{R}^n$ là một nón chính thường đa diện. Chứng minh rằng nếu $K$ thuần nhất, thì $K = M \mathbb{R}^n_+$ với một ma trận khả nghịch $M$ cỡ $n \times n$. Kết luận rằng một nón chính thường đa diện là nón đối xứng chỉ khi nó là $\mathbb{R}^n_+$, sai khác một song ánh tuyến tính.
:::

::: exercise exr:cprg-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian tích trong thực. Nón Lorentz trong `E × ℝ` là tập các `(x, t)` với `‖x‖ ≤ t`. Chứng minh rằng `(y, s)` nằm trong nón đối ngẫu của nó khi và chỉ khi nó nằm trong nón:
```lean
theorem lorentz_self_dual (y : E) (s : ℝ) :
    (∀ (x : E) (t : ℝ), ‖x‖ ≤ t → 0 ≤ ⟪x, y⟫_ℝ + t * s) ↔ ‖y‖ ≤ s
```
:::

## Cùng trao đổi

- Mỗi mục kết thúc với một họ nón. Những bài toán nào trong lĩnh vực của bạn có hàm chi phí tuyến tính và một nón, và chúng cần nón nào?
- Tháp các phép gấp thay một nón Lorentz bằng nhiều bất đẳng thức tuyến tính. Khi nào bạn sẽ chọn quy hoạch tuyến tính, mặc dù nó lớn hơn?
- S-bổ đề đúng với hai hàm bậc hai và không còn đúng với ba hàm. Chính xác thì chứng minh dùng số hai ở chỗ nào?
- Các tự đẳng cấu của một nón đối xứng đưa mỗi điểm trong đến mọi điểm trong khác. Một phương pháp đi xuyên qua phần trong có thể dùng điều này như thế nào?
