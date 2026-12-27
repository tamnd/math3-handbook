---
title: "Một chu tuyến cho nghịch đảo của hàm gamma"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/07-gmfn-hankel.md
source_hash: "c6d705ae"
translator: agent
reviewed_by: ""
---

## Tích phân Hankel

Tích phân Euler chỉ cho $\Gamma(z)$ với $\operatorname{Re} z > 0$, vì hàm dưới dấu tích phân có một điểm kỳ dị tại 0. Hankel đã dời đường lấy tích phân ra xa điểm 0. Tích phân của ông hội tụ với mọi $z$ phức, và cho hàm nguyên $1/\Gamma$.

Trong mục này $t^{-z} = e^{-z \operatorname{Log} t}$ là lũy thừa chính trên mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$. Với $t = \rho e^{i\theta}$, trong đó $\rho > 0$ và $|\theta| < \pi$,
$$ |t^{-z}| = \rho^{-\operatorname{Re} z} \, e^{\theta \operatorname{Im} z} \le \rho^{-\operatorname{Re} z} \, e^{\pi |\operatorname{Im} z|} . $$ {#eq:gmfn-power-bound}

Cho $r > 0$ và $0 < \delta < \frac\pi2$. Chu tuyến $H_{r,\delta}$ có ba phần. Chu tuyến đi từ vô cực trên tia $\operatorname{Arg} t = -(\pi - \delta)$ tới đường tròn $|t| = r$. Sau đó chu tuyến đi trên đường tròn này theo chiều dương tới tia $\operatorname{Arg} t = \pi - \delta$. Trên tia này nó trở về vô cực. Với $\delta = 0$ cả hai tia nằm trên vết cắt $(-\infty, 0]$. Khi đó ta dùng các giới hạn của $t^{-z}$ từ hai phía: với $\rho > 0$, giá trị tại $t = -\rho$ là $\rho^{-z} e^{i\pi z}$ trên tia đầu tiên (phía dưới vết cắt) và $\rho^{-z} e^{-i\pi z}$ trên tia cuối cùng (phía trên vết cắt). Mỗi chu tuyến trong số này, và mỗi chu tuyến thuộc loại nêu trong phần 2 của định lý sau đây, là một **chu tuyến Hankel**. @fig:gmfn-contour cho thấy hai chu tuyến như vậy.

::: figure fig:gmfn-contour {fig=n23-gmfn-contour width=0.5}
Một chu tuyến Hankel $H_{r,\delta}$ với $r = 1$ và $\delta = 0.35$ (nét liền), và parabol $t = \mu (iu + 1)^2$ với $\mu = 1.6$ (nét đứt). Cả hai đi từ vô cực phía dưới vết cắt $(-\infty, 0]$ (nét đậm) và trở về vô cực phía trên vết cắt.
:::

::: theorem thm:gmfn-hankel (Tích phân Hankel) {lean="none: Mathlib không có tích phân này"}
Cho $z \in \mathbb{C}$.

1. Với mọi $r > 0$ và $0 \le \delta < \frac\pi2$,
$$ \frac{1}{\Gamma(z)} = \frac{1}{2\pi i} \int_{H_{r,\delta}} e^t \, t^{-z} \, dt , $$ {#eq:gmfn-hankel}
và tích phân hội tụ tuyệt đối. Tại $z = 0, -1, -2, \dots$ vế trái bằng 0.
2. Cho $c \colon \mathbb{R} \to \mathbb{C} \setminus (-\infty, 0]$ là một đường cong trơn từng khúc với $|c(u)| \to \infty$ khi $|u| \to \infty$. Giả sử có các số $\beta \in (\frac\pi2, \pi)$ và $U > 0$ sao cho $\operatorname{Arg} c(u) \ge \beta$ với $u \ge U$ và $\operatorname{Arg} c(u) \le -\beta$ với $u \le -U$. Khi đó @eq:gmfn-hankel cũng đúng với $c$ thay cho $H_{r,\delta}$, trong đó tích phân trên $c$ là giới hạn của các tích phân trên $c|_{[-T, T']}$ khi $T, T' \to \infty$.
:::

Kế hoạch có ba bước. Trước hết ta chỉ ra rằng tất cả các chu tuyến này cho cùng một số. Sau đó ta chỉ ra rằng số này là một hàm nguyên của $z$. Cuối cùng ta tính nó với $\operatorname{Re} z < 1$: khi đó chu tuyến có thể co về hai bờ của vết cắt, và tích phân Euler xuất hiện.

::: proof
*Sự hội tụ.* Trên các tia của $H_{r,\delta}$ ta có $|e^t| = e^{-\rho \cos \delta}$ với $|t| = \rho$. Theo @eq:gmfn-power-bound, môđun của hàm dưới dấu tích phân không vượt quá $e^{-\rho \cos \delta} \rho^{-\operatorname{Re} z} e^{\pi |\operatorname{Im} z|}$, và hàm này khả tích trên $(r, \infty)$.

*Cùng một giá trị với $\delta > 0$.* Mỗi $H_{r,\delta}$ với $\delta > 0$ thỏa mãn giả thiết của phần 2, với $\beta = \pi - \delta$. Vậy cho $c$ là một đường cong như trong phần 2, cho $H = H_{r,\delta}$ với $\delta > 0$, và đặt $\beta' = \min(\beta, \pi - \delta) > \frac\pi2$. Với $T$ và $T'$ lớn, đặt $R = |c(T')|$ và $R_- = |c(-T)|$. Ta đi dọc $c$ từ $c(-T)$ tới $c(T')$, rồi trên đường tròn $|t| = R$ tới tia $\operatorname{Arg} t = \pi - \delta$, rồi dọc $H$ theo chiều ngược lại tới đường tròn $|t| = R_-$, và trên đường tròn này tới $c(-T)$. Đây là một đường cong đóng trong mặt phẳng có vết cắt, và mặt phẳng có vết cắt là đơn liên. Vậy tích phân của $e^t t^{-z}$ trên đường cong đóng này bằng 0 (@thm:cint-simply-connected). Trên hai cung tròn ta có $\beta' \le |\operatorname{Arg} t| < \pi$, nên $|e^t| \le e^{-R |\cos \beta'|}$ trên cung thứ nhất. Môđun của tích phân trên cung này không vượt quá
$$ \pi R \cdot e^{-R |\cos \beta'|} \, R^{-\operatorname{Re} z} \, e^{\pi |\operatorname{Im} z|} , $$ {#eq:gmfn-arc-bound}
và cận này tiến tới 0 khi $R \to \infty$. Điều tương tự đúng với $R_-$. Vậy các tích phân trên $c|_{[-T, T']}$ hội tụ, và giới hạn là tích phân trên $H$. Nói riêng, tất cả các $H_{r,\delta}$ với $\delta > 0$ cho cùng một số. Ta gọi số này là $2\pi i \, I(z)$.

*Trường hợp $\delta = 0$.* Ta cố định $r$ và cho $\delta \to 0$. Trên các tia, với $\delta \le \frac\pi3$, môđun của hàm dưới dấu tích phân không vượt quá $e^{-\rho/2} \rho^{-\operatorname{Re} z} e^{\pi |\operatorname{Im} z|}$, và tại mỗi $\rho$ hàm này hội tụ tới giá trị của nó ở bờ tương ứng của vết cắt. Vậy các tích phân trên các tia hội tụ theo @thm:mct-dominated. Các tích phân trên các cung tròn cũng hội tụ, vì hàm dưới dấu tích phân bị chặn trên đường tròn. Do đó tích phân trên $H_{r,0}$ là $2\pi i \, I(z)$.

*Hàm $I$ là hàm nguyên.* Ta lấy $r = 1$ và $\delta = 0$. Theo @prop:cif-integral-holomorphic, tích phân trên đường tròn chỉnh hình theo $z$. Trên mỗi tia, với $z$ thuộc một tập compact $K$ mà $|z| \le M$ trên $K$, môđun của hàm dưới dấu tích phân không vượt quá $e^{-\rho} \rho^{M} e^{\pi M}$ với $\rho \ge 1$. Vậy các tích phân trên các tia chỉnh hình theo @lem:gmfn-parameter.

*Giá trị với $\operatorname{Re} z < 1$.* Ta lại dùng $H_{r,0}$ và viết $t = -\rho$ trên các tia. Trên tia đầu tiên $\rho$ đi từ $\infty$ tới $r$, trên tia cuối cùng từ $r$ tới $\infty$, và $dt = -d\rho$. Hai tia cộng lại cho
$$ \int_r^\infty e^{-\rho} \rho^{-z} \big( e^{i\pi z} - e^{-i\pi z} \big) \, d\rho = 2i \sin \pi z \int_r^\infty e^{-\rho} \rho^{-z} \, d\rho . $$
Môđun của tích phân trên đường tròn không vượt quá $2\pi r \cdot e^r r^{-\operatorname{Re} z} e^{\pi |\operatorname{Im} z|}$. Với $\operatorname{Re} z < 1$, cận này tiến tới 0 khi $r \to 0$. Tích phân trên $(r, \infty)$ tiến tới $\Gamma(1 - z)$. Vậy
$$ I(z) = \frac{\sin \pi z}{\pi} \, \Gamma(1 - z) , \qquad \operatorname{Re} z < 1 . $$
Nếu $z$ không phải là số nguyên, thì vế phải bằng $1/\Gamma(z)$ theo công thức phản xạ (@thm:gz-reflection). Cả $I$ và $1/\Gamma$ đều là hàm nguyên, và chúng trùng nhau trên một tập mở. Theo @thm:cif-identity, chúng trùng nhau trên $\mathbb{C}$.
:::

::: example ex:gmfn-hankel-integer (Số nguyên)
Cho $z = n$ là một số nguyên. Khi đó $t^{-n}$ có cùng giá trị ở hai phía của vết cắt, và các tích phân trên hai tia của $H_{r,0}$ triệt tiêu nhau. Phần còn lại là tích phân của $e^t t^{-n}$ trên một đường tròn quanh 0. Theo định lý thặng dư, tích phân này là $2\pi i$ nhân với hệ số của $t^{n-1}$ trong $e^t$. Hệ số ấy là $\frac{1}{(n - 1)!}$ với $n \ge 1$ và là $0$ với $n \le 0$, đúng như mong đợi.
:::

::: example ex:gmfn-parabola (Một tích phân trên đường thẳng thực)
Cho $\mu > 0$ và $c(u) = \mu (1 + iu)^2 = \mu (1 - u^2) + 2i\mu u$. Parabol này không gặp vết cắt: nếu $c(u)$ thực, thì $u = 0$ và $c(0) = \mu > 0$. Vì $1 + iu$ có acgumen trong $(-\frac\pi2, \frac\pi2)$ nên $\operatorname{Arg} c(u) = 2 \arctan u$, và đại lượng này tiến tới $\pm \pi$. Vậy phần 2 của định lý áp dụng được. Ta có $c(u)^{-z} = \mu^{-z} (1 + iu)^{-2z}$ và $c'(u) = 2i\mu (1 + iu)$, và do đó với mọi $z \in \mathbb{C}$ và $\mu > 0$
$$ \frac{1}{\Gamma(z)} = \frac{\mu^{1-z}}{\pi} \int_{-\infty}^{\infty} e^{\mu (1 + iu)^2} (1 + iu)^{1 - 2z} \, du . $$ {#eq:gmfn-parabola}
Môđun của thừa số mũ là $e^{\mu (1 - u^2)}$. Vậy hàm dưới dấu tích phân giảm như một hàm Gauss, và máy tính chỉ cần một khoảng ngắn. Với $z = \frac12$ lũy thừa của $1 + iu$ bằng 1, và công thức trở thành $\frac{1}{\sqrt\pi} = \frac{\sqrt\mu}{\pi} \int e^{\mu (1 + iu)^2} \, du$.
:::

## Tích phân beta Cauchy

Chu tuyến Hankel cũng có ích khi được mở ra thành một đường thẳng đứng. Việc này cần $\operatorname{Re} a > 1$, vì hàm mũ không giảm trên một đường thẳng đứng.

::: proposition prop:gmfn-cauchy-beta (Tích phân beta Cauchy) {lean="none: Mathlib không có tích phân này"}
Cho $a, b \in \mathbb{C}$ với $\operatorname{Re}(a + b) > 1$. Khi đó, với các lũy thừa chính,
$$ \int_{-\infty}^{\infty} (1 + it)^{-a} (1 - it)^{-b} \, dt = \pi \, 2^{2-a-b} \, \frac{\Gamma(a + b - 1)}{\Gamma(a) \, \Gamma(b)} , $$ {#eq:gmfn-cauchy-beta}
và tích phân hội tụ tuyệt đối. Nếu $a$ hoặc $b$ thuộc $\{0, -1, -2, \dots\}$, thì vế phải bằng 0.
:::

::: proof
*Sự hội tụ.* Các acgumen của $1 \pm it$ thuộc $(-\frac\pi2, \frac\pi2)$. Vậy môđun của hàm dưới dấu tích phân không vượt quá $C (1 + t^2)^{-\operatorname{Re}(a + b)/2}$ với $C = e^{\frac\pi2 (|\operatorname{Im} a| + |\operatorname{Im} b|)}$.

*Một đường thẳng đứng.* Cho $\operatorname{Re} a > 1$ và $s > 0$. Ta chỉ ra rằng
$$ \int_{-\infty}^{\infty} e^{s(1 + it)} (1 + it)^{-a} \, dt = \frac{2\pi \, s^{a-1}}{\Gamma(a)} . $$ {#eq:gmfn-vertical}
Với $\tau = s(1 + it)$, vế trái là $\frac{s^{a-1}}{i} \int e^\tau \tau^{-a} \, d\tau$ trên đường thẳng $\operatorname{Re} \tau = s$, theo chiều từ dưới lên. Ta so sánh phần của đường thẳng này trong $|\tau| \le R$ với phần của $H_{s,\delta}$ trong $|\tau| \le R$, trong đó $0 < \delta < \frac\pi2$. Hai phần được nối với nhau bằng hai cung của đường tròn $|\tau| = R$. Trên các cung này $\operatorname{Re} \tau \le s$, nên theo @eq:gmfn-power-bound môđun của mỗi tích phân trên một cung không vượt quá $\pi R \cdot e^s R^{-\operatorname{Re} a} e^{\pi |\operatorname{Im} a|}$. Cận này tiến tới 0 khi $R \to \infty$, vì $\operatorname{Re} a > 1$. Theo định lý Cauchy và @thm:gmfn-hankel, tích phân trên đường thẳng là $2\pi i / \Gamma(a)$.

*Trường hợp $\operatorname{Re} a > 1$ và $\operatorname{Re} b > 0$.* Với $\operatorname{Re} w > 0$ ta có $\int_0^\infty e^{-ws} s^{b-1} \, ds = \Gamma(b) \, w^{-b}$. Với $w > 0$, đẳng thức này là một phép đổi biến trong tích phân Euler. Theo @lem:gmfn-parameter, cả hai vế chỉnh hình theo $w$, nên đẳng thức đúng với mọi $w$ thỏa mãn $\operatorname{Re} w > 0$. Ta dùng nó với $w = 1 - it$ và thay vào tích phân $J$ ở vế trái của @eq:gmfn-cauchy-beta:
$$ \Gamma(b) \, J = \int_{-\infty}^{\infty} (1 + it)^{-a} \int_0^\infty e^{-s(1 - it)} s^{b-1} \, ds \, dt = \int_0^\infty s^{b-1} e^{-2s} \int_{-\infty}^{\infty} e^{s(1 + it)} (1 + it)^{-a} \, dt \, ds . $$
Định lý Fubini (@thm:fub-fubini) cho phép đổi thứ tự, vì $\int |(1 + it)^{-a}| \, dt$ và $\int e^{-s} s^{\operatorname{Re} b - 1} \, ds$ hữu hạn. Theo @eq:gmfn-vertical, biểu thức cuối bằng
$$ \frac{2\pi}{\Gamma(a)} \int_0^\infty s^{a + b - 2} e^{-2s} \, ds = \frac{2\pi}{\Gamma(a)} \, 2^{1-a-b} \, \Gamma(a + b - 1) . $$

*Trường hợp tổng quát.* Theo cận ở đầu chứng minh và @lem:gmfn-parameter, cả hai vế của @eq:gmfn-cauchy-beta chỉnh hình theo $a$ với $b$ cố định, và theo $b$ với $a$ cố định, trên nửa mặt phẳng $\operatorname{Re}(a + b) > 1$. Trước hết cố định $b$ với $\operatorname{Re} b > 0$. Hai vế trùng nhau với $\operatorname{Re} a > 1$, nên theo @thm:cif-identity chúng trùng nhau với $\operatorname{Re} a > 1 - \operatorname{Re} b$. Bây giờ cố định một $a \in \mathbb{C}$ bất kỳ. Hai vế trùng nhau với mọi $b$ thỏa mãn $\operatorname{Re} b > \max(0, 1 - \operatorname{Re} a)$, nên chúng trùng nhau với $\operatorname{Re} b > 1 - \operatorname{Re} a$.
:::

::: example ex:gmfn-cauchy-numbers (Hai phép thử)
Với $a = b = 1$ tích phân là $\int \frac{dt}{1 + t^2} = \pi$, và vế phải là $\pi \cdot 1 \cdot \Gamma(1) = \pi$. Với $a = 2.5$ và $b = 1.2$, một phép tính với 30 chữ số cho $1.2237151692$ ở cả hai vế. Tích phân là số thực mặc dù hàm dưới dấu tích phân nhận giá trị phức, vì phép thay $t \mapsto -t$ biến hàm dưới dấu tích phân thành liên hợp của nó khi $a$ và $b$ thực.
:::

## Độ lớn trên các đường thẳng đứng

Trên trục thực $\Gamma(x)$ tăng nhanh hơn mọi hàm mũ. Trên các đường thẳng đứng hàm gamma giảm. Với $\operatorname{Re} z = \frac12$, liên hợp của $z$ là $1 - z$, và @exr:gz-gamma-critical cho
$$ \big| \Gamma(\tfrac12 + iy) \big|^2 = \frac{\pi}{\cosh \pi y} , \qquad y \in \mathbb{R} . $$ {#eq:gmfn-half-line}
Với $\operatorname{Re} z = 1$ ta có $\Gamma(1 + iy) \Gamma(1 - iy) = iy \, \Gamma(iy) \Gamma(1 - iy) = \frac{i \pi y}{\sin (i \pi y)}$, và do đó
$$ |\Gamma(1 + iy)|^2 = \frac{\pi y}{\sinh \pi y} , \qquad y \ne 0 . $$ {#eq:gmfn-one-line}
Khi $|y| \to \infty$, cả hai môđun có cỡ một lũy thừa của $|y|$ nhân với $e^{-\pi |y|/2}$. @sec:eums-stirling cho độ lớn trên mọi đường thẳng đứng.

::: example ex:gmfn-size-by-cauchy (Cùng công thức đó từ tích phân beta Cauchy)
Lấy $a = 1 + iy$ và $b = 1 - iy$ với $y \ne 0$ thực. Vì $\operatorname{Log}(1 + it) - \operatorname{Log}(1 - it) = 2i \arctan t$, hàm dưới dấu tích phân của @eq:gmfn-cauchy-beta là $\frac{1}{1 + t^2} e^{2y \arctan t}$. Với $\theta = \arctan t$ tích phân là $\int_{-\pi/2}^{\pi/2} e^{2y\theta} \, d\theta = \frac{\sinh \pi y}{y}$. Vế phải là $\pi / |\Gamma(1 + iy)|^2$. Ta lại được @eq:gmfn-one-line.
:::

::: check chk:gmfn-hankel
1. Vì sao @eq:gmfn-hankel không đúng đối với một chu tuyến đi ra vô cực phía trên vết cắt và cũng đi từ vô cực vào phía trên vết cắt?
2. Dùng $1/\Gamma(z + 1) = 1/(z \Gamma(z))$ và một lần tích phân từng phần để kiểm tra rằng @eq:gmfn-hankel có hệ thức truy hồi đúng.
3. Tính $\int_{-\infty}^{\infty} \frac{dt}{(1 + it)^2 (1 - it)}$.
:::
