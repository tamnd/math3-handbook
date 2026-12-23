---
title: "Biến phân bậc hai"
source: content/G8-riemannian-geometry/07-second-variation/02-svar-second.md
source_hash: "a6fbc0ca"
translator: agent
reviewed_by: ""
---

## Công thức

Cho $\gamma \colon [a, b] \to M$ là một đường trắc địa có tốc độ $\ell > 0$, và cho $f$ là một biến phân của $\gamma$ như trong @thm:rgeo-first-variation: $f(0, t) = \gamma(t)$. Ở đây $f$ liên tục, và trơn trên các dải nằm giữa hữu hạn thời điểm. Ta viết $c_s = f(s, \cdot)$. Gọi $V(t) = \partial_s f(0, t)$ là trường biến phân, và gọi $Z(t) = D_s \partial_s f(0, t)$ là gia tốc của đường cong $s \mapsto f(s, t)$ tại $s = 0$. Cả hai đều liên tục, vì tại một thời điểm nằm giữa hai dải, đường cong này là chung cho cả hai dải. Dấu phẩy trên một trường dọc theo $\gamma$ chỉ $D_t$, và $R_\gamma X = R(X, \gamma')\gamma'$. Một *trường trơn từng khúc* dọc theo $\gamma$ là một trường liên tục, và trơn trên các phần của một phân hoạch của $[a, b]$.

::: definition def:svar-index-form (Dạng chỉ số)
Với các trường trơn từng khúc $V, W$ dọc theo $\gamma$, đặt
$$ I(V, W) = \int_a^b \big( \langle V', W' \rangle - \langle R_\gamma V, W \rangle \big) \, dt . $$ {#eq:svar-index-form}
Đây là **dạng chỉ số của một đường trắc địa**. Theo @eq:jac-symmetric, nó đối xứng và song tuyến tính. Gọi $\mathcal{V}$ là không gian các trường trơn từng khúc $V$ dọc theo $\gamma$ với $V \perp \gamma'$ và $V(a) = 0$, $V(b) = 0$.
:::

Với một trường đơn vị $E \perp \gamma'$, ta có $\langle R_\gamma E, E \rangle = \ell^2 K(E, \gamma')$. Vậy độ cong dương làm cho $I$ nhỏ đi.

::: theorem thm:svar-second-variation (Biến phân bậc hai của năng lượng và độ dài)
Gọi $V^\perp$ là phần của $V$ vuông góc với $\gamma'$. **Biến phân bậc hai của năng lượng** là
$$ \frac{d^2}{ds^2} E(c_s) \Big|_{s=0} = I(V, V) + \langle Z, \gamma' \rangle \Big|_a^b , $$ {#eq:svar-energy}
và với độ dài
$$ \frac{d^2}{ds^2} L(c_s) \Big|_{s=0} = \frac{1}{\ell} \Big( I(V^\perp, V^\perp) + \langle Z, \gamma' \rangle \Big|_a^b \Big) . $$ {#eq:svar-length}
Hơn nữa
$$ I(V, V) = I(V^\perp, V^\perp) + \frac{1}{\ell^2} \int_a^b \langle V', \gamma' \rangle^2 \, dt . $$ {#eq:svar-tangential}
Nếu $f$ giữ cố định hai đầu mút, thì các số hạng chứa $Z$ bằng $0$.
:::

::: proof
*Ý tưởng: lấy đạo hàm hai lần của $|\partial_t f|^2$, và đổi chỗ $D_s$ với $D_t$ nhờ độ cong.*

*Năng lượng.* Trên một dải, đặt $S = \partial_s f$ và $T = \partial_t f$. Theo @eq:lcc-symmetry, $D_s T = D_t S$, và theo @eq:jac-commute, $D_s D_t S = D_t D_s S + R(S, T) S$. Vậy
$$ \tfrac12 \partial_s^2 |T|^2 = |D_s T|^2 + \langle D_s D_s T, T \rangle = |D_t S|^2 + \langle D_t D_s S, T \rangle + \langle R(S, T) S, T \rangle . $$ {#eq:svar-energy-density}
Tại $s = 0$, các tính đối xứng của $R$ cho $\langle R(V, \gamma') V, \gamma' \rangle = -\langle R_\gamma V, V \rangle$. Vì $D_t \gamma' = 0$, số hạng ở giữa là $\langle Z, \gamma' \rangle'$. Ta lấy tích phân trên các dải. Vận tốc $\gamma'$ và trường $Z$ liên tục, nên các số hạng tại các thời điểm bên trong triệt tiêu nhau, và @eq:svar-energy được chứng minh.

*Độ dài.* Gần $s = 0$, tốc độ $\lambda = |T|$ dương, nên nó trơn trên mỗi dải đóng. Từ $\lambda^2 = |T|^2$ ta được $\lambda \, \partial_s \lambda = \langle D_t S, T \rangle$ và $(\partial_s \lambda)^2 + \lambda \, \partial_s^2 \lambda = \frac12 \partial_s^2 |T|^2$. Tại $s = 0$ ta có $\lambda = \ell$, nên đẳng thức thứ nhất cho $\partial_s \lambda = \frac{1}{\ell} \langle V', \gamma' \rangle$. Cùng với @eq:svar-energy-density, đẳng thức thứ hai cho
$$ \ell \, \partial_s^2 \lambda = |V'|^2 - \frac{1}{\ell^2} \langle V', \gamma' \rangle^2 - \langle R_\gamma V, V \rangle + \langle Z, \gamma' \rangle' . $$ {#eq:svar-speed-two}
Viết $V = V^\perp + \varphi \gamma'$. Khi đó $V' = (V^\perp)' + \varphi' \gamma'$, và $(V^\perp)' \perp \gamma'$. Vậy $\langle V', \gamma' \rangle = \ell^2 \varphi'$, và
$$ |V'|^2 = |(V^\perp)'|^2 + \frac{1}{\ell^2} \langle V', \gamma' \rangle^2 . $$ {#eq:svar-split}
Ngoài ra $R_\gamma \gamma' = 0$, và $R_\gamma V^\perp$ vuông góc với $\gamma'$, nên $\langle R_\gamma V, V \rangle = \langle R_\gamma V^\perp, V^\perp \rangle$. Tích phân của @eq:svar-speed-two là @eq:svar-length, và tích phân của @eq:svar-split cho @eq:svar-tangential.

*Hai đầu mút cố định.* Khi đó $s \mapsto f(s, a)$ và $s \mapsto f(s, b)$ là hằng, nên $Z(a) = 0$ và $Z(b) = 0$.
:::

Phần tiếp tuyến của $V$ chỉ làm thay đổi tham số, nên nó không ảnh hưởng đến độ dài. Với năng lượng, nó thêm vào một số hạng không bao giờ âm (@eq:svar-tangential). Với phép đẩy trên $S^2$ trong @sec:svar-opening, @eq:svar-length cho $\frac{L}{2}(\frac{\pi^2}{L^2} - 1)$. Một nửa số này là hệ số trong @eq:svar-sphere-length.

::: corollary cor:svar-minimum (Các đường cong ngắn hơn gần một đường trắc địa)
Cho $V$ là một trường trơn từng khúc dọc theo đường trắc địa $\gamma$ với $V(a) = 0$, $V(b) = 0$ và $I(V, V) < 0$. Khi đó với mỗi $s \ne 0$ nhỏ, đường cong $c_s(t) = \exp(sV(t))$ ngắn hơn $\gamma$ và có cùng hai đầu mút. Nói riêng, nếu $\gamma$ là một đường cong ngắn nhất giữa hai đầu mút của nó, thì $I(V, V) \ge 0$ với mọi $V$ như vậy.
:::

::: proof
Ánh xạ $f(s, t) = \exp(sV(t))$ là một biến phân của $\gamma$ có hai đầu mút cố định và có trường biến phân $V$, như trong chứng minh của @cor:rgeo-critical. Hàm $e(s) = E(c_s)$ có $e'(0) = 0$ vì $\gamma$ là một đường trắc địa, và $e''(0) = I(V, V) < 0$. Vậy $e(s) < e(0)$ với $s \ne 0$ nhỏ. Bất đẳng thức Cauchy-Schwarz cho $L(c_s)^2 \le 2(b - a) E(c_s) < 2(b - a) E(\gamma) = L(\gamma)^2$.
:::

## Đầu mút trên các đa tạp con

Cho $A$ và $B$ là các đa tạp con nhúng với $\gamma(a) \in A$ và $\gamma(b) \in B$, và cho $\gamma$ vuông góc với cả hai. Cho $f(s, a) \in A$ và $f(s, b) \in B$ với mọi $s$. Gia tốc trong $M$ của đường cong $\alpha(s) = f(s, a)$ là gia tốc của nó trong $A$, vốn vuông góc với $\gamma'(a)$, cộng với $\mathrm{II}_A(\alpha', \alpha')$. Tại $b$ cũng như vậy. Do đó các số hạng ở hai đầu mút là
$$ \langle Z, \gamma' \rangle \Big|_a^b = \langle \mathrm{II}_B(V, V), \gamma' \rangle(b) - \langle \mathrm{II}_A(V, V), \gamma' \rangle(a) . $$ {#eq:svar-ends}
Nếu $A$ và $B$ hoàn toàn trắc địa, thì các số hạng này bằng $0$.

Cho $V$ trơn trên các phần của phân hoạch $a = t_0 < t_1 < \dots < t_k = b$, và gọi $\Delta V'(t_i) = V'(t_i^+) - V'(t_i^-)$ là bước nhảy tại một thời điểm bên trong. Trên mỗi phần, ta có $\langle V', W' \rangle = \langle V', W \rangle' - \langle V'', W \rangle$, nên
$$ I(V, W) = \langle V', W \rangle \Big|_a^b - \sum_{i=1}^{k-1} \langle \Delta V'(t_i), W(t_i) \rangle - \int_a^b \langle V'' + R_\gamma V, W \rangle \, dt . $$ {#eq:svar-parts}
Bây giờ chỉ lấy $A$ ở điểm đầu và cho $W(b) = 0$. Cho $V \perp \gamma'$ là một trường Jacobi với $V(a) \in T_{\gamma(a)}A$. Khi đó dạng song tuyến tính của @eq:svar-length, nhân với $\ell$ và kể cả số hạng ở đầu mút, là
$$ I(V, W) - \langle \mathrm{II}_A(V, W), \gamma' \rangle(a) = -\langle V'(a) + S_{\gamma'} V(a), W(a) \rangle . $$ {#eq:svar-focal-term}
Trường $V$ gọi là *tới hạn* nếu biểu thức này bằng $0$ với mọi $W(a) \in T_{\gamma(a)}A$, tức là nếu $V'(a) + S_{\gamma'} V(a) \perp T_{\gamma(a)}A$. Đây là điều kiện của @def:jac-focal: các trường tới hạn là các trường $A$-Jacobi vuông góc với $\gamma'$.

::: example ex:svar-circle (Khoảng cách từ một đường tròn)
Trong $\mathbb{R}^2$, cho $A$ là một đường tròn bán kính $\rho$, và cho $\gamma$ xuất phát từ $A$, chạy thẳng về phía tâm và kết thúc sau độ dài $b$ tại một điểm $q$. Trường $V(t) = (1 - \frac{t}{b}) E$ với một vectơ đơn vị hằng $E \perp \gamma'$ tiếp xúc với $A$ tại $t = 0$. Ở đó $\mathrm{II}_A(E, E)$ hướng về tâm và có độ dài $\frac{1}{\rho}$. Vậy đạo hàm cấp hai của độ dài là $\frac{1}{b} - \frac{1}{\rho}$, và số này âm với $b > \rho$. Khi vượt quá tâm, đoạn thẳng không còn ngắn nhất, kể cả khi chỉ so với các đường cong ở gần đi từ đường tròn đến $q$. Tâm là tiêu điểm (@ex:jac-centres).
:::

## Không gian null

*Không gian null* của $I$ trên $\mathcal{V}$ là không gian gồm mọi $V \in \mathcal{V}$ thỏa mãn $I(V, W) = 0$ với mọi $W \in \mathcal{V}$.

::: lemma lem:svar-null (Không gian null của dạng chỉ số)
Không gian null của $I$ trên $\mathcal{V}$ gồm các trường Jacobi $J$ dọc theo $\gamma$ với $J(a) = 0$ và $J(b) = 0$. Số chiều của nó là bội của $\gamma(b)$ khi xem là một điểm liên hợp của $\gamma(a)$ dọc theo $\gamma$, hoặc là $0$ nếu điểm này không liên hợp.
:::

::: proof
Một trường Jacobi $J$ bằng $0$ tại cả hai đầu mút thì vuông góc với $\gamma'$ (@exr:jac-two-zeros). Vậy $J \in \mathcal{V}$, và @eq:svar-parts cho $I(J, W) = 0$ với $W \in \mathcal{V}$.

Ngược lại, cho $V$ thuộc không gian null, trơn trên các phần của một phân hoạch. Cho $\chi \ge 0$ là một hàm trơn trên $[a, b]$ bằng $0$ đúng tại các thời điểm $t_0, \dots, t_k$. Trường $W = \chi (V'' + R_\gamma V)$ thuộc $\mathcal{V}$, và @eq:svar-parts cho $\int \chi |V'' + R_\gamma V|^2 \, dt = 0$. Vậy $V$ là một trường Jacobi trên mỗi phần. Bây giờ lấy $W \in \mathcal{V}$ sao cho $W(t_i) = \Delta V'(t_i)$ khi $0 < i < k$. Khi đó $\sum_i |\Delta V'(t_i)|^2 = 0$. Vậy $V'$ không có bước nhảy nào, và theo tính duy nhất nghiệm của phương trình tuyến tính, các phần thuộc về cùng một trường Jacobi. Khẳng định cuối cùng là @def:jac-conjugate.
:::

::: check chk:svar-second
1. Trong $\mathbb{R}^n$, cho $\gamma$ là một đoạn thẳng có độ dài $L$ với tốc độ đơn vị, và $V = \sin\frac{\pi t}{L} E$. Tính biến phân bậc hai của độ dài.
2. Cho $V = \varphi \gamma'$ với $\varphi(a) = \varphi(b) = 0$. Các biến phân bậc hai của $E$ và của $L$ là gì?
3. Trên $S^2$, cho $\gamma$ xuất phát vuông góc với một đường tròn lớn $A$ và kết thúc tại một điểm sau độ dài $b$. Dùng $V = \cos\frac{\pi t}{2b} E$. Với những $b$ nào thì $\gamma$ không phải là đường ngắn nhất từ $A$ đến điểm cuối của nó?
:::
