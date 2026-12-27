---
title: "Không gian Bergman và nhân của không gian đó"
source: content/N15-several-complex-variables/11-bergman-kernel/02-berg-kernel.md
source_hash: "6fe7e7a3"
translator: agent
reviewed_by: ""
---

Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở khác rỗng. Ta không đòi hỏi $\Omega$ bị chặn hay liên thông.

::: definition def:berg-space (Không gian Bergman) {lean="none: thư viện không có định nghĩa này"}
**Không gian Bergman** $A^2(\Omega)$ là tập tất cả các $f \in \mathcal{O}(\Omega)$ sao cho $\lVert f \rVert^2 = \int_\Omega \lvert f \rvert^2 \, d\lambda < \infty$. Đó là một không gian con tuyến tính của $L^2(\Omega)$ với tích trong
$$ (g, f) = \int_\Omega \overline{g} \, f \, d\lambda . $$ {#eq:berg-inner}
:::

Một hàm liên tục được xác định bởi lớp của nó trong $L^2(\Omega)$, nên ta có thể coi các phần tử là các hàm. Nếu $\Omega$ bị chặn thì mọi đa thức đều thuộc $A^2(\Omega)$. Với $\Omega$ lớn, không gian này có thể nhỏ: ta có $A^2(\mathbb{C}^n) = \{0\}$ (@exr:berg-entire).

::: proposition prop:berg-space (Một không gian con đóng) {lean="none: thư viện không có mệnh đề này"}
1. Với mỗi tập compact $Q \subset \Omega$, tồn tại một số $C_Q$ sao cho
$$ \sup_Q \lvert f \rvert \le C_Q \lVert f \rVert \qquad \text{với mọi } f \in A^2(\Omega) . $$ {#eq:berg-compact}
2. Không gian $A^2(\Omega)$ là một không gian con đóng của $L^2(\Omega)$, nên là một không gian Hilbert. Nếu $f_k \to f$ trong $A^2(\Omega)$ thì $f_k \to f$ đều địa phương trên $\Omega$.
3. Mỗi hệ trực chuẩn đầy đủ của $A^2(\Omega)$ đều đếm được.
:::

::: proof
*Phần 1.* Tập compact $Q$ có khoảng cách dương đến phần bù của $\Omega$. Vậy tồn tại $\delta > 0$ sao cho với mỗi $z \in Q$, đa đĩa tâm $z$ có mọi bán kính bằng $\delta$ là tập con của $\Omega$. Theo @eq:hsev-l2-bound, ta có thể lấy $C_Q = (\pi \delta^2)^{-n/2}$.

*Phần 2.* Cho $f_k \in A^2(\Omega)$, và giả sử $f_k \to f$ trong $L^2(\Omega)$. Theo phần 1, dãy $(f_k)$ là một dãy Cauchy đối với sự hội tụ đều trên mỗi tập compact. Theo @thm:hsev-weierstrass, dãy này hội tụ đều địa phương đến một hàm $h \in \mathcal{O}(\Omega)$. Với $Q$ compact, ta có
$$ \int_Q \lvert f - h \rvert^2 \, d\lambda \le 2 \int_Q \lvert f - f_k \rvert^2 \, d\lambda + 2 \int_Q \lvert f_k - h \rvert^2 \, d\lambda \to 0 . $$
Vậy $f = h$ hầu khắp nơi, và $f$ thuộc $A^2(\Omega)$. Không gian $L^2(\Omega)$ đầy đủ theo @thm:lsp-riesz-fischer, và một không gian con đóng cũng đầy đủ.

*Phần 3.* Cho $(e_i)_{i \in I}$ là một họ trực chuẩn, $z \in \Omega$, và $F \subseteq I$ là một tập hữu hạn. Với $f = \sum_{i \in F} \overline{e_i(z)} \, e_i$, ta có $f(z) = \lVert f \rVert^2 = \sum_{i \in F} \lvert e_i(z) \rvert^2$. Theo phần 1 với $Q = \{z\}$, tổng này không vượt quá $C_Q^2$. Vậy tập các chỉ số $i$ có $e_i(z) \ne 0$ hữu hạn hoặc đếm được. Bây giờ cho $z$ chạy khắp một tập con đếm được và trù mật của $\Omega$. Mỗi $e_i$ là một hàm liên tục khác hàm 0, nên có giá trị khác 0 tại một điểm nào đó của tập con này. Do đó $I$ là hợp đếm được của các tập đếm được.
:::

## Nhân

Theo phần 1, ánh xạ $f \mapsto f(w)$ là một phiếm hàm tuyến tính bị chặn trên $A^2(\Omega)$ với mỗi $w \in \Omega$. Định lý Riesz-Fréchet, @thm:hilb-riesz-frechet, cho ta đúng một hàm $K_w \in A^2(\Omega)$ sao cho
$$ f(w) = (K_w, f) = \int_\Omega \overline{K_w} \, f \, d\lambda \qquad \text{với mọi } f \in A^2(\Omega) . $$ {#eq:berg-riesz}

::: definition def:berg-kernel (Nhân Bergman) {lean="none: thư viện có khái niệm tổng quát, không có không gian các hàm chỉnh hình"}
**Nhân Bergman** của $\Omega$ là hàm $K_\Omega(z, w) = K_w(z)$ trên $\Omega \times \Omega$.
:::

Một không gian Hilbert gồm các hàm mà phép lấy giá trị tại mỗi điểm đều bị chặn được gọi là một không gian có nhân tái sinh (còn gọi là hạch tái sinh). Định lý dưới đây chỉ dùng tính chất này, trừ những chỗ nói rằng một hàm là chỉnh hình.

::: theorem thm:berg-kernel (Các tính chất của nhân Bergman) {lean="none: thư viện có một số phần cho các không gian tổng quát có nhân tái sinh"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở khác rỗng.

1. Với mọi $z, w \in \Omega$ và $f \in A^2(\Omega)$,
$$ K_\Omega(w, z) = \overline{K_\Omega(z, w)} , \qquad f(z) = \int_\Omega K_\Omega(z, w) \, f(w) \, d\lambda(w) . $$ {#eq:berg-reproduce}
Hơn nữa, $K_\Omega(z, z) = \lVert K_z \rVert^2 \ge 0$.
2. Hàm $(z, w) \mapsto K_\Omega(z, \bar w)$ chỉnh hình trên tập mở $\{ (z, w) : z \in \Omega, \ \bar w \in \Omega \}$ của $\mathbb{C}^{2n}$. Nói riêng, $K_\Omega$ thuộc lớp $C^\infty$.
3. Với mỗi hệ trực chuẩn đầy đủ $(e_j)$ của $A^2(\Omega)$,
$$ K_\Omega(z, w) = \sum_j e_j(z) \, \overline{e_j(w)} , $$ {#eq:berg-series}
và chuỗi này hội tụ tuyệt đối, và hội tụ đều trên mỗi tập con compact của $\Omega \times \Omega$.
4. Với mỗi $z \in \Omega$, số $K_\Omega(z, z)$ là giá trị lớn nhất của $\lvert f(z) \rvert^2$ khi $f \in A^2(\Omega)$ và $\lVert f \rVert \le 1$. Nếu $K_\Omega(z, z) > 0$ thì các hàm đạt giá trị này là $c \, K_z / \sqrt{K_\Omega(z, z)}$ với $\lvert c \rvert = 1$.
5. Nếu $\Omega_0 \subseteq \Omega$ là một tập mở khác rỗng thì $K_\Omega(z, z) \le K_{\Omega_0}(z, z)$ với mọi $z \in \Omega_0$.
:::

::: proof
*Phần 1.* Với $f = K_z$ trong @eq:berg-riesz, ta được $K_\Omega(w, z) = K_z(w) = (K_w, K_z)$. Theo thứ tự ngược lại, $K_\Omega(z, w) = (K_z, K_w)$ là số liên hợp phức. Với $w = z$, số này là $\lVert K_z \rVert^2$. Trong công thức $f(z) = \int \overline{K_z(w)} f(w) \, d\lambda(w)$, thừa số $\overline{K_z(w)} = \overline{K_\Omega(w, z)}$ chính là $K_\Omega(z, w)$.

*Phần 2.* Với $w$ cố định, hàm $z \mapsto K_\Omega(z, \bar w)$ chỉnh hình. Với $z$ cố định, ta có $K_\Omega(z, \bar w) = \overline{K_z(\bar w)}$ theo phần 1, và hàm này chỉnh hình theo $w$. Nếu $z$ và $\bar w$ thuộc một tập compact $Q$ thì
$$ \lvert K_\Omega(z, \bar w) \rvert = \lvert (K_z, K_{\bar w}) \rvert \le \lVert K_z \rVert \, \lVert K_{\bar w} \rVert \le C_Q^2 , $$
vì $\lVert K_z \rVert^2 = K_z(z) \le C_Q \lVert K_z \rVert$. Vậy hàm này bị chặn địa phương và chỉnh hình theo từng biến, và ta áp dụng được phần 2 của @prop:hsev-osgood.

*Phần 3.* Theo @prop:berg-space, hệ này đếm được. Các hệ số của $K_w$ là $(e_j, K_w) = \overline{(K_w, e_j)} = \overline{e_j(w)}$. Vậy phần 4 của @thm:hilb-parseval, dùng cho $(K_z, K_w)$, chính là @eq:berg-series, và với $w = z$ ta được $\sum_j \lvert e_j(z) \rvert^2 = K_\Omega(z, z)$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \sum_j \lvert e_j(z) \, e_j(w) \rvert \le \sqrt{K_\Omega(z, z)} \, \sqrt{K_\Omega(w, w)} . $$ {#eq:berg-absolute}
Do đó các tổng riêng chỉnh hình theo $(z, \bar w)$, bị chặn địa phương bởi một cận chung, và hội tụ tại mỗi điểm. Theo @thm:hsev-montel, mỗi dãy con của dãy các tổng riêng có một dãy con hội tụ đều địa phương, và giới hạn phải là $K_\Omega$. Vậy cả dãy hội tụ đều trên các tập compact.

*Phần 4.* Với $\lVert f \rVert \le 1$, ta có $\lvert f(z) \rvert = \lvert (K_z, f) \rvert \le \lVert K_z \rVert = \sqrt{K_\Omega(z, z)}$. Nếu $K_z \ne 0$ thì đẳng thức chỉ xảy ra khi $f = c K_z / \lVert K_z \rVert$ với $\lvert c \rvert = 1$, và với các hàm $f$ này thì đẳng thức xảy ra.

*Phần 5.* Cho $f \in A^2(\Omega)$ thỏa mãn $\lVert f \rVert \le 1$. Hạn chế của $f$ lên $\Omega_0$ có chuẩn không vượt quá 1. Vậy trong phần 4, giá trị lớn nhất ứng với $\Omega_0$ được lấy trên một tập số chứa mọi giá trị xuất hiện ứng với $\Omega$.
:::

Vậy số $m_\Omega(a)$ của Mục 11.1 là $K_\Omega(a, a)$. Số này bằng 0 khi và chỉ khi mỗi $f \in A^2(\Omega)$ đều bằng 0 tại $a$. Với $\Omega$ bị chặn, các hàm hằng cho ta $K_\Omega(z, z) \ge 1 / \lambda(\Omega) > 0$. Đối với đĩa, các hàm $e_k = \sqrt{(k+1)/\pi} \, z^k$ là một hệ trực chuẩn đầy đủ theo @eq:berg-disc-norm, và
$$ K_\Delta(z, w) = \frac1\pi \sum_{k=0}^\infty (k+1) (z \bar w)^k = \frac{1}{\pi (1 - z \bar w)^2} . $$ {#eq:berg-disc-kernel}

## Quy tắc cho các ánh xạ song chỉnh hình

::: theorem thm:berg-transform (Quy tắc biến đổi) {lean="none: thư viện không có định lý này"}
Cho $F \colon \Omega \to \Omega'$ là một ánh xạ song chỉnh hình giữa hai tập mở khác rỗng của $\mathbb{C}^n$. Khi đó $T g = (g \circ F) \cdot \det F'$ là một ánh xạ unita từ $A^2(\Omega')$ lên $A^2(\Omega)$, và với mọi $z, w \in \Omega$,
$$ K_\Omega(z, w) = \det F'(z) \; K_{\Omega'}\bigl( F(z), F(w) \bigr) \; \overline{\det F'(w)} . $$ {#eq:berg-transform}
:::

::: proof
Theo @prop:hsev-jacobian, định thức Jacobi thực của $F$ là $\lvert \det F' \rvert^2$. Phép đổi biến @thm:cvar-change-of-variables cho ta
$$ \int_\Omega \lvert g(F(z)) \rvert^2 \, \lvert \det F'(z) \rvert^2 \, d\lambda(z) = \int_{\Omega'} \lvert g \rvert^2 \, d\lambda . $$ {#eq:berg-unitary}
Vậy $T$ bảo toàn chuẩn, và do đó cũng bảo toàn tích trong. Cùng cách xây dựng đó đối với $F^{-1}$ cho ta ánh xạ ngược của $T$, vì $\det (F^{-1})'(F(z)) \cdot \det F'(z) = 1$. Vậy $T$ là unita, và $T$ biến một hệ trực chuẩn đầy đủ $(e_j)$ của $A^2(\Omega')$ thành một hệ như vậy của $A^2(\Omega)$. Thay $T e_j = (e_j \circ F) \det F'$ vào @eq:berg-series.
:::

## Phép chiếu

::: definition def:berg-projection (Phép chiếu Bergman) {lean="none: thư viện có phép chiếu lên một không gian con đóng, không có không gian này"}
**Phép chiếu Bergman** $P_\Omega \colon L^2(\Omega) \to A^2(\Omega)$ là phép chiếu trực giao từ $L^2(\Omega)$ lên không gian con đóng $A^2(\Omega)$ của nó (@thm:hilb-decomposition).
:::

Nhân của không gian này cũng là nhân tích phân của toán tử này. Với $f \in L^2(\Omega)$, hàm $f - P_\Omega f$ trực giao với $K_z$, nên $P_\Omega f(z) = (K_z, P_\Omega f) = (K_z, f)$, tức là
$$ P_\Omega f(z) = \int_\Omega K_\Omega(z, w) \, f(w) \, d\lambda(w) . $$ {#eq:berg-projection}

::: example ex:berg-projection (Hai phép chiếu trên đĩa)
Cho $\Omega = \Delta$. Trong tọa độ cực, $\int_\Delta \bar z^k \cdot \bar z \, d\lambda = 0$ với mọi $k \ge 0$, nên $\bar z$ trực giao với $A^2(\Delta)$ và $P_\Delta \bar z = 0$. Hàm $\lvert z \rvert^2$ trực giao với $z^k$ khi $k \ge 1$. Hình chiếu của hàm này là hằng số $\frac1\pi \int_\Delta \lvert z \rvert^2 \, d\lambda = \frac12$.
:::

Nếu $f$ còn thuộc lớp $C^1$ thì $u = f - P_\Omega f$ thỏa mãn $\bar\partial u = \bar\partial f$, và $u$ trực giao với mọi hàm chỉnh hình trong $L^2(\Omega)$. Vậy $u$ là nghiệm có chuẩn nhỏ nhất của phương trình này theo nghĩa của @def:dbar-minimal. Nếu ta biết nghiệm có chuẩn nhỏ nhất thì ta cũng biết $P_\Omega f = f - u$.

## Trọng

Chương 12 cần nhân của các không gian có trọng, trong đó trọng có thể nhận giá trị $-\infty$ tại một số điểm. Tại các điểm đó ta đặt $e^{-\varphi} = \infty$, và $0 \cdot \infty = 0$.

::: proposition prop:berg-weight (Nhân ứng với một trọng) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở khác rỗng. Cho $\varphi \colon \Omega \to [-\infty, \infty)$ là một hàm đo được, có cận trên hữu hạn trên mỗi tập con compact của $\Omega$. Gọi $A^2(\Omega, \varphi)$ là không gian tất cả các $f \in \mathcal{O}(\Omega)$ sao cho $\lVert f \rVert_\varphi^2 = \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$, và đặt $(g, f)_\varphi = \int_\Omega \bar g f e^{-\varphi} \, d\lambda$.

1. Không gian $A^2(\Omega, \varphi)$ là một không gian Hilbert. Với mỗi tập compact $Q \subset \Omega$, tồn tại $C$ sao cho $\sup_Q \lvert f \rvert \le C \lVert f \rVert_\varphi$ với mọi $f \in A^2(\Omega, \varphi)$.
2. Với mỗi $w \in \Omega$, có đúng một $K_{\varphi, w} \in A^2(\Omega, \varphi)$ sao cho $f(w) = (K_{\varphi, w}, f)_\varphi$ với mọi $f \in A^2(\Omega, \varphi)$. Đặt $K_\varphi(z, w) = K_{\varphi, w}(z)$. Với chuẩn $\lVert \cdot \rVert_\varphi$, các phần 1 đến 4 của @thm:berg-kernel vẫn đúng, trong đó
$$ f(z) = \int_\Omega K_\varphi(z, w) \, f(w) \, e^{-\varphi(w)} \, d\lambda(w) . $$ {#eq:berg-weight}
3. Cho $\Omega_0 \subseteq \Omega$ là một tập mở khác rỗng, và cho $\varphi_0$ là một trọng như vậy trên $\Omega_0$ thỏa mãn $\varphi \le \varphi_0$ trên $\Omega_0$. Khi đó $K_\varphi(z, z) \le K_{\varphi_0}(z, z)$ với mọi $z \in \Omega_0$.
4. Hàm $z \mapsto \log K_\varphi(z, z)$, với quy ước $\log 0 = -\infty$, đa điều hòa dưới trên $\Omega$. Hàm này có thể bằng $-\infty$ trên cả một thành phần.
:::

::: proof
*Phần 1.* Chọn $\delta > 0$ sao cho tập $Q_\delta$ gồm mọi điểm của các đa đĩa đóng bán kính $\delta$ có tâm tại các điểm của $Q$ là một tập con compact của $\Omega$, và giả sử $\varphi \le M$ trên $Q_\delta$. Khi đó $\lvert f \rvert^2 \le e^M \lvert f \rvert^2 e^{-\varphi}$ trên $Q_\delta$. Vậy @eq:hsev-l2-mean trên các đa đĩa này cho ta cận với $C^2 = e^M (\pi \delta^2)^{-n}$. Nói riêng, $\lVert f \rVert_\varphi = 0$ chỉ khi $f = 0$. Một dãy Cauchy $(f_k)$ hội tụ đều địa phương đến một hàm $f \in \mathcal{O}(\Omega)$. Theo @thm:mct-fatou, $\lVert f - f_k \rVert_\varphi^2 \le \liminf_{l} \lVert f_l - f_k \rVert_\varphi^2$, và vế phải dần đến 0 khi $k \to \infty$. Vậy $f \in A^2(\Omega, \varphi)$ và $f_k \to f$ trong không gian này.

*Phần 2 và 3.* Các chứng minh của phần 3 của @prop:berg-space và của @thm:berg-kernel chỉ dùng cận đối với các tập compact và tính đầy đủ. Trong phần 3, hạn chế của $f$ lên $\Omega_0$ không có chuẩn lớn hơn, vì $e^{-\varphi_0} \le e^{-\varphi}$.

*Phần 4.* Ta có $\log K_\varphi(z, z) = \sup \{ \log \lvert f(z) \rvert^2 : \lVert f \rVert_\varphi \le 1 \}$. Mỗi hàm $\log \lvert f \rvert^2$ đều đa điều hòa dưới. Hàm $K_\varphi(z, z)$ liên tục và hữu hạn, nên lôgarit của hàm này nửa liên tục trên và nhỏ hơn $\infty$. Bây giờ ta dùng phần 2 của @prop:plsh-calculus.
:::

::: example ex:berg-weight (Một trọng có cực điểm)
Cho $\Omega = \Delta$ và $\varphi = \log \lvert z \rvert^2$. Theo @lem:dbar-vanish, mỗi $f \in A^2(\Delta, \varphi)$ có $f(0) = 0$. Vậy $f = z g$, và $\lVert f \rVert_\varphi = \lVert g \rVert$ với $g \in A^2(\Delta)$. Do đó các lũy thừa $z^k$ với $k \ge 1$ là một hệ trực giao đầy đủ, với $\lVert z^k \rVert_\varphi^2 = \int_\Delta \lvert z \rvert^{2k-2} \, d\lambda = \frac{\pi}{k}$. Vậy
$$ K_\varphi(z, w) = \frac1\pi \sum_{k=1}^\infty k \, (z \bar w)^k = \frac{z \bar w}{\pi (1 - z \bar w)^2} . $$
Ở đây $K_\varphi(0, 0) = 0$, và $\log K_\varphi(z, z)$ bằng $-\infty$ tại 0. Trên $\Delta$ ta có $\varphi \le 0$, và quả thật $K_\varphi(z, z) \le K_\Delta(z, z)$.
:::

::: check chk:berg-kernel
1. Cho $f(z) = 1 + 2 i z$ trên $\Delta$. Tính $(f, z)$ và $(z, f)$, và tìm hàm $K_w$ với $w = \frac{i}{2}$.
2. Cho $\Omega$ là hợp của hai tập mở rời nhau $\Omega_1$ và $\Omega_2$. Hàm $K_\Omega(z, w)$ là gì khi $z \in \Omega_1$ và $w \in \Omega_2$, và khi $z, w \in \Omega_1$?
3. Phần nào trong chứng minh của @prop:berg-weight không còn đúng nếu $\varphi$ không bị chặn trên ở gần một điểm?
:::
