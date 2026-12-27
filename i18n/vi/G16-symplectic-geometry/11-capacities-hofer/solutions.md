---
title: "Lời giải"
source: content/G16-symplectic-geometry/11-capacities-hofer/solutions.md
source_hash: "3ca73039"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hofr-opening
1. Đạo hàm của $z \mapsto \lambda z$ là $\lambda$ nhân với ánh xạ đồng nhất của $\mathbb{R}^{2n}$, và định thức của nó là $\lambda^{2n}$. Đĩa trong mặt phẳng của $z_1$ biến thành một đĩa có bán kính được nhân với $\lambda$, nên diện tích của nó được nhân với $\lambda^2$.
2. Ánh xạ $z \mapsto (\sqrt{a_1/\pi}\,z_1, \sqrt{a_2/\pi}\,z_2)$ đưa $B^4(1)$ lên $E(a_1, a_2)$, với định thức $a_1a_2/\pi^2$. Vậy $\operatorname{vol} E(a_1, a_2) = \frac12 a_1a_2$. Cả hai ellipsoid cho $\frac12 \cdot 24\pi^2 = 12\pi^2$.
3. Phép trượt là $\varphi_k(q, p) = (q + \frac1k\sin kp, p)$, với đạo hàm @eq:hofr-shear-derivative. Khoảng cách là $\frac1k|\sin kp| \le \frac1k$, với đẳng thức tại nơi $\sin kp = \pm1$. Đạo hàm là ánh xạ đồng nhất tại nơi $\cos kp = 0$, và đó cũng chính là các điểm ấy.
:::

::: answer chk:hofr-capacities
1. Theo @prop:hofr-ellipsoid mọi dung lượng cho $\min(3, 5, 2) = 2$. Vậy $w_G = c_Z = 2$.
2. Điểm $0$ nằm trong $B^{2n}(r)$ với mỗi $r > 0$, nên $c(\{0\}) \le \pi r^2$ với mỗi $r$.
3. Tập này là $\{ \pi|z_1|^2/3 + \pi|z_2|^2/12 < 1 \} = E(3, 12)$. Vậy dung lượng của nó là $3$.
:::

::: answer chk:hofr-hofer-zehnder
1. Ở gần đường tròn, $X_H = g'(\pi|z|^2)X_{\pi|z|^2} = -\frac12X_{\pi|z|^2}$. Dòng của $\pi|z|^2$ là $e^{-2\pi it}z$, nên dòng của $H$ là $e^{\pi it}z$. Chu kỳ nhỏ nhất là $2$.
2. Theo @thm:hofr-hz, $c_{HZ}(B^2(1)) = \pi$ và $c_{HZ}(B^2(2)) = 4\pi$. Vì $B^2(1) \subseteq B^2(2)$, tính đơn điệu cho $\pi \le 4\pi$, còn bất đẳng thức ngược lại thì sai.
3. Điều kiện 3 không đúng. Giá trị $0$ không được nhận, nên $H$ không bằng $0$ trên tập mở nào. Các điều kiện 1, 2 và 4 đúng, vì $X_H = 0$.
:::

::: answer chk:hofr-orbits
1. $X_F = X_{\pi|z|^2}$, và dòng là $e^{-2\pi it}z$. Mỗi mức $t > -1$ là mặt cầu $\pi|z|^2 = 1 + t$. Mọi quỹ đạo của nó đều đóng, với chu kỳ nhỏ nhất $1$. Mức $t = -1$ là điểm $0$, một điểm tới hạn.
2. Ở bước nói rằng mọi mức đều khác rỗng. Ảnh $F(U)$ vừa mở vừa đóng trong $(-e, e)$, và $0 \in F(U)$ cho thấy nó khác rỗng. Vậy $F(U) = (-e, e)$, và $H = m$ trên một tập mở khác rỗng.
3. $i_Z\omega_0 = \frac12\sum_j (q_j\,dp_j - p_j\,dq_j)$, nên $L_Z\omega_0 = d\,i_Z\omega_0 = \omega_0$. Mặt phẳng tiếp xúc $z + T_zS$ không đi qua $0$, nên $-z \notin T_zS$. Do đó $Z(z) = \frac12z$ hoành với $S$.
:::

::: answer chk:hofr-rigidity
1. $A^*\omega_0 = 2 \cdot \frac12\,dq_1 \wedge dp_1 + dq_2 \wedge dp_2 = \omega_0$. Vậy $A$ là symplectic, và $w_L(A(B^4(1))) = w_L(B^4(1)) = \pi$.
2. Tại một điểm $(x, y)$ với $x, y \in M_-$ dạng $\omega \oplus \omega$ kéo lùi thành $-\omega_x - \omega_y$, tức là dạng này với dấu trừ. Vậy không có mâu thuẫn.
3. Không. Sự hội tụ đều của các ánh xạ tuyến tính trên hình cầu đơn vị là sự hội tụ của các ma trận. Điều kiện $A_k^TJA_k = J$ chuyển qua giới hạn $A$, nên $(\det A)^2 = 1$.
:::

::: answer chk:hofr-norm
1. $dH_t = dF$ trên $M$, nên $X_{H_t} = X_F$, và hai dòng trùng nhau. Ngoài ra $\operatorname{osc} H_t = \operatorname{osc} F$ với mỗi $t$.
2. Với $k \ge 1$ dùng quy tắc tích $k - 1$ lần. Với $k < 0$ dùng $\varphi^k = (\varphi^{-1})^{|k|}$ và $\lVert \varphi^{-1} \rVert = \lVert \varphi \rVert$. Với $k = 0$ dùng $\lVert \mathrm{id} \rVert = 0$.
3. $\widehat F = -1$ ở ngoài một tập compact, nên nó không triệt tiêu ở ngoài một tập compact. Nhưng @sec:hflw-time đòi hỏi một hàm Hamilton phải có tính chất này.
:::

::: answer chk:hofr-energy
1. Cho $\delta_\lambda(z) = \lambda z$. Khi đó $\delta_\lambda^*\omega_0 = \lambda^2\omega_0$, và lập luận của @eq:hflw-transport cho thấy $\delta_\lambda\varphi_H^t\delta_\lambda^{-1}$ là dòng của $\lambda^2H_t \circ \delta_\lambda^{-1}$. Nếu $\varphi_H$ dời $A$ khỏi chính nó, thì ánh xạ này dời $\lambda A$ khỏi chính nó. Vậy $e(\lambda A) \le \lambda^2e(A)$, và $\lambda^{-1}$ cho bất đẳng thức ngược lại. Do đó $e(\lambda A) = \lambda^2e(A)$.
2. Các điểm có $p_1 = 0$. Chúng di chuyển một đoạn $f'(0) = 2r_1 = 2 + 2\eta$.
3. Khi đó $t' - t$ nằm trong $(-2\ell, 2\ell)$. Một bội của $\ell$ trong khoảng này là $-\ell$, $0$ hoặc $\ell$.
:::

::: answer chk:hofr-staircase
1. $N(1, 4) = (0, 1, 2, 3, 4, 4, 5, \dots)$. Với $4 \le a \le 5$ danh sách $N(1, a)$ bắt đầu bằng $0, 1, 2, 3, 4, a$. Vậy $N_5(1, a)/N_5(1, 1) = a/2$.
2. $\tau^2 = \tau + 1$, nên $\tau^4 = 3\tau + 2$ và $\frac13(\tau^4 + 1) = \tau + 1 = \tau^2$. Thương $g_{n+1}/g_n$ tiến đến nghiệm lớn hơn $\tau^2$ của $x^2 - 3x + 1$. Vậy $a_\infty = \tau^4$.
3. Có, cả hai phía cho $2$. Không: hệ số góc là $1$ ở bên trái và $0$ ở bên phải.
:::

::: answer chk:hofr-viterbo
1. $w_G(\overline{B^{2n}(r)}) \ge \pi r^2$, và cận theo thể tích cho $\le$. Vậy $w_G^n = (\pi r^2)^n = n!\operatorname{vol}$.
2. $c_{EHZ}(\overline{P(1, 1)}) = 1$ theo @prop:hofr-ellipsoid, và thể tích là $1 \cdot 1$. Thương là $\frac12$, nên nó tuân theo giả thuyết.
3. $h_T(1, 0) = \max_k \cos(-\frac{\pi}{2} + \frac{2\pi k}{5}) = \cos\frac{\pi}{10} = 0.95106$, tại đỉnh $w_1$.
:::

## Bài tập

::: solution exr:hofr-square
Một phép quay của mặt phẳng là symplectic, nên ta có thể giả sử các cạnh của $Q$ song song với các trục. Khi đó $Q$ là miền nằm giữa hai hàm hằng trên một khoảng. Theo @lem:hofr-graph-region có một vi phôi symplectic $\beta$ từ $Q$ lên đĩa $D$ có diện tích $3$. Khi đó $\beta \times \mathrm{id}$ đưa $Q \times \mathbb{R}^{2n-2}$ lên $Z(R)$ với $\pi R^2 = 3$, và ánh xạ ngược của nó đưa trở lại. Vậy $c(Q \times \mathbb{R}^{2n-2}) = c(Z(R)) = 3$ với mỗi dung lượng.
:::

::: solution exr:hofr-bounded
Nếu $A \subseteq B^{2n}(R)$, thì $c(A) \le c(B^{2n}(R)) = \pi R^2$. Hình trụ $Z(1)$ mở và không bị chặn, và $c(Z(1)) = \pi$.
:::

::: solution exr:hofr-volume-root
Cho $f(A) = (n!\operatorname{vol}(A))^{1/n}$. Một phép nhúng symplectic $\varphi$ có $\det d\varphi = 1$ và đơn ánh, nên $\operatorname{vol}\varphi(A) = \operatorname{vol}(A)$. Do đó $A \subseteq \varphi^{-1}(B)$ cho $f(A) \le f(B)$. Vì $\operatorname{vol}(\lambda A) = \lambda^{2n}\operatorname{vol}(A)$, ta có $f(\lambda A) = \lambda^2f(A)$. Hình cầu cho $f(B^{2n}(1)) = (n!\,\pi^n/n!)^{1/n} = \pi$. Nhưng $Z(1)$ có thể tích vô hạn với $n \ge 2$, nên $f(Z(1)) = \infty \ne \pi$.
:::

::: solution exr:hofr-ech-five
$N(1, 5) = (0, 1, 2, 3, 4, 5, 5, \dots)$, nên $N_5(1, 5) = 5$, trong khi $N_5(1, 1) = 2$. Theo @eq:hofr-ech, $s(5) \ge \frac52 > 2.3$. Một phép nhúng vào $E(2.3, 2.3)$ sẽ cho $s(5) \le 2.3$.
:::

::: solution exr:hofr-symp-invariance
Một ánh xạ $\varphi$ dời $\psi(A)$ khỏi chính nó khi và chỉ khi $\psi^{-1}\varphi\psi$ dời $A$ khỏi chính nó. Theo @thm:hflw-ham-group ánh xạ $\psi^{-1}\varphi\psi$ nằm trong $\operatorname{Ham}(\mathbb{R}^{2n})$, và theo @prop:hofr-norm-rules nó có chuẩn $\lVert \varphi \rVert$. Vậy hai cận dưới đúng trong @eq:hofr-energy được lấy trên cùng các số.
:::

::: solution exr:hofr-twist
*Xấp xỉ.* Chọn các hàm trơn $\theta_k$ trên $[0, \infty)$ với $\theta_k(\rho) = \log\rho$ khi $\rho \ge \frac1k$ và $\theta_k$ là hằng ở gần $0$. Cho $\varphi_k(z) = z\,e^{i\theta_k(|z|)}$. Nó trơn, vì $\theta_k(|z|)$ là hằng ở gần $0$. Với $u = \frac12|z|^2$ và góc $\theta$, dạng là $du \wedge d\theta$, và $\varphi_k$ là $(u, \theta) \mapsto (u, \theta + \theta_k(\sqrt{2u}))$. Ánh xạ này giữ nguyên $du \wedge d\theta$, và ở gần $0$ nó là một phép quay. Vậy $\varphi_k$ là một vi phôi symplectic, với ánh xạ ngược $z\,e^{-i\theta_k(|z|)}$. Ngoài ra $\varphi_k = \varphi$ khi $|z| \ge \frac1k$, và $|\varphi_k(z) - \varphi(z)| \le 2|z| < \frac2k$ khi $|z| < \frac1k$.

*Phép đồng phôi.* $\varphi$ liên tục ở ngoài $0$, và $|\varphi(z)| = |z|$ cho tính liên tục tại $0$. Ánh xạ ngược $z\,e^{-i\log|z|}$ liên tục vì cùng lý do đó.

*Không khả vi.* Nếu $d\varphi_0 = A$, thì $\varphi(\rho)/\rho \to A(1)$ khi số thực $\rho \to 0^+$. Nhưng $\varphi(\rho)/\rho = e^{i\log\rho}$ quay quanh đường tròn vô hạn lần và không có giới hạn.
:::

::: solution exr:hofr-slab
Cho $L > 0$. Hình chữ nhật $R_L = (-1, 1) \times (-L, L)$ trong mặt phẳng của $(q_1, p_1)$ có diện tích $4L$. Theo @lem:hofr-graph-region có một vi phôi symplectic $\beta$ từ đĩa $D(r)$ với $\pi r^2 = 4L$ lên $R_L$. Ánh xạ $\beta \times \mathrm{id}$ được xác định trên $D(r) \times \mathbb{R}^{2n-2} \supseteq B^{2n}(r)$, và nó có ảnh nằm trong dải. Vậy $w_G \ge 4L$ với mỗi $L$.
:::

::: solution exr:hofr-commutator
Viết $\varphi\psi\varphi^{-1}\psi^{-1} = \varphi \cdot (\psi\varphi^{-1}\psi^{-1})$. Theo @prop:hofr-norm-rules thừa số thứ hai có chuẩn $\lVert \varphi^{-1} \rVert = \lVert \varphi \rVert$. Vậy quy tắc tích cho $2\lVert \varphi \rVert$. Tương tự, $(\varphi\psi\varphi^{-1}) \cdot \psi^{-1}$ cho $2\lVert \psi \rVert$.
:::

::: solution exr:hofr-polydisc-energy
Theo @eq:hofr-ellipsoid-chain, $B^{2n}(r) \subseteq P(a)$ với $\pi r^2 = \min_j a_j$. Vậy $w_G(P(a)) \ge \min_j a_j$, và @thm:hofr-energy-capacity cho cận dưới. Với cận trên, cho $a_1$ là số nhỏ nhất, sau một hoán vị các cặp và nhờ @exr:hofr-symp-invariance. Cho $\pi r^2 = a_1$, và cho $|z'| < R'$ trên $P(a)$. Lặp lại chứng minh của @prop:hofr-displace-ball với $\chi_4 = 1$ khi $|z'| \le R'$. Quỹ đạo của một điểm có $|q_1| < \sqrt{r^2 - p_1^2}$ vẫn là phép trượt đó, và nó rời khỏi $P(a)$. Vậy $e(P(a)) \le \pi(r + \eta)^2$ với mỗi $\eta > 0$.
:::

::: solution exr:hofr-thirteen
Các số hạng của $N(1, \frac{13}{2})$ nhỏ hơn $13$ là các số nguyên $0, \dots, 12$ và các số $6.5, 7.5, \dots, 12.5$. Đó là $13 + 7 = 20$ số hạng, từ $N_0$ đến $N_{19}$. Số hạng tiếp theo là $13$, nên $N_{20}(1, \frac{13}{2}) = 13$. Trong $N(1, 1)$ các giá trị $d \le 4$ chiếm $N_0$ đến $N_{14}$, và $d = 5$ chiếm $N_{15}$ đến $N_{20}$. Vậy $N_{20}(1, 1) = 5$, và @eq:hofr-ech cho $s(\frac{13}{2}) \ge \frac{13}{5}$. Vì $\frac{13}{2} = b_2$, @thm:hofr-staircase cho đẳng thức.
:::

::: solution exr:hofr-hz-surface-levels
$X_F = (8p, -2q)$, nên $q'' = 8p' = -16q$. Mọi quỹ đạo với $F = t > 0$ là một đường elip có chu kỳ $\frac{2\pi}{4} = \frac{\pi}{2}$. Điều này phù hợp với đạo hàm theo $t$ của diện tích được bao quanh $\frac{\pi t}{2}$. Với $F - 1$ và $e = \frac12$, tập $\{ \frac12 \le F \le \frac32 \}$ là một hình vành khuyên compact không có điểm tới hạn, và mức $F = 1$ khác rỗng. Hình vành khuyên mở bị chặn, nên dung lượng của nó hữu hạn theo @prop:hofr-hz-monotone và @thm:hofr-hz. Định lý cho một tập trù mật các mức có quỹ đạo đóng, và ở đây mọi mức đều có.
:::

::: solution exr:hofr-volume-limit
Cho $x \in \mathbb{R}^m$, và cho $B$ là một hình cầu có tâm $x$ và bán kính $\rho$. Công thức đổi biến cho $\operatorname{vol}\varphi_k(B) = \operatorname{vol} B$.

*$\operatorname{vol} B \le \operatorname{vol}\varphi(B)$.* Cho $\varepsilon > 0$, và cho $N_\varepsilon$ là $\varepsilon$-lân cận đóng của tập compact $\varphi(\overline B)$. Với $k$ lớn ta có $\varphi_k(B) \subseteq N_\varepsilon$, nên $\operatorname{vol} B \le \operatorname{vol} N_\varepsilon$. Khi $\varepsilon \to 0$ các tập $N_\varepsilon$ giảm dần đến $\varphi(\overline B)$. Ảnh của mặt cầu $\partial B$ có thể tích $0$, nên $\operatorname{vol}\varphi(\overline B) = \operatorname{vol}\varphi(B)$.

*$\operatorname{vol}\varphi(B) \le \operatorname{vol} B$.* Cho $0 < \delta < 1$, và cho $C = \varphi((1 - \delta)\overline B)$, với tâm của phép đổi tỉ lệ tại $x$. Cho $\eta > 0$ nhỏ hơn khoảng cách từ $C$ đến phần bù của $\varphi(B)$ và nhỏ hơn khoảng cách từ $\varphi(x)$ đến phần bù của $C$. Lấy $k$ với $|\varphi_k - \varphi| < \eta$ trên $\overline B$, và cho $V = \varphi_k(B)$. Như trong chứng minh của @lem:hofr-cover, bao đóng của $V$ nằm trong $V \cup \varphi_k(\partial B)$. Với $y \in \partial B$ điểm $\varphi(y)$ không nằm trong $\varphi(B)$, nên $\varphi_k(y) \notin C$. Vậy $C \cap V$ vừa mở vừa đóng trong tập liên thông $C$, và nó chứa $\varphi_k(x)$. Do đó $C \subseteq V$, và $\operatorname{vol}\varphi((1 - \delta)B) \le \operatorname{vol} B$. Cho $\delta \to 0$.

*Định thức.* Vậy $\int_B |\det d\varphi| = \operatorname{vol}\varphi(B) = \operatorname{vol} B$ với mỗi hình cầu $B$ có tâm $x$. Chia cho $\operatorname{vol} B$, và cho $\rho \to 0$. Tính liên tục của $\det d\varphi$ cho $|\det d\varphi(x)| = 1$. Định thức liên tục và không bao giờ bằng $0$, nên dấu của nó không đổi trên $\mathbb{R}^m$.
:::

::: solution exr:hofr-compute
Hàm `LowerBound` của @sec:hofr-staircase làm việc này, và phép thử `TestGrid` kiểm tra các kết quả. Trên lưới, cận dưới bằng $\sqrt a$ tại $a = 1$, $4$, $6.25$, $6.76$ và $9$. Nó nhỏ hơn $\sqrt a$ tại $151$ điểm, điểm đầu tiên là $7.12$ và điểm cuối cùng là $8.99$. Trên $[1, 7]$ nó phù hợp với phần 1 và phần 2 của @thm:hofr-staircase tại mỗi điểm của lưới. Trên $[7, 8]$ nó cho các giá trị lớn hơn $\sqrt a$, chẳng hạn $\frac{11}{4}$ tại $7.5$ với $k = 44$ và $\frac{17}{6}$ tại $8$ với $k = 27$. Từ $\frac{289}{36}$ trở lên định lý nói rằng $s(a) = \sqrt a$, và $K = 4000$ quá nhỏ để thấy điều đó, trừ tại $a = 9$.
:::

::: solution exr:hofr-lean
Phát biểu thứ nhất là hai lần áp dụng tính đơn điệu. Phát biểu thứ hai so sánh hai cận trên đúng theo từng số hạng.

```lean
example {X : Type*} (c : Set X → ENNReal) (hc : Monotone c) {B E Z : Set X}
    (hBE : B ⊆ E) (hEZ : E ⊆ Z) (hB : c B = ENNReal.ofReal Real.pi)
    (hZ : c Z = ENNReal.ofReal Real.pi) :
    c E = ENNReal.ofReal Real.pi :=
  le_antisymm ((hc hEZ).trans_eq hZ) (hB.symm.trans_le (hc hBE))

example {X : Type*} (S : Set (Set X)) (m : Set X → ENNReal) :
    Monotone (fun A : Set X => ⨆ B ∈ S, ⨆ (_ : B ⊆ A), m B) := by
  intro A A' h
  exact iSup₂_mono fun B _ => iSup_mono' fun hB => ⟨hB.trans h, le_rfl⟩
```
:::
