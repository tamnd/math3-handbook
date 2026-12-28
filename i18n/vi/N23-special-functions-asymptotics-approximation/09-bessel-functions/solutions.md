---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/solutions.md
source_hash: "8f968c68"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsfn-opening
1. Theo @eq:frob-bessel-derivative, $\big( \frac{J_1(x)}{x} \big)' = -\frac{J_2(x)}{x}$. Vậy đạo hàm của cường độ là $-8 \, \frac{J_1(x) \, J_2(x)}{x^2}$. Giữa hai không điểm kề nhau của $J_1$, cường độ dương, và tại hai đầu cường độ bằng 0. Vậy cường độ có một cực đại ở đó, tại nơi $J_2 = 0$. Chỉ có một không điểm của $J_2$ trong khoảng này (@ex:frob-interlace). Giữa 0 và $j_{1,1}$ không có không điểm nào.
2. Ta có $\sin \alpha = 1.21967 \cdot \frac{500 \cdot 10^{-9}}{2.4} = 2.5410 \cdot 10^{-7}$, tức là $0.0524$ giây cung.
3. Kết quả là $1 - 0.300116^2 = 0.909930$, vì $J_1(j_{1,2}) = 0$. Vậy khoảng $91.0$ phần trăm ánh sáng nằm ở bên trong.
:::

::: answer chk:bsfn-second-solution
1. Với $f = \sqrt{2/(\pi z)}$, các hàm là $J = f \sin z$ và $Y = -f \cos z$. Các số hạng có $f'$ triệt tiêu nhau, và $W = f^2 (\sin^2 z + \cos^2 z) = \frac{2}{\pi z}$.
2. Đó là các bội của $J_\nu$. Mỗi nghiệm có dạng $\alpha J_\nu + \beta Y_\nu$, và $Y_\nu(x) \to -\infty$ khi $x \to 0+$, theo @rem:bsfn-second với $\nu > 0$ và theo @eq:bsfn-y0 với $\nu = 0$.
3. Tại một không điểm chung, $W(J_\nu, Y_\nu)$ sẽ bằng 0, nhưng định thức này là $\frac{2}{\pi z} \ne 0$.
:::

::: answer chk:bsfn-integrals
1. Tích phân là $\int_0^\pi \cos(z \cos \theta) \sin \theta \, d\theta = \int_{-1}^1 \cos zt \, dt = \frac{2 \sin z}{z}$. Thừa số là $\sqrt{z/(2\pi)}$. Tích của chúng là $\sqrt{2/(\pi z)} \sin z = J_{1/2}(z)$.
2. Với $t = 1$, ta được $1 = J_0(x) + 2 J_2(x) + 2 J_4(x) + \cdots$. Với $t = i$, vế trái là $e^{ix}$, và phần thực là $\cos x = J_0(x) - 2 J_2(x) + 2 J_4(x) - \cdots$. Phần ảo là $\sin x = 2 J_1(x) - 2 J_3(x) + \cdots$.
3. Theo @ex:bsfn-disc với $R = 1$, điều đó xảy ra khi $|\xi| = \frac{j_{1,k}}{2\pi}$ với $k \ge 1$.
:::

::: answer chk:bsfn-hankel
1. Theo @eq:bsfn-half, $H_{1/2}^{(1)}(z) = \sqrt{\frac{2}{\pi z}} \, (\sin z - i \cos z) = -i \sqrt{\frac{2}{\pi z}} \, e^{iz}$.
2. Ta cần $\ell \ge 4 - \frac12$, tức là $\ell \ge 4$. Với $\ell \le 3$, số mũ $\nu - \frac12 - \ell$ trong phần dư của công thức Taylor dương. Khi đó $\big| 1 + \frac{isu}{2x} \big|^{\nu - 1/2 - \ell}$ vượt quá 1.
3. Đó là $H_0^{(1)}(iy)$, vì độ lớn của số này là $|e^{i \cdot iy}| = e^{-y}$ nhân với một lũy thừa của $y$. Số còn lại tăng như $e^y$.
:::

::: answer chk:bsfn-zeros
1. Ta có $J_{-1/2}(x) = \sqrt{2/(\pi x)} \cos x$. Với $\nu = -\frac12$, ta có $\beta = (k - \frac12)\pi$, và với $\nu = \frac12$, ta có $\beta = k\pi$. Trong cả hai trường hợp, $4\nu^2 - 1 = 0$, và $\beta$ chính là không điểm.
2. Tổng là $\frac{1}{4 \cdot 2} = \frac18$. Số hạng đầu tiên nhỏ hơn tổng, nên $j_{1,1}^2 > 8$ và $j_{1,1} > 2.828$.
3. Ta dùng điều kiện này cho định lý Hurwitz. Hàm giới hạn không được có không điểm trên đường tròn đơn vị. Nếu có, một không điểm của các hàm $G_{\mu_i}$ có thể đi qua đường tròn ấy.
:::

::: answer chk:bsfn-modified
1. Ta có $I_{1/2}(z) = \sqrt{\frac{2}{\pi z}} \, \sinh z$. Chuỗi này là chuỗi của $J_{1/2}$ không có các dấu trừ.
2. Ta có $z^{-\nu} I_\nu(z) = 2^{-\nu} G_\nu(-z^2)$. Theo @thm:bsfn-zeros, biểu thức này bằng 0 chỉ khi $-z^2 = j_{\nu,k}^2$, tức là khi $z = \pm i \, j_{\nu,k}$.
3. Đó là các bội của $K_\nu$. Mỗi nghiệm có dạng $\alpha I_\nu + \beta K_\nu$. Theo @cor:bsfn-modified-expansion, $I_\nu(x) \to \infty$ và $K_\nu(x) \to 0$, nên $\alpha = 0$.
:::

::: answer chk:bsfn-fourier-bessel
1. Mệnh đề nói rằng $\frac{2}{\pi^2 \sqrt{kl}} \int_0^1 \sin k\pi r \, \sin l\pi r \, dr = 0$ với $k \ne l$. Đó là tính trực giao của các hàm sin. Chuỗi Fourier-Bessel của $f$ là chuỗi Fourier sin của $\sqrt r \, f(r)$, chia cho $\sqrt r$.
2. Trong bước 1. Tại một không điểm của $D$ không phải là một trong các số $\pm j_k$, ta không biết gì về $A$, và $A/D$ có thể có cực tại đó.
3. Không. Định lý cho sự hội tụ theo chuẩn của $L^2((0, 1), r \, dr)$. Một điểm riêng lẻ có độ đo 0.
:::

::: answer chk:bsfn-addition
1. Chỉ còn lại số hạng có $n = 0$, do sự hội tụ đều, và trung bình là $J_0(a) \, J_0(b)$. Vậy trung bình của sóng trên đường tròn $|x| = a$ là $J_0(a) \, J_0(|p|)$.
2. Ta có $P_n(1) = 1$. Phần thực gồm các số hạng có $n = 2m$ chẵn: $\cos r = \sum_{m=0}^{\infty} (4m + 1) (-1)^m j_{2m}(r)$.
3. Vế trái là $\int_{-1}^1 1 \, dt = 2$. Ở vế phải chỉ còn lại các bình phương, với $\int_{-1}^1 P_n^2 \, dt = \frac{2}{2n + 1}$. Vậy $\sum_{n=0}^{\infty} (2n + 1) \, j_n(r)^2 = 1$.
:::

::: answer chk:bsfn-computing
1. Khai triển Hankel cho $J_0(50)$, chuỗi cho $J_{40}(10)$, và truy hồi lùi cho $J_{30}(35)$.
2. Theo cả hai chiều. Mọi cấp đều nhỏ hơn $x = 30$, nên đi tiến cũng vô hại, theo @pit:bsfn-upward.
3. Ba: $j_{0,1} = 2.40$ một lần, và $j_{1,1} = 3.83$ hai lần, với $n = 1$ và $n = -1$. Số tiếp theo là $j_{2,1} = 5.14$. Cận của Pólya là $\frac{4^2}{4} = 4$.
:::

::: answer chk:bsfn-link-ball
1. Điều kiện rằng $R$ bị chặn. Với $l = 0$, các nghiệm là $\frac{\sin \kappa r}{r}$ và $\frac{\cos \kappa r}{r}$, và nghiệm thứ hai không bị chặn.
2. Với $l = 0$ và $\kappa > 0$, điều kiện là $j_0'(\kappa) = -j_1(\kappa) = 0$. Đó là phương trình $\tan \kappa = \kappa$. Âm thấp nhất là $\kappa = j_{3/2,1} = 4.49341$. Với $\kappa = 0$, nghiệm là hằng, và không có âm nào.
:::

## Lời giải

::: solution exr:bsfn-three-halves
1. Công thức thứ hai của @eq:bsfn-derivative với $\nu = \frac12$ là $J_{3/2} = \frac{1}{2z} J_{1/2} - J_{1/2}'$. Theo @rem:bsfn-second, công thức này cũng đúng cho $Y$. Với @eq:bsfn-half, ta được
$$ J_{3/2}(z) = \sqrt{\frac{2}{\pi z}} \, \Big( \frac{\sin z}{z} - \cos z \Big) , \qquad Y_{3/2}(z) = - \sqrt{\frac{2}{\pi z}} \, \Big( \frac{\cos z}{z} + \sin z \Big) . $$
Để kiểm tra, ta viết $J_{3/2} = f p$ và $Y_{3/2} = f q$ với $f = \sqrt{2/(\pi z)}$. Khi đó $W = f^2 (p q' - p' q)$. Ở đây $p' = \frac{\cos z}{z} - \frac{\sin z}{z^2} + \sin z$ và $q' = \frac{\sin z}{z} + \frac{\cos z}{z^2} - \cos z$. Mọi số hạng có $\frac1z$, $\frac{1}{z^2}$ và $\frac{1}{z^3}$ trong $p q' - p' q$ triệt tiêu nhau, và còn lại 1. Vậy $W = \frac{2}{\pi z}$.
2. Với $\nu = \frac32$, ta có $\beta = (k + \frac12) \pi$ và $\frac{4\nu^2 - 1}{8} = 1$. Vậy hai số hạng là $\beta - \frac1\beta$. Với $k = 1$, kết quả là $4.712389 - 0.212207 = 4.500182$, với sai số $6.8 \cdot 10^{-3}$. Với $k = 2$, kết quả là $7.853982 - 0.127324 = 7.726658$, với sai số $1.4 \cdot 10^{-3}$. Các sai số là giá trị xấp xỉ trừ đi không điểm.
:::

::: solution exr:bsfn-maxima
1. Ta có $J_0' = -J_1$. Các không điểm của $J_1$ là đơn (@thm:bsfn-zeros), và $J_1 > 0$ trên $(0, j_{1,1})$. Vậy $J_0'$ âm ở trước $j_{1,1}$, và đổi dấu tại mỗi $j_{1,k}$. Với $k$ lẻ, dấu đổi từ âm sang dương, và ta có một cực tiểu. Với $k$ chẵn, dấu đổi từ dương sang âm, và ta có một cực đại.
2. Theo @eq:bsfn-energy-derivative, hàm $J_0^2 + J_1^2$ giảm. Hàm này giảm ngặt, vì $J_1$ chỉ có các không điểm cô lập. Tại $x = j_{1,k}$, giá trị của hàm là $J_0(j_{1,k})^2$.
3. Biên độ là $\sqrt{2/(\pi \cdot 7.015587)} = 0.301237$. Hiệu chỉ là $0.0011$.
:::

::: solution exr:bsfn-mean-height
1. Đẳng thức $(x J_1(x))' = x J_0(x)$ cho $\int_0^a x \, J_0(x) \, dx = a \, J_1(a)$.
2. Đĩa có diện tích $\pi$. Với $j = j_{0,k}$ và $x = jr$, trung bình là $\frac1\pi \cdot 2\pi \int_0^1 J_0(jr) \, r \, dr = \frac{2}{j^2} \cdot j \, J_1(j) = \frac{2 J_1(j)}{j}$. Với $k = 1$, trung bình là $0.431755$, và với $k = 2$, trung bình là $-0.123283$. Với $n \ge 1$, trung bình bằng 0, vì $\int_0^{2\pi} \cos n\theta \, d\theta = 0$.
3. Theo @eq:bsfn-fb-coefficients và phần 2, $c_k = \frac{2}{J_1(j)^2} \cdot \frac{J_1(j)}{j} = \frac{2}{j_{0,k} \, J_1(j_{0,k})}$. Ví dụ, $c_1 = 1.601975$.
:::

::: solution exr:bsfn-squares
*Với chuỗi Fourier.* Với $x$ thực, hàm $e^{ix \sin \theta}$ có môđun 1. Theo @eq:bsfn-fourier, các hệ số Fourier của hàm này là $J_n(x)$, và chuỗi hội tụ đều theo $\theta$. Ta nhân chuỗi với liên hợp phức của nó và lấy tích phân từng số hạng: $\sum_{n \in \mathbb{Z}} J_n(x)^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} 1 \, d\theta = 1$. Vì $J_{-n}^2 = J_n^2$, đó là điều phải chứng minh.

*Với định lý cộng.* Trong @eq:bsfn-neumann, lấy $a = b = x$ và $\theta = 0$. Vế trái là $J_0(0) = 1$.

*Với $x$ phức.* Công thức vẫn đúng. Theo @eq:bsfn-bound và $J_{-n} = (-1)^n J_n$, chuỗi hội tụ đều với $|x| \le R$, nên vế trái là một hàm nguyên. Hàm này bằng 1 với $x$ thực, và do đó bằng 1 ở mọi nơi (@thm:cif-identity). Nhưng khi đó các số hạng không còn dương, và $|J_n(x)| \le 1$ là sai: ví dụ, $J_0(iy) = I_0(y) > 1$ với $y > 0$.
:::

::: solution exr:bsfn-modulation
1. Đó là phần thực và phần ảo của $e^{ix \sin \theta} = \sum_n J_n(x) \, e^{in\theta}$. Với $J_{-n} = (-1)^n J_n$, ta được
$$ \cos(x \sin \theta) = J_0(x) + 2 \sum_{m=1}^{\infty} J_{2m}(x) \cos 2m\theta , \qquad \sin(x \sin \theta) = 2 \sum_{m=0}^{\infty} J_{2m+1}(x) \sin (2m + 1)\theta . $$
Ta lấy đạo hàm chuỗi thứ hai theo $\theta$. Chuỗi mới hội tụ đều, vì $|J_n(x)| \le \frac{|x/2|^n}{n!}$, nên việc này là hợp lệ. Tại $\theta = 0$, chuỗi mới cho $x = 2 \sum_m (2m + 1) \, J_{2m+1}(x)$.
2. Ta lấy phần thực của $e^{i\omega_0 t} e^{ix \sin \omega t}$:
$$ \cos(\omega_0 t + x \sin \omega t) = \sum_{n=-\infty}^{\infty} J_n(x) \cos (\omega_0 + n\omega) t . $$
Sóng có tần số $\omega_0$ có biên độ $J_0(x)$. Biên độ này bằng 0 lần đầu tiên tại $x = j_{0,1} = 2.404826$. Ở đây ta giả sử rằng không có số hạng nào khác có tần số $-\omega_0$. Đối với một đài phát thanh, giả thiết này không phải là một hạn chế, vì $\omega$ nhỏ hơn $\omega_0$ rất nhiều và các số hạng có $|n|$ lớn là cực kỳ nhỏ.
:::

::: solution exr:bsfn-half-bound
Theo @exr:bsfn-squares, $2 J_n(x)^2 \le 1$. Dấu bằng sẽ có nghĩa là $J_m(x) = 0$ với mọi $m \ge 0$ mà $m \ne n$. Khi đó $x \ne 0$, vì $J_0(0) = 1$, và $\frac{2n}{x} J_n(x) = J_{n-1}(x) + J_{n+1}(x) = 0$. Đó là một mâu thuẫn.

Nếu $N$ số trong các số nguyên $n \ge 1$ có $|J_n(x)| \ge \varepsilon$, thì $2 N \varepsilon^2 \le 2 \sum_{n \ge 1} J_n(x)^2 \le 1$.
:::

::: solution exr:bsfn-hankel-wronskian
1. Định thức Wronski tuyến tính theo mỗi hàm, và $W(J, J) = W(Y, Y) = 0$. Vậy
$$ W(J + iY, J - iY) = -i \, W(J, Y) + i \, W(Y, J) = -2i \, W(J_\nu, Y_\nu) = - \frac{4i}{\pi z} $$
theo @eq:bsfn-second-wronskian. Các số hạng chính là $f e^{i\omega}$ và $f e^{-i\omega}$ với $f = \sqrt{2/(\pi z)}$ và $\omega' = 1$. Định thức Wronski của chúng là $f^2 (-i - i) = -\frac{4i}{\pi z}$, cùng một hàm.
2. Với $\nu$ thực và $x > 0$, các hàm $J_\nu$ và $Y_\nu$ là thực, và chúng không có không điểm chung (@chk:bsfn-second-solution). Vậy $H = H_\nu^{(1)}$ không bao giờ bằng 0, và ta có thể chọn $M = |H| > 0$ và một góc khả vi $\theta$. Khi đó $H' = (M' + i M \theta') \, e^{i\theta}$, và $\operatorname{Im} (\overline H H') = M^2 \theta'$. Mặt khác, $\operatorname{Im} \big( (J - iY)(J' + iY') \big) = J Y' - J' Y = \frac{2}{\pi x}$.
:::

::: solution exr:bsfn-kepler
1. Hàm $M(E) = E - e \sin E$ có đạo hàm $1 - e \cos E \ge 1 - e > 0$. Vậy $E$ là một hàm của $M$ thuộc lớp $C^\infty$. Hàm này lẻ, và $E(M + 2\pi) = E(M) + 2\pi$. Do đó $g = \frac ar = \frac{1}{1 - e \cos E} = \frac{dE}{dM}$ là hàm chẵn, có chu kỳ $2\pi$ và thuộc lớp $C^\infty$. Với $n \ge 0$, ta dùng phép thế $M = E - e \sin E$:
$$ \frac1\pi \int_{-\pi}^{\pi} g(M) \cos nM \, dM = \frac1\pi \int_{-\pi}^{\pi} \cos(nE - ne \sin E) \, dE = 2 J_n(ne) $$
theo @eq:bsfn-fourier. Với $n = 0$, giá trị này là 2, nên số hạng hằng của chuỗi Fourier là 1. Hai lần tích phân từng phần cho thấy các hệ số là $O(n^{-2})$. Vậy tổng của các hệ số hội tụ tuyệt đối, và theo @thm:fser-absolute-convergence, chuỗi hội tụ đều đến $g$.
2. Với $M = 0$, ta có $E = 0$ và $\frac ar = \frac{1}{1 - e}$. Với $e = \frac12$, đẳng thức trở thành $2 = 1 + 2 \sum_n J_n(\frac n2)$, nên tổng là $\frac12$.
:::

::: solution exr:bsfn-k-half
1. Theo @eq:bsfn-i-series, $I_{1/2}(z) = \sqrt{\frac{2}{\pi z}} \sinh z$ và $I_{-1/2}(z) = \sqrt{\frac{2}{\pi z}} \cosh z$. Với $\sin \frac\pi2 = 1$, định nghĩa cho
$$ K_{1/2}(z) = \frac\pi2 \sqrt{\frac{2}{\pi z}} \, (\cosh z - \sinh z) = \sqrt{\frac{\pi}{2z}} \, e^{-z} . $$
Theo @eq:bsfn-modified-recurrence với $\nu = \frac12$ và $K_{-1/2} = K_{1/2}$, ta được $K_{3/2}(z) = K_{1/2}(z) + \frac1z K_{1/2}(z) = \sqrt{\frac{\pi}{2z}} \, e^{-z} \big( 1 + \frac1z \big)$.
2. Hệ quả chỉ nói rằng sai số nhỏ hơn mọi lũy thừa của $\frac1z$. Hàm $\sqrt{\frac{\pi}{2z}} \, e^{-z} (1 + e^{-z})$ có cùng khai triển với $z > 0$. Một khai triển tiệm cận không xác định duy nhất hàm.
:::

::: solution exr:bsfn-chain
1. Với $u = y(x) \cos \omega t$, phương trình là $(x y')' + \frac{\omega^2}{g} \, y = 0$. Đặt $s = 2\omega \sqrt{x/g}$ và $y(x) = w(s)$. Khi đó $x \frac{d}{dx} = \frac s2 \frac{d}{ds}$. Ta nhân phương trình với $x$ và được $\frac s2 \big( \frac s2 w' \big)' + \frac{s^2}{4} w = 0$, tức là $s^2 w'' + s w' + s^2 w = 0$. Đó là phương trình Bessel cấp 0. Nghiệm phải bị chặn tại $s = 0$, nên $w = C J_0(s)$. Điều kiện tại cái móc là $J_0(2\omega \sqrt{L/g}) = 0$. Do đó
$$ \omega_k = \frac{j_{0,k}}{2} \sqrt{\frac gL} , \qquad y_k(x) = C \, J_0 \big( j_{0,k} \sqrt{x/L} \big) . $$
2. Chu kỳ là $\frac{2\pi}{\omega_1} = \frac{4\pi}{j_{0,1}} \sqrt{\frac Lg} = 1.668$ s. Khối lượng trên sợi dây có chu kỳ $2.006$ s. Dây xích dao động nhanh hơn, vì khối lượng của dây xích trải ra trên cả độ dài và trung bình ở gần cái móc hơn.
3. Ở độ cao $x$ với $j_{0,2} \sqrt{x/L} = j_{0,1}$. Vậy $\frac xL = \big( \frac{2.404826}{5.520078} \big)^2 = 0.1898$, tức là ở phía trên đầu tự do khoảng 19 cm.
:::

::: solution exr:bsfn-basel
Với $\nu = \frac12$, các không điểm là $k\pi$. Hai tổng của @eq:bsfn-rayleigh là
$$ \sum_{k=1}^{\infty} \frac{1}{k^2 \pi^2} = \frac{1}{4 \cdot \frac32} = \frac16 , \qquad \sum_{k=1}^{\infty} \frac{1}{k^4 \pi^4} = \frac{1}{16 \cdot \frac94 \cdot \frac52} = \frac{1}{90} . $$
Vậy $\sum \frac{1}{k^2} = \frac{\pi^2}{6}$ và $\sum \frac{1}{k^4} = \frac{\pi^4}{90}$. Với $\nu = -\frac12$, các không điểm là $(k - \frac12)\pi$, và $\sum_k \frac{4}{(2k - 1)^2 \pi^2} = \frac{1}{4 \cdot \frac12} = \frac12$. Do đó $\sum \frac{1}{(2k - 1)^2} = \frac{\pi^2}{8}$.
:::

::: solution exr:bsfn-ball
1. Đặt $\rho = |\xi|$. Theo @thm:bsfn-radial-fourier và $\big( s^{d/2} J_{d/2}(s) \big)' = s^{d/2} J_{d/2-1}(s)$, với $s = 2\pi r \rho$, ta có
$$ \begin{aligned} \hat f(\xi) &= 2\pi \rho^{1 - d/2} \int_0^R J_{d/2-1}(2\pi r \rho) \, r^{d/2} \, dr \\ &= 2\pi \rho^{1 - d/2} \, \frac{R^{d/2} \, J_{d/2}(2\pi R \rho)}{2\pi \rho} = \Big( \frac R\rho \Big)^{d/2} J_{d/2}(2\pi R \rho) . \end{aligned} $$
Với $d = 3$ và $s = 2\pi R \rho$, công thức của $J_{3/2}$ cho $\hat f(\xi) = \frac{R}{\pi \rho^2} \big( \frac{\sin s}{s} - \cos s \big)$.
2. Khi $\rho \to 0$, số hạng đầu tiên của chuỗi cho $\big( \frac R\rho \big)^{d/2} \frac{(\pi R \rho)^{d/2}}{\Gamma(d/2 + 1)} = \frac{\pi^{d/2} R^d}{\Gamma(\frac d2 + 1)}$. Hàm $\hat f$ liên tục, và $\hat f(0)$ là thể tích.
3. Thể tích cũng là $\int |f|^2 = \int |\hat f|^2$. Trong tọa độ cực và với $t = 2\pi R \rho$, giá trị này là $\sigma_d \int_0^\infty \big( \frac R\rho \big)^d J_{d/2}(2\pi R \rho)^2 \, \rho^{d-1} \, d\rho = \sigma_d \, R^d \int_0^\infty J_{d/2}(t)^2 \, \frac{dt}{t}$. Thể tích của hình cầu là $\int_0^R \sigma_d \, r^{d-1} dr = \frac{\sigma_d R^d}{d}$. Vậy tích phân là $\frac1d$. Với $d = 2$, tích phân là $\frac12$. Trong @ex:bsfn-star, ta có $4 \int_0^\infty J_1^2 \, \frac{dt}{t} = 2$, cùng một kết quả.
:::

::: solution exr:bsfn-k-zero
Với $s = \cosh t$, công thức @eq:bsfn-macdonald cho $\nu = 0$ là $K_0(x) = \int_1^\infty \frac{e^{-xs}}{\sqrt{s^2 - 1}} \, ds$. Ta viết $\frac{1}{\sqrt{s^2 - 1}} = \frac1s + d(s)$ với $d(s) > 0$.

*Phần có $d$.* Ta có $\int_1^S d(s) \, ds = \ln \big( S + \sqrt{S^2 - 1} \big) - \ln S \to \ln 2$ khi $S \to \infty$. Vậy $d$ khả tích, và $\int_1^\infty e^{-xs} d(s) \, ds \to \ln 2$ khi $x \to 0+$ theo định lý hội tụ bị trội (@thm:mct-dominated).

*Phần có $\frac1s$.* Với $u = xs$ và một lần tích phân từng phần, ta được
$$ \int_1^\infty e^{-xs} \, \frac{ds}{s} = \int_x^\infty e^{-u} \, \frac{du}{u} = - e^{-x} \ln x + \int_x^\infty e^{-u} \ln u \, du . $$
Ở đây $e^{-x} \ln x = \ln x + O(x \ln x)$, và tích phân cuối cùng tiến tới $\int_0^\infty e^{-u} \ln u \, du = \Gamma'(1) = \psi(1) = -\gamma$ (@sec:gmfn-digamma).

Kết hợp lại, ta được $K_0(x) = -\ln x + \ln 2 - \gamma + o(1)$. Với $x = 0.1$, công thức cho $2.41852$, còn $K_0(0.1) = 2.42707$.
:::

::: solution exr:bsfn-robin
1. Ta có $z^{-\nu} J_\nu(z) = 2^{-\nu} G_\nu(z^2)$ và $z J_\nu' = \nu J_\nu - z J_{\nu+1}$. Từ chuỗi, ta được
$$ F(z) = 2^{-\nu} \sum_{m=0}^{\infty} \frac{(-1)^m (\nu + c + 2m)}{m! \, \Gamma(\nu + m + 1)} \Big( \frac z2 \Big)^{2m} . $$
Chuỗi hội tụ với mọi $z$ và chỉ có các lũy thừa chẵn.
2. Giả sử $F(a) = 0$ với một số phức $a$. Ta dùng $u_a$ và @eq:bsfn-lommel từ chứng minh của @thm:bsfn-zeros. Từ $u_a(r) = \big( \frac r2 \big)^\nu G_\nu(a^2 r^2)$ và chuỗi ở trên, ta được $u_a'(1) + c \, u_a(1) = F(a) = 0$. Giả sử $a^2$ không thực, và đặt $b = \bar a$. Khi đó $u_b = \overline{u_a}$ thỏa mãn cùng điều kiện, và vế phải của @eq:bsfn-lommel là $-c \, u_a(1) u_b(1) + c \, u_a(1) u_b(1) = 0$. Vậy $\int_0^1 r \, |u_a|^2 \, dr = 0$, một mâu thuẫn. Giả sử $a^2 \le 0$. Khi đó mọi số hạng của chuỗi của $F(a)$ đều $\ge 0$, và số hạng đầu tiên dương, vì $\nu + c > 0$. Vậy $F(a) > 0$. Trường hợp duy nhất còn lại là $a^2 > 0$.
3. Với $z = iy$, chuỗi của $F$ có các số hạng $\frac{2m - 1}{2 \cdot m! \, (m + 1)!} \big( \frac y2 \big)^{2m}$. Số hạng đầu tiên là $-\frac12$, và mọi số hạng khác dương. Vậy $F(iy)$ tăng từ $-\frac12$ đến $\infty$ với $y > 0$, và có một không điểm ở đó. Tính bằng số, ta được $y = 2.172476$. Bước cho $a^2 \le 0$ không còn đúng, vì bước này cần $\nu + c > 0$. Lập luận cho các số $a^2$ không thực vẫn đúng.
:::

::: solution exr:bsfn-nicholson
1. Hàm dưới dấu tích phân của @eq:bsfn-macdonald là chẵn, nên $K_\nu(z) = \frac12 \int_{-\infty}^{\infty} e^{-z \cosh s + \nu s} \, ds$. Tích của hai tích phân như thế là một tích phân kép hội tụ tuyệt đối, vì $\operatorname{Re} z = x \cos \alpha > 0$. Ta đặt $s = T + U$ và $t = T - U$, với $ds \, dt = 2 \, dT \, dU$. Theo các công thức cộng của $\cosh$,
$$ \begin{aligned} & z \cosh(T + U) + \bar z \cosh(T - U) = 2x \, (p \cosh U + i q \sinh U) , \\ & p = \cos \alpha \cosh T , \quad q = \sin \alpha \sinh T . \end{aligned} $$
Đặt $\rho = \sqrt{p^2 + q^2}$ và $\varphi = \arctan \frac qp \in (-\frac\pi2, \frac\pi2)$. Khi đó biểu thức trong ngoặc là $\rho \cosh(U + i\varphi)$, và $\rho^2 = \cos^2 \alpha \, (1 + \sinh^2 T) + \sin^2 \alpha \sinh^2 T = \sinh^2 T + \cos^2 \alpha$. Trong tích phân theo $U$, ta dời đường lấy tích phân từ $\operatorname{Im} = \varphi$ về đường thẳng thực. Trong dải giữa hai đường ấy, $\operatorname{Re} \cosh(U + i\eta) = \cosh U \cos \eta \ge \cosh U \cos \varphi$, nên hai đầu không đóng góp gì, và theo định lý Cauchy,
$$ \int_{-\infty}^{\infty} e^{-2x\rho \cosh(U + i\varphi)} \, dU = \int_{-\infty}^{\infty} e^{-2x\rho \cosh U} \, dU = 2 K_0(2x\rho) . $$
Vậy $K_\nu(z) K_\nu(\bar z) = \frac14 \cdot 2 \int_{-\infty}^{\infty} e^{2\nu T} \, 2 K_0(2x\rho) \, dT = 2 \int_0^\infty K_0(2x\rho) \cosh 2\nu T \, dT$.
2. Hàm $K_\nu$ liên tục trong mặt phẳng có vết cắt. Vậy vế trái tiến tới $K_\nu(ix) \, K_\nu(-ix)$. Theo @eq:bsfn-modified-turn với $z = -ix$, ta có $K_\nu(-ix) = \frac{\pi i}{2} \, e^{i\nu\pi/2} H_\nu^{(1)}(x)$, và $K_\nu(ix)$ là liên hợp phức của số này. Tích của hai số là $\frac{\pi^2}{4} \, |H_\nu^{(1)}(x)|^2 = \frac{\pi^2}{4} (J_\nu^2 + Y_\nu^2)$. Ở vế phải, $K_0$ giảm, nên hàm dưới dấu tích phân không vượt quá $K_0(2x \sinh T) \cosh 2\nu T$. Hàm này khả tích: tại 0, hàm là $O(1 + |\ln T|)$ theo @exr:bsfn-k-zero, và với $T$ lớn, hàm là $O(e^{-2x \sinh T + 2|\nu| T})$. Theo định lý hội tụ bị trội, giới hạn là $2 \int_0^\infty K_0(2x \sinh T) \cosh 2\nu T \, dT$. Ta nhân với $\frac{4}{\pi^2}$.
3. Với $s = x \sinh t$ và $dt = \frac{ds}{x \cosh t}$, ta được
$$ x \big( J_\nu(x)^2 + Y_\nu(x)^2 \big) = \frac{8}{\pi^2} \int_0^\infty K_0(2s) \, \frac{\cosh 2\nu t}{\cosh t} \, ds , \qquad \sinh t = \frac sx . $$
Với $s$ cố định, số $t$ giảm khi $x$ tăng. Đạo hàm lôgarit của $\frac{\cosh 2\nu t}{\cosh t}$ theo $t$ là $2\nu \tanh 2\nu t - \tanh t$. Với $t > 0$, đạo hàm này dương nếu $|2\nu| > 1$ và âm nếu $|2\nu| < 1$. Từ đó ta có điều phải chứng minh. Theo @thm:bsfn-hankel-expansion, $|H_\nu^{(1)}(x)|^2 \sim \frac{2}{\pi x}$, nên giới hạn là $\frac2\pi$. Với $\nu = \pm \frac12$, tích này là hằng.
:::

::: solution exr:bsfn-distances
Theo @eq:frob-bessel-normal, $u'' + Q u = 0$ với $Q(x) = 1 - \frac{\nu^2 - 1/4}{x^2}$. Hàm $Q$ này tăng ngặt. Đặt $h = h_k$ và $v(x) = u(x + h)$. Khi đó $v'' + Q(x + h) \, v = 0$ và $Q(x + h) > Q(x)$. Hàm $u$ có các không điểm liên tiếp $j_{\nu,k}$ và $j_{\nu,k+1}$. Theo @thm:strm-comparison với $p = 1$, hàm $v$ có một không điểm nằm hẳn giữa chúng. Vậy $u$ có một không điểm $x_0$ với $j_{\nu,k+1} < x_0 < j_{\nu,k+1} + h$. Do đó $j_{\nu,k+2} \le x_0$ và $h_{k+1} < h_k$.

Giới hạn có được từ @thm:bsfn-mcmahon: $h_k = \beta_{\nu,k+1} - \beta_{\nu,k} + O(\frac1k) = \pi + O(\frac1k)$.

Với $0 \le \nu < \frac12$, hàm $Q$ giảm. Ta dùng phép tịnh tiến sang trái, $v(x) = u(x - h_k)$, trên khoảng từ $j_{\nu,k+1}$ đến $j_{\nu,k+2}$. Ở đây $Q(x - h_k) > Q(x)$, nên $v$ có một không điểm $x_1$ ở bên trong khoảng này. Không điểm $x_1 - h_k$ của $u$ lớn hơn $j_{\nu,k}$, nên ít nhất là $j_{\nu,k+1}$. Do đó $j_{\nu,k+1} + h_k \le x_1 < j_{\nu,k+2}$ và $h_k < h_{k+1}$. Các khoảng cách tăng đến $\pi$. Với $\nu = 0$, các khoảng cách là $3.11525$, $3.13365$, $3.13781$, và với $\nu = 1$, chúng là $3.18388$, $3.15788$, $3.15022$.
:::

::: solution exr:bsfn-hurwitz
1. Hệ số của $\big( -\frac w4 \big)^m$ ở vế phải là $\frac{\nu + 1 + m}{m! \, \Gamma(\nu + m + 2)} = \frac{1}{m! \, \Gamma(\nu + m + 1)}$. Đó là hệ số ở vế trái.
2. Cấp $\nu + 1$ thuộc $(-1, 0)$. Vậy theo @thm:bsfn-product, $G_{\nu+1}(w) = \frac{1}{\Gamma(\nu + 2)} \prod_k (1 - \frac{w}{a_k})$ với $a_k = j_{\nu+1,k}^2 > 0$. Tích hội tụ đều địa phương, nên ta có thể lấy đạo hàm lôgarit từng thừa số (@thm:cif-weierstrass). Với phần 1, khi $w$ không thực,
$$ \frac{G_\nu(w)}{G_{\nu+1}(w)} = \nu + 1 + \sum_{k=1}^{\infty} \frac{w}{w - a_k} , \qquad \operatorname{Im} \frac{w}{w - a_k} = \frac{\operatorname{Im} \big( w (\bar w - a_k) \big)}{|w - a_k|^2} = - \frac{a_k \operatorname{Im} w}{|w - a_k|^2} . $$
Mọi phần ảo có cùng dấu và không phần ảo nào bằng 0. Vậy thương không thực, và $G_\nu(w) \ne 0$.
3. Với $s \ge 0$, ta có $G_\nu(-s) = \sum_m \frac{(s/4)^m}{m! \, \Gamma(\nu + m + 1)}$. Với $m = 0$, hệ số âm, vì $\Gamma < 0$ trên $(-1, 0)$. Với $m \ge 1$, số $\nu + m + 1$ dương, nên mọi hệ số khác dương. Vậy $G_\nu(-s)$ tăng ngặt từ một số âm đến $\infty$, và có đúng một không điểm $s_0 > 0$.

   Bây giờ $z^{-\nu} J_\nu(z) = 2^{-\nu} G_\nu(z^2)$. Theo phần 2 và phần 3, một không điểm $z$ có $z^2 > 0$ hoặc $z^2 = -s_0$. Trong trường hợp thứ nhất, $z$ là thực, và trường hợp thứ hai cho hai không điểm $\pm i \sqrt{s_0}$.

4. Theo @eq:bsfn-three-term, $J_{-3/2} = -\frac1z J_{-1/2} - J_{1/2} = -\sqrt{\frac{2}{\pi z}} \, \big( \frac{\cos z}{z} + \sin z \big)$. Với $z = it$, biểu thức trong ngoặc là $i \big( \sinh t - \frac{\cosh t}{t} \big)$. Vậy phương trình là $t \tanh t = 1$, và $t = 1.1997$.
:::

::: solution exr:bsfn-zeros-two
Với $\nu = 2$, điểm xuất phát là $\beta - \frac{15}{8\beta}$ với $\beta = (k + \frac34)\pi$. Hàm `Zero` của gói `examples/N23/bessel` thực hiện các bước $x - \frac{J_2(x)}{J_2'(x)}$ với $J_2'(x) = \frac2x J_2(x) - J_3(x)$.

| $k$ | điểm xuất phát | $j_{2,k}$ |
|---|---|---|
| 1 | 5.156741 | 5.135622301841 |
| 2 | 8.422350 | 8.417244140400 |
| 3 | 11.621818 | 11.619841172149 |
| 4 | 14.796916 | 14.795951782351 |
| 5 | 17.960361 | 17.959819494988 |

*Không thiếu không điểm nào.* Khoảng cách giữa hai không điểm của $J_2$ ít nhất là $\pi$ (@sec:frob-bessel-zeros). Các khoảng cách trong bảng nhỏ hơn $3.3$, nên không có không điểm nào giữa hai số kề nhau. Một không điểm $x_0$ ở trước không điểm đầu tiên sẽ không vượt quá $5.1357 - \pi < 2$. Nhưng theo @cor:bsfn-rayleigh, $\frac{1}{x_0^2} < \sum_k j_{2,k}^{-2} = \frac{1}{12}$, nên $x_0 > 3.4$, một mâu thuẫn.
:::

::: solution exr:bsfn-lean
Hệ thức truy hồi của Mathlib là $2a \, J_a(x) = x J_{a-1}(x) + x J_{a+1}(x)$ với mọi $a$ và $x$ phức. Hệ thức này không có phép chia. Ta chia cho $z \ne 0$. Công thức thứ hai là công thức thứ nhất với $n = 2$ cộng với $\frac4z$ lần công thức thứ nhất với $n = 1$.

```lean
import Mathlib.Analysis.SpecialFunctions.Bessel

open Complex

theorem besselJ_three_term (n : ℤ) {z : ℂ} (hz : z ≠ 0) :
    besselJ (n + 1) z + besselJ (n - 1) z = 2 * n / z * besselJ n z := by
  have h := two_mul_self_mul_besselJ (n : ℂ) z
  rw [div_mul_eq_mul_div, h]
  field_simp
  ring

theorem besselJ_three {z : ℂ} (hz : z ≠ 0) :
    besselJ 3 z = (8 / z ^ 2 - 1) * besselJ 1 z - 4 / z * besselJ 0 z := by
  have h1 := besselJ_three_term 1 hz
  have h2 := besselJ_three_term 2 hz
  norm_num at h1 h2
  linear_combination h2 + 4 / z * h1
```
:::
