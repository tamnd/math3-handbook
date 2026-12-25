---
title: "Định lý Allard"
source: content/N20-geometric-measure-theory/10-varifolds-allard/07-vrfd-allard.md
source_hash: "924ba56c"
translator: agent
reviewed_by: ""
---

Hàm Lipschitz $f$ của mục trước gần như điều hòa. Một hàm điều hòa có một mặt phẳng tiếp xúc tại $0$, và ở gần $0$ nó rời khỏi mặt phẳng này với tốc độ bậc hai. Vậy varifold có độ dôi nhỏ hơn nhiều trong một hình cầu nhỏ, đối với một mặt phẳng hơi khác. Bước này có thể lặp lại, và đó là toàn bộ chứng minh. Sơ đồ này là sơ đồ cho tính chính quy từng phần của các hệ elliptic trong N11, Mục 12.7.

## Hàm này gần như điều hòa

::: lemma lem:vrfd-nearly-harmonic (Gần như điều hòa) {lean="none: Mathlib has no varifolds"}
Cho $V$, $E$, $D$ và $f$ như trong @lem:vrfd-lipschitz-approximation, với $r = 1$ và $L = 1$. Có một $C = C(n, m)$ sao cho với mỗi vectơ đơn vị $e \in T^\perp$ và mỗi $\zeta \in C_c^1(D)$, ta có
$$ \Big| \int_D \nabla (f \cdot e) \cdot \nabla \zeta \, dz \Big| \le C (E + \Lambda) \sup |\nabla \zeta| . $$ {#eq:vrfd-nearly-harmonic}
:::

::: proof
Cho $\chi \in C_c^1(T^\perp)$ bằng $1$ với $|w| \le \frac18$ và bằng $0$ với $|w| \ge \frac{3}{16}$. Trường $X(y) = \zeta(P_T y) \chi(P_{T^\perp} y) e$ có giá compact trong $Z$. Theo khẳng định 4 của @lem:vrfd-lipschitz-approximation, $\chi = 1$ ở gần $M \cap Z$. Ở đó $DX = e \otimes \nabla \zeta$, và $\nabla \zeta \in T$, nên
$$ \operatorname{div}_S X = \nabla \zeta \cdot P_S e = \nabla \zeta \cdot (P_S - P_T) e . $$ {#eq:vrfd-vertical-field}

*Trên tập tốt.* Tại hầu hết mọi $y \in G$, mặt phẳng là $S = \{ v + Av \}$ với $A = Df(P_T y)$. Phần của $P_S e$ trong $T$ là $(1 + A^T A)^{-1} A^T e$: vectơ $v$ mà $e - v - Av$ trực giao với $S$ thỏa mãn $A^T e = v + A^T A v$. Phần tử diện tích của đồ thị là $\sqrt{\det(1 + A^T A)}$. Vì $|A|$ bị chặn, ma trận $\sqrt{\det(1 + A^T A)} \, (1 + A^T A)^{-1}$ khác ma trận đơn vị không quá $C |A|^2$. Và $A^T e = \nabla(f \cdot e)$. Số bội là $1$, nên
$$ \Big| \int_{G \times \mathbf{G}(n, m)} \operatorname{div}_S X \, dV - \int_{D \cap P_T(G)} \nabla (f \cdot e) \cdot \nabla \zeta \, dz \Big| \le C \sup |\nabla \zeta| \int_D |Df|^2 \, dz \le C E \sup |\nabla \zeta| $$
theo @eq:vrfd-energy.

*Trên phần còn lại.* Trên $Z \setminus G$, biểu thức @eq:vrfd-vertical-field không quá $C |\nabla \zeta|$, và trên $D \setminus P_T(G)$, ta có $|\nabla (f \cdot e)| \le 1$. Cả hai tập có độ đo không quá $C E$. Vậy $\int_D \nabla(f \cdot e) \cdot \nabla \zeta \, dz$ và $\delta V(X)$ khác nhau không quá $C E \sup |\nabla \zeta|$. Cuối cùng $|\delta V(X)| \le \Lambda \int |X| \, d\lVert V \rVert \le C \Lambda \sup |\zeta| \le C \Lambda \sup |\nabla \zeta|$.
:::

Các chứng minh sau dùng các sự kiện về hàm điều hòa từ N9. Với $m = 1$, các hàm điều hòa là affine, và các sự kiện này là rõ ràng.

::: lemma lem:vrfd-harmonic-approximation (Xấp xỉ điều hòa) {lean="none: a compactness argument in a Sobolev space of a disc, which Mathlib does not have in 2026"}
Cho $D$ là một hình tròn mở trong $\mathbb{R}^m$ và $k \ge 1$. Với mỗi $\tau > 0$, có một $\kappa > 0$ với tính chất sau. Cho $u \colon D \to \mathbb{R}^k$ là Lipschitz với $\int_D |Du|^2 \le 1$ và
$$ \Big| \int_D \nabla u_i \cdot \nabla \zeta \, dz \Big| \le \kappa \sup |\nabla \zeta| \qquad \text{với mọi } \zeta \in C_c^1(D) , \ i \le k . $$ {#eq:vrfd-almost-weak}
Khi đó có một hàm điều hòa $h \colon D \to \mathbb{R}^k$ với $\int_D |Dh|^2 \le 1$ và $\int_D |u - h|^2 \le \tau$.
:::

::: proof
Giả sử với một $\tau$ nào đó không có $\kappa$ nào. Khi đó có các hàm $u_j$ thỏa mãn @eq:vrfd-almost-weak với $\kappa = \frac1j$ mà không có $h$ nào như vậy. Trừ khỏi $u_j$ một hằng số để trung bình của nó trên $D$ bằng $0$; điều này không làm mất gì, vì ta có thể cộng hằng số đó lại vào $h$. Theo @cor:esm-sobolev-poincare, các hàm này bị chặn trong $W^{1,2}(D)$, và theo @thm:esm-rellich-kondrachov, một dãy con hội tụ trong $L^2(D)$ tới một hàm $h$. Với $\varphi \in C_c^\infty(D)$, ta có
$$ \int_D h_i \, \Delta \varphi \, dz = \lim_j \int_D u_{j,i} \, \Delta \varphi \, dz = - \lim_j \int_D \nabla u_{j,i} \cdot \nabla \varphi \, dz = 0 . $$
Theo @thm:plp-weyl, ta có thể thay đổi $h$ trên một tập có độ đo không để nó điều hòa. Với một hàm ma trận $g \in C_c^\infty(D)$, ta có $\int_D Dh : g = \lim_j \int_D Du_j : g \le (\int_D |g|^2)^{1/2}$, nhờ tích phân từng phần ở cả hai vế của giới hạn. Vậy $\int_D |Dh|^2 \le 1$. Với $j$ lớn, hàm $h$ thỏa mãn $\int_D |u_j - h|^2 \le \tau$, một mâu thuẫn.
:::

@fig:vrfd-harmonic so sánh một đồ thị cực tiểu với một hàm điều hòa.

::: figure fig:vrfd-harmonic {fig=n20-vrfd-harmonic width=0.95}
(a) Hàm $u = \log \frac{\cos x_2}{\cos x_1}$, có đồ thị là một mặt cực tiểu, dọc theo một đường kính của một hình tròn bán kính $1.3$. Đường nét đứt là hàm điều hòa có cùng giá trị trên đường tròn. (b) Hiệu của hai hàm, cho ba cỡ của hình tròn. Nó giảm nhanh hơn nhiều so với chính các hàm.
:::

## Độ dôi giảm

::: theorem thm:vrfd-decay (Sự giảm của độ dôi) {lean="none: Mathlib has no varifolds"}
Cho $0 < \alpha < 1$. Có các số $\theta \in (0, \frac{1}{16}]$, $\delta > 0$, $K \ge 1$ và $C$ chỉ phụ thuộc vào $n, m, \alpha$, với tính chất sau. Cho $V$ là một varifold nguyên trong $B(x, r)$ với độ cong trung bình bị chặn bởi $\Lambda$, cho $x$ nằm trong giá của $\lVert V \rVert$, và cho $\Lambda r \le \delta$, $\lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m$ và $E(x, r, T) \le \delta$. Đặt
$$ \Phi(x, r, T) = E(x, r, T) + K (\Lambda r)^2 . $$ {#eq:vrfd-phi}
Khi đó có một $T' \in \mathbf{G}(n, m)$ với
$$ \Phi(x, \theta r, T') \le \theta^{2\alpha} \, \Phi(x, r, T) , \qquad |P_{T'} - P_T| \le C \, \Phi(x, r, T)^{1/2} . $$ {#eq:vrfd-decay}
:::

Nếu $E(x, r, T) \ge K (\Lambda r)^2$ thì $E(x, \theta r, T') \le 2 \theta^{2\alpha} E(x, r, T)$. Nếu độ dôi nhỏ hơn mức này thì nó có thể tăng, nhưng nó vẫn nằm dưới $2 K (\Lambda r)^2$, một số mà bản thân nó giảm cùng với $r^2$. Với một varifold dừng, độ dôi giảm theo hệ số $\theta^{2\alpha}$ trong mỗi bước.

::: proof
Cho $x = 0$ và $r = 1$. Viết $E$ và $\Phi$ cho các số tại $r = 1$. Nếu $\Phi = 0$, hãy lấy $T' = T$. Vậy cho $\Phi > 0$. Các hằng số $C, C_1, C_2$ trong chứng minh này chỉ phụ thuộc vào $n$ và $m$. Trước hết ta cố định $\theta$, rồi một số $\tau$, rồi $K$, rồi $h$, và cuối cùng là $\delta$.

*Hàm điều hòa.* Lấy $f$ từ @lem:vrfd-lipschitz-approximation với $L = 1$ và $h$. Theo @eq:vrfd-energy, có một $C_1 \ge 1$ với $\int_D |Df|^2 \le a^2$ cho $a = (C_1 \Phi)^{1/2}$. Hàm $u = \frac fa$ thỏa mãn $\int_D |Du|^2 \le 1$. Theo @lem:vrfd-nearly-harmonic, nó thỏa mãn @eq:vrfd-almost-weak với
$$ \kappa = \frac{C (E + \Lambda)}{a} \le C (E^{1/2} + K^{-1/2}) , $$
vì $a^2 \ge E$ và $a^2 \ge K \Lambda^2$. Với $K$ lớn và $\delta$ nhỏ, số này nhỏ như @lem:vrfd-harmonic-approximation cần cho $\tau \le 1$ đã cho. Vậy có một hàm điều hòa $H \colon D \to T^\perp$ với $\int_D |DH|^2 \le 1$ và $\int_D |u - H|^2 \le \tau$.

*Mặt phẳng tiếp xúc của nó.* Cho $l(z) = H(0) + DH(0) z$. Các đạo hàm của $H$ là điều hòa. Theo @thm:plp-mean-value và @prop:plp-gradient, các đạo hàm bậc nhất và bậc hai của $H$ bị chặn bởi $C$ trong hình tròn bán kính $\frac18$. Vậy $|H - l| \le C \theta^2$ với $|z| < 2\theta \le \frac18$, và
$$ \int_{\{ |z| < 2\theta \}} |f - a l|^2 \, dz \le 2 a^2 \tau + C a^2 \theta^{m + 4} . $$ {#eq:vrfd-affine-error}
Ngoài ra $a |H(0)| \le C (h + a)$, vì $|f| \le h$. Cho $p = a H(0) \in T^\perp$ và $T' = \{ v + a DH(0) v : v \in T \}$. Theo @eq:vrfd-slope-tilt, $|P_{T'} - P_T| \le \sqrt2 \, a |DH(0)| \le C a$. Đây là phần thứ hai của @eq:vrfd-decay.

*Độ cao.* Với $y \in B(0, 2\theta)$, cho $v = P_T y$. Vectơ $v + a DH(0) v$ nằm trong $T'$, và nó khác $y - p$ một lượng $P_{T^\perp} y - a l(v)$. Vậy
$$ |P_{T'^\perp}(y - p)| \le |P_{T^\perp} y - a l(P_T y)| . $$ {#eq:vrfd-new-height}
Với $y \in G$, vế phải là $|f - al|$ tại $P_T y$. Với các $y \in M$ khác, nó không quá $C(h + a)$, và các điểm này có trọng lượng không quá $C E \le C a^2$. Phần tử diện tích của đồ thị bị chặn. Cùng với @eq:vrfd-affine-error, ta được
$$ \int_{B(0, 2\theta)} |P_{T'^\perp}(y - p)|^2 \, d\lVert V \rVert \le C a^2 \big( \tau + \theta^{m+4} + h^2 + a^2 \big) . $$ {#eq:vrfd-height-small}

*Trở lại độ nghiêng.* Theo tính đơn điệu, $\lVert V \rVert(B(0, 2\theta)) \le C \theta^m$. Bây giờ @lem:vrfd-caccioppoli trong hình cầu $B(0, 2\theta)$ với $z = p$ cho
$$ E(0, \theta, T') \le C \theta^{-m-2} a^2 \big( \tau + \theta^{m+4} + h^2 + a^2 \big) + C \Lambda^2 \theta^2 . $$
Cho $\tau = \theta^{m+4}$, $h^2 \le \theta^{m+4}$ và $a^2 \le \theta^{m+4}$. Cận cuối đúng với $\delta$ nhỏ, vì $a^2 \le C_1(\delta + K \delta^2)$. Khi đó $E(0, \theta, T') \le C_2 \theta^2 (\Phi + \Lambda^2)$, và
$$ \Phi(0, \theta, T') \le C_2 \theta^2 \Phi + (C_2 + K) \theta^2 \Lambda^2 \le (2 C_2 + 1) \, \theta^2 \Phi , $$
vì $K \ge 1$ và $K \Lambda^2 \le \Phi$. Vì $\alpha < 1$, ngay từ đầu ta có thể chọn $\theta$ nhỏ đến mức $(2 C_2 + 1) \theta^2 \le \theta^{2\alpha}$. Hằng số $C_2$ không phụ thuộc vào $\theta$ hay $K$.
:::

@fig:vrfd-decay cho thấy sự giảm này cho ba ví dụ. Một mặt trơn có tốc độ $r^2$. Mỗi số mũ nhỏ hơn $2$ đều đạt được nhờ @thm:vrfd-decay, và một tốc độ tốt hơn $r^2$ là sai với mặt yên ngựa của @ex:vrfd-saddle. Tại một điểm mà varifold có một điểm góc, độ dôi không giảm chút nào.

::: figure fig:vrfd-decay {fig=n20-vrfd-decay width=0.8}
Độ dôi trong $B(0, r)$ theo $r$, cả hai theo thang logarit, với mặt phẳng tốt nhất cho mỗi $r$. Một đồ thị cực tiểu có độ dốc $2$. Đồ thị của $|x|^{3/2}$ có độ dốc $1$, và độ cong của nó không bị chặn. Với ba đoạn thẳng có các góc $120°$, độ dôi là hằng.
:::

## Định lý

::: theorem thm:vrfd-allard (Allard) {lean="none: Mathlib has no varifolds"}
Cho $0 < \alpha < 1$. Có $\delta > 0$ và $C$ chỉ phụ thuộc vào $n, m, \alpha$, với tính chất sau. Cho $V$ là một varifold nguyên trong $B(x, r)$ với độ cong trung bình bị chặn bởi $\Lambda$, và cho $x$ nằm trong giá $M$ của $\lVert V \rVert$. Giả sử với một $T \in \mathbf{G}(n, m)$ nào đó
$$ \Lambda r \le \delta , \qquad \lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m , \qquad E(x, r, T) \le \delta . $$ {#eq:vrfd-allard-hypothesis}
Cho $D = \{ z \in x + T : |z - x| < \frac r4 \}$ và $Z = \{ y : |P_T(y - x)| < \frac r4 , \, |P_{T^\perp}(y - x)| < \frac r4 \}$. Khi đó có một hàm $f \colon D \to T^\perp$ lớp $C^{1, \alpha}$ với
$$ M \cap Z = \{ z + f(z) : z \in D \} , $$ {#eq:vrfd-allard-graph}
varifold $V$ có số bội $1$ trong $Z$, và với mọi $z, z' \in D$
$$ |Df(z)| + r^\alpha \, \frac{|Df(z) - Df(z')|}{|z - z'|^\alpha} \le C \big( E(x, r, T) + (\Lambda r)^2 \big)^{1/2} . $$ {#eq:vrfd-allard-bound}
:::

Đây là **định lý chính quy Allard** cho một độ cong trung bình bị chặn. Định lý trong [@allard1972] cho phép một độ cong trung bình thuộc $L^p$ đối với độ đo trọng lượng, với $p > m$.

::: proof
Cho $x = 0$, $r = 1$, $\mu = \lVert V \rVert$ và $\Phi_0 = E(0, 1, T) + \Lambda^2$. Cho $\theta, \delta_1, K$ là các hằng số của @thm:vrfd-decay. Các hằng số $C$ phụ thuộc vào $n, m, \alpha$.

*Bước 1: sự giảm tại mỗi điểm.* Cho $y \in M \cap \overline{B}(0, \frac12)$ và $r_i = \frac18 \theta^i$. Nếu $\delta$ nhỏ thì khẳng định 3 của @lem:vrfd-flat cho $\mu(B(y, s)) \le (1 + \delta_1) \omega_m s^m$ với mọi $s \le \frac18$. Vậy giả thiết về khối lượng đúng tại $y$ với mọi $r_i$. Đặt $T_0 = T$. Khi đó $E(y, \frac18, T) \le 8^m E(0, 1, T)$ và $\Phi(y, r_0, T_0) \le C \Phi_0$. Với $\delta$ nhỏ, số này không quá $\delta_1$. Vậy @thm:vrfd-decay lần lượt cho các mặt phẳng $T_1, T_2, \dots$ với
$$ \Phi(y, r_i, T_i) \le C \theta^{2 \alpha i} \Phi_0 , \qquad |P_{T_{i+1}} - P_{T_i}| \le C \theta^{\alpha i} \Phi_0^{1/2} . $$ {#eq:vrfd-iteration}
Cận thứ nhất cho thấy độ dôi luôn nằm dưới $\delta_1$, nên phép lặp không dừng lại. Cận thứ hai cho một chuỗi hình học. Vậy các $T_i$ hội tụ tới một mặt phẳng $T(y)$ với $|P_{T(y)} - P_{T_i}| \le C \theta^{\alpha i} \Phi_0^{1/2}$. Một bán kính $s \le \frac18$ nằm giữa $r_{i+1}$ và $r_i$ với một $i$ nào đó. Do đó
$$ E(y, s, T(y)) \le C s^{2\alpha} \Phi_0 \quad \text{với } 0 < s \le \tfrac18 , \qquad |P_{T(y)} - P_T| \le C \Phi_0^{1/2} . $$ {#eq:vrfd-all-scales}

*Bước 2: một đồ thị Lipschitz.* Từ @eq:vrfd-all-scales ta được $E(y, s, T) \le C \Phi_0$ với mọi $y \in M \cap \overline{B}(0, \frac12)$ và $0 < s \le \frac18$. Với $\delta$ nhỏ, số này không quá số $\eta$ của @lem:vrfd-lipschitz-approximation ứng với $L = 1$ và $h = \frac{1}{16}$. Vậy tập tốt là toàn bộ $M \cap \overline{B}(0, \frac12)$. Theo các khẳng định 5 và 3 của bổ đề đó, $M \cap Z$ là đồ thị trên $D$ của một hàm $f$ với $\operatorname{Lip}(f) \le 1$, và số bội là $1$.

*Bước 3: các mặt phẳng tiếp xúc.* Theo @cor:hcov-lebesgue-points, hầu hết mọi $y \in M \cap Z$ là điểm Lebesgue của hàm bị chặn $y' \mapsto P_{T_{y'}M}$. Trung bình của $|P_{T_{y'}M} - P_{T(y)}|^2$ trên $B(y, s)$ tiến tới $0$ theo @eq:vrfd-all-scales. Vậy $T_yM = T(y)$ với hầu hết mọi $y \in M \cap Z$.

*Bước 4: tính liên tục Hölder.* Cho $y, y' \in M \cap Z$ và $d = |y - y'| \le \frac{1}{16}$. Khi đó $B(y, d) \subset B(y', 2d)$, và $\mu(B(y, d)) \ge c d^m$ với $c = c(m) > 0$ theo @eq:vrfd-lower-mass. Lấy tích phân bất đẳng thức $|P_{T(y)} - P_{T(y')}|^2 \le 2 |P_S - P_{T(y)}|^2 + 2 |P_S - P_{T(y')}|^2$ trên $B(y, d)$:
$$ |P_{T(y)} - P_{T(y')}|^2 \le C \big( E(y, d, T(y)) + 2^m E(y', 2d, T(y')) \big) \le C d^{2\alpha} \Phi_0 . $$ {#eq:vrfd-holder-planes}
Với $d > \frac{1}{16}$, cùng cận đó suy ra từ phần thứ hai của @eq:vrfd-all-scales. Với $y = z + f(z)$, mặt phẳng $T(y)$ gần với $T$, nên nó là đồ thị $\{ v + A(z) v : v \in T \}$ của một ánh xạ tuyến tính $A(z)$. Với các mặt phẳng ở gần $T$, ánh xạ này là một hàm trơn của phép chiếu, và nó bằng $0$ với $T$. Ta có $d \le 2 |z - z'|$. Vậy
$$ |A(z)| \le C \Phi_0^{1/2} , \qquad |A(z) - A(z')| \le C |z - z'|^\alpha \Phi_0^{1/2} \qquad \text{với } z, z' \in D . $$

*Bước 5: đạo hàm.* Hàm $f$ là Lipschitz, và theo Bước 3, $Df = A$ hầu khắp nơi trong $D$. Các hàm được làm trơn $f_\varepsilon$ có đạo hàm $A_\varepsilon$, và $A_\varepsilon \to A$ đều trên các tập con compact của $D$, vì $A$ liên tục. Vậy $f$ thuộc lớp $C^1$ với $Df = A$ tại mỗi điểm.
:::

Ước lượng tại mỗi điểm của $M$ ở gần $x$, chứ không chỉ tại $x$, là điều làm cho chứng minh hoạt động. Cận cho khối lượng chuyển sang các điểm này nhờ tính đơn điệu và tính compact, với một hằng số lớn hơn một chút.

Nếu $V$ là dừng thì $f$ là một nghiệm yếu của hệ mặt cực tiểu với gradient liên tục Hölder. Khi đó lý thuyết các phương trình elliptic tuyến tính cho thấy $f$ thuộc lớp $C^\infty$. Ta không cần điều này.

::: pitfall pit:vrfd-hypotheses (Cần khối lượng, số bội và độ cong)
*Khối lượng.* Hai mặt phẳng cách nhau một khoảng nhỏ có độ dôi $0$ và không phải là đồ thị trên một mặt phẳng. Hai mặt phẳng qua $0$ tạo một góc nhỏ có độ dôi nhỏ, và $0$ là một điểm kỳ dị. Trong cả hai trường hợp, khối lượng vào khoảng $2 \omega_m r^m$.

*Số bội nguyên.* Cho $V$ là hai mặt phẳng đó với số bội $\frac12$. Bây giờ khối lượng vào khoảng $\omega_m r^m$, $V$ là dừng, và kết luận sai. Chứng minh dùng mật độ ít nhất $1$ trên giá, trong @eq:vrfd-lower-mass.

*Độ cong trung bình.* Lấy một mặt phẳng với nhiều mặt cầu nhỏ bán kính $\rho$ đặt trên nó. Nếu các mặt cầu có tổng diện tích nhỏ thì khối lượng và độ dôi gần với khối lượng và độ dôi của mặt phẳng. Cận $\Lambda r \le \delta$ loại trừ chúng, vì một mặt cầu có $|\vec H| = \frac m\rho$.
:::

Có thể bỏ điều kiện về độ dôi. Nếu khối lượng không quá $(1 + \delta) \omega_m r^m$ thì có một mặt phẳng với độ dôi nhỏ. Ta phát biểu dạng này.

::: theorem thm:vrfd-allard-mass (Allard, chỉ với khối lượng) {lean="none: Mathlib has no varifolds"}
Cho $0 < \alpha < 1$. Có một $\delta > 0$ chỉ phụ thuộc vào $n, m, \alpha$ sao cho điều sau đúng. Cho $V$ là một varifold nguyên trong $B(x, r)$ với độ cong trung bình bị chặn bởi $\Lambda$, với $x$ nằm trong giá của nó, $\Lambda r \le \delta$ và $\lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m$. Khi đó giá của $\lVert V \rVert$ trong $B(x, \frac r2)$ là một phần của đồ thị của một hàm lớp $C^{1,\alpha}$ trên một mặt phẳng $m$ chiều.
:::

Các chứng minh nằm trong [@allard1972] và, với các phương pháp khác, trong [@dephilippisgasparettoschulze2024]. Các bài giảng [@delellis2018] chứng minh một dạng với độ cong trung bình bị chặn và độ dôi nhỏ. Một cách để đi từ dạng này tới dạng của ta dùng @thm:vrfd-integral-compactness. Một dãy phản ví dụ có một giới hạn dừng và nguyên với thương là hằng $1$, và người ta chứng minh rằng giới hạn này là một mặt phẳng.

::: check chk:vrfd-allard
1. Trong chứng minh của @thm:vrfd-decay, vì sao mặt phẳng phải đổi từ $T$ sang $T'$?
2. Bước nào trong chứng minh của @thm:vrfd-allard không dùng được với $\alpha = 1$?
3. Một varifold nguyên dừng trong $B(0, 1)$ có mật độ $1$ tại $0$. Có suy ra được rằng $0$ có một lân cận mà trong đó $V$ là một đồ thị lớp $C^1$ không?
:::
