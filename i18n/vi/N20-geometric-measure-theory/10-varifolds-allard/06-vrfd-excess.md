---
title: "Độ dôi và xấp xỉ Lipschitz"
source: content/N20-geometric-measure-theory/10-varifolds-allard/06-vrfd-excess.md
source_hash: "7eb65528"
translator: agent
reviewed_by: ""
---

Từ đây $m < n$. Mục tiêu của mục này và mục sau là định lý Allard. Giả sử một varifold nguyên với độ cong trung bình bị chặn gần với một mặt phẳng có số bội $1$ trong một hình cầu. Khi đó nó là một đồ thị trơn trong một hình cầu nhỏ hơn. Ta cần một số đo mức độ “gần với một mặt phẳng”. Có hai lựa chọn tốt: độ nghiêng của các mặt phẳng tiếp xúc và độ cao so với mặt phẳng đó. @fig:vrfd-excess cho thấy hai số này có thể khác nhau.

::: definition def:vrfd-excess (Độ dôi nghiêng) {lean="none: Mathlib has no varifolds"}
Cho $V$ là một varifold trong $U$, cho $B(x, r) \subset U$ và $T \in \mathbf{G}(n, m)$. **Độ dôi nghiêng** (tilt excess) của $V$ trong $B(x, r)$ đối với $T$ là
$$ E(x, r, T) = r^{-m} \int_{B(x, r) \times \mathbf{G}(n, m)} |P_S - P_T|^2 \, dV(y, S) . $$ {#eq:vrfd-excess}
:::

Nếu trọng lượng của hình cầu là hữu hạn thì $E(x, r, T)$ liên tục theo $T$, nên nó có giá trị nhỏ nhất trên tập compact $\mathbf{G}(n, m)$ (@exr:vrfd-best-plane). Độ dôi không thay đổi qua các phép vị tự: $V$ trong $B(x, r)$ và $(\eta_{x,r})_\# V$ trong $B(0, 1)$ có cùng độ dôi. Nếu $B(y, s) \subset B(x, r)$ thì $E(y, s, T) \le (\frac rs)^m E(x, r, T)$. Một độ cong trung bình bị chặn bởi $\Lambda$ trở thành $\Lambda r$ sau phép vị tự. Vậy ta có thể lấy $x = 0$ và $r = 1$ trong các chứng minh.

::: figure fig:vrfd-excess {fig=n20-vrfd-excess width=0.95}
(a) Một đường cong gần phẳng trong một hình cầu, và một đường thẳng $T$. Sai khác một nhân tử, độ dôi là trung bình của $|P_S - P_T|^2 = 2 \sin^2 \beta$, trong đó $\beta$ là góc giữa tiếp tuyến và $T$. (b) Một độ cao nhỏ ở mọi nơi, với các tiếp tuyến dốc. Với các mặt có độ cong trung bình bị chặn, @lem:vrfd-caccioppoli loại trừ điều này.
:::

::: example ex:vrfd-saddle (Độ dôi của một mặt yên ngựa)
Cho $M$ là đồ thị của $u = \varepsilon x_1 x_2$ trong $\mathbb{R}^3$ và cho $T$ là mặt phẳng $x_3 = 0$. Với pháp tuyến đơn vị $N = \frac{(-\nabla u, 1)}{\sqrt{1 + |\nabla u|^2}}$, ta được $|P_S - P_T|^2 = 2 - 2 N_3^2 = \frac{2 |\nabla u|^2}{1 + |\nabla u|^2}$. Phần tử diện tích là $\sqrt{1 + |\nabla u|^2}$, và $|\nabla u| = \varepsilon |x|$. Vậy
$$ E(0, r, T) = r^{-2} \int_{\{ |x|^2 + u^2 < r^2 \}} \frac{2 \varepsilon^2 |x|^2}{\sqrt{1 + \varepsilon^2 |x|^2}} \, dx \approx r^{-2} \cdot 2 \varepsilon^2 \cdot 2\pi \frac{r^4}{4} = \pi \varepsilon^2 r^2 $$ {#eq:vrfd-saddle}
ở bậc nhất theo $\varepsilon^2$. Với $r = 1$, chương trình `SaddleExcess` cho $0.994 \, \pi \varepsilon^2$ khi $\varepsilon = 0.1$ và $1.000 \, \pi \varepsilon^2$ khi $\varepsilon = 0.01$. Nhân tử $r^2$ là điển hình cho một mặt trơn và mặt phẳng tiếp xúc của nó. Trong mục sau, ta tìm được một tốc độ giảm gần bằng tốc độ này cho mọi mặt có độ dôi nhỏ.
:::

## Độ nghiêng bị chặn bởi độ cao

::: lemma lem:vrfd-caccioppoli (Bất đẳng thức Caccioppoli) {lean="none: Mathlib has no varifolds"}
Cho $V$ có độ cong trung bình bị chặn bởi $\Lambda$ trong $B(x, r)$. Với mỗi $T \in \mathbf{G}(n, m)$ và $z \in \mathbb{R}^n$, ta có
$$ E \big( x, \tfrac r2, T \big) \le 2^m \Big( \frac{146}{r^{m+2}} \int_{B(x, r)} |P_{T^\perp}(y - z)|^2 \, d\lVert V \rVert(y) + 2 \Lambda^2 r^2 \cdot \frac{\lVert V \rVert(B(x, r))}{r^m} \Big) . $$ {#eq:vrfd-caccioppoli}
:::

::: proof
Cho $\varphi \in C_c^1(B(x, r))$ với $0 \le \varphi \le 1$, $\varphi = 1$ trên $B(x, \frac r2)$ và $|\nabla \varphi| \le \frac3r$. Cho $w(y) = P_{T^\perp}(y - z)$, và lấy trường $X = \varphi^2 w$. Đạo hàm của nó là $\varphi^2 P_{T^\perp} + 2 \varphi \, w \otimes \nabla \varphi$. Theo @eq:vrfd-plane-distance, ta có
$$ \operatorname{div}_S X = \varphi^2 \operatorname{tr}(P_S P_{T^\perp}) + 2 \varphi \, \nabla \varphi \cdot P_S w = \tfrac12 \varphi^2 |P_S - P_T|^2 + 2 \varphi \, \nabla \varphi \cdot P_S w . $$ {#eq:vrfd-height-field}
Vì $P_T w = 0$, ta có $P_S w = (P_S - P_T) w$ và $|P_S w| \le |P_S - P_T| \, |w|$. Cùng với @eq:vrfd-bounded-curvature, điều này cho
$$ \begin{aligned} \tfrac12 \int \varphi^2 |P_S - P_T|^2 \, dV &\le 2 \int \varphi |\nabla \varphi| \, |P_S - P_T| \, |w| \, dV + \Lambda \int \varphi^2 |w| \, d\lVert V \rVert \\ &\le \tfrac14 \int \varphi^2 |P_S - P_T|^2 \, dV + 4 \int |\nabla \varphi|^2 |w|^2 \, d\lVert V \rVert + \Lambda \int \varphi^2 |w| \, d\lVert V \rVert . \end{aligned} $$
Trừ đi số hạng đầu ở vế phải, nhân với $4$, và dùng $4 \Lambda |w| \le 2 \Lambda^2 r^2 + 2 r^{-2} |w|^2$. Tích phân của $\varphi^2 |P_S - P_T|^2$ không quá $(144 + 2) r^{-2} \int_{B(x, r)} |w|^2 \, d\lVert V \rVert + 2 \Lambda^2 r^2 \lVert V \rVert(B(x, r))$. Chia cho $(\frac r2)^m$.
:::

Chứng minh này là chứng minh cho các hàm điều hòa, với $w$ thay cho nghiệm. Với một đồ thị có độ dốc nhỏ, độ cao chính là nghiệm. @eq:vrfd-height-field cho thấy vì sao bình phương của độ nghiêng xuất hiện mà không có sai số: các hàm tọa độ là điều hòa trên một varifold dừng.

## Các hình cầu gần phẳng

Bổ đề sau gom lại những gì ta cần từ tính compact. Nó nói về một varifold có độ dôi nhỏ và khối lượng nhỏ. Với con mắt bỏ qua các chi tiết cỡ $\varepsilon r$, varifold đó trông giống một hình tròn. Hằng số $\delta$ của bổ đề không tường minh.

::: lemma lem:vrfd-flat (Các hình cầu gần phẳng) {lean="none: Mathlib has no varifolds"}
Với mỗi $\varepsilon \in (0, \frac14)$, có một $\delta = \delta(n, m, \varepsilon) \in (0, 1)$ với tính chất sau. Cho $V$ là một varifold nguyên trong $B(x, r)$ với độ cong trung bình bị chặn bởi $\Lambda$. Cho $M$ là giá của $\lVert V \rVert$, cho $x \in M$, và
$$ \Lambda r \le \delta , \qquad \lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m , \qquad E(x, r, T) \le \delta . $$ {#eq:vrfd-flat-hypothesis}

1. Nếu $y \in M$ và $|y - x| \le (1 - \varepsilon) r$ thì $|P_{T^\perp}(y - x)| \le \varepsilon r$.
2. Nếu $z \in x + T$ và $|z - x| \le (1 - \varepsilon) r$ thì có một $y \in M$ với $|y - z| \le \varepsilon r$.
3. Nếu $y \in M$ với $|y - x| \le \frac34 r$ và $0 < s \le \frac r8$ thì $\lVert V \rVert(B(y, s)) \le (1 + \varepsilon) \, \omega_m s^m$.
:::

::: proof
Lấy $x = 0$ và $r = 1$, rồi quay sao cho $T$ luôn là cùng một mặt phẳng. Giả sử với một $\varepsilon$ nào đó không có $\delta$ nào. Khi đó có các varifold $V_j$ thỏa mãn @eq:vrfd-flat-hypothesis với $\delta = \frac1j$ mà với chúng một trong ba khẳng định sai, và ta có thể giả sử đó luôn là cùng một khẳng định. Cho $\mu_j = \lVert V_j \rVert$ và cho $M_j$ là giá của nó.

*Giới hạn.* Theo @thm:vrfd-compactness, một dãy con hội tụ trong $B(0, 1)$ tới một varifold dừng $V$. Với $\psi \in C_c(B(0, 1))$ thỏa mãn $0 \le \psi \le 1$, ta có $\int \psi |P_S - P_T|^2 \, dV_j \le \frac1j$. Vậy $\int \psi |P_S - P_T|^2 \, dV = 0$, và $V = \mu \otimes \delta_T$. Độ đo trọng lượng thỏa mãn $\mu(B(0, 1)) \le \liminf_j \mu_j(B(0, 1)) \le \omega_m$. Với $s < r < 1$, cận @eq:vrfd-lower-mass cho $\mu(B(0, r)) \ge \mu(\overline{B}(0, s)) \ge \limsup_j \mu_j(\overline{B}(0, s)) \ge \omega_m s^m$. Cho $s \to r$. Khi đó @lem:vrfd-one-direction nói rằng $\mu = \mathcal{H}^m \llcorner (T \cap B(0, 1))$.

*Các điểm của $M_j$ tiến tới $T$.* Cho $y_j \in M_j$ với $y_j \to y$ và $|y| < 1$. Với $s > 0$ nhỏ và $j$ lớn, ta có $\mu(\overline{B}(y, 2s)) \ge \limsup_j \mu_j(B(y_j, s)) \ge \omega_m s^m$ theo @eq:vrfd-lower-mass. Vậy $y$ nằm trong giá của $\mu$, tức là trong $T$.

*Khẳng định 1.* Nếu nó sai với mọi $j$ thì có các $y_j \in M_j$ với $|y_j| \le 1 - \varepsilon$ và $|P_{T^\perp} y_j| > \varepsilon$. Giới hạn $y$ của một dãy con có $|P_{T^\perp} y| \ge \varepsilon$ và nằm trong $T$. Đây là một mâu thuẫn.

*Khẳng định 2.* Nếu nó sai thì có các $z_j \in T$ với $|z_j| \le 1 - \varepsilon$ và $\mu_j(B(z_j, \varepsilon)) = 0$. Với giới hạn $z$ của một dãy con, $\mu(B(z, \frac\varepsilon2)) \le \liminf_j \mu_j(B(z, \frac\varepsilon2)) = 0$. Nhưng $z \in T$, một mâu thuẫn.

*Khẳng định 3.* Nếu nó sai, hãy lấy một dãy con với $y_j \to y$. Khi đó $y \in T$ và $|y| \le \frac34$. Với $t > \frac18$, ta được $\limsup_j \mu_j(B(y_j, \frac18)) \le \mu(\overline{B}(y, t)) = \omega_m t^m$. Vậy $\mu_j(B(y_j, \frac18)) \le (1 + \frac\varepsilon2) \omega_m 8^{-m}$ với $j$ lớn. Theo @thm:vrfd-monotonicity, cận $\mu_j(B(y_j, s)) \le e^{1/j} (1 + \frac\varepsilon2) \omega_m s^m$ đúng với mọi $s \le \frac18$. Với $j$ lớn, số này nhỏ hơn $(1 + \varepsilon) \omega_m s^m$, một mâu thuẫn.
:::

Theo khẳng định 3, mật độ không quá $1 + \varepsilon$ trên $M$ ở gần $x$. Nó ít nhất là $1$, và nó là một số nguyên hầu khắp nơi. Vậy số bội là $1$ hầu khắp nơi trong $B(x, \frac34 r)$.

## Phần lớn varifold là một đồ thị

Một độ dôi nhỏ trong một hình cầu không loại trừ các phần nhỏ và dốc. Ta bỏ đi các điểm mà quanh chúng độ dôi lớn ở một tỉ lệ nào đó. Theo một lập luận phủ, các điểm này có trọng lượng nhỏ. Các điểm khác nằm trên một đồ thị. @fig:vrfd-approximation cho thấy hình ảnh này.

::: figure fig:vrfd-approximation {fig=n20-vrfd-approximation width=0.95}
Một đường cong là một đồ thị có độ dốc nhỏ trên phần lớn hình tròn $D$. Trong các phần tô màu, độ dôi lớn ở một tỉ lệ nào đó. Ở đó đường cong được thay bằng đồ thị của một hàm Lipschitz $f$ (nét đứt). Các phần tô màu có tổng độ dài không quá một hằng số nhân với độ dôi.
:::

::: lemma lem:vrfd-lipschitz-approximation (Xấp xỉ Lipschitz) {lean="none: Mathlib has no varifolds"}
Cho $0 < L \le 1$ và $0 < h \le \frac{1}{16}$. Có các số $\eta > 0$ và $C$ chỉ phụ thuộc vào $n, m, L$, và một $\delta > 0$ phụ thuộc vào $n, m, L, h$, với tính chất sau. Cho $V$ là một varifold nguyên trong $B(0, r)$ thỏa mãn các giả thiết của @lem:vrfd-flat với $x = 0$ và $\delta$ này. Cho $E = E(0, r, T)$, $D = \{ z \in T : |z| < \frac r4 \}$ và $Z = \{ y : |P_T y| < \frac r4 , \, |P_{T^\perp} y| < \frac r4 \}$. Cho
$$ G = \Big\{ y \in M \cap \overline{B} \big( 0, \tfrac r2 \big) : E(y, s, T) \le \eta \text{ với mọi } 0 < s \le \tfrac{r}{16} \Big\} . $$ {#eq:vrfd-good-set}
Khi đó $G$ là compact, và có một hàm $f \colon T \to T^\perp$ với $\operatorname{Lip}(f) \le L$ và $|f| \le h r$ sao cho:

1. Ta có $y = P_T y + f(P_T y)$ với mọi $y \in G$;
2. Ta có $\lVert V \rVert \big( \overline{B}(0, \frac r2) \setminus G \big) \le C E r^m$ và $\mathcal{H}^m(D \setminus P_T(G)) \le C E r^m$;
3. Varifold $V$ có số bội $1$ hầu khắp nơi trong $B(0, \frac r2)$, và tại hầu hết mọi $y \in G$ mặt phẳng tiếp xúc của $V$ là mặt phẳng tiếp xúc của đồ thị của $f$;
4. Ta có $|P_{T^\perp} y| \le h r$ với mọi $y \in M \cap Z$;
5. nếu $G = M \cap \overline{B}(0, \frac r2)$ thì $M \cap Z = \{ z + f(z) : z \in D \}$.
:::

::: proof
Cho $r = 1$ và $\mu = \lVert V \rVert$. Chọn $\varepsilon = \min(\frac L4, \frac{1}{16})$, cho $\delta_1 = \delta(n, m, \varepsilon)$ là số của @lem:vrfd-flat, và cho $\eta = \delta_1$. Sau đó chọn $\varepsilon_1 \le \min(h, \frac{L}{128}, \frac{1}{200}, \delta_1)$. Số $\delta$ cuối cùng không quá $\delta(n, m, \varepsilon_1)$ và không quá $\delta_1$, và ta làm nó nhỏ đi một lần nữa trong Bước 3. Vậy ba khẳng định của @lem:vrfd-flat đúng trong $B(0, 1)$ với $\varepsilon_1$. Đặc biệt
$$ \mu(B(y, s)) \le (1 + \delta_1) \, \omega_m s^m \qquad \text{với } y \in M \cap \overline{B} \big( 0, \tfrac12 \big) , \ 0 < s \le \tfrac18 . $$ {#eq:vrfd-mass-all-scales}
Với $y \in G$ và $s \le \frac{1}{16}$, hình cầu $B(y, s)$ thỏa mãn các giả thiết của @lem:vrfd-flat cho $\varepsilon$. Khẳng định 4 là khẳng định 1 của bổ đề đó, vì $Z \subset B(0, \frac12)$. Nửa đầu của khẳng định 3 đã được chứng minh ở trên.

*Bước 1: phần còn lại là nhỏ.* Tập $M \cap \overline{B}(0, \frac12)$ là compact. Nếu $y_j \in G$ và $y_j \to y$ thì bổ đề Fatou cho $E(y, s, T) \le \eta$, vì các hình cầu là mở. Vậy $G$ là compact. Với mỗi $y \in M \cap \overline{B}(0, \frac12) \setminus G$, có một $s \le \frac{1}{16}$ với $\int_{B(y, s) \times \mathbf{G}(n, m)} |P_S - P_T|^2 \, dV > \eta s^m$. Theo @thm:ldiff-vitali-lemma, có đếm được hình cầu rời nhau $B(y_i, s_i)$ thuộc loại này sao cho các hình cầu $B(y_i, 5 s_i)$ phủ tập này. Nhờ tính đơn điệu trong các hình cầu $B(y_i, \frac12)$, ta có $\mu(B(y_i, 5s_i)) \le C s_i^m$ với $C = C(n, m)$. Do đó
$$ \mu \big( \overline{B}(0, \tfrac12) \setminus G \big) \le C \sum_i s_i^m \le \frac C\eta \sum_i \int_{B(y_i, s_i) \times \mathbf{G}(n, m)} |P_S - P_T|^2 \, dV \le \frac C\eta \, E . $$

*Bước 2: $G$ là một đồ thị.* Cho $y, y' \in G$ và $d = |y - y'| > 0$. Nếu $2d \le \frac{1}{16}$ thì khẳng định 1 của @lem:vrfd-flat trong $B(y, 2d)$ cho $|P_{T^\perp}(y - y')| \le 2 \varepsilon d \le \frac L2 d$. Nếu $d > \frac{1}{32}$ thì cùng khẳng định đó trong $B(0, 1)$ cho $|P_{T^\perp}(y - y')| \le 2 \varepsilon_1 \le 64 \varepsilon_1 d \le \frac L2 d$. Trong cả hai trường hợp $|P_T(y - y')| \ge (1 - \frac L2) d \ge \frac d2$, và vì vậy
$$ |P_{T^\perp}(y - y')| \le L \, |P_T(y - y')| . $$ {#eq:vrfd-graph-slope}
Vậy $G$ là đồ thị của một hàm trên $P_T(G)$ với hằng số Lipschitz $L$ và với giá trị trong hình cầu bán kính $\varepsilon_1 \le h$. Theo @thm:lipf-kirszbraun, hàm này mở rộng lên $T$ với cùng hằng số. Phép chiếu điểm gần nhất lên hình cầu đóng bán kính $h$ trong $T^\perp$ có hằng số Lipschitz $1$. Hàm hợp là $f$, và khẳng định 1 đúng. Nửa sau của khẳng định 3 là @cor:rcfb-locality cho $M$ và đồ thị của $f$.

*Bước 3: bóng của $G$.* Cho $z \in D$. Theo khẳng định 2 của @lem:vrfd-flat với $\varepsilon_1$, có một $y_1 \in M$ với $|y_1 - z| \le \varepsilon_1$. Hình cầu $B(y_1, \varepsilon_1)$ có trọng lượng ít nhất $e^{-1} \omega_m \varepsilon_1^m$ theo @eq:vrfd-lower-mass. Nếu $\delta$ nhỏ đến mức $\frac C\eta \delta$ nhỏ hơn số này thì hình cầu đó chứa một điểm của $G$. Vậy khoảng cách $\rho$ từ $z$ tới tập compact $P_T(G)$ không quá $2 \varepsilon_1 \le \frac{1}{100}$.

Cho $\rho > 0$, và chọn $y \in G$ với $|P_T y - z| = \rho$. Điểm $z' = y + (z - P_T y)$ nằm trong $y + T$, và $P_T z' = z$. Dùng khẳng định 2 của @lem:vrfd-flat trong $B(y, 4\rho)$ với $\varepsilon \le \frac{1}{16}$. Nó cho một $y'' \in M$ với $|y'' - z'| \le \frac\rho4$. Hình cầu $B(y'', \frac\rho4)$ nằm trong $B(0, \frac12)$, và $P_T$ đưa nó vào $\{ z_1 \in T : |z_1 - z| < \frac\rho2 \}$. Hình tròn này không gặp $P_T(G)$. Vậy hình cầu không gặp $G$, và
$$ \mu \Big( \big\{ y \in \overline{B}(0, \tfrac12) \setminus G : |P_T y - z| < \tfrac\rho2 \big\} \Big) \ge e^{-1} \omega_m \big( \tfrac\rho4 \big)^m . $$ {#eq:vrfd-hole}
Phủ $D \setminus P_T(G)$ bằng các hình tròn này. Theo @thm:ldiff-vitali-lemma, có các hình tròn rời nhau với bán kính $\frac{\rho_i}{2}$ sao cho các hình tròn với bán kính $\frac{5 \rho_i}{2}$ vẫn phủ. Tổng các độ đo của chúng không quá $C \sum_i \rho_i^m$. Theo @eq:vrfd-hole, số này không quá $C \mu(\overline{B}(0, \frac12) \setminus G) \le \frac C\eta E$. Đây là khẳng định 2.

*Bước 4: không có điểm xấu.* Nếu $G = M \cap \overline{B}(0, \frac12)$ thì vế trái của @eq:vrfd-hole bằng $0$. Vậy không có $z \in D$ nào cách $P_T(G)$ một khoảng $\rho > 0$, và $D \subset P_T(G)$. Với $z \in D$, điểm $z + f(z)$ nằm trong $G \subset M$. Ngược lại, $M \cap Z \subset G$ nằm trên đồ thị.
:::

Ta cần hai cận cho $f$. Cho $A = Df(z)$ tại một điểm $z = P_T y$ với $y \in G$ mà ở đó khẳng định 3 đúng, và cho $a_1, a_2, \dots$ là các giá trị kỳ dị của $A$. Mặt phẳng tiếp xúc là $S = \{ v + Av : v \in T \}$. Các mặt phẳng $S$ và $T$ tạo các góc $\arctan a_i$, nên
$$ |P_S - P_T|^2 = 2 \sum_i \frac{a_i^2}{1 + a_i^2} , \qquad |A|^2 \le |P_S - P_T|^2 \le 2 |A|^2 , $$ {#eq:vrfd-slope-tilt}
trong đó cận dưới dùng $a_i \le L \le 1$. Phép chiếu $P_T$ từ đồ thị lên $T$ không làm tăng độ đo. Trên $D \setminus P_T(G)$, ta có $|Df|^2 \le m$. Vậy khẳng định 2 cho
$$ \int_D |Df|^2 \, dz \le E r^m + m \, \mathcal{H}^m(D \setminus P_T(G)) \le C E r^m . $$ {#eq:vrfd-energy}

::: check chk:vrfd-excess
1. Chứng minh của @lem:vrfd-caccioppoli dùng tính gần dừng của $V$ ở chỗ nào?
2. Hai mặt phẳng song song cách nhau một khoảng nhỏ có độ dôi $0$. Với một hình cầu quanh một điểm của một trong hai mặt phẳng, giả thiết nào của @lem:vrfd-flat không đúng, và khẳng định nào sai?
3. Vì sao $\eta$ được chọn trước $\varepsilon_1$ và $\delta$ trong chứng minh của @lem:vrfd-lipschitz-approximation?
:::
