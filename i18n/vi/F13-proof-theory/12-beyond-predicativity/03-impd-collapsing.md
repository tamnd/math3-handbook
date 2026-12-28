---
title: "Một cái tên lớn cho một số thứ tự nhỏ"
source: content/F13-proof-theory/12-beyond-predicativity/03-impd-collapsing.md
source_hash: "a997cd51"
translator: agent
reviewed_by: ""
---

Một hệ thống các tên đóng dưới hữu hạn hàm, và số thứ tự đầu tiên không có tên là giới hạn của nó: đó là $\varepsilon_0$ đối với các tổng và các lũy thừa của $\omega$, và là $\Gamma_0$ đối với các hàm Veblen. Để đi tiếp, ta đặt cho giới hạn ấy một cái tên rồi bắt đầu lại. Nếu ta đếm các giới hạn này thì số thứ tự $\alpha$ đặt tên cho giới hạn thứ $\alpha$. Nhưng trước hết chính $\alpha$ phải có một cái tên, và đến một lúc nào đó việc đếm cần đến kết quả của chính nó. Lối ra là của Bachmann [@rathjensieg2024, Mục 5.3.1]. Ta đếm bằng những số thứ tự quá lớn so với mức cần thiết, và chúng có tên ngay từ đầu.

Mục này và mục tiếp theo là toán học thông thường trong lý thuyết tập hợp. Gọi $\Omega$ là số thứ tự không đếm được đầu tiên.

## Hàm ấy

::: definition def:impd-psi (Hàm $\psi$) {lean="none: dự kiến làm trong math3-lean, Mathlib không có hàm nào như vậy"}
Cho $\alpha$ là một số thứ tự, và giả sử $\psi(\xi)$ đã được định nghĩa với mọi $\xi < \alpha$. Tập $C(\alpha)$ là tập nhỏ nhất gồm các số thứ tự có những tính chất sau:

1. các số $0$ và $\Omega$ thuộc nó;
2. nếu $a$ và $b$ thuộc nó thì $a + b$ và $\omega^a$ cũng thuộc nó;
3. nếu $\xi < \alpha$ thuộc nó thì $\psi(\xi)$ cũng thuộc nó.

Giá trị $\psi(\alpha)$ là số thứ tự nhỏ nhất không thuộc $C(\alpha)$. Hàm $\psi$ này là **hàm thu gọn số thứ tự** của ta.
:::

Nói bằng lời, $C(\alpha)$ có mọi số thứ tự mà ta *dựng* được bằng các tổng, các lũy thừa của $\omega$ và các giá trị trước đó của $\psi$. Trong quy tắc 3, đối số $\xi$ cũng phải dựng được. Tập $C(\alpha)$ đếm được, vì mỗi phần tử có một cách dựng hữu hạn. Vậy $\psi(\alpha)$ là một số thứ tự đếm được, với mọi $\alpha$: [[collapsing-function|hàm thu gọn]] đưa các số thứ tự lớn đến các số thứ tự nhỏ. Ta có ngay hai tính chất nữa. Nếu $\alpha \le \beta$ thì $C(\alpha) \subseteq C(\beta)$ và $\psi(\alpha) \le \psi(\beta)$. Và nếu $\xi < \alpha$ thuộc $C(\alpha)$ thì $\psi(\xi)$ cũng vậy, và do đó $\psi(\xi) < \psi(\alpha)$.

::: example ex:impd-psi-walk (Các giá trị đầu tiên, tính bằng tay)

1. *Với $\alpha = 0$.* Quy tắc 3 không cho ta gì. Bằng các tổng và các lũy thừa, từ 0 ta đi đến mỗi số thứ tự dưới $\varepsilon_0$, và không đi đến $\varepsilon_0$. Vậy $\psi(0) = \varepsilon_0$. Ở rất xa phía trên, $C(0)$ có $\Omega, \Omega + 1, \omega^{\Omega + 1}, \dots$, và ở giữa là một khe hở lớn (@fig:impd-collapse).
2. *Với $\alpha = 1$.* Bây giờ $\varepsilon_0 = \psi(0)$ dựng được, rồi đến $\varepsilon_0 + 1$, $\omega^{\varepsilon_0 + 1}$ và mọi số thứ tự dưới $\varepsilon_1$. Vậy $\psi(1) = \varepsilon_1$, và ta đi tiếp theo cách này: $\psi(\alpha) = \varepsilon_{\alpha}$.
3. *Hàm $\psi$ ngừng tăng.* Mọi việc suôn sẻ chừng nào chính $\alpha$ còn dựng được. Gọi $\kappa = \varphi_2(0)$ là số $\alpha$ đầu tiên với $\varepsilon_{\alpha} = \alpha$. Mọi số thứ tự dưới $\kappa$ đều dựng được, và sau đó là $\Omega$ và những số lớn hơn. Vậy ta không được dùng $\psi(\kappa)$, và $\psi(\kappa + 1)$ lại là $\kappa$. Điều tương tự đúng với mọi $\alpha$ cho đến $\Omega$.
4. *Số $\Omega$ giúp ta.* Số $\Omega$ dựng được theo quy tắc 1. Vậy với $\alpha = \Omega + 1$, ta được phép dùng $\psi(\Omega) = \kappa$, và $\psi$ lại tăng: $\psi(\Omega + 1) = \varepsilon_{\kappa + 1}$ (@fig:impd-psi).
:::

::: figure fig:impd-collapse {fig=f13-impd-collapse width=0.95}
Các tập $C(0)$, $C(1)$ và $C(\Omega + 1)$ trên đường thẳng các số thứ tự, không theo tỉ lệ. Mỗi tập lấp đầy một phần đầu, cho đến $\psi(\alpha)$. Sau đó là một khe hở cho đến $\Omega$, và từ $\Omega$ trở lên lại có các phần tử.
:::

::: figure fig:impd-psi {fig=f13-impd-psi width=0.9}
Đồ thị của $\psi$, không theo tỉ lệ. Đồ thị gặp đường chéo tại $\varphi_2(0)$ và là hằng từ đó đến $\Omega$. Sau $\Omega$, đồ thị đi lên đến $\varphi_2(1)$, rồi lại là hằng cho đến $\Omega \cdot 2$.
:::

Từ $\Omega$ trở đi, $\psi(\Omega + \alpha)$ chạy qua các số epsilon kế tiếp. Nó dừng ở điểm bất động kế tiếp $\varphi_2(1)$ và chờ $\Omega \cdot 2$. Vậy mỗi số hạng $\Omega$ đếm một điểm bất động của $\alpha \mapsto \varepsilon_{\alpha}$, tức là một giá trị của $\varphi_2$. Khi $\varphi_2(\alpha) = \alpha$, việc đếm này cũng dừng lại, và $\psi$ chờ $\Omega^2$.

## Những gì dựng được

Mọi điều về $C(\alpha)$ đều suy ra từ một số thứ tự duy nhất là $\psi(\alpha)$.

::: lemma lem:impd-closed (Các tập $C(\alpha)$) {lean="none: dự kiến làm trong math3-lean, Mathlib không có hàm nào như vậy"}
Với một số epsilon $\zeta \le \Omega$, gọi $D_{\zeta}$ là tập nhỏ nhất chứa $\Omega$ và mọi số thứ tự dưới $\zeta$ và đóng dưới $a + b$ và $\omega^a$. Ta xét điều kiện
$$ \psi(\nu) < \zeta \quad \text{với mọi } \nu < \alpha \text{ thuộc } D_{\zeta} . $$ {#eq:impd-psi-least}

1. Mỗi phần tử của $D_{\zeta}$ nhỏ hơn $\zeta$ hoặc ít nhất bằng $\Omega$. Cùng với mỗi số thứ tự thuộc nó, $D_{\zeta}$ chứa các số hạng $\omega^c$ trong dạng chuẩn Cantor của số ấy và các số mũ $c$ của chúng.
2. Số $\psi(\alpha)$ là một số epsilon, và $C(\alpha) = D_{\psi(\alpha)}$. Hơn nữa, $\psi(\alpha)$ là số epsilon $\zeta$ nhỏ nhất thỏa mãn @eq:impd-psi-least.
3. Nếu $\alpha \in C(\alpha)$ thì $\psi(\alpha + 1)$ là số epsilon kế tiếp sau $\psi(\alpha)$. Nếu $\alpha \notin C(\alpha)$ thì $\psi(\alpha + 1) = \psi(\alpha)$.
4. Nếu $\lambda$ là một số giới hạn thì $\psi(\lambda) = \sup_{\alpha < \lambda} \psi(\alpha)$.
:::

::: proof
*Phần 1.* Các số thứ tự $x$ với $x < \zeta$ hoặc $x \ge \Omega$ tạo thành một lớp đóng dưới các tổng và các lũy thừa của $\omega$, vì $\zeta$ là một số epsilon. Vậy lớp này chứa mọi phần tử của $D_{\zeta}$. Khẳng định thứ hai đúng với $\Omega = \omega^{\Omega}$ và với mọi $x < \zeta$. Các số hạng của $a + b$ là các số hạng của $a$ hoặc của $b$, còn $\omega^a$ có một số hạng, với số mũ $a$.

*Phần 2.* Đặt $\zeta = \psi(\alpha)$. Mọi số thứ tự dưới $\zeta$ đều thuộc $C(\alpha)$, còn $\zeta$ thì không. Vậy $\zeta$ không phải là tổng của những số thứ tự nhỏ hơn nó và không phải là $\omega^c$ với $c < \zeta$, và $\zeta \ne 0$. Do đó $\zeta$ là một số epsilon, và $D_{\zeta} \subseteq C(\alpha)$. Để có bao hàm thức kia, ta kiểm tra quy tắc 3 cho $D_{\zeta}$. Nếu $\xi < \alpha$ thuộc $D_{\zeta}$ thì nó thuộc $C(\alpha)$. Vậy $\psi(\xi) < \psi(\alpha) = \zeta$, và $\psi(\xi) \in D_{\zeta}$. Điều này cũng chỉ ra @eq:impd-psi-least cho $\zeta$. Bây giờ cho $\zeta'$ là một số epsilon bất kỳ thỏa mãn @eq:impd-psi-least. Ta có thể giả sử $\zeta' < \Omega$. Khi đó $D_{\zeta'}$ có ba tính chất của định nghĩa, nên $C(\alpha) \subseteq D_{\zeta'}$. Vì $\zeta' \notin D_{\zeta'}$, ta được $\psi(\alpha) \le \zeta'$.

*Phần 3.* Nếu $\alpha \in C(\alpha)$ thì $\psi(\alpha) < \psi(\alpha + 1)$. Số epsilon kế tiếp thỏa mãn @eq:impd-psi-least cho $\alpha + 1$, vì $\psi(\nu) \le \psi(\alpha)$ với mọi $\nu \le \alpha$. Nếu $\alpha \notin C(\alpha) = D_{\psi(\alpha)}$ thì chính $\psi(\alpha)$ thỏa mãn @eq:impd-psi-least cho $\alpha + 1$, vì $\nu = \alpha$ không được tính đến.

*Phần 4.* Gọi $\zeta$ là cận trên nhỏ nhất ấy. Nó là một số epsilon, và $\zeta \le \psi(\lambda)$. Ta kiểm tra @eq:impd-psi-least cho $\zeta$ và $\lambda$. Cho $\nu < \lambda$ là một phần tử của $D_{\zeta}$. Chỉ có hữu hạn số thứ tự dưới $\zeta$ được dùng để dựng $\nu$. Vậy $\nu \in D_{\psi(\alpha)} = C(\alpha)$ với một $\alpha < \lambda$ nào đó, và ta có thể lấy $\alpha > \nu$. Khi đó $\psi(\nu) < \psi(\alpha) \le \zeta$.
:::

## Một bước

Mục đích của ta là tìm độ lớn của $\psi(\sigma + \Omega^{\gamma})$. Với $\gamma$ lớn, hàm $\varphi_{1 + \gamma}$ không phải là hàm thích hợp, vì $\gamma$ có thể lớn hơn các số thứ tự mà ta so sánh. Vì vậy ta chỉ lấy những chỉ số đã có mặt. Gọi $E_{\gamma}$ là lớp các số epsilon $\eta$ sao cho
$$ \varphi_{1 + \delta}(x) < \eta \quad \text{với mọi } x < \eta \text{ và mọi } \delta < \gamma \text{ có } \delta < \eta . $$ {#eq:impd-step-class}
Nếu $\gamma < \eta$ thì $\eta \in E_{\gamma}$ nói rằng $\eta$ là một giá trị của $\varphi_{1 + \gamma}$. Thật vậy, theo tính liên tục, $\varphi_{1 + \delta}(\eta) \le \eta$ với mọi $\delta < \gamma$, nên $\eta$ là một điểm bất động chung. Một giá trị của $\varphi_{1 + \gamma}$ luôn thuộc $E_{\gamma}$. Tương tự, với $\eta$ đếm được, $\eta \in E_{\Omega}$ nói rằng $\varphi_{\eta}(0) = \eta$. Số $\eta$ nhỏ nhất như vậy là $\Gamma_0$, và số kế tiếp được gọi là $\Gamma_1$.

Chứng minh dùng dạng chuẩn với cơ số $\Omega$ (@thm:oar-cantor-normal-form). Các số hạng của dạng này là $\Omega^{\delta} \cdot \beta$ với $1 \le \beta < \Omega$. Nếu $\delta = \omega^{d_1} + \dots + \omega^{d_m}$ và $\beta = \omega^{b_1} + \dots + \omega^{b_k}$ ở dạng chuẩn, với $\delta < \Omega$, thì
$$ \Omega^{\delta} \cdot \beta = \omega^{\Omega \cdot \delta + b_1} + \dots + \omega^{\Omega \cdot \delta + b_k} , \qquad \Omega \cdot \delta = \omega^{\Omega + d_1} + \dots + \omega^{\Omega + d_m} . $$ {#eq:impd-base-omega}
Theo phần 1 của bổ đề, số hạng này thuộc $D_{\zeta}$ khi và chỉ khi $\delta$ và $\beta$ nhỏ hơn $\zeta$. Và nếu $\nu$ thuộc $D_{\zeta}$ thì mọi số hạng của $\nu$ với cơ số $\Omega$ và mọi tổng các số hạng đầu của $\nu$ cũng thuộc $D_{\zeta}$.

::: lemma lem:impd-step (Một bước có độ dài $\Omega^{\gamma}$) {lean="none: dự kiến làm trong math3-lean, Mathlib không có hàm nào như vậy"}
Cho $\gamma \le \Omega$, cho $\sigma$ là một bội của $\Omega^{\gamma}$, và giả sử $\sigma \in C(\sigma)$. Khi đó $\psi(\sigma + \Omega^{\gamma})$ là phần tử nhỏ nhất của $E_{\gamma}$ lớn hơn $\psi(\sigma)$.
:::

::: proof
Ta dùng quy nạp theo $\gamma$. Đặt $\zeta = \psi(\sigma)$ và $\theta = \psi(\sigma + \Omega^{\gamma})$. Từ $\sigma \in C(\sigma)$, ta được $\zeta < \theta$.

*Bước 1: $\theta \in E_{\gamma}$.* Cho $x < \theta$, $\delta < \gamma$ và $\delta < \theta$. Ta tìm nhiều giá trị của $\varphi_{1 + \delta}$ ở dưới $\theta$.

Gọi $\alpha$ là số thứ tự nhỏ nhất $\ge \sigma$ sao cho $x$ và $\delta$ nhỏ hơn $\psi(\alpha)$. Theo phần 4 của @lem:impd-closed, $\alpha < \sigma + \Omega^{\gamma}$, và hoặc $\alpha = \sigma$ hoặc $\alpha$ là một số kế tiếp. Trong trường hợp thứ hai, $\alpha = \alpha_0 + 1$ với $\psi(\alpha_0) < \psi(\alpha)$, nên $\alpha_0 \in C(\alpha_0)$ theo phần 3. Do đó $\alpha \in C(\alpha)$ trong cả hai trường hợp.

Viết $\alpha = \sigma + \rho_1 + \rho_2$, trong đó $\rho_1$ là một bội của $\Omega^{\delta}$ và $\rho_2 < \Omega^{\delta}$, và đặt
$$ \tau_y = \sigma + \rho_1 + \Omega^{\delta} \cdot (1 + y) \quad \text{với } y \le x + 1 . $$
Khi đó $\alpha < \tau_y < \sigma + \Omega^{\gamma}$. Tổng $\sigma + \rho_1$ gồm các số hạng đầu của $\alpha$, nên nó thuộc $C(\alpha)$. Vì $\delta$ và $y$ nhỏ hơn $\psi(\alpha)$, ta được $\tau_y \in C(\alpha) \subseteq C(\tau_y)$. Vậy theo giả thiết quy nạp cho $\delta$, $\psi(\tau_{y + 1})$ là phần tử kế tiếp của $E_{\delta}$ sau $\psi(\tau_y)$. Số này lớn hơn $\delta$, nên nó là một giá trị của $\varphi_{1 + \delta}$, và ta viết
$$ \psi(\tau_{y + 1}) = \varphi_{1 + \delta}(h(y)) \quad \text{với } y \le x . $$
Hàm $h$ tăng ngặt, nên $y \le h(y)$, như trong @ex:tfr-increasing. Với $y = x$, điều này cho ta $\varphi_{1 + \delta}(x) \le \psi(\tau_{x + 1})$. Và $\psi(\tau_{x + 1}) < \theta$, vì $\tau_{x + 1}$ thuộc tập $C$ của chính nó.

*Bước 2: một cận.* Với $\delta < \gamma$ và $y < \Omega$, ta chỉ ra
$$ \psi(\sigma + \Omega^{\delta} \cdot y) \le \varphi_{1 + \delta}(\zeta + y) $$ {#eq:impd-step-bound}
bằng quy nạp theo $y$. Với $y = 0$, bất đẳng thức này là $\zeta \le \varphi_{1 + \delta}(\zeta)$. Với $y$ là một số giới hạn, cả hai vế đều liên tục. Bây giờ giả sử nó đúng với $y$, và đặt $\sigma' = \sigma + \Omega^{\delta} \cdot y$. Nếu $\sigma' \in C(\sigma')$ thì theo giả thiết quy nạp cho $\delta$, số thứ tự $\psi(\sigma' + \Omega^{\delta})$ là phần tử nhỏ nhất của $E_{\delta}$ lớn hơn $\psi(\sigma')$. Giá trị $\varphi_{1 + \delta}(\zeta + y + 1)$ là một phần tử như vậy. Nếu $\sigma' \notin C(\sigma')$ thì ta xét một $\nu$ với $\sigma' \le \nu < \sigma' + \Omega^{\delta}$. Khi đó $\sigma'$ là một tổng các số hạng đầu của $\nu$, nên $\nu \notin C(\sigma')$. Vậy, theo @eq:impd-psi-least, $\psi$ không thay đổi cho đến $\sigma' + \Omega^{\delta}$.

*Bước 3: $\theta \le \eta$ với mỗi $\eta > \zeta$ thuộc $E_{\gamma}$.* Ta có thể lấy $\eta < \Omega$. Ta kiểm tra @eq:impd-psi-least cho $\eta$. Cho $\nu < \sigma + \Omega^{\gamma}$ là một phần tử của $D_{\eta}$. Nếu $\nu \le \sigma$ thì $\psi(\nu) \le \zeta < \eta$. Nếu $\nu > \sigma$ thì $\nu = \sigma + \Omega^{\delta} \cdot \beta + \rho$ với $\delta < \gamma$, $1 \le \beta < \Omega$ và $\rho < \Omega^{\delta}$, và $\delta$ và $\beta$ nhỏ hơn $\eta$. Theo bước 2, $\psi(\nu) \le \varphi_{1 + \delta}(\zeta + \beta + 1)$. Số này nhỏ hơn $\eta$, theo @eq:impd-step-class.
:::

## Các giá trị

::: theorem thm:impd-psi-values (Các giá trị của $\psi$) {lean="none: dự kiến làm trong math3-lean, Mathlib không có hàm nào như vậy"}
Hàm $\psi$ có các giá trị sau.

| $\alpha$ | $\psi(\alpha)$ | nói bằng lời |
| --- | --- | --- |
| $\alpha \le \varphi_2(0)$ | $\varepsilon_{\alpha}$ | hàm $\psi$ đếm các số epsilon |
| $\varphi_2(0) \le \alpha \le \Omega$ | $\varphi_2(0)$ | hàm $\psi$ chờ $\Omega$ |
| $\Omega + 1$ | $\varepsilon_{\varphi_2(0) + 1}$ | hàm $\psi$ lại đếm |
| $\Omega \cdot 2$ | $\varphi_2(1)$ | mỗi $\Omega$ là một giá trị của $\varphi_2$ |
| $\Omega^{\gamma}$ với $0 < \gamma < \Gamma_0$ | $\varphi_{1 + \gamma}(0)$ | mỗi số mũ là một hàm |
| $\Omega^{\Omega}$ | $\Gamma_0$ | hàm $\psi$ dùng mọi hàm |
| $\Omega^{\Omega} \cdot 2$ | $\Gamma_1$ | hàm $\psi$ đếm các số thứ tự $\Gamma$ |
:::

::: proof
*Hàng 1 và hàng 2.* Đặt $\kappa = \varphi_2(0)$. Theo @eq:impd-psi-least, $\psi(0)$ là số epsilon nhỏ nhất. Nếu $\alpha < \kappa$ và $\psi(\alpha) = \varepsilon_{\alpha}$ thì $\alpha < \varepsilon_{\alpha}$, nên $\alpha \in C(\alpha)$ và $\psi(\alpha + 1) = \varepsilon_{\alpha + 1}$, theo phần 3 của @lem:impd-closed. Với các số giới hạn, ta dùng phần 4. Vậy $\psi(\kappa) = \varepsilon_{\kappa} = \kappa$. Bây giờ cho $\kappa \le \alpha \le \Omega$. Một phần tử $\nu < \alpha$ của $D_{\kappa}$ thì nhỏ hơn $\kappa$, nên $\psi(\nu) = \varepsilon_{\nu} < \kappa$. Do đó $\kappa$ thỏa mãn @eq:impd-psi-least cho $\alpha$, và $\psi(\alpha) = \kappa$.

*Hàng 3 và hàng 4.* Ta có $\Omega \in C(\Omega)$. Hãy dùng phần 3 của @lem:impd-closed, rồi dùng @lem:impd-step với $\sigma = \Omega$ và $\gamma = 1$.

*Hàng 5.* Lấy $\sigma = 0$ trong @lem:impd-step. Khi đó $\theta = \psi(\Omega^{\gamma})$ là phần tử nhỏ nhất của $E_{\gamma}$ lớn hơn $\varepsilon_0$. Số thứ tự $\varphi_{1 + \gamma}(0)$ là một phần tử như vậy, nên $\theta \le \varphi_{1 + \gamma}(0)$. Nếu $\gamma < \theta$ thì $\theta$ là một giá trị của $\varphi_{1 + \gamma}$, và hai số này bằng nhau. Nếu $\theta \le \gamma$ thì $\theta$ thỏa mãn @eq:impd-step-class với mọi $\delta < \theta$, nên $\theta \in E_{\Omega}$ và $\theta \ge \Gamma_0 > \gamma$, mâu thuẫn.

*Hàng 6 và hàng 7.* Đây là @lem:impd-step cho $\gamma = \Omega$, với $\sigma = 0$ và với $\sigma = \Omega^{\Omega}$.
:::

Vậy $\psi(\Omega^2) = \varphi_3(0)$ và $\psi(\Omega^{\omega}) = \varphi_{\omega}(0)$. Tại $\Omega^{\Omega}$, toàn bộ công việc của Chương 11 đã làm xong, và phía trên vẫn còn nhiều chỗ: $\Omega^{\Omega^{\Omega}}$, và mọi tháp thuộc loại này.

::: definition def:impd-bachmann-howard (Số thứ tự Bachmann-Howard) {lean="none: dự kiến làm trong math3-lean, Mathlib không có hàm nào như vậy"}
Gọi $\varepsilon_{\Omega + 1}$ là số epsilon đầu tiên sau $\Omega$. **Số thứ tự Bachmann-Howard** là $\psi(\varepsilon_{\Omega + 1})$.
:::

Số epsilon kế tiếp này là giới hạn của $\Omega + 1$, $\omega^{\Omega + 1}$, $\omega^{\omega^{\Omega + 1}}, \dots$, nên [[bachmann-howard-ordinal|số thứ tự Bachmann-Howard]] là giới hạn của các giá trị của $\psi$ tại những chỗ này. Ở đó $\psi$ ngừng tăng hẳn. Không $D_{\zeta}$ nào với $\zeta < \Omega$ có phần tử từ $\varepsilon_{\Omega + 1}$ trở đi, nên $\psi$ là hằng từ đó. Những cuốn sách khác dùng những hàm $\psi$ hoặc $\vartheta$ khác và đạt tới cùng số thứ tự này, như phần ghi chú của chương này giải thích. Bài tổng quan [@rathjensieg2024, Mục 5.3.1] có hàm của ta dưới một dạng tổng quát hơn, còn [@freund2022, Mục 3] làm việc với một hàm $\vartheta$.

::: check chk:impd-collapsing

1. Số $\varphi_2(0)$ có thuộc $C(\Omega)$ không? Nó có thuộc $C(\Omega + 1)$ không?
2. Nêu một $\alpha$ với $\psi(\alpha) = \varepsilon_{\varphi_2(0) + 2}$.
3. Giá trị $\psi(\Omega^2 \cdot 2)$ là bao nhiêu? Bạn dùng $\sigma$ và $\gamma$ nào trong @lem:impd-step?
:::
