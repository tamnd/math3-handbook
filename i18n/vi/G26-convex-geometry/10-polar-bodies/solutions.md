---
title: "Lời giải"
source: content/G26-convex-geometry/10-polar-bodies/solutions.md
source_hash: "e74bddf4"
translator: agent
reviewed_by: ""
---

::: solution exr:plbd-polygon-polars
Ta dùng hai quy tắc. Nếu $K = \operatorname{conv}\{ v_1, \dots, v_m \}$, thì $y \in K^\circ$ khi và chỉ khi $\langle v_j, y \rangle \le 1$ với mọi $j$, vì tập các $x$ có $\langle x, y \rangle \le 1$ là tập lồi. Nếu $K$ là tập các $x$ có $\langle w_i, x \rangle \le 1$ với $i = 1, \dots, m$, thì $K = \{ w_1, \dots, w_m \}^\circ$, nên phần 1 của @thm:plbd-bipolar cho $K^\circ = \operatorname{conv}\{ 0, w_1, \dots, w_m \}$.

1. Hình thoi $R$ có đa giác cực cho bởi $|2 y_1| \le 1$, $|y_2| \le 1$. Đó là hình chữ nhật $[-\frac12, \frac12] \times [-1, 1]$ có diện tích $2$. Hai đường chéo của $R$ có độ dài $4$ và $2$, nên $\operatorname{vol}(R) = 4$, và tích là $8$.
2. Tam giác $T$ có đa giác cực cho bởi $y_1 \le 1$, $y_2 \le 1$, $y_1 + y_2 \ge -1$. Đó là tam giác có các đỉnh $(1, 1)$, $(1, -2)$, $(-2, 1)$. Hai cạnh góc vuông của nó có độ dài $3$, nên diện tích của nó là $\frac92$. Diện tích của $T$ là $\frac12 |\det((-1, 1), (-2, -1))| = \frac32$, và tích là $\frac{27}{4}$.
3. Hình chữ nhật $K$ là tập các $x$ có $x_1/3 \le 1$, $-x_1 \le 1$, $\pm x_2 \le 1$. Vậy $K^\circ = \operatorname{conv}\{ (\frac13, 0), (-1, 0), (0, \pm 1) \}$. Đa giác này có hai đường chéo vuông góc với độ dài $\frac43$ và $2$, và có diện tích $\frac43$. Tích là $8 \cdot \frac43 = \frac{32}{3}$.
4. Hình lục giác $H$ có các cạnh nằm trên các đường thẳng $x_1 = \pm 1$, $x_2 = \pm 1$ và $x_2 - x_1 = \pm 1$. Vậy $H^\circ = \operatorname{conv}\{ \pm(1, 0), \pm(0, 1), \pm(1, -1) \}$, là ảnh của $H$ qua $(x_1, x_2) \mapsto (x_1, -x_2)$. Công thức dây giày cho diện tích $3$ với cả hai, và tích là $9$.

Vì $R = -R$, $H = -H$ và đa giác cực của $T$ có trọng tâm tại $0$, phần 4 của @thm:plbd-santalo-point cho $s = 0$ trong ba trường hợp này, và tích bằng $\mathcal{P}(K)$. Ánh xạ $x \mapsto (2 x_1 + 1, x_2)$ biến $[-1, 1]^2$ thành hình chữ nhật, nên $\mathcal{P}(K) = 8 < \frac{32}{3}$.
:::

::: solution exr:plbd-intersection
Với một tập $A$ có $0 \in A$, một điểm $y$ nằm trong $A^\circ$ khi và chỉ khi $\langle x, y \rangle \le 1$ trên $\operatorname{conv}(A)$, vì tập các $x$ này là tập lồi. Vậy $(\operatorname{conv}(K \cup L))^\circ = (K \cup L)^\circ = K^\circ \cap L^\circ$ theo phần 2 của @prop:plbd-polar-rules.

Đặt $C = \operatorname{conv}(K^\circ \cup L^\circ)$. Mỗi tổ hợp lồi của các điểm của $K^\circ \cup L^\circ$ có dạng $(1 - t) p + t q$ với $p \in K^\circ$, $q \in L^\circ$ và $t \in [0, 1]$, vì $K^\circ$ và $L^\circ$ lồi. Vậy $C$ là ảnh của tập compact $K^\circ \times L^\circ \times [0, 1]$ qua một ánh xạ liên tục, và $C$ compact. Nó chứa $K^\circ$, nên $0 \in \operatorname{int} C$ theo phần 3 của @thm:plbd-bipolar. Khẳng định thứ nhất và phần 3 của @thm:plbd-bipolar cho $C^\circ = K^{\circ\circ} \cap L^{\circ\circ} = K \cap L$, và khi đó $C = C^{\circ\circ} = (K \cap L)^\circ$.
:::

::: solution exr:plbd-ellipse-point
Hàm tựa của $D$ là $h_D(y) = |y| + c y_1$, vì $h_B(y) = |y|$ và phép tịnh tiến theo $c e_1$ cộng thêm $\langle c e_1, y \rangle$. Theo định nghĩa của tập cực, $y \in D^\circ$ khi và chỉ khi $h_D(y) \le 1$, tức là $|y| \le 1 - c y_1$. Khi đó $1 - c y_1 \ge 0$, và ta bình phương hai vế rồi hoàn thành bình phương:
$$ (1 - c^2) \Big( y_1 + \frac{c}{1 - c^2} \Big)^2 + y_2^2 \le \frac{1}{1 - c^2} . $$
Ngược lại, trên hình elip này $y_1$ nằm giữa $-1/(1 - c)$ và $1/(1 + c)$, nên $1 - c y_1 > 0$ ở đó, và phép bình phương không làm mất gì. Các bán trục là $1/(1 - c^2)$ và $1/\sqrt{1 - c^2}$, nên diện tích của $D^\circ$ là $\pi (1 - c^2)^{-3/2}$.

Đặt $T = \operatorname{diag}(a, b)$, khi đó $E = TB$, và viết $z = T w$. Phần 5 của @thm:plbd-santalo-point cho $\Phi_E(z) = \Phi_B(w)/(ab)$. Gọi $U$ là một phép quay thỏa mãn $U w = -|w| e_1$. Cũng theo phần 5, $\Phi_B(w) = \Phi_B(U w)$, và $(B + |w| e_1)^\circ$ là tập cực trong phần đầu với $c = |w|$. Vậy $\Phi_B(w) = \pi (1 - |w|^2)^{-3/2}$. Vì $\operatorname{vol}(E) = \pi ab$ và $|w|^2 = z_1^2/a^2 + z_2^2/b^2$, ta được công thức cần chứng minh. Nó nhỏ nhất tại $z = 0$, nên $s(E) = 0$ và $\mathcal{P}(E) = \pi^2$.
:::

::: solution exr:plbd-rectangle
Vật thể $R - z = [-s, a - s] \times [-t, b - t]$ có đa giác cực $\operatorname{conv}\{ (\frac{1}{a - s}, 0), (-\frac1s, 0), (0, \frac{1}{b - t}), (0, -\frac1t) \}$, theo quy tắc thứ hai trong lời giải của @exr:plbd-polygon-polars. Hai đường chéo của nó vuông góc và có độ dài $\frac{a}{s(a - s)}$ và $\frac{b}{t(b - t)}$, nên diện tích của nó là $\frac{ab}{2 s (a - s) t (b - t)}$. Vì $s(a - s) \le a^2/4$ với dấu bằng chỉ khi $s = a/2$, và với $t$ cũng vậy, điểm cực tiểu là tâm, và $\mathcal{P}(R) = ab \cdot \frac{ab \cdot 16}{2 a^2 b^2} = 8$.
:::

::: solution exr:plbd-translate

1. Theo phần 1 của @prop:plbd-radial, $\langle z, y \rangle \le \|z\|_K < 1$ trên $K^\circ$. Với $c = \langle z, y \rangle < 1$, ta được $\langle x - z, F(y) \rangle = (\langle x, y \rangle - c)/(1 - c)$. Số này không quá $1$ khi và chỉ khi $\langle x, y \rangle \le 1$. Vậy $F$ biến các $y$ trong $K^\circ$ có $\langle z, y \rangle < 1$ thành đúng các $w$ trong $(K - z)^\circ$ có $\langle z, w \rangle > -1$, với ánh xạ ngược $w \mapsto w/(1 + \langle z, w \rangle)$. Mỗi $w \in (K - z)^\circ$ có $\langle z, w \rangle > -1$, vì $-\varepsilon z \in K$ với một $\varepsilon > 0$ nhỏ.
2. Đạo hàm là $DF(y) = (1 - c)^{-1} (I + (1 - c)^{-1} y z^{\mathsf T})$. Với các vectơ $p$, $q$, ma trận $I + p q^{\mathsf T}$ là ánh xạ đồng nhất trên $q^\perp$ và biến $p$ thành $(1 + \langle q, p \rangle) p$. Vậy $\det(I + p q^{\mathsf T}) = 1 + \langle q, p \rangle$ khi $\langle q, p \rangle \ne 0$, và hai vế là các đa thức theo $p$, nên công thức đúng với mọi $p$. Do đó $\det DF(y) = (1 - c)^{-n} (1 + c/(1 - c)) = (1 - c)^{-n-1}$, và @thm:cvar-change-of-variables cho công thức cần chứng minh.
3. Cho $K^\circ \subseteq RB$ và $|z| \le 1/(2R)$. Khi đó $\langle z, y \rangle \le \frac12$ trên $K^\circ$, và đạo hàm $(n + 1) y_j (1 - \langle z, y \rangle)^{-n-2}$ của hàm dưới dấu tích phân theo $z_j$ có giá trị tuyệt đối không quá $(n + 1) R \, 2^{n+2}$. Theo @thm:mct-parameter-derivative, $\nabla \Phi_K(0) = (n + 1) \int_{K^\circ} y \, dy$. Áp dụng cho $K - z$, đây là phần 4 tại mỗi $z \in \operatorname{int} K$.
:::

::: solution exr:plbd-quadrilateral
Các cạnh của $Q$ nằm trên các đường thẳng $x_2 = 0$, $x_1 = 2$, $x_1 + 2 x_2 = 4$ và $x_1 = 0$. Theo quy tắc trong @exr:plbd-polygon-polars áp dụng cho $Q - z$, đa giác cực $(Q - z)^\circ$ có các đỉnh
$$ \Big( \frac{1}{2 - z_1}, 0 \Big), \quad \frac{(1, 2)}{4 - z_1 - 2 z_2}, \quad \Big( -\frac{1}{z_1}, 0 \Big), \quad \Big( 0, -\frac{1}{z_2} \Big) . $$
Kiểm thử Go `TestQuadrilateral` tìm $s(Q) = (0.845299, 0.788675)$ bằng phương pháp Newton, kiểm tra rằng `PolarMoment` bằng $0$ tại đó, và cho $M(Q) = 2.598076$ và $\mathcal{P}(Q) = 3 \cdot 2.598076 = 7.794229$. Trọng tâm của $Q$ là $(\frac89, \frac79) = (0.888889, 0.777778)$: hình chữ nhật $[0, 2] \times [0, 1]$ có diện tích $2$ và trọng tâm $(1, \frac12)$, còn tam giác ở phía trên có diện tích $1$ và trọng tâm $(\frac23, \frac43)$. Vậy $s(Q)$ không phải là trọng tâm.
:::

::: solution exr:plbd-gauge-integral

1. Với $u \in S^{k-1}$ và $r \ge 0$ ta có $\|r u\|_K = r/\rho_K(u)$. Theo @thm:cvar-polar và phép thế $r = \rho_K(u) s$,
$$ \int \varphi(\|x\|_K) \, dx = \int_{S^{k-1}} \int_0^\infty \varphi \Big( \frac{r}{\rho_K(u)} \Big) r^{k-1} \, dr \, d\sigma(u) = \int_{S^{k-1}} \rho_K^k \, d\sigma \int_0^\infty \varphi(s) s^{k-1} \, ds . $$
Theo phần 3 của @prop:plbd-radial, thừa số thứ nhất là $k \operatorname{vol}(K)$. Với $\varphi(r) = e^{-r}$, thừa số thứ hai là $\Gamma(k) = (k - 1)!$ theo @def:gamma-function và @prop:gamma-factorial, nên tích phân là $k! \operatorname{vol}(K)$.

2. Đặt $a = \|x\|_K$ và $b = \|y\|_L$, và xét trường hợp $a, b > 0$. Khi đó $(x, y)/(a + b) = \frac{a}{a + b} (x/a, 0) + \frac{b}{a + b} (0, y/b)$ nằm trong $K \oplus L$, nên $\|(x, y)\|_{K \oplus L} \le a + b$. Nếu $a = 0$ hoặc $b = 0$, điều này cũng đúng với một số hạng. Ngược lại, cho $(x, y) \in \lambda (K \oplus L)$ với $\lambda > 0$. Khi đó $(x, y) = \lambda (1 - t)(p, 0) + \lambda t (0, q)$ với $p \in K$, $q \in L$ và $t \in [0, 1]$, nên $a \le \lambda(1 - t)$ và $b \le \lambda t$, và $a + b \le \lambda$.
3. Theo phần 1 trong $\mathbb{R}^{k+l}$, phần 2 và @thm:fub-tonelli,
$$ (k + l)! \operatorname{vol}(K \oplus L) = \int e^{-\|x\|_K} \, dx \int e^{-\|y\|_L} \, dy = k! \operatorname{vol}(K) \, l! \operatorname{vol}(L) . $$
:::

::: solution exr:plbd-firey
Đặt $f = h_K$, $g = h_L$ và $F = h_{K+L} = f + g$ (phần 1 của @prop:cbod-support-rules), và đặt $\mu = \sigma/n$. Các hàm này dương và liên tục trên $S^{n-1}$, vì $0$ là điểm trong của cả ba vật thể. Theo phần 4 của @prop:plbd-radial, $I = \operatorname{vol}((K + L)^\circ) = \int F^{-n} \, d\mu$, $A = \operatorname{vol}(K^\circ) = \int f^{-n} \, d\mu$ và $B = \operatorname{vol}(L^\circ) = \int g^{-n} \, d\mu$.

Viết $F^{-n} = (F^{-n-1} f)^{n/(n+1)} (f^{-n})^{1/(n+1)}$. Bất đẳng thức Hölder (@thm:lsp-holder) với $p = (n + 1)/n$ và $q = n + 1$ cho $I \le X^{n/(n+1)} A^{1/(n+1)}$ với $X = \int F^{-n-1} f \, d\mu$, nên $X \ge I^{(n+1)/n} A^{-1/n}$. Cũng như vậy, $Y = \int F^{-n-1} g \, d\mu \ge I^{(n+1)/n} B^{-1/n}$. Vì $f + g = F$, $X + Y = I$. Vậy $I \ge I^{(n+1)/n} (A^{-1/n} + B^{-1/n})$, và chia hai vế cho $I^{(n+1)/n}$, ta được khẳng định.
:::

::: solution exr:plbd-interval
Trên giấy. Hàm $x \mapsto x y$ tuyến tính, nên giá trị lớn nhất của nó trên $[a, b]$ là $a y$ hoặc $b y$. Do đó $y$ nằm trong tập cực khi và chỉ khi $a y \le 1$ và $b y \le 1$. Vì $a < 0$, điều kiện thứ nhất là $y \ge 1/a$. Vì $b > 0$, điều kiện thứ hai là $y \le 1/b$.

```lean
import Mathlib

theorem polar_Icc (a b : ℝ) (ha : a < 0) (hb : 0 < b) :
    {y : ℝ | ∀ x ∈ Set.Icc a b, x * y ≤ 1} = Set.Icc (1 / a) (1 / b) := by
  ext y
  simp only [Set.mem_ofPred_eq, Set.mem_Icc]
  constructor
  · intro h
    have h1 := h a ⟨le_refl a, by linarith⟩
    have h2 := h b ⟨by linarith, le_refl b⟩
    constructor
    · rw [div_le_iff_of_neg ha]; linarith
    · rw [le_div_iff₀ hb]; linarith
  · rintro ⟨h1, h2⟩ x ⟨hx1, hx2⟩
    rw [div_le_iff_of_neg ha] at h1
    rw [le_div_iff₀ hb] at h2
    rcases le_total 0 y with hy | hy
    · nlinarith
    · nlinarith
```

Lean với bản Mathlib đã cố định chấp nhận chứng minh này trên máy thử của chúng tôi.
:::

::: solution exr:plbd-cube-sections
Ta đồng nhất $E$ với $\mathbb{R}^2$ nhờ một cơ sở trực chuẩn, nên tập cực và diện tích trong $E$ là tập cực và diện tích trong mặt phẳng. Hình lập phương là tập các $x$ có $\langle \pm e_i, x \rangle \le 1$, nên $C^\circ = O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ theo phần 1 của @thm:plbd-bipolar. Theo phần 2 của @prop:plbd-sections, $(C \cap E)^{\circ_E} = O | E$. Đây là bao lồi của sáu điểm $\pm p_i$ với $p_1 = \frac13 (2, -1, -1)$, $p_2 = \frac13 (-1, 2, -1)$, $p_3 = \frac13 (-1, -1, 2)$, vì phép chiếu là tuyến tính. Mỗi $|p_i|^2$ bằng $\frac23$. Theo thứ tự $p_1, -p_3, p_2, -p_1, p_3, -p_2$, hai điểm kề nhau có tích trong $\frac13$, nên có góc $60°$. Vậy $O | E = r P_6$ với $r = \sqrt{2/3}$ trong một cơ sở thích hợp. Đó là một lục giác đều có diện tích $\frac{3\sqrt3}{2} r^2 = \sqrt3$ theo @eq:plbd-polygons.

Theo phần 3 của @thm:plbd-bipolar trong $E$, $C \cap E = (r P_6)^{\circ_E} = r^{-1} P_6^\circ$. Theo @eq:plbd-polygons, diện tích của nó là $6 \tan(\pi/6) \, r^{-2} = 2\sqrt3 \cdot \frac32 = 3\sqrt3$. Nó là một lục giác đều, vì $P_6^\circ$ là lục giác đều. Tích là $3\sqrt3 \cdot \sqrt3 = 9$, là giá trị $6^2 \sin^2(\pi/6)$ của lục giác đều.
:::

::: solution exr:plbd-boundary-bound
Vì $K$ compact, có $x_0 \in \partial K$ thỏa mãn $|x_0 - z| = \delta$, và hình cầu $z + \delta B$ nằm trong $K$. Phần 2 của @thm:cvxh-separation, áp dụng cho $\operatorname{int} K$ và $\{ x_0 \}$, cho ta một vectơ đơn vị $u$ thỏa mãn $\langle x, u \rangle \le \langle x_0, u \rangle$ trên $\operatorname{int} K$, và do đó trên $K$ theo phần 4 của @prop:cvxh-closure. Với $x = z + \delta u$, ta được $\delta \le \langle x_0 - z, u \rangle \le |x_0 - z| = \delta$. Vậy $u = (x_0 - z)/\delta$, và $h_{K - z}(u) = \delta$. Do đó $u/\delta \in (K - z)^\circ$. Vì $K - z \subseteq D B$, phần 1 và phần 5 của @prop:plbd-polar-rules cho $D^{-1} B \subseteq (K - z)^\circ$.

Vậy $(K - z)^\circ$ chứa hình nón có đỉnh $u/\delta$ và có đáy là hình cầu $(n-1)$ chiều $D^{-1} B \cap u^\perp$. Thiết diện của hình nón ở độ cao $s \in [0, 1/\delta]$ là một hình cầu $(n-1)$ chiều có bán kính $D^{-1}(1 - s\delta)$, và @thm:fub-tonelli cho thể tích
$$ \int_0^{1/\delta} \kappa_{n-1} D^{-(n-1)} (1 - s\delta)^{n-1} \, ds = \frac{\kappa_{n-1}}{n D^{n-1} \delta} . $$
Nếu $z_j \to z_0 \in \partial K$, thì các khoảng cách $\delta_j$ dần tới $0$, nên $\Phi_K(z_j) \to \infty$. Đây là phần 2 của @thm:plbd-santalo-point.
:::

::: solution exr:plbd-lp-gamma
Hàm $t \mapsto |t|^p$ lồi với $p \ge 1$, nên $G(x) = \sum_i |x_i|^p$ lồi và $B_p^n = \{ G \le 1 \}$ lồi. Tập này đóng, nằm trong $[-1, 1]^n$ và chứa $[-n^{-1/p}, n^{-1/p}]^n$, nên nó là một vật thể lồi có $0$ là điểm trong. Vì $G(x/\lambda) = \lambda^{-p} G(x)$, phiếm hàm Minkowski của nó là $\|x\|_p = G(x)^{1/p}$.

Vật thể cực. Theo @thm:lsp-holder cho độ đo đếm trên $\{1, \dots, n\}$, $\langle x, y \rangle \le \|x\|_p \|y\|_q$, nên $B_q^n \subseteq (B_p^n)^\circ$. Cho $y \ne 0$, và đặt $x_i = \operatorname{sign}(y_i) |y_i|^{q-1}/\|y\|_q^{q-1}$. Vì $(q - 1) p = q$, ta có $\|x\|_p = 1$ và $\langle x, y \rangle = \|y\|_q$. Vậy $y \in (B_p^n)^\circ$ cho $\|y\|_q \le 1$.

Thể tích. Lấy $\varphi(r) = e^{-r^p}$ trong phần 1 của @exr:plbd-gauge-integral. Theo @thm:fub-tonelli, vế trái là $\big( \int_{\mathbb{R}} e^{-|t|^p} dt \big)^n$. Phép thế $s = r^p$ cho $\int_0^\infty e^{-r^p} r^{k-1} \, dr = \Gamma(k/p)/p$ với $k \ge 1$. Vậy vế trái là $(2\Gamma(1/p)/p)^n$, vế phải là $n \operatorname{vol}(B_p^n) \Gamma(n/p)/p$, và ta được công thức cần chứng minh.
:::

::: solution exr:plbd-john
Vì $-\mathcal{E}_K$ là một ellipsoid nằm trong $-K = K$ và có cùng thể tích, @thm:jhne-ellipsoid cho $\mathcal{E}_K = -\mathcal{E}_K$. Vậy $\mathcal{E}_K = A B$ với một ma trận khả nghịch $A$. Vật thể $A^{-1} K$ đối xứng, và $\mathcal{E}_{A^{-1} K} = A^{-1} \mathcal{E}_K = B$ theo @eq:jhne-affine. Theo @thm:jhne-bounds, $A^{-1} K \subseteq \sqrt{n} B$. Vậy $A B \subseteq K \subseteq \sqrt{n} \, A B$.

Khi đó $\operatorname{vol}(K) \ge |\det A| \kappa_n$. Theo các phần 1, 3, 4 và 5 của @prop:plbd-polar-rules, $K^\circ \supseteq (\sqrt{n} A B)^\circ = n^{-1/2} (A^{\mathsf T})^{-1} B$, nên $\operatorname{vol}(K^\circ) \ge n^{-n/2} |\det A|^{-1} \kappa_n$. Tích của hai cận này là $n^{-n/2} \kappa_n^2$.
:::

::: solution exr:plbd-hanner-counts
Các điểm cực biên. Một song ánh tuyến tính biến tập các điểm cực biên lên tập các điểm cực biên, nên số điểm cực biên của $H$ và của $TH$ bằng nhau.

- Một điểm $(x, y)$ của $H \times H'$ là điểm cực biên khi và chỉ khi $x$ và $y$ là điểm cực biên. Nếu $x = \frac12 (x_1 + x_2)$ với $x_1 \ne x_2$ trong $H$, thì $(x, y)$ là trung điểm của $(x_1, y)$ và $(x_2, y)$. Ngược lại, nếu $(x, y) = \frac12 (X + Y)$, thì các thành phần thứ nhất của $X$ và $Y$ có trung điểm $x$, nên chúng bằng $x$, và với các thành phần thứ hai cũng vậy.
- Các điểm cực biên của $H \oplus H'$ là các $(p, 0)$ và các $(0, q)$ với $p$ và $q$ là điểm cực biên. Mỗi điểm của $H \oplus H'$ có dạng $(1 - t)(p, 0) + t(0, q)$, nên với $0 < t < 1$ nó không phải là điểm cực biên, trừ khi $p = q = 0$. Khi đó nó là $0$, trung điểm của $(p', 0)$ và $(-p', 0)$ với mỗi $p' \ne 0$ trong $H$, vì $H = -H$ theo phần 3 của @prop:plbd-hanner. Vậy một điểm cực biên là một $(p, 0)$ hoặc một $(0, q)$ nào đó, với $p$ là điểm cực biên của $H$ hoặc $q$ là điểm cực biên của $H'$. Ngược lại, cho $p$ là điểm cực biên của $H$ và $(p, 0) = \frac12 (X + Y)$ với $X = (x_1, x_2)$ và $Y = (y_1, y_2)$ trong $H \oplus H'$. Theo @exr:plbd-gauge-integral, $\|x_1\|_H + \|x_2\|_{H'} \le 1$, và với $Y$ cũng vậy. Vì $p$ không nằm trong $\operatorname{int} H$, $\|p\|_H = 1$, và phiếm hàm Minkowski dưới tuyến tính, nên $1 \le \frac12 (\|x_1\|_H + \|y_1\|_H) \le 1 - \frac12 (\|x_2\|_{H'} + \|y_2\|_{H'})$. Vậy $x_2 = y_2 = 0$, và $x_1 = y_1 = p$.

Vậy với $\times$, số điểm cực biên của hai thành phần nhân với nhau, còn với $\oplus$, chúng cộng với nhau.

Các lớp. Với các ánh xạ tuyến tính $T$, $T'$, cho $T \oplus T'$ tác động theo từng khối. Khi đó $TH \times T'H' = (T \oplus T')(H \times H')$ và $TH \oplus T'H' = (T \oplus T')(H \oplus H')$, và phép đổi chỗ hai thành phần là một ánh xạ tuyến tính. Vậy lớp của một tích hay của một tổng $\oplus$ chỉ phụ thuộc vào lớp của hai thành phần. Bằng quy nạp theo các quy tắc trong @sec:plbd-mahler, mỗi đa diện Hanner trong $\mathbb{R}^n$, $n \ge 2$, là $T(H \times H')$ hoặc $T(H \oplus H')$ với các đa diện Hanner $H$, $H'$ trong các số chiều $k, l \ge 1$, $k + l = n$, và mỗi đa diện Hanner trong $\mathbb{R}^1$ là $T[-1, 1]$. Đặt $I = [-1, 1]$, và gọi $C_n$ là hình lập phương và $O_n$ là đa diện chữ thập.

- $n = 1$: chỉ có các $T I$. Một lớp.
- $n = 2$: $I \times I = C_2$ và $I \oplus I = O_2$, và $(x_1, x_2) \mapsto \frac12 (x_1 + x_2, x_1 - x_2)$ biến $C_2$ thành $O_2$. Một lớp.
- $n = 3$: $I \times C_2 = C_3$ và $I \oplus O_2 = O_3$, có $8$ và $6$ điểm cực biên. Hai lớp.
- $n = 4$: các cách tách $1 + 3$ cho $I \times C_3 = C_4$, $I \times O_3$, $I \oplus C_3$ và $I \oplus O_3 = O_4$. Cách tách $2 + 2$ cho $C_2 \times C_2 = C_4$ và $C_2 \oplus C_2$, là một ảnh tuyến tính của $O_2 \oplus O_2 = O_4$. Số điểm cực biên là $16$, $2 \cdot 6 = 12$, $2 + 8 = 10$ và $8$. Các số này khác nhau, nên có bốn lớp.
:::

::: solution exr:plbd-meyer-plane
Nếu $K = [-\alpha, \alpha] \times [-\beta, \beta]$, thì $K^\circ$ là hình thoi có các đỉnh $(\pm 1/\alpha, 0)$, $(0, \pm 1/\beta)$, và tích là $4 \alpha \beta \cdot \frac{2}{\alpha \beta} = 8$. Một hình thoi là đa giác cực của một hình chữ nhật, nên nó cũng cho $8$.

Ngược lại, cho tích bằng $8$, khi đó $V \operatorname{vol}(K^\circ_+) = \frac12$ với $V = \operatorname{vol}(K_+)$. Viết $K \cap e_2^\perp = [-\alpha, \alpha] \times \{0\}$ và $K \cap e_1^\perp = \{0\} \times [-\beta, \beta]$. Trong chứng minh của @thm:plbd-unconditional với $n = 2$, ta có $a_1 = \beta$, $a_2 = \alpha$, $b_1 = 1/\beta$, $b_2 = 1/\alpha$, và $y = (\beta, \alpha)/(2V)$. Chứng minh đó cho
$$ \operatorname{vol}(K^\circ_+) \ge \operatorname{vol}(C'_1) + \operatorname{vol}(C'_2) = \frac{1}{4V} (a_1 b_1 + a_2 b_2) = \frac{1}{2V} , $$
trong đó $C'_1 = \operatorname{conv}\{ 0, y, (0, 1/\beta) \}$ và $C'_2 = \operatorname{conv}\{ 0, y, (1/\alpha, 0) \}$ là các nón từ $y$. Vậy bất đẳng thức đầu tiên là một đẳng thức.

Ta dùng hai lần một nhận xét: nếu $S$ là một tập con đóng của một vật thể lồi $N$ trong mặt phẳng, $N$ có điểm trong, và $\operatorname{vol}(S) = \operatorname{vol}(N)$, thì $S = N$. Thật vậy, quanh một điểm $p$ của $N \setminus S$ có một hình tròn mở $U$ không gặp $S$. Vì $p$ nằm trong bao đóng của $\operatorname{int} N$ (phần 4 của @prop:cvxh-closure), $U \cap \operatorname{int} N$ là một tập con mở khác rỗng của $N \setminus S$, nên $\operatorname{vol}(N) > \operatorname{vol}(S)$.

Vậy $K^\circ_+ = C'_1 \cup C'_2$. Hai tam giác có chung cạnh $[0, y]$, nên tập lồi này là $\operatorname{conv}\{ 0, (1/\alpha, 0), y, (0, 1/\beta) \}$. Bây giờ, áp dụng @eq:plbd-plus cho vật thể không điều kiện $K^\circ$, có vật thể cực là $K$ theo phần 3 của @thm:plbd-bipolar. Kết quả này cho thấy $K_+$ là tập các $x \ge 0$ có $\langle x, v \rangle \le 1$ tại bốn đỉnh $v$, tức là có $x_1 \le \alpha$, $x_2 \le \beta$ và $\langle x, y \rangle \le 1$.

Đặt $r = \alpha \beta / V$. Với $x \in K$, điểm $(x_1, 0)$ là trung điểm của $x$ và $(x_1, -x_2)$, nên $|x_1| \le \alpha$, và cũng như vậy $|x_2| \le \beta$. Vậy $\operatorname{conv}\{ 0, (\alpha, 0), (0, \beta) \} \subseteq K_+ \subseteq [0, \alpha] \times [0, \beta]$, và $1 \le r \le 2$. Ngoài ra $y_1 \alpha = y_2 \beta = r/2$, nên $\langle (\alpha, \beta), y \rangle = r$.

Nếu $r = 1$, thì $V = \alpha \beta$, nên $K_+ = [0, \alpha] \times [0, \beta]$ theo nhận xét trên, và $K$ là hình chữ nhật. Nếu $1 < r \le 2$, đường thẳng $\langle x, y \rangle = 1$ gặp cạnh $x_1 = \alpha$ ở độ cao $(1 - r/2)/y_2 = \beta - (r - 1)/y_2 \ge 0$, và gặp cạnh $x_2 = \beta$ theo cách tương tự. Vậy đường thẳng này cắt khỏi $[0, \alpha] \times [0, \beta]$ một tam giác ở góc có hai cạnh góc vuông $(r - 1)/y_2$ và $(r - 1)/y_1$. Vì $y_1 y_2 = \alpha \beta/(4 V^2)$,
$$ V = \alpha \beta - \frac{(r - 1)^2}{2 y_1 y_2} = \alpha \beta - \frac{2 (r - 1)^2 V^2}{\alpha \beta} . $$
Chia cho $V$, ta được $1 = r - 2(r - 1)^2/r$, tức là $r^2 - 3r + 2 = 0$. Vậy $r = 2$, hai cạnh góc vuông là $\beta$ và $\alpha$, và $K_+ = \operatorname{conv}\{ 0, (\alpha, 0), (0, \beta) \}$. Khi đó $K$ là hình thoi.
:::

::: solution exr:plbd-functional-line
Bước 1, một trường hợp của bất đẳng thức Prékopa và Leindler. Cho $f, g \ge 0$ là các hàm liên tục và bị chặn trên $\mathbb{R}$, khác hàm $0$, và cho $H \ge 0$ là một hàm đo được thỏa mãn $H(\frac{s + t}{2})^2 \ge f(s) g(t)$ với mọi $s, t$. Ta chứng minh rằng $\int H \ge (\int f \int g)^{1/2}$. @sec:brmk-stability phát biểu bất đẳng thức tổng quát mà không chứng minh, nên ta chứng minh trường hợp này.

Chia $f$ cho $\sup f$, $g$ cho $\sup g$ và $H$ cho $(\sup f \sup g)^{1/2}$. Việc này giữ nguyên giả thiết, nên ta có thể lấy $\sup f = \sup g = 1$. Cho $0 < r < 1$. Các tập $A_k = \{ s \in [-k, k] : f(s) \ge r + 1/k \}$ compact và tăng theo $k$, và hợp của chúng là $\{ f > r \}$, một tập khác rỗng. Định nghĩa $B_k$ cho $g$ theo cùng cách. Với $s \in A_k$ và $t \in B_k$, ta có $H(\frac{s + t}{2}) > r$, nên $\frac12 (A_k + B_k) \subseteq \{ H > r \}$. Với $k$ lớn, các tập $A_k$ và $B_k$ khác rỗng, vì chúng tăng và hợp của chúng khác rỗng. Khi đó @thm:brmk-compact với $n = 1$ cho $|A_k + B_k| \ge |A_k| + |B_k|$, nên $|\{ H > r \}| \ge \frac12 |A_k + B_k| \ge \frac12 (|A_k| + |B_k|)$. Khi $k \to \infty$, $|\{ H > r \}| \ge \frac12 (|\{ f > r \}| + |\{ g > r \}|)$. Theo @prop:fub-layer-cake, và vì $f, g \le 1$,
$$ \int H \ge \int_0^1 |\{ H > r \}| \, dr \ge \frac12 \Big( \int f + \int g \Big) \ge \Big( \int f \int g \Big)^{1/2} . $$

Bước 2. Nếu $\psi = 0$ trên $(0, \infty)$, thì $\int \psi = 0$, vì $\psi$ là hàm chẵn. Nếu không, chọn $y_0 > 0$ sao cho $\psi(y_0) > 0$. Khi đó $\varphi(x) \le e^{-x y_0}/\psi(y_0)$ với $x > 0$, nên $x \varphi(x) \le 1/(e y_0 \psi(y_0))$. Điều tương tự đúng khi đổi chỗ $\varphi$ và $\psi$. Đặt $f(s) = e^s \varphi(e^s)$, $g(t) = e^t \psi(e^t)$ và $H(m) = e^m \exp(-\frac12 e^{2m})$. Các hàm này liên tục, $f$ và $g$ bị chặn, và với $m = \frac{s + t}{2}$,
$$ f(s) g(t) \le e^{s + t} \exp(-e^{s + t}) = H(m)^2 . $$
Với $x = e^s$ (@thm:cvar-change-of-variables), $\int f = \int_0^\infty \varphi$, $\int g = \int_0^\infty \psi$ và $\int H = \int_0^\infty e^{-x^2/2} \, dx = \sqrt{\pi/2}$ theo @prop:cvar-gaussian với $n = 1$. Bước 1 cho $\int_0^\infty \varphi \int_0^\infty \psi \le \frac\pi2$. Vì $\varphi$ và $\psi$ là các hàm chẵn, $\int \varphi \int \psi \le 4 \cdot \frac\pi2 = 2\pi$.

Với $\varphi = \psi = e^{-x^2/2}$, ta có $\varphi(x) \psi(y) = e^{-(x^2 + y^2)/2} \le e^{-xy}$, và $\int \varphi \int \psi = (\sqrt{2\pi})^2 = 2\pi$.
:::

::: solution exr:plbd-hexagon-path
Ta có $v_1 - v_5 = (0, \sqrt3)$, nên $w_t = (1, \sqrt3 t)$.

1. Lấy $a = v_5$, $v = v_0$, $b = v_1$, $a' = v_4$ và $b' = v_2$ trong @sec:plbd-cases. Khi đó $\det(a - a', w_t - a) = \sqrt3 (t + \frac12)$ và $\det(b - w_t, b' - b) = \sqrt3 (\frac12 - t)$, nên $J = (-\frac12, \frac12)$. Đỉnh di chuyển $-w_t$ là ảnh của $w_t$ qua $x \mapsto -x$, và hai điều kiện của nó cũng là hai điều kiện này. Vậy $P_t$ lồi với $|t| < \frac12$, và với $|t| \le \frac12$ do qua giới hạn. Các tam giác $v_5 w_t v_1$ và $v_2 (-w_t) v_4$ giữ nguyên diện tích, vì $w_t$ và $-w_t$ di chuyển song song với đáy của chúng, nên $\operatorname{vol}(P_t) = \operatorname{vol}(P_0) = \frac32 \sqrt3$ theo @eq:plbd-polygons. Tại $t = \frac12$, $w_t = (1, \frac{\sqrt3}{2})$ và $v_1$ nằm trên đoạn thẳng $[v_2, w_t]$. Cũng như vậy, $v_4$ nằm trên $[-w_t, v_5]$. Vậy $P_{1/2}$ là hình bình hành có các đỉnh $w_t$, $v_2$, $-w_t$, $v_5$, và $t = -\frac12$ là trường hợp đối xứng gương.
2. Mỗi cạnh $[p, q]$ của $P_t$ cho đỉnh $u$ của $P_t^\circ$ thỏa mãn $\langle u, p \rangle = \langle u, q \rangle = 1$. Cạnh $[w_t, v_1]$ cho $A = \big( \frac{1 - 2t}{1 - t}, \frac{1}{\sqrt3 (1 - t)} \big)$, cạnh $[v_5, w_t]$ cho $F = \big( \frac{1 + 2t}{1 + t}, -\frac{1}{\sqrt3 (1 + t)} \big)$, và cạnh $[v_1, v_2]$ cho $T = (0, \frac{2}{\sqrt3})$. Ba đỉnh còn lại là $-A$, $-F$ và $-T$, nên công thức dây giày cho
$$ \operatorname{vol}(P_t^\circ) = \det(F, A) + \det(A, T) + \det(F, T) = \frac{2}{\sqrt3 (1 - t^2)} + \frac{2}{\sqrt3} \Big( \frac{1 - 2t}{1 - t} + \frac{1 + 2t}{1 + t} \Big) . $$
Tổng của hai phân số trong ngoặc là $(2 - 4t^2)/(1 - t^2)$, nên $\operatorname{vol}(P_t^\circ) = \frac{2}{\sqrt3} \cdot \frac{3 - 4t^2}{1 - t^2}$. Vì $3 - 4t^2 = 4(1 - t^2) - 1$, đây là khẳng định cần chứng minh. Tại $t = 0$, nó bằng $2\sqrt3$, là giá trị trong @eq:plbd-polygons.

3. Vì $P_t = -P_t$, $s(P_t) = 0$, và $\mathcal{P}(P_t) = \frac32 \sqrt3 \cdot \operatorname{vol}(P_t^\circ) = 12 - 3/(1 - t^2)$. Giá trị này giảm từ $9$ tại $t = 0$ xuống $8$ tại $t = \pm\frac12$, khi $P_t$ là một hình bình hành. Vậy đường đi này kết thúc tại giá trị nhỏ nhất trong @thm:plbd-plane cho các vật thể đối xứng.
:::

::: solution exr:plbd-rotation
Ta đi theo Barthe và Fradelizi [@barthefradelizi2013, Section 2, Proposition 2 and Corollary 5], trong trường hợp hai độ dài bằng nhau.

Bước 1. Theo phần 5 của @thm:plbd-santalo-point, $s(K) = s(RK) = R s(K)$, và $0$ là điểm bất động duy nhất của $R$. Vậy $s(K) = 0$ và $\mathcal{P}(K) = \operatorname{vol}(K) \operatorname{vol}(K^\circ)$. Gọi $w$ là một điểm của $K$ có chuẩn lớn nhất. Theo phần 3 của @prop:plbd-polar-rules, ta có thể lấy $|w| = 1$, nên $K \subseteq B$. Các điểm $u_k = R^k w$ nằm trong $K$ và có chuẩn $1$, nên $[0, u_k] \subseteq K$ và $\langle x, u_k \rangle \le |x| \le 1$ trên $K$. Do đó $u_k \in K^\circ$.

Bước 2, một nón. Đặt $\alpha = 2\pi/m \le \frac{2\pi}{3}$, và gọi $C$ là nón gồm các $\lambda u_0 + \mu u_1$ với $\lambda, \mu \ge 0$. Quay hệ tọa độ sao cho $u_0 = (c, -s)$ và $u_1 = (c, s)$ với $c = \cos\frac\alpha2$ và $s = \sin\frac\alpha2$. Đặt $A = \operatorname{vol}(K \cap C)$ và $\ell(x) = \det(u_0, x) + \det(x, u_1) = 2 s x_1$. Với $x \in K \cap C$, các tam giác $\operatorname{conv}\{ 0, u_0, x \}$ và $\operatorname{conv}\{ 0, x, u_1 \}$ nằm trong $K \cap C$, ở hai phía của đường thẳng qua $0$ và $x$. Vậy $A \ge \frac12 \ell(x)$. Với $x = u_1$, điều này cho $A \ge \frac12 \sin\alpha = sc$.

Bây giờ, cho $x \in K \setminus C$ với $x_1 > 0$. Khi đó $\det(u_0, x) < 0$ hoặc $\det(x, u_1) < 0$. Trong trường hợp thứ nhất $s x_1 + c x_2 < 0$, nên $-s x_2 > s^2 x_1/c$, và $\langle x, u_0 \rangle = c x_1 - s x_2 \le 1$ cho $x_1/c < 1$. Trường hợp thứ hai là ảnh đối xứng gương của trường hợp này. Vậy $\ell(x) = 2 s x_1 < 2sc \le 2A$. Do đó $\ell \le 2A$ trên toàn bộ $K$, và $y_0 = (s/A, 0)$ thỏa mãn $\langle x, y_0 \rangle = \ell(x)/(2A) \le 1$ trên $K$. Vậy $y_0 \in K^\circ \cap C$.

Các tam giác $\operatorname{conv}\{ 0, u_0, y_0 \}$ và $\operatorname{conv}\{ 0, y_0, u_1 \}$ nằm trong $K^\circ \cap C$, nên
$$ \operatorname{vol}(K^\circ \cap C) \ge \frac12 \ell(y_0) = \frac{s^2}{A} , \qquad \operatorname{vol}(K \cap C) \operatorname{vol}(K^\circ \cap C) \ge \sin^2 \frac{\pi}{m} . $$

Bước 3. Các nón $R^k C$, $k = 0, \dots, m - 1$, phủ mặt phẳng và chỉ gặp nhau theo các tia. Theo phần 4 của @prop:plbd-polar-rules, $R K^\circ = (RK)^\circ = K^\circ$. Vậy mỗi nón trong $m$ nón cắt $K$ theo một phần có diện tích $\operatorname{vol}(K)/m$ và cắt $K^\circ$ theo một phần có diện tích $\operatorname{vol}(K^\circ)/m$, và bước 2 cho $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge m^2 \sin^2(\pi/m)$. Đa giác đều $m$ cạnh $P_m$ thỏa mãn $R P_m = P_m$ và đạt giá trị này theo @eq:plbd-polygons.
:::

::: answer chk:plbd-opening

1. $\operatorname{vol}(P_8) = 4 \sin\frac\pi4 = 2\sqrt2 = 2.828427$ và $\operatorname{vol}(P_8^\circ) = 8 \tan\frac\pi8 = 8(\sqrt2 - 1) = 3.313708$. Tích là $64 \sin^2\frac\pi8 = 32 - 16\sqrt2 = 9.372583$, như trong bảng.
2. $Q - z = [-1.5, 0.5] \times [-1, 1]$, nên đa giác cực có các đỉnh $(2, 0)$, $(-\frac23, 0)$ và $(0, \pm 1)$. Hai đường chéo của nó có độ dài $\frac83$ và $2$, và diện tích của nó là $\frac83$.
3. Với $x > 0$, $x - \sin x = \int_0^x (1 - \cos t) \, dt > 0$, vì hàm dưới dấu tích phân liên tục, không âm và không đồng nhất bằng $0$ trên $(0, x)$. Với $x = \pi/m$, ta được $m \sin(\pi/m) < \pi$.
:::

::: answer chk:plbd-polar

1. Tam giác là tập các $x$ có $\langle (-1, 0), x \rangle \le 1$, $\langle (0, -1), x \rangle \le 1$ và $\langle (1, 1), x \rangle \le 1$. Theo phần 1 của @thm:plbd-bipolar, đa giác cực của nó là tam giác có các đỉnh $(-1, 0)$, $(0, -1)$, $(1, 1)$. Tam giác này chứa $0$ và nhận $0$ làm trọng tâm.
2. $\|x\|_K = x/2$ với $x \ge 0$ và $\|x\|_K = -x$ với $x \le 0$. Tập cực là $K^\circ = [-1, \frac12]$, và $h_{K^\circ}(x) = \max(-x, \frac{x}{2})$ là cùng một hàm.
3. Nếu $0 \in \partial K$, thì $h_K(u_0) = 0$ với một pháp tuyến ngoài $u_0$ tại $0$. Vậy $\rho_{K^\circ}(u_0) = 1/h_K(u_0)$ không có nghĩa: $K^\circ$ chứa tia qua $u_0$ và không bị chặn (phần 2 của @thm:plbd-bipolar).
:::

::: answer chk:plbd-santalo-point

1. $\Phi_Q(a, b) = \frac{2}{(1 - a^2)(1 - b^2)}$, nên $\nabla \Phi_Q = \Big( \frac{4a}{(1 - a^2)^2 (1 - b^2)}, \frac{4b}{(1 - a^2)(1 - b^2)^2} \Big)$. Gradient này bằng $0$ chỉ khi $a = b = 0$.
2. $(K - z)^\circ = [-\frac{1}{1 + z}, \frac{1}{2 - z}]$, nên $\Phi_K(z) = \frac{3}{(1 + z)(2 - z)}$. Hàm này nhỏ nhất tại $z = \frac12$ với giá trị $\frac43$, và $\mathcal{P}(K) = 3 \cdot \frac43 = 4 = \kappa_1^2$.
3. Nếu $K = -K$, thì $K^\circ = -K^\circ$, và phép đổi biến $y \mapsto -y$ cho $\int_{K^\circ} y \, dy = -\int_{K^\circ} y \, dy = 0$. Vậy $z = 0$ có tính chất trong phần 4, và $s(K) = 0$.
:::

::: answer chk:plbd-inequality

1. Ở đây $a = b = 1$ và $A = B = 1$. Điểm $\frac{2st}{s + t}$ nằm trong $(0, 1)$, tại đó $F = 1 = f(s)^{t/(s+t)} g(t)^{s/(s+t)}$. Vậy @eq:plbd-three đúng, và $\int F = 1 = \frac{2AB}{A + B}$. Đây là trường hợp dấu bằng xảy ra của phần 2, với $f = g$.
2. Dây cung phía trên $x_1 \in [0, 1]$ là $[0, 1 - x_1]$, nên $\operatorname{St}_u T$ là tập các $x$ có $0 \le x_1 \le 1$ và $|x_2| \le \frac12 (1 - x_1)$. Đó là tam giác có các đỉnh $(0, \pm\frac12)$, $(1, 0)$. Nó là một ảnh afin của $T$ và có cùng diện tích $\frac12$. Vậy $M(\operatorname{St}_u T) = \mathcal{P}(T)/\operatorname{vol}(T) = M(T)$, và bất đẳng thức của @prop:plbd-steiner-step ở đây là một đẳng thức.
3. Điểm Santaló $y$ được dùng trong bước 1, để được $y \in u^\perp$, và ở cuối, khi $\operatorname{vol}(L') = M(\operatorname{St}_u K)$. Điểm $z$ được dùng trong bước 4: nó cho $A = B$, nên phần 1 của @lem:plbd-one-dimensional cho $2A = \operatorname{vol}(L)$ chứ không chỉ số nhỏ hơn $\frac{4AB}{A + B}$.
:::

::: answer chk:plbd-equality

1. $h_E(u_\theta) = |(2\cos\theta, \sin\theta)|$, nên $h_E(u_\theta)^2 = 4\cos^2\theta + \sin^2\theta = \frac52 + \frac32 \cos 2\theta$, với $\theta_0 = 0$.
2. Trong mặt phẳng, thiết diện theo một đường thẳng là một đoạn thẳng, và mỗi đoạn thẳng đều đối xứng tâm. Vậy giả thiết đúng với mỗi $L = -L$, chẳng hạn với hình vuông, và hình vuông không phải là hình elip.
3. $L'$ đối xứng qua $u^\perp$, nên $\operatorname{vol}(L') = 2 \int_0^\infty F$. Trong trường hợp dấu bằng xảy ra, $\operatorname{vol}(L') = M(\operatorname{St}_u K) = M(K) = \operatorname{vol}(L)$, vì $z = s(K) = 0$.
:::

::: answer chk:plbd-mahler

1. $K_+ = [0, 1]^2$. Với $y = (\frac12, \frac12)$, $\langle x, y \rangle = \frac12 (x_1 + x_2) \le 1$ trên $K_+$, nên $y \in K^\circ_+$, và giá trị $1$ tại $x = (1, 1)$ cho thấy $y$ nằm trên cạnh $y_1 + y_2 = 1$ của $K^\circ_+$.
2. Với $k = 2$ và $l = 1$: $\pi^2 \cdot 4 \cdot \frac{2! \, 1!}{3!} = \frac{4\pi^2}{3} = 13.159473$.
3. Các nón $C_i$ phải nằm trong $K_+$, và $\operatorname{vol}(C_i) = x_i a_i/n$ cần $x_i \ge 0$. Với một điểm của $K$ có $x_i < 0$, nón trên $F_i$ ra khỏi $\mathbb{R}^n_+$, và công thức sẽ cho một thể tích âm.
:::

::: answer chk:plbd-cases

1. Với $a = (\frac12, -\frac{\sqrt3}{2})$ và $b = (\frac12, \frac{\sqrt3}{2})$: $\Delta = \frac{\sqrt3}{4}$ và $\det(a, b) = \det(v, b) = \det(a, v) = \frac{\sqrt3}{2}$, nên tam giác bị cắt bỏ có diện tích $2 \cdot \frac{3}{16} \big/ \frac{3\sqrt3}{8} = \frac{1}{\sqrt3}$. Đa giác cực của $P'$ là $P_6^\circ$ cùng với tam giác có các đỉnh $(1, \pm\frac{1}{\sqrt3})$ và $(2, 0)$, có diện tích $\frac{1}{\sqrt3}$. Vậy $\operatorname{vol}(P'^\circ) = \frac{7}{\sqrt3} = 4.041452$, và vế phải là $\frac{6}{\sqrt3} = 2\sqrt3 = \operatorname{vol}(P^\circ)$.
2. Nếu $0$ nằm trong tam giác mở $a v b$, thì $\det(a, b) < 0$ và $0 \notin P'$. Vậy $P'^\circ$ không bị chặn theo phần 2 của @thm:plbd-bipolar, $\operatorname{vol}(P'^\circ) = \infty$, và @eq:plbd-vertex không cho thông tin nào.
3. Lấy $g$ và $t^*$ như trong chứng minh. Dấu bằng cần $\int (t - t^*)(f - g) = 0$ với một hàm dưới dấu tích phân không dương, nên $f = g$ hầu khắp nơi. Cả hai hàm liên tục tại những nơi chúng dương, nên $a = 1/c$ và $f(t) = f(0)(1 - t/a)^{n-1}$ trên $[0, a]$. Ngược lại, các hàm $f$ này cho dấu bằng: cả hai vế bằng $f(0) a^2/(n(n + 1))$.
:::

::: answer chk:plbd-lower

1. Với $n = 3$, cận là $\frac{8}{20} \big( \frac{4\pi}{3} \big)^2 = 7.018385$, nhỏ hơn $\frac{32}{3} = 10.666667$.
2. Đó là các vật thể $K$ sao cho $K$ hoặc $K^\circ$ là một hình hộp. Hình lập phương $[-1, 1]^3$ và khối bát diện $\operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ là hai vật thể như vậy. Chúng có $8$ và $6$ đỉnh, nên không ánh xạ tuyến tính nào biến vật thể này thành vật thể kia.
:::
