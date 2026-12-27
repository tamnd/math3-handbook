---
title: "Bài toán không thuần nhất"
source: content/N24-integral-equations/08-riemann-hilbert/04-rhpr-nonhomogeneous.md
source_hash: "12f21f4c"
translator: agent
reviewed_by: ""
---

Bây giờ vế phải $g$ khác 0. Ta chia phương trình $\Phi^+ = G\Phi^- + g$ cho $X^+ = GX^-$:
$$ \frac{\Phi^+}{X^+} - \frac{\Phi^-}{X^-} = \frac{g}{X^+} . $$ {#eq:rhpr-divide}
Đây là bài toán bước nhảy của Chương 6 cho hàm $\frac{\Phi}{X}$. Một nghiệm là tích phân Cauchy của $\frac{g}{X^+}$. Nếu $X$ tăng ở vô cực, thì tích với $X$ có thể quá lớn ở đó. Đây là nguồn gốc của các điều kiện đối với $g$.

Cho $0 \in D$, $0 < \alpha < 1$, cho $G \in C^\alpha(\Gamma)$ không có không điểm, và cho $g \in C^\alpha(\Gamma)$. Gọi $X$ là nghiệm chính tắc. Hàm $\frac{1}{X^+}$ thuộc $C^\alpha(\Gamma)$, nên
$$ \Psi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{g(\tau)}{X^+(\tau)} \, \frac{d\tau}{\tau - z} , \qquad \mu_m = \int_\Gamma \frac{g(\tau) \, \tau^m}{X^+(\tau)} \, d\tau \quad (m \ge 0) $$ {#eq:rhpr-moments}
là một tích phân Cauchy với mật độ Hölder và các *mômen* của mật độ này. Các mômen xuất hiện trong chuỗi của $\Psi$ tại $\infty$. Nếu $|z| > \max_{\tau \in \Gamma} |\tau|$, thì $\frac{1}{\tau - z} = -\sum_{m \ge 0} \frac{\tau^m}{z^{m+1}}$, và chuỗi này hội tụ đều theo $\tau$. Vậy
$$ \Psi(z) = -\frac{1}{2\pi i} \sum_{m=0}^\infty \frac{\mu_m}{z^{m+1}} . $$ {#eq:rhpr-moment-series}

::: theorem thm:rhpr-nonhomogeneous (Bài toán không thuần nhất) {lean="none: dựa trên thm:rhpr-canonical và các công thức bước nhảy, mà thư viện không có"}
Cho $G$, $g$, $X$ và $\Psi$ như trên, và đặt $\kappa = \operatorname{wind} G$.

1. Các nghiệm của $\Phi^+ = G\Phi^- + g$ là các hàm
$$ \Phi = X \, (\Psi + P) \qquad \text{với đa thức } P . $$ {#eq:rhpr-general}
Các giới hạn $\Phi^+$ và $\Phi^-$ của chúng thuộc $C^\alpha(\Gamma)$.
2. Cho $\kappa \ge -1$. Với mỗi $g$, có một nghiệm bị chặn ở vô cực. Mọi nghiệm như vậy được cho bởi @eq:rhpr-general với $\deg P \le \kappa$, trong đó $\deg P \le -1$ có nghĩa là $P = 0$. Vậy có $\kappa + 1$ hằng số tự do, và với $\kappa = -1$ thì có đúng một nghiệm.
3. Cho $\kappa \le -2$. Có một nghiệm bị chặn ở vô cực khi và chỉ khi $\mu_m = 0$ với $m = 0, 1, \ldots, -\kappa - 2$. Đây là $-\kappa - 1$ điều kiện. Khi đó $\Phi = X\Psi$ là nghiệm duy nhất như vậy.
4. Đối với các nghiệm có $\Phi(\infty) = 0$, số $\kappa$ thay chỗ cho $\kappa + 1$. Nếu $\kappa \ge 0$, thì có một nghiệm với mỗi $g$, và $\deg P \le \kappa - 1$. Nếu $\kappa \le -1$, thì có một nghiệm khi và chỉ khi $\mu_m = 0$ với $m = 0, \ldots, -\kappa - 1$. Đây là $-\kappa$ điều kiện, và $\Phi = X\Psi$ là nghiệm duy nhất.
5. Các điều kiện này độc lập: với các số $\nu_0, \ldots, \nu_r$ cho trước, có một hàm $g \in C^\alpha(\Gamma)$ sao cho $\mu_m = \nu_m$ với $m = 0, \ldots, r$.
:::

Kế hoạch chứng minh gồm bốn bước:

1. Ta kiểm tra rằng $X\Psi$ là một nghiệm của bài toán.
2. Hiệu của hai nghiệm là một nghiệm của bài toán thuần nhất, nên @thm:rhpr-homogeneous cho mọi nghiệm có bậc hữu hạn.
3. Ta so sánh các lũy thừa của $z$ trong $\Psi + P$ với độ tăng của $X$ ở vô cực. Phép so sánh này quyết định nghiệm nào bị chặn.
4. Để chứng minh tính độc lập, ta chọn $g$ là $X^+$ nhân với các lũy thừa âm của $\tau$.

::: proof
*Bước 1.* Mật độ $\frac{g}{X^+}$ thuộc $C^\alpha(\Gamma)$. Vậy theo @thm:plem-sokhotski-plemelj, $\Psi^+ - \Psi^- = \frac{g}{X^+}$, và
$$ (X\Psi)^+ = X^+ \Psi^- + g = G X^- \Psi^- + g = G \, (X\Psi)^- + g . $$
Theo @thm:plem-privalov, các giới hạn của $\Psi$ thuộc $C^\alpha(\Gamma)$, và các giới hạn của $X\Psi$ cũng vậy. Vì $\Psi$ tiến tới 0 ở vô cực, $X\Psi$ có bậc hữu hạn ở đó.

*Bước 2.* Nếu $\Phi$ là một nghiệm, thì $\Phi - X\Psi$ là một nghiệm của bài toán thuần nhất. Theo @thm:rhpr-homogeneous, hàm này là $XP$. Ngược lại, mỗi hàm $X\Psi + XP$ là một nghiệm. Đây là phần 1.

*Bước 3.* Vì $z^\kappa X(z) \to 1$, hàm $\Phi = X(\Psi + P)$ bị chặn ở vô cực khi và chỉ khi $z^{-\kappa} (\Psi(z) + P(z))$ bị chặn ở đó. Khai triển của $\Psi + P$ tại $\infty$ có các lũy thừa dương và hằng số lấy từ $P$, và các lũy thừa âm lấy từ @eq:rhpr-moment-series. Tích với $z^{-\kappa}$ bị chặn khi và chỉ khi $\Psi + P$ không có lũy thừa $z^j$ nào với $j > \kappa$.

- Với $\kappa \ge -1$, điều này có nghĩa là $\deg P \le \kappa$, và với $\kappa = -1$ là $P = 0$. Không có điều kiện nào đối với $\Psi$.
- Với $\kappa \le -2$, điều này có nghĩa là $P = 0$ và các lũy thừa $z^{-1}, z^{-2}, \ldots, z^{\kappa + 1}$ không xuất hiện trong $\Psi$. Lũy thừa $z^{-m-1}$ có hệ số $-\frac{\mu_m}{2\pi i}$, nên $\mu_m = 0$ với $0 \le m \le -\kappa - 2$.

Điều này chứng minh các phần 2 và 3. Để có $\Phi(\infty) = 0$, tích với $z^{-\kappa}$ phải tiến tới 0, nên lũy thừa $z^\kappa$ cũng không được phép có mặt. Với $\kappa \ge 0$, điều này có nghĩa là $\deg P \le \kappa - 1$. Với $\kappa \le -1$, ta được $P = 0$ và thêm điều kiện ứng với $m = -\kappa - 1$. Đây là phần 4.

*Bước 4.* Đặt $g(\tau) = \frac{X^+(\tau)}{2\pi i} \sum_{j=0}^r \nu_j \tau^{-j-1}$. Hàm này thuộc $C^\alpha(\Gamma)$. Vì $0 \in D$, tích phân $\int_\Gamma \tau^{m - j - 1} \, d\tau$ bằng $2\pi i$ với $j = m$ và bằng 0 với các $j$ còn lại. Vậy $\mu_m = \nu_m$.
:::

Bảng sau tập hợp các số đếm. Với mỗi lớp nghiệm, số hằng số tự do trừ đi số điều kiện được cho bởi cùng một biểu thức ở mọi hàng, là $\kappa + 1$ hoặc $\kappa$ (@fig:rhpr-count).

| | $\Phi$ bị chặn ở vô cực: số hằng số | số điều kiện đối với $g$ | $\Phi(\infty) = 0$: số hằng số | số điều kiện đối với $g$ |
| --- | --- | --- | --- | --- |
| $\kappa \ge 0$ | $\kappa + 1$ | 0 | $\kappa$ | 0 |
| $\kappa = -1$ | 0 | 0 | 0 | 1 |
| $\kappa \le -2$ | 0 | $-\kappa - 1$ | 0 | $-\kappa$ |

::: figure fig:rhpr-count {fig=n24-rhpr-count width=0.95}
Số hằng số tự do (hướng lên) và số điều kiện đối với $g$ (hướng xuống) với các chỉ số từ $-4$ đến 4. Bên trái: các nghiệm bị chặn ở vô cực. Với $\kappa = -1$, có đúng một nghiệm và không có điều kiện nào. Bên phải: các nghiệm có $\Phi(\infty) = 0$. Ở đây điều đó xảy ra với $\kappa = 0$.
:::

::: example ex:rhpr-nonhomogeneous (Hai vế phải)
Cho $\Gamma$ là đường tròn đơn vị.

*Một bài toán có nghiệm chứa hằng số tự do.* Cho $G(t) = \frac{2t - 1}{t + 3}$ và $g(t) = \frac1t$. Theo @eq:rhpr-rational, $X^+(t) = \frac{2}{t + 3}$, nên $\frac{g}{X^+} = \frac{t + 3}{2t} = \frac12 + \frac{3}{2t}$. Hằng số ứng với phía trong, và $\frac{3}{2t}$ ứng với phía ngoài. Vậy $\Psi = \frac12$ ở phía trong và $\Psi(z) = -\frac{3}{2z}$ ở phía ngoài. Các nghiệm bị chặn ở vô cực là
$$ \Phi(z) = \frac{1 + 2c_0 + 2c_1 z}{z + 3} \quad \text{ở phía trong} , \qquad \Phi(z) = \frac{1}{z - \frac12} \Big( c_0 + c_1 z - \frac{3}{2z} \Big) \quad \text{ở phía ngoài} . $$
Để kiểm tra, ta lấy $c_0 = c_1 = 0$. Khi đó $G\Phi^- + g = -\frac{2t - 1}{t + 3} \cdot \frac{3}{t (2t - 1)} + \frac1t = \frac{1}{t + 3} = \Phi^+$.

*Một bài toán có điều kiện.* Cho $G(t) = t^{-3}$. Khi đó $\kappa = -3$, $X = 1$ ở phía trong và $X = z^3$ ở phía ngoài. Có một nghiệm bị chặn ở vô cực khi và chỉ khi $\int_\Gamma g \, d\tau = 0$ và $\int_\Gamma g \, \tau \, d\tau = 0$. Đây là hai điều kiện $g_{-1} = g_{-2} = 0$ đối với các hệ số Fourier. Nếu hai điều kiện này đúng, thì $\Phi(z) = \sum_{n \ge 0} g_n z^n$ ở phía trong và $\Phi(z) = -\sum_{n \le -3} g_n z^{n + 3}$ ở phía ngoài.
:::

Trên đường tròn, các mômen là các hệ số Fourier: nếu $\frac{g}{X^+} = \sum_k d_k t^k$, thì $\mu_m = 2\pi i \, d_{-m-1}$. Hàm `Moments` của gói `examples/N24/rhp` tính các mômen này, nên một chương trình có thể kiểm tra xem một bài toán có giải được hay không. Với số dấu phẩy động, các mômen hầu như không bao giờ bằng 0 một cách chính xác. Vậy chương trình so sánh chúng với một cận nhỏ. Nếu các mômen nhỏ hơn cận này, thì chương trình tính $X(\Psi + P)$. Hàm này là một nghiệm của bài toán với một vế phải gần $g$.

::: pitfall pit:rhpr-plus-one (Hơn kém một hằng số)
Với $\kappa = -1$, luôn có một nghiệm bị chặn ở vô cực, nhưng một nghiệm có $\Phi(\infty) = 0$ thì cần một điều kiện. Nếu hai cuốn sách cho các số đếm $\kappa + 1$ và $\kappa$, thì chúng dùng hai lớp nghiệm khác nhau. Các phương trình kỳ dị ở mục sau cần $\Phi(\infty) = 0$.
:::

::: check chk:rhpr-nonhomogeneous
1. Cho $\kappa = -4$. Hàm $g$ phải thỏa mãn bao nhiêu điều kiện để có một nghiệm bị chặn, và bao nhiêu điều kiện để có một nghiệm với $\Phi(\infty) = 0$?
2. Trên đường tròn đơn vị, cho $G(t) = \frac1t$ và $g(t) = t + \frac1t$. Tìm nghiệm bị chặn ở vô cực. Nghiệm này có thỏa mãn $\Phi(\infty) = 0$ không?
3. Cho $\kappa \ge 0$ và $z_0 \in D$. Có nghiệm nào của $\Phi^+ = G\Phi^- + g$ bị chặn ở vô cực và có $\Phi(z_0) = 0$ không?
:::
