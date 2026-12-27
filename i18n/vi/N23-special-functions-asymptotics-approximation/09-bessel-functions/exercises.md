---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/exercises.md
source_hash: "44744c7f"
translator: agent
reviewed_by: ""
---

::: exercise exr:bsfn-three-halves {level=1}
1. Tìm $J_{3/2}$ và $Y_{3/2}$ từ @eq:bsfn-half bằng @eq:bsfn-derivative, và kiểm tra kết quả của bạn bằng định thức Wronski.
2. N4 chỉ ra rằng các số $j_{3/2,k}$ là các nghiệm dương của $\tan x = x$ (@exr:frob-bessel-half). Tính hai số hạng của khai triển McMahon với $k = 1$ và $k = 2$, và so sánh chúng với $4.493409$ và $7.725252$.
:::

::: exercise exr:bsfn-maxima {level=1}
1. Chỉ ra rằng các cực đại địa phương của $J_0$ trên $(0, \infty)$ ở tại các điểm $j_{1,2k}$ và các cực tiểu địa phương ở tại các điểm $j_{1,2k-1}$, với $k \ge 1$.
2. Dùng @eq:bsfn-energy-derivative để chỉ ra rằng các số $|J_0(j_{1,k})|$ giảm theo $k$.
3. So sánh $J_0(j_{1,2}) = 0.300116$ với biên độ $\sqrt{2/(\pi x)}$ của số hạng chính tại $x = j_{1,2} = 7.015587$.
:::

::: exercise exr:bsfn-mean-height {level=1}
1. Tính $\int_0^a x \, J_0(x) \, dx$ với $a > 0$.
2. Chỉ ra rằng trung bình của dạng dao động $J_0(j_{0,k} r)$ trên đĩa đơn vị là $\frac{2 J_1(j_{0,k})}{j_{0,k}}$. Trung bình của một dạng dao động $J_n(j_{n,k} r) \cos n\theta$ với $n \ge 1$ là gì?
3. Tìm các hệ số của chuỗi Fourier-Bessel của $f = 1$ với $\nu = 0$.
:::

::: exercise exr:bsfn-squares {level=1}
Chỉ ra rằng $J_0(x)^2 + 2 \sum_{n=1}^{\infty} J_n(x)^2 = 1$ với $x$ thực, một lần bằng @eq:bsfn-fourier và một lần bằng @thm:bsfn-addition. Công thức có còn đúng với $x$ phức không?
:::

::: exercise exr:bsfn-modulation {level=2}
1. Viết $\cos(x \sin \theta)$ và $\sin(x \sin \theta)$ thành chuỗi Fourier theo $\theta$ với $x$ thực, và suy ra
$$ \sum_{m=0}^{\infty} (2m + 1) \, J_{2m+1}(x) = \frac x2 . $$
2. Một đài phát thanh phát $\cos(\omega_0 t + x \sin \omega t)$, một sóng có tần số lên xuống. Viết sóng này thành một tổng các sóng có tần số không đổi. Với số $x > 0$ nhỏ nhất nào thì không có sóng nào có chính tần số $\omega_0$?
:::

::: exercise exr:bsfn-half-bound {level=2}
Chỉ ra rằng $|J_n(x)| < \frac{1}{\sqrt2}$ với mỗi số nguyên $n \ge 1$ và mỗi $x$ thực. Cho $\varepsilon > 0$. Chỉ ra rằng với $x$ cố định, nhiều nhất $\frac{1}{2 \varepsilon^2}$ số nguyên $n \ge 1$ có $|J_n(x)| \ge \varepsilon$.
:::

::: exercise exr:bsfn-hankel-wronskian {level=2}
1. Chỉ ra rằng $W(H_\nu^{(1)}, H_\nu^{(2)})(z) = -\frac{4i}{\pi z}$, và đối chiếu kết quả này với các số hạng chính của hai hàm.
2. Cho $\nu$ thực và $x > 0$. Viết $H_\nu^{(1)}(x) = M(x) \, e^{i\theta(x)}$ với $M > 0$ và một hàm khả vi $\theta$. Chỉ ra rằng $M(x)^2 \, \theta'(x) = \frac{2}{\pi x}$. Tại sao có thể có $M > 0$?
:::

::: exercise exr:bsfn-kepler {level=2}
Một hành tinh chuyển động trên một elip có bán trục lớn $a$ và tâm sai $0 < e < 1$. Khoảng cách từ hành tinh đến mặt trời là $r = a (1 - e \cos E)$, trong đó góc $E$ được cho bởi phương trình Kepler $M = E - e \sin E$, và $M$ tỉ lệ với thời gian. N4 viết $E$ thành một chuỗi (@exr:frob-watson-paper). Bây giờ ta muốn tìm khoảng cách.

1. Chỉ ra rằng $\frac ar$ là một hàm chẵn của $M$, thuộc lớp $C^1$, có chu kỳ $2\pi$, và
$$ \frac ar = 1 + 2 \sum_{n=1}^{\infty} J_n(ne) \cos nM , $$
với sự hội tụ đều.
2. Tìm $\sum_{n=1}^{\infty} J_n(\frac n2)$.
:::

::: exercise exr:bsfn-k-half {level=2}
1. Tìm $K_{1/2}(z)$ và $K_{3/2}(z)$ dưới dạng đóng, với $z$ trong mặt phẳng có vết cắt.
2. Mọi số $a_k(\frac12)$ với $k \ge 1$ bằng 0. Tại sao @cor:bsfn-modified-expansion vẫn chưa chứng minh công thức của bạn cho $K_{1/2}$?
:::

::: exercise exr:bsfn-chain {level=2}
Một dây xích có độ dài $L$ và khối lượng không đổi $\rho$ trên mỗi đơn vị độ dài treo trên một cái móc. Gọi $x$ là độ cao so với đầu tự do của dây xích, và gọi $u(x, t)$ là độ lệch nhỏ sang bên. Phần dây xích ở dưới $x$ có trọng lượng $\rho g x$, và đó là lực căng tại $x$. Vậy định luật Newton cho một đoạn ngắn cho mô hình
$$ \rho \, \frac{\partial^2 u}{\partial t^2} = \frac{\partial}{\partial x} \Big( \rho g x \, \frac{\partial u}{\partial x} \Big) , \qquad u(L, t) = 0 , $$
và $u$ bị chặn tại $x = 0$.

1. Tìm mọi nghiệm $u = y(x) \cos \omega t$ với $\omega > 0$. Phép thế $s = 2 \omega \sqrt{x/g}$ giúp ích ở đây.
2. Chu kỳ dài nhất của một dây xích với $L = 1$ m và $g = 9.81 \, \text{m/s}^2$ là bao nhiêu? So sánh chu kỳ này với trường hợp một khối lượng nhỏ treo trên một sợi dây nhẹ cùng độ dài, có chu kỳ $2\pi \sqrt{L/g}$.
3. Trong dạng dao động thứ hai, ngoài cái móc còn có một điểm của dây xích đứng yên. Điểm ấy ở độ cao nào?
:::

::: exercise exr:bsfn-basel {level=2}
Dùng @cor:bsfn-rayleigh với $\nu = \pm \frac12$ để tìm $\sum_{k \ge 1} \frac{1}{k^2}$, $\sum_{k \ge 1} \frac{1}{k^4}$ và $\sum_{k \ge 1} \frac{1}{(2k - 1)^2}$.
:::

::: exercise exr:bsfn-ball {level=2}
Cho $d \ge 2$, và cho $f$ bằng 1 trên hình cầu $|x| \le R$ trong $\mathbb{R}^d$ và bằng 0 ở chỗ khác.

1. Chỉ ra rằng $\hat f(\xi) = \big( \frac{R}{|\xi|} \big)^{d/2} J_{d/2}(2\pi R |\xi|)$ với $\xi \ne 0$. Viết kết quả với $d = 3$ qua $\sin$ và $\cos$.
2. Suy ra thể tích của hình cầu từ giới hạn $\xi \to 0$.
3. Dùng định lý Plancherel (@thm:plch-plancherel) để chỉ ra rằng $\int_0^\infty J_{d/2}(t)^2 \, \frac{dt}{t} = \frac1d$. Với $d = 2$, so sánh điều này với @ex:bsfn-star.
:::

::: exercise exr:bsfn-k-zero {level=2}
Chỉ ra rằng $K_0(x) = -\ln \frac x2 - \gamma + o(1)$ khi $x \to 0+$. Bắt đầu với @eq:bsfn-macdonald và $s = \cosh t$, rồi so sánh tích phân với $\int_1^\infty e^{-xs} \frac{ds}{s}$.
:::

::: exercise exr:bsfn-robin {level=3}
Một hình trụ mất nhiệt vào không khí dẫn đến phương trình $x J_\nu'(x) + c \, J_\nu(x) = 0$. Cho $\nu > 0$ và $c \ge 0$, và đặt $F(z) = z^{-\nu} \big( z J_\nu'(z) + c \, J_\nu(z) \big)$.

1. Chỉ ra rằng $F$ là một hàm nguyên chẵn.
2. Chỉ ra rằng mọi không điểm của $F$ là thực.
3. Với $\nu = 1$ và $c = -2$, chỉ ra rằng $F$ có hai không điểm ảo. Bước nào trong chứng minh của bạn không còn đúng?
:::

::: exercise exr:bsfn-nicholson {level=3}
Cho $\nu$ thực và $x > 0$. Chứng minh công thức Nicholson
$$ J_\nu(x)^2 + Y_\nu(x)^2 = \frac{8}{\pi^2} \int_0^\infty K_0(2x \sinh t) \, \cosh 2\nu t \, dt . $$

1. Với $0 < \alpha < \frac\pi2$, đặt $z = x e^{i\alpha}$. Viết $K_\nu(z) \, K_\nu(\bar z)$ thành một tích phân kép bằng @eq:bsfn-macdonald, và dùng các biến $T = \frac{s + t}{2}$ và $U = \frac{s - t}{2}$. Chỉ ra rằng
$$ K_\nu(z) \, K_\nu(\bar z) = 2 \int_0^\infty K_0 \Big( 2x \sqrt{\sinh^2 T + \cos^2 \alpha} \, \Big) \cosh 2\nu T \, dT . $$
2. Cho $\alpha \to \frac\pi2$.
3. Kết luận rằng $x \big( J_\nu(x)^2 + Y_\nu(x)^2 \big)$ giảm theo $x$ nếu $|\nu| > \frac12$, và tăng nếu $|\nu| < \frac12$. Giới hạn của biểu thức này khi $x \to \infty$ là gì?
:::

::: exercise exr:bsfn-distances {level=3}
Cho $\nu > \frac12$ và $h_k = j_{\nu,k+1} - j_{\nu,k}$. Chỉ ra rằng $h_1 > h_2 > h_3 > \cdots$ và $h_k \to \pi$. Dùng @thm:strm-comparison cho hàm $u(x) = \sqrt x \, J_\nu(x)$ và một bản sao đã tịnh tiến của hàm này. Điều gì thay đổi với $0 \le \nu < \frac12$?
:::

::: exercise exr:bsfn-hurwitz {level=4 source=watson1922}
Năm 1889, Hurwitz tìm ra số các không điểm không thực của $z^{-\nu} J_\nu(z)$ khi $\nu < -1$ [@watson1922, Mục 15.27]. Cho $-2 < \nu < -1$. Chỉ ra rằng có đúng hai không điểm như thế, và chúng là $\pm i t$ với một $t > 0$ nào đó.

1. Chỉ ra rằng $G_\nu(w) = (\nu + 1) \, G_{\nu+1}(w) + w \, G_{\nu+1}'(w)$ đối với hàm của @eq:bsfn-series.
2. Dùng @thm:bsfn-product cho cấp $\nu + 1$. Chỉ ra rằng với $w \in \mathbb{C} \setminus \mathbb{R}$, thương $G_\nu(w)/G_{\nu+1}(w)$ không thực. Vậy mọi không điểm của $G_\nu$ là thực.
3. Chỉ ra rằng $G_\nu$ có đúng một không điểm trong $(-\infty, 0]$.
4. Tìm một phương trình cho $t$ trong trường hợp $\nu = -\frac32$, và giải phương trình này đến bốn chữ số.
:::

::: exercise exr:bsfn-zeros-two {level=2 compute=true}
Tính năm không điểm dương đầu tiên của $J_2$ đến 12 chữ số sau dấu chấm, bằng phương pháp Newton với khai triển McMahon làm điểm xuất phát. Bạn làm thế nào để chắc chắn rằng danh sách của bạn không thiếu không điểm nào?
:::

::: exercise exr:bsfn-lean {level=1 lean=true}
Mathlib có hàm $J_a(z)$ dưới tên `Complex.besselJ a z`, cùng với hệ thức truy hồi `Complex.two_mul_self_mul_besselJ`. Chứng minh trong Lean, với $n$ nguyên và $z \ne 0$, rằng
$$ J_{n+1}(z) + J_{n-1}(z) = \frac{2n}{z} \, J_n(z) , $$
và suy ra $J_3(z) = \big( \frac{8}{z^2} - 1 \big) J_1(z) - \frac4z \, J_0(z)$.
:::

## Cùng trao đổi

- Một người bạn nói rằng $J_0$ là “một hàm côsin đang mệt dần”. Những công thức nào của chương này ủng hộ hình ảnh ấy, và hình ảnh ấy sai ở đâu?
- Một thợ làm trống muốn có một mặt trống với các họa âm giống như của một sợi dây. Những kết quả nào về các không điểm cho thấy một màng tròn có độ dày không đổi không làm được điều đó? Người ấy có thể thay đổi điều gì?
- Đối với cùng một hàm, bây giờ ta có một chuỗi, ba tích phân, một khai triển và một tích. Bạn sẽ dùng mỗi công thức cho câu hỏi nào?
