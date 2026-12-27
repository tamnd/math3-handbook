---
title: "Các khai triển trên một đĩa"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/07-bsfn-fourier-bessel.md
source_hash: "326c0cdc"
translator: agent
reviewed_by: ""
---

Một sợi dây ở thời điểm 0 có thể có hình dạng bất kỳ, và chuỗi Fourier viết hình dạng ấy thành một tổng các hàm sin. Một mặt trống cũng có thể có hình dạng bất kỳ. Nếu hình dạng chỉ phụ thuộc khoảng cách $r$ đến tâm thì các ứng viên là các hàm $J_0(j_{0,k} r)$, bằng 0 tại mép $r = 1$. Ta có thể viết mỗi hàm $f(r)$ thành một tổng các hàm này không? Trong mục này, $\nu > -1$ và $j_k = j_{\nu,k}$.

## Tính trực giao

Ta làm việc trong không gian Hilbert $L^2((0, 1), r \, dr)$ với tích trong $\langle f, g \rangle = \int_0^1 \overline{f(r)} \, g(r) \, r \, dr$. Hàm trọng $r$ đến từ yếu tố diện tích $r \, dr \, d\theta$ của đĩa. Cũng như trong cả cuốn này, vị trí thứ nhất được lấy liên hợp. Trong N4, vị trí thứ hai được lấy liên hợp (@eq:strm-weighted), nhưng đối với các hàm thực $J_\nu(j_k r)$ thì không có gì khác nhau.

::: proposition prop:bsfn-orthogonality (Tính trực giao) {lean="none: Mathlib không có định lý nào về các không điểm của hàm Bessel loại một"}
Cho $\nu > -1$. Khi đó
$$ \int_0^1 J_\nu(j_k r) \, J_\nu(j_l r) \, r \, dr = \begin{cases} 0 , & k \ne l , \\ \frac12 J_{\nu+1}(j_k)^2 , & k = l . \end{cases} $$ {#eq:bsfn-orthogonality}
:::

::: proof
Ta dùng @eq:bsfn-lommel với $u_a(r) = a^{-\nu} J_\nu(ar)$ khi $a > 0$. Với $a = j_k$ và $b = j_l$, trong đó $k \ne l$, vế phải bằng 0. Với $a = j_k$ và $b \to a$, ta chia cho $b^2 - a^2$. Ở đây $u_a'(1) = a^{1-\nu} J_\nu'(a)$, và $u_b(1) = b^{-\nu} J_\nu(b)$ tại $b = a$ có giá trị 0 và đạo hàm $a^{-\nu} J_\nu'(a)$. Vậy
$$ a^{-2\nu} \int_0^1 J_\nu(ar)^2 \, r \, dr = \frac{a^{1-\nu} J_\nu'(a) \; a^{-\nu} J_\nu'(a)}{2a} = \frac{a^{-2\nu}}{2} J_\nu'(a)^2 . $$
Tại một không điểm của $J_\nu$, @eq:bsfn-two-derivatives cho $J_\nu'(a) = -J_{\nu+1}(a)$.
:::

Vậy nếu $f = \sum_k c_k J_\nu(j_k r)$ theo chuẩn của không gian thì các hệ số phải là
$$ c_k = \frac{2}{J_{\nu+1}(j_k)^2} \int_0^1 f(r) \, J_\nu(j_k r) \, r \, dr . $$ {#eq:bsfn-fb-coefficients}
Chuỗi với các $c_k$ này là **chuỗi Fourier-Bessel** của $f$.

## Tính đầy đủ

::: theorem thm:bsfn-complete (Các hàm $J_\nu(j_k r)$ là đầy đủ) {lean="none: Mathlib không có định lý nào về các không điểm của hàm Bessel loại một"}
Cho $\nu > -1$. Nếu $f \in L^2((0, 1), r \, dr)$ và $\int_0^1 f(r) \, J_\nu(j_k r) \, r \, dr = 0$ với mọi $k$ thì $f = 0$ hầu khắp nơi. Vậy mỗi $f$ trong không gian này là tổng của chuỗi Fourier-Bessel của nó theo chuẩn của không gian, và
$$ \int_0^1 |f(r)|^2 \, r \, dr = \frac12 \sum_{k=1}^{\infty} |c_k|^2 \, J_{\nu+1}(j_k)^2 . $$ {#eq:bsfn-parseval}
:::

Kế hoạch: ta thay $j_k$ bằng một số phức $z$. Tích phân trở thành một hàm nguyên bằng 0 tại mọi không điểm của $J_\nu$, nên ta có thể chia hàm này cho $J_\nu$. Thương bị chặn, do đó là hằng, và hằng số ấy là 0. Khi đó mọi mômen của $f$ bằng 0.

::: proof
*Bước 1: một thương là hàm nguyên.* Gọi $\lVert f \rVert$ là chuẩn của $f$, và đặt
$$ A(z) = \int_0^1 f(r) \Big( \frac r2 \Big)^\nu G_\nu(z^2 r^2) \, r \, dr , \qquad D(z) = 2^{-\nu} G_\nu(z^2) . $$
Với $\operatorname{Re} z > 0$, đây là $z^{-\nu} \int_0^1 f(r) J_\nu(zr) \, r \, dr$ và $z^{-\nu} J_\nu(z)$. Với $|z| \le R$, hàm dưới dấu tích phân có môđun không vượt quá $C_R |f(r)| r^{\nu+1}$. Hàm này khả tích theo bất đẳng thức Cauchy-Schwarz, vì $\int_0^1 r^{2\nu+1} dr < \infty$. Vậy $A$ là hàm nguyên (@lem:gmfn-parameter). Theo @thm:bsfn-zeros, các không điểm của $D$ là các số $\pm j_k$, và chúng là đơn. Tại đó $A$ bằng 0 theo giả thiết. Do đó $q = A/D$ là hàm nguyên (@prop:cif-factor).

*Bước 2: một cận trên cho $A$.* Cho $\operatorname{Re} z \ge 0$, $|z| \ge 1$ và $y = \operatorname{Im} z$. Theo chuỗi ở gần 0 và theo @eq:bsfn-j-expansion với $\ell = 1$ khi $|w| \ge 1$,
$$ |J_\nu(w)| \le C |w|^{-1/2} e^{|\operatorname{Im} w|} \quad (|w| \ge 1) , \qquad |J_\nu(w)| \le C |w|^\nu \quad (0 < |w| \le 1) $$
với $\operatorname{Re} w \ge 0$. Ta bình phương bất đẳng thức này với $w = zr$ rồi lấy tích phân theo $r$:
$$ \int_0^1 |J_\nu(zr)|^2 \, r \, dr \le \frac{C}{|z|} \int_0^1 e^{2|y| r} dr + C \int_0^{1/|z|} (|z| r)^{2\nu} \, r \, dr \le \frac{C' e^{2|y|}}{|z|} \Big( \min \big( 1, \tfrac{1}{|y|} \big) + \frac{1}{|z|} \Big) . $$
Cùng với bất đẳng thức Cauchy-Schwarz
$$ |A(z)| \le C \, \lVert f \rVert \; |z|^{-\nu-1/2} \, e^{|y|} \Big( \min \big( 1, \tfrac{1}{|y|} \big) + \frac{1}{|z|} \Big)^{1/2} . $$ {#eq:bsfn-a-bound}

*Bước 3: một cận dưới cho $D$.* Đặt $R_K = \beta_{\nu,K} + \frac\pi2$ với $\beta_{\nu,K}$ lấy từ @eq:bsfn-beta-k. Ta khẳng định rằng tồn tại $c > 0$ với
$$ |J_\nu(z)| \ge c \, |z|^{-1/2} e^{|y|} \qquad \text{với } |z| = R_K , \; \operatorname{Re} z \ge 0 $$ {#eq:bsfn-lower}
và mọi $K$ lớn. Theo @eq:bsfn-j-expansion với $\ell = 1$, chỉ cần có $|\cos \omega| \ge c' e^{|y|}$. Ở đây $\operatorname{Im} \omega = y$, và $|\cos \omega|^2 = \cos^2(\operatorname{Re} \omega) + \sinh^2 y$. Với $|y| \ge 1$, số hạng thứ hai là đủ. Với $|y| \le 1$, điểm $z$ gần $R_K$: ta có $\operatorname{Re} z = R_K + O(1/R_K)$. Tại $z = R_K$ ta có $\omega = K\pi$, nên $\cos^2 (\operatorname{Re} \omega) \ge \frac14$ với $K$ lớn.

*Bước 4: Liouville.* Theo bước 2 và bước 3, $|q(z)| \le C$ với $|z| = R_K$ và $\operatorname{Re} z \ge 0$, trong đó $C$ không phụ thuộc $K$. Vì $q$ là một hàm của $z^2$, cận này đúng trên cả đường tròn. Theo nguyên lý môđun cực đại, $|q| \le C$ trong đĩa, và $K$ lớn tùy ý. Vậy $q$ là hằng (@thm:cif-liouville). Tại $z = i R_K$ ta có $|y| = |z|$, và @eq:bsfn-a-bound có thêm thừa số $(2/R_K)^{1/2}$. Vậy $q(i R_K) \to 0$. Do đó $q = 0$ và $A = 0$.

*Bước 5: các mômen.* Mọi đạo hàm của $A$ tại 0 bằng 0. Ta có thể lấy đạo hàm dưới dấu tích phân (@eq:gmfn-parameter), và mọi hệ số của $G_\nu$ đều khác 0. Vậy $\int_0^1 f(r) \, r^{\nu+1} \, r^{2m} dr = 0$ với mọi $m \ge 0$. Với $s = r^2$, điều này có nghĩa là
$$ \int_0^1 h(s) \, s^m \, ds = 0 \quad (m \ge 0) , \qquad h(s) = \tfrac12 f(\sqrt s) \, s^{\nu/2} \in L^1(0, 1) . $$
Đặt $H(s) = \int_0^s h$. Đây là một hàm liên tục, và $H(1) = 0$ do trường hợp $m = 0$. Theo định lý Fubini, $\int_0^1 H(s) \, s^m ds = \int_0^1 h(t) \frac{1 - t^{m+1}}{m + 1} dt = 0$ với mọi $m \ge 0$. Áp dụng @prop:sw-moments cho phần thực và phần ảo, ta được $H = 0$. Vậy $h = H' = 0$ hầu khắp nơi (@thm:ldiff-ftc), và $f = 0$ hầu khắp nơi.

*Bước 6: chuỗi.* Theo @prop:bsfn-orthogonality, các hàm $e_k = \frac{\sqrt2}{|J_{\nu+1}(j_k)|} J_\nu(j_k r)$ là trực chuẩn. Ta đã chỉ ra rằng chỉ có 0 trực giao với tất cả các hàm này. Phần còn lại là @thm:hilb-parseval, với $\langle e_k, f \rangle \, e_k = c_k J_\nu(j_k r)$.
:::

Trên đĩa đơn vị, ta có thể kết hợp điều này với chuỗi Fourier theo góc. Các hàm $J_{|n|}(j_{|n|,k} r) \, e^{in\theta}$ với $n \in \mathbb{Z}$ và $k \ge 1$ trực giao trong $L^2$ của đĩa, và chúng là đầy đủ. Thật vậy, giả sử $f(r, \theta)$ trực giao với tất cả các hàm này, và gọi $f_n(r)$ là hệ số Fourier thứ $n$ của $\theta \mapsto f(r, \theta)$. Khi đó, theo định lý, $f_n = 0$ hầu khắp nơi với mỗi $n$, nên với hầu hết $r$, mọi hệ số Fourier bằng 0, và $f = 0$. Vậy các dạng dao động của @fig:bsfn-drum, cùng với các dạng đã quay có $\sin n\theta$, cho mọi chuyển động của mặt trống.

## Một ví dụ

::: example ex:bsfn-disc-series (Hình dạng $1 - r^2$)
Cho $\nu = 0$ và $f(r) = 1 - r^2$. Theo @eq:bsfn-two-derivatives, ta có $(r J_1(jr))' = j r J_0(jr)$ và $(r^2 J_2(jr))' = j r^2 J_1(jr)$. Với $j = j_{0,k}$, lấy tích phân từng phần cho
$$ \int_0^1 (1 - r^2) \, J_0(jr) \, r \, dr = \frac2j \int_0^1 r^2 J_1(jr) \, dr = \frac{2 J_2(j)}{j^2} = \frac{4 J_1(j)}{j^3} . $$
Bước cuối là @eq:bsfn-three-term với $J_0(j) = 0$. Vậy $c_k = \frac{8}{j_{0,k}^3 J_1(j_{0,k})}$, và
$$ 1 - r^2 = 1.108022 \, J_0(j_{0,1} r) - 0.139778 \, J_0(j_{0,2} r) + 0.045476 \, J_0(j_{0,3} r) - \cdots . $$
Vì $|J_1(j_{0,k})| \ge c \, j_{0,k}^{-1/2}$ theo @eq:bsfn-uniform, ta có $c_k = O(k^{-5/2})$. Vậy chuỗi hội tụ đều, vì $|J_0| \le 1$. Tổng của nó liên tục và bằng $1 - r^2$ hầu khắp nơi, do đó bằng $1 - r^2$ khắp nơi. @fig:bsfn-disc cho thấy các tổng đầu tiên. Các sai số lớn nhất của các tổng có 1, 2 và 3 số hạng là $0.108$, $0.032$ và $0.014$, tất cả đều đạt tại $r = 0$.

Công thức Parseval @eq:bsfn-parseval cho $\frac16 = \frac12 \sum_k \frac{64}{j_{0,k}^6}$. Vậy $\sum_k j_{0,k}^{-6} = \frac{1}{192}$, thêm một tổng Rayleigh nữa.
:::

::: figure fig:bsfn-disc {fig=n23-bsfn-disc width=0.95}
Trái: hàm $1 - r^2$ (nét đậm) và các tổng của chuỗi Fourier-Bessel của nó với một số hạng (nét đứt) và với hai số hạng (nét chấm). Phải: các sai số, tức là tổng trừ hàm, với một, hai và ba số hạng.
:::

Nếu mặt trống được thả ra từ hình dạng này với vận tốc đầu bằng 0 thì mỗi số hạng dao động với tần số riêng của nó: $u(r, t) = \sum_k c_k J_0(j_{0,k} r) \cos(j_{0,k} t)$, theo đơn vị mà vận tốc của sóng là 1. Số hạng đầu tiên chiếm $99.3$ phần trăm của $\int_0^1 |f|^2 r \, dr$.

::: check chk:bsfn-fourier-bessel
1. Với $\nu = \frac12$, @eq:bsfn-orthogonality nói điều gì, và khi đó chuỗi Fourier-Bessel là chuỗi quen thuộc nào?
2. Chứng minh của @thm:bsfn-complete dùng ở đâu điều kiện $J_\nu$ không có không điểm nào khác ngoài $\pm j_{\nu,k}$?
3. Mọi tổng riêng của một chuỗi Fourier-Bessel với $\nu = 0$ bằng 0 tại $r = 1$. Điều này có mâu thuẫn với định lý khi $f = 1$ không?
:::
