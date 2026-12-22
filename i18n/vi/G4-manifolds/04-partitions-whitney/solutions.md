---
title: Lời giải
source: content/G4-manifolds/04-partitions-whitney/solutions.md
source_hash: "9b7ccc82"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pou-bumps
1. Với $p_2(s) = s^4 - 2s^3$ và $p_2'(s) = 4s^3 - 6s^2$, quy tắc của @lem:pou-flat cho $p_3(s) = s^2 (s^4 - 6s^3 + 6s^2) = s^6 - 6s^5 + 6s^4$, có bậc $6$.
2. Thừa số $h(2t + 1)$ bằng $0$ khi $t \le -1/2$ và bằng $1$ khi $t \ge 0$. Thừa số $h(1 - 2t)$ bằng $1$ khi $t \le 0$ và bằng $0$ khi $t \ge 1/2$. Vậy tích là hàm trơn, bằng $0$ ngoài $(-1/2, 1/2)$, và bằng $h(1)^2 = 1$ tại $t = 0$. Với $t \ne 0$, có một thừa số nhỏ hơn $1$, vì $h(s) < 1$ khi $s < 1$. Vậy tích chỉ bằng $1$ tại $t = 0$.
3. Hàm này bằng $1$ ở nơi $\lVert \mathbf{x} \rVert \le 1$, nên nó là hằng gần $\mathbf{0}$. Ở xa $\mathbf{0}$, chuẩn là hàm trơn, và hàm hợp cũng vậy.
:::

::: answer chk:pou-partitions
1. Lấy $\psi_2(x) = h(x + 1/2)$ và $\psi_1(x) = 1 - \psi_2(x) = h(1/2 - x)$, theo $h(t) + h(1 - t) = 1$. Khi đó $\operatorname{supp} \psi_1 = (-\infty, 1/2] \subseteq U_1$ và $\operatorname{supp} \psi_2 = [-1/2, \infty) \subseteq U_2$. Cách chọn $\psi_2(x) = h\big( (x + 1)/2 \big)$ không dùng được: giá $[-1, \infty)$ của nó không nằm trong $U_2$.
2. Lấy các đĩa đóng $K_j = \{ \lVert \mathbf{x} \rVert \le 1 - 1/(j + 1) \}$. Mỗi đĩa là compact, $K_j$ nằm trong đĩa mở bán kính $1 - 1/(j + 2)$, đĩa này nằm trong $\operatorname{int} K_{j+1}$, và hợp của chúng là đĩa mở.
3. Một hàm có giá nằm trong $\{ (1, 0) \}$ thì bằng $0$ ngoài điểm này, nên theo tính liên tục nó bằng $0$ khắp nơi. Khi đó hàm còn lại bằng $1$ tại $(1, 0)$, nên giá của nó chứa $(1, 0)$ và không nằm trong cung. Tập $\{ (1, 0) \}$ không mở, nên phủ này không phải là một phủ mở.
:::

::: answer chk:pou-uses
1. Lấy $\psi(x) = h(3 - 2\lvert x \rvert)$. Nó bằng $1$ khi $\lvert x \rvert \le 1$ và bằng $0$ khi $\lvert x \rvert \ge 3/2$, và nó trơn vì nó là hằng gần $0$. Giá $[-3/2, 3/2]$ của nó nằm trong $(-2, 2)$. Hàm $h(2 - \lvert x \rvert)$ có giá $[-2, 2]$, không nằm trong $(-2, 2)$.
2. Hàm thứ nhất là một hàm vét cạn: $f(x, y) \le c$ cho $\lvert x \rvert \le \sqrt{c}$ và $\lvert y \rvert \le c^{1/4}$, nên tập mức dưới là đóng và bị chặn. Hàm thứ hai thì không: $\{ x^2 \le 1 \}$ là dải $\lvert x \rvert \le 1$, không bị chặn.
3. Nếu $f \le c$ trên $M$, thì $M = f^{-1}\big( (-\infty, c] \big)$ là compact.
:::

::: answer chk:pou-sard
1. Cho $A = \{ \mathbf{a}_1, \mathbf{a}_2, \dots \}$. Cho trước $\varepsilon > 0$, lấy một khối lập phương đóng quanh $\mathbf{a}_j$ có thể tích $\varepsilon / 2^{j+1}$. Các khối lập phương này phủ $A$, và tổng thể tích của chúng là $\varepsilon / 2 < \varepsilon$.
2. $f'(x) = 3x^2 - 3$ triệt tiêu tại $x = \pm 1$, và $f(1) = -2$, $f(-1) = 2$. Các giá trị tới hạn là $\pm 2$.
3. Mọi điểm đều là điểm tới hạn, và giá trị tới hạn duy nhất là hằng số $c$. Tập $\{ c \}$ có độ đo không, như @thm:pou-sard khẳng định. Định lý Sard nói về giá trị tới hạn, không nói về điểm tới hạn.
:::

::: answer chk:pou-whitney
1. Ở đây $n = 1$ và $k = 2$, nên ánh xạ đi vào $\mathbb{R}^4$. Các bản đồ là $\varphi_N(x, y) = x/(1 - y)$ và $\varphi_S(x, y) = x/(1 + y)$. Với $V_N = \{ y < 1/2 \}$ và $V_S = \{ y > -1/2 \}$, lấy $\rho_N = h(3 - 4y)$ và $\rho_S = h(3 + 4y)$. Khi đó $F = (\rho_N \varphi_N, \ \rho_S \varphi_S, \ \rho_N, \ \rho_S)$, trong đó $\rho_N \varphi_N$ được hiểu là bằng $0$ tại cực bắc.
2. Phép chiếu dọc theo một vectơ đơn vị $\mathbf{a} = (a_1, a_2, a_3)$ xuống $\mathbf{a}^\perp$ có hạt nhân $\mathbb{R}\mathbf{a}$. Nếu $a_3 \ne 0$, hạt nhân chỉ gặp mặt phẳng $z = 0$ tại $\mathbf{0}$, nên phép chiếu là đơn ánh trên mặt phẳng này và là một phép nhúng của đường tròn. Nếu $a_3 = 0$, đường tròn bị biến thành một đoạn thẳng: ánh xạ là hai đối một, và nó không phải là phép dìm tại hai điểm có tiếp tuyến $\pm \mathbf{a}$. Vậy các phép chiếu đơn ánh và các phép chiếu là phép dìm là như nhau, đó là các phép chiếu với $a_3 \ne 0$.
3. $G(1, 0, 0) = (1, 0, 0, 0)$, $G(0, 1, 0) = (-1, 0, 0, 0)$ và $G(0, 0, 1) = \mathbf{0}$.
:::

::: answer chk:pou-transversality
1. Đường cong thứ nhất gặp trục $x$ tại $t = 0$ và $t = \pm 1$, với các vận tốc $(1, -1)$ và $(1, 2)$. Các vận tốc này không nằm trên trục, nên cùng với trục chúng sinh ra $\mathbb{R}^2$, và ánh xạ là hoành. Parabol gặp trục tại $t = 0$ với vận tốc $(1, 0)$, vectơ này nằm trên trục. Vậy nó không hoành.
2. $S^2 \cap Z = \{ (0, 0, \pm 1) \}$. Tại các điểm này, $T S^2$ là mặt phẳng $xy$ và $TZ$ là trục $z$, và tổng của chúng là $\mathbb{R}^3$.
3. Khi chúng khác nhau. Hai mặt phẳng khác nhau đi qua $\mathbf{0}$ sinh ra $\mathbb{R}^3$, còn một mặt phẳng cộng với chính nó chỉ cho lại mặt phẳng đó.
:::

::: answer chk:pou-degree-mod-2
1. Ánh xạ xuyên tâm đối là một vi phôi, nên mỗi giá trị là chính quy với một nghịch ảnh, và $\deg_2 = 1$.
2. Các nghiệm của $2\theta \equiv \pi \pmod{2\pi}$ là $\theta = \pi/2$ và $\theta = 3\pi/2$. Có hai nghiệm, một số chẵn, phù hợp với $\deg_2 = 0$.
3. Cả hai đều giữ cố định $\mathbf{0}$. Một phép quay với góc không phải là bội của $2\pi$ không giữ cố định điểm nào khác.
:::

::: answer chk:pou-link-g3
1. Nó có $4$ đỉnh, $6$ cạnh và $4$ tam giác, nên $V - E + F = 2$.
2. Mỗi tam giác có $3$ cạnh, và mỗi cạnh nằm trong $2$ tam giác, nên $E = 3F/2 = 27$. Hoặc đếm $9$ cạnh ngang, $9$ cạnh dọc và $9$ cạnh chéo của lưới.
3. Có. Ánh xạ $t$ là một đồng phôi, vì ánh xạ ngược của nó đưa một điểm của đường tròn tới điểm mà tia đi qua điểm đó cắt hình vuông. Trên cạnh $x = 1$, $t(1, s) = (1, s)/\sqrt{1 + s^2}$ mở rộng được lên cả đường thẳng $x = 1$, và vận tốc của nó khác $\mathbf{0}$: góc của nó là $\arctan s$, có đạo hàm $1/(1 + s^2) > 0$. Các cạnh khác suy ra theo tính đối xứng.
:::

## Bài tập

::: solution exr:pou-flat-bump
Tích của hai hàm trơn là hàm trơn. Với $0 < t < 1$, cả hai thừa số đều dương, và
$$ f(t) = \exp\Big( -\frac{1}{t} - \frac{1}{1 - t} \Big) = \exp\Big( -\frac{1}{t(1 - t)} \Big) . $$
Ngoài $(0, 1)$, có một thừa số bằng $0$. Số mũ lớn nhất ở nơi $t(1 - t)$ lớn nhất, tức là tại $t = 1/2$. Vậy giá trị lớn nhất là $f(1/2) = e^{-4} \approx 0.0183$.
:::

::: solution exr:pou-line-partition
Hàm $S$ trơn và tăng, bằng $0$ khi $x \le -1/4$ và bằng $1$ khi $x \ge 1/4$. Vậy $\psi_k \ge 0$. Nếu $x \le k - 3/4$, cả hai số hạng của $\psi_k(x)$ đều bằng $0$, và nếu $x \ge k + 3/4$, cả hai đều bằng $1$. Vậy $\operatorname{supp} \psi_k \subseteq [k - 3/4, k + 3/4] \subseteq U_k$. Mỗi điểm nằm trong nhiều nhất hai khoảng như vậy, nên họ này hữu hạn địa phương. Với $x$ cố định và $N$ lớn, các số hạng của tổng triệt tiêu lẫn nhau:
$$ \sum_{k = -N}^{N} \psi_k(x) = S(x + N + 1/2) - S(x - N - 1/2) = 1 - 0 = 1 . $$
Hàm $\psi_k$ bằng $1$ khi $S(x - k + 1/2) = 1$ và $S(x - k - 1/2) = 0$, tức là trên $[k - 1/4, k + 1/4]$.
:::

::: solution exr:pou-cube-map
Theo góc, $F$ là $\theta \mapsto 3\theta$. Các nghịch ảnh của $w = e^{i\phi}$ là $e^{i(\phi + 2\pi j)/3}$ với $j = 0, 1, 2$. Đạo hàm bằng $3 \ne 0$, nên mỗi điểm là chính quy. Vậy $\deg_2 F = 1$, và số đếm có dấu là $3$. Ánh xạ $G$ là $\theta \mapsto -3\theta$. Các nghịch ảnh của $w$ là $e^{-i(\phi + 2\pi j)/3}$, cũng là ba điểm chính quy, nhưng mỗi điểm mang dấu $-1$. Vậy $\deg_2 G = 1$, và số đếm có dấu là $-3$.
:::

::: solution exr:pou-height-squared
Vi phân của $f$ tại $\mathbf{p}$ là thu hẹp của $\mathbf{v} \mapsto 2z v_3$ lên $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp$. Nó bằng $0$ khi $z = 0$, và với $z \ne 0$ nó bằng $0$ khi $\mathbf{p}^\perp$ là mặt phẳng $xy$, tức là tại hai cực. Vậy các điểm tới hạn là đường xích đạo và hai cực, và các giá trị tới hạn là $0$ và $1$.

Với $c < 0$ và $c > 1$, tập mức là tập rỗng. Với $c = 0$, nó là đường xích đạo. Với $0 < c < 1$, nó là hai đường tròn $z = \pm \sqrt{c}$, một tập mức chính quy. Với $c = 1$, nó là hai cực. Cả năm tập đều là đa tạp con trơn. Định lý tập mức chính quy chỉ cho trường hợp $0 < c < 1$; tại $c = 1$ tập này có số chiều $0$, không phải $1$, và tại $c = 0$ không có định lý nào dự đoán được đường tròn.
:::

::: solution exr:pou-graph-null
Cho $\varepsilon > 0$. Vì $f$ liên tục đều, có một số nguyên $N \ge 1/\varepsilon$ sao cho $\lvert f(x) - f(y) \rvert \le \varepsilon$ khi $\lvert x - y \rvert \le 1/N$. Trên mỗi khoảng $[j/N, (j + 1)/N]$, đồ thị nằm trong một hình chữ nhật có chiều rộng $1/N$ và chiều cao $2\varepsilon$. Hình chữ nhật này được phủ bởi $2\varepsilon N + 2$ hình vuông đóng có cạnh $1/N$. Vậy đồ thị được phủ bởi các hình vuông có tổng diện tích nhiều nhất là $N (2\varepsilon N + 2)/N^2 = 2\varepsilon + 2/N \le 4\varepsilon$. Với một hàm trên $\mathbb{R}$, đồ thị là hợp của các đồ thị trên các khoảng $[k, k + 1]$, $k \in \mathbb{Z}$, và một hợp đếm được của các tập có độ đo không thì có độ đo không.
:::

::: solution exr:pou-proper-maps
Ánh xạ $x \mapsto x^2$ là riêng: nghịch ảnh của một tập compact $K \subseteq [-c, c]$ là tập đóng và nằm trong $[-\sqrt{c}, \sqrt{c}]$. Nó là một hàm vét cạn, theo cùng đánh giá đó. Ánh xạ $x \mapsto e^x$ không riêng, vì nghịch ảnh của $[0, 1]$ là $(-\infty, 0]$, và vì cùng lý do đó nó không phải là hàm vét cạn. Phép bao hàm của $S^1$ là riêng, vì $K \cap S^1$ là một tập con đóng của tập compact $S^1$. Phép chiếu không riêng, vì nghịch ảnh của $\{ 0 \}$ là trục $y$.

Một hàm vét cạn $f \colon M \to \mathbb{R}$ luôn là riêng, vì $f^{-1}([a, b])$ là một tập con đóng của tập compact $f^{-1}\big( (-\infty, b] \big)$. Chiều ngược lại sai: $x \mapsto -x^2$ là riêng nhưng không phải là hàm vét cạn.
:::

::: solution exr:pou-homotopy-relation
Phản xạ: $H(p, t) = F(p)$. Đối xứng: nếu $H$ đi từ $F$ tới $G$, thì $(p, t) \mapsto H(p, 1 - t)$ đi từ $G$ tới $F$. Bắc cầu: cho $H$ đi từ $F$ tới $G$ và $H'$ đi từ $G$ tới $K$, và làm cho cả hai là dừng như trong @sec:pou-transversality, sao cho $H(p, t) = G(p)$ khi $t \ge 2/3$ và $H'(p, t) = G(p)$ khi $t \le 1/3$. Đặt
$$ L(p, t) = H(p, 2t) \ \text{ với } t \le 1/2 , \qquad L(p, t) = H'(p, 2t - 1) \ \text{ với } t \ge 1/2 . $$
Với $1/3 < t < 2/3$, cả hai công thức đều cho $G(p)$. Vậy $L = G \circ \mathrm{pr}_1$ trên tập mở $M \times (1/3, 2/3)$, và $L$ trơn trên mỗi tập trong ba tập mở $t < 1/2$, $t > 1/2$ và $1/3 < t < 2/3$, ba tập này phủ $M \times \mathbb{R}$. Nó đi từ $F$ tới $K$.
:::

::: solution exr:pou-veronese
1. Nếu $V(\mathbf{p}) = V(\mathbf{q})$, các bình phương cho $q_i = \varepsilon_i p_i$ với $\varepsilon_i = \pm 1$. Các tích cho $p_i p_j = \varepsilon_i \varepsilon_j p_i p_j$, nên $\varepsilon_i = \varepsilon_j$ mỗi khi $p_i p_j \ne 0$. Vậy các tọa độ khác không đều đổi theo cùng một dấu $\varepsilon$, và $\mathbf{q} = \varepsilon \mathbf{p}$. Chiều ngược lại là rõ ràng, vì $V$ là bậc hai.
2. Sáu tọa độ của $V(\mathbf{p})$ là các phần tử của ma trận đối xứng $\mathbf{p}\mathbf{p}^{\mathsf T}$, nên $dV_{\mathbf{p}}(\mathbf{v})$ chứa các phần tử của $\mathbf{v}\mathbf{p}^{\mathsf T} + \mathbf{p}\mathbf{v}^{\mathsf T}$. Nếu ma trận này bằng $0$ với một $\mathbf{v} \perp \mathbf{p}$ nào đó, ta áp dụng nó vào $\mathbf{p}$: kết quả là $\mathbf{v} \lVert \mathbf{p} \rVert^2 + \mathbf{p} \langle \mathbf{v}, \mathbf{p} \rangle = \mathbf{v}$, nên $\mathbf{v} = \mathbf{0}$.
3. Vì $V(-\mathbf{p}) = V(\mathbf{p})$, ta có $V = W \circ \pi$ với một ánh xạ $W \colon \mathbb{R}P^2 \to \mathbb{R}^6$. Như trong chứng minh của @prop:pou-rp2-r4, $\pi$ là một vi phôi địa phương, nên $W$ trơn và có vi phân đơn ánh, theo phần 2. Theo phần 1, $W$ là đơn ánh. Một ánh xạ liên tục đơn ánh từ không gian compact $\mathbb{R}P^2$ là một đồng phôi lên ảnh của nó (@thm:tcpt-homeomorphism). Vậy $W$ là một phép nhúng trơn. Ảnh của nó nằm trong siêu phẳng $u_1 + u_2 + u_3 = 1$, nên $\mathbb{R}P^2$ cũng nhúng được vào $\mathbb{R}^5$.
:::

::: solution exr:pou-degree-powers
Với $k \ne 0$, mỗi giá trị có $\lvert k \rvert$ nghịch ảnh, tất cả đều chính quy, còn $F_0$ là hằng. Vậy $\deg_2 F_k = k \bmod 2$. Khi đó $\deg_2 F_2 = 0 \ne 1 = \deg_2 \mathrm{id}$ và $\deg_2 F_3 = 1 \ne 0$, bậc của một ánh xạ hằng, và @thm:pou-mod2-degree cho hai khẳng định. Các ánh xạ $F_3$ và $\mathrm{id}$ đều có $\deg_2 = 1$, nên $\deg_2$ không phân biệt được chúng. Số đếm có dấu của chúng là $3$ và $1$, và bậc nguyên của Chương 10 chỉ ra rằng chúng không đồng luân.
:::

::: solution exr:pou-torus-curves
Vận tốc là $\gamma_k'(t) = (i e^{it}, \ ik e^{ikt})$, và tại một điểm $(z, 1)$ của $Z$, không gian tiếp xúc của $Z$ là $T_z S^1 \times \{ 0 \}$. Tổng $T Z + \mathbb{R} \gamma_k'$ là toàn bộ $T T^2$ đúng khi thành phần thứ hai $ik e^{ikt}$ khác $0$, tức là khi $k \ne 0$. Với $k = 0$, đường cong nằm trong $Z$, và nó không hoành. Với $k \ne 0$, $\gamma_k^{-1}(Z) = \{ t : e^{ikt} = 1 \}$ gồm $\lvert k \rvert$ góc $2\pi j/\lvert k \rvert$, $j = 0, \dots, \lvert k \rvert - 1$.
:::

::: solution exr:pou-compute
1. Phép thử của gói cho các tỉ lệ $0.3821$, $0.2050$ và $0.1067$. Hai dải có bề rộng $2\varepsilon$ quanh các đường cong có độ dài $L$ có diện tích xấp xỉ $4\varepsilon L$, nên tỉ lệ xấp xỉ $4\varepsilon L/(4\pi) = \varepsilon L/\pi$. Từ đó $L \approx 12.0$, $12.9$ và $13.4$. Ước lượng tốt dần khi $\varepsilon$ nhỏ đi, vì các dải rộng chồng lên nhau. Độ dài của đường cong các vectơ tiếp tuyến đơn vị là độ cong toàn phần $\int \kappa \lVert \gamma' \rVert \, dt \approx 13.95$. Tỉ lệ dần về $0$ cùng với $\varepsilon$, như phải xảy ra với một tập có độ đo không.
2. Phép thử với $600$ điểm trên đường cong và $200$ hướng ngẫu nhiên tìm được $3$ điểm bắt chéo $65$ lần, $4$ điểm bắt chéo $58$ lần, $5$ điểm bắt chéo $39$ lần, $6$ điểm bắt chéo $34$ lần và $7$ điểm bắt chéo $4$ lần. Số nhỏ nhất là $3$. Một hình chiếu không có điểm bắt chéo nào sẽ là một đường tròn nhúng trong mặt phẳng, và khi đó có thể đẩy nút về đường tròn này. Lý thuyết nút chỉ ra rằng nút ba lá thực sự là một nút, và mỗi hình chiếu của nó có ít nhất $3$ điểm bắt chéo.
3. Các giá trị tới hạn của `Folded` xấp xỉ $0.677$, $2.464$, $3.819$ và $5.606$. Các giá trị trong $(0.677, 2.464)$ và $(3.819, 5.606)$, chẳng hạn $y = 1.5$, có $3$ nghịch ảnh, còn các giá trị chính quy khác, chẳng hạn $y = 3$, có $1$ nghịch ảnh. Trong cả hai trường hợp, số đếm có dấu là $1$.
:::

::: solution exr:pou-lean
Bổ đề áp dụng được với $\mathbb{R}$ làm mô hình của chính nó.

```lean
open Manifold Set ContDiff in
example {s t : Set ℝ} (hs : IsClosed s) (ht : IsClosed t) (hd : Disjoint s t) :
    ∃ f : C^∞⟮𝓘(ℝ, ℝ), ℝ; 𝓘(ℝ, ℝ), ℝ⟯, EqOn f 0 s ∧ EqOn f 1 t ∧ ∀ x, f x ∈ Icc 0 1 :=
  exists_contMDiffMap_zero_one_of_isClosed 𝓘(ℝ, ℝ) hs ht hd
```

Chứng minh trong Mathlib dựng hàm này từ một phân hoạch đơn vị trơn phụ thuộc phủ của $\mathbb{R}$ bởi phần bù của $s$ và $t$, như trong chứng minh của @prop:pou-cutoff.
:::

::: solution exr:pou-sard-line
Cho $\varepsilon > 0$. Đạo hàm $f'$ liên tục đều trên $[0, 1]$, nên có một số nguyên $N$ với $\lvert f'(x) - f'(y) \rvert < \varepsilon$ khi $\lvert x - y \rvert \le 1/N$. Chia $[0, 1]$ thành các khoảng $I_j = [j/N, (j + 1)/N]$. Nếu $I_j$ chứa một điểm tới hạn $c$, thì $\lvert f' \rvert = \lvert f' - f'(c) \rvert < \varepsilon$ trên $I_j$. Khi đó, theo định lý giá trị trung bình, $f(I_j)$ là một khoảng có độ dài nhiều nhất là $\varepsilon/N$. Các khoảng này phủ $f(C)$, và tổng độ dài của chúng nhiều nhất là $N \cdot \varepsilon/N = \varepsilon$. Vậy $f(C)$ có độ đo không. Các giá trị tới hạn của $f$ trên $\mathbb{R}$ là hợp của các tập $f(C \cap [k, k + 1])$, $k \in \mathbb{Z}$, và các tập này có độ đo không theo cùng lập luận.
:::

::: solution exr:pou-algebra
1. Trong bản đồ $z$, $F = p$ là hàm chỉnh hình, và khi xem như một ánh xạ của $\mathbb{R}^2$, định thức Jacobi của nó là $\lvert p'(z) \rvert^2$. Vậy các điểm tới hạn trong $\mathbb{C}$ là các nghiệm của $p'$, và chúng chỉ có hữu hạn. Với $w = 1/z$, $F$ có dạng $w \mapsto 1/p(1/w) = w^d/(a_d + a_{d-1} w + \dots + a_0 w^d)$ gần $w = 0$, điều này thêm vào nhiều nhất là điểm $\infty$. Các bản đồ chiếu nổi khác $z$ và $1/z$ nhiều nhất là một phép liên hợp phức, và phép này không làm thay đổi các điểm tới hạn.
2. Các giá trị tới hạn tạo thành một tập hữu hạn, và $S^2$ bỏ đi một tập hữu hạn là liên thông. Theo @lem:pou-stack, số $\# F^{-1}(y)$ là hằng gần mỗi giá trị chính quy. Một hàm hằng địa phương trên một tập liên thông là hằng.
3. Nếu hằng số đó bằng $0$, thì $F(S^2)$ sẽ nằm trong tập hữu hạn các giá trị tới hạn. Nhưng $F(S^2)$ liên thông, và $p$ không là hằng, nên $F(S^2)$ là vô hạn. Vậy hằng số đó dương, mỗi giá trị chính quy nằm trong ảnh, và mỗi giá trị tới hạn nằm trong ảnh theo định nghĩa. Vậy $F$ là toàn ánh. Vì $F^{-1}(\infty) = \{ \infty \}$, giá trị $0$ bằng $p(z)$ với một $z \in \mathbb{C}$ nào đó.
:::

::: solution exr:pou-perron
1. Dời một điểm trong về $\mathbf{0}$, sao cho $B_r \subseteq K \subseteq B_R$. Đặt $\mu(\mathbf{x}) = \inf \{ s > 0 : \mathbf{x} \in sK \}$. Tính lồi cho $\mu(\mathbf{x} + \mathbf{y}) \le \mu(\mathbf{x}) + \mu(\mathbf{y})$, và $\lVert \mathbf{x} \rVert/R \le \mu(\mathbf{x}) \le \lVert \mathbf{x} \rVert/r$. Vậy $\lvert \mu(\mathbf{x}) - \mu(\mathbf{y}) \rvert \le \lVert \mathbf{x} - \mathbf{y} \rVert/r$, và $\mu$ liên tục. Vì $K$ đóng, $K = \{ \mu \le 1 \}$. Ánh xạ $\Phi(\mathbf{x}) = \mu(\mathbf{x}) \mathbf{x}/\lVert \mathbf{x} \rVert$, với $\Phi(\mathbf{0}) = \mathbf{0}$, liên tục nhờ các cận ở trên, và nó biến $K$ lên $\bar{B}^k$ với ánh xạ ngược $\mathbf{y} \mapsto \lVert \mathbf{y} \rVert \mathbf{y}/\mu(\mathbf{y})$. Nếu $g \colon K \to K$ liên tục, thì $\Phi \circ g \circ \Phi^{-1}$ có một điểm bất động theo @thm:pou-brouwer, và ảnh của điểm đó qua $\Phi^{-1}$ là một điểm bất động của $g$.
2. Đơn hình $\Delta$ compact và lồi trong siêu phẳng $\sum_i x_i = 1$, một bản sao của $\mathbb{R}^{n-1}$, và $(1/n, \dots, 1/n)$ là một điểm trong của nó trong siêu phẳng này. Với $\mathbf{x} \in \Delta$, các phần tử của $A\mathbf{x}$ đều dương, vì $\mathbf{x} \ge \mathbf{0}$ và $\mathbf{x} \ne \mathbf{0}$. Vậy $T(\mathbf{x}) = A\mathbf{x}/\sum_i (A\mathbf{x})_i$ là một ánh xạ liên tục $\Delta \to \Delta$. Một điểm bất động thỏa mãn $A\mathbf{x} = \lambda \mathbf{x}$ với $\lambda = \sum_i (A\mathbf{x})_i > 0$, và $\mathbf{x} = A\mathbf{x}/\lambda$ có các phần tử dương.
:::

::: solution exr:pou-intersection-mod-2
1. Theo @prop:pou-transversality, $F^{-1}(Z)$ là một đa tạp con nhúng của $M$ có đối chiều $\dim N - \dim Z = \dim M$, nên các điểm của nó là cô lập. Nó đóng trong tập compact $M$, vì $Z$ đóng, nên nó hữu hạn.
2. Lấy một đồng luân $H$ từ $F$ tới $G$ dừng gần hai đầu. Trên $M \times (-\infty, 1/3)$, nó là $F \circ \mathrm{pr}_1$, ánh xạ này hoành với $Z$, và tương tự gần $t = 1$. Theo dạng tương đối của phần 3 của @prop:pou-approximation, dạng này chỉ thay đổi $H$ ở xa hai đầu đó, ta có thể giả sử $H \pitchfork Z$ [@guillemin1974, Chapter 2]. Khi đó $W = H^{-1}(Z)$ là một đa tạp con $1$ chiều của $M \times \mathbb{R}$, bằng $F^{-1}(Z) \times \mathbb{R}$ khi $t < 1/3$ và bằng $G^{-1}(Z) \times \mathbb{R}$ khi $t > 2/3$. Vậy $W \cap (M \times [0, 1])$ là một đa tạp $1$ chiều compact có biên $F^{-1}(Z) \times \{ 0 \} \cup G^{-1}(Z) \times \{ 1 \}$. Theo @prop:pou-one-manifolds, biên của nó có một số chẵn điểm, nên $I_2(F, Z) = I_2(G, Z)$.
3. Đường cong $\gamma_1$ hoành với $Z$, và $\gamma_1^{-1}(Z)$ có một điểm, nên $I_2(\gamma_1, Z) = 1$. Một ánh xạ hằng có giá trị nằm ngoài $Z$ thì hoành với $Z$ và không có điểm nào, nên $I_2$ của nó bằng $0$. Mọi ánh xạ hằng đều đồng luân với nhau, vì $T^2$ liên thông, nên $\gamma_1$ không đồng luân với ánh xạ nào trong số đó.
:::

::: solution exr:pou-sard-paper
Sard xét các ánh xạ thuộc lớp $C^q$ từ một tập mở của $\mathbb{R}^m$ vào $\mathbb{R}^n$, và tập các điểm mà tại đó hạng của ma trận Jacobi nhỏ hơn $n$. Định lý của ông nói rằng ảnh của tập này có độ đo không khi $q \ge m - n + 1$, và khi $q \ge 1$ nếu $m < n$. Với $q$ nhỏ hơn, phát biểu này sai. Ông dẫn ví dụ năm 1935 của Whitney [@whitney1935b] về một hàm thuộc lớp $C^1$ trên mặt phẳng không là hằng trên một cung liên thông gồm các điểm tới hạn. Trường hợp $n = 1$ đã được A. P. Morse chứng minh trước đó, và Sard mở rộng nó cho mọi $n$.
:::

::: solution exr:pou-brouwer-paper
Brouwer làm việc với các ánh xạ liên tục giữa các đa tạp đóng có cùng số chiều $n$, được chia thành các đơn hình. Ông thay một ánh xạ bằng một xấp xỉ đơn hình, ánh xạ này biến mỗi đơn hình nhỏ một cách tuyến tính lên một đơn hình, rồi đếm, kèm dấu theo định hướng, các đơn hình phủ một đơn hình được chọn của đích. Ông chứng minh rằng số đếm này không phụ thuộc vào các lựa chọn, và không thay đổi qua một biến dạng liên tục của ánh xạ. Số này là bậc. Trong các ứng dụng, ông chứng minh rằng mỗi ánh xạ liên tục từ một quả cầu $n$ chiều vào chính nó có một điểm bất động. Một ánh xạ của mặt cầu $S^n$ không có điểm bất động thì đồng luân với ánh xạ xuyên tâm đối, nên nó có bậc $(-1)^{n+1}$. Một ánh xạ của quả cầu không có điểm bất động sẽ cho một ánh xạ như vậy của mặt cầu, nhưng có bậc $0$. Chứng minh của @thm:pou-brouwer xấp xỉ ánh xạ liên tục bằng các đa thức và dùng các ánh xạ trơn cùng bậc modulo $2$; Brouwer xấp xỉ bằng các ánh xạ tuyến tính trên từng đơn hình, và ông cần bậc nguyên.
:::
