---
title: "Các định lý cộng và sóng"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/08-bsfn-addition.md
source_hash: "058bee61"
translator: agent
reviewed_by: ""
---

Trên mặt một cái ao, sóng $J_0(|x|)$ có tâm tại 0. Cùng sóng ấy với tâm tại một điểm khác $p$ là $J_0(|x - p|)$. Ta có thể viết sóng này bằng các hàm thuộc về tâm 0 không? Mục này trả lời câu hỏi cho các sóng tròn, rồi cho một sóng phẳng trong không gian, một sóng không có tâm nào cả.

## Định lý cộng của Neumann

Với $a$, $b$ và $\theta$ thực, đặt $\rho = \sqrt{a^2 + b^2 - 2ab \cos \theta}$. Khi $a, b \ge 0$, đây là khoảng cách giữa hai điểm cách 0 những khoảng $a$ và $b$, với góc $\theta$ giữa chúng. Số dưới dấu căn là $|a - b e^{-i\theta}|^2 \ge 0$. Hàm $J_0$ là hàm chẵn, nên $J_0(\rho)$ sẽ không đổi nếu lấy căn kia.

::: theorem thm:bsfn-addition (Định lý cộng của Neumann) {lean="none: Mathlib không có định lý cộng cho hàm Bessel loại một"}
Với mọi $a$, $b$ và $\theta$ thực,
$$ J_0 \big( \sqrt{a^2 + b^2 - 2ab \cos \theta} \big) = \sum_{n=-\infty}^{\infty} J_n(a) \, J_n(b) \, e^{in\theta} = J_0(a) J_0(b) + 2 \sum_{n=1}^{\infty} J_n(a) \, J_n(b) \cos n\theta , $$ {#eq:bsfn-neumann}
và các chuỗi hội tụ tuyệt đối, đều theo $\theta$.
:::

::: proof
Viết $a - b e^{-i\theta} = \rho e^{i\alpha}$ với $\alpha$ thực. Với mỗi $\varphi$ thực, phần ảo của $e^{i\varphi}(a - b e^{-i\theta})$ là
$$ a \sin \varphi - b \sin(\varphi - \theta) = \rho \sin(\varphi + \alpha) . $$
Theo @eq:bsfn-fourier với $n = 0$, và vì tích phân trên một chu kỳ trọn vẹn không thay đổi qua một phép tịnh tiến,
$$ J_0(\rho) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i\rho \sin(\varphi + \alpha)} \, d\varphi = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{ia \sin \varphi} \, e^{-ib \sin(\varphi - \theta)} \, d\varphi . $$
Ta đưa vào hai chuỗi $e^{ia \sin \varphi} = \sum_n J_n(a) \, e^{in\varphi}$ và $e^{-ib \sin(\varphi - \theta)} = \sum_m J_m(b) \, e^{-im(\varphi - \theta)}$. Chuỗi thứ hai là liên hợp phức của @eq:bsfn-fourier. Theo @eq:bsfn-bound, cả hai hội tụ tuyệt đối và đều theo $\varphi$, và tích của chúng cũng vậy. Khi lấy tích phân từng số hạng, chỉ còn lại các cặp có $m = n$, và chúng cho $\sum_n J_n(a) J_n(b) \, e^{in\theta}$. Đối với dạng cuối cùng, ta dùng $J_{-n}(a) J_{-n}(b) = J_n(a) J_n(b)$.
:::

Chuỗi hội tụ nhanh ngay khi $n$ lớn hơn $a$ và $b$. Với $a = 2$, $b = 1$ và $\theta = \frac\pi3$, ta có $\rho = \sqrt3$ và $J_0(\sqrt3) = 0.379439$. Các số hạng với $n = 0, \dots, 4$ của dạng cuối cùng là $0.171321$, $0.253788$, $-0.040542$, $-0.005045$ và $-0.000084$, có tổng là $0.379438$.

Có một dạng cho mọi cấp, do Graf tìm ra. Cho $0 < b < a$, cho $\theta$ thực, và gọi $\psi \in (-\frac\pi2, \frac\pi2)$ là góc với $a - b \cos \theta = \rho \cos \psi$ và $b \sin \theta = \rho \sin \psi$. Khi đó với mỗi $\nu$ phức, và với cả $C = J$ lẫn $C = Y$,
$$ C_\nu(\rho) \, e^{i\nu\psi} = \sum_{n=-\infty}^{\infty} C_{\nu + n}(a) \, J_n(b) \, e^{in\theta} . $$ {#eq:bsfn-graf}
Chứng minh có trong [@watson1922, Mục 11.3]. Ta không dùng công thức này ở bất cứ chỗ nào trong cuốn này. Đó là công cụ cho các sóng bị nhiều vật cản tròn tán xạ, vì công thức dời tâm của một sóng từ vật cản này sang vật cản khác.

## Các hàm Bessel cầu

Đối với sóng trong không gian, các cấp $n + \frac12$ xuất hiện, cùng với một thừa số $z^{-1/2}$. Trong @eq:bsfn-series, thừa số này khử căn duy nhất, nên ta được các hàm trên toàn mặt phẳng.

::: definition def:bsfn-spherical (Hàm Bessel cầu) {lean="none: Mathlib không có hàm Bessel cầu"}
Cho $n \ge 0$ là một số nguyên. **Hàm Bessel cầu** $j_n$ là hàm nguyên
$$ j_n(z) = \frac{\sqrt\pi}{2} \sum_{m=0}^{\infty} \frac{(-1)^m}{m! \, \Gamma(n + m + \frac32)} \Big( \frac z2 \Big)^{n + 2m} . $$ {#eq:bsfn-spherical}
Trong mặt phẳng có vết cắt, $j_n(z) = \sqrt{\pi/(2z)} \; J_{n+1/2}(z)$.
:::

Tại $z = 0$, chuỗi cho $j_0(0) = 1$ và $j_n(0) = 0$ với $n \ge 1$. Chữ $j$ bây giờ có hai cách dùng. Với một chỉ số, $j_n(z)$ là một hàm. Với hai chỉ số, $j_{\nu,k}$ là một số, một không điểm của $J_\nu$. Ví dụ, các không điểm dương của hàm $j_0$ là các số $j_{1/2,k} = k\pi$.

Theo @eq:bsfn-half, ta có $j_0(z) = \frac{\sin z}{z}$. Công thức thứ hai của @eq:bsfn-derivative với $\nu = n + \frac12$, chia cho $z$, là
$$ \Big( \frac1z \frac{d}{dz} \Big) \big( z^{-n} j_n(z) \big) = - z^{-n-1} \, j_{n+1}(z) . $$
Bằng quy nạp theo $n$, ta được
$$ j_n(z) = (-z)^n \Big( \frac1z \frac{d}{dz} \Big)^n \, \frac{\sin z}{z} . $$ {#eq:bsfn-spherical-rayleigh}
Vậy mỗi $j_n$ là một tổ hợp của $\sin z$ và $\cos z$ với hệ số là các đa thức theo $\frac1z$. Các hàm đầu tiên là
$$ j_1(z) = \frac{\sin z}{z^2} - \frac{\cos z}{z} , \qquad j_2(z) = \Big( \frac{3}{z^3} - \frac1z \Big) \sin z - \frac{3}{z^2} \cos z . $$
Với $z$ nhỏ, các số hạng lớn triệt tiêu nhau, và ở đó chuỗi là công thức tốt hơn. Từ @eq:bsfn-equation, ta được phương trình $z^2 j_n'' + 2z \, j_n' + (z^2 - n(n + 1)) \, j_n = 0$.

## Một sóng phẳng

Trong không gian, sóng $e^{i x \cdot \eta}$ với $|\eta| = 1$ di chuyển theo hướng $\eta$. Tại một điểm $x$ với $|x| = r$ và với góc $\theta$ giữa $x$ và $\eta$, sóng này là $e^{ir \cos \theta}$. Định lý sau đây viết sóng ấy thành một tổng các sóng quanh gốc tọa độ. Mỗi số hạng là một hàm của $r$ nhân với một [[legendre-polynomial-ode|đa thức Legendre]] của $\cos \theta$.

::: theorem thm:bsfn-plane-wave (Khai triển của một sóng phẳng) {lean="none: Mathlib không có hàm Bessel cầu"}
Với $r \ge 0$ thực và $\theta$ thực,
$$ e^{ir \cos \theta} = \sum_{n=0}^{\infty} (2n + 1) \, i^n \, j_n(r) \, P_n(\cos \theta) , $$ {#eq:bsfn-plane-wave}
và chuỗi hội tụ đều theo $\theta$, và đều với $r$ trong mỗi khoảng $[0, R]$.
:::

Kế hoạch: với $t = \cos \theta$, ta tính tích phân của $e^{irt} P_n(t)$. Tích phân này cho hệ số của $P_n$ nếu tồn tại một khai triển hội tụ đều. Sau đó ta chỉ ra rằng chuỗi với các hệ số ấy hội tụ, và tổng của nó là $e^{irt}$, vì cả hai có cùng các mômen.

::: proof
*Bước 1: các hệ số.* Ta khẳng định rằng với $n \ge 0$ và $r \ge 0$
$$ \int_{-1}^1 e^{irt} P_n(t) \, dt = \frac{(ir)^n}{2^n \, n!} \int_{-1}^1 e^{irt} (1 - t^2)^n \, dt = 2 i^n j_n(r) . $$ {#eq:bsfn-legendre-coefficient}
Đối với đẳng thức thứ nhất, ta đưa vào công thức Rodrigues $P_n(t) = \frac{1}{2^n n!} \frac{d^n}{dt^n} (t^2 - 1)^n$ (@prop:frob-rodrigues) và lấy tích phân từng phần $n$ lần. Các số hạng biên bằng 0, vì các đạo hàm của $(t^2 - 1)^n$ cấp nhỏ hơn $n$ bằng 0 tại $\pm 1$. Mỗi bước cho một thừa số $-ir$, và $(-1)^n (t^2 - 1)^n = (1 - t^2)^n$. Đối với đẳng thức thứ hai, cho $r > 0$. Theo @eq:bsfn-poisson-line với $\nu = n + \frac12$, tích phân ở bên phải là $\sqrt\pi \, n! \, (\frac r2)^{-n-1/2} J_{n+1/2}(r)$. Thừa số đứng trước biến biểu thức này thành $i^n \sqrt{2\pi/r} \; J_{n+1/2}(r) = 2 i^n j_n(r)$. Tại $r = 0$, cả hai vế liên tục.

*Bước 2: sự hội tụ.* Tại $r = 0$, tích phân thứ hai của @eq:bsfn-legendre-coefficient là $\frac{2^{2n+1} (n!)^2}{(2n+1)!}$, theo @eq:bsfn-beta hoặc bằng tích phân từng phần. Vậy với $r \ge 0$
$$ |j_n(r)| \le \frac12 \cdot \frac{r^n}{2^n \, n!} \cdot \frac{2^{2n+1} (n!)^2}{(2n + 1)!} = \frac{r^n}{1 \cdot 3 \cdot 5 \cdots (2n + 1)} . $$ {#eq:bsfn-spherical-bound}
Công thức Rodrigues và quy tắc Leibniz cho $(t - 1)^n (t + 1)^n$ cho $P_n(t) = 2^{-n} \sum_k \binom nk^2 (t - 1)^{n-k} (t + 1)^k$. Với $|t| \le 1$, cả hai thừa số có môđun không vượt quá 2. Do đó $|P_n(t)| \le \sum_k \binom nk^2 = \binom{2n}{n} \le 4^n$. Các số hạng của chuỗi có môđun không vượt quá $(2n + 1) \, (4R)^n / (1 \cdot 3 \cdots (2n + 1))$ khi $r \le R$, và tổng của các số này hữu hạn. Vậy chuỗi hội tụ đều, và với $r$ cố định, tổng $S(t)$ của nó liên tục trên $[-1, 1]$.

*Bước 3: tổng.* Vì chuỗi hội tụ đều, ta có thể nhân $S$ với $P_m$ và lấy tích phân từng số hạng. Theo @thm:frob-legendre-orthogonal và @eq:frob-legendre-norm, chỉ còn lại số hạng $n = m$, và $\int_{-1}^1 S(t) P_m(t) \, dt = 2 i^m j_m(r)$. Vậy $g(t) = e^{irt} - S(t)$ thỏa mãn $\int_{-1}^1 g(t) P_m(t) \, dt = 0$ với mọi $m \ge 0$. Đa thức $P_m$ có bậc $m$, nên mỗi lũy thừa $t^k$ là một tổ hợp của $P_0, \dots, P_k$. Do đó mọi mômen của phần thực và của phần ảo của $g$ bằng 0. Theo @prop:sw-moments, $g = 0$.
:::

Tổng này cần bao nhiêu số hạng? Theo @eq:bsfn-spherical-bound, các số hạng trở nên nhỏ ngay khi $1 \cdot 3 \cdots (2n + 1)$ thắng $r^n$. Điều này xảy ra với $n$ lớn hơn $r$ một chút. Vậy một quả cầu bán kính $r$ “nhìn thấy” khoảng $r$ số hạng khác nhau của một sóng phẳng có số sóng 1. Trong vật lý, các số hạng với $n = 0, 1, 2$ có tên là sóng $s$, $p$ và $d$. Một hạt chậm gặp một quả cầu nhỏ có $r$ nhỏ, và quả cầu hầu như chỉ tán xạ sóng $s$.

::: check chk:bsfn-addition
1. Lấy trung bình của @eq:bsfn-neumann theo $\theta \in [-\pi, \pi]$. Trung bình của sóng $J_0(|x - p|)$ trên đường tròn $|x| = a$ là gì?
2. Đặt $\theta = 0$ trong @eq:bsfn-plane-wave. Bạn được gì đối với phần thực?
3. Nhân @eq:bsfn-plane-wave với liên hợp phức của nó rồi lấy tích phân theo $t = \cos \theta$ từ $-1$ đến 1. Bạn được tổng nào?
:::
