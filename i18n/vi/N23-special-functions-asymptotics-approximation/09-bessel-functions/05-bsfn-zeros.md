---
title: "Các không điểm"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/05-bsfn-zeros.md
source_hash: "de6d838a"
translator: agent
reviewed_by: ""
---

Trong phần mở đầu, các không điểm của $J_n$ là các âm của mặt trống và các vòng tối của một ngôi sao. N4 đã chỉ ra với $\nu \ge 0$ rằng $J_\nu$ có vô hạn không điểm dương, với khoảng cách giữa chúng tiến tới $\pi$. Bây giờ ta tìm mọi không điểm, kể cả các không điểm phức, và nói rõ không điểm thứ $k$ nằm ở đâu. Trong mục này, $\nu$ là số thực và $\nu > -1$.

## Thực và đơn

Theo @eq:bsfn-series, ta có $z^{-\nu} J_\nu(z) = 2^{-\nu} G_\nu(z^2)$, và $G_\nu$ là hàm nguyên với $G_\nu(0) = 1/\Gamma(\nu + 1) \ne 0$. Vậy các không điểm của $J_\nu$ là các căn bậc hai của các không điểm của $G_\nu$.

::: theorem thm:bsfn-zeros (Các không điểm của $J_\nu$) {lean="none: Mathlib không có định lý nào về các không điểm của hàm Bessel loại một"}
Cho $\nu > -1$. Mọi không điểm của hàm nguyên $z^{-\nu} J_\nu(z)$ đều thực và đơn, và có vô hạn không điểm. Chúng là các số $\pm j_{\nu,k}$, trong đó
$$ 0 < j_{\nu,1} < j_{\nu,2} < \cdots , \qquad j_{\nu,k} \to \infty . $$
:::

Kế hoạch: hàm $J_\nu(ar)$ là một hàm riêng trên $0 < r < 1$ với trị riêng $a^2$, nếu $a$ là một không điểm. Cũng như đối với một ma trận đối xứng, một đồng nhất thức cho hai hàm riêng cho thấy các trị riêng là thực.

::: proof
*Một đồng nhất thức.* Với $a \in \mathbb{C}$ và $r > 0$, đặt $u_a(r) = \big( \frac r2 \big)^\nu G_\nu(a^2 r^2)$. Khi $a > 0$, hàm này là $a^{-\nu} J_\nu(ar)$. Từ phương trình Bessel, hoặc từ chuỗi,
$$ (r u_a')' + \Big( a^2 r - \frac{\nu^2}{r} \Big) u_a = 0 . $$
Cho thêm $b \in \mathbb{C}$. Ta nhân phương trình này với $u_b$ rồi trừ đi đẳng thức tương tự, trong đó $a$ và $b$ đổi chỗ cho nhau:
$$ \big( r (u_a' u_b - u_a u_b') \big)' = (b^2 - a^2) \, r \, u_a u_b . $$
Khi $r \to 0$, ta có $u_a = c r^\nu + O(r^{\nu + 2})$ và $u_a' = c \nu r^{\nu-1} + O(r^{\nu + 1})$ với $c = 2^{-\nu} G_\nu(0)$, và $c$ không phụ thuộc $a$. Vậy trong $r(u_a' u_b - u_a u_b')$, các số hạng có $r^{2\nu}$ triệt tiêu nhau, và phần còn lại là $O(r^{2\nu+2})$. Phần này tiến tới 0 vì $\nu > -1$. Cũng vì lý do đó, $r u_a u_b = O(r^{2\nu + 1})$ khả tích. Do đó
$$ (b^2 - a^2) \int_0^1 r \, u_a(r) \, u_b(r) \, dr = u_a'(1) \, u_b(1) - u_a(1) \, u_b'(1) . $$ {#eq:bsfn-lommel}

*Các không điểm của $G_\nu$ là dương.* Cho $G_\nu(a^2) = 0$. Các hệ số của $G_\nu$ là số thực. Nếu $a^2$ không thực, đặt $b = \bar a$. Khi đó $u_b = \overline{u_a}$, và $u_a(1) = u_b(1) = 0$. Vậy @eq:bsfn-lommel cho $\int_0^1 r |u_a|^2 dr = 0$, nhưng $u_a$ khác 0 ở gần 0. Đây là một mâu thuẫn. Nếu $a^2 \le 0$ thì mọi số hạng của chuỗi của $G_\nu(a^2)$ đều $\ge 0$ và số hạng đầu tiên là dương. Vậy $G_\nu(a^2) > 0$, lại là một mâu thuẫn.

*Chúng là đơn.* Cho $a > 0$ và $u_a(1) = 0$. Ta chia @eq:bsfn-lommel cho $b^2 - a^2$ rồi cho $b \to a$. Vì $u_b(1) = 2^{-\nu} G_\nu(b^2)$,
$$ \int_0^1 r \, u_a(r)^2 \, dr = u_a'(1) \; 2^{-\nu} G_\nu'(a^2) . $$ {#eq:bsfn-simple}
Vế trái là dương, nên $G_\nu'(a^2) \ne 0$. Với $z \ne 0$, đạo hàm của $G_\nu(z^2)$ là $2z G_\nu'(z^2)$, nên các không điểm của $z^{-\nu} J_\nu$ cũng là đơn.

*Có vô hạn không điểm.* Tại các điểm $x$ có $\omega = k\pi$, côsin trong @eq:bsfn-leading là $(-1)^k$. Vậy $J_\nu$ đổi dấu giữa hai điểm liên tiếp như thế, nếu chúng đủ lớn. Các không điểm của một hàm nguyên không đồng nhất bằng 0 không có điểm giới hạn, nên ta có thể đánh số chúng, và $j_{\nu,k} \to \infty$.
:::

Điều kiện $\nu > -1$ là cần thiết. Với $-2 < \nu < -1$, có hai không điểm không thực, và @exr:bsfn-hurwitz hỏi tại sao.

::: proposition prop:bsfn-interlacing (Tính xen kẽ) {lean="none: Mathlib không có định lý nào về các không điểm của hàm Bessel loại một"}
Với $\nu > -1$ và $k \ge 1$
$$ j_{\nu,k} < j_{\nu+1,k} < j_{\nu,k+1} . $$
:::

::: proof
Với $\nu \ge 0$, đây là @ex:frob-interlace, và lập luận ấy dùng được với $\nu > -1$. Theo @eq:bsfn-derivative
$$ (x^{-\nu} J_\nu)' = -x^{-\nu} J_{\nu+1} , \qquad (x^{\nu+1} J_{\nu+1})' = x^{\nu+1} J_\nu . $$ {#eq:bsfn-two-derivatives}
Theo công thức thứ nhất, $J_\nu$ và $J_{\nu+1}$ không có không điểm dương chung, vì các không điểm của $J_\nu$ là đơn. Theo định lý Rolle, $J_{\nu+1}$ có một không điểm giữa hai không điểm liên tiếp của $J_\nu$. Hàm $x^{\nu+1} J_{\nu+1}(x)$ là $x^{2\nu+2}$ nhân với một hàm liên tục, nên với $\nu > -1$ hàm này bằng 0 tại 0. Theo công thức thứ hai, $J_\nu$ có một không điểm giữa 0 và $j_{\nu+1,1}$, và một không điểm giữa hai không điểm liên tiếp của $J_{\nu+1}$. Do đó các không điểm của hai hàm xen kẽ nhau, và $j_{\nu,1}$ là không điểm đầu tiên.
:::

## Không điểm thứ $k$ nằm ở đâu?

Số hạng chính @eq:bsfn-leading bằng 0 khi $\omega = k\pi - \frac\pi2$, tức là khi
$$ x = \beta_{\nu,k} = \Big( k + \frac\nu2 - \frac14 \Big) \pi . $$ {#eq:bsfn-beta-k}
Vậy có một không điểm của $J_\nu$ ở gần $\beta_{\nu,k}$ với $k$ lớn. Nhưng đó có phải là không điểm thứ $k$ không? Công thức tiệm cận chỉ thấy các $x$ lớn, và không biết có bao nhiêu không điểm ở phía trước. Ta cần một phép đếm, và một phép biến dạng cho ta phép đếm ấy: ta di chuyển $\nu$ đến giá trị $\frac12$, tại đó ta biết mọi không điểm. @fig:bsfn-zeros cho thấy các không điểm như là các hàm của $\nu$.

::: figure fig:bsfn-zeros {fig=n23-bsfn-zeros width=0.85}
Bốn không điểm đầu tiên $j_{\nu,k}$ như là các hàm của $\nu$ trên $-1 < \nu \le 5$. Tất cả đều tăng. Với $\nu > 0$, đây là @prop:bsfn-zero-derivative, và về phần còn lại, xem [@watson1922, Mục 15.6]. Khi $\nu \to -1$, không điểm đầu tiên tiến tới 0, và các không điểm khác tiến tới $j_{1,1}, j_{1,2}, j_{1,3}$. Các dấu chấm là các không điểm tại $\nu = -\frac12$, có giá trị $(k - \frac12)\pi$, và tại $\nu = \frac12$, có giá trị $k\pi$.
:::

::: theorem thm:bsfn-mcmahon (Khai triển McMahon) {lean="none: Mathlib không có định lý nào về các không điểm của hàm Bessel loại một"}
Cho $\nu > -1$ và $\beta = \beta_{\nu,k}$. Khi $k \to \infty$,
$$ j_{\nu,k} = \beta - \frac{4\nu^2 - 1}{8\beta} + O(k^{-3}) , $$ {#eq:bsfn-mcmahon}
trong đó hằng số chỉ phụ thuộc $\nu$.
:::

Kế hoạch: trước hết ta tìm một ước lượng cho $J_\nu$, đều theo $\nu$. Ước lượng này cho đúng một không điểm trong mỗi khoảng $(\beta_{\nu,k} - \frac\pi2, \beta_{\nu,k} + \frac\pi2)$ kể từ một $k$ nào đó trở đi. Sau đó ta đếm các không điểm ở phía trước một khoảng như thế bằng định lý Hurwitz. Cuối cùng ta giải để tìm không điểm.

::: proof
*Bước 1: một ước lượng đều.* Cho $N \subset (-1, \infty)$ là một khoảng compact chứa $\nu$ và $\frac12$. Tồn tại một hằng số $C$ sao cho với mọi $\mu \in N$ và $x \ge 1$, khi đặt $\omega = \omega_\mu(x)$,
$$ \Big| \sqrt{\tfrac{\pi x}{2}} \, J_\mu(x) - \cos \omega \Big| \le \frac Cx , \qquad \Big| \sqrt{\tfrac{\pi x}{2}} \, J_\mu'(x) + \sin \omega \Big| \le \frac Cx . $$ {#eq:bsfn-uniform}
Đối với ước lượng thứ nhất, lấy một $\ell \ge 1$ sao cho $\ell \ge |\mu| - \frac12$ với mọi $\mu \in N$, và dùng @prop:bsfn-hankel-bound. Các số $a_k(\mu)$ với $1 \le k \le \ell$ bị chặn trên $N$. Điều tương tự đúng đối với các cấp $\mu + 1$. Bây giờ $J_\mu' = \frac\mu x J_\mu - J_{\mu+1}$ theo @eq:bsfn-two-derivatives, và $\omega_{\mu+1} = \omega_\mu - \frac\pi2$, nên $\cos \omega_{\mu+1} = \sin \omega_\mu$. Từ đó suy ra ước lượng thứ hai.

*Bước 2: một không điểm trong mỗi khoảng.* Đặt $I_k(\mu) = (\beta_{\mu,k} - \frac\pi2, \beta_{\mu,k} + \frac\pi2)$. Khi $x$ chạy trong $I_k(\mu)$, số $\omega$ chạy từ $(k - 1)\pi$ đến $k\pi$. Chọn $K$ sao cho $x \ge 1$ và $\frac Cx < \frac12$ trên $I_k(\mu)$ với mọi $k \ge K$ và $\mu \in N$. Tại hai đầu mút, $\cos \omega = \pm 1$ với dấu trái nhau, nên $J_\mu$ khác 0 tại đó và có một không điểm trong $I_k(\mu)$. Tại mỗi không điểm $|\cos \omega| < \frac12$, do đó $|\sin \omega| > \frac12$, và theo @eq:bsfn-uniform, $J_\mu'$ có dấu của $-\sin \omega$. Dấu này là như nhau trên toàn khoảng. Nhưng tại hai không điểm liên tiếp, các đạo hàm có dấu trái nhau. Vậy có đúng một không điểm trong $I_k(\mu)$.

*Bước 3: số thứ tự của không điểm.* Cho $k \ge K$ và $\rho_\mu = \beta_{\mu,k} + \frac\pi2$, và gọi $n(\mu)$ là số không điểm của $J_\mu$ trong $(0, \rho_\mu)$. Đây là số không điểm của $w \mapsto G_\mu(\rho_\mu^2 w)$ trong đĩa đơn vị. Trên đường tròn đơn vị, hàm này không có không điểm, vì $J_\mu(\rho_\mu) \ne 0$ và mọi không điểm của $G_\mu$ là dương. Nếu $\mu_i \to \mu$ trong $N$ thì các hàm này hội tụ đều địa phương trên $\mathbb{C}$, và theo @thm:argp-hurwitz, $n(\mu_i) = n(\mu)$ với $i$ lớn. Vậy $n$ là hằng địa phương trên khoảng $N$, và do đó là hằng. Với $\mu = \frac12$, các không điểm là $\pi, 2\pi, \dots$ theo @eq:bsfn-half, và $\rho_{1/2} = (k + \frac12)\pi$. Vì thế $n(\mu) = k$ với mọi $\mu \in N$. Khoảng $I_k(\nu)$ có một không điểm, và đó là không điểm cuối cùng ở phía trước $\rho_\nu$. Vậy đó là $j_{\nu,k}$.

*Bước 4: khai triển.* Cho $x = j_{\nu,k}$ với $k \ge K$ và $x = \beta + \varepsilon$ với $|\varepsilon| < \frac\pi2$. Khi đó $\omega = k\pi - \frac\pi2 + \varepsilon$, nên $\cos \omega = (-1)^k \sin \varepsilon$ và $\sin \omega = -(-1)^k \cos \varepsilon$. Theo bước 1, $\sin \varepsilon = O(\frac1x)$, nên $\varepsilon = O(\frac1x)$. Ta đưa điều này vào @eq:bsfn-j-expansion với $\ell = 3$. Ở đó $P_3 = 1 + O(x^{-2})$ và $Q_3 = \frac{a_1(\nu)}{x}$, nên
$$ 0 = P_3 \sin \varepsilon + Q_3 \cos \varepsilon + O(x^{-3}) , \qquad \tan \varepsilon = - \frac{a_1(\nu)}{x} + O(x^{-3}) . $$
Do đó $\varepsilon = -\frac{a_1(\nu)}{x} + O(x^{-3})$. Cuối cùng $\frac1x = \frac1\beta + O(\beta^{-3})$ và $a_1(\nu) = \frac{4\nu^2 - 1}{8}$.
:::

Khi lấy thêm số hạng của $P$ và $Q$, cùng phép tính ấy cho bao nhiêu số hạng tùy ý, với các lũy thừa lẻ của $\frac1\beta$. Chuỗi này là **khai triển McMahon** [@mcmahon1894]. Số hạng tiếp theo của nó là $-\frac{4 (4\nu^2 - 1)(28\nu^2 - 31)}{3 \, (8\beta)^3}$ [@olver2026, Mục 10.21(vi)].

::: example ex:bsfn-mcmahon (Các không điểm của $J_0$)
Với $\nu = 0$, ta có $\beta = (k - \frac14)\pi$, và hai số hạng đầu tiên là $\beta + \frac{1}{8\beta}$.

| $k$ | $j_{0,k}$ | $\beta + \frac{1}{8\beta}$ | sai số |
|---|---|---|---|
| 1 | 2.4048256 | 2.4092461 | $4.4 \cdot 10^{-3}$ |
| 2 | 5.5200781 | 5.5205236 | $4.5 \cdot 10^{-4}$ |
| 3 | 8.6537279 | 8.6538484 | $1.2 \cdot 10^{-4}$ |
| 1000 | 3140.8072952251 | 3140.8072952251 | $2.6 \cdot 10^{-12}$ |

Sai số ở đây là giá trị xấp xỉ trừ không điểm. Điều này trả lời câu hỏi của @sec:bsfn-opening: đối với $j_{0,1000}$, không cần bảng không điểm nào, và hai số hạng cho 14 chữ số đúng.
:::

## Tích và các tổng lũy thừa

::: theorem thm:bsfn-product (Tích cho $J_\nu$) {lean="none: dựa vào định lý phân tích Hadamard, không có trong Mathlib"}
Cho $\nu > -1$. Với $z$ trong mặt phẳng có vết cắt
$$ J_\nu(z) = \frac{(z/2)^\nu}{\Gamma(\nu + 1)} \prod_{k=1}^{\infty} \Big( 1 - \frac{z^2}{j_{\nu,k}^2} \Big) . $$ {#eq:bsfn-product}
Tổng $\sum_k j_{\nu,k}^{-2}$ hữu hạn, và tích hội tụ tuyệt đối và đều địa phương trên $\mathbb{C}$.
:::

::: proof
Ta tìm cấp của $G_\nu$. Theo @eq:bsfn-gamma-bound, các số hạng của chuỗi của nó không vượt quá $C \, y^m/(m!)^2$ với $y = \frac{|w|}{2}$. Do đó
$$ |G_\nu(w)| \le C \sum_{m=0}^{\infty} \frac{y^m}{(m!)^2} \le C \Big( \sum_{m=0}^{\infty} \frac{y^{m/2}}{m!} \Big)^2 = C e^{2\sqrt{y}} = C e^{\sqrt{2|w|}} . $$
Vậy cấp của $G_\nu$ không vượt quá $\frac12$. Các không điểm của $G_\nu$ là các số $j_{\nu,k}^2$, tất cả đều đơn, và $G_\nu(0) \ne 0$. Ta áp dụng @thm:ent-hadamard với $p = 0$. Kết quả là $\sum j_{\nu,k}^{-2} < \infty$, đa thức trong số mũ là một hằng số, và các thừa số là $E_0(\frac{w}{a}) = 1 - \frac wa$. Thừa số hằng là $G_\nu(0) = \frac{1}{\Gamma(\nu + 1)}$. Với $w = z^2$, đây là khẳng định cần chứng minh.
:::

Với $\nu = \frac12$, đây là tích Euler cho sin. Theo biến $z$, cấp là 1, và có thể có một thừa số $e^{cz}$. Theo biến $z^2$, cấp nhỏ hơn 1, và điều này loại trừ thừa số ấy.

::: corollary cor:bsfn-rayleigh (Các tổng Rayleigh) {lean="none: dựa vào công thức tích của mục này, không có trong Mathlib"}
Với $\nu > -1$
$$ \sum_{k=1}^{\infty} \frac{1}{j_{\nu,k}^2} = \frac{1}{4(\nu + 1)} , \qquad \sum_{k=1}^{\infty} \frac{1}{j_{\nu,k}^4} = \frac{1}{16 (\nu + 1)^2 (\nu + 2)} . $$ {#eq:bsfn-rayleigh}
:::

::: proof
Đặt $\lambda_k = j_{\nu,k}^{-2}$. Các tích riêng của $\prod (1 - \lambda_k w)$ hội tụ đều địa phương đến $\Gamma(\nu + 1) \, G_\nu(w)$. Vậy các hệ số của chúng hội tụ đến các hệ số của hàm này (@thm:cif-weierstrass):
$$ \prod_{k=1}^{\infty} (1 - \lambda_k w) = 1 - e_1 w + e_2 w^2 - \cdots , \qquad e_1 = \sum_k \lambda_k , \quad e_2 = \sum_{i < k} \lambda_i \lambda_k . $$
Từ chuỗi của $G_\nu$, ta đọc ra $e_1 = \frac{1}{4(\nu + 1)}$ và $e_2 = \frac{1}{32 (\nu + 1)(\nu + 2)}$. Đẳng thức đầu là tổng thứ nhất. Mọi số hạng là dương và $e_1$ hữu hạn, nên $e_1^2 = \sum_k \lambda_k^2 + 2 e_2$, và
$$ \sum_k \lambda_k^2 = \frac{1}{16 (\nu + 1)^2} - \frac{1}{16 (\nu + 1)(\nu + 2)} = \frac{1}{16 (\nu + 1)^2 (\nu + 2)} . $$
:::

::: example ex:bsfn-rayleigh (Âm thấp nhất mà không cần máy tính)
Các tổng này kẹp không điểm đầu tiên. Với $\nu = 0$, chúng là $\frac14$ và $\frac{1}{32}$. Số hạng đầu tiên của tổng thứ hai nhỏ hơn tổng ấy, nên $j_{0,1}^4 > 32$. Ngoài ra $\sum \lambda_k^2 \le \lambda_1 \sum \lambda_k$, nên $\lambda_1 > \frac18$ và $j_{0,1}^2 < 8$. Kết hợp lại, ta được
$$ 2.3784 < j_{0,1} < 2.8285 . $$
Cận dưới gần với $2.4048$, vì số hạng đầu tiên chiếm phần chủ yếu của tổng thứ hai.
:::

## Các không điểm di chuyển thế nào theo cấp

::: proposition prop:bsfn-zero-derivative (Đạo hàm theo cấp) {lean="none: Mathlib không có định lý nào về các không điểm của hàm Bessel loại một"}
Với mỗi $k$, hàm $\nu \mapsto j_{\nu,k}$ thuộc lớp $C^1$ trên $(-1, \infty)$. Với $\nu > 0$ và $j = j_{\nu,k}$
$$ \frac{dj}{d\nu} = \frac{2\nu}{j \, J_\nu'(j)^2} \int_0^j J_\nu(x)^2 \, \frac{dx}{x} > 0 . $$ {#eq:bsfn-zero-derivative}
:::

::: proof
*Hàm này khả vi.* Hàm $F(\nu, x) = J_\nu(x)$ thuộc lớp $C^1$ trên $(-1, \infty) \times (0, \infty)$: chuỗi của nó hội tụ đều địa phương với $\nu$ và $x$ phức, nên có thể lấy các đạo hàm riêng theo từng số hạng. Cố định $\nu_0$ và $k$. Vì $F_x \ne 0$ tại không điểm đơn $(\nu_0, j_{\nu_0,k})$, @thm:implicit-function-two-variables cho một hàm $\varphi$ lớp $C^1$ ở gần $\nu_0$ với $\varphi(\nu_0) = j_{\nu_0,k}$ và $J_\nu(\varphi(\nu)) = 0$, và ở gần điểm ấy không có không điểm nào khác. Ta phải chỉ ra rằng $\varphi(\nu)$ vẫn là không điểm thứ $k$. Lấy $c < j_{\nu_0,k} < c'$ gần không điểm. Áp dụng @thm:argp-hurwitz cho $G_\nu$ và các đĩa bán kính $c^2$ và $c'^2$, ta thấy với $\nu$ gần $\nu_0$ có $k - 1$ không điểm trong $(0, c)$ và $k$ không điểm trong $(0, c')$. Vậy $\varphi(\nu) = j_{\nu,k}$.

*Công thức.* Cho $\mu, \nu > 0$. Cũng như đối với @eq:bsfn-lommel, các phương trình Bessel của $J_\nu$ và $J_\mu$ cho
$$ \big( x (J_\nu' J_\mu - J_\nu J_\mu') \big)' = \frac{\nu^2 - \mu^2}{x} \, J_\nu J_\mu . $$
Biểu thức trong dấu ngoặc là $O(x^{\nu + \mu})$ tại 0. Ta lấy tích phân từ 0 đến $j$, trong đó $J_\nu(j) = 0$, rồi chia cho $\mu - \nu$:
$$ j \, J_\nu'(j) \, \frac{J_\mu(j) - J_\nu(j)}{\mu - \nu} = - (\nu + \mu) \int_0^j J_\nu(x) \, J_\mu(x) \, \frac{dx}{x} . $$
Cho $\mu \to \nu$. Với $\mu \ge \frac\nu2$, hàm dưới dấu tích phân không vượt quá $C x^{3\nu/2 - 1}$ trên $(0, j)$ theo @eq:bsfn-bound, nên ta có thể đưa giới hạn vào dưới dấu tích phân (@thm:mct-dominated). Do đó $j J_\nu'(j) \, F_\nu(\nu, j) = -2\nu \int_0^j J_\nu(x)^2 \frac{dx}{x}$, và $\frac{dj}{d\nu} = -\frac{F_\nu}{F_x}$ với $F_x = J_\nu'(j)$.
:::

Với $\nu = 1$ và $k = 1$, công thức cho $\frac{dj}{d\nu} = 1.347873$. Vậy ta mong đợi $j_{1.1,1} \approx 3.831706 + 0.134787 = 3.966493$, và giá trị đúng là $3.965953$. Đối với mặt trống, điều này có nghĩa là một dạng dao động có nhiều đường kính nút hơn thì có âm cao hơn, nếu số đường tròn là như nhau.

::: check chk:bsfn-zeros
1. Tại sao $J_{-1/2}(x) = 0$ đúng tại $x = (k - \frac12)\pi$, và tại sao @eq:bsfn-mcmahon không có sai số khi $\nu = \pm \frac12$?
2. Tìm $\sum_k j_{1,k}^{-2}$ và dùng tổng này để chỉ ra rằng $j_{1,1} > 2.8$.
3. Trong bước 3 của chứng minh của @thm:bsfn-mcmahon, ta dùng ở đâu điều kiện $J_\mu(\rho_\mu) \ne 0$ với mọi $\mu \in N$?
:::
