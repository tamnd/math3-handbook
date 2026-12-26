---
title: "Số giao dưới dạng tích phân"
source: content/G9-differential-topology/04-oriented-intersection/06-oint-duality.md
source_hash: "fcea0b11"
translator: agent
reviewed_by: ""
---

G4 tính bậc của một ánh xạ bằng một tích phân. Ta cũng làm được như vậy với mỗi số giao. Ta thay một đa tạp con bằng một dạng đóng tập trung ở gần nó.

## Một dạng trên ống

Cho $S$ là một đa tạp con compact của $M$, có đối chiều $k$ và có phân thớ pháp $\nu$ được định hướng. Cả $S$ và $M$ đều không có biên. Như trong Chương 2, $M$ nằm trong một không gian $\mathbb{R}^K$, và $\nu_z$ là phần bù trực giao của $T_zS$ trong $T_zM$. Với một đường cong $S$ trong một mặt, ta lấy dạng $\rho(v) \, dv$ dọc theo mỗi hướng pháp $v$, trong đó $\rho \geq 0$ là một hàm bướu có tích phân $1$. @fig:oint-thom-form minh họa dạng này. Với $k = 1$, dạng này đóng, vì $v$ là một hàm trên cả ống. Nếu $k \geq 2$, các không gian pháp có thể quay, và không có tọa độ toàn cục $v^1, \dots, v^k$. Khi đó phép dựng cần thêm một ý tưởng.

::: figure fig:oint-thom-form {fig=g9-oint-thom-form width=0.95}
(a) Ống của một đường cong đóng $S$ trong một mặt, cùng một vài thớ. Dạng này lớn ở gần $S$ và bằng $0$ ở gần mép của ống. (b) Dọc theo một thớ $D_z$ bán kính $c$, dạng là $\rho(v) \, dv$, và diện tích phía dưới $\rho$ là $1$.
:::

::: lemma lem:oint-thom-form (Dạng Thom) {lean="none: Mathlib không có dạng vi phân trên đa tạp và không có lân cận ống"}
Cho $S$ và $\nu$ như trên, với $k \geq 1$, và cho $c > 0$. Có một $k$-dạng đóng $\tau$ trên không gian toàn phần của $\nu$ bằng $0$ tại mọi $v \in \nu$ có $|v| \geq c$, và
$$ \int_{\nu_z} \tau = 1 \qquad \text{với mỗi } z \in S . $$ {#eq:oint-thom-fibre}
:::

::: proof
*Phép dựng.* Cho $\nu_z'$ là phần bù trực giao của $\nu_z$ trong $\mathbb{R}^K$, đặt $l = K - k$, và định hướng $\nu_z'$ bằng $\nu_z \oplus \nu'_z = \mathbb{R}^K$. Cho $\Omega = \rho \, dy^1 \wedge \dots \wedge dy^K$ là một dạng trên $\mathbb{R}^K$ có tích phân $1$ và thỏa mãn $\rho(y) = 0$ với $|y| \geq c$. Cho $P$ là đa tạp gồm mọi $(z, v, w)$ với $z \in S$, $v \in \nu_z$ và $w \in \nu'_z$, và cho $\alpha$ là kéo lùi của $\Omega$ qua $(z, v, w) \mapsto v + w$. Dạng này đóng. Tại $(z, v) \in \nu$ và với $X_1, \dots, X_k \in T_{(z, v)}\nu$, đặt
$$ \tau(X_1, \dots, X_k) = \int_{w \in \nu'_z} \alpha(\tilde{X}_1, \dots, \tilde{X}_k, \cdot) , $$ {#eq:oint-fibre-integral}
trong đó $\tilde{X}_i$ là một vectơ tiếp xúc của $P$ tại $(z, v, w)$ có hình chiếu là $X_i$. Một cách chọn khác của $\tilde{X}_i$ làm nó thay đổi một vectơ tiếp xúc với $\nu'_z$. Điều này không có ảnh hưởng gì: khi đó $\alpha$ được áp dụng cho $l$ vectơ sinh ra $\nu_z'$ và cho thêm một vectơ nữa của $\nu'_z$.

*Dạng $\tau$ đóng.* Trên một tập mở nhỏ của $S$, chọn một khung của $\nu'$. Vậy về mặt địa phương $P$ là $Q \times \mathbb{R}^l$ với $Q \subseteq \nu$ mở và với các tọa độ $w^1, \dots, w^l$ của thớ. Ta có $\alpha = \beta_w \wedge dw^1 \wedge \dots \wedge dw^l + \gamma$, trong đó $\beta_w$ là một $k$-dạng trên $Q$ phụ thuộc vào $w$, và mỗi số hạng của $\gamma$ có ít hơn $l$ thừa số $dw^i$. Khi đó $\tau = \int \beta_w \, dw$. Trong $d\alpha = 0$, hãy xét các số hạng có đủ $l$ thừa số $dw^i$. Đó là $d_Q \beta_w \wedge dw^1 \wedge \dots \wedge dw^l$ và các số hạng đến từ $d\gamma$, có hệ số là các đạo hàm $\partial/\partial w^i$ của những hàm có giá compact theo $w$. Tích phân của các đạo hàm này trên $\mathbb{R}^l$ bằng $0$. Vậy $d\tau = \int d_Q \beta_w \, dw = 0$.

*Các tính chất khác.* Ta có $|v + w|^2 = |v|^2 + |w|^2$, nên $\alpha = 0$ nếu $|v| \geq c$. Theo định lý Fubini và thứ tự $\nu_z \oplus \nu'_z$, tích phân của $\tau$ trên $\nu_z$ là tích phân của $\Omega$ trên $\mathbb{R}^K$, và tích phân này bằng $1$.
:::

Một dạng như vậy là một **dạng Thom** của $\nu$. Theo @lem:trnv-compact-tube, khi $c$ đủ nhỏ, có một vi phôi $e$ từ tập các vectơ có độ dài nhỏ hơn $c$ lên một ống quanh $S$ trong $M$. Chọn $\tau$ sao cho $\tau = 0$ với $|v| \geq c'$, trong đó $c' < c$. Khi đó
$$ \eta_S = (e^{-1})^* \tau \text{ trên ống}, \qquad \eta_S = 0 \text{ ở bên ngoài} $$ {#eq:oint-dual-form}
là một $k$-dạng đóng trơn trên $M$. Đây là một **dạng đối ngẫu của đa tạp con** $S$. Nếu $k = 0$ thì $S$ vừa mở vừa đóng, và $\eta_S$ là hàm bằng $\pm 1$ trên $S$ và bằng $0$ ở những chỗ khác, với các dấu của định hướng của $\nu$.

::: proposition prop:oint-dual-form (Dạng đối ngẫu của một đa tạp con) {lean="none: Mathlib không có tích phân của dạng vi phân trên đa tạp"}
Cho $M$ là một đa tạp có định hướng và $S \subseteq M$ là một đa tạp con compact có định hướng, có số chiều $s$, cả hai không có biên. Cho $\nu$ mang định hướng thỏa mãn $\nu \oplus TS = TM$. Khi đó với mỗi $s$-dạng đóng $\omega$ trên $M$
$$ \int_S \omega = \int_M \eta_S \wedge \omega . $$ {#eq:oint-dual-rule}
Nếu $M$ compact và liên thông thì quy tắc này xác định lớp của $\eta_S$ trong $H^k(M)$.
:::

::: proof
Cho $k \geq 1$. Trường hợp $k = 0$ là rõ ràng. Định hướng không gian toàn phần của $\nu$ với thớ đứng trước. Vì $de$ là ánh xạ đồng nhất trên $\nu_z \oplus T_zS$ tại lát cắt không, $e$ bảo toàn định hướng ở đó, và do tính liên tục, trên mỗi đĩa của thớ cũng vậy. Vậy vế phải là $\int_\nu \tau \wedge e^*\omega$. Cho $\pi \colon \nu \to S$ là phép chiếu. Các ánh xạ $v \mapsto rv$ với $r \in [0, 1]$ là một đồng luân từ hợp thành của $\pi$ và lát cắt không đến ánh xạ đồng nhất. Vậy theo chứng minh của @thm:drc-homotopy-invariance, $e^*\omega - \pi^*(\omega|_S) = d\beta$ với một dạng $\beta$ trên tập các vectơ có độ dài nhỏ hơn $c$. Mặt khác $\tau \wedge d\beta = (-1)^k d(\tau \wedge \beta)$, và $\tau \wedge \beta$ có giá compact. Vậy theo @thm:stk-stokes, tích phân của $\tau \wedge d\beta$ bằng $0$. Trong một tích địa phương với thớ đứng trước, chỉ phần của $\tau$ có đủ $k$ hướng của thớ đóng góp vào $\tau \wedge \pi^*(\omega|_S)$. Theo định lý Fubini và @eq:oint-thom-fibre
$$ \int_\nu \tau \wedge \pi^*(\omega|_S) = \int_S \Bigl( \int_{\nu_z} \tau \Bigr) \omega = \int_S \omega . $$
Khẳng định cuối suy ra từ việc cặp ghép @eq:drc-poincare-pairing không suy biến.
:::

*Các sách khác.* Bott và Tu [@bott1982, Mục 5 và 6] dùng $\int_S \omega = \int_M \omega \wedge \eta'$ và đặt thớ sau cùng. Vì $\omega$ và $\eta_S$ có bậc $s$ và $k$, điều này cho $\eta' = (-1)^{ks} \eta_S$.

::: example ex:oint-torus-forms (Mặt xuyến)
Trên $T^2$, cho $S_{(a, b)}$ là một đường cong đóng thuộc lớp $(a, b)$ với $\gcd(a, b) = 1$. Khi đó $\int_S dx = a$ và $\int_S dy = b$. Dạng $b \, dx - a \, dy$ thỏa mãn quy tắc @eq:oint-dual-rule:
$$ \int_{T^2} (b \, dx - a \, dy) \wedge dx = a , \qquad \int_{T^2} (b \, dx - a \, dy) \wedge dy = b . $$
Vậy nó thuộc lớp của $\eta_S$, dù nó không tập trung ở gần $S$. Với hai lớp ta có
$$ \int_{T^2} (b \, dx - a \, dy) \wedge (d \, dx - c \, dy) = ad - bc . $$
Đây là số giao @eq:oint-torus. Định lý sau nói rằng điều này không phải là ngẫu nhiên.
:::

## Viết số giao thành một tích phân

::: theorem thm:oint-intersection-form (Số giao dưới dạng tích phân) {lean="none: Mathlib không có tích phân của dạng vi phân trên đa tạp"}
Cho $M$ là một đa tạp có định hướng và $T \subseteq M$ là một đa tạp con compact có định hướng, có đối chiều $k \geq 1$, cả hai không có biên.

1. Nếu $X$ là một đa tạp compact có định hướng, có số chiều $k$, không có biên, và $f \colon X \to M$ trơn thì $I(f, T) = \int_X f^* \eta_T$.
2. Nếu $S \subseteq M$ là một đa tạp con compact có định hướng, có số chiều $k$, không có biên thì
$$ S \cdot T = \int_S \eta_T = \int_M \eta_S \wedge \eta_T . $$ {#eq:oint-intersection-form}
:::

::: proof
Phần 2 suy ra từ phần 1 cho phép bao hàm của $S$ và từ @prop:oint-dual-form cho $\omega = \eta_T$. Trong phần 1, cả hai vế chỉ phụ thuộc vào lớp đồng luân của $f$: với vế phải, điều này là do @thm:drc-homotopy-invariance và định lý Stokes. Vậy ta có thể giả sử $f \pitchfork T$ và $f^{-1}(T) = \{x_1, \dots, x_m\}$.

*Ta có thể lấy một ống mỏng.* Với $r \in (0, 1]$, cho $\tau_r$ là kéo lùi của $\tau$ qua $v \mapsto v/r$. Đây là một dạng Thom bằng $0$ với $|v| \geq rc'$. Các ánh xạ $v \mapsto tv$ với $1 \leq t \leq 1/r$ là một đồng luân, và các kéo lùi của $\tau$ qua chúng bằng $0$ với $|v| \geq c'$. Vậy $\tau_r - \tau = d\beta$, trong đó $\beta$ cũng bằng $0$ với $|v| \geq c'$. Do đó lớp của $\eta_T$ và tích phân của $f^*\eta_T$ không phụ thuộc vào $r$.

*Ở gần một điểm.* Đặt $z = f(x_i)$. Trên một lân cận $O$ của $z$ trong $T$ vi phôi với một quả cầu, chọn một khung trực chuẩn dương của $\nu$. Vậy ở gần $x_i$, ánh xạ $e^{-1} \circ f$ là một cặp $(b, a)$ với $b(x) \in O$ và $a(x) \in \mathbb{R}^k$. Vì $f \pitchfork T$, đạo hàm của $a$ tại $x_i$ khả nghịch, và theo định nghĩa của định hướng nghịch ảnh, dấu của định thức của nó là $\operatorname{sign}(x_i)$. Vậy $a$ là một vi phôi từ một lân cận nhỏ $B_i$ của $x_i$ lên một quả cầu quanh $\mathbf{0}$. Các tập $B_i$ rời nhau. Khi $r$ đủ nhỏ, quả cầu bán kính $rc'$ nằm trong $a(B_i)$ với mỗi $i$, và $f$ biến tập compact $X \setminus \bigcup_i B_i$ ra bên ngoài ống bán kính $rc'$. Vậy $\int_X f^*\eta_T$ là tổng các tích phân trên các tập $B_i$.

*Giá trị.* Hãy co $O$ về $z$ và giữ nguyên $a$. Đây là một đồng luân từ $(b, a)$ đến $(z, a)$ trên $B_i$. Trong suốt đồng luân, kéo lùi của $\tau_r$ bằng $0$ với $|a(x)| \geq rc'$, nên theo định lý Stokes tích phân không thay đổi. Ở cuối đồng luân, đó là tích phân của $a^*(\tau_r|_{\nu_z})$. Theo @eq:oint-thom-fibre và vì $a$ là một vi phôi, tích phân này bằng $\operatorname{sign}(x_i)$.
:::

Vậy tích ngoài của các dạng là phần đại số đứng sau các phép giao, và nó tương ứng với tích cup trong đối đồng điều (@thm:drc-de-rham). Nếu $M$ compact thì $S \cdot T$ chỉ phụ thuộc vào các lớp của $\eta_S$ và $\eta_T$.

## Số Euler của một phân thớ

Cho $\pi \colon E \to S$ là một phân thớ vectơ có định hướng, có hạng $k$, trên một đa tạp compact có định hướng $S$ có cùng số chiều $k$, không có biên. Lát cắt không là một bản sao của $S$ trong đa tạp $E$ có số chiều $2k$.

::: definition def:oint-euler-number (Số Euler) {lean="none: Mathlib không có số giao của các đa tạp con"}
Định hướng không gian toàn phần $E$ với thớ đứng trước rồi đến đáy. **Số Euler của phân thớ vectơ** $E$ là số tự giao của lát cắt không,
$$ e(E) = S \cdot S \quad \text{trong } E . $$ {#eq:oint-euler-number}
:::

Một lát cắt $\sigma$ đồng luân với lát cắt không qua $t\sigma$. Vậy $e(E) = I(\sigma, S)$. Giả sử $\sigma$ chỉ có các không điểm không suy biến, và cho $A$ là đạo hàm của $\sigma$ tại một không điểm $p$ trong các khung dương, xem như một ánh xạ $T_pS \to E_p$. Dấu của $p$ là dấu của
$$ \det \begin{pmatrix} A & 0 \\ I & I \end{pmatrix} = \det A , \qquad \text{nên} \qquad e(E) = \sum_{\sigma(p) = 0} \operatorname{sign} \det A_p . $$ {#eq:oint-euler-zeros}
Nếu $e(E) \neq 0$ thì mọi lát cắt của $E$ đều có không điểm. Nếu đáy đứng trước trong định hướng của $E$ thì số này được nhân với $(-1)^{k^2}$. Điều này không tạo ra khác biệt nào, vì với $k$ lẻ, số này bằng $0$ theo phần 4 của @prop:oint-symmetry. Một định hướng mới của các thớ hoặc của $S$ làm đổi dấu $e(E)$. Với phân thớ tiếp xúc $E = TS$, cả hai định hướng thay đổi cùng nhau, nên $e(TS)$ không phụ thuộc vào định hướng. Theo @eq:oint-euler-zeros, đó là tổng các chỉ số của một trường trên $S$. Nếu $S$ là một đa tạp con của một đa tạp có định hướng, có số chiều $2k$, thì ống cho $S \cdot S = e(\nu_S)$.

::: example ex:oint-clutching (Các phân thớ trên mặt cầu)
Cho $E_{R_m}$ là phân thớ trên $S^2$ trong @def:vbd-clutching với hàm dán $R_m(\theta)$, phép quay một góc $m\theta$. Các ma trận chuyển của nó có định thức dương, nên hai tầm thường hóa cho nó một định hướng. Cho $S^2$ mang định hướng của biên của quả cầu. Khi đó bản đồ $\varphi_S$, phép chiếu từ cực nam, bảo toàn định hướng, còn $\varphi_N$ đảo ngược định hướng.

Lấy lát cắt hằng $\mathbf{e}_1$ trên đĩa $|\varphi_N| \leq 1$, tức là nửa dưới của mặt cầu. Trên xích đạo, tầm thường hóa kia cho thấy lát cắt này dưới dạng $R_m(\theta)\mathbf{e}_1$, tức là số phức $e^{im\theta}$. Cả hai bản đồ có cùng góc $\theta$ ở đó. Đặt $v = \varphi_S(p)$, xem như một số phức. Với $m \geq 0$, hàm $v^m$ mở rộng lát cắt lên đĩa $|v| \leq 1$, và với $m < 0$, hàm $\bar{v}^{|m|}$ làm điều đó. Với $m = 0$ không có không điểm nào, và số Euler bằng $0$. Với $m \neq 0$, không điểm duy nhất là cực bắc, và lát cắt có bậc $m$ trên một đường tròn nhỏ quanh nó. Nếu ta tách không điểm này thành các không điểm không suy biến thì @lem:oint-direction cho
$$ e(E_{R_m}) = m . $$ {#eq:oint-clutching}
*Phân thớ tiếp xúc.* Theo @eq:vbd-ts2-clutching, các khung tọa độ của nó được dán bằng một ma trận có định thức $-1$, vì $\varphi_N$ đảo ngược định hướng. Hãy đổi dấu vectơ thứ hai của khung của $\varphi_N$. Khi đó cột thứ hai được nhân với $-1$, và kết quả là $-R_2(\theta)$, phép quay một góc $2\theta + \pi$. Nó có số vòng quấn $2$, nên $e(TS^2) = 2$. Đây là tổng các chỉ số của trường gradient của độ cao.
:::

Trong $\mathbb{C}P^2$, đường thẳng $L$ có $L \cdot L = 1$, nên phân thớ pháp của nó có số Euler $1$. Sai khác một đẳng cấu, đó là phân thớ $E_{R_1}$: ống của $L$ không phải là một tích, dù $L$ là một mặt cầu.

::: check chk:oint-duality
1. Cho $S$ là một điểm trong một đa tạp có định hướng $M$ có số chiều $n$. Khi đó @eq:oint-dual-rule nói gì về $\eta_S$?
2. Cho $S = S^1 \times \{q\}$ trong $S^1 \times S^2$, và cho $T = \{p\} \times S^2$. Hãy cho các dạng đóng thuộc các lớp của $\eta_S$ và $\eta_T$, và tính $S \cdot T$ sai khác một dấu.
3. Những phân thớ $E_{R_m}$ nào có một lát cắt không có không điểm?
:::
