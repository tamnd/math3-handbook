---
title: "Công thức tích phân Weyl"
source: content/G12-lie-groups/09-weyl-formulas/02-wint-integration.md
source_hash: "89dec368"
translator: agent
reviewed_by: ""
---

Một hàm lớp trên $G$ được xác định bởi các giá trị của nó trên $T$. Vậy tích phân của nó trên $G$ phải là một tích phân trên $T$. Nhưng các lớp liên hợp có kích thước khác nhau. Ánh xạ
$$ q \colon G/T \times T \to G , \qquad q(gT, t) = gtg^{-1} , $$
của @eq:mtor-q cho ta biết kích thước đó.

## Hàm trọng số

Với $t \in T$, cho
$$ J(t) = \prod_{\alpha \in \Phi^+} |1 - e^{-\alpha}(t)|^2 = \prod_{\alpha \in \Phi} (1 - e^{\alpha}(t)) . $$ {#eq:wint-density}
Hai tích bằng nhau, vì $\overline{e^\alpha(t)} = e^{-\alpha}(t)$. Theo @lem:mtor-regular, $J(t) = 0$ khi và chỉ khi $t$ kỳ dị. Ta cần khối lượng toàn phần của $J$, và để có nó, ta cần đồng nhất thức mẫu thức của A9.

::: lemma lem:wint-denominator (Mẫu thức trên xuyến) {lean="none: phát biểu dùng mẫu thức Weyl, mà thư viện này chưa định nghĩa"}
Với $w \in W$, cho $\det(w) = \pm1$ là định thức của $w$ trên $i\mathfrak{t}$. Khi đó $w\rho - \rho$ là một tổng các nghiệm, nên nó nằm trong $X^*(T)$, và
$$ \prod_{\alpha \in \Phi^+} (1 - e^{-\alpha}) = \sum_{w \in W} \det(w)\, e^{w\rho - \rho} \quad \text{trên } T , \qquad \int_T J(t) \, dt = |W| . $$ {#eq:wint-denominator}
:::

::: proof
Nếu $\Phi$ rỗng thì mọi số hạng là $1$. Nếu không, ta dùng @prop:mtor-roots-a9 và @thm:mtor-weyl-roots để chuyển sang hệ nghiệm của A9. Phép phản xạ $s_i$ của $\alpha_i$ đưa $\alpha_i$ đến $-\alpha_i$ và hoán vị các nghiệm dương khác (@lem:wgrp-simple-permutes). Vậy $s_i\rho = \rho - \alpha_i$, và do đó $\rho(\alpha_i^\vee) = 1$. Các $s_i$ sinh ra $W$, và $W$ hoán vị các nghiệm, nên $w\rho - \rho$ là một tổng các nghiệm với mỗi $w$.

Đẳng thức thứ nhất là @prop:wchf-denominator, nhân với $e^{-\rho}$. Dấu $\varepsilon(w)$ của A9 là $\det(w)$, vì mỗi phép phản xạ có định thức $-1$. Sau phép nhân, cả hai vế là các tổ hợp của các $e^\beta$ với $\beta$ trong dàn nghiệm $\mathbb{Z}\Phi \subseteq X^*(T)$. Quy tắc đưa $e^\beta$ đến hàm $e^\beta$ trên $T$ bảo toàn tổng và tích, nên đẳng thức đúng cho các hàm trên $T$.

Cho $H_\rho \in i\mathfrak{t}$ là phần tử với $(H_\rho, H) = \rho(H)$ đối với tích vô hướng @eq:mtor-form. Vì $\rho(\alpha_i^\vee) > 0$ với mọi $i$, nó nằm trong buồng $C$, nên chỉ $w = e$ giữ cố định $\rho$ (@thm:mtor-weyl-roots). Vậy $|W|$ trọng $w\rho - \rho$ đôi một khác nhau. Với các trọng $\mu, \nu$ khác nhau, trung bình của $e^\mu\overline{e^\nu} = e^{\mu - \nu}$ trên $T$ là $0$, và với $\mu = \nu$ nó là $1$. Vậy trung bình của bình phương giá trị tuyệt đối của tổng là $|W|$, và bình phương này là $J$.
:::

## Công thức

Nhóm $G$ tác động lên $G/T$. Cho $d(gT)$ là độ đo ảnh của $dg$ trên $G/T$ qua ánh xạ $G \to G/T$. Nó bất biến và có khối lượng toàn phần $1$, và
$$ \int_{G/T} F(gT) \, d(gT) = \int_G F(gT) \, dg . $$ {#eq:wint-quotient}

::: theorem thm:wint-integration (Công thức tích phân Weyl) {lean="none: chứng minh cần tính liên hợp của các xuyến tối đại, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact liên thông với một xuyến tối đại $T$. Với mỗi hàm liên tục $f \colon G \to \mathbb{C}$
$$ \int_G f(x) \, dx = \frac{1}{|W|}\int_T \Big( \int_{G/T} f(gtg^{-1}) \, d(gT) \Big) \prod_{\alpha \in \Phi^+} |1 - e^{-\alpha}(t)|^2 \, dt . $$ {#eq:wint-integration}
Công thức cũng đúng với mỗi hàm Borel $f \ge 0$, và với mỗi $f \in L^1(G)$. Nếu $f$ là một hàm lớp thì
$$ \int_G f(x) \, dx = \frac{1}{|W|}\int_T f(t)\, J(t) \, dt . $$ {#eq:wint-class}
:::

Đây là **công thức tích phân Weyl**.

::: proof
Nếu $G = T$ thì cả hai vế là $\int_T f(t) \, dt$. Vậy cho $T \ne G$.

*Các dạng.* Ta dùng phép tách $\mathfrak{g} = \mathfrak{m} \oplus \mathfrak{t}$ và các định hướng trong chứng minh của @thm:mtor-conjugacy. Chọn một phần tử thể tích trên $\mathfrak{m}$ và một phần tử thể tích trên $\mathfrak{t}$ theo các định hướng này, và lấy tích của chúng trên $\mathfrak{g}$. Các phép tịnh tiến trái biến chúng thành các dạng bất biến có bậc cao nhất: $\omega_G$ trên $G$, $\omega_T$ trên $T$, và $\omega_{G/T}$ trên $G/T$. Dạng cuối cùng được định nghĩa tốt, vì $\operatorname{Ad}(s)|_{\mathfrak{m}}$ có định thức $1$ với $s \in T$. Lấy tích phân theo mỗi dạng cho một độ đo bất biến, và cả ba khối lượng toàn phần đều dương. Trên $G$ và trên $T$, các độ đo này là các bội của các độ đo Haar. Trên $G/T$, cho $\nu$ là một độ đo bất biến có khối lượng toàn phần $1$. Với $F$ liên tục và mỗi $g \in G$, ta có $\int F(gx) \, d\nu(x) = \int F \, d\nu$. Ta lấy trung bình theo $g$ và đổi thứ tự các tích phân. Với mỗi $x$, trung bình của $F(gx)$ là $\int_G F(gT) \, dg$, nên $\nu = d(gT)$.

*Định thức Jacobi.* Theo @eq:mtor-jacobian, dạng kéo lùi $q^*\omega_G$ là tích của $\omega_{G/T}$ và $\omega_T$ nhân với định thức của $\operatorname{Ad}(t^{-1}) - 1$ trên $\mathfrak{m}$. Ta tính định thức này trên $\mathfrak{m}_{\mathbb{C}}$. Không gian này bất biến dưới $T$ và là một phần bù của $\mathfrak{t}_{\mathbb{C}}$, nên nó là tổng của các $\mathfrak{g}_\alpha$ (@eq:mtor-root-spaces). Chúng có số chiều $1$ (@prop:mtor-roots-a9), và $\operatorname{Ad}(t^{-1})$ tác động lên $\mathfrak{g}_\alpha$ bởi $e^{-\alpha}(t)$. Vậy định thức là
$$ \prod_{\alpha \in \Phi} (e^{-\alpha}(t) - 1) = \prod_{\alpha \in \Phi^+} |e^{-\alpha}(t) - 1|^2 = J(t) . $$

*Bậc.* Cho $f$ trơn. Bậc của $q$ là $|W|$ (@eq:mtor-degree), nên tích phân của $q^*(f\omega_G)$ là $|W|$ lần tích phân của $f\omega_G$ (@def:drc-degree). Với một hằng số $c > 0$ gom ba khối lượng toàn phần lại, điều này nói rằng
$$ |W|\int_G f(x) \, dx = c\int_T\int_{G/T} f(gtg^{-1})\, J(t) \, d(gT) \, dt . $$
Với $f = 1$, vế phải là $c|W|$ theo @lem:wint-denominator, nên $c = 1$. Mỗi hàm liên tục là giới hạn đều của các hàm trơn, và cả hai vế thay đổi ít khi $f$ thay đổi ít. Vậy công thức đúng với $f$ liên tục.

*Các hàm Borel.* Vế phải của @eq:wint-integration là tích phân của $f$ theo một độ đo Borel hữu hạn trên $G$, cụ thể là ảnh dưới $q$ của độ đo $|W|^{-1}J(t) \, d(gT) \, dt$. Tích phân của mỗi hàm liên tục theo độ đo này bằng tích phân theo độ đo Haar. Vậy hai độ đo trùng nhau (@thm:rmk-riesz), và công thức đúng với các hàm Borel $f \ge 0$ và với $f$ khả tích.

*Các hàm lớp.* Nếu $f$ là một hàm lớp thì $f(gtg^{-1}) = f(t)$, và tích phân bên trong là $f(t)$.
:::

::: example ex:wint-so3 (Phép quay và quaternion đơn vị)
*$SO(3)$.* Cho $T$ gồm các phép xoay $R(\theta)$ quanh trục $z$. Theo @ex:mtor-coroots, các nghiệm là $\pm\alpha$ với $e^\alpha(R(\theta)) = e^{i\theta}$. Vậy $J = |1 - e^{-i\theta}|^2 = 2 - 2\cos\theta$, và $|W| = 2$. Với một hàm lớp
$$ \int_{SO(3)} f = \frac12 \int_{-\pi}^{\pi} f(R(\theta))\,(2 - 2\cos\theta) \, \frac{d\theta}{2\pi} = \int_0^\pi f(R(\theta))\, \frac{1 - \cos\theta}{\pi} \, d\theta , $$
vì $R(\theta)$ và $R(-\theta)$ liên hợp với nhau. Đây là mật độ của góc trong @eq:lhaa-angle.

*$SU(2)$.* Ở đây $e^\alpha(d(t)) = e^{2it}$, nên $J = |1 - e^{-2it}|^2 = 4\sin^2t$. Ta được mật độ $\frac2\pi\sin^2t$ trên $[0, \pi]$, như trong @thm:sutw-integration.
:::

## Các trị riêng của một ma trận unita ngẫu nhiên

::: corollary cor:wint-eigenvalues (Trị riêng của một ma trận unita ngẫu nhiên) {lean="none: chứng minh cần công thức tích phân Weyl, mà thư viện này chưa phát biểu"}
Cho $f$ là một hàm liên tục trên $U(1)^n$ không thay đổi khi các biến của nó được hoán vị. Với $g \in U(n)$, cho $f(g)$ là giá trị của nó tại các trị riêng của $g$, kể cả bội. Khi đó
$$ \int_{U(n)} f(g) \, dg = \frac{1}{n!\,(2\pi)^n}\int_{[0, 2\pi]^n} f(e^{i\theta_1}, \dots, e^{i\theta_n}) \prod_{j<k} |e^{i\theta_j} - e^{i\theta_k}|^2 \, d\theta_1 \cdots d\theta_n . $$ {#eq:wint-eigenvalues}
:::

::: proof
Cho $T$ là xuyến các ma trận đường chéo. Hàm $f$ trên $T$ liên tục và bất biến dưới $W = S_n$, nên theo @cor:mtor-classes nó mở rộng thành một hàm lớp liên tục duy nhất, và đó là $f(g)$. Các nghiệm dương là $\theta_j - \theta_k$ với $j < k$, và $|1 - e^{-i(\theta_j - \theta_k)}| = |e^{i\theta_j} - e^{i\theta_k}|$. Bây giờ dùng @eq:wint-class với $|W| = n!$.
:::

Vậy các góc $(\theta_1, \dots, \theta_n)$, theo một thứ tự ngẫu nhiên, có mật độ $\frac{1}{n!(2\pi)^n}\prod_{j<k} |e^{i\theta_j} - e^{i\theta_k}|^2$. Với $n = 2$, nó là $\frac{1}{4\pi^2}(1 - \cos(\theta_1 - \theta_2))$, xem @fig:wint-density.

::: figure fig:wint-density {fig=g12-wint-density width=0.72}
Mật độ của hai góc của một ma trận ngẫu nhiên của $U(2)$, trên hình vuông $[0, 2\pi]^2$ có các cạnh đối diện được dán với nhau. Nó bằng $0$ trên đường chéo $\theta_1 = \theta_2$ và lớn nhất khi $\theta_1 = \theta_2 \pm \pi$. Các điểm là các góc của $400$ ma trận ngẫu nhiên, mỗi ma trận với hai góc theo một thứ tự ngẫu nhiên.
:::

Cho $0 < \varepsilon < \pi$. Hiệu $\psi$ giữa hai góc của hai trị riêng của một ma trận ngẫu nhiên của $U(2)$ có mật độ $\frac{1}{2\pi}(1 - \cos\psi)$ trên $[-\pi, \pi]$. Vậy xác suất để $|\psi| < \varepsilon$ là $\frac1\pi(\varepsilon - \sin\varepsilon)$, khoảng $\frac{\varepsilon^3}{6\pi}$ khi $\varepsilon$ nhỏ. Với hai điểm độc lập, xác suất này là $\frac\varepsilon\pi$. Người ta nói rằng các trị riêng đẩy nhau (@fig:wint-spacing).

::: figure fig:wint-spacing {fig=g12-wint-spacing width=0.95}
Trái: $20$ trị riêng của một ma trận ngẫu nhiên của $U(20)$. Phải: $20$ điểm ngẫu nhiên độc lập. Các trị riêng được trải đều hơn.
:::

::: pitfall pit:wint-weight (Hai nhân tử dễ quên)
Nếu bạn bỏ $J$, bạn nhận được trung bình trên $T$ chứ không phải trên $G$. Với $U(2)$, trung bình của $|\operatorname{tr} t|^2$ trên $T$ là $2$, nhưng trên $G$ nó là $1$. Nếu bạn bỏ $\frac{1}{|W|}$ thì hàm $1$ có trung bình $|W|$. Trước hết hãy kiểm tra mỗi công thức như vậy với $f = 1$.
:::

::: check chk:wint-integration
1. Viết $J$ cho $SU(3)$ với các góc $\theta_1, \theta_2, \theta_3$ và $\theta_1 + \theta_2 + \theta_3 = 0$.
2. Tính trung bình của $|\operatorname{tr} g|^4$ trên $U(2)$ từ mật độ của $\psi$.
3. @thm:wint-integration nói gì nếu $G$ là một xuyến?
:::
