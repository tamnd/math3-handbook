---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/solutions.md
source_hash: "eb41c8e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:opol-opening
1. Đối với $x^4$, quy tắc Simpson cho $\frac13(1 + 0 + 1) = \frac23$. Quy tắc kia cho $2 \cdot \frac59 \cdot \frac{9}{25} = \frac25$, là giá trị đúng. Đối với $x^6$, quy tắc này cho $2 \cdot \frac59 \cdot \frac{27}{125} = \frac{6}{25} = 0.24$, còn tích phân là $\frac27 = 0.2857\ldots$
2. Ta tịnh tiến khoảng đi 1. Các nút là $1$ và $1 \pm \sqrt{3/5}$, và các trọng số vẫn là $\frac89$, $\frac59$ và $\frac59$.
3. Đối với $f(x) = (x - x_1)^2 (x - x_2)^2 (x - x_3)^2$, quy tắc cho 0, còn tích phân dương.
:::

::: answer chk:opol-recurrence
1. Ta có $p_0 = s_0^{-1/2}$ và $b_0 = \int x \, p_0^2 \, d\mu = \frac{s_1}{s_0}$. Vậy $b_0$ là khối tâm.
2. Các đa thức mới là $p_n \big( \frac{x - t}{s} \big)$. Các số mới là $s \, a_n$ và $s \, b_n + t$.
3. Các đa thức $p_0, \dots, p_{N-1}$ tồn tại. Đa thức tiếp theo $\pi_N$ là tích của các thừa số $x - x_i$ lấy trên $N$ điểm của giá. Chuẩn của đa thức này bằng 0, nên ta không thể chia cho chuẩn đó.
:::

::: answer chk:opol-zeros
1. Không điểm của $p_1$ là $b_0$. Khi $b_0 = b_1 = 0$, các không điểm của $p_2$ là các trị riêng $\pm a_1$ của $J_2$.
2. Không. Tại một không điểm chung, vế trái của @eq:opol-wronskian sẽ bằng 0.
3. Mọi không điểm nằm trong $(0, 1)$. Khoảng $(\frac13, \frac12)$ có độ đo 0, nên khoảng này chứa nhiều nhất một không điểm, theo @ex:opol-gap.
:::

::: answer chk:opol-quadrature
1. Bậc của $p_j \, p_k$ không vượt quá $2n - 2$, và quy tắc chính xác đến bậc $2n - 1$.
2. Không. Với $f(x) = 5x^4 - 3x^2$ và hàm trọng Legendre, tích phân bằng 0. Quy tắc với một nút cho $2f(0) = 0$. Quy tắc với hai nút $\pm\frac{1}{\sqrt3}$ cho $2 \big( \frac59 - 1 \big) = -\frac89$.
3. Quá nhỏ, vì vế phải của @eq:opol-gauss-error dương.
:::

::: answer chk:opol-favard
1. Đó là độ đo $\frac{dx}{\pi \sqrt{1 - x^2}}$ trên $(-1, 1)$ của @ex:opol-chebyshev. Các dãy bị chặn, nên đây là độ đo duy nhất.
2. Khối lượng có thể đi ra vô cực, và một hàm có giá bị chặn không nhận thấy điều đó. Khi đó độ đo giới hạn có thể có khối lượng nhỏ hơn hoặc các mômen nhỏ hơn. Cận $s_{2m+2}/R$ nói rằng phần của mômen bậc $m$ nằm ngoài $(-R, R]$ là nhỏ, đồng thời với mọi $N$.
3. Không. Hai quy tắc giống nhau với mỗi $n$, còn các tích phân là 0 và $\int_0^\infty w_0(x) \sin^2(2\pi \ln x) \, dx > 0$. Vậy ít nhất một trong hai giới hạn là sai.
:::

::: answer chk:opol-completeness
1. Có. Giá là $\{1, \frac12, \frac13, \dots\} \cup \{0\}$, và đây là một tập compact.
2. Số $x^{-\ln x} = e^{-(\ln x)^2}$ giảm chậm hơn $e^{-cx}$. Vậy $\int e^{cx} \, w_0 \, dx = \infty$ với mỗi $c > 0$, và ta không có dải nào mà trên đó $\Phi$ chỉnh hình.
3. Theo định lý Parseval, tổng này là $\int_{-1}^1 f^2 \, dx = 2$, vì $\int P_n^2 \, dx = \frac{2}{2n+1}$.
:::

::: answer chk:opol-classical
1. Đó là độ đo $\sqrt{1 - x^2} \, dx$. Hàng thứ hai của bảng với $\lambda = 1$ cho $a_n = \frac12$.
2. Ta có $P_1^{(\alpha,\beta)}(x) = \alpha + 1 - (\alpha + \beta + 2) \frac{1 - x}{2}$. Không điểm của đa thức này là $\frac{\beta - \alpha}{\alpha + \beta + 2}$, và đây chính là $b_0$.
3. Khi $\alpha = -1$, hàm trọng $(1 - x)^{-1} (1 + x)^\beta$ không khả tích. Ngoài ra, $w \varphi$ không tiến tới 0 tại $x = 1$, nên các số hạng biên vẫn còn.
:::

::: answer chk:opol-generating
1. Với $C_0 = 1$ và $C_1 = 2\lambda x$, trường hợp $n = 1$ cho $2 C_2 = 2(1 + \lambda) x \cdot 2\lambda x - 2\lambda$. Vậy $C_2^{(\lambda)}(x) = 2\lambda(\lambda + 1) x^2 - \lambda$.
2. Trong @eq:opol-gen-hermite, ta thay $x$ và $r$ bằng $-x$ và $-r$. Vậy $H_n(-x) = (-1)^n H_n(x)$. Khi $x = 0$, vế phải của @eq:opol-gen-laguerre là $(1 - r)^{-\alpha-1}$, nên $L_n^{(\alpha)}(0) = \frac{(\alpha+1)_n}{n!}$.
3. Giá trị là $(1 - r^2)^{-1/2} \exp \big( \frac{2x^2 r}{1 + r} \big)$. Giá trị này tiến tới $\infty$ khi $r \to 1$.
:::

::: answer chk:opol-asymptotics
1. Đó là các góc $\theta = \frac{(m + \frac34) \pi}{n + \frac12}$ với $m$ nguyên. Khoảng cách giữa chúng là $\frac{\pi}{n + 1/2}$. Đây là cận của @prop:opol-legendre-spacing, nên cận này đạt được trong giới hạn.
2. Ở đây $P_n^{(-1/2,-1/2)} = \frac{(1/2)_n}{n!} \, T_n$ và $T_n(\cos\frac zn) = \cos z$. Thừa số $n^{1/2} \frac{(1/2)_n}{n!}$ tiến tới $\frac{1}{\Gamma(1/2)} = \frac{1}{\sqrt\pi}$. Vậy $(z/2)^{1/2} J_{-1/2}(z) = \frac{\cos z}{\sqrt\pi}$, và khi $z > 0$, ta được $J_{-1/2}(z) = \sqrt{\frac{2}{\pi z}} \cos z$.
3. Các độ đo $\mu$ và $c\mu$ với $c > 0$ có cùng ma trận. Các trọng số có tổng $\mu(\mathbb{R})$, nên chúng cần số này.
:::

::: answer chk:opol-link-numerical-integration
1. Ta có $\alpha_k = b_k = 0$ và $\beta_k = a_k^2 = \frac{k^2}{4k^2 - 1}$.
2. Các đạo hàm cấp chẵn dương, nên quy tắc Gauss cho giá trị quá nhỏ. Các đạo hàm cấp lẻ âm. Với nút 1, thừa số $x - 1$ cũng âm, nên sai số dương và quy tắc Radau cho giá trị quá nhỏ. Với nút $-1$, thừa số $x + 1$ dương, và quy tắc cho giá trị quá lớn.
:::

## Lời giải

::: solution exr:opol-first-three
Các mômen là $s_n = \frac{1}{n+1}$. Vậy $p_0 = 1$ và $\pi_1 = x - \frac12$. Tiếp theo,
$$ \int_0^1 (x - \tfrac12)^2 \, dx = \tfrac{1}{12} , \qquad \text{nên} \quad p_1 = \sqrt{12} \, (x - \tfrac12) = \sqrt3 \, (2x - 1) . $$
Đối với $\pi_2 = x^2 + bx + c$, hai điều kiện là $\frac13 + \frac b2 + c = 0$ và $\frac14 + \frac b3 + \frac c2 = 0$. Hai điều kiện này cho $b = -1$ và $c = \frac16$. Cuối cùng, $\int_0^1 (x^2 - x + \frac16)^2 \, dx = \frac{1}{180}$, và
$$ p_2 = \sqrt{180} \, \big( x^2 - x + \tfrac16 \big) = \sqrt5 \, (6x^2 - 6x + 1) . $$
Tổng quát, $p_n(x) = \sqrt{2n + 1} \; P_n(2x - 1)$, theo @ex:opol-legendre-recurrence và một phép đổi biến affine đối với $x$.
:::

::: solution exr:opol-two-nodes
Các nút là các không điểm $\pm\frac{1}{\sqrt3}$ của $P_2(x) = \frac12 (3x^2 - 1)$. Do tính đối xứng, các trọng số bằng nhau, và tổng của chúng là 2. Vậy quy tắc là $f(-\frac{1}{\sqrt3}) + f(\frac{1}{\sqrt3})$. Hệ số đầu của $p_2 = \sqrt{5/2} \, P_2$ là $\kappa_2 = \sqrt{5/2} \cdot \frac32$, nên $\kappa_2^2 = \frac{45}{8}$. Theo @thm:opol-gauss-error, tích phân trừ đi giá trị của quy tắc bằng
$$ \frac{f^{(4)}(\xi)}{4! \cdot 45/8} = \frac{f^{(4)}(\xi)}{135} . $$
Kiểm tra lại: đối với $x^4$, số này là $\frac{24}{135} = \frac{8}{45}$, và $\frac25 - \frac29 = \frac{8}{45}$.
:::

::: solution exr:opol-symmetric
Các đa thức $(-1)^n p_n(-x)$ có các hệ số đầu $\kappa_n > 0$. Do tính đối xứng của $\mu$,
$$ \int p_m(-x) \, p_n(-x) \, d\mu(x) = \int p_m \, p_n \, d\mu , $$
nên các đa thức này trực chuẩn. Theo tính duy nhất trong @thm:opol-recurrence, chúng chính là các $p_n$. Khi đó $p_n^2$ là hàm chẵn, $x \, p_n(x)^2$ là hàm lẻ, và tích phân $b_n$ của hàm lẻ này bằng 0.

Bây giờ giả sử mọi $b_n$ đều bằng 0. Khẳng định đúng với $p_{-1} = 0$ và với $p_0$. Nếu khẳng định đúng với $n - 1$ và $n$ thì $a_{n+1} \, p_{n+1}(-x) = -x \, p_n(-x) - a_n \, p_{n-1}(-x) = (-1)^{n+1} \big( x \, p_n(x) - a_n \, p_{n-1}(x) \big)$. Biểu thức này là $(-1)^{n+1} a_{n+1} \, p_{n+1}(x)$.
:::

::: solution exr:opol-semicircle
Đặt $U_n(\cos\theta) = \frac{\sin((n+1)\theta)}{\sin\theta}$. Công thức cộng của hàm sin cho $2\cos\theta \sin((n+1)\theta) = \sin((n+2)\theta) + \sin(n\theta)$, nên $2x \, U_n = U_{n+1} + U_{n-1}$ với $U_0 = 1$ và $U_{-1} = 0$. Vậy $U_n$ là một đa thức bậc $n$ có hệ số đầu $2^n > 0$. Với $x = \cos\theta$, ta có $\sqrt{1 - x^2} \, dx = \sin^2\theta \, d\theta$, sai khác chiều lấy tích phân, và
$$ \frac2\pi \int_{-1}^1 U_m \, U_n \sqrt{1 - x^2} \, dx = \frac2\pi \int_0^\pi \sin((m+1)\theta) \sin((n+1)\theta) \, d\theta . $$
Tích phân này bằng 1 khi $m = n$ và bằng 0 khi $m \ne n$. Vậy $p_n = U_n$. Hệ thức truy hồi là $x \, p_n = \frac12 p_{n+1} + \frac12 p_{n-1}$, nên $a_n = \frac12$ với mọi $n \ge 1$ và $b_n = 0$.
:::

::: solution exr:opol-least-norm
1. Một đa thức $q$ bậc $n$ có hệ số đầu bằng 1 có dạng $q = \frac{1}{\kappa_n} p_n + \sum_{j<n} c_j \, p_j$. Vậy $\int |q|^2 \, d\mu = \frac{1}{\kappa_n^2} + \sum_{j<n} |c_j|^2$. Số này nhỏ nhất khi và chỉ khi mọi $c_j$ đều bằng 0. Khi đó chuẩn là $\frac{1}{\kappa_n}$.
2. Đối với hàm trọng Legendre, $\kappa_3 = \sqrt{7/2} \cdot \frac52$, nên $\kappa_3^2 = \frac{175}{8}$. Giá trị nhỏ nhất là $\frac{8}{175}$, đạt được ở đa thức $x^3 - \frac35 x$.
:::

::: solution exr:opol-quasi
Khi $c = 0$, đây là @thm:opol-zeros. Giả sử $c \ne 0$, đặt $r = p_{n+1} + c \, p_n$, và gọi $y_1 < \dots < y_{n+1}$ là các không điểm của $p_{n+1}$. Khi đó $r(y_j) = c \, p_n(y_j)$. Theo @eq:opol-wronskian, $p_{n+1}'(y_j) \, p_n(y_j) > 0$, nên dấu của các số $p_n(y_j)$ luân phiên. Vậy $r$ có một không điểm trong mỗi khoảng của $n$ khoảng $(y_j, y_{j+1})$, và các khoảng này nằm bên trong khoảng nhỏ nhất chứa giá.

Một không điểm nữa nằm ngoài $[y_1, y_{n+1}]$. Tại $y_{n+1}$, ta có $p_{n+1}' > 0$, nên $p_n(y_{n+1}) > 0$. Nếu $c < 0$ thì $r(y_{n+1}) < 0$, và $r(x) \to \infty$ khi $x \to \infty$, nên có một không điểm ở bên phải. Tại $y_1$, dấu của $p_n$ là $(-1)^n$. Nếu $c > 0$ thì $r(y_1)$ có dấu $(-1)^n$, còn khi $x \to -\infty$, dấu của $r$ là $(-1)^{n+1}$, nên có một không điểm ở bên trái. Ta có $n + 1$ không điểm thực phân biệt, và bậc của $r$ là $n + 1$.
:::

::: solution exr:opol-determinant
Với $n \ge 1$, ma trận $(s_{i+j})$ là thực và đối xứng, và theo @eq:opol-moment-condition, dạng toàn phương của ma trận này dương tại mọi vectơ khác 0. Vậy mọi trị riêng của ma trận đều dương (@thm:spectral-real), và $D_n > 0$.

Gọi $\Delta(x)$ là định thức lớn. Ta khai triển định thức này theo hàng cuối cùng. Đó là một đa thức, và hệ số của $x^n$ là $D_n$. Ta nhân hàng cuối cùng với $x^k$ rồi lấy tích phân. Vậy $\int x^k \, \Delta \, d\mu$ là định thức có hàng cuối cùng $s_k, s_{k+1}, \dots, s_{k+n}$. Khi $k < n$, hai hàng bằng nhau, và giá trị là 0. Khi $k = n$, giá trị là $D_{n+1}$. Vậy $\Delta$ trực giao với mọi đa thức bậc thấp hơn, và
$$ \int \Delta^2 \, d\mu = D_n \int x^n \, \Delta \, d\mu = D_n \, D_{n+1} . $$
Vậy $p_n = \Delta / \sqrt{D_n D_{n+1}}$. Hệ số đầu là $\kappa_n = \sqrt{D_n/D_{n+1}}$, và
$$ a_n^2 = \frac{\kappa_{n-1}^2}{\kappa_n^2} = \frac{D_{n-1} \, D_{n+1}}{D_n^2} \qquad (n \ge 1) . $$
:::

::: solution exr:opol-chebyshev-weights
Đặt $\theta_k = \frac{(2k-1)\pi}{2n}$. Các đa thức $T_0, \dots, T_{2n-1}$ sinh ra không gian các đa thức bậc không vượt quá $2n - 1$, nên ta chỉ cần kiểm tra quy tắc đối với chúng. Đối với $T_0 = 1$, cả hai vế đều là $\pi$. Với $1 \le j \le 2n - 1$, tích phân là $\int_0^\pi \cos j\theta \, d\theta = 0$. Tổng là phần thực của tổng một cấp số nhân:
$$ \sum_{k=1}^n e^{ij\theta_k} = e^{ij\pi/(2n)} \, \frac{1 - e^{ij\pi}}{1 - e^{ij\pi/n}} = \frac{1 - (-1)^j}{e^{-ij\pi/(2n)} - e^{ij\pi/(2n)}} = \frac{i \, (1 - (-1)^j)}{2 \sin \frac{j\pi}{2n}} . $$
Mẫu số khác 0 vì $0 < j < 2n$, và số này là thuần ảo. Vậy tổng của các côsin bằng 0. Quy tắc chính xác đến bậc $2n - 1$, và theo phần 3 của @thm:opol-gauss, đó là quy tắc Gauss.
:::

::: solution exr:opol-laguerre-derivative
Ta lấy đạo hàm của @eq:opol-laguerre-sum và đặt $k = j + 1$:
$$ \frac{d}{dx} L_n^{(\alpha)}(x) = -\sum_{k=1}^n \frac{(-x)^{k-1}}{(k-1)!} \cdot \frac{(\alpha + k + 1)_{n-k}}{(n-k)!} = -\sum_{j=0}^{n-1} \frac{(-x)^j}{j!} \cdot \frac{(\alpha + 1 + j + 1)_{n-1-j}}{(n-1-j)!} . $$
Tổng cuối cùng là $L_{n-1}^{(\alpha+1)}(x)$. Một cách thứ hai: phép lấy đạo hàm của @eq:opol-gen-laguerre theo $x$ nhân vế phải với $\frac{-r}{1 - r}$.
:::

::: solution exr:opol-hermite-laguerre
Cho $q$ là một đa thức bậc nhỏ hơn $2n$. Ta chỉ ra rằng $\int_{-\infty}^\infty L_n^{(-1/2)}(x^2) \, q(x) \, e^{-x^2} \, dx = 0$. Phần lẻ của $q$ cho 0. Phần chẵn là $r(x^2)$, trong đó $r$ là một đa thức bậc nhỏ hơn $n$. Với $t = x^2$,
$$ \int_{-\infty}^\infty L_n^{(-1/2)}(x^2) \, r(x^2) \, e^{-x^2} \, dx = \int_0^\infty L_n^{(-1/2)}(t) \, r(t) \, t^{-1/2} e^{-t} \, dt = 0 . $$
Vậy $L_n^{(-1/2)}(x^2)$ là một bội của $H_{2n}$. Hệ số đầu của đa thức này là $\frac{(-1)^n}{n!}$, và hệ số đầu của $H_{2n}$ là $2^{2n}$. Từ đó ta có thừa số.

Tương tự, $x \, L_n^{(1/2)}(x^2)$ trực giao với mọi đa thức bậc nhỏ hơn $2n + 1$. Đối với một đa thức lẻ $q = x \, r(x^2)$, tích phân là $\int_0^\infty L_n^{(1/2)}(t) \, r(t) \, t^{1/2} e^{-t} \, dt = 0$. Vậy $H_{2n+1}(x) = (-1)^n \, 2^{2n+1} \, n! \; x \, L_n^{(1/2)}(x^2)$.
:::

::: solution exr:opol-radau
1. Gọi $y_1, \dots, y_n$ và $v_1, \dots, v_n$ là các nút và các trọng số của quy tắc Gauss đối với độ đo $(1 + x) \, dx$ trên $[-1, 1]$. Các nút là các không điểm của $P_n^{(0,1)}$, và chúng nằm trong $(-1, 1)$. Cho $f$ là một đa thức bậc không vượt quá $2n$. Khi đó $f(x) = f(-1) + (1 + x) \, g(x)$, trong đó $g$ là một đa thức bậc không vượt quá $2n - 1$, và
$$ \int_{-1}^1 f \, dx = 2f(-1) + \int_{-1}^1 g(x) \, (1 + x) \, dx = 2f(-1) + \sum_{k=1}^n v_k \, \frac{f(y_k) - f(-1)}{1 + y_k} . $$
Vậy quy tắc có các trọng số $w_k = \frac{v_k}{1 + y_k} > 0$ tại $y_k$ và $w_0 = 2 - \sum w_k$ tại $-1$ là chính xác. Đối với $f(x) = \prod (x - y_k)^2$, quy tắc này nói rằng $w_0 \, f(-1) = \int f \, dx > 0$, nên $w_0 > 0$.
2. Khi $n = 1$, đa thức $x + b$ với $\int_{-1}^1 (x + b)(1 + x) \, dx = \frac23 + 2b = 0$ có không điểm $y_1 = \frac13$. Khi đó $v_1 = \int (1 + x) \, dx = 2$ và $w_1 = \frac{2}{4/3} = \frac32$. Vậy quy tắc là $\frac12 f(-1) + \frac32 f(\frac13)$. Đối với $1$, $x$ và $x^2$, quy tắc cho $2$, $0$ và $\frac23$.
:::

::: solution exr:opol-lambda-end
1. Ở đây $p_j(1)^2 = (j + \frac12) \, P_j(1)^2 = j + \frac12$. Vậy $K_n(1, 1) = \sum_{j=0}^{n-1} (j + \frac12) = \frac{n(n-1)}{2} + \frac n2 = \frac{n^2}{2}$.
2. Khi $p(1) = 0$, điều này hiển nhiên. Nếu $p(1) \ne 0$, ta áp dụng @prop:opol-christoffel-function cho $p/p(1)$. Đẳng thức xảy ra khi và chỉ khi $p$ là một bội của
$$ K_n(1, x) = \sum_{j=0}^{n-1} \big( j + \tfrac12 \big) P_j(x) = \frac n2 \cdot \frac{P_{n-1}(x) - P_n(x)}{1 - x} . $$
Bước cuối cùng là công thức Christoffel-Darboux cùng với @eq:opol-legendre-ab.
:::

::: solution exr:opol-quarter
Ta đặt $x = t^4$ và dùng $\int_0^\infty t^{m} e^{-(1-i)t} \, dt = \frac{m!}{(1 - i)^{m+1}}$:
$$ \int_0^\infty x^n e^{-x^{1/4}} \sin x^{1/4} \, dx = 4 \int_0^\infty t^{4n+3} e^{-t} \sin t \, dt = 4 \operatorname{Im} \frac{(4n + 3)!}{(1 - i)^{4n+4}} . $$
Vì $(1 - i)^2 = -2i$, ta có $(1 - i)^4 = -4$, nên $(1 - i)^{4n+4} = (-4)^{n+1}$ là số thực. Tích phân bằng 0, và cả hai hàm trọng có các mômen $4 \, (4n + 3)!$. Cả hai hàm trọng đều $\ge 0$.

Hàm $\sin x^{1/4}$ bị chặn và khác 0, nên đó là một phần tử của $L^2$ trực giao với mọi đa thức. Các đa thức không trù mật. Hàm trọng này không thỏa mãn giả thiết của @thm:opol-complete, vì $x^{1/4}$ tăng chậm hơn $cx$.
:::

::: solution exr:opol-turan
*Hai công thức cho đạo hàm.* Gọi $G(x, r)$ là vế trái của @eq:opol-gen-legendre và đặt $\varrho = 1 - 2xr + r^2$. Khi đó $\varrho \, \partial_x G = r \, G$ và $\varrho \, \partial_r G = (x - r) \, G$. Vậy $(x - r) \, \partial_x G = r \, \partial_r G$ và $\partial_x G - 2xr \, \partial_x G + r^2 \, \partial_x G = r \, G$. So sánh các hệ số của $r^n$ và của $r^{n+1}$, ta được
$$ x P_n' - P_{n-1}' = n P_n , \qquad P_{n+1}' - 2x P_n' + P_{n-1}' = P_n . $$
Cộng hai công thức này, ta có $P_{n+1}' - x P_n' = (n + 1) P_n$. Khi thay $n$ bằng $n - 1$, công thức trở thành $P_n' = x P_{n-1}' + n P_{n-1}$. Ở đây ta thay $P_{n-1}' = x P_n' - n P_n$ và được $(1 - x^2) P_n' = n (P_{n-1} - x P_n)$. Hệ thức truy hồi $(n + 1) P_{n+1} + n P_{n-1} = (2n + 1) x P_n$ là trường hợp $\lambda = \frac12$ của @eq:opol-gegenbauer-recurrence. Vậy với $P = P_n$,
$$ P_{n-1} = x P + \frac{1 - x^2}{n} \, P' , \qquad P_{n+1} = x P - \frac{1 - x^2}{n + 1} \, P' . $$

*Thương.* Đặt $N = n(n + 1)$. Vì $\frac1n - \frac{1}{n+1} = \frac1N$, ta được
$$ P_n^2 - P_{n-1} P_{n+1} = (1 - x^2) \, E(x) , \qquad E = P^2 + \frac{(1 - x^2) P'^2 - x P P'}{N} . $$
Trong $E'$, ta dùng $(1 - x^2) P'' = 2x P' - N P$ (@eq:frob-legendre-selfadjoint). Các số hạng chứa $P P'$ và thừa số $N$ triệt tiêu nhau, và
$$ N E' = x P'^2 - P P' - x P P'' . $$

*Dấu.* Gọi $x_1, \dots, x_n$ là các không điểm của $P$. Khi đó $\frac{P'}{P} = \sum \frac{1}{x - x_k}$ và $\frac{P'^2 - P P''}{P^2} = \sum \frac{1}{(x - x_k)^2}$. Vậy ở ngoài các không điểm,
$$ N E' = P^2 \sum_{k=1}^n \Big( \frac{x}{(x - x_k)^2} - \frac{1}{x - x_k} \Big) = P^2 \sum_{k=1}^n \frac{x_k}{(x - x_k)^2} . $$
Các không điểm đối xứng nhau qua 0. Các không điểm $x_k > 0$ và $-x_k$ cùng cho
$$ \frac{x_k}{(x - x_k)^2} - \frac{x_k}{(x + x_k)^2} = \frac{4x \, x_k^2}{(x^2 - x_k^2)^2} \ge 0 \qquad (x \ge 0) . $$
Vậy $E' \ge 0$ trên $[0, 1]$. Tại $x = 0$, ta có $E(0) = P(0)^2 + P'(0)^2/N > 0$, vì mọi không điểm của $P$ đều đơn. Vậy $E > 0$ trên $[0, 1]$, và cả trên $[-1, 0]$, vì $E$ là hàm chẵn. Từ đó suy ra khẳng định. Tại $x = \pm 1$, thừa số $1 - x^2$ bằng 0, và ở đó đẳng thức xảy ra.
:::

::: solution exr:opol-bochner
*Các hệ số.* Trường hợp $n = 0$ cho $C = \nu_0$. Vậy $C$ là hằng số, và ta có thể trừ hằng số này đi, nên ta coi $C = 0$. Trường hợp $n = 1$ cho $B = \nu_1 p_1/\kappa_1$, một đa thức bậc không vượt quá 1. Trường hợp $n = 2$ cho $A p_2'' = \nu_2 p_2 - B p_2'$, nên $A$ là một đa thức bậc không vượt quá 2. Ta viết $A = A_2 x^2 + A_1 x + A_0$ và $B = B_1 x + B_0$. Các hệ số của $x^n$ trong $D p_n = \nu_n p_n$ cho $\nu_n = n \big( (n-1) A_2 + B_1 \big)$.

*Hai đồng nhất thức.* Các $p_n$ là một cơ sở trực chuẩn của không gian các đa thức, và $D$ nhân chúng với các số thực. Vậy $\int (Dp) \, q \, d\mu = \int p \, (Dq) \, d\mu$ với mọi đa thức thực $p$ và $q$. Với $q = 1$, ta được $\int Dp \, d\mu = 0$. Mỗi đa thức $f$ là một đạo hàm $p'$, nên
$$ \int (A f' + B f) \, d\mu = 0 \qquad \text{với mọi đa thức } f . $$
Ta gọi đồng nhất thức này là (1). Tiếp theo, $D(pq) = p \, Dq + q \, Dp + 2A p'q'$. Ta lấy tích phân. Vế trái cho 0 và hai số hạng đầu tiên bằng nhau, nên $\int p \, Dq \, d\mu = -\int A p' q' \, d\mu$. Ta gọi đồng nhất thức này là (2).

*Các mômen được xác định.* Ta chỉ ra rằng $\nu_n \ne 0$ với $n \ge 1$. Giả sử $\nu_n = 0$, và đặt $g = p_n' \ne 0$. Khi đó $D p_n = 0$, và (2) với $q = p_n$ cho $\int A \, p' g \, d\mu = 0$ với mọi $p$. Ta chọn $p$ sao cho $p' = A g$. Vậy $\int A^2 g^2 \, d\mu = 0$, suy ra $A g = 0$, và điều này sai. Bây giờ (1) với $f = x^{n-1}$, $n \ge 1$, trở thành
$$ \frac{\nu_n}{n} \, s_n + \big( (n-1) A_1 + B_0 \big) \, s_{n-1} + (n - 1) \, A_0 \, s_{n-2} = 0 . $$
Ta gọi đồng nhất thức này là (3). Vậy $A$, $B$ và $s_0$ xác định mọi mômen, và do đó xác định mọi $p_n$. Ta lấy $s_0 = 1$. Theo @prop:opol-classical-ode và chứng minh của mệnh đề đó, một họ cổ điển thỏa mãn (1) với $A$ và $B$ của chính họ này. Vậy chỉ cần chỉ ra rằng một phép đổi biến affine đối với $x$ và một thừa số hằng đưa $A$ và $B$ về dạng của một họ cổ điển.

*Trường hợp 1: $A$ là hằng số.* Ta chia $D$ cho $A$, nên $A = 1$. Khi đó $B_1 = \nu_1 \ne 0$. Với $f = B$, (1) nói rằng $B_1 + \int B^2 \, d\mu = 0$, nên $B_1 < 0$. Ta đưa không điểm của $B$ về 0 và đổi thang, và được $B = -2x$. Đây là họ Hermite.

*Trường hợp 2: $A$ có bậc 1.* Ta đưa không điểm của $A$ về 0. Với $x = ct$ và một thừa số, toán tử trở thành $t \, \partial_t^2 + (B_1 c \, t + a) \, \partial_t$ với một số thực $a$. Ở đây $B_1 = \nu_1 \ne 0$, và ta chọn $c = -\frac{1}{B_1}$. Vậy $A = x$ và $B = a - x$. Khi đó (3) cho $s_1 = a$ và $s_2 = a(a + 1)$. Giá có nhiều hơn một điểm, nên $0 < \int (x - s_1)^2 \, d\mu = s_2 - s_1^2 = a$. Đây là họ Laguerre với $\alpha = a - 1 > -1$.

*Trường hợp 3: $A$ có hai không điểm thực phân biệt.* Ta đưa chúng về $\pm 1$ và chọn thừa số sao cho $A = 1 - x^2$. Ta viết $B = b(1 - x) - a(1 + x)$ với $a$ và $b$ thực, và đặt $s = a + b$. Khi đó $\nu_n = -n(n - 1 + s)$, nên $s + i \ne 0$ với mọi số nguyên $i \ge 0$. Đặt $M_{j,k} = \int (1 - x)^j (1 + x)^k \, d\mu$. Đối với $f = (1 - x)^j (1 + x)^k$, đồng nhất thức (1) nói rằng $(b + k) \, M_{j+1,k} = (a + j) \, M_{j,k+1}$. Ngoài ra, $M_{j+1,k} + M_{j,k+1} = 2 M_{j,k}$. Từ hai đẳng thức này,
$$ M_{j+1,k} = \frac{2(a + j)}{s + j + k} \, M_{j,k} , \qquad M_{j,k+1} = \frac{2(b + k)}{s + j + k} \, M_{j,k} . $$
Khi $j \to \infty$, $M_{2j+2,0}/M_{2j,0} \to 4$. Giả sử $\mu(\{ |1 - x| \ge \varrho \}) = m > 0$ với một $\varrho > 2$ nào đó. Khi đó $M_{2j,0} \ge m \, \varrho^{2j}$ với mọi $j$, và đây là một mâu thuẫn vì $\varrho^2 > 4$. Vậy giá chứa trong $[-1, 3]$. Tương tự, $M_{0,2k}$ cho thấy giá chứa trong $[-3, 1]$. Vậy giá chứa trong $[-1, 1]$, và mọi $M_{j,k}$ đều dương. Khi đó $\frac{a}{s + k} > 0$ với mọi $k$, và với $k$ lớn, điều này nói rằng $a > 0$. Tương tự, $b > 0$. Đây là họ Jacobi với $\alpha = a - 1$ và $\beta = b - 1$.

*Trường hợp 4: $A$ có một không điểm kép.* Ta có thể lấy $A = x^2$. Khi đó (3) nói rằng $(n - 1 + B_1) \, s_n = -B_0 \, s_{n-1}$. Vậy $s_{2n+2}/s_{2n} \to 0$. Giả sử $\mu(\{ |x| \ge \varrho \}) = m > 0$ với một $\varrho > 0$ nào đó. Khi đó $s_{2n} \ge m \varrho^{2n}$, và đây là một mâu thuẫn. Vậy giá là $\{0\}$, nhưng theo giả thiết, giá là một tập vô hạn. Trường hợp này không xảy ra.

*Trường hợp 5: $A$ không có không điểm thực.* Ta có thể lấy $A = x^2 + 1$. Với $n = 2m$, (3) nói rằng
$$ (2m - 1 + B_1) \, s_{2m} + (2m - 1) \, s_{2m-2} = -B_0 \, s_{2m-1} . $$
Từ $2|x|^{2m-1} \le x^{2m-2} + x^{2m}$ suy ra vế phải không vượt quá $\frac{|B_0|}{2} (s_{2m-2} + s_{2m})$. Với $m$ lớn, cả hai thừa số ở vế trái đều lớn hơn $\frac{|B_0|}{2}$, và $s_{2m-2}, s_{2m} > 0$. Đây là một mâu thuẫn, nên trường hợp này không xảy ra.
:::

::: solution exr:opol-zeros-decrease
Đặt $w_\alpha(x) = (1 - x)^\alpha (1 + x)^\beta$, và gọi $\pi(x, \alpha)$ là $P_n^{(\alpha,\beta)}$ chia cho hệ số đầu của đa thức này. Theo @eq:opol-hypergeometric và @eq:opol-jacobi-leading, các hệ số của $\pi$ là những hàm khả vi liên tục của $\alpha$. Các không điểm đều đơn, nên theo định lý hàm ẩn (@thm:implicit-function), các không điểm $x_k(\alpha)$ khả vi liên tục, và
$$ \partial_x \pi(x_k, \alpha) \, x_k'(\alpha) + \partial_\alpha \pi(x_k, \alpha) = 0 . $$

Cố định $\alpha_0$ và $k$. Đặt $P(x) = \pi(x, \alpha_0)$, $x_j = x_j(\alpha_0)$ và $q(x) = \frac{P(x)}{x - x_k}$. Bậc của $q$ là $n - 1$, nên $\int_{-1}^1 \pi(x, \alpha) \, q(x) \, w_\alpha(x) \, dx = 0$ với mọi $\alpha > -1$. Ta lấy đạo hàm tại $\alpha_0$. Với $\alpha$ thuộc $[\alpha_1, \alpha_2] \subset (-1, \infty)$, đạo hàm của hàm dưới dấu tích phân có giá trị tuyệt đối không vượt quá một hằng số nhân với $(1 - x)^{\alpha_1} \big( 1 + |\ln(1 - x)| \big) (1 + x)^\beta$, và hàm này khả tích. Vậy ta có thể lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative):
$$ \int_{-1}^1 \partial_\alpha \pi(x, \alpha_0) \, q(x) \, w_{\alpha_0}(x) \, dx + \int_{-1}^1 P(x) \, q(x) \, \ln(1 - x) \, w_{\alpha_0}(x) \, dx = 0 . $$

*Tích phân thứ nhất.* Hệ số đầu của $\pi$ bằng 1, nên $\partial_\alpha \pi$ có bậc không vượt quá $n - 1$. Tích của hàm này và $q$ có bậc không vượt quá $2n - 2$, và quy tắc Gauss đối với $w_{\alpha_0}$ là chính xác. Ta có $q(x_j) = 0$ với $j \ne k$ và $q(x_k) = P'(x_k)$. Vậy với trọng số $\omega_k > 0$, tích phân này là
$$ \omega_k \, \partial_\alpha \pi(x_k, \alpha_0) \, P'(x_k) = -\omega_k \, P'(x_k)^2 \, x_k'(\alpha_0) . $$

*Tích phân thứ hai.* Vì $\int P \, q \, w_{\alpha_0} \, dx = 0$, ta có thể trừ hằng số $\ln(1 - x_k)$ khỏi lôgarit. Vậy
$$ \omega_k \, P'(x_k)^2 \, x_k'(\alpha_0) = \int_{-1}^1 P(x)^2 \, \frac{\ln(1 - x) - \ln(1 - x_k)}{x - x_k} \, w_{\alpha_0}(x) \, dx . $$
Hàm $\ln(1 - x)$ giảm nghiêm ngặt, nên thương này âm với mọi $x \ne x_k$. Vậy $x_k'(\alpha_0) < 0$.
:::

::: solution exr:opol-carleman
Cho $\mu$ và $\nu$ là hai độ đo như trong @thm:opol-favard, với cùng các $p_n$. Cả hai có khối lượng toàn phần bằng 1.

*Các hệ số của $\frac{1}{x - z}$.* Cho $z \notin \mathbb{R}$. Hàm $\frac{1}{x - z}$ bị chặn trên $\mathbb{R}$ bởi $\frac{1}{|\operatorname{Im} z|}$. Đặt $c_j(\mu) = \int \frac{p_j(x)}{x - z} \, d\mu(x)$. Đối với tổng riêng $S = \sum_{j \le n} c_j(\mu) \, p_j$, ta có $0 \le \int \big| \frac{1}{x - z} - S \big|^2 \, d\mu = \int \frac{d\mu}{|x - z|^2} - \sum_{j \le n} |c_j(\mu)|^2$. Vậy
$$ \sum_{j=0}^\infty |c_j(\mu)|^2 \le \frac{1}{|\operatorname{Im} z|^2} . $$
Mặt khác,
$$ c_j(\mu) = \int \frac{p_j(x) - p_j(z)}{x - z} \, d\mu(x) + p_j(z) \, m_\mu(z) . $$
Hàm dưới dấu tích phân đầu tiên là một đa thức của $x$, nên $\mu$ và $\nu$ cho cùng một tích phân. Vậy $c_j(\mu) - c_j(\nu) = p_j(z) \, \big( m_\mu(z) - m_\nu(z) \big)$.

*Trường hợp $m_\mu(z) \ne m_\nu(z)$.* Khi đó $\sum |p_j(z)|^2 < \infty$, vì hiệu của hai dãy bình phương khả tổng là một dãy bình phương khả tổng. Các $p_j$ có hệ số thực, nên $p_j(\overline z) = \overline{p_j(z)}$. Công thức @eq:opol-cd với $x = z$ và $y = \overline z$ cho
$$ \sum_{j=0}^n |p_j(z)|^2 = a_{n+1} \, \frac{\operatorname{Im} \big( p_{n+1}(z) \, \overline{p_n(z)} \big)}{\operatorname{Im} z} . $$
Vế trái ít nhất bằng $p_0^2 = 1$. Vậy
$$ \frac{|\operatorname{Im} z|}{a_{n+1}} \le |p_{n+1}(z)| \, |p_n(z)| \le \tfrac12 \big( |p_{n+1}(z)|^2 + |p_n(z)|^2 \big) . $$
Tổng theo $n$ của vế phải hữu hạn, nhưng $\sum \frac{1}{a_{n+1}} = \infty$. Đây là một mâu thuẫn. Vậy $m_\mu = m_\nu$ trên $\mathbb{C} \setminus \mathbb{R}$.

*Trở lại độ đo.* Với $y > 0$, ta có $\operatorname{Im} m_\mu(x + iy) = \int \frac{y}{(t - x)^2 + y^2} \, d\mu(t)$. Cho $c < d$. Theo @thm:fub-tonelli,
$$ \frac1\pi \int_c^d \operatorname{Im} m_\mu(x + iy) \, dx = \int \frac1\pi \Big( \arctan \frac{d - t}{y} - \arctan \frac{c - t}{y} \Big) \, d\mu(t) . $$
Khi $y \to 0+$, hàm dưới dấu tích phân tiến tới 1 nếu $c < t < d$, đến $\frac12$ nếu $t = c$ hoặc $t = d$, và đến 0 với các $t$ còn lại. Hàm này nằm giữa 0 và 1. Theo @thm:mct-dominated, tích phân tiến tới $\mu((c, d)) + \frac12 \mu(\{c\}) + \frac12 \mu(\{d\})$. Vậy với mọi $c$ và $d$ không phải là khối lượng điểm của $\mu$ hoặc $\nu$, ta được $\mu((c, d]) = \nu((c, d])$. Tập các điểm bị loại là không quá đếm được. Với $c < d$ tùy ý, ta chọn các điểm được phép $c_i$ và $d_i$ lần lượt giảm dần tới $c$ và tới $d$. Vậy $\mu((c, d]) = \nu((c, d])$ với mọi $c < d$, và $\mu = \nu$ theo @thm:omeas-stieltjes.

Đối với hàm trọng Laguerre, $a_n = \sqrt{n(n + \alpha)}$, và đối với hàm trọng Hermite, $a_n = \sqrt{n/2}$, nên các mômen xác định các hàm trọng này trong số mọi độ đo.
:::

::: solution exr:opol-freud
1. Đặt $w(x) = e^{-x^4}$. Ta lấy tích phân của đạo hàm của $p_n \, p_{n-1} \, w$ trên $\mathbb{R}$. Kết quả bằng 0, nên
$$ \int p_n' \, p_{n-1} \, w \, dx + \int p_n \, p_{n-1}' \, w \, dx = 4 \int x^3 \, p_n \, p_{n-1} \, w \, dx . $$
Tích phân thứ hai bằng 0. Trong tích phân thứ nhất, $p_n'$ có hệ số đầu $n \, \kappa_n$, nên giá trị của tích phân này là $n \frac{\kappa_n}{\kappa_{n-1}} = \frac{n}{a_n}$. Đối với vế phải, ta dùng hệ thức truy hồi ba lần. Mọi $b_n$ đều bằng 0 (@exr:opol-symmetric). Để đi từ chỉ số $n - 1$ đến $n$ trong ba bước, ta đi xuống một lần và đi lên hai lần. Ba thứ tự khác nhau cho $a_{n-1}^2 a_n$, $a_n^3$ và $a_n a_{n+1}^2$. Vậy $\frac{n}{a_n} = 4 a_n (a_{n-1}^2 + a_n^2 + a_{n+1}^2)$.
2. Với $t = x^4$, ta được $s_0 = \frac12 \Gamma(\frac14)$ và $s_2 = \frac12 \Gamma(\frac34)$. Vậy $a_1^2 = \frac{s_2}{s_0} = \frac{\Gamma(3/4)}{\Gamma(1/4)} = 0.337989120$. Công thức cho $a_2^2 = 0.401679660$, $a_3^2 = 0.505104232$ và $a_4^2 = 0.578058150$. Từ @eq:opol-monic, ta có
$$ \pi_5(x) = x \big( x^4 - S x^2 + T \big) , \quad S = a_1^2 + a_2^2 + a_3^2 + a_4^2 , \quad T = a_1^2 a_3^2 + a_1^2 a_4^2 + a_2^2 a_4^2 . $$
Ở đây $S = 1.822831162$ và $T = 0.598291302$. Các nút là 0 và $\pm\sqrt{(S \pm \sqrt{S^2 - 4T})/2}$. Các trọng số là $1/K_5(x_k, x_k)$:

   | $x_k$ | $w_k$ |
   |---|---|
   | $0$ | $0.703541564$ |
   | $\pm 0.655248175$ | $0.483870590$ |
   | $\pm 1.180457958$ | $0.070761105$ |

   Tổng của các trọng số là $1.812804954 = \frac12 \Gamma(\frac14)$. Hàm `Gauss` của @sec:opol-asymptotics cho cùng các số này.

3. Các giá trị đầu tiên là tốt. Nhưng giá trị tính được của $a_{25}^2$ là $1.4451$ thay vì $1.4435$, và giá trị tính được của $a_{30}^2$ xấp xỉ $0.51$ thay vì $1.581$. Giá trị tiếp theo là $12.2$. Trong mỗi bước, công thức nhân một sai số nhỏ với một thừa số vào khoảng từ $3$ đến $4$. Dãy đúng tăng chậm như $\sqrt{n/12}$. Khi $n$ lớn, người ta giải đồng thời các phương trình của $a_1^2, \dots, a_N^2$, với $\sqrt{(N+1)/12}$ thay cho ẩn $a_{N+1}^2$.
:::

::: solution exr:opol-lean
Chứng minh là một phép quy nạp với hai bước. Tích $(x - b_{n+1}) \, p_{n+1}$ có hệ số đầu bằng 1 và bậc $n + 2$. Số hạng kia có bậc không vượt quá $n$, nên không làm thay đổi hai điều đó.

```lean
import Mathlib.Algebra.Polynomial.Monic
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Basic.Real.Basic

open Polynomial

theorem monic_of_recurrence (p : ℕ → ℝ[X]) (b c : ℕ → ℝ)
    (h0 : p 0 = 1) (h1 : p 1 = X - C (b 0))
    (h : ∀ n, p (n + 2) = (X - C (b (n + 1))) * p (n + 1) - C (c (n + 1)) * p n)
    (n : ℕ) : (p n).Monic ∧ (p n).natDegree = n := by
  induction n using Nat.twoStepInduction with
  | zero => simp [h0]
  | one => exact h1 ▸ ⟨monic_X_sub_C _, natDegree_X_sub_C _⟩
  | more n ih ih' =>
    have hm : ((X - C (b (n + 1))) * p (n + 1)).Monic :=
      (monic_X_sub_C _).mul ih'.1
    have hd : ((X - C (b (n + 1))) * p (n + 1)).natDegree = n + 2 := by
      rw [(monic_X_sub_C _).natDegree_mul ih'.1, natDegree_X_sub_C, ih'.2]
      omega
    have hl : (C (c (n + 1)) * p n).natDegree
        < ((X - C (b (n + 1))) * p (n + 1)).natDegree := by
      have := natDegree_C_mul_le (c (n + 1)) (p n)
      omega
    rw [h n]
    exact ⟨hm.sub_of_left (degree_lt_degree hl),
      (natDegree_sub_eq_left_of_natDegree_lt hl).trans hd⟩
```
:::
