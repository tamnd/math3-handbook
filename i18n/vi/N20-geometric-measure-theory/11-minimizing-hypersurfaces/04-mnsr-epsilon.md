---
title: "Độ dôi nhỏ kéo theo tính trơn"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/04-mnsr-epsilon.md
source_hash: "36a80889"
translator: agent
reviewed_by: ""
---

Khi nào thì biên của một tập cực tiểu hóa ở gần một điểm là đồ thị của một hàm Lipschitz? Chương 10 có một câu trả lời cho varifold: định lý Allard. Nó đòi hỏi một độ dôi nghiêng nhỏ và một khối lượng gần bằng diện tích của một mặt phẳng. Với một tập cực tiểu hóa, điều kiện thứ hai suy ra từ điều kiện thứ nhất, nếu ta đo độ nghiêng bằng pháp tuyến.

::: definition def:mnsr-regular (Điểm chính quy và điểm kỳ dị) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong $U$. Một điểm $x \in U \cap \partial E$ là *chính quy* nếu nó có một lân cận mà trong đó $\partial E$ là một siêu mặt lớp $C^\infty$ và $E$ là một phía của siêu mặt này. Các điểm chính quy tạo thành tập $\operatorname{reg}(E)$. **Tập kỳ dị của một tập cực tiểu hóa** $E$ là
$$ \operatorname{sing}(E) = (U \cap \partial E) \setminus \operatorname{reg}(E) . $$ {#eq:mnsr-singular-set}
:::

Tập $\operatorname{reg}(E)$ là mở trong $U \cap \partial E$, nên $\operatorname{sing}(E)$ là đóng trong $U$. Theo @thm:mnsr-lipschitz-smooth, để một điểm $x$ là chính quy, chỉ cần ở gần $x$, $\partial E$ là một siêu mặt lớp $C^1$, hoặc là đồ thị của một hàm Lipschitz theo một hướng nào đó.

## Biên là một varifold dừng

::: lemma lem:mnsr-varifold (Varifold của một tập cực tiểu hóa) {lean="none: Mathlib has no varifolds"}
Cho $E$ là một tập cực tiểu hóa trong $U$. Khi đó $V_E = \mathbf{v}(\partial^*E)$ là một varifold nguyên với số bội $1$ trong $U$. Độ đo trọng lượng của nó là $|D1_E|$, với giá $U \cap \partial E$, và nó là dừng.
:::

::: proof
Theo @thm:fper-degiorgi, tập $\partial^*E$ là $(n-1)$-khả trường, và $|D1_E| = \mathcal{H}^{n-1} \llcorner \partial^*E$ hữu hạn trên các tập con compact của $U$. Đây là khẳng định thứ nhất, và @eq:mnsr-boundary cho giá.

Cho $X \in C_c^1(U; \mathbb{R}^n)$ với giá nằm trong tập compact $K$, và cho $\varphi_t(x) = x + t X(x)$ như trong @thm:vrfd-first-variation. Đặt $F = \varphi_t(E)$. Các tập $E$ và $F$ trùng nhau ở ngoài $K$. Nếu các hàm $u_h$ xấp xỉ $1_E$ như trong @thm:fper-approximation trong một tập mở $W$ với $K \subset W \Subset U$, thì $u_h \circ \varphi_t^{-1} \to 1_F$ với các biến phân toàn phần bị chặn. Vậy $F$ có chu vi hữu hạn trong $W$, và nó là một tập so sánh. Ánh xạ $\varphi_t$ và nghịch đảo của nó là Lipschitz trên $K$. Vậy một điểm có mật độ $0$ đối với $E$ khi và chỉ khi ảnh của nó có mật độ $0$ đối với $F$, và điều tương tự đúng với các phần bù. Do đó $\varphi_t(U \cap \partial^eE) = U \cap \partial^eF$. Theo @thm:fper-federer, $\partial^*F = \varphi_t(\partial^*E)$ sai khác một tập có độ đo $\mathcal{H}^{n-1}$ bằng không, và @prop:vrfd-image cho $(\varphi_t)_\# V_E = V_F$. Bây giờ ta có
$$ \lVert (\varphi_t)_\# V_E \rVert(K) = P(F; K) \ge P(E; K) = \lVert V_E \rVert(K) \qquad \text{với mọi giá trị nhỏ của } |t| . $$ {#eq:mnsr-stationary}
Vế trái có cực tiểu tại $t = 0$, nên đạo hàm $\delta V_E(X)$ của nó bằng $0$.
:::

Ta chỉ dùng các tập so sánh $\varphi_t(E)$. Một nhát cắt qua một góc không có dạng này. Vậy một biên dừng không nhất thiết là biên của một tập cực tiểu hóa: với chữ thập của @ex:mnsr-cross, varifold là dừng theo @ex:vrfd-rays.

## Hai loại độ dôi

Cho $E$ là một tập cực tiểu hóa trong $U$, cho $B(x, r) \Subset U$, và cho $\nu$ là một vectơ đơn vị. *Độ dôi có định hướng* là
$$ \mathbf{e}(E; x, r, \nu) = r^{1-n} \int_{B(x, r)} |\nu_E - \nu|^2 \, d|D1_E| . $$ {#eq:mnsr-excess}
Nó không thay đổi qua các phép vị tự: $\mathbf{e}(E_{x,r}; 0, 1, \nu) = \mathbf{e}(E; x, r, \nu)$. Hãy so sánh nó với độ dôi nghiêng của @def:vrfd-excess. Với các mặt phẳng $S = \nu_E^\perp$ và $T = \nu^\perp$ và với $c = \nu_E \cdot \nu$, ta có $P_S - P_T = \nu \nu^T - \nu_E \nu_E^T$, và
$$ |P_S - P_T|^2 = 2 (1 - c^2) = (1 + c) \, |\nu_E - \nu|^2 \le 2 |\nu_E - \nu|^2 . $$ {#eq:mnsr-tilt}
Theo chiều ngược lại thì không có cận nào. Với $\nu_E = -\nu$, vế trái là $0$ còn $|\nu_E - \nu|^2 = 4$. Tấm $\{ 0 < x_n < d \}$ có độ dôi nghiêng $0$ trong mỗi hình cầu, và với $r \gg d$, varifold của nó có khối lượng gần bằng khối lượng của hai mặt phẳng. Độ dôi có định hướng nhìn thấy rằng hai pháp tuyến ngược nhau. Vậy một độ dôi có định hướng nhỏ loại trừ tấm này, và nó cũng loại trừ một khối lượng sai.

::: lemma lem:mnsr-mass (Độ dôi nhỏ quyết định khối lượng) {lean="none: Mathlib has no sets of finite perimeter"}
Với mỗi $\delta > 0$, có một $\varepsilon > 0$ chỉ phụ thuộc vào $n$ và $\delta$ với tính chất sau. Cho $E$ là một tập cực tiểu hóa trong $B(x, r)$ với $x \in \partial E$ và $\mathbf{e}(E; x, r, \nu) \le \varepsilon$ với một vectơ đơn vị $\nu$ nào đó. Khi đó $P(E; B(x, \frac r2)) \le (1 + \delta) \, \omega_{n-1} (\frac r2)^{n-1}$.
:::

::: proof
Ta có thể lấy $x = 0$ và $r = 1$ và, sau một phép quay, luôn cùng một $\nu$. Giả sử khẳng định sai với một $\delta$ nào đó. Khi đó có các tập cực tiểu hóa $E_j$ trong $B = B(0, 1)$ với $0 \in \partial E_j$ và
$$ \int_B |\nu_{E_j} - \nu|^2 \, d|D1_{E_j}| \le \tfrac1j , \qquad P(E_j; B(0, \tfrac12)) > (1 + \delta) \, \omega_{n-1} 2^{1-n} . $$
Theo @thm:mnsr-compactness, một dãy con hội tụ tới một tập cực tiểu hóa $E$ trong $B$, với $0 \in \partial E$. Cho $\varphi \in C_c(B)$ và $\varphi \ge 0$. Vì $D1_E = -\nu_E |D1_E|$, ta có
$$ \int \varphi \, |\nu_E - \nu|^2 \, d|D1_E| = 2 \int \varphi \, d|D1_E| + 2 \nu \cdot \int \varphi \, dD1_E . $$ {#eq:mnsr-excess-measure}
Vế phải liên tục đối với hai sự hội tụ yếu-sao của @thm:mnsr-compactness. Vậy vế trái bằng $0$ với giới hạn, và $\nu_E = \nu$ tại $|D1_E|$-hầu hết mọi điểm.

Cho $\rho_h$ là một hàm làm trơn với giá trong $B(0, h)$. Trong $B(0, 1 - h)$, hàm $v = 1_E * \rho_h$ có gradient $-\nu \, (\rho_h * |D1_E|)$. Vậy $v$ chỉ phụ thuộc vào $y \cdot \nu$ và không tăng theo đại lượng này. Khi $h \to 0$, điều tương tự đúng với $1_E$ trong $B$, hầu khắp nơi. Một hàm loại này với các giá trị $0$ và $1$ thì bằng $1$ khi $y \cdot \nu < a$ và bằng $0$ khi $y \cdot \nu > a$. Vì $0 \in \partial E$, ta có $a = 0$, và $E \cap B$ là một nửa hình cầu. Tập $\nu^\perp \cap \partial B(0, \frac12)$ có độ đo $\mathcal{H}^{n-1}$ bằng không. Vậy $P(E_j; B(0, \frac12)) \to \omega_{n-1} 2^{1-n}$ theo phần 3 của @thm:mnsr-compactness, một mâu thuẫn.
:::

## Định lý

::: theorem thm:mnsr-epsilon (Định lý chính quy epsilon) {lean="none: Mathlib has no sets of finite perimeter"}
Có một số $\varepsilon(n) > 0$ với tính chất sau. Cho $E$ là một tập cực tiểu hóa trong $U$, cho $x \in \partial E$ và $B(x, r) \Subset U$. Nếu
$$ \mathbf{e}(E; x, r, \nu) \le \varepsilon(n) $$ {#eq:mnsr-small-excess}
với một vectơ đơn vị $\nu$ nào đó, thì $x$ là một điểm chính quy. Chính xác hơn, trong hình trụ
$$ Z = \{ x + z + t\nu : z \in \nu^\perp, \, |z| < \tfrac r8 , \, |t| < \tfrac r8 \} $$ {#eq:mnsr-cylinder}
tập $E$ là phần $\{ t < f(z) \}$ ở dưới đồ thị của một hàm $f$ lớp $C^\infty$, sai khác một tập có độ đo không.
:::

Đây là một **định lý chính quy epsilon**: một con số bất biến theo tỉ lệ là nhỏ trong *một* hình cầu, và khi đó đối tượng là trơn trong một hình cầu nhỏ hơn.

::: proof
Lấy $\alpha = \frac12$ và $m = n - 1$ trong @thm:vrfd-allard, và cho $\delta$ là hằng số của định lý đó. Cho $\varepsilon(n)$ nhỏ hơn số của @lem:mnsr-mass ứng với $\delta$ này, nhỏ hơn $2^{-n} \delta$ và nhỏ hơn $8^{1-n} \omega_{n-1}$. Ta kiểm tra các giả thiết của @thm:vrfd-allard cho $V_E$ trong hình cầu $B(x, \frac r2)$. Varifold này là nguyên và dừng theo @lem:mnsr-varifold, nên $\Lambda = 0$, và $x$ thuộc giá của độ đo trọng lượng của nó. Cận cho khối lượng là @lem:mnsr-mass. Theo @eq:mnsr-tilt, độ dôi nghiêng đối với $T = \nu^\perp$ không quá
$$ \big( \tfrac r2 \big)^{1-n} \int_{B(x, r/2)} 2 |\nu_E - \nu|^2 \, d|D1_E| \le 2^n \, \mathbf{e}(E; x, r, \nu) \le \delta . $$
Vậy $\partial E \cap Z$ là đồ thị của một hàm $f$ lớp $C^{1,1/2}$ trên hình tròn bán kính $\frac r8$ trong $\nu^\perp$. Cận @eq:vrfd-allard-bound cho thấy $f$ là Lipschitz. Theo @thm:mnsr-lipschitz-smooth, $f$ thuộc lớp $C^\infty$, và $E$ là một phía của đồ thị.

Còn phải tìm xem đó là phía nào. Nếu $E$ là phía $\{ t > f(z) \}$ thì $\nu_E \cdot \nu < 0$ và $|\nu_E - \nu|^2 > 2$ trên đồ thị. Diện tích của đồ thị ít nhất là $\omega_{n-1} (\frac r8)^{n-1}$, và $Z \subset B(x, r)$. Vậy $\mathbf{e}(E; x, r, \nu) > 2 \cdot 8^{1-n} \omega_{n-1} > \varepsilon(n)$, một mâu thuẫn.
:::

::: corollary cor:mnsr-reduced-regular (Chính quy hầu khắp nơi) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa trong $U$. Khi đó $\operatorname{reg}(E) = \partial^*E$. Tập kỳ dị là đóng trong $U$, và $\mathcal{H}^{n-1}(\operatorname{sing}(E)) = 0$.
:::

::: proof
Cho $x \in \partial^*E$ và $\nu = \nu_E(x)$. Theo @eq:fper-excess, trung bình của $|\nu_E - \nu|^2$ trên $\overline{B}(x, r)$ tiến tới $0$, còn $r^{1-n} P(E; B(x, r))$ bị chặn theo @prop:mnsr-density. Vậy $\mathbf{e}(E; x, r, \nu) \to 0$, và $x$ là chính quy theo @thm:mnsr-epsilon. Ngược lại, cho $x$ là chính quy. Ở gần $x$, pháp tuyến là một hàm liên tục trên một siêu mặt trơn theo @prop:fper-lipschitz, nên giới hạn @eq:fper-normal-limit tồn tại và có độ dài $1$. Khẳng định cuối là @cor:mnsr-boundary.
:::

Vậy một pháp tuyến tại $x$ theo nghĩa độ đo làm cho biên trơn ở gần $x$. @fig:mnsr-blowup cho thấy độ dôi giảm ra sao.

::: figure fig:mnsr-blowup {fig=n20-mnsr-blowup width=0.95}
Biên của một tập tại một điểm chính quy, được phóng to theo các hệ số $1$, $4$ và $16$. Đường cong là một lát cắt của mặt Scherk. Độ dôi có định hướng của lát cắt trong hình tròn bán kính $1$ giảm theo hệ số khoảng $16$ từ hình này sang hình sau.
:::

::: pitfall pit:mnsr-one-ball (Điểm phải nằm trên biên)
Định lý đòi hỏi $x \in \partial E$. Nếu $B(x, r)$ không chứa điểm nào của $\partial E$ thì độ dôi là $0$, và không có đồ thị nào. Một cận cho độ dôi trong $B(x, r)$ tại một điểm chỉ cho các điểm chính quy ở gần $x$. Với một điểm khác $x' \in \partial E$ trong $B(x, r)$, ta cần độ dôi trong một hình cầu quanh $x'$. Với $|x' - x| < \frac r2$, ta có $\mathbf{e}(E; x', \frac r2, \nu) \le 2^{n-1} \, \mathbf{e}(E; x, r, \nu)$.
:::

::: check chk:mnsr-epsilon
1. Tính độ dôi có định hướng của một nửa không gian $\{ y \cdot \nu' < 0 \}$ đối với $\nu$ trong hình cầu $B(0, 1)$. Khi nào nó bằng $0$?
2. Biên của chữ thập trong @ex:mnsr-cross là một varifold dừng với số bội $1$ hầu khắp nơi. Giả thiết nào của @thm:vrfd-allard không đúng tại $0$?
3. Chứng minh của @lem:mnsr-mass có cho một giá trị của $\varepsilon$ không?
:::
