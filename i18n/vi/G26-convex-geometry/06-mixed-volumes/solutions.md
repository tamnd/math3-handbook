---
title: "Lời giải"
source: content/G26-convex-geometry/06-mixed-volumes/solutions.md
source_hash: "11dacabc"
translator: agent
reviewed_by: ""
---

::: solution exr:mixv-perimeter
Theo công thức Steiner với $n = 2$, ta có $\operatorname{area}(K + tB) = \operatorname{vol}(K) + 2V(K, B) \, t + \pi t^2$, nên $S(K) = 2W_1(K) = 2V(K, B)$. Với một đa giác $P$ có điểm trong, @eq:mixv-facet-formula với $Q = B$ cho $2V(P, B) = \sum_u h_B(u) \ell_u = \sum_u \ell_u$, tức là chu vi. Với một đoạn thẳng có độ dài $\ell$, chu vi là $2\ell$, và $\operatorname{area}(K + tB) = 2\ell t + \pi t^2$ cho cùng kết quả. Với một vật thể tổng quát, $S(K) = 2V(K, B) = \int_{S^1} h_K \, d\sigma = \pi w(K)$ theo @eq:mixv-ball-measure, và theo @prop:cbod-perimeter, số này là $\operatorname{per}(K)$. Với hình vuông đơn vị, @eq:mixv-cube với $n = 2$ là $1 + 4t + \pi t^2$, nên $V(Q, B) = 2$, một nửa của $4$.
:::

::: solution exr:mixv-segments
Đặt $L_j = [0, a_j]$ trong @eq:mixv-alternating. Với $|J| < n$, tổng $\sum_{j \in J} L_j$ nằm trong một không gian con tuyến tính có số chiều nhỏ hơn $n$, nên thể tích của nó bằng $0$. Với $J = \{1, \dots, n\}$, tổng này là $M[0, 1]^n$, trong đó ma trận $M$ có các cột $a_j$. Theo @thm:cvar-linear, thể tích của nó là $|\det M|$.
:::

::: solution exr:mixv-box-steiner
Cắt $Q + tB$ thành các phần như trong @ex:mixv-cube, theo tập các tọa độ nằm ngoài khoảng của chúng. Khi không có tọa độ nào nằm ngoài, ta được $Q$. Một tọa độ cho sáu tấm, có tổng thể tích $2(ab + bc + ca) t$. Hai tọa độ cho mười hai phần tư hình trụ bán kính $t$ dọc theo các cạnh, có tổng thể tích $\pi (a + b + c) t^2$. Ba tọa độ cho tám phần tám của $tB$. Vậy
$$ \operatorname{vol}(Q + tB) = abc + 2(ab + bc + ca) t + \pi (a + b + c) t^2 + \frac{4\pi}{3} t^3 . $$
Theo @def:mixv-intrinsic-volume, $\binom{3}{j} W_j = \kappa_j V_{3-j}$, nên hệ số của $t^j$ là $\kappa_j V_{3-j}$ với $\kappa_0 = 1$, $\kappa_1 = 2$, $\kappa_2 = \pi$. Vậy $V_3 = abc$, $V_2 = ab + bc + ca$, $V_1 = a + b + c$ và $V_0 = 1$.
:::

::: solution exr:mixv-diagonal
Với $L_j = K$, ta có $\operatorname{vol}(\sum_{j \in J} L_j) = |J|^n \operatorname{vol}(K)$ theo @prop:omeas-dilation, nên
$$ n! \, V(K, \dots, K) = \operatorname{vol}(K) \sum_{k=1}^n (-1)^{n-k} \binom{n}{k} k^n . $$
Tổng này đếm các toàn ánh từ $\{1, \dots, n\}$ lên $\{1, \dots, n\}$ theo nguyên lý bao hàm và loại trừ: $\binom{n}{k} k^n$ đếm các ánh xạ vào một tập gồm $k$ giá trị đã chọn. Các toàn ánh là $n!$ hoán vị.
:::

::: solution exr:mixv-disc-space
Ta luôn có $V_0 = W_n/\kappa_n = 1$. Một đoạn thẳng nằm trên một đường thẳng, nên theo @prop:mixv-intrinsic, $V_1 = \ell$ và $V_2 = V_3 = 0$. Một hình tròn $D$ nằm trong một mặt phẳng, nên $V_3 = 0$, $V_2 = \pi r^2$, và ta tính $V_1$ trong mặt phẳng. Ở đó $V_1 = \binom{2}{1} W_1/\kappa_1 = V(D, B)$, và theo @exr:mixv-perimeter, số này bằng một nửa chu vi. Vậy $V_1 = \pi r$.
:::

::: solution exr:mixv-edge-formula
Các cạnh của $P$ có các pháp tuyến $\pm e_1, \pm e_2$ và độ dài $1$. Với $h_Q(e_1) = 2$, $h_Q(e_2) = 1$ và $h_Q(-e_1) = h_Q(-e_2) = 0$, ta được $2V(P, Q) = 3$. Các cạnh của $Q$ có các pháp tuyến $-e_2$, $-e_1$ và $(1, 2)/\sqrt{5}$, với các độ dài $2$, $1$ và $\sqrt{5}$. Ở đây $h_P(-e_1) = h_P(-e_2) = 0$ và $h_P((1, 2)/\sqrt{5}) = 3/\sqrt{5}$, đạt tại đỉnh $(1, 1)$. Vậy ta lại có $2V(Q, P) = 3$. Tổng $P + Q$ có các đỉnh $(0, 0)$, $(3, 0)$, $(3, 1)$, $(1, 2)$, $(0, 2)$ và diện tích $5$, và $5 - 1 - 1 = 3$. Phép thử Go `TestMixedAreaSquareTriangle` kiểm tra $V(P, Q) = V(Q, P) = 1.5$.
:::

::: solution exr:mixv-reflection
Một ánh xạ afin khả nghịch $x \mapsto Ax + b$ nhân $\operatorname{vol}(T)$, $\operatorname{vol}(T - T)$ và $V(T, -T)$ với $|\det A|$ (@thm:mixv-rules, phần 3 và phần 4). Vậy ta cho $T = \operatorname{conv}\{0, e_1, e_2\}$. Tổng của hai đa diện lồi là bao lồi của các tổng của các đỉnh của chúng, nên $T - T$ là bao lồi của $0, \pm e_1, \pm e_2, \pm(e_1 - e_2)$. Đây là hình lục giác có các đỉnh $(1, 0)$, $(0, 1)$, $(-1, 1)$, $(-1, 0)$, $(0, -1)$, $(1, -1)$, và công thức dây giày cho diện tích $3 = 6 \operatorname{vol}(T)$. Theo @eq:mixv-binomial, $3 = \operatorname{vol}(T) + 2V(T, -T) + \operatorname{vol}(-T) = 1 + 2V(T, -T)$, nên $V(T, -T) = 1 = 2 \operatorname{vol}(T)$.
:::

::: solution exr:mixv-three
Đặt $L_1 = [0, e_1]$, $L_2 = [0, e_2]$, $L_3 = B$. Các tập nằm trong một mặt phẳng có thể tích $0$. Theo công thức Steiner, $\operatorname{vol}(L_1 + B) = \kappa_3 + \kappa_2 = \frac{4\pi}{3} + \pi$. Hình vuông đơn vị $L_1 + L_2$ có các thể tích nội tại $1, 2, 1, 0$, nên $\operatorname{vol}(L_1 + L_2 + B) = \frac{4\pi}{3} + 2\pi + 2$. Khi đó
$$ 6V(L_1, L_2, B) = \Big( \frac{4\pi}{3} + 2\pi + 2 \Big) - 2 \Big( \frac{4\pi}{3} + \pi \Big) + \frac{4\pi}{3} = 2 , $$
nên $V(L_1, L_2, B) = \frac13$.
:::

::: solution exr:mixv-lean-polar
Trên giấy. Khai triển $\langle sx + ty, A(sx + ty) \rangle$ nhờ tính tuyến tính theo từng biến. Hai số hạng ở giữa là $st \langle x, Ay \rangle$ và $st \langle y, Ax \rangle$, và $\langle y, Ax \rangle = \langle A^T y, x \rangle = \langle x, Ay \rangle$ vì $A^T = A$. Đặt $s = t = 1$ để được khẳng định thứ hai.

```lean
import Mathlib
open Matrix

theorem g26_mixv_polarization {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (hA : Aᵀ = A)
    (x y : Fin n → ℝ) (s t : ℝ) :
    (s • x + t • y) ⬝ᵥ (A *ᵥ (s • x + t • y))
      = s ^ 2 * (x ⬝ᵥ (A *ᵥ x)) + 2 * s * t * (x ⬝ᵥ (A *ᵥ y))
        + t ^ 2 * (y ⬝ᵥ (A *ᵥ y)) := by
  have hsym : y ⬝ᵥ (A *ᵥ x) = x ⬝ᵥ (A *ᵥ y) := by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hA, dotProduct_comm]
  simp only [Matrix.mulVec_add, Matrix.mulVec_smul, dotProduct_add, add_dotProduct,
    dotProduct_smul, smul_dotProduct, smul_eq_mul, hsym]
  ring

theorem g26_mixv_polar_form {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (hA : Aᵀ = A)
    (x y : Fin n → ℝ) :
    x ⬝ᵥ (A *ᵥ y) = ((x + y) ⬝ᵥ (A *ᵥ (x + y)) - x ⬝ᵥ (A *ᵥ x) - y ⬝ᵥ (A *ᵥ y)) / 2 := by
  have h := g26_mixv_polarization A hA x y 1 1
  simp only [one_smul] at h
  rw [h]; ring
```

Trong định lý thứ nhất, `hsym` là tính đối xứng $\langle y, Ax \rangle = \langle x, Ay \rangle$, và `simp only` khai triển các tích nhờ tính tuyến tính. Định lý thứ hai là định lý thứ nhất với $s = t = 1$.
:::

::: solution exr:mixv-parallel-surface
Với $s > 0$, ta có $(K + tB) + sB = K + (t + s)B$. Công thức Steiner cho vật thể $K + tB$ cho $S(K + tB) = \lim_{s \downarrow 0} (\operatorname{vol}(K + (t + s)B) - \operatorname{vol}(K + tB))/s$, đạo hàm bên phải của $f(t) = \sum_j \binom{n}{j} W_j(K) t^j$. Vì $f$ là một đa thức, đạo hàm này là $f'(t) = \sum_{j \ge 1} j \binom{n}{j} W_j t^{j-1}$, và $j \binom{n}{j} = n \binom{n-1}{j-1}$.
:::

::: solution exr:mixv-permutahedron
Một phép tịnh tiến không làm thay đổi thể tích. Vậy $p(\Pi_4)$ có cùng thể tích với zonotope của sáu vectơ $p(e_i - e_j)$, $i < j$, trong đó $p(e_4) = 0$. Theo @eq:mixv-zonotope, thể tích này là tổng của $|\det|$ trên $20$ bộ ba. Một bộ ba là một tập gồm $3$ cạnh của đồ thị đầy đủ trên $\{1, 2, 3, 4\}$. Nếu các cạnh lập thành một tam giác, thì ba vectơ, với các dấu thích hợp, có tổng bằng $0$, và $\det = 0$. Trong trường hợp còn lại, $3$ cạnh không có chu trình trên $4$ điểm, nên chúng lập thành một cây. Một cây có một lá $v \ne 4$, và hàng $v$ của ma trận có một phần tử $\pm 1$. Khai triển theo hàng này và bỏ lá đó; theo quy nạp, $\det = \pm 1$. Có $4$ tam giác, nên $\operatorname{vol}_3(p(\Pi_4)) = 20 - 4 = 16$.

Vật thể $\Pi_4$ nằm trong siêu phẳng $x_1 + x_2 + x_3 + x_4 = 10$ có pháp tuyến đơn vị $\nu = \frac12 (1, 1, 1, 1)$. Theo @prop:mixv-flat, $S_{\Pi_4} = |\Pi_4|_3 (\delta_\nu + \delta_{-\nu})$, và @eq:mixv-cauchy với $u = e_4$ cho $\operatorname{vol}_3(p(\Pi_4)) = |\Pi_4|_3 \, |\langle e_4, \nu \rangle| = \frac12 |\Pi_4|_3$. Vậy $|\Pi_4|_3 = 32$.
:::

::: solution exr:mixv-tetra-shadow
Bốn mặt là các tam giác đều có diện tích $\frac{\sqrt{3}}{4} a^2$, nên $S = \sqrt{3} \, a^2$. Theo @eq:mixv-mean-shadow với $n = 3$, bóng trung bình là $\frac{\pi}{4\pi} S = \frac{\sqrt{3}}{4} a^2$, diện tích của một mặt.
:::

::: solution exr:mixv-radius
Cho $L \subseteq x + RB$. Theo phần 6, phần 3 và phần 2 của @thm:mixv-rules, $V(K, \dots, K, L) \le V(K, \dots, K, x + RB) = R \, V(K, \dots, K, B) = R \, W_1(K)$, và $nW_1(K) = S(K)$. Ta cần phép tịnh tiến, vì $L$ không nhất thiết nằm trong chính $RB$.
:::

::: solution exr:mixv-box-measures
Cho mọi $a_i, b_i > 0$; trường hợp tổng quát suy ra từ phần 5 của @thm:mixv-area-measure. Khi đó $U(Q_a + Q_b) = \{\pm e_1, \pm e_2, \pm e_3\}$. Các mặt $F(Q_a, \pm e_1)$ và $F(Q_b, \pm e_1)$ là ảnh tịnh tiến của các hình chữ nhật $[0, a_2] \times [0, a_3]$ và $[0, b_2] \times [0, b_3]$, và @prop:mixv-boxes với $n = 2$ cho diện tích hỗn hợp của chúng là $c_1 = \frac12 (a_2 b_3 + a_3 b_2)$. Vậy @eq:mixv-polytope-measure cho
$$ S(Q_a, Q_b, \cdot) = \sum_{i=1}^3 c_i (\delta_{e_i} + \delta_{-e_i}) , \quad c_2 = \tfrac12 (a_1 b_3 + a_3 b_1) , \ c_3 = \tfrac12 (a_1 b_2 + a_2 b_1) . $$
Với một hộp thứ ba $Q_d$, ta có $h_{Q_d}(e_i) + h_{Q_d}(-e_i) = d_i$, nên $3V(Q_a, Q_b, Q_d) = \sum_i c_i d_i$. Đây là một nửa vĩnh thức của ma trận có các hàng $a, b, d$, nên $V = \operatorname{per}/3!$.
:::

::: solution exr:mixv-product
Đặt $f(x) = d(x, K)$. Khi đó $\{f \le t\} = K + tB$, và $e^{-\pi f(x)^2} = \int_0^\infty 1[f(x) \le t] \, 2\pi t e^{-\pi t^2} \, dt$. Theo @thm:fub-tonelli và công thức Steiner,
$$ \int_{\mathbb{R}^n} e^{-\pi f^2} \, dx = \int_0^\infty 2\pi t e^{-\pi t^2} \operatorname{vol}(K + tB) \, dt = \sum_{j=0}^n \kappa_j V_{n-j}(K) \int_0^\infty 2\pi t^{j+1} e^{-\pi t^2} \, dt . $$
Ta chứng minh rằng tích phân cuối bằng $1/\kappa_j$. Với $j = 0$, nó bằng $1$. Với $j \ge 1$, tích phân từng phần cho $j \int_0^\infty t^{j-1} e^{-\pi t^2} dt$. Theo định lý Tonelli, $\int_{\mathbb{R}^j} e^{-\pi |y|^2} dy$ là lũy thừa bậc $j$ của $\int_{\mathbb{R}} e^{-\pi s^2} ds = 1$, và theo @thm:cvar-polar, nó bằng $j \kappa_j \int_0^\infty r^{j-1} e^{-\pi r^2} dr$. Vậy tích phân bằng $1/\kappa_j$, và khẳng định thứ nhất được chứng minh.

Với $K \subseteq \mathbb{R}^n$ và $L \subseteq \mathbb{R}^m$, điểm của $K \times L$ gần $(x, y)$ nhất là cặp các điểm gần nhất, nên $d((x, y), K \times L)^2 = d(x, K)^2 + d(y, L)^2$. Theo định lý Tonelli, tích phân cho $K \times L$ là tích của các tích phân cho $K$ và cho $L$:
$$ \sum_k V_k(K \times L) = \Big( \sum_i V_i(K) \Big) \Big( \sum_j V_j(L) \Big) . $$
Thay $K$ và $L$ bằng $\lambda K$ và $\lambda L$. Vì $V_j(\lambda K) = \lambda^j V_j(K)$, cả hai vế là đa thức theo $\lambda > 0$. So sánh các hệ số của $\lambda^k$.
:::

::: solution exr:mixv-two-equations
Nếu $x = 0$ hoặc $y = 0$, thì $x^2 y - 4 = -4$. Vậy mọi không điểm chung nằm trong xuyến, và $y = 4/x^2$. Phương trình thứ hai trở thành $16/x^3 + 4/x - 4 = 0$, tức là $x^3 - x^2 - 4 = (x - 2)(x^2 + x + 2) = 0$. Các không điểm chung là $(2, 1)$ và $\big( \frac{-1 \pm i\sqrt{7}}{2}, \frac{-3 \pm i\sqrt{7}}{2} \big)$, vì tại đó $y = 4/x^2 = -4/(x + 2)$.

Các đa giác Newton là $P_1 = [0, (2, 1)]$ và tam giác $P_2 = \operatorname{conv}\{0, (1, 1), (1, 2)\}$. Các cạnh của $P_2$ có các pháp tuyến ngoài $(1, -1)/\sqrt{2}$, $(1, 0)$ và $(-2, 1)/\sqrt{5}$, các độ dài $\sqrt{2}$, $1$ và $\sqrt{5}$, và tại các pháp tuyến đó $h_{P_1}$ nhận các giá trị $1/\sqrt{2}$, $2$ và $0$. Theo @eq:mixv-facet-formula, $2V(P_1, P_2) = 1 + 2 + 0 = 3$. Vậy cận là $3$, cận này đạt được, và mỗi không điểm có bội $1$. Tích của các bậc là $3 \cdot 3 = 9$.
:::

::: solution exr:mixv-curvatures
Ánh xạ $H_K(u)$ đối xứng, nên nó có các giá trị riêng thực $r_1, r_2 \ge 0$. Theo phần 3 của @thm:mixv-smooth, $S(K, K, \cdot)$ có mật độ $\det H_K = r_1 r_2$, và $S(K, B, \cdot)$ có mật độ $D(H_K, I) = \frac12 \operatorname{tr} H_K = \frac12 (r_1 + r_2)$, theo đáp án của Câu 3 trong @chk:mixv-smooth và $H_B = I$. Công thức Steiner là $\operatorname{vol}(K + tB) = W_0 + 3W_1 t + 3W_2 t^2 + W_3 t^3$. Với $h_B = 1$ trên mặt cầu, @eq:mixv-area-measure cho $3W_1 = 3V(K, K, B) = \int r_1 r_2 \, d\sigma$ và $3W_2 = 3V(K, B, B) = \frac12 \int (r_1 + r_2) \, d\sigma$, và $W_3 = \kappa_3$. Với hình cầu $rB$, ta được $\frac{4\pi}{3} r^3 + 4\pi r^2 t + 4\pi r t^2 + \frac{4\pi}{3} t^3 = \kappa_3 (r + t)^3$.
:::

::: solution exr:mixv-binomials
Chứng minh ở đây là đầy đủ. Định lý tổng quát là [@mondal2021, Theorem VII.5].

*Nghiệm và lớp kề.* Mỗi số phức khác không có dạng $e^{2\pi i w}$ với một $w \in \mathbb{C}$ nào đó. Viết $c_i = e^{2\pi i \gamma_i}$ và $x_j = e^{2\pi i z_j}$. Khi đó $x^{a_i} = e^{2\pi i \langle a_i, z \rangle}$, nên $x$ là một nghiệm khi và chỉ khi $Az \in \gamma + \mathbb{Z}^n$, tức là $z = A^{-1}(\gamma + m)$ với $m \in \mathbb{Z}^n$. Hai vectơ $z, z'$ cho cùng một $x$ khi và chỉ khi $z - z' \in \mathbb{Z}^n$. Với $z = A^{-1}(\gamma + m)$ và $z' = A^{-1}(\gamma + m')$, điều này có nghĩa là $m - m' \in \Lambda = A\mathbb{Z}^n$. Vậy số nghiệm là chỉ số $N = [\mathbb{Z}^n : \Lambda]$.

*Chỉ số.* Đặt $d = |\det A|$. Ma trận $dA^{-1} = \pm \operatorname{adj} A$ có các phần tử nguyên, nên $d\mathbb{Z}^n \subseteq \Lambda$. Một miền cơ bản của một dàn $\Gamma$ là một tập Borel $F$ mà các ảnh tịnh tiến $F + \lambda$, $\lambda \in \Gamma$, rời nhau và phủ $\mathbb{R}^n$. Hai miền cơ bản $F, F'$ có cùng thể tích:
$$ \operatorname{vol}(F) = \sum_{\lambda \in \Gamma} \operatorname{vol}(F \cap (F' + \lambda)) = \sum_{\lambda \in \Gamma} \operatorname{vol}((F - \lambda) \cap F') = \operatorname{vol}(F') . $$
Tập $A[0, 1)^n$ là một miền cơ bản của $\Lambda$, có thể tích $d$ (@thm:cvar-linear). Nếu $R$ là một hệ đại diện của $\Lambda / d\mathbb{Z}^n$, thì $\bigcup_{r \in R} (A[0, 1)^n + r)$ là một miền cơ bản của $d\mathbb{Z}^n$. Tập $[0, d)^n$ cũng vậy, nên $|R| \cdot d = d^n$. Tương tự, với $[0, 1)^n$, ta có $[\mathbb{Z}^n : d\mathbb{Z}^n] = d^n$. Khi đó $d^n = N \cdot d^{n-1}$, và $N = d$.

*Cận Bernstein.* Đa diện Newton của $x^{a_i} - c_i$ là $[0, a_i]$, và $n! \, V([0, a_1], \dots, [0, a_n]) = |\det A|$ theo @exr:mixv-segments. Vậy cận của @thm:mixv-bernstein đạt được với mọi $c$.
:::

::: answer chk:mixv-opening

1. Với $n = 1$, $\operatorname{vol}(Q + tB) = 1 + 2t$, vì $\kappa_0 = 1$ và $\kappa_1 = 2$. Khoảng $[-t, 1 + t]$ có độ dài $1 + 2t$.
2. Hình vuông cho $1$, bốn hình chữ nhật $1 \times \frac12$ cho $2$, và bốn phần tư hình tròn bán kính $\frac12$ cho $\frac{\pi}{4}$. Tổng $3 + \frac{\pi}{4}$ bằng $1 + 4t + \pi t^2$ tại $t = \frac12$.
3. Các điểm này nằm trong hữu hạn siêu phẳng, và các siêu phẳng là tập có độ đo không. Vậy chúng không làm thay đổi thể tích.
:::

::: answer chk:mixv-cones

1. Với $[0, 1]^2$: $h = 1$ tại $e_1, e_2$ và $h = 0$ tại $-e_1, -e_2$, nên tổng bằng $2 = 2 \operatorname{vol}$. Với $[-\frac12, \frac12]^2$: $4 \cdot \frac12 = 2$.
2. Các mặt tối đa có pháp tuyến $-e_1, -e_2, -e_3$ có diện tích $\frac12$, và mặt tối đa có pháp tuyến $(1, 1, 1)/\sqrt{3}$ có diện tích $\frac{\sqrt{3}}{2}$. Tổng là $-\frac12 (1, 1, 1) + \frac12 (1, 1, 1) = 0$.
3. Theo Bước 1, một mặt tối đa song song với $w$ có hình chiếu là một tập có thể tích $(n-1)$ chiều bằng $0$. Mặt này không thuộc $U_+$ và cũng không thuộc $U_-$, và nó thêm $0$ vào khẳng định.
:::

::: answer chk:mixv-polynomial

1. $V(R, R) = V(S, S) = 4$ và $V(R, S) = \frac{17}{2}$. Diện tích của $2R + 3S$ là $4 \cdot 4 + 17 \cdot 6 + 4 \cdot 9 = 154 = 14 \cdot 11$.
2. $2V(L_1, L_2) = \operatorname{vol}(L_1 + L_2) - \operatorname{vol}(L_1) - \operatorname{vol}(L_2)$, và $6V(L_1, L_2, L_3) = \operatorname{vol}(L_1 + L_2 + L_3) - \operatorname{vol}(L_1 + L_2) - \operatorname{vol}(L_1 + L_3) - \operatorname{vol}(L_2 + L_3) + \operatorname{vol}(L_1) + \operatorname{vol}(L_2) + \operatorname{vol}(L_3)$.
3. Với $\lambda_i = 0$, các mặt của $P_i$ biến mất khỏi tổng, và các pháp tuyến của mặt tối đa có thể thay đổi. Với $[0, 1]^2 + \lambda T$, vectơ $(1, 2)/\sqrt{5}$ là pháp tuyến của một mặt tối đa chỉ khi $\lambda > 0$.
:::

::: answer chk:mixv-rules

1. Chỉ cạnh có pháp tuyến $e_1$ có $h_S > 0$, nên @eq:mixv-facet-formula cho $2V(Q, S) = 1$. Tổng đan dấu là $\operatorname{vol}(Q + S) - 1 - 0 = 2 - 1 = 1$.
2. $V([0, e_1], [0, e_1 + e_2]) = \frac12$ theo @exr:mixv-segments, và $V([0, e_1], [0, 2e_1]) = 0$, vì tổng là một đoạn thẳng.
3. Với $0 \in K_n$, ta có $h_{K_n} \ge 0$, nên mỗi số hạng của @eq:mixv-facet-formula là $\ge 0$. Nếu không có điều kiện này, một số số hạng có thể âm, và dấu của tổng không rõ.
:::

::: answer chk:mixv-examples

1. $\operatorname{per} = 1 \cdot 1 + 2 \cdot 3 = 7$, nên $V = \frac72$. Ngoài ra $B_1 + B_2 = [0, 4] \times [0, 3]$, và $12 - 2 - 3 = 7 = 2V$.
2. $|\det| = 1, 2, 1$ với ba cặp, nên diện tích là $4$.
3. Đa giác Newton là $\operatorname{conv}\{0, (1, 0), (1, 1)\}$. Chỉ cạnh có pháp tuyến $e_1$ của nó có $h_{P_1} > 0$, nên cận là $2V = 1$. Từ $xy = 6$ ta được $x = 1$, và không điểm chung là $(1, 6)$, không có không điểm nào khác.
:::

::: answer chk:mixv-area

1. $S_Q = \delta_{e_1} + \delta_{-e_1} + \delta_{e_2} + \delta_{-e_2}$. Khối lượng $4$ bằng $2V(Q, B)$, tức là chu vi, và $\int u \, dS_Q = 0$.
2. $2V(T, [0, e_2]) = 2 \cdot 0 + 1 \cdot 0 + \sqrt{5} \cdot \frac{2}{\sqrt{5}} = 2$. Ngoài ra $\operatorname{area}(T + [0, e_2]) = 1 + 2 = 3$, và $3 - 1 - 0 = 2$.
3. $S_K = \delta_{e_2} + \delta_{-e_2}$ theo @prop:mixv-flat. Vậy $2V(K, L) = h_L(e_2) + h_L(-e_2)$, bề rộng của $L$ theo hướng $e_2$.
:::

::: answer chk:mixv-steiner

1. $ab + 2(a + b) t + \pi t^2$, nên $W_1 = a + b$ và $V_1 = 2W_1/\kappa_1 = a + b$.
2. $V_0 = 1$, $V_1 = 2$, $V_2 = 1$, $V_3 = 0$.
3. $\kappa_3 (r + t)^3$ có hệ số của $t$ là $4\pi r^2$ và hệ số của $t^2$ là $4\pi r$. Các hệ số này là $\kappa_1 V_2$ và $\kappa_2 V_1$, nên $V_2 = 2\pi r^2$ và $V_1 = 4r$.
:::

::: answer chk:mixv-projections

1. $S$ có các khối lượng $bc, ac, ab$ tại $\pm e_1, \pm e_2, \pm e_3$, nên diện tích bóng là $bc |u_1| + ac |u_2| + ab |u_3|$. Giá trị trung bình của $|u_i|$ là $2\kappa_2/(4\pi) = \frac12$, nên bóng trung bình là $\frac12 (ab + bc + ca)$.
2. $M_1(Q)$ là bề rộng trung bình $w(Q) = \frac32$, và $c_{3,1} = 3\kappa_3/(\kappa_1 \kappa_2) = 2$. Vậy $V_1(Q) = 3$, bằng hệ số $3\pi$ của $t^2$ trong @ex:mixv-cube chia cho $\kappa_2$.
3. $S(D) = 2\pi$ theo @prop:mixv-flat, nên bóng trung bình là $\frac{\pi}{4\pi} \cdot 2\pi = \frac{\pi}{2}$.
:::

::: answer chk:mixv-smooth

1. $2D = \det \operatorname{diag}(4, 7) - 2 - 15 = 11$, nên $D = \frac{11}{2} = \frac12 (1 \cdot 5 + 2 \cdot 3)$.
2. $h_K(u) = r|u| + \langle c, u \rangle$, nên $g = r + c_1 \cos\theta + c_2 \sin\theta$ và $g + g'' = r$. Khi đó $\frac12 \int_0^{2\pi} g \, r \, d\theta = \pi r^2$.
3. $\det(\lambda A + \mu I) = \lambda^2 \det A + \lambda\mu \operatorname{tr} A + \mu^2$, nên $2D(A, I) = \operatorname{tr} A$.
:::
