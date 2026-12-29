---
title: "Lời giải"
source: content/G26-convex-geometry/02-convex-bodies/solutions.md
source_hash: "ffc271af"
translator: agent
reviewed_by: ""
---

::: solution exr:cbod-four-bodies
Một điểm của bao lồi của hữu hạn điểm $y_1, \dots, y_k$ là $\sum_i \lambda_i y_i$ với các trọng số $\lambda_i \ge 0$ có tổng bằng $1$. Vậy $\langle \sum_i \lambda_i y_i, x \rangle \le \max_i \langle y_i, x \rangle$, và giá trị lớn nhất của một hàm tuyến tính trên bao lồi bằng giá trị lớn nhất của nó tại các điểm $y_i$.

1. Tam giác có các đỉnh $0$, $e_1$ và $e_2$, nên $h(x) = \max(0, x_1, x_2)$.
2. Một điểm của $B(c, r)$ có dạng $c + rz$ với $|z| \le 1$. Khi đó $\langle c + rz, x \rangle \le \langle c, x \rangle + r|x|$, và dấu bằng xảy ra tại $z = x/|x|$ với $x \ne 0$. Vậy $h(x) = \langle c, x \rangle + r|x|$.
3. Hình chữ nhật có các đỉnh $(0, 0)$, $(a, 0)$, $(0, b)$ và $(a, b)$. Vậy $h(x) = \max(0, a x_1, b x_2, a x_1 + b x_2) = a \max(x_1, 0) + b \max(x_2, 0)$.
4. Đoạn thẳng là bao lồi của $p$ và $q$, nên $h(x) = \max(\langle p, x \rangle, \langle q, x \rangle)$.
:::

::: solution exr:cbod-dilates
Nếu $\lambda + \mu = 0$, cả hai vế đều là $\{0\}$. Cho $\lambda + \mu > 0$. Mỗi điểm $(\lambda + \mu) x$ với $x \in K$ bằng $\lambda x + \mu x \in \lambda K + \mu K$. Ngược lại, với $x, y \in K$,
$$ \lambda x + \mu y = (\lambda + \mu) \Big( \frac{\lambda}{\lambda + \mu} x + \frac{\mu}{\lambda + \mu} y \Big) \in (\lambda + \mu) K , $$
vì $K$ lồi. Với $A = \{0, 1\}$ ta được $A + A = \{0, 1, 2\}$ và $2A = \{0, 2\}$.
:::

::: solution exr:cbod-faces-direct
Cho $x \in F(K, u)$ và $y \in F(L, u)$. Khi đó $\langle x + y, u \rangle = h_K(u) + h_L(u) = h_{K + L}(u)$ theo @prop:cbod-support-rules, nên $x + y \in F(K + L, u)$. Ngược lại, cho $z \in F(K + L, u)$, và viết $z = x + y$ với $x \in K$ và $y \in L$. Khi đó $\langle x, u \rangle + \langle y, u \rangle = h_K(u) + h_L(u)$, và $\langle x, u \rangle \le h_K(u)$, $\langle y, u \rangle \le h_L(u)$. Vậy dấu bằng xảy ra ở cả hai bất đẳng thức, và $x \in F(K, u)$, $y \in F(L, u)$.

Cho $Q = [0, 1]^2$ và $T = \operatorname{conv}\{0, e_1, e_2\}$.

1. $F(Q, e_1) = \{1\} \times [0, 1]$ và $F(T, e_1) = \{e_1\}$, nên mặt là đoạn thẳng từ $(2, 0)$ đến $(2, 1)$.
2. $F(Q, e_2) = [0, 1] \times \{1\}$ và $F(T, e_2) = \{e_2\}$, nên mặt là đoạn thẳng từ $(0, 2)$ đến $(1, 2)$.
3. $F(Q, (1, 1)) = \{(1, 1)\}$ và $F(T, (1, 1))$ là đoạn thẳng từ $e_1$ đến $e_2$. Vậy mặt là đoạn thẳng từ $(2, 1)$ đến $(1, 2)$.

Tổng là ngũ giác có các đỉnh $(0, 0)$, $(2, 0)$, $(2, 1)$, $(1, 2)$ và $(0, 2)$.
:::

::: solution exr:cbod-square-disc-distance
Hình vuông $C$ có các đỉnh $(\pm 1, \pm 1)$, nên $h_C(u) = |u_1| + |u_2|$, và $h_B(u) = 1$ với $|u| = 1$. Vì $|u_i| \le 1$, ta có $|u_1| + |u_2| \ge u_1^2 + u_2^2 = 1$. Ngoài ra $(|u_1| + |u_2|)^2 = 1 + 2|u_1 u_2| \le 2$. Vậy
$$ 0 \le h_C(u) - h_B(u) \le \sqrt{2} - 1 , $$
và dấu bằng ở vế phải xảy ra tại $u = (1, 1)/\sqrt{2}$. Theo @eq:cbod-metric, khoảng cách là $\sqrt{2} - 1$. Đó là khoảng cách từ đỉnh $(1, 1)$ đến $B$.
:::

::: solution exr:cbod-ellipse-width
Theo @ex:cbod-support-examples, $h(u) = (a^2 u_1^2 + b^2 u_2^2)^{1/2}$. Vì $h(-u) = h(u)$, bề rộng là $2h(u)$. Với một vectơ đơn vị $u$, số $a^2 u_1^2 + b^2 u_2^2$ nằm giữa $\min(a^2, b^2)$ và $\max(a^2, b^2)$, và nó đạt các giá trị này tại $e_1$ và $e_2$. Vậy bề rộng nhỏ nhất là $2\min(a, b)$ và bề rộng lớn nhất là $2\max(a, b)$.
:::

::: solution exr:cbod-ellipse-polygons
Các đỉnh của $P_m$ nằm trong $E$, nên $P_m \subseteq E$ và $h_{P_m} \le h_E$. Theo @eq:cbod-metric,
$$ d_H(P_m, E) = \max_{\theta} \Big( h_E(u(\theta)) - \max_k \langle v_k, u(\theta) \rangle \Big) , \qquad h_E(u) = (4u_1^2 + u_2^2)^{1/2} . $$
Một phép tính số trên $200000$ góc cách đều, với một phép tìm kiếm mịn hơn ở gần góc tốt nhất, cho các giá trị sau.

| $m$ | $d_H(P_m, E)$ | $m^2 d_H(P_m, E)$ |
| --- | --- | --- |
| $8$ | $0.126897$ | $8.1214$ |
| $16$ | $0.036407$ | $9.3202$ |
| $32$ | $0.009495$ | $9.7226$ |
| $64$ | $0.002400$ | $9.8322$ |
| $128$ | $0.000602$ | $9.8602$ |

Giá trị đoán là $\pi^2 \approx 9.8696$. Ta chứng minh điều này. Gọi $A$ là ma trận chéo có các phần tử $2$ và $1$, nên $E = A B$ và $v_k = A c_k$ với $c_k = u(2\pi k/m)$. Đặt $\delta = \pi/m$.

Cận trên. Cho $|u| = 1$, và cho $y \in E$ thỏa $\langle y, u \rangle = h_E(u)$. Ta có thể lấy $y = A c$ với $|c| = 1$. Khi đó $c$ nằm trên một cung của đường tròn giữa $c_k$ và $c_{k+1}$. Gọi $c_*$ là trung điểm của cung này. Khi đó $c = \alpha c_* + \beta c_*^\perp$ với $\cos\delta \le \alpha \le 1$ và $|\beta| \le \sin\delta$. Điểm $z = A(\cos\delta \, c_* + \beta c_*^\perp)$ nằm trên cạnh $[v_k, v_{k+1}]$, nên $\langle z, u \rangle \le h_{P_m}(u)$. Ngoài ra $y - z = (\alpha - \cos\delta) A c_*$ và $\langle A c_*, u \rangle \le h_E(u) \le 2$. Vậy $h_E(u) - h_{P_m}(u) \le \langle y - z, u \rangle \le 2(1 - \cos\delta)$.

Cận dưới. Lấy $c_* = u(\delta)$, trung điểm giữa $c_0 = e_1$ và $c_1$, và cho $u$ là vectơ đơn vị theo hướng của $A^{-1} c_*$. Khi đó $\langle A c, u \rangle = \langle c, A u \rangle = \lambda \langle c, c_* \rangle$ với $\lambda = h_E(u) > 0$, vì $A$ đối xứng. Giá trị lớn nhất của $\langle c_k, c_* \rangle$ trên các đỉnh là $\cos\delta$. Vậy $h_{P_m}(u) = \lambda \cos\delta$ và $h_E(u) = \lambda$, và $d_H(P_m, E) \ge (1 - \cos\delta) h_E(u)$.

Khi $m \to \infty$, $m^2 (1 - \cos(\pi/m)) \to \pi^2/2$, và $u \to e_1$ cho $h_E(u) \to 2$. Cả hai cận cho $m^2 d_H(P_m, E) \to \pi^2$. Các chỏm ở hai đầu của trục dài là các chỏm lớn nhất, vì $A$ kéo giãn chúng theo hệ số $2$. Vậy giới hạn bằng hai lần giới hạn $\pi^2/2$ của hình tròn trong @eq:cbod-regular-polygons.
:::

::: solution exr:cbod-hull-union
Tập $K \cup L$ compact, nên $M = \operatorname{conv}(K \cup L)$ là một vật thể lồi theo @cor:cvxh-hull-compact. Mỗi điểm của $M$ là một tổ hợp $\sum_i \lambda_i y_i$ của các điểm $y_i \in K \cup L$ với các trọng số có tổng bằng $1$. Vậy $\langle \sum_i \lambda_i y_i, x \rangle \le \max_i \langle y_i, x \rangle \le \max(h_K(x), h_L(x))$. Vì $K \cup L \subseteq M$, ta cũng có $h_M \ge \max(h_K, h_L)$.

Hàm $\min(h_K, h_L)$ không nhất thiết là một hàm tựa. Cho $K = \{e_1\}$ và $L = \{-e_1\}$. Khi đó $p = \min(h_K, h_L)$ là $p(x) = -|x_1|$, và $p(e_1) + p(-e_1) = -2 < 0 = p(0)$. Vậy $p$ không phải là hàm dưới tuyến tính. Nếu $K \subseteq L$, thì $\min(h_K, h_L) = h_K$ là một hàm tựa.
:::

::: solution exr:cbod-abc
Nếu $a, b, c \ge 0$, thì $a|x_1|$, $b|x_2|$ và $c|x|$ là các hàm tựa của các đoạn thẳng $[-a, a] \times \{0\}$ và $\{0\} \times [-b, b]$ và của hình tròn $cB$ (@exr:cbod-four-bodies). Theo @prop:cbod-support-rules, $h$ là hàm tựa của $[-a, a] \times [-b, b] + cB$. Với $c > 0$, đây là một hình chữ nhật bo tròn ở các đỉnh.

Ngược lại, cho $h$ là một hàm tựa. Khi đó $h$ là hàm dưới tuyến tính, nên nó lồi, và $g(s) + g(-s) \ge 2g(0)$ với thu hẹp $g$ của nó trên mỗi đường thẳng.

1. Trên đường thẳng $x = (s, 1)$ ta được $2a|s| + 2c\big((1 + s^2)^{1/2} - 1\big) \ge 0$. Vì $0 \le (1 + s^2)^{1/2} - 1 \le s^2/2$, điều này cho $2a|s| + |c| s^2 \ge 0$. Chia cho $|s|$ và cho $s \to 0$: $a \ge 0$.
2. Trên đường thẳng $x = (1, s)$, lập luận tương tự cho $b \ge 0$.
3. Trên đường thẳng $x = (1 + s, 1 - s)$ với $|s| < 1$, các số hạng chứa $a$ và $b$ là tuyến tính theo $s$. Vậy $2c\big((2 + 2s^2)^{1/2} - \sqrt{2}\big) \ge 0$, và $c \ge 0$.

Vậy $h$ là một hàm tựa khi và chỉ khi $a, b, c \ge 0$.
:::

::: solution exr:cbod-lean-sum
Trên giấy: có $x \in A$ sao cho $\langle x, u \rangle = a$ và có $y \in C$ sao cho $\langle y, u \rangle = b$. Khi đó $x + y \in A + C$ có giá trị $a + b$. Mỗi điểm của $A + C$ có dạng $x' + y'$ với $x' \in A$ và $y' \in C$, và giá trị của nó là $\langle x', u \rangle + \langle y', u \rangle \le a + b$. Chứng minh Lean đi theo các bước này.

```lean
import Mathlib
open Pointwise

theorem g26_supp_add {n : ℕ} (u : EuclideanSpace ℝ (Fin n)) {A C : Set (EuclideanSpace ℝ (Fin n))} {a b : ℝ}
    (ha : IsGreatest ((fun x => inner ℝ x u) '' A) a)
    (hb : IsGreatest ((fun x => inner ℝ x u) '' C) b) :
    IsGreatest ((fun x => inner ℝ x u) '' (A + C)) (a + b) := by
  obtain ⟨⟨x, hx, rfl⟩, ha2⟩ := ha
  obtain ⟨⟨y, hy, rfl⟩, hb2⟩ := hb
  refine ⟨⟨x + y, Set.add_mem_add hx hy, inner_add_left x y u⟩, ?_⟩
  rintro _ ⟨_, ⟨x', hx', y', hy', rfl⟩, rfl⟩
  simp only [inner_add_left]
  exact add_le_add (ha2 ⟨x', hx', rfl⟩) (hb2 ⟨y', hy', rfl⟩)
```

Dòng `open Pointwise` làm cho $A + C$ là tập các tổng $x + y$. Hai dòng đầu của chứng minh lấy các điểm $x$ và $y$ ra từ các giả thiết. Dòng `refine` đưa ra điểm $x + y$, và ba dòng cuối chứng minh cận cho một điểm $x' + y'$.
:::

::: solution exr:cbod-area-h
Mở rộng $h$ thành $H(r u(\theta)) = r h(\theta)$ với $r > 0$. Đây là $h_K$, và nó thuộc lớp $C^2$ trên $\mathbb{R}^2 \setminus \{0\}$. Trong tọa độ cực với $r = 1$, gradient của $H$ tại $u(\theta)$ là $(\partial_r H) u + (\partial_\theta H) u^\perp = h(\theta) u(\theta) + h'(\theta) u^\perp(\theta)$. Theo @cor:cbod-gradient, gradient này là điểm duy nhất của $F(K, u(\theta))$, nên $F(K, u(\theta)) = \{x(\theta)\}$.

Vì $u' = u^\perp$ và $(u^\perp)' = -u$,
$$ x' = h' u + h u^\perp + h'' u^\perp - h' u = (h + h'') u^\perp . $$
Vậy $x$ tuần hoàn với chu kỳ $2\pi$, thuộc lớp $C^1$, và $x' \ne 0$. Theo @thm:cvxh-support, mỗi điểm biên của $K$ nằm trong một mặt $F(K, u)$, nên mỗi điểm của $\partial K$ là một giá trị của $x$.

1. $K$ không nằm trên một đường thẳng. Nếu $\langle y, v \rangle$ có cùng một giá trị với mọi $y \in K$, với một vectơ đơn vị $v$, thì $K = F(K, v)$ sẽ chỉ là một điểm $z$. Khi đó $h = \langle z, u \rangle$ và $h + h'' = 0$, trái với giả thiết. Vậy $K$ có điểm trong theo @prop:cvxh-relative-interior.
2. Ánh xạ $x$ là đơn ánh trên $[0, 2\pi)$. Cho $x(s) = x(t) = z$ với $u(s) \ne u(t)$. Cả hai vectơ nằm trong nón lồi $N(K, z)$ của @def:cbod-normal-cone. Nếu $u(s) = -u(t)$, thì $\langle y, u(s) \rangle = \langle z, u(s) \rangle$ với mọi $y \in K$, trái với phần 1. Trong trường hợp còn lại, $N(K, z)$ chứa $u(\theta)$ với mọi $\theta$ trên cung ngắn hơn giữa $s$ và $t$. Vậy $x(\theta) = z$ trên cung này, trái với $x' \ne 0$.
3. Ta có thể giả sử $0$ là một điểm trong. Phép tịnh tiến $K$ theo $a$ cộng thêm $l(\theta) = \langle a, u(\theta) \rangle$ vào $h$, và $l + l'' = 0$. Hai lần tích phân từng phần cho $\int_0^{2\pi} l (h + h'') \, d\theta = \int_0^{2\pi} (l + l'') h \, d\theta = 0$. Vậy phép tịnh tiến không làm thay đổi $\int_0^{2\pi} h (h + h'') \, d\theta$.
4. Bây giờ $h > 0$, và mỗi tia từ $0$ cắt $\partial K$ tại đúng một điểm. Theo phần 2, ánh xạ $\psi(s, \theta) = s x(\theta)$ là đơn ánh trên $(0, 1) \times (0, 2\pi)$. Ảnh của nó là phần trong của $K$ bỏ đi đoạn thẳng $\{s x(0) : 0 \le s < 1\}$. Đoạn thẳng này là một tập có độ đo không. Tập $\partial K$ cũng vậy, vì $\lambda K$ nằm trong phần trong của $K$ với $0 < \lambda < 1$ và $\operatorname{vol}(\lambda K) = \lambda^2 \operatorname{vol}(K)$.

Các cột của $D\psi$ là $x$ và $s x'$, và $\det(h u + h' u^\perp, u^\perp) = h$. Vậy $\det D\psi = s \, h (h + h'') > 0$. Theo @thm:cvar-change-of-variables và @thm:fub-tonelli,
$$ \operatorname{vol}(K) = \int_0^1 \int_0^{2\pi} s \, h (h + h'') \, d\theta \, ds = \frac12 \int_0^{2\pi} h (h + h'') \, d\theta = \frac12 \int_0^{2\pi} (h^2 - h'^2) \, d\theta . $$
Bước cuối lấy tích phân từng phần của $h h''$, và các số hạng biên triệt tiêu nhau, vì $h$ tuần hoàn với chu kỳ $2\pi$.

Hình elip. Đặt $D(\theta) = a^2 \cos^2\theta + b^2 \sin^2\theta$, nên $h = D^{1/2}$ và $h' = (b^2 - a^2) \sin\theta \cos\theta / h$. Cho $a \ne b$. Từ $(a^2 - b^2)\cos^2\theta = D - b^2$ và $(a^2 - b^2)\sin^2\theta = a^2 - D$,
$$ h'^2 = \frac{(D - b^2)(a^2 - D)}{D} = -D + (a^2 + b^2) - \frac{a^2 b^2}{D} . $$
Từ $D = h^2$ ta được $h h'' + h'^2 = \frac12 D'' = a^2 + b^2 - 2D$. Vậy $h + h'' = a^2 b^2 / h^3 > 0$, và giả thiết được thỏa. Ta có $\int_0^{2\pi} D \, d\theta = \pi(a^2 + b^2)$. Phép thế $t = \tan\theta$ trên mỗi phần tư cho $\int_0^{2\pi} D^{-1} \, d\theta = 4 \int_0^\infty (a^2 + b^2 t^2)^{-1} \, dt = 2\pi/(ab)$. Vậy $\int_0^{2\pi} h'^2 \, d\theta = \pi(a^2 + b^2) - 2\pi ab = \pi(a - b)^2$, và
$$ \frac12 \Big( \pi(a^2 + b^2) - \pi(a - b)^2 \Big) = \pi a b , $$
là diện tích của hình elip. Với $a = b$, công thức cho ngay $\pi a^2$.
:::

::: solution exr:cbod-bounded-above
Cho $f \le M$ trên $\mathbb{R}^n$, và cho $x, y \in \mathbb{R}^n$. Đặt $g(t) = f(x + t(y - x))$, một hàm lồi trên $\mathbb{R}$. Với $t > 1$ ta có $1 = (1 - 1/t) \cdot 0 + (1/t) \cdot t$, nên $g(1) \le (1 - 1/t) g(0) + (1/t) g(t)$. Điều này cho
$$ g(t) \ge g(0) + t \big( g(1) - g(0) \big) . $$
Nếu $g(1) > g(0)$, vế phải tiến tới $\infty$, trái với $g \le M$. Vậy $f(y) = g(1) \le g(0) = f(x)$. Ta đổi vai trò của $x$ và $y$ và được $f(x) = f(y)$.
:::

::: solution exr:cbod-c1
Trước hết, tại một điểm $x \in V$, dưới gradient duy nhất là $\nabla f(x)$. Theo @thm:cbod-subgradient, có một dưới gradient $a$, và $\langle a, v \rangle \le f'(x; v) = \langle \nabla f(x), v \rangle$ với mọi $v$. Thay $v$ bằng $-v$, ta được dấu bằng, nên $a = \nabla f(x)$.

Cho $x_j \to x$ trong $V$. Theo @thm:cbod-lipschitz, $f$ là Lipschitz với một hằng số $L$ trên một hình cầu $B(x, 2r) \subseteq V$. Với $x_j \in B(x, r)$ và $t > 0$ nhỏ, ta có $|f(x_j + tv) - f(x_j)| \le L t |v|$, nên $|\nabla f(x_j)| \le L$. Cho $g$ là giới hạn của một dãy con của $\nabla f(x_j)$. Với mỗi $y \in U$,
$$ f(y) \ge f(x_j) + \langle \nabla f(x_j), y - x_j \rangle , $$
và $f$ liên tục, nên khi qua giới hạn, $f(y) \ge f(x) + \langle g, y - x \rangle$. Vậy $g$ là một dưới gradient tại $x$, và $g = \nabla f(x)$. Mỗi dãy con của dãy bị chặn $\nabla f(x_j)$ có một dãy con của nó với giới hạn $\nabla f(x)$. Vậy $\nabla f(x_j) \to \nabla f(x)$.
:::

::: solution exr:cbod-square-summand
Nếu $M = Q + K$, thì $F(M, e_1) = F(Q, e_1) + F(K, e_1)$ theo @cor:cbod-face-sum. Tập thứ nhất là đoạn thẳng $\{1\} \times [0, 1]$, nên $F(M, e_1)$ là một đoạn thẳng có độ dài ít nhất $1$. Điều tương tự đúng với $-e_1$ và $\pm e_2$.

Ngược lại, cho bốn mặt là các đoạn thẳng có độ dài ít nhất $1$. Ta bỏ đoạn thẳng $[0, e_1]$ trước. Cho $x_2$ chạy trên khoảng $[\alpha, \beta]$ gồm các tọa độ thứ hai của các điểm của $M$, và gọi $\ell(x_2)$ là độ dài của dây cung $M \cap \{y : y_2 = x_2\}$. Hàm $\ell$ lõm, vì $M$ lồi, và $\ell(\alpha)$ và $\ell(\beta)$ là các độ dài của $F(M, -e_2)$ và $F(M, e_2)$. Vậy $\ell \ge 1$ trên $[\alpha, \beta]$.

Đặt $K_1 = M \cap (M - e_1)$, tập các điểm $x$ với $x \in M$ và $x + e_1 \in M$. Đây là một vật thể lồi. Vì $M$ lồi, $K_1 + [0, e_1] \subseteq M$. Ngược lại, cho $y \in M$ nằm trên dây cung từ $(p, y_2)$ đến $(q, y_2)$, với $q - p \ge 1$. Đặt $s = (y_1 - p)/(q - p)$, $x = (p + s(q - p - 1), y_2)$ và $t = s$. Khi đó $x$ và $x + e_1$ nằm trên dây cung, và $y = x + t e_1$. Vậy $M = K_1 + [0, e_1]$.

Theo @cor:cbod-face-sum, $F(M, \pm e_1) = F(K_1, \pm e_1) + F([0, e_1], \pm e_1)$, và tập cuối cùng là một điểm. Vậy các mặt $F(K_1, \pm e_1)$ là ảnh tịnh tiến của $F(M, \pm e_1)$, và chúng là các đoạn thẳng có độ dài ít nhất $1$. Cùng lập luận đó, với hai tọa độ đổi chỗ cho nhau, cho $K_1 = K + [0, e_2]$ với một vật thể lồi $K$. Khi đó $M = K + [0, e_2] + [0, e_1] = K + Q$.
:::

::: solution exr:cbod-farthest
Điểm $x$ cách $c_t$ một khoảng $t$, nên một điểm xa nhất $y_t$ thỏa $|y_t - c_t|^2 \ge t^2$. Điểm này tồn tại, vì $K$ compact. Ngoài ra
$$ |y - c_t|^2 = |y - x + tu|^2 = |y - x|^2 + 2t \langle y - x, u \rangle + t^2 . $$
Vậy $2t \langle y_t - x, u \rangle \ge -|y_t - x|^2 \ge -D^2$, và $\langle y_t, u \rangle \ge \langle x, u \rangle - D^2/(2t) = h_K(u) - D^2/(2t)$.

Cho $y$ là giới hạn của một dãy con của $y_t$ khi $t \to \infty$. Khi đó $y \in K$ và $\langle y, u \rangle \ge h_K(u)$, nên $y \in F(K, u) = \{x\}$. Mỗi dãy con có một dãy con của nó với giới hạn $x$, nên $y_t \to x$.

Gọi $A \subseteq K$ là tập gồm những điểm của $K$ mà mỗi điểm là điểm xa nhất của $K$ tính từ một điểm nào đó của $\mathbb{R}^n$. Mỗi điểm lộ là một giới hạn của các điểm của $A$, nên $\operatorname{exp} K \subseteq \overline{A}$. Theo @thm:cbod-straszewicz, $K = \operatorname{conv}(\overline{\operatorname{exp} K}) \subseteq \operatorname{conv} \overline{A} \subseteq K$. Vậy $K = \operatorname{conv} \overline{A}$.
:::

::: solution exr:cbod-reuleaux-polygons
Cho $v_j = R \, u(2\pi j/N)$ với các chỉ số theo modulo $N$. Khi đó $|v_i - v_j| = 2R \sin(\pi d/N)$, với $d \in \{0, \dots, N\}$ là $|i - j|$ theo modulo $N$. Giá trị lớn nhất của $\sin(\pi d/N)$ đạt tại $d = m$ và $d = m + 1$. Vậy $|v_0 - v_m| = 1$ cho $R = 1/(2\sin(m\pi/N))$, và đa giác có đường kính $1$. Đỉnh đối diện với cạnh $[v_k, v_{k+1}]$ là $o_k = v_{k+m+1}$, và $|o_k - v_k| = |o_k - v_{k+1}| = 1$. Gọi $a_k$ là cung ngắn bán kính $1$ có tâm $o_k$ từ $v_k$ đến $v_{k+1}$. Đặt
$$ K = \bigcap_{j} B(v_j, 1) . $$

1. Các cung nằm trong $K$. Mỗi đỉnh cách mỗi $v_j$ không quá $1$. Theo @lem:cbod-short-arc với $x = v_j$ và $w = 1$, mỗi cung nằm trong $B(v_j, 1)$.
2. Các bề rộng. Cho $y \in a_k$ và $u = y - o_k$. Vì $K \subseteq B(o_k, 1)$ và $y \in K$, ta được $h_K(u) = \langle o_k, u \rangle + 1$. Với $x \in K$, bất đẳng thức $|x - v_k|^2 \le 1 = |o_k - v_k|^2$ cho $\langle x - o_k, o_k - v_k \rangle \le -|x - o_k|^2/2$, và điều tương tự đúng với $v_{k+1}$. Vectơ $-u = o_k - y$ là một tổ hợp $\lambda(o_k - v_k) + \mu(o_k - v_{k+1})$ với $\lambda, \mu \ge 0$ và $\lambda + \mu > 0$, vì $y$ nằm trên cung ngắn. Vậy $\langle x - o_k, -u \rangle \le 0$, và $o_k \in K$ cho $h_K(-u) = -\langle o_k, u \rangle$. Do đó $w_K(u) = 1$.
3. Mọi hướng. Dây cung từ điểm $R u(\alpha)$ đến $R u(\beta)$ có hướng của $u((\alpha + \beta)/2 - \pi/2)$ nếu $\sin((\beta - \alpha)/2) < 0$. Vậy các vectơ $v_k - o_k$ và $v_{k+1} - o_k$ có các hướng $\pi(2k + m + 1)/N - \pi/2$ và $\pi(2k + m + 2)/N - \pi/2$. Các hướng $u$ của bước 2 lấp đầy cung $I_k$ của đường tròn giữa hai hướng này. Các số $2k + m + 1$, $k = 0, \dots, N - 1$, là $N$ số có cùng tính chẵn lẻ theo modulo $2N$. Các cung $-I_k$ cộng thêm $N$ vào các số này, và $N$ lẻ. Vậy các cung $\pm I_k$ phủ đường tròn, và $K$ có bề rộng không đổi $1$.
4. Các cung bao quanh $K$. Mỗi điểm của $a_k$ có dạng $o_k + u$, và $h_K(u)$ đạt tại đó, nên điểm này nằm trên $\partial K$. Ngược lại, mỗi điểm biên nằm trong một mặt $F(K, u)$ theo @thm:cvxh-support. Nếu $u \in I_k$, thì $F(K, u) = \{o_k + u\} \subseteq a_k$, vì $K \subseteq B(o_k, 1)$. Nếu $-u \in I_k$ và $x \in F(K, u)$, thì bước 2 cho $0 = \langle x - o_k, u \rangle \le -(\lambda + \mu)|x - o_k|^2/2$, nên $F(K, u) = \{o_k\}$, một đỉnh.
5. Diện tích. $K$ là hợp của đa giác và $N$ chỏm, mỗi chỏm nằm giữa một cạnh $[v_k, v_{k+1}]$ và cung $a_k$. Đa giác gồm $N$ tam giác có góc $2\pi/N$ tại $0$, với diện tích $\frac{N}{2} R^2 \sin(2\pi/N)$. Cạnh $[v_k, v_{k+1}]$ có góc ở tâm $2\pi/N$, nên nó chắn góc $\pi/N$ tại $o_k$. Một chỏm là một hình quạt bán kính $1$ và góc $\pi/N$ bỏ đi một tam giác, với diện tích $\frac12(\pi/N - \sin(\pi/N))$. Điều này cho $A_N$.

Các giá trị là $A_3 = 0.704771$, $A_5 = 0.758497$, $A_7 = 0.771944$ và $A_9 = 0.777325$. Giá trị $A_3$ là @eq:cbod-reuleaux-area. Khi $N \to \infty$, $m\pi/N = \pi/2 - \pi/(2N)$ cho $R = 1/(2\cos(\pi/(2N))) \to 1/2$. Diện tích đa giác tiến tới $\pi R^2 \to \pi/4$, và $\frac{N}{2}(\pi/N - \sin(\pi/N)) \le \frac{N}{2} \cdot \frac{(\pi/N)^3}{6} \to 0$. Vậy $A_N \to \pi/4 \approx 0.785398$, là diện tích của hình tròn đường kính $1$.
:::

::: solution exr:cbod-shapley-folkman
Cho $x = y_1 + \dots + y_m$ với $y_i \in \operatorname{conv} A_i$. Theo @prop:cvxh-combinations, với mỗi $i$ ta có $y_i = \sum_j \lambda_{ij} a_{ij}$ với hữu hạn điểm $a_{ij} \in A_i$ và các trọng số $\lambda_{ij} > 0$ có tổng bằng $1$. Trong $\mathbb{R}^{n + m}$, đặt $z_{ij} = (a_{ij}, e_i)$, với $e_i$ là vectơ đơn vị thứ $i$ của $\mathbb{R}^m$. Khi đó
$$ (x, 1, \dots, 1) = \sum_{i, j} \lambda_{ij} z_{ij} $$
nằm trong nón sinh bởi các vectơ $z_{ij}$. Theo @cor:cvxh-caratheodory-cone, vectơ này bằng $\sum_{i, j} \mu_{ij} z_{ij}$ với $\mu_{ij} \ge 0$, và nhiều nhất $n + m$ số $\mu_{ij}$ khác $0$.

Các tọa độ cuối, gồm $m$ tọa độ, cho $\sum_j \mu_{ij} = 1$ với mỗi $i$. Đặt $x_i = \sum_j \mu_{ij} a_{ij} \in \operatorname{conv} A_i$. Các tọa độ đầu, gồm $n$ tọa độ, cho $x_1 + \dots + x_m = x$. Với mỗi $i$ có ít nhất một $j$ sao cho $\mu_{ij} > 0$. Vậy nhiều nhất $n$ chỉ số $i$ có từ hai số $\mu_{ij} \ne 0$ trở lên. Với mỗi chỉ số còn lại, một số $\mu_{ij}$ bằng $1$ và $x_i = a_{ij} \in A_i$. Chứng minh không dùng kết quả nào của @sec:cbod-width.

Cho $m = n$, $A_i = \{0, e_i\} \subseteq \mathbb{R}^n$ và $x = \frac12 (e_1 + \dots + e_n)$. Khi đó $x$ nằm trong $\operatorname{conv} A_1 + \dots + \operatorname{conv} A_n$. Mỗi tổng $x = x_1 + \dots + x_n$ với $x_i \in [0, e_i]$ có $x_i = t_i e_i$, nên $t_i = 1/2$ và $x_i \notin A_i$ với cả $n$ chỉ số. Vậy $n - 1$ chỉ số ngoại lệ là không đủ.
:::

::: solution exr:cbod-perimeter-width
Vì $h_K(\theta + \pi) = h_K(-u(\theta))$, @eq:cbod-perimeter cho
$$ \operatorname{per}(K) = \int_0^{\pi} \big( h_K(\theta) + h_K(\theta + \pi) \big) \, d\theta = \int_0^\pi w_K(u(\theta)) \, d\theta \ge \pi \min_u w_K(u) . $$
Hàm $w_K - \min w_K$ liên tục và không âm, nên dấu bằng chỉ xảy ra khi hàm này bằng $0$ trên $[0, \pi]$, và khi đó nó cũng triệt tiêu trên toàn đường tròn, vì $w_K(-u) = w_K(u)$. Vậy dấu bằng xảy ra khi và chỉ khi vật thể có bề rộng không đổi.

Cho một hình tròn bán kính $r$ và hình elip $x_1^2/a^2 + x_2^2/b^2 \le 1$ có cùng chu vi $2\pi r$ và cùng bề rộng nhỏ nhất $2r$. Khi đó dấu bằng xảy ra với hình elip, nên nó có bề rộng không đổi. Theo @exr:cbod-ellipse-width, điều này cho $a = b$, và bề rộng nhỏ nhất cho $a = r$. Vậy hình elip là hình tròn $B(0, r)$, một ảnh tịnh tiến của hình tròn đã cho.
:::

::: solution exr:cbod-blaschke-lebesgue
Bài tập này là định lý Blaschke-Lebesgue. Đây là một phác thảo, không phải một chứng minh trọn vẹn. Các sự kiện ở bước 4 và bước 5 được lấy từ bài báo [@harrell2002], và bài báo đó chứng minh chúng.

1. Bán kính cong. Cho $K$ có bề rộng không đổi $1$, với $h = h_K(\theta)$. Tại những nơi $h$ có đạo hàm cấp hai, đặt $\rho = h + h''$. Từ $h(\theta) + h(\theta + \pi) = 1$ ta được $\rho(\theta) + \rho(\theta + \pi) = 1$, và tính lồi cho $\rho \ge 0$. Vậy $0 \le \rho \le 1$. Bài báo làm việc với $\rho$ xem như một hàm trong $L^2$ của đường tròn, nên nó không cần vật thể trơn.
2. Công thức diện tích. Công thức $\operatorname{vol}(K) = \frac12 \int_0^{2\pi} (h^2 - h'^2) \, d\theta$ của @exr:cbod-area-h đúng với mỗi vật thể phẳng $K$, với $h'$ xác định hầu khắp nơi. Theo @thm:cbod-smooth-approximation, có các vật thể $K_j \to K$ thuộc lớp $C^\infty_+$, và các hàm tựa $h_j$ của chúng thỏa công thức này. Khi đó $h_j \to h$ đều, và $\operatorname{vol}(K_j) \to \operatorname{vol}(K)$ theo @prop:cbod-volume. Theo @cor:cbod-gradient, với hầu hết $\theta$, tập $F(K, u(\theta))$ chỉ gồm một điểm $x(\theta)$, và $h'(\theta) = \langle x(\theta), u^\perp(\theta) \rangle$. Gọi $x_j(\theta)$ là điểm của $F(K_j, u(\theta))$. Các điểm này nằm trong một hình cầu. Giới hạn $y$ của một dãy con nằm trong $K$, và $\langle y, u(\theta) \rangle = \lim_j h_j(\theta) = h(\theta)$, nên $y = x(\theta)$. Vậy $x_j(\theta) \to x(\theta)$ và $h_j'(\theta) \to h'(\theta)$. Mọi hàm này có chung một cận, nên @thm:mct-dominated cho công thức với $K$.
3. Diện tích là hàm lõm. Tịnh tiến $K$ để $\int_0^{2\pi} h \cos\theta \, d\theta = \int_0^{2\pi} h \sin\theta \, d\theta = 0$. Viết $h = \frac12 + q$. Khi đó $q(\theta + \pi) = -q(\theta)$, nên chuỗi Fourier của $q$ chỉ có các tần số lẻ $k$, và phép tịnh tiến bỏ đi $k = 1$. Theo bước 2, $\operatorname{vol}(K) = \frac{\pi}{4} + \frac12 \int_0^{2\pi} (q^2 - q'^2) \, d\theta$. Mỗi tần số $k \ge 3$ đóng góp một bội âm của $k^2 - 1$ nhân với bình phương của hệ số của nó. Vậy diện tích là một hàm bậc hai lõm của $q$, và hình tròn, với $q = 0$, có diện tích lớn nhất $\pi/4$.
4. Một hình đạt giá trị nhỏ nhất là điểm cực biên. Một vật thể có diện tích nhỏ nhất tồn tại theo @ex:cbod-least-constant-width. Một hàm lõm liên tục trên một tập lồi compact đạt giá trị nhỏ nhất tại một điểm cực biên nào đó, và điều này gợi ý dạng của $\rho$. Một biến phân thứ nhất của $\rho$ cho thấy nhiều hơn: tại một hình đạt giá trị nhỏ nhất, $\rho = 0$ hầu khắp nơi ở chỗ $q > 0$, và $\rho = 1$ hầu khắp nơi ở chỗ $q < 0$.
5. Hình dạng. Trên một khoảng có $\rho = 0$, phương trình $q'' + q = -\frac12$ được thỏa. Với giá trị lớn nhất $M > 0$ của $q$ tại $\theta = 0$, điều này cho $q = (M + \frac12) \cos\theta - \frac12$ cho đến khi $q = 0$. Tại đó $q$ đổi dấu, và trên khoảng tiếp theo, phương trình $q'' + q = \frac12$ được thỏa. Các mảnh lặp lại, và chu kỳ cùng với quy tắc $q(\theta + \pi) = -q(\theta)$ chỉ để lại các đa giác Reuleaux đều có số cạnh lẻ.
6. So sánh. Cho $N$ lẻ và $\alpha = \pi/(2N)$. Trong @exr:cbod-reuleaux-polygons ta có $R = 1/(2\cos\alpha)$, nên $R^2 \sin 4\alpha = \sin 4\alpha / (4\cos^2\alpha) = \tan\alpha \cos 2\alpha$. Với $\sin 2\alpha - \tan\alpha \cos 2\alpha = \tan\alpha$, diện tích là $A_N = \frac{N}{2}(2\alpha - \tan\alpha) = \frac{\pi}{2} - \frac{\pi}{4} \cdot \frac{\tan\alpha}{\alpha}$. Hàm $(\tan\alpha)/\alpha$ tăng trên $(0, \pi/2)$, nên $A_N$ tăng theo $N$, và tam giác có diện tích nhỏ nhất.

Bài báo cũng chứng minh tính duy nhất: sai khác một phép quay và một phép tịnh tiến, tam giác Reuleaux là vật thể duy nhất có bề rộng không đổi $1$ với diện tích $(\pi - \sqrt{3})/2$.
:::

## Tự kiểm tra

::: answer chk:cbod-opening

1. Ba cung có bán kính $1$ và góc $\pi/3$, nên chu vi là $3 \cdot \pi/3 = \pi$. Hình tròn đường kính $1$ cũng có chu vi $\pi$.
2. Với một vectơ đơn vị $u$, $h_{B(0, 1/2)}(u) = 1/2$ và $h_{B(c, 1/2)}(u) = \langle c, u \rangle + 1/2$.
3. Bề rộng là $1$ theo hướng của một cạnh và $\sqrt{2}$ theo hướng của một đường chéo.
:::

::: answer chk:cbod-functions

1. Trên $[-2, 2]$ ta có $|f'(x)| = 4|x|^3 \le 32$, nên $32$ là một hằng số Lipschitz. Trên $\mathbb{R}$, thương $(f(x) - f(0))/x = x^3$ không bị chặn, nên $f$ không Lipschitz trên đó.
2. Ở gần $x = (0, 1)$ ta có $f(x + tv) = |t v_1| + 1 + t v_2$ với $t > 0$ nhỏ, nên $f'(x; v) = |v_1| + v_2$. Các dưới gradient là các vectơ $a$ với $\langle a, v \rangle \le |v_1| + v_2$ với mọi $v$. Điều này đúng khi và chỉ khi $a = (a_1, 1)$ với $|a_1| \le 1$.
3. Hàm không có đạo hàm trên hai trục $\{x_1 = 0\}$ và $\{x_2 = 0\}$. Một đường thẳng trong $\mathbb{R}^2$ có độ đo $0$, nên hợp của chúng là một tập có độ đo không.
4. Hàm này thuần nhất dương, nhưng $p(e_2) + p(-e_2) = -2 < 0 = p(0)$. Vậy $p(v + w) \le p(v) + p(w)$ không đúng với $v = e_2$ và $w = -e_2$.
:::

::: answer chk:cbod-support

1. $h_C(u) = |u_1| + |u_2| = 3/5 + 4/5 = 7/5$.
2. Đó là hình chữ nhật $[-1, 1] \times [-2, 2]$, tổng của các đoạn thẳng $[-1, 1] \times \{0\}$ và $\{0\} \times [-2, 2]$.
3. Theo hướng $e_1$, bề rộng là $h(e_1) + h(-e_1) = 1 + 1 = 2$. Theo hướng $e_2$, bề rộng là $h(e_2) + h(-e_2) = 1 + 0 = 1$.
:::

::: answer chk:cbod-metric

1. Trên $S^0 = \{1, -1\}$, các hàm tựa là $h_{[0, 1]}(1) = 1$, $h_{[0, 1]}(-1) = 0$, $h_{[0, 2]}(1) = 2$ và $h_{[0, 2]}(-1) = 0$. Vậy khoảng cách là $1$.
2. $h_{K + M} - h_{L + M} = h_K - h_L$ theo @prop:cbod-support-rules, và @eq:cbod-metric cho khẳng định.
3. Có. $h_K(u) = |u_1|$ và $h_{L_t}(u) = |u_1 + t u_2|$, nên giá trị tuyệt đối của hiệu không lớn hơn $|t| |u_2| \le |t|$, và nó bằng $|t|$ tại $u = e_2$.
:::

::: answer chk:cbod-selection

1. Không. Các khoảng có $d_H([0, j], [0, k]) = |j - k| \ge 1$ với $j \ne k$, nên không có dãy con nào là dãy Cauchy. Các khoảng không nằm trong một hình cầu, nên không áp dụng được @thm:cbod-blaschke.
2. Mỗi $h_j$ là hàm dưới tuyến tính, và hai điều kiện của @def:cbod-sublinear còn đúng khi qua giới hạn từng điểm. Vậy $h$ là hàm dưới tuyến tính, và theo @thm:cbod-support, nó là một hàm tựa.
3. Tam giác giới hạn $T$ chứa $K$, và $K$ chứa hình tròn $B(z, \rho)$. Vậy diện tích của $T$ ít nhất là $\pi\rho^2 > 0$.
:::

::: answer chk:cbod-approximation

1. Ta cần $1 - \cos(\pi/m) < 0.01$, tức là $\pi/m < \arccos(0.99) \approx 0.141539$, hay $m > 22.196$. Vậy $m \ge 23$. Giá trị với $m = 22$ là $0.010179$, và với $m = 23$ là $0.009314$.
2. Với $K = B$ ta được $Th(x) = \int |x + |x| z| \, \varphi(|z|) \, dz = c|x|$, với $c = \int |e + z| \, \varphi(|z|) \, dz > 0$. Số $c$ như nhau với mọi vectơ đơn vị $e$, vì $\varphi(|z|)$ không thay đổi qua các phép quay. Hàm $c|x|$ không có đạo hàm tại $0$. Tổng quát, một hàm thuần nhất dương có đạo hàm tại $0$ là hàm tuyến tính, nên chỉ có hàm tựa của một điểm là trơn tại $0$.
3. Hàm tựa của đoạn thẳng là $h(x) = |x_1|$. Hàm này không có đạo hàm tại các điểm $(0, x_2)$, nên nó không thuộc lớp $C^\infty$ trên $\mathbb{R}^2 \setminus \{0\}$.
:::

::: answer chk:cbod-faces

1. $F(C, (1, 0))$ là cạnh $\{1\} \times [-1, 1]$, và $F(C, (1, 1))$ là đỉnh $(1, 1)$.
2. Có. Với $u = (1, -1)$, mỗi $y \in D^+$ thỏa $y_1 - y_2 \le 1$, vì $y_1 \le 1$ và $y_2 \ge 0$. Dấu bằng đòi hỏi $y_1 = 1$ và $y_2 = 0$. Vậy $F(D^+, u) = \{(1, 0)\}$.
3. $\nabla h_B(u) = u/|u|$, và $F(B, u) = \{u/|u|\}$, đúng như @cor:cbod-gradient nói.
:::

::: answer chk:cbod-width

1. Theo @cor:cbod-barbier, chu vi là $2\pi$. Vật thể $K - K$ là $2B$, hình tròn bán kính $2$ tâm $0$.
2. Không. Điểm $(1/2, -1/10)$ cách $(0, 0)$ và $(1, 0)$ một khoảng $\sqrt{0.26}$, và cách $(0, 1)$ và $(1, 1)$ một khoảng $\sqrt{1.46}$. Các khoảng cách này nhỏ hơn $\sqrt{2}$, nên hình vuông cùng với điểm này có đường kính $\sqrt{2}$.
3. $h_K(\theta) = \max(\cos\theta, 0) + \max(\sin\theta, 0)$, và tích phân của mỗi số hạng trên $[0, 2\pi]$ bằng $2$. Vậy tích phân bằng $4$, là chu vi của hình vuông, đúng như @eq:cbod-perimeter nói.
:::
