---
title: "Lời giải"
source: content/C17-convex-analysis/02-convex-functions-conjugates/solutions.md
source_hash: "896a95e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcvf-opening
Phép tính của @eq:lcvf-opening-square với $n$ thay bằng $a_n$ cho $h^*(y) = \sum_n y_n^2 / (4 a_n)$. Với $a_n = 2^{-n}$ ta được $h(x) \le \frac12 \lVert x \rVert^2$, nên $h$ hữu hạn khắp nơi, và nó liên tục vì là một dạng toàn phương bị chặn. Hàm liên hợp $h^*(y) = \sum_n 2^n y_n^2 / 4$ hữu hạn trên không gian con mà ở đó $\sum_n 2^n y_n^2 < \infty$. Không gian con này trù mật và không có điểm trong: lập luận của @sec:lcvf-opening dùng được với $w_n = 2^{-n/2}$. Nếu $h^*$ liên tục tại một điểm mà ở đó nó hữu hạn, thì nó sẽ bị chặn gần điểm đó, và miền hữu hiệu của nó sẽ chứa một hình cầu. Vậy $h^*$ không liên tục tại bất kỳ điểm nào mà ở đó nó hữu hạn.
:::

::: answer chk:lcvf-lsc
(a) $\operatorname{cl} f(x) = x$ trên $[0, 1]$ và $+\infty$ ở các điểm khác. (b) Có. Nó lồi và chính thường, và tại $0$ nó nửa liên tục dưới vì $g(x) \to +\infty$ khi $x \to 0$. (c) Không. Các tập mức dưới $\{ f \le r \} = (0, 1]$ của nó không đóng.
:::

::: answer chk:lcvf-continuity
(a) Lấy $x = x_0 = 0$ trong chứng minh. Bước 1 cho $f \le 1$ trên $B(0, 2r)$ với $r = \frac12$. Bước 2 cho $K = \max(1, \lvert 2 f(0) - 1 \rvert) = 1$. Vậy $2K/r = 4$ là một hằng số Lipschitz trên $B(0, \frac12)$. (b) Bước dùng định lý Baire. Ở đây $E_n = n C$ đóng, và các tập $E_n$ phủ $c_{00}$, nhưng không tập nào trong số đó chứa một hình cầu. Không gian $c_{00}$ không đầy đủ, nên định lý Baire không áp dụng được.
:::

::: answer chk:lcvf-conjugate
(a) Từ $(3 x^2)^* = \frac{1}{12} y^2$, quy tắc 1 cho hàm liên hợp $\frac{1}{12} y^2 + y$ của $3 (x - 1)^2$. Quy tắc 2 với $b = 2$ cho $f^*(y) = \frac{1}{12} (y - 2)^2 + y - 2$. Hàm này bằng $\frac{1}{12} (y + 4)^2 - 3$, kết quả mà bạn cũng có được trực tiếp từ $f(x) = 3 x^2 - 4 x + 3$. (b) $\sigma_C(y) = 2y$ với $y \ge 0$ và $-y$ với $y < 0$. Tại $x = 0$, $\sup_y (-\sigma_C(y)) = 0 = \iota_C(0)$. Tại $x = 3$, các giá trị $3y - 2y = y$ với $y > 0$ không bị chặn, nên $\sigma_C^*(3) = +\infty = \iota_C(3)$.
:::

::: answer chk:lcvf-infimal-convolution
(a) Hàm $\frac12 u^2 + \frac12 (x - u)^2$ nhỏ nhất tại $u = \frac12 x$, với giá trị $\frac14 x^2$. Qua các hàm liên hợp: $f^* + f^* = y^2$, và hàm liên hợp của tổng này là $\frac14 x^2$. Hàm $f \mathbin{\square} f$ hữu hạn và lồi, nên nó bằng song liên hợp của nó. (b) $\sigma_C(y) = \max(y, 0)$, và $\sup_{\lvert y \rvert \le 1} (3y - \max(y, 0))$ đạt được tại $y = 1$, với giá trị $2$.
:::

::: answer chk:lcvf-recession
(a) $f_\infty(u) = \lvert u \rvert + 2u$, tức là $3u$ với $u \ge 0$ và $u$ với $u < 0$. Vì $f_\infty(-1) = -1 < 0$, hàm này không bị chặn dưới, và nó không bức. (b) $f_\infty(u) = +\infty$ với $u \ne 0$ và $f_\infty(0) = 0$. Hàm liên hợp $\frac14 (y_1^2 + y_2^2)$ hữu hạn trên $\mathbb{R}^2$, và $\sigma_{\mathbb{R}^2}$ cũng là $\iota_{\{0\}}$.
:::

::: answer chk:lcvf-strong-smooth
(a) $f^*(y) = \sup_{x \ge 0} (xy - \frac12 x^2)$ bằng $\frac12 y^2$ với $y \ge 0$ và bằng $0$ với $y < 0$, tức là $\frac12 (y_+)^2$. Đạo hàm $y_+$ của nó có hằng số Lipschitz $1$. Điều này phù hợp với định lý, vì $f - \frac12 x^2 = \iota_{[0, \infty)}$ lồi. (b) $\nabla f(x) = (x_1, 3 x_2)$, nên $L = 3$. Với $d = x - y$, vế trái là $d_1^2 + 3 d_2^2$, và vế phải là $\frac13 (d_1^2 + 9 d_2^2) = \frac13 d_1^2 + 3 d_2^2$, không lớn hơn vế trái.
:::

::: answer chk:lcvf-integral
(a) $\varphi_0^* = \frac12 \lvert \eta \rvert^2$, nên $(I_\varphi)^*(v) = \frac12 \lVert v \rVert^2$. Đây là hàng với $p = 2$ của bảng. (b) $\varphi_0^* = \iota_{[-1, 1]}$. Vậy $(I_\varphi)^*(v)$ bằng $0$ khi $\lvert v \rvert \le 1$ hầu khắp nơi, và bằng $+\infty$ khi $\lvert v \rvert > 1$ trên một tập có độ đo dương. Đây là hàm chỉ của hình cầu đơn vị của $L^\infty$, hình cầu đối ngẫu ứng với chuẩn của $L^1$.
:::

## Bài tập

::: solution exr:lcvf-six-functions
(1), (2) và (4) thuộc $\Gamma_0(\mathbb{R})$. Hàm (3) không nửa liên tục dưới tại $0$, và (5) không lồi. Hàm (6) nửa liên tục dưới, nhưng nó không chính thường. Nó cũng không lồi: theo @prop:lcvf-improper, một hàm lồi nửa liên tục dưới với giá trị $-\infty$ không có giá trị hữu hạn nào.
:::

::: solution exr:lcvf-three-conjugates
$\lvert x \rvert^* = \iota_{[-1, 1]}$, trường hợp $X = \mathbb{R}$ của bảng. Với $g(x) = \max(x, 0)$ và $0 \le y \le 1$, ta có $xy - g(x) \le 0$, với dấu bằng tại $x = 0$. Với $y > 1$, cho $x \to \infty$, và với $y < 0$, cho $x \to -\infty$. Vậy $g^* = \iota_{[0, 1]}$. Sau cùng, $\iota_{[a, b]}^*(y) = \max(ay, by)$, bằng $by$ với $y \ge 0$ và bằng $ay$ với $y < 0$.
:::

::: solution exr:lcvf-closure-interval
$\operatorname{cl} f(x) = 1 + x$ trên $[0, 1]$ và $+\infty$ ở các điểm khác, theo @eq:lcvf-closure. Hàm này lồi và thuộc $\Gamma_0(\mathbb{R})$, và nó có cận dưới afin $0$. Vậy @cor:lcvf-closed-hull cho $f^{**} = \overline{\operatorname{co}} f = \operatorname{cl} f$.
:::

::: solution exr:lcvf-inf-conv-point
Trong @eq:lcvf-inf-conv, số hạng $\iota_{\{a\}}(x - u)$ chỉ hữu hạn khi $u = x - a$, nên $(f \mathbin{\square} \iota_{\{a\}})(x) = f(x - a)$. Trường hợp $a = 0$ là đẳng thức thứ nhất. Với $f$ chính thường, định lý cho hàm liên hợp $f^*(y) + \sigma_{\{a\}}(y) = f^*(y) + \langle a, y \rangle$, và đây là quy tắc 1.
:::

::: solution exr:lcvf-recession-abs
$f(x) = 2x$ với $x \ge 0$ và $0$ với $x < 0$. Vậy $f_\infty(u) = 2u$ với $u \ge 0$ và $0$ với $u < 0$. Đây là hàm tựa của $[0, 2]$, và quả thật $f^* = \iota_{[0, 2]}$. Vì $f_\infty(-1) = 0$, các tập mức dưới $(-\infty, r/2]$ với $r \ge 0$ không bị chặn.
:::

::: solution exr:lcvf-least-squares
Cho $g(z) = \frac12 \lVert z - b \rVert^2$. Vì $\frac12 \lVert \cdot \rVert^2$ bằng liên hợp của chính nó, quy tắc 1 cho $g^*(w) = \frac12 \lVert w \rVert^2 + \langle b, w \rangle$. Với một song ánh bị chặn $A$, quy tắc 5 với $A^\top = A^*$ cho $f^*(y) = \frac12 \lVert (A^*)^{-1} y \rVert^2 + \langle A^{-1} b, y \rangle$.

Với $A = P$, viết $x = m + z$ với $m \in M$ và $z \in M^\perp$. Nếu $y \notin M$, thì $y$ có một phần $y' \ne 0$ trong $M^\perp$, và $x = t y'$ cho $\langle x, y \rangle - f(x) = t \lVert y' \rVert^2 - f(0) \to \infty$. Vậy $f^*(y) = +\infty$. Cho $y \in M$. Khi đó $\langle x, y \rangle = \langle m, y \rangle$, và $\lVert m - b \rVert^2 = \lVert m - P b \rVert^2 + \lVert b - P b \rVert^2$. Supremum của $\langle m, y \rangle - \frac12 \lVert m - P b \rVert^2$ trên $m \in M$ đạt được tại $m = P b + y$. Vậy $f^*(y) = \frac12 \lVert y \rVert^2 + \langle b, y \rangle - \frac12 \lVert b - P b \rVert^2$ với $y \in M$.
:::

::: solution exr:lcvf-norm-function
Với $t > 0$, supremum của $\langle x, y \rangle$ trên $\lVert x \rVert = t$ là $t \lVert y \rVert_*$, như trong hàng 3 của bảng. Vậy $f^*(y) = \sup_{t \ge 0} (t \lVert y \rVert_* - \varphi(t))$. Vì $\varphi$ chẵn, $t s - \varphi(t) \le \lvert t \rvert \lvert s \rvert - \varphi(\lvert t \rvert)$, với dấu bằng khi $t$ cùng dấu với $s$. Vậy $\varphi^*(s) = \sup_{t \ge 0} (t \lvert s \rvert - \varphi(t))$, và $f^*(y) = \varphi^*(\lVert y \rVert_*)$.
:::

::: solution exr:lcvf-parallel-sum
Cho $f = \frac12 \langle A \cdot, \cdot \rangle$ và $g = \frac12 \langle B \cdot, \cdot \rangle$. Bảng cho $f^* + g^* = \frac12 \langle (A^{-1} + B^{-1}) y, y \rangle$, và @thm:lcvf-inf-conv-conjugate nói rằng đây là $(f \mathbin{\square} g)^*$. Hàm $f \mathbin{\square} g$ lồi, nó $\ge 0$, và nó $\le f(x) + g(0)$, nên nó hữu hạn và liên tục trên $\mathbb{R}^n$. Theo @thm:lcvf-fenchel-moreau, $f \mathbin{\square} g = (f^* + g^*)^*$. Ma trận $A^{-1} + B^{-1}$ xác định dương, và bảng cho điều cần chứng minh.
:::

::: solution exr:lcvf-c00
Mỗi tổng riêng $\sum_{n \le N} n \lvert x_n \rvert$ lồi và liên tục, vì $\lvert x_n \rvert \le \lVert x \rVert$. Hàm $f$ là supremum của chúng, nên nó lồi và nửa liên tục dưới, và nó hữu hạn trên các dãy hữu hạn. Các điểm $z_k = e_k / k$ dần tới $0$, và $f(z_k) = 1 \ne f(0)$. Vậy $f$ không liên tục tại $0$. Mọi giả thiết của @thm:lcvf-core đều đúng, trừ tính đầy đủ.
:::

::: solution exr:lcvf-lipschitz-x2
Cho $x \ge 0$. Hàm $u^2 + L \lvert x - u \rvert$ nhỏ nhất tại $u = x$ khi $x \le \frac{L}{2}$, và tại $u = \frac{L}{2}$ trong trường hợp còn lại. Vậy $h(x) = x^2$ với $\lvert x \rvert \le \frac{L}{2}$ và $h(x) = L \lvert x \rvert - \frac{L^2}{4}$ với $\lvert x \rvert > \frac{L}{2}$. Qua các hàm liên hợp, $h^* = \frac14 y^2 + \iota_{[-L, L]}$. Hàm $h$ hữu hạn và lồi, nên $h(x) = \sup_{\lvert y \rvert \le L} (xy - \frac14 y^2)$. Số $y$ tốt nhất là $2x$ khi $\lvert 2x \rvert \le L$ và là $L \operatorname{sign} x$ trong trường hợp còn lại, và điều này cho cùng hàm $h$.
:::

::: solution exr:lcvf-grid
Các sai số là $3.375 \times 10^{-3}$, $8.796 \times 10^{-4}$, $2.270 \times 10^{-4}$ và $5.540 \times 10^{-5}$. Mỗi lần chia đôi $h$, sai số được chia cho $3.84$, $3.87$ và $4.10$, gần $4$, nên $k = 2$. Với cận, cho $\lvert s \rvert \le 1$. Điểm cực đại của $sx - f(x)$ là $x^* = \operatorname{sign}(s) \lvert s \rvert^{1/3}$, và $\lvert x^* \rvert \le 1$. Lưới có một điểm $x_i$ với $\lvert x_i - x^* \rvert \le \frac{h}{2}$. Hàm liên hợp rời rạc $g$ thỏa mãn
$$ 0 \le f^*(s) - g(s) \le f(x_i) - f(x^*) - f'(x^*) (x_i - x^*) \le \frac12 \max f'' \cdot \frac{h^2}{4} , $$
với maximum của $f''(\xi) = 3 \xi^2$ trên $\lvert \xi \rvert \le 1 + \frac{h}{2}$. Vậy sai số không vượt quá $\frac38 (1 + \frac{h}{2})^2 h^2$. Ở đây ta đã dùng $f'(x^*) = s$.
:::

::: solution exr:lcvf-max-eigenvalue
Với một vectơ đơn vị $v$, ma trận $v v^\top$ thuộc $C$, và $\langle X, v v^\top \rangle = v^\top X v$. Mỗi $Y \in C$ là $\sum_i \mu_i v_i v_i^\top$ với $v_i$ trực chuẩn, $\mu_i \ge 0$ và $\sum_i \mu_i = 1$, nên $\langle X, Y \rangle = \sum_i \mu_i v_i^\top X v_i \le \lambda_{\max}(X)$. Cùng với thương Rayleigh, $\lambda_{\max} = \sigma_C$. Tập $C$ khác rỗng, đóng và lồi, nên hàng thứ nhất của bảng cho $\lambda_{\max}^* = \sigma_C^* = \iota_C$.
:::

::: solution exr:lcvf-composition
Hàm $h$ lồi, vì trên đồ thị ngặt của nó là ảnh của $\operatorname{epi}_s g^*$ qua ánh xạ tuyến tính $(w, s) \mapsto (A^\top w, s)$. Hàm liên hợp của nó là
$$ h^*(x) = \sup_{w \in W} \big( \langle x, A^\top w \rangle - g^*(w) \big) = \sup_{w \in W} \big( \langle A x, w \rangle - g^*(w) \big) = g(A x) , $$
theo @thm:lcvf-fenchel-moreau. Vậy $h(y) \ge \langle x_0, y \rangle - g(A x_0)$, một cận dưới afin liên tục. Theo @cor:lcvf-closed-hull, $(g \circ A)^* = h^{**} = \overline{\operatorname{co}} \, h$. Vì $h$ lồi, đây là $\operatorname{cl} h$, như trong chứng minh của @cor:lcvf-sum-conjugate.

Với ví dụ, cho $X = Y = \mathbb{R}$, $Z = W = \mathbb{R}^2$, $A x = (x, 0)$ và $A^\top w = w_1$. Cho $E = \{ w : w_1 > 0 , \ w_1 w_2 \ge 1 \}$, một tập đóng và lồi, và $g = \sigma_E$. Khi đó $g^* = \iota_E$, và $h$ bằng $0$ trên $(0, \infty)$ và bằng $+\infty$ trên $(-\infty, 0]$. Nó không nửa liên tục dưới tại $0$. Ở đây $g(A x) = \sup_{w \in E} x w_1$ bằng $0$ với $x \le 0$ và bằng $+\infty$ với $x > 0$. Vậy $(g \circ A)^* = \iota_{[0, \infty)} = \operatorname{cl} h$.
:::

::: solution exr:lcvf-line-coercive
$f(x + t u) = f(x) + 2 t \sum_n x_n u_n / n^2 + t^2 \sum_n u_n^2 / n^2$, và hệ số cuối dương khi $u \ne 0$. Vậy $f(x + t u) \to \infty$. Nhưng $f(n e_n) = 1$ và $\lVert n e_n \rVert = n$, nên tập mức dưới $\{ f \le 1 \}$ không bị chặn. Với $a_n = 1/n^2$ trong @chk:lcvf-opening, $f^*(y) = \sum_n n^2 y_n^2 / 4$. Hướng $d_n = 1/n$ thuộc $\ell^2$, và $f^*(t d) = +\infty$ với mỗi $t \ne 0$.
:::

::: solution exr:lcvf-weak-lsc-integral
Đây là (H1) với $m = 1$ và $p = 1$. Phần 2 của @thm:lcvf-integral-conjugate cho $I_\varphi \in \Gamma_0(L^1)$, và theo @prop:lcvf-weak-lsc nó nửa liên tục dưới yếu. Với khẳng định thứ hai, $u \mapsto -\lVert u \rVert^2$ liên tục trên $L^2(0, 1)$. Các hàm $u_k(\omega) = \sqrt2 \sin(2 \pi k \omega)$ trực chuẩn, nên $u_k \to 0$ yếu theo bất đẳng thức Bessel. Thế nhưng $-\lVert u_k \rVert^2 = -1$ với mọi $k$, nhỏ hơn giá trị $0$ tại giới hạn.
:::

::: solution exr:lcvf-both-strong
Theo @thm:lcvf-strong-smooth cho $f^*$, hàm $f = f^{**}$ khả vi Fréchet, và $\nabla f$ có hằng số Lipschitz $\frac{1}{\nu}$. Hàm lồi $g = f - \frac{\mu}{2} \lVert \cdot \rVert^2$ có $g(w) \ge g(y) + \langle \nabla g(y), w - y \rangle$. Khai triển, ta được
$$ f(w) \ge f(y) + \langle \nabla f(y), w - y \rangle + \frac{\mu}{2} \lVert w - y \rVert^2 . $$
Bổ đề giảm, từ chiều ngược lại trong chứng minh của @thm:lcvf-strong-smooth, cho cùng bất đẳng thức đó với $\le$, và với $\frac{1}{2\nu}$ thay cho $\frac{\mu}{2}$. Vậy $\mu \le \frac{1}{\nu}$, khi dùng một $w \ne y$ nào đó. Nếu $\mu \nu = 1$, hai cận bằng nhau. Với $y = 0$ ta được $f(w) = f(0) + \langle \nabla f(0), w \rangle + \frac{\mu}{2} \lVert w \rVert^2$. Ngược lại, hàm $f$ này có $f^*(y) = \frac{1}{2\mu} \lVert y - b \rVert^2 - c$, là $\frac{1}{\mu}$-lồi mạnh.
:::

::: solution exr:lcvf-self-conjugate
Nếu $f \equiv +\infty$, thì $f^* \equiv -\infty \ne f$. Nếu $f(x_0) = -\infty$ với một $x_0$ nào đó, thì $f^* \equiv +\infty \ne f$ theo tính chất 2. Vậy $f$ chính thường. Khi đó bất đẳng thức Fenchel-Young với $y = x$ cho $2 f(x) = f(x) + f^*(x) \ge \lVert x \rVert^2$. Vậy $f \ge q = \frac12 \lVert \cdot \rVert^2$. Tính chất 4 cho $f = f^* \le q^* = q$. Vậy $f = q$.
:::

::: solution exr:lcvf-lean
Chứng minh đi theo tính chất 5. Với mỗi $y$, số hạng $\langle x, y \rangle - f(x)$ không vượt quá $f^*(y)$, và ta chuyển $f^*(y)$ và $f(x)$ qua bất đẳng thức. Trong `EReal`, bước này cần cẩn thận với các giá trị $\pm\infty$, nên một bổ đề xét từng trường hợp.

```lean
import Mathlib

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

noncomputable def conj (f : E → EReal) (y : E) : EReal :=
  ⨆ x, ((⟪x, y⟫_ℝ : ℝ) : EReal) - f x

lemma sub_le_of_sub_le (a : ℝ) (b c : EReal) (h : (a : EReal) - b ≤ c) :
    (a : EReal) - c ≤ b := by
  induction b using EReal.rec with
  | bot =>
    have hc : c = ⊤ := by simpa using h
    simp [hc]
  | top => exact le_top
  | coe b =>
    induction c using EReal.rec with
    | bot =>
      exfalso
      rw [← EReal.coe_sub] at h
      exact EReal.coe_ne_bot _ (le_bot_iff.mp h)
    | top => simp
    | coe c =>
      have h' : a - b ≤ c := by
        have : ((a - b : ℝ) : EReal) ≤ (c : EReal) := by simpa [← EReal.coe_sub] using h
        exact_mod_cast this
      have : a - c ≤ b := by linarith
      rw [← EReal.coe_sub]
      exact_mod_cast this

theorem conj_conj_le (f : E → EReal) : conj (conj f) ≤ f := by
  intro x
  refine iSup_le fun y => ?_
  have h : ((⟪x, y⟫_ℝ : ℝ) : EReal) - f x ≤ conj f y :=
    le_iSup (fun z => ((⟪z, y⟫_ℝ : ℝ) : EReal) - f z) x
  rw [real_inner_comm]
  exact sub_le_of_sub_le _ _ _ h
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
