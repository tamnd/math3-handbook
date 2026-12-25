---
title: "Nón Simons có diện tích nhỏ nhất"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/06-scon-simons-cone.md
source_hash: "9588c553"
translator: agent
reviewed_by: ""
---

Cho $n = 2k + 2$, và đặt

$$ E = \{ (x, y) \in \mathbb{R}^{k+1} \times \mathbb{R}^{k+1} : \lvert x \rvert < \lvert y \rvert \} . $$ {#eq:scon-simons-set}

Biên của $E$ là **nón Simons** $\{ \lvert x \rvert = \lvert y \rvert \}$ trên $S^k \times S^k$. Simons chứng minh vào năm 1968 rằng nó ổn định với $k = 3$. Một năm sau, Bombieri, De Giorgi và Giusti chứng minh rằng nó có diện tích nhỏ nhất [@bombieri1969]. Ta trình bày chứng minh của De Philippis và Paolini [@dephilippispaolini2009]; chứng minh này chỉ cần một trường vectơ tường minh.

## Một trường có dấu

Để so sánh các diện tích, ta dùng định lý divergence. Giả sử $\xi$ là một trường các vectơ đơn vị bằng pháp tuyến ngoài của $E$ trên biên. Nếu $\operatorname{div} \xi = 0$, thông lượng của $\xi$ qua biên của $E$ và qua biên của một tập so sánh là như nhau. Thông lượng thứ nhất là diện tích, và thông lượng thứ hai không quá diện tích của tập so sánh. Một trường như vậy được gọi là một dạng định cỡ. Chỉ cần divergence có dấu là đủ, và điều này dễ đạt được hơn.

Một **định cỡ dưới** của một tập mở $E$ là một trường vectơ đơn vị $\xi$ bằng pháp tuyến ngoài trên biên của $E$ và có $\operatorname{div} \xi \le 0$ trong $E$. Với tập trong @eq:scon-simons-set, ta lấy gradient của một hàm bằng $0$ trên nón:

$$ f(x, y) = \frac{\lvert x \rvert^4 - \lvert y \rvert^4}{4}, \qquad \nabla f = \bigl( \lvert x \rvert^2 x, \, - \lvert y \rvert^2 y \bigr), \qquad \xi = \frac{\nabla f}{\lvert \nabla f \rvert} . $$ {#eq:scon-field}

::: lemma lem:scon-subcalibration (Divergence của trường) {lean="none: no tie is planned for this computation"}
Cho $k \ge 1$. Trường $\xi$ thuộc lớp $C^\infty$ trên $\mathbb{R}^{2k+2} \setminus \{0\}$. Với $u = \lvert x \rvert$, $v = \lvert y \rvert$, $s = u^2 + v^2$ và $p = u^2 v^2$, ta có

$$ \lvert \nabla f \rvert^3 \operatorname{div} \xi = (u^2 - v^2) \, s \, \bigl( k s^2 - 3 (k+1) p \bigr) . $$ {#eq:scon-divergence-field}

Nếu $k \ge 3$, thì $\operatorname{div} \xi \le 0$ trong $E$ và $\operatorname{div} \xi \ge 0$ ở nơi $\lvert x \rvert > \lvert y \rvert$. Trên nón bỏ đi $0$, trường $\xi$ là pháp tuyến ngoài của $E$.
:::

::: proof
Ta có $\lvert \nabla f \rvert^2 = u^6 + v^6$, và số này chỉ bằng $0$ tại $0$. Quy tắc đạo hàm của thương cho

$$ \lvert \nabla f \rvert^3 \operatorname{div} \xi = \lvert \nabla f \rvert^2 \, \Delta f - \nabla f \cdot (D^2 f) \nabla f . $$

Divergence của $\lvert x \rvert^2 x$ trong $\mathbb{R}^{k+1}$ là $(k + 3) u^2$, nên $\Delta f = (k+3)(u^2 - v^2)$. Theo hướng bán kính của $x$, đạo hàm bậc hai của $\frac{u^4}{4}$ là $3u^2$, và phần $x$ của $\nabla f$ hướng theo bán kính với độ dài $u^3$. Vậy phần này đóng góp $3 u^2 \cdot u^6 = 3 u^8$, và phần $y$ đóng góp $-3v^8$. Do đó

$$ \lvert \nabla f \rvert^3 \operatorname{div} \xi = (k+3)(u^2 - v^2)(u^6 + v^6) - 3 (u^8 - v^8) . $$

Bây giờ $u^6 + v^6 = s(s^2 - 3p)$ và $u^8 - v^8 = (u^2 - v^2) s (s^2 - 2p)$. Thừa số $(u^2 - v^2) s$ là chung, và phần còn lại là $(k+3)(s^2 - 3p) - 3(s^2 - 2p) = k s^2 - 3(k+1) p$.

Ta có $4p \le s^2$, vì $s^2 - 4p = (u^2 - v^2)^2$. Vậy

$$ k s^2 - 3(k+1) p \ge \frac{k - 3}{4} \, s^2 , $$ {#eq:scon-sign}

và số này ít nhất bằng $0$ với $k \ge 3$. Khi đó $\operatorname{div} \xi$ có dấu của $u^2 - v^2$ hoặc bằng $0$. Trên nón, $\xi = \frac{1}{\sqrt{2} \, u} (x, -y)$ là một vectơ đơn vị trực giao với nón, và nó chỉ về phía $u > v$, ra ngoài $E$.
:::

::: example ex:scon-field-point (Trường tại một điểm)
Cho $k = 3$, $\lvert x \rvert = 2$ và $\lvert y \rvert = 1$. Khi đó $s = 5$, $p = 4$ và $\lvert \nabla f \rvert^2 = 65$. Vế phải của @eq:scon-divergence-field là $3 \cdot 5 \cdot (75 - 48) = 405$. Vậy $\operatorname{div} \xi = 405 / 65^{3/2} = 0.7728$. Tại một điểm có $\lvert x \rvert = 1$ và $\lvert y \rvert = 2$, nó là $-0.7728$.
:::

@fig:scon-field cho thấy trường này trong góc phần tư. Với $k = 3$, cận @eq:scon-sign là $0$, và nó đạt được trên nón. Với $k = 2$, biểu thức trong ngoặc âm ở gần nón, và trường có dấu sai ở đó (@exr:scon-field-fails).

::: figure fig:scon-field {fig=n20-scon-field width=0.7}
Trường $\xi$ với $k = 3$ trong góc phần tư. Trên đường chéo, nó là pháp tuyến ngoài của $E$, miền nằm phía trên đường chéo. Độ đậm của nền cho thấy độ lớn của divergence: nó dương ở phía dưới đường chéo và âm ở phía trên.
:::

## Phép so sánh

::: theorem thm:scon-simons (Bombieri, De Giorgi, Giusti) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $k \ge 3$. Tập $E = \{ \lvert x \rvert < \lvert y \rvert \}$ là một tập cực tiểu hóa chu vi trong $\mathbb{R}^{2k+2}$, và $\operatorname{sing} E = \{0\}$.
:::

::: proof
Cho $W$ là một tập mở bị chặn, và cho $F$ là một tập đo được chỉ khác $E$ trong một tập compact $K \subset W$. Ta chứng minh $P(E; W) \le P(F; W)$, và ta có thể giả sử rằng $P(F; W)$ hữu hạn. Khi đó $F$ có chu vi hữu hạn địa phương.

*Chu vi của $E$.* Ở ngoài $0$, biên của $E$ là trơn, và theo @prop:scon-weight, diện tích của nó trong mỗi hình cầu là hữu hạn. Với $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ và hàm $\zeta_\varepsilon$ dưới đây, ta áp dụng @prop:fper-lipschitz cho $\zeta_\varepsilon X$ rồi cho $\varepsilon \to 0$. Hạng tử chứa $\nabla \zeta_\varepsilon$ không quá $C \varepsilon^{n-1}$. Vậy $E$ có chu vi hữu hạn địa phương, $\lvert D 1_E \rvert$ là độ đo diện tích của nón, và điểm $0$ có độ đo $0$.

*Các thông lượng.* Cho $\eta \in C_c^\infty(W)$ với $0 \le \eta \le 1$ và $\eta = 1$ trong một lân cận của $K$. Với $\varepsilon > 0$ nhỏ, cho $\zeta_\varepsilon$ là một hàm trơn với $0 \le \zeta_\varepsilon \le 1$, $\zeta_\varepsilon = 0$ trong $B(0, \varepsilon)$, $\zeta_\varepsilon = 1$ ở ngoài $B(0, 2\varepsilon)$ và $\lvert \nabla \zeta_\varepsilon \rvert \le \frac{2}{\varepsilon}$. Trường $X = \eta \zeta_\varepsilon \xi$ thuộc lớp $C_c^1$. Ta dùng @eq:fper-normal cho $E$ và cho $F$. Ở ngoài $K$, hai tập trùng nhau, và trong $K$ ta có $\eta = 1$. Vậy

$$ \int \eta \zeta_\varepsilon \, d \lvert D 1_E \rvert - \int X \cdot \nu_F \, d \lvert D 1_F \rvert = \int_{E \setminus F} \operatorname{div}(\zeta_\varepsilon \xi) - \int_{F \setminus E} \operatorname{div}(\zeta_\varepsilon \xi) . $$ {#eq:scon-flux}

Ở vế trái, ta đã dùng $\xi = \nu_E$ trên biên của $E$ bỏ đi $0$. Ở vế phải, $\operatorname{div}(\zeta_\varepsilon \xi) = \zeta_\varepsilon \operatorname{div} \xi + \xi \cdot \nabla \zeta_\varepsilon$. Tích phân của $\lvert \nabla \zeta_\varepsilon \rvert$ không quá $\frac{2}{\varepsilon} \, \omega_n (2 \varepsilon)^n = C \varepsilon^{n-1}$.

Theo @lem:scon-subcalibration, $\operatorname{div} \xi \le 0$ trong $E \setminus F$ và $\operatorname{div} \xi \ge 0$ hầu khắp nơi trong $F \setminus E$. Vậy vế phải của @eq:scon-flux không quá $C \varepsilon^{n-1}$. Vì $X \cdot \nu_F \le \eta$, ta có

$$ \int \eta \zeta_\varepsilon \, d \lvert D 1_E \rvert \le \int \eta \, d \lvert D 1_F \rvert + C \varepsilon^{n-1} . $$

*Giới hạn.* Cho $\varepsilon \to 0$. Vì $\lvert D 1_E \rvert(\{0\}) = 0$, ta được $\int \eta \, d \lvert D 1_E \rvert \le \int \eta \, d \lvert D 1_F \rvert$. Trong tập mở $W \setminus K$, hai độ đo bằng nhau, và $\eta = 1$ trên $K$. Ta cộng $\int_{W \setminus K} (1 - \eta) \, d \lvert D 1_E \rvert$ vào cả hai vế và được $P(E; W) \le P(F; W)$.

*Tập kỳ dị.* Ở ngoài $0$, nón là một siêu mặt trơn với $E$ nằm ở một phía. Giả sử $0$ là một điểm chính quy, với mặt phẳng tiếp xúc $P$. Mỗi tia của nón là một đường cong trong biên xuất phát từ $0$, nên nó nằm trong $P$. Nhưng nón chứa $(e, e')$ và $(e, -e')$ với mọi vectơ đơn vị $e$ và $e'$, và các vectơ này sinh ra $\mathbb{R}^{2k+2}$. Đây là một mâu thuẫn.
:::

Chứng minh xử lý cùng một lúc các tập $F$ nằm trong $E$, nằm ngoài $E$ và hỗn hợp, vì divergence có dấu đúng ở mỗi phía. Nếu chỉ có dấu ở một phía, trường chỉ so sánh $E$ với các tập ở một phía.

::: corollary cor:scon-sharp (Số chiều tám là tốt nhất) {lean="none: Mathlib has no sets of finite perimeter"}
Trong $\mathbb{R}^8$ có một tập cực tiểu hóa chu vi với đúng một điểm kỳ dị. Với mỗi $n \ge 9$, có một tập cực tiểu hóa chu vi trong $\mathbb{R}^n$ mà tập kỳ dị của nó là một không gian con tuyến tính có số chiều $n - 8$. Với $k = 1$ và $k = 2$, tập $E$ không phải là một tập cực tiểu hóa chu vi.
:::

::: proof
Khẳng định thứ nhất là @thm:scon-simons với $k = 3$. Với $n \ge 9$, lấy $E \times \mathbb{R}^{n-8}$ với tập $E$ này. Ta áp dụng @lem:mnsr-product $n - 8$ lần: tập này là một tập cực tiểu hóa, và tập kỳ dị của nó là $\{0\} \times \mathbb{R}^{n-8}$. Với $k = 1, 2$, ta có $n = 4, 6$, và nón không ổn định (@ex:scon-test). Theo @prop:scon-minimizer-stable, $E$ không phải là một tập cực tiểu hóa.
:::

Vậy các khẳng định 2 và 3 của @thm:scon-regularity không thể cải thiện được. Với $n = 8$, tập kỳ dị có thể khác rỗng, và với $n \ge 9$, số chiều của nó có thể là $n - 8$.

## Trở lại với các đường cong

Trường này cũng chứng minh điều mà bảng ở Mục 12.1 gợi ra. Một chứng minh trực tiếp trong mặt phẳng chỉ dùng định lý Gauss.

::: proposition prop:scon-curves (Không đường cong nào thắng đường chéo) {lean="none: Mathlib has no weighted length of curves"}
Cho $k \ge 3$. Mỗi đường cong thuộc lớp $C^1$ từng khúc trong góc phần tư đóng từ $(1, 1)$ tới một điểm của một trong hai trục thỏa mãn $\int_\gamma (uv)^k \, ds \ge \frac{\sqrt2}{2k+1}$.
:::

::: proof
Chi phí là liên tục khi ta xấp xỉ bằng các đường gấp khúc có độ dài hội tụ. Vì vậy cho $\gamma$ là một đường gấp khúc. Chi phí đối xứng theo $u$ và $v$, nên ta có thể lấy đối xứng các phần của $\gamma$ nằm phía trên đường chéo. Khi đó $\gamma$ nằm trong $\{ 0 \le v \le u \}$ và kết thúc tại một điểm $(a, 0)$ với $a \ge 0$. Sau thêm một biến đổi nhỏ, ta có $a > 0$, và $\gamma$ nằm trong $\{ 0 < v < u \}$ trừ hai điểm đầu mút của nó. Ta có thể cắt bỏ các vòng, điều này làm chi phí nhỏ đi, nên $\gamma$ là đơn ánh.

Đường gấp khúc, đoạn thẳng từ $(a, 0)$ tới $0$ và đường chéo bao quanh một miền $D$. Trong mặt phẳng, đặt $Y = (uv)^k (\xi_u, \xi_v)$, trong đó $(\xi_u, \xi_v) = (u^3, -v^3) / \sqrt{u^6 + v^6}$. Theo công thức của divergence trong tọa độ cực ở cả hai thừa số, $\operatorname{div} Y = (uv)^k \operatorname{div} \xi$. Số này ít nhất bằng $0$ trong $D$ theo @lem:scon-subcalibration. Thông lượng hướng ra ngoài của $Y$ là $0$ qua trục, nơi $(uv)^k = 0$. Qua đường chéo, nó là $- \int (uv)^k \, ds = - \frac{\sqrt2}{2k+1}$, vì $(\xi_u, \xi_v)$ là một vectơ đơn vị chỉ vào trong $D$. Qua $\gamma$, nó không quá chi phí của $\gamma$. Tổng là $\int_D \operatorname{div} Y \ge 0$, và đây là khẳng định.
:::

## Các mặt cực tiểu ở cả hai phía

Bombieri, De Giorgi và Giusti dùng các nghiệm chính xác của phương trình mặt cực tiểu. Theo @eq:scon-profile, một siêu mặt cực tiểu có tính đối xứng của nón ứng với một đường cong có $\theta' = k ( \frac{\cos \theta}{v} - \frac{\sin \theta}{u} )$. Ta xuất phát từ điểm $(1, 0)$ của trục theo hướng $\theta = \frac{\pi}{2}$, và đổi tỉ lệ của nghiệm. @fig:scon-foliation cho thấy kết quả với $k = 3$. Trong tính toán, các đường cong không gặp đường chéo, chúng tiến lại gần nó ở vô cực, và chúng lấp đầy hai phía mà không cắt nhau. Nếu điều này đúng với các đường cong chính xác, thì các pháp tuyến đơn vị của mọi mặt này tạo thành một trường có divergence $0$, tức là một dạng định cỡ.

::: figure fig:scon-foliation {fig=n20-scon-foliation width=0.75}
Các đường cong của các siêu mặt cực tiểu trong $\mathbb{R}^8$ ở cả hai phía của nón Simons, với $k = 3$. Mọi đường cong ở một phía là các bản sao đổi tỉ lệ của một đường cong. Một nghiệm số của @eq:scon-profile.
:::

Hardt và Simon chứng minh rằng các mặt trơn như vậy tồn tại ở cả hai phía của mỗi nón cực tiểu hóa có một điểm kỳ dị cô lập [@hardtsimon1985]. Với các mặt này, họ chỉ ra rằng một thay đổi nhỏ của dữ kiện làm mất các điểm kỳ dị trong $\mathbb{R}^8$ (Mục 12.8). Với $k = 1$ và $k = 2$, trong một phép tính, cũng đường cong đó cắt đường chéo nhiều lần. Phần đầu của nó cho các đường cong rẻ hơn trong bảng ở Mục 12.1.

::: check chk:scon-simons-cone
1. Phần nào của chứng minh @thm:scon-simons không còn đúng với $k = 2$?
2. Vì sao điểm $0$ không gây trở ngại cho định lý divergence, mặc dù $\xi$ không có giới hạn ở đó?
3. Tìm $\operatorname{div} \xi$ với $k = 3$ tại một điểm có $\lvert x \rvert = 1$ và $y = 0$.
:::
