---
title: "Một hàm chắn cho nón"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/06-hpbl-barrier.md
source_hash: "78838c8d"
translator: agent
reviewed_by: ""
---

Các phương pháp điểm trong cho quy hoạch tuyến tính và quy hoạch nửa xác định dùng các hàm chắn $-\sum_i \log x_i$ (@def:ipm-log-barrier) và $-\log \det X$ (@prop:ipm-socp-barrier). Cả hai đều có dạng $-\log p$ với một đa thức hyperbolic $p$. Mục này chứng minh rằng $-\log p$ là một hàm chắn tốt cho mọi nón hyperbolic.

::: theorem thm:hpbl-barrier (Hàm chắn của một nón hyperbolic) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$, bậc $m \ge 1$, và cho $\varphi(x) = -\log p(x)$ trên tập lồi mở $\Lambda_{++} = \Lambda_{++}(p, e)$.

1. $\varphi$ lồi và tự tương hợp (@def:ipm-self-concordant): với $x \in \Lambda_{++}$ và $h \in \mathbb{R}^n$,
$$ \big\lvert D^3 \varphi(x)[h, h, h] \big\rvert \le 2 \big( D^2 \varphi(x)[h, h] \big)^{3/2} . $$
2. $\varphi(t x) = \varphi(x) - m \log t$ với $t > 0$. Do đó $\langle \nabla \varphi(x), x \rangle = -m$ và $\langle \nabla \varphi(x), h \rangle^2 \le m \, D^2 \varphi(x)[h, h]$.
3. Nếu $x_k \in \Lambda_{++}$ và $x_k \to \bar x$ với $\bar x$ nằm trên biên của $\Lambda_+$, thì $\varphi(x_k) \to +\infty$.
4. Ma trận Hesse $\nabla^2 \varphi(x)$ xác định dương với mọi $x \in \Lambda_{++}$ khi và chỉ khi $\Lambda_+$ không chứa đường thẳng nào.
:::

::: proof
Cố định $x \in \Lambda_{++}$ và $h \in \mathbb{R}^n$. Theo @thm:hpbl-garding, phần 2, $p$ hyperbolic theo hướng $x$, với cùng các nón. Cho $\mu_1, \dots, \mu_m$ là các trị riêng của $h$ theo hướng $x$, nên $p(h - t x) = p(x) \prod_i (\mu_i - t)$. Với $s \ne 0$, tính thuần nhất cho
$$ p(x + s h) = s^m p\Big( h + \frac{x}{s} \Big) = p(x) \prod_{i=1}^m (1 + s \mu_i) , $$ {#eq:hpbl-line}
và hai vế đều là đa thức theo $s$, nên đẳng thức này cũng đúng với $s = 0$. Với $\lvert s \rvert$ nhỏ, mọi thừa số đều dương, và $\psi(s) = \varphi(x + s h) = \varphi(x) - \sum_i \log (1 + s \mu_i)$. Do đó
$$ \psi'(0) = -\sum_i \mu_i , \qquad \psi''(0) = \sum_i \mu_i^2 , \qquad \psi'''(0) = -2 \sum_i \mu_i^3 . $$
Đây là $D \varphi(x)[h]$, $D^2 \varphi(x)[h, h]$ và $D^3 \varphi(x)[h, h, h]$.

(1) Hàm $\varphi$ thuộc lớp $C^\infty$, vì $p > 0$ trên $\Lambda_{++}$, và $\Lambda_{++}$ mở và lồi theo @thm:hpbl-garding. Vì $\psi''(0) \ge 0$ với mọi $x$ và $h$, ma trận Hesse nửa xác định dương, và $\varphi$ lồi (@prop:cvxf-hessian-test). Tiếp theo,
$$ \Big\lvert \sum_i \mu_i^3 \Big\rvert \le \max_i \lvert \mu_i \rvert \sum_i \mu_i^2 \le \Big( \sum_i \mu_i^2 \Big)^{1/2} \sum_i \mu_i^2 = \Big( \sum_i \mu_i^2 \Big)^{3/2} . $$
Đây là bất đẳng thức tại $s = 0$. Tại một $s$ khác, áp dụng nó tại điểm $x + s h$.

(2) $p(t x) = t^m p(x)$ cho công thức của $\varphi(t x)$. Đạo hàm của nó theo $t$ tại $t = 1$ là $\langle \nabla \varphi(x), x \rangle = -m$. Theo bất đẳng thức Cauchy-Schwarz, $(\sum_i \mu_i)^2 \le m \sum_i \mu_i^2$.

(3) Trên biên, $\lambda_m(\bar x) = 0$, nên $p(\bar x) = 0$ theo @eq:hpbl-factor. Vì $p$ liên tục và dương trên $\Lambda_{++}$, $p(x_k) \to 0$ từ phía trên.

(4) $D^2 \varphi(x)[h, h] = 0$ khi và chỉ khi mọi $\mu_i = 0$. Theo @rem:hpbl-lines, áp dụng cho hướng $x$, điều này xảy ra khi và chỉ khi $h \in \Lambda_+ \cap (-\Lambda_+)$, và $\Lambda_+ \cap (-\Lambda_+) \ne \{ 0 \}$ khi và chỉ khi $\Lambda_+$ chứa một đường thẳng.
:::

Theo phần 2, $\varphi$ là một hàm chắn thuần nhất lôgarit với tham số $m$, bậc của $p$; Chương 11 nghiên cứu các hàm chắn như vậy. Güler chứng minh các sự kiện này và chỉ ra rằng mọi nón thuần nhất đều có một hàm chắn dạng này [@guler1997]. Với $\mathbb{R}^n_+$ tham số là $n$, với nón Lorentz nó là $2$ trong mọi số chiều, và với $\mathbb{S}^d_+$ nó là $d$.

Với $e_2$ trên $\mathbb{R}^3$ tại $x = \mathbf{1}$, ta có $p(x) = 3$, $\nabla p(x) = (2, 2, 2)$ và $\nabla^2 p = J - I$, với $J$ là ma trận có mọi phần tử bằng một. Vậy
$$ \nabla^2 \varphi(x) = \frac{\nabla p \, \nabla p^{\mathsf T}}{p^2} - \frac{\nabla^2 p}{p} = \frac{4 J}{9} - \frac{J - I}{3} = \frac{J}{9} + \frac{I}{3} , $$
với trị riêng $\frac23$ theo hướng $\mathbf{1}$ và $\frac13$ trên mặt phẳng $\mathbf{1}^\perp$. Với $h = (1, -1, 0)$, $e_2(h - t \mathbf{1}) = 3 t^2 - 1$, nên $\mu = \pm 1/\sqrt3$ và $D^2 \varphi(x)[h, h] = \frac13 + \frac13 = \frac23$, khớp với $h^{\mathsf T} \nabla^2 \varphi(x) h$.

## Quy hoạch hyperbolic

::: definition def:hpbl-program (Quy hoạch hyperbolic) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cho $p$ hyperbolic theo hướng $e$ trên $\mathbb{R}^n$, bậc $m \ge 1$. Cho $A : \mathbb{R}^n \to \mathbb{R}^k$ tuyến tính, $b \in \mathbb{R}^k$ và $c \in \mathbb{R}^n$. **Quy hoạch hyperbolic** với các dữ liệu này là
$$ \text{cực tiểu hóa } \langle c, x \rangle \quad \text{với ràng buộc } A x = b , \ x \in \Lambda_+(p, e) . $$
:::

Theo @thm:hpbl-garding, nón $\Lambda_+(p, e)$ đóng và lồi, nên một quy hoạch hyperbolic là một quy hoạch nón (@def:cprg-conic-program). Với $p = x_1 \cdots x_n$, nó là một quy hoạch tuyến tính, và với $p = \det$ trên $\mathbb{S}^d$, nó là một quy hoạch nửa xác định (@def:ipm-sdp). Một tích $p(x) q(y)$ của các đa thức hyperbolic theo các biến riêng rẽ là hyperbolic theo hướng $(e, f)$, và nón của nó là $\Lambda_+(p, e) \times \Lambda_+(q, f)$ (@exr:hpbl-product). Vậy các tích của các dạng Lorentz cho các quy hoạch nón bậc hai. Chương 12 giải các quy hoạch nón bằng các hàm chắn như vậy, nên các phương pháp của nó áp dụng được cho mọi quy hoạch hyperbolic.

::: check chk:hpbl-barrier
(a) Với $p = x_1 \cdots x_n$, viết @eq:hpbl-line và các số $\mu_i$. (b) Từ ví dụ trên, tìm $\langle \nabla \varphi(\mathbf{1}), \mathbf{1} \rangle$ với $e_2$ trên $\mathbb{R}^3$, và so sánh với phần 2.
:::
