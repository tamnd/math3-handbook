---
title: "Khai triển Hankel"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/04-bsfn-hankel.md
source_hash: "6f0827cc"
translator: agent
reviewed_by: ""
---

Với $x$ lớn, đồ thị của $J_0$ trông giống một sóng có độ cao giảm như $x^{-1/2}$. Trong mục này, ta tìm sóng ấy, rồi tìm các số hạng tiếp theo. Phương pháp là tách $J_\nu$ thành hai phần có môđun không dao động, một phần giống $e^{ix}$ và một phần giống $e^{-ix}$, rồi xử lý mỗi phần bằng tích phân riêng của nó.

## Hai nghiệm có dáng điệu như $e^{\pm iz}$

::: definition def:bsfn-hankel-function (Hàm Hankel) {lean="none: Mathlib không có hàm Hankel"}
Với $\nu \in \mathbb{C}$ và $z$ trong mặt phẳng có vết cắt, **hàm Hankel** loại một và hàm cùng tên loại hai là
$$ H_\nu^{(1)}(z) = J_\nu(z) + i \, Y_\nu(z) , \qquad H_\nu^{(2)}(z) = J_\nu(z) - i \, Y_\nu(z) . $$ {#eq:bsfn-hankel-function}
:::

Các hàm này đối với $J_\nu$ và $Y_\nu$ cũng như $e^{\pm ix}$ đối với $\cos x$ và $\sin x$. Theo @thm:bsfn-second-solution, chúng là nghiệm của phương trình Bessel và là hàm nguyên theo $\nu$. Nếu $\nu$ không phải là số nguyên, ta đưa @eq:bsfn-second vào định nghĩa và được
$$ H_\nu^{(1)} = \frac{J_{-\nu} - e^{-i\nu\pi} J_\nu}{i \sin \nu\pi} , \qquad H_\nu^{(2)} = - \frac{J_{-\nu} - e^{i\nu\pi} J_\nu}{i \sin \nu\pi} . $$ {#eq:bsfn-hankel-quotient}
Trong công thức thứ nhất, ta đổi $\nu$ thành $-\nu$ rồi nhân cả tử và mẫu với $-e^{-i\nu\pi}$. Cùng với giới hạn cho các số nguyên, ta được, với mọi $\nu$,
$$ H_{-\nu}^{(1)} = e^{i\nu\pi} H_\nu^{(1)} , \qquad H_{-\nu}^{(2)} = e^{-i\nu\pi} H_\nu^{(2)} . $$ {#eq:bsfn-hankel-reflection}
Các hệ số của chuỗi @eq:bsfn-series là số thực khi $\nu$ thực. Vậy $\overline{J_{\nu}(z)} = J_{\bar\nu}(\bar z)$, đối với $Y_\nu$ cũng vậy, và
$$ H_\nu^{(2)}(z) = \overline{ H_{\bar\nu}^{(1)}(\bar z) } . $$ {#eq:bsfn-hankel-conjugate}
Bằng cách này, mỗi kết quả về $H^{(1)}$ cho một kết quả về $H^{(2)}$.

## Tích phân

Trong mục này và về sau, ta viết
$$ \omega = \omega_\nu(z) = z - \frac{\nu\pi}{2} - \frac\pi4 . $$ {#eq:bsfn-omega}

::: theorem thm:bsfn-hankel-integral (Tích phân Hankel) {lean="none: Mathlib không có hàm Hankel"}
Cho $\operatorname{Re} \nu > -\frac12$. Với $-\frac\pi2 < \operatorname{Arg} z < \pi$
$$ H_\nu^{(1)}(z) = \sqrt{\frac{2}{\pi z}} \, \frac{e^{i\omega}}{\Gamma(\nu + \frac12)} \int_0^\infty e^{-u} u^{\nu - 1/2} \Big( 1 + \frac{iu}{2z} \Big)^{\nu - 1/2} du , $$ {#eq:bsfn-hankel-integral}
với các nhánh chính. Với $-\pi < \operatorname{Arg} z < \frac\pi2$, hàm $H_\nu^{(2)}(z)$ được cho bởi cùng công thức ấy với $-i$ thay cho $i$.
:::

Với $u > 0$, số $\frac{iu}{2z}$ có acgumen $\frac\pi2 - \operatorname{Arg} z$. Trong hình quạt của định lý, acgumen này nằm giữa $-\frac\pi2$ và $\pi$. Vậy $1 + \frac{iu}{2z}$ không thuộc $(-\infty, 0]$, và lũy thừa theo nhánh chính xác định. Tại $\operatorname{Arg} z = -\frac\pi2$, hàm dưới dấu tích phân gặp điểm rẽ nhánh ở $u = 2iz > 0$.

Kế hoạch: với $z = x > 0$, ta dời đoạn thẳng của @eq:bsfn-poisson-line lên phía trên ra vô cực. Chỉ còn lại hai nửa đường thẳng đứng tại $-1$ và $1$, và chúng cho $J_\nu = \frac12 (h_1 + h_2)$ với hai hàm của định lý. Điều đó chưa cho thấy $h_1$ là $H_\nu^{(1)}$. Để có điều này, ta so sánh $h_1$ đối với $\nu$ và đối với $-\nu$.

::: proof
*Bước 1: chu tuyến.* Cho $z = x > 0$. Khi $\operatorname{Im} t > 0$, các số $1 - t$ và $1 + t$ không phải là số thực, nên $(1 - t)^{\nu - 1/2} (1 + t)^{\nu - 1/2}$ với các lũy thừa theo nhánh chính là chỉnh hình ở đó. Trên $(-1, 1)$, hàm này là $(1 - t^2)^{\nu - 1/2}$. Ta áp dụng định lý Cauchy (@thm:cint-simply-connected) cho $e^{ixt} (1 - t)^{\nu - 1/2} (1 + t)^{\nu - 1/2}$ và hình chữ nhật có các đỉnh $\pm 1$ và $\pm 1 + iT$, với các phần tư đường tròn nhỏ bán kính $\varepsilon$ được cắt bỏ tại $\pm 1$. Các tích phân trên các phần tư đường tròn là $O(\varepsilon^{\operatorname{Re} \nu + 1/2}) \to 0$. Tích phân trên cạnh trên không vượt quá một lũy thừa của $T$ nhân với $e^{-xT}$, nên cũng tiến tới 0. Do đó
$$ \int_{-1}^1 e^{ixt} (1 - t^2)^{\nu - 1/2} dt = \int_{-1}^{-1 + i\infty} - \int_{1}^{1 + i\infty} . $$
Trên nửa đường thẳng tại 1, đặt $t = 1 + \frac{iu}{x}$. Tại đó $e^{ixt} = e^{ix} e^{-u}$, $1 - t = \frac ux e^{-i\pi/2}$ và $1 + t = 2 \big( 1 + \frac{iu}{2x} \big)$. Vậy số hạng cuối, kể cả dấu, là
$$ - \frac ix \, e^{ix} \, e^{-i\pi(\nu - 1/2)/2} \Big( \frac2x \Big)^{\nu - 1/2} \int_0^\infty e^{-u} u^{\nu - 1/2} \Big( 1 + \frac{iu}{2x} \Big)^{\nu - 1/2} du . $$
Ở đây $-i \, e^{-i\pi(\nu - 1/2)/2} = e^{-i\nu\pi/2 - i\pi/4}$. Ta nhân với thừa số $\frac{(x/2)^\nu}{\sqrt\pi \, \Gamma(\nu + 1/2)}$ của @eq:bsfn-poisson-line, và $\frac{1}{\sqrt\pi \, x} \big( \frac x2 \big)^{1/2} = \frac12 \sqrt{\frac{2}{\pi x}}$. Kết quả là $\frac12 h_1$, trong đó $h_1 = h_{1,\nu}(x)$ là vế phải của @eq:bsfn-hankel-integral. Cũng như vậy, nửa đường thẳng tại $-1$ cho $\frac12 h_2$, trong đó $h_2$ là công thức với $-i$. Vậy
$$ J_\nu(x) = \tfrac12 \big( h_{1,\nu}(x) + h_{2,\nu}(x) \big) \qquad (\operatorname{Re} \nu > -\tfrac12) . $$ {#eq:bsfn-hankel-halves}

*Bước 2: cấp $-\nu$.* Cho $|\operatorname{Re} \nu| < \frac12$. Với $\operatorname{Re} w > 0$ và $\operatorname{Re} b > 0$, ta có $\Gamma(b) \, w^{-b} = \int_0^\infty e^{-sw} s^{b-1} ds$: khi $w > 0$, đây là tích phân Euler, và cả hai vế chỉnh hình theo $w$ (@lem:gmfn-parameter). Với $w = 1 + \frac{iu}{2x}$ và $b = \frac12 - \nu$, tích phân của $h_{1,\nu}$, chia cho $\Gamma(\nu + \frac12)$, trở thành
$$ \frac{1}{\Gamma(\frac12 + \nu) \, \Gamma(\frac12 - \nu)} \int_0^\infty \int_0^\infty e^{-u - s - ius/(2x)} \, u^{\nu - 1/2} \, s^{-\nu - 1/2} \, ds \, du . $$
Tích phân kép hội tụ tuyệt đối, nên thứ tự lấy tích phân là tùy ý (@thm:fub-fubini). Nếu đổi tên $u$ và $s$ cho nhau, ta được cùng một biểu thức với $-\nu$ thay cho $\nu$. Vậy biểu thức này chẵn theo $\nu$. Trong $h_{1,\nu}$ còn lại thừa số $e^{i\omega}$, và $\omega_{-\nu} = \omega_\nu + \nu\pi$. Do đó
$$ h_{1,-\nu} = e^{i\nu\pi} h_{1,\nu} , \qquad h_{2,-\nu} = e^{-i\nu\pi} h_{2,\nu} . $$

*Bước 3: đồng nhất hai hàm.* Cho $|\operatorname{Re} \nu| < \frac12$ và $\nu \ne 0$. Ta đưa bước 2 vào @eq:bsfn-hankel-halves đối với $-\nu$:
$$ J_{-\nu} - e^{-i\nu\pi} J_\nu = \tfrac12 \big( e^{i\nu\pi} h_{1,\nu} + e^{-i\nu\pi} h_{2,\nu} \big) - \tfrac12 e^{-i\nu\pi} \big( h_{1,\nu} + h_{2,\nu} \big) = i \sin \nu\pi \; h_{1,\nu} . $$
Theo @eq:bsfn-hankel-quotient, $h_{1,\nu}(x) = H_\nu^{(1)}(x)$.

*Bước 4: mọi $\nu$ và $z$.* Cố định $x$. Cả hai vế của @eq:bsfn-hankel-integral chỉnh hình theo $\nu$ với $\operatorname{Re} \nu > -\frac12$, vế phải là do @lem:gmfn-parameter. Hai vế trùng nhau với $0 < |\nu| < \frac12$, nên trùng nhau với mọi $\nu$ này (@thm:cif-identity). Bây giờ cố định $\nu$. Trong một phần compact của hình quạt $-\frac\pi2 < \operatorname{Arg} z < \pi$, ta có $c \le |1 + \frac{iu}{2z}| \le C(1 + u)$ với các hằng số dương. Vậy ở đó hàm dưới dấu tích phân có một cận khả tích, và vế phải chỉnh hình theo $z$. Hai vế trùng nhau với $z > 0$, và do đó trùng nhau trong hình quạt. Công thức cho $H_\nu^{(2)}$ suy ra từ @eq:bsfn-hankel-conjugate.
:::

## Khai triển

Đặt $a_0(\nu) = 1$ và với $k \ge 1$
$$ a_k(\nu) = \frac{(4\nu^2 - 1^2)(4\nu^2 - 3^2) \cdots (4\nu^2 - (2k - 1)^2)}{k! \; 8^k} . $$ {#eq:bsfn-ak}
Các số này chẵn theo $\nu$. Với $\nu = 0$, chúng là $1, -\frac18, \frac{9}{128}, -\frac{75}{1024}, \dots$

::: theorem thm:bsfn-hankel-expansion (Khai triển Hankel) {lean="none: Mathlib không có hàm Hankel"}
Cho $\nu \in \mathbb{C}$, $0 < \delta < \pi$ và $\ell \ge 1$. Tồn tại một hằng số $C$, chỉ phụ thuộc $\nu$, $\delta$ và $\ell$, sao cho với $|z| \ge 1$ và $|\operatorname{Arg} z| \le \pi - \delta$
$$ H_\nu^{(1)}(z) = \sqrt{\frac{2}{\pi z}} \, e^{i\omega} \bigg( \sum_{k=0}^{\ell-1} \frac{i^k a_k(\nu)}{z^k} + R_\ell(z) \bigg) , \qquad |R_\ell(z)| \le \frac{C}{|z|^\ell} . $$ {#eq:bsfn-hankel-expansion}
Điều tương tự đúng đối với $H_\nu^{(2)}$, với $-i$ thay cho $i$.
:::

Kế hoạch: ta đưa công thức Taylor cho $(1 + w)^{\nu - 1/2}$ vào tích phân Hankel. Các lũy thừa của $w$ cho các số hạng của tổng. Nếu $\operatorname{Arg} z$ gần $-\frac\pi2$ hoặc gần $\pi$, đường lấy tích phân đi quá gần điểm rẽ nhánh, và trước hết ta quay đường ấy.

::: proof
*Bước 1: đường đã quay.* Cho $\operatorname{Re} \nu > -\frac12$ và $\theta = \operatorname{Arg} z \in (-\pi, \pi)$. Ta khẳng định rằng trong @eq:bsfn-hankel-integral, có thể lấy đường là tia $\operatorname{arg} u = \frac\theta2$, và công thức khi đó đúng trên toàn mặt phẳng có vết cắt.

Trước hết cố định $\varphi \in (-\frac\pi2, \frac\pi2)$. Trên tia $\operatorname{arg} u = \varphi$, số $\frac{iu}{2z}$ có acgumen $\frac\pi2 + \varphi - \theta$. Vậy với $\varphi - \frac\pi2 < \theta < \pi$, tích phân trên tia này tồn tại và chỉnh hình theo $z$, như trong bước 4 của chứng minh trước. Với $\theta$ thuộc $(-\frac\pi2, \pi)$ và thuộc khoảng này, không có $u$ nào giữa hai tia gặp điểm rẽ nhánh, là điểm có acgumen $\theta + \frac\pi2$. Theo định lý Cauchy, các tích phân trên hai tia bằng nhau: cung $|u| = \rho$ giữa hai tia cho nhiều nhất một lũy thừa của $\rho$ nhân với $e^{-\rho \cos \varphi}$, và một cung nhỏ $|u| = \varepsilon$ cho $O(\varepsilon^{\operatorname{Re} \nu + 1/2})$. Theo @thm:cif-identity, tích phân trên tia $\varphi$ cho $H_\nu^{(1)}(z)$ với mọi $\theta \in (\varphi - \frac\pi2, \pi)$. Giá trị $\varphi = \frac\theta2$ được phép dùng với mỗi $\theta \in (-\pi, \pi)$, vì $\theta > \frac\theta2 - \frac\pi2$.

*Bước 2: công thức Taylor.* Cho $p \in \mathbb{C}$ và $1 + w \notin (-\infty, 0]$. Lấy tích phân từng phần nhiều lần cho
$$ (1 + w)^p = \sum_{k=0}^{\ell-1} \binom pk w^k + \ell \binom p\ell w^\ell \int_0^1 (1 - s)^{\ell-1} (1 + sw)^{p - \ell} \, ds . $$ {#eq:bsfn-taylor}
Ta lấy $p = \nu - \frac12$ và $w = \frac{iu}{2z}$. Tích phân của $e^{-u} u^{\nu - 1/2 + k}$ trên tia là $\Gamma(\nu + \frac12 + k)$, cũng theo định lý Cauchy. Chia cho $\Gamma(\nu + \frac12)$, ta được $(\nu + \frac12)_k$. Vậy số hạng ứng với $k$ là $i^k z^{-k}$ nhân với
$$ \binom{\nu - \frac12}{k} \frac{(\nu + \frac12)_k}{2^k} = \frac{1}{k! \, 2^k} \prod_{j=1}^{k} \big( \nu - j + \tfrac12 \big) \big( \nu + j - \tfrac12 \big) = \frac{1}{k! \, 8^k} \prod_{j=1}^{k} \big( 4\nu^2 - (2j - 1)^2 \big) = a_k(\nu) . $$

*Bước 3: sai số khi $\operatorname{Re} \nu > -\frac12$.* Trước hết giả sử $\ell \ge \operatorname{Re} \nu - \frac12$. Trên tia $\operatorname{arg} u = \frac\theta2$, acgumen của $w$ là $\frac\pi2 - \frac\theta2$, nằm trong $[\frac\delta2, \pi - \frac\delta2]$. Điểm $1 + sw$ nằm trên một tia xuất phát từ 1 theo hướng này, nên $|1 + sw| \ge \sin \frac\delta2$, và acgumen của điểm ấy thuộc $[0, \pi)$. Số mũ $p - \ell$ có phần thực $\le 0$, nên $|(1 + sw)^{p - \ell}| \le C$. Ngoài ra $|e^{-u}| = e^{-|u| \cos(\theta/2)}$ với $\cos \frac\theta2 \ge \sin \frac\delta2$. Do đó
$$ |R_\ell(z)| \le \frac{C}{|z|^\ell} \int_0^\infty e^{-r \sin(\delta/2)} \, r^{\operatorname{Re} \nu - 1/2 + \ell} \, dr = \frac{C'}{|z|^\ell} . $$
Với $\ell$ nhỏ hơn, lấy một $\ell' \ge \operatorname{Re} \nu - \frac12$. Hiệu của hai tổng gồm các số hạng $a_k(\nu) z^{-k}$ với $k \ge \ell$, và $|z|^{-k} \le |z|^{-\ell}$ khi $|z| \ge 1$.

*Bước 4: các trường hợp khác.* Nếu $\operatorname{Re} \nu \le -\frac12$, ta dùng khai triển đối với $-\nu$. Theo @eq:bsfn-hankel-reflection, $H_\nu^{(1)} = e^{-i\nu\pi} H_{-\nu}^{(1)}$, và $e^{-i\nu\pi} e^{i\omega_{-\nu}} = e^{i\omega_\nu}$. Các số $a_k$ chẵn theo $\nu$. Vậy công thức đối với $-\nu$ chính là công thức đối với $\nu$. Trường hợp $H_\nu^{(2)}$ suy ra từ @eq:bsfn-hankel-conjugate, vì hình quạt là đối xứng.
:::

Theo ngôn ngữ của Chương 5, dấu ngoặc có [[asymptotic-expansion|khai triển tiệm cận]] $\sum i^k a_k(\nu) z^{-k}$. Nếu không có $a_k(\nu)$ nào bằng 0 thì $|a_{k+1}/a_k|$ tăng như $\frac k2$, nên chuỗi phân kỳ với mọi $z$. Bằng phép cộng, ta được các khai triển của $J_\nu$ và $Y_\nu$. Đặt
$$ P_\ell(z) = \sum_{2k < \ell} \frac{(-1)^k a_{2k}(\nu)}{z^{2k}} , \qquad Q_\ell(z) = \sum_{2k + 1 < \ell} \frac{(-1)^k a_{2k+1}(\nu)}{z^{2k+1}} . $$ {#eq:bsfn-pq}
Khi đó với $|z| \ge 1$ và $|\operatorname{Arg} z| \le \pi - \delta$
$$ J_\nu(z) = \sqrt{\frac{2}{\pi z}} \, \Big( P_\ell(z) \cos \omega - Q_\ell(z) \sin \omega + e^{|\operatorname{Im} z|} \, O \big( |z|^{-\ell} \big) \Big) , $$ {#eq:bsfn-j-expansion}
$$ Y_\nu(z) = \sqrt{\frac{2}{\pi z}} \, \Big( P_\ell(z) \sin \omega + Q_\ell(z) \cos \omega + e^{|\operatorname{Im} z|} \, O \big( |z|^{-\ell} \big) \Big) , $$ {#eq:bsfn-y-expansion}
trong đó các hằng số chỉ phụ thuộc $\nu$, $\delta$ và $\ell$. Với $\ell = 1$ và $z = x \ge 1$, ta có
$$ J_\nu(x) = \sqrt{\frac{2}{\pi x}} \, \Big( \cos \Big( x - \frac{\nu\pi}{2} - \frac\pi4 \Big) + O \Big( \frac1x \Big) \Big) . $$ {#eq:bsfn-leading}
N4 phát biểu điều này không kèm chứng minh ở @eq:frob-bessel-asymptotic, và bây giờ điều này đã được chứng minh.

::: pitfall pit:bsfn-tilde (Sai số đứng cạnh côsin)
Đừng viết $J_\nu(x) \sim \sqrt{2/(\pi x)} \cos \omega$. Dấu $\sim$ nói rằng thương tiến tới 1. Nhưng côsin có các không điểm, và nói chung $J_\nu$ khác 0 tại đó. Sai số $O(1/x)$ trong @eq:bsfn-leading là sai số đứng cạnh côsin, ở trong dấu ngoặc. Đối với $H_\nu^{(1)}$ không có vấn đề như thế, vì $e^{i\omega}$ không có không điểm.
:::

## Một cận dùng được

::: proposition prop:bsfn-hankel-bound (Sai số không vượt quá số hạng tiếp theo) {lean="none: Mathlib không có hàm Hankel"}
Cho $\nu$ thực, $x > 0$, và cho $\ell \ge 1$ là một số nguyên với $\ell \ge |\nu| - \frac12$. Khi đó sai số trong @eq:bsfn-hankel-expansion tại $z = x$ thỏa mãn
$$ |R_\ell(x)| \le \frac{|a_\ell(\nu)|}{x^\ell} , $$ {#eq:bsfn-hankel-bound}
và điều tương tự đúng đối với $H_\nu^{(2)}$. Các sai số trong dấu ngoặc của @eq:bsfn-j-expansion và @eq:bsfn-y-expansion có cùng cận này.
:::

::: proof
Theo bước 4 của chứng minh trước, sai số đối với $\nu$ và đối với $-\nu$ bằng nhau, nên ta giả sử $\nu \ge 0$. Với $z = x$, đường lấy tích phân là $u > 0$ và $w = \frac{iu}{2x}$. Khi đó $|1 + sw| \ge 1$, và $1 + sw$ có số mũ thực $\nu - \frac12 - \ell \le 0$. Đây là chỗ ta dùng điều kiện về $\ell$. Vậy thừa số cuối trong @eq:bsfn-taylor có môđun không vượt quá 1, và $\ell \int_0^1 (1 - s)^{\ell-1} ds = 1$. Do đó
$$ |R_\ell(x)| \le \bigg| \binom{\nu - \frac12}{\ell} \bigg| \, \frac{1}{(2x)^\ell} \, \frac{1}{\Gamma(\nu + \frac12)} \int_0^\infty e^{-u} u^{\nu - 1/2 + \ell} \, du = \frac{|a_\ell(\nu)|}{x^\ell} . $$
Các dấu ngoặc cho $J_\nu$ và $Y_\nu$ là nửa tổng và nửa hiệu của hai dấu ngoặc này, sai khác các thừa số có môđun 1.
:::

Nếu $\nu = \pm \frac12, \pm \frac32, \dots$ thì $a_\ell(\nu) = 0$ với $\ell \ge |\nu| + \frac12$. Cận bằng 0, và tổng hữu hạn là chính xác. Với $\nu = \frac12$, đây là @eq:bsfn-half. Với $\nu = \frac32$, ta có $a_1 = 1$ và $a_2 = 0$, nên
$$ J_{3/2}(x) = \sqrt{\frac{2}{\pi x}} \, \Big( \cos (x - \pi) - \frac1x \sin(x - \pi) \Big) = \sqrt{\frac{2}{\pi x}} \, \Big( \frac{\sin x}{x} - \cos x \Big) . $$

@fig:bsfn-hankel so sánh $J_0$ với số hạng đầu tiên và với hai số hạng đầu tiên.

::: figure fig:bsfn-hankel {fig=n23-bsfn-hankel width=0.85}
Hàm $J_0$ (nét liền) trên $0 \le x \le 7$, số hạng chính của nó $\sqrt{2/(\pi x)} \cos(x - \frac\pi4)$ (nét đứt), và dạng có thêm một số hạng, $\sqrt{2/(\pi x)} \big( \cos(x - \frac\pi4) + \frac{1}{8x} \sin(x - \frac\pi4) \big)$ (nét chấm). Ở gần 0, cả hai dạng đều sai. Với $x \ge 3$, đường nét chấm nằm trên đường nét liền.
:::

::: example ex:bsfn-hankel ($J_0$ tại 1, 5 và 10)
Số hạng chính đã tốt ngay cả với $x$ nhỏ.

| $x$ | $J_0(x)$ | số hạng chính | hiệu |
|---|---|---|---|
| 1 | 0.76519769 | 0.77958210 | 0.0144 |
| 5 | -0.17759677 | -0.17037757 | 0.0072 |
| 10 | -0.24593576 | -0.24676089 | -0.0008 |

Hiệu ở đây là số hạng chính trừ $J_0(x)$. Bây giờ lấy $x = 5$ và dấu ngoặc của $H_0^{(1)}(5)$ với $\ell$ số hạng. Sai số và cận $|a_\ell(0)| \, 5^{-\ell}$ của nó là

| $\ell$ | $\lvert R_\ell(5) \rvert$ | cận |
|---|---|---|
| 1 | 0.0246 | 0.0250 |
| 2 | 0.00271 | 0.00281 |
| 5 | 0.0000637 | 0.0000727 |

Các cận gần với sai số thật.
:::

Các số hạng $|a_\ell(0)| x^{-\ell}$ giảm chừng nào $\ell$ còn nhỏ hơn khoảng $2x$, rồi sau đó tăng. Tại $x = 5$, cận nhỏ nhất là khoảng $10^{-5}$, và thêm số hạng nữa cũng không giúp ích. Tại $x = 10$, cận này là khoảng $4 \cdot 10^{-10}$, và tại $x = 20$ là khoảng $5 \cdot 10^{-19}$. Đây là phép ngắt tối ưu của @sec:asxp-stokes. Ta dùng phép ngắt này trong @sec:bsfn-computing.

::: check chk:bsfn-hankel
1. Viết $H_{1/2}^{(1)}(z)$ dưới dạng đóng.
2. Với $\nu = 4$, @prop:bsfn-hankel-bound cần ít nhất bao nhiêu số hạng của khai triển, và tại sao chứng minh của ta không cho mệnh đề ấy với ít số hạng hơn?
3. Hàm nào trong hai hàm $H_0^{(1)}(iy)$ và $H_0^{(2)}(iy)$ tiến tới 0 khi $y \to \infty$?
:::
