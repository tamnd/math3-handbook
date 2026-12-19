---
title: "Lời giải"
source: content/C4-optimization/04-lagrange-duality/solutions.md
source_hash: "1179dd03"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ldual-function
Hàm Lagrange $x^2 + \lambda (2 - x)$ đạt cực tiểu theo $x$ tại $x = \lambda / 2$, nên $q(\lambda) = 2\lambda - \frac14 \lambda^2$. Hàm lõm này lớn nhất tại $\lambda = 4$, với giá trị $4$. Giá trị đó bằng $p^* = 4$, đạt tại $x = 2$.
:::

::: answer chk:ldual-weak
Theo @eq:ldual-running và công thức cho $q$, $q(1.8) = (1 + 16.2 - 3.24)/2.8 = 13.96/2.8 \approx 4.9857$. Đối ngẫu yếu cho $q(1.8) \le p^* \le f(2.1) = 5.41$. Vậy $f(2.1)$ lớn hơn $p^*$ không quá $5.41 - 4.9857 \approx 0.424$. Thực ra $p^* = 5$, và khoảng cách thật là $0.41$.
:::

::: answer chk:ldual-saddle
Với mỗi $x$, supremum của $\sin(x + y)$ theo $y$ là $1$, nên vế phải bằng $1$. Với mỗi $y$, infimum theo $x$ là $-1$, nên vế trái bằng $-1$. Bất đẳng thức $-1 \le 1$ là ngặt, và $F$ không có điểm yên ngựa.
:::

::: answer chk:ldual-strong
Chỉ $x = 0$ chấp nhận được, nên $p^* = 0$. Với $\lambda > 0$, hàm $x + \lambda x^2$ đạt cực tiểu $-\frac{1}{4\lambda}$ tại $x = -\frac{1}{2\lambda}$, và $q(0) = -\infty$. Vậy $d^* = \sup_{\lambda > 0} \big( -\frac{1}{4\lambda} \big) = 0 = p^*$, và không có khe. Không $\lambda$ nào đạt supremum, nên không có điểm tối ưu đối ngẫu. Điều kiện Slater không thỏa mãn, vì không có $x$ nào có $x^2 < 0$.
:::

::: answer chk:ldual-sensitivity
Ràng buộc có dạng $x \ge 1 - u$. Với $u \le 1$, cực tiểu đạt tại $x = 1 - u$, nên $p^*(u) = (1 - u)^2$, và với $u \ge 1$ nó bằng $0$ tại $x = 0$. Tại $u = 0$, điều kiện KKT $2x - \lambda = 0$ tại $x = 1$ cho $\lambda^* = 2$, chính là $-\frac{d}{du} p^*(0)$. Cận @eq:ldual-sensitivity có dạng $p^*(u) \ge 1 - 2u$. Tại $u = -1$ nó nói $4 \ge 3$, và tại $u = 2$ nó nói $0 \ge -3$.
:::

::: answer chk:ldual-fenchel
Lấy $f(x) = \frac12 x^2$ và $g(z) = \lvert z - 1 \rvert$. Khi đó $f^*(y) = \frac12 y^2$, và $g^*(w) = \sup_z ( wz - \lvert z - 1 \rvert ) = w$ với $\lvert w \rvert \le 1$ và $+\infty$ trong trường hợp khác. Bài toán đối ngẫu là "cực đại hóa $y - \frac12 y^2$ với ràng buộc $\lvert y \rvert \le 1$", với $y^* = 1$ và $d^* = \frac12$. Hàm gốc giảm khi $x < 1$ và tăng khi $x > 1$, nên $x^* = 1$ và $p^* = \frac12$. Các điều kiện @eq:ldual-fenchel-kkt đúng: $1 \in \partial f(1)$ và $-1 \in \partial g(1) = [-1, 1]$.
:::

::: answer chk:ldual-applications
Với $y_1 = -1$ và $y_2 = 1$, phương trình $\sum_k \lambda_k y_k = 0$ cho $\lambda_1 = \lambda_2 = c$, và $\sum_k \lambda_k y_k a_k = 2c$. Hàm mục tiêu đối ngẫu là $2c - 2c^2$, lớn nhất tại $c = \frac12$. Vậy $w^* = 1$, và $\beta^* = y_2 - w^* a_2 = -1$. Siêu phẳng là điểm $1$, dải là $[0, 2]$, và độ rộng của nó là $2 / \lvert w^* \rvert = 2$. Cả hai giá trị đều bằng $\frac12$.
:::

## Bài tập

::: solution exr:ldual-one-constraint
Với $\lambda = 0$, infimum của $x$ là $-\infty$. Với $\lambda > 0$, hàm $x + \lambda (x^2 - 1)$ đạt cực tiểu tại $x = -\frac{1}{2\lambda}$, nên $q(\lambda) = -\frac{1}{4\lambda} - \lambda$. Đạo hàm $\frac{1}{4\lambda^2} - 1$ của nó bằng không tại $\lambda = \frac12$, và $d^* = q(\frac12) = -1$. Điểm cực tiểu là $x = -1$, nên $p^* = -1 = d^*$.
:::

::: solution exr:ldual-weak-disc
Với $\lambda > 0$, cực tiểu của $x + y + \lambda (x^2 + y^2 - 2)$ đạt tại $x = y = -\frac{1}{2\lambda}$, nên $q(\lambda) = -\frac{1}{2\lambda} - 2\lambda$. Cực đại đạt tại $\lambda^* = \frac12$, với $d^* = -2$. Điểm $(-1, -1)$ chấp nhận được với $f = -2$, nên $-2 = d^* \le p^* \le -2$, và khe bằng $0$.
:::

::: solution exr:ldual-lp-inequality
Hàm Lagrange là $\langle c, x \rangle + \langle \lambda, Ax - b \rangle = \langle c + A^{\mathsf T} \lambda, x \rangle - \langle b, \lambda \rangle$. Một hàm tuyến tính của $x$ chỉ bị chặn dưới khi nó bằng không, nên $q(\lambda) = -\langle b, \lambda \rangle$ khi $A^{\mathsf T} \lambda + c = 0$ và $-\infty$ trong trường hợp khác. Dưới dạng bài toán cực tiểu hóa, bài toán đối ngẫu là "cực tiểu hóa $\langle b, \lambda \rangle$ với ràng buộc $A^{\mathsf T} \lambda + c = 0$ và $-\lambda \le 0$". Hàm Lagrange của nó với các nhân tử $\nu$ và $\mu \ge 0$ là $\langle b + A \nu - \mu, \lambda \rangle + \langle c, \nu \rangle$. Nó chỉ bị chặn dưới theo $\lambda$ khi $\mu = b + A\nu$, và $\mu \ge 0$ nghĩa là $A\nu \ge -b$. Vậy bài toán đối ngẫu thứ hai là "cực đại hóa $\langle c, \nu \rangle$ với ràng buộc $A\nu \ge -b$". Với $x = -\nu$, nó là "cực đại hóa $-\langle c, x \rangle$ với ràng buộc $Ax \le b$", tức là bài toán đầu tiên với hàm mục tiêu đổi dấu.
:::

::: solution exr:ldual-least-norm
Gradient của $q(\nu) = -\frac14 \lVert A^{\mathsf T} \nu \rVert^2 - \langle b, \nu \rangle$ là $-\frac12 A A^{\mathsf T} \nu - b$. Ma trận $A A^{\mathsf T}$ khả nghịch vì các hàng độc lập, nên gradient bằng không tại $\nu^* = -2 (A A^{\mathsf T})^{-1} b$, điểm cực đại của hàm lõm $q$. Điểm cực tiểu của hàm Lagrange là $x = -\frac12 A^{\mathsf T} \nu^* = A^{\mathsf T} (A A^{\mathsf T})^{-1} b$, và $Ax^* = b$. Cuối cùng $d^* = -\langle b, (AA^{\mathsf T})^{-1} b \rangle + 2 \langle b, (AA^{\mathsf T})^{-1} b \rangle = \langle b, (AA^{\mathsf T})^{-1} b \rangle = \lVert x^* \rVert^2$.
:::

::: solution exr:ldual-partition-ones
Khai triển $(\sum_i x_i)^2 = \sum_i x_i^2 + \sum_{i \ne j} x_i x_j = n + \langle x, Wx \rangle$. Với $n = 3$, tổng của ba dấu là số lẻ, nên $p^* = 1 - 3 = -2$. Với $n = 4$, tổng có thể bằng $0$, nên $p^* = -4$. Các trị riêng của $J - I$ là $n - 1$ và $-1$, nên cận là $-n$. Điểm $\nu = \mathbf 1$ chấp nhận được đối ngẫu, vì $W + I = J$ nửa xác định dương, với giá trị $-n$. Bài toán đối ngẫu không đổi khi hoán vị các chỉ số. Vậy trung bình của các bản hoán vị của một $\nu$ chấp nhận được đối ngẫu cũng chấp nhận được đối ngẫu, với giá trị không nhỏ hơn, do tính lõm. Nó có dạng $t \mathbf 1$, và $J + (t - 1) I \succeq 0$ cần $t \ge 1$, nên giá trị $-nt$ của nó không lớn hơn $-n$. Do đó $d^* = -n$. Với $n = 3$, khe bằng $1$. Với $n = 4$, không có khe. Tổng quát, khe bằng $1$ với $n$ lẻ và bằng $0$ với $n$ chẵn.
:::

::: solution exr:ldual-game
Các giá trị nhỏ nhất theo hàng là $-1$ và $-2$, nên $\max_i \min_j A_{ij} = -1$. Các giá trị lớn nhất theo cột là $3$ và $1$, nên $\min_j \max_i A_{ij} = 1$. Hai số này khác nhau, nên không có điểm yên ngựa với các chiến lược thuần. Nếu người chơi hàng chơi các hàng với các trọng số $(s, 1 - s)$, hai cột cho $5s - 2$ và $1 - 2s$. Hai số này bằng nhau tại $s = \frac37$, ở đó cả hai bằng $\frac17$. Nếu người chơi cột chơi $(r, 1 - r)$, các hàng cho $4r - 1$ và $1 - 3r$, bằng nhau tại $r = \frac27$ với giá trị $\frac17$. Mỗi người chơi bảo đảm được $\frac17$, nên đây là giá trị của trò chơi, và các chiến lược $(\frac37, \frac47)$ và $(\frac27, \frac57)$ là tối ưu.
:::

::: solution exr:ldual-five-points
Đoán các vectơ hỗ trợ là $(1, 0)$, $(0, 1)$ và $(2, 2)$, các điểm gần lớp kia nhất. Với $\lambda_1 = \lambda_5 = 0$, phương trình cho $\lambda_4 = \lambda_2 + \lambda_3$, và $w = (\lambda_2 + 2\lambda_3, \ 2\lambda_2 + \lambda_3)$. Hàm mục tiêu đối ngẫu $2(\lambda_2 + \lambda_3) - \frac12 \lVert w \rVert^2$ có gradient $(2 - 5\lambda_2 - 4\lambda_3, \ 2 - 4\lambda_2 - 5\lambda_3)$, bằng không tại $\lambda_2 = \lambda_3 = \frac29$. Vậy $\lambda = (0, \frac29, \frac29, \frac49, 0)$, $w^* = (\frac23, \frac23)$ và $\beta^* = 1 - \langle w^*, (2, 2) \rangle = -\frac53$. Độ rộng là $2 / \lVert w^* \rVert = 3 / \sqrt2 \approx 2.12$. Các giá trị $y_k (\langle w^*, a_k \rangle + \beta^*)$ là $\frac53, 1, 1, 1, \frac73$, đều ít nhất bằng $1$. Vậy $(w^*, \beta^*)$ chấp nhận được với giá trị $\frac49$, bằng giá trị đối ngẫu, và phỏng đoán là đúng.
:::

::: solution exr:ldual-die
1. Hàm Lagrange là $\sum_k p_k \log p_k - \langle \theta, \sum_k p_k f_k - m \rangle + \nu (\sum_k p_k - 1)$. Đạo hàm của nó theo $p_k$ là $\log p_k + 1 - \langle \theta, f_k \rangle + \nu$, bằng không tại $p_k = e^{\langle \theta, f_k \rangle - 1 - \nu}$. Tại đó các số hạng chứa $p_k$ cộng lại thành $-p_k$, nên infimum là $\langle \theta, m \rangle - e^{-1-\nu} Z(\theta) - \nu$. Đạo hàm của nó theo $\nu$ bằng không tại $e^{-1-\nu} Z(\theta) = 1$, tức là tại $\nu = \log Z(\theta) - 1$, và giá trị ở đó là $\langle \theta, m \rangle - \log Z(\theta)$.
2. Tại $\theta = 0$, phân phối $p_0$ là phân phối đều, với trung bình $3.5$, nên $\nabla \phi(0) = 0$ và $\theta^* = 0$ theo @prop:ldual-max-entropy.
3. Với $r = e^{\theta}$, $p_\theta(k) = r^k / \sum_l r^l$, và trung bình $4.5$ nghĩa là $\sum_k (k - 4.5) r^k = 0$. Vế trái bằng $-6$ tại $r = 1$ và bằng $75$ tại $r = 2$. Nó chỉ có một nghiệm với $r > 0$, vì $\phi$ lồi ngặt theo $\theta$. Phương pháp chia đôi cho $r \approx 1.4493$.
:::

::: solution exr:ldual-diet-range
Với $\varepsilon \le \frac12$, góc $(1 + \varepsilon, 2 - \varepsilon)$ của hai nhu cầu đầu có $x + 3y = 7 - 2\varepsilon \ge 6$, chi phí $7 + \varepsilon$, và điểm đối ngẫu $(1, 1, 0)$ vẫn có cùng giá trị. Với $\frac12 \le \varepsilon \le 8$, nhu cầu thứ nhất và thứ ba tích cực: $2x + y = 4 + \varepsilon$ và $x + 3y = 6$ cho $((6 + 3\varepsilon)/5, (8 - \varepsilon)/5)$. Ở đây $x + y = (14 + 2\varepsilon)/5 \ge 3$ và $y \ge 0$. Chi phí là $(34 + 7\varepsilon)/5$, và điểm đối ngẫu $(\frac75, 0, \frac15)$ chấp nhận được với cùng giá trị. Với $\varepsilon \ge 8$, điểm $((4 + \varepsilon)/2, 0)$ là tối ưu với chi phí $6 + \frac32 \varepsilon$ và điểm đối ngẫu $(\frac32, 0, 0)$. Giá của $N_1$ tăng từ $1$ lên $\frac75$ rồi lên $\frac32$, nên chi phí là một hàm lồi của $\varepsilon$, như @prop:ldual-value-convex khẳng định.
:::

::: solution exr:ldual-lasso-scalar
Với $x > 0$, đạo hàm là $x - b + \tau$, và với $x < 0$ nó là $x - b - \tau$. Vậy $x^* = b - \tau$ nếu $b > \tau$, $x^* = b + \tau$ nếu $b < -\tau$, và $x^* = 0$ nếu $\lvert b \rvert \le \tau$. Bài toán đối ngẫu cực đại hóa $by - \frac12 y^2$ trên $\lvert y \rvert \le \tau$, nên $y^*$ là $b$ cắt vào $[-\tau, \tau]$. Trong ba trường hợp, $y^* = \tau$, $-\tau$ và $b$, và mỗi lần đều có $y^* = b - x^*$.
:::

::: solution exr:ldual-svm-compute
Chương trình trả về các nhân tử $1.0204$, $0.8242$ và $0.1962$ tại chỉ số của ba vectơ hỗ trợ, và $0$ ở những chỗ khác, với $w$ và $\beta$ như đã nêu với sai số $10^{-9}$. Sau khi bỏ một điểm có $\lambda_k = 0$, cặp $(w^*, \beta^*)$ cũ và các nhân tử còn lại vẫn thỏa mãn các điều kiện KKT của bài toán nhỏ hơn. Vậy theo @prop:ldual-kkt-gap, lời giải không đổi, và chương trình lại tìm ra nó.
:::

::: solution exr:ldual-partition-compute
Thử tất cả $4096$ điểm cho $p^* = -142$, và trị riêng nhỏ nhất của $W$ xấp xỉ $-12.923$, nên cận xấp xỉ $-155.07$. Nếu $\nu$ chấp nhận được đối ngẫu, thì $\lambda_{\min}(W + \operatorname{diag} \nu) \ge 0$, nên biểu thức với $\mu = \nu$ ít nhất bằng $-\sum_i \nu_i$. Ngược lại, với mọi $\mu$, điểm $\nu = \mu - \lambda_{\min}(W + \operatorname{diag} \mu) \mathbf 1$ chấp nhận được với $-\sum_i \nu_i$ bằng biểu thức. Vậy cả hai giá trị lớn nhất đều bằng $d^*$. Hàm $\mu \mapsto \lambda_{\min}(W + \operatorname{diag} \mu)$ lõm, vì nó là cực tiểu của các hàm tuyến tính $\langle v, (W + \operatorname{diag} \mu) v \rangle$ trên các vectơ đơn vị, và tại $\mu$, vectơ $(v_i^2)_i$ của một vectơ riêng $v$ là một trên gradient. Các bước có độ dài $1/k$ đạt tới khoảng $-143.17$, nên khe không quá $1.2$, nhỏ hơn nhiều so với $13$ của cận trị riêng.
:::

::: solution exr:ldual-lean-weak
```lean
import Mathlib

theorem weak_duality (f g : ℝ → ℝ) (lam x : ℝ) (hlam : 0 ≤ lam) (hx : g x ≤ 0)
    (hb : BddBelow (Set.range fun y => f y + lam * g y)) :
    ⨅ y, (f y + lam * g y) ≤ f x :=
  calc ⨅ y, (f y + lam * g y) ≤ f x + lam * g x := ciInf_le hb x
    _ ≤ f x := by linarith [mul_nonpos_of_nonneg_of_nonpos hlam hx]
```

Bước thứ nhất là infimum không lớn hơn một giá trị. Bước thứ hai là $\lambda g(x) \le 0$, bước của @thm:ldual-weak.
:::

::: solution exr:ldual-saddle-proof
Vì $h_j(x^*) = 0$ và $g_i(x^*) \le 0$,
$$ f(x^*) = q(\lambda^*, \nu^*) \le \mathcal{L}(x^*, \lambda^*, \nu^*) = f(x^*) + \sum_i \lambda^*_i g_i(x^*) \le f(x^*) . $$
Vậy $\sum_i \lambda^*_i g_i(x^*) = 0$, và vì mỗi số hạng không lớn hơn $0$, mỗi số hạng bằng $0$. Khi đó $\mathcal{L}(x^*, \lambda^*, \nu^*) = f(x^*)$. Với $\lambda \ge 0$ và mọi $\nu$, $\mathcal{L}(x^*, \lambda, \nu) = f(x^*) + \sum_i \lambda_i g_i(x^*) \le f(x^*)$, đó là bất đẳng thức thứ nhất của @eq:ldual-saddle. Với $x \in D$, $\mathcal{L}(x, \lambda^*, \nu^*) \ge q(\lambda^*, \nu^*) = f(x^*)$, đó là bất đẳng thức thứ hai.
:::

::: solution exr:ldual-sensitivity-proof
Cho $G(u, v) = p^*(u, v) - p^* + \langle \lambda^*, u \rangle + \langle \nu^*, v \rangle$. Theo @eq:ldual-sensitivity, $G \ge 0$, và $G(0, 0) = 0$. Vậy $(0, 0)$ là một điểm cực tiểu của $G$. Nếu $p^*$ khả vi tại $(0, 0)$, thì $G$ cũng vậy, và gradient của nó tại đó bằng không theo quy tắc Fermat. Các đạo hàm riêng của $G$ là $\frac{\partial p^*}{\partial u_i} + \lambda^*_i$ và $\frac{\partial p^*}{\partial v_j} + \nu^*_j$.
:::

::: solution exr:ldual-subgradient-dual
Một chiều là @thm:ldual-sensitivity. Với chiều kia, giả sử bất đẳng thức đúng. Một $u_i$ lớn hơn cho phép nhiều điểm hơn, nên $p^*(t e_i, 0) \le p^*$ với $t > 0$, và $p^* - t \lambda_i \le p^*$ cho $\lambda_i \ge 0$. Với $x \in D$, đặt $u = g(x)$ và $v = h(x)$. Khi đó $x$ thỏa mãn các ràng buộc ứng với $(u, v)$, nên $f(x) \ge p^*(u, v) \ge p^* - \langle \lambda, g(x) \rangle - \langle \nu, h(x) \rangle$. Vậy $\mathcal{L}(x, \lambda, \nu) \ge p^*$ với mọi $x \in D$, và $q(\lambda, \nu) \ge p^*$. Cùng với đối ngẫu yếu, $q(\lambda, \nu) = p^*$.
:::

::: solution exr:ldual-von-neumann
1. Tập $K = \{ Ax + u : x \in \Delta_n , \ u \ge 0 \}$ lồi, và nó đóng vì là tổng của một tập compact và một nón đóng. Nếu $0 \in K$, thì $Ax = -u \le 0$ với một $x \in \Delta_n$ nào đó. Nếu không, @thm:cvxs-separation cho một vectơ $y$ với $\langle y, z \rangle > 0$ với mọi $z \in K$. Vì $u \ge 0$ có thể lớn tùy ý, ta có $y \ge 0$. Hơn nữa $y \ne 0$, nên ta có thể co giãn $y$ vào $\Delta_m$. Với $x = e_j$ và $u = 0$, $\langle y, A e_j \rangle > 0$. Hai trường hợp không thể xảy ra cùng lúc: $y \ge 0$ và $Ax \le 0$ cho $\langle y, Ax \rangle \le 0$, còn trường hợp thứ hai cho $\langle y, Ax \rangle = \sum_j x_j \langle y, A e_j \rangle > 0$.
2. Với $x \in \Delta_n$ và $y \in \Delta_m$, $\langle y, (A - tJ) x \rangle = \langle y, Ax \rangle - t$. Nếu có một $x \in \Delta_n$ với $(A - tJ) x \le 0$, thì $\max_y \langle y, Ax \rangle \le t < v$, mâu thuẫn với định nghĩa của $v$. Vậy phần 1 cho $y \in \Delta_m$ với $\langle y, Ax \rangle > t$ với mọi $x \in \Delta_n$, và vế trái của định lý lớn hơn $t$. Điều này đúng với mọi $t < v$, nên vế trái ít nhất bằng $v$, và bất đẳng thức minimax @prop:ldual-minimax-inequality cho chiều kia.
:::

::: solution exr:ldual-cortes-vapnik
1. $\langle a, a \rangle = 2$ cho $K = 9$. Hai điểm khác nhau trong bốn điểm có $\langle a, b \rangle = 0$ hoặc $-2$, và cả hai đều cho $K = 1$.
2. Bài toán đối ngẫu với hạt nhân cực đại hóa $\sum_k \lambda_k - \frac12 \sum_{k, l} \lambda_k \lambda_l y_k y_l K(a_k, a_l)$ với ràng buộc $\lambda \ge 0$ và $\sum_k \lambda_k y_k = 0$. Gradient của nó theo $\lambda_k$ là $1 - y_k \sum_l \lambda_l y_l K(a_k, a_l)$. Tại $\lambda_l = c$ với mọi $l$, tổng bằng $c y_k (9 - 1) = 8c y_k$, vì $\sum_l y_l = 0$. Vậy gradient là $1 - 8c$, bằng không tại $c = \frac18$. Điểm này chấp nhận được, và nó tối ưu vì hàm mục tiêu lõm và gradient bằng không.
3. Khai triển $(1 + \langle a_k, a \rangle)^2 = 1 + 2\langle a_k, a \rangle + \langle a_k, a \rangle^2$. Các tổng $\sum_k y_k$ và $\sum_k y_k a_k$ bằng $0$, và $\sum_k y_k \langle a_k, a \rangle^2 = 2(a_1 + a_2)^2 - 2(a_1 - a_2)^2 = 8 a_1 a_2$. Vậy tổng bằng $\frac18 \cdot 8 a_1 a_2 = a_1 a_2$. Mỗi điểm là một vectơ hỗ trợ, và $\beta = y_k - a_{k1} a_{k2} = 0$. Bộ phân lớp $\operatorname{sign}(a_1 a_2)$ gán nhãn đúng cho cả bốn điểm.
:::
