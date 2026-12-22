---
title: "Các nhân thuần nhất"
source: content/N13-harmonic-analysis/04-singular-integrals/05-hcz-homogeneous.md
source_hash: "9d6e2fde"
translator: agent
reviewed_by: ""
---

Cho $\Omega$ là một hàm trên mặt cầu $S^{n-1}$, và cho $K(x) = \Omega(x / |x|) \, |x|^{-n}$. Khi đó $K(rx) = r^{-n} K(x)$ với $r > 0$. Theo tọa độ cực
$$ \int_{r < |x| < R} K(x) \, dx = \log \frac Rr \int_{S^{n-1}} \Omega \, d\sigma . $$
Vậy @eq:hcz-cancel chỉ đúng nếu $\Omega$ có trung bình $0$, và khi đó tích phân bằng $0$ với mọi $r$ và $R$. Nếu hơn nữa $\Omega$ khả vi liên tục, thì $\nabla K(rx) = r^{-n-1} \nabla K(x)$. Vậy $|\nabla K(x)| \le A |x|^{-n-1}$, và @thm:hcz-main áp dụng được với giới hạn $L = 0$. Với các nhân này ta tính được nhân tử của $T$. Như trong Chương 3, ta gọi nó là ký hiệu của $T$.

::: proposition prop:hcz-symbol (Ký hiệu của một nhân thuần nhất) {lean="none: new; Mathlib has multipliers of tempered distributions, but no symbol of a singular kernel"}
Cho $\Omega$ là một hàm Borel bị chặn trên $S^{n-1}$ với $\int \Omega \, d\sigma = 0$. Với $\xi \ne 0$ và $\omega = \xi / |\xi|$ cho
$$ m(\xi) = \int_{S^{n-1}} \Omega(\theta) \Big( \log \frac{1}{|\omega \cdot \theta|} - \frac{i \pi}{2} \operatorname{sgn}(\omega \cdot \theta) \Big) d\sigma(\theta) . $$ {#eq:hcz-symbol}
Các tích phân $\int_{\varepsilon < |x| < R} K(x) e^{-2\pi i x \cdot \xi} dx$ có giá trị tuyệt đối không quá $C_n \sup |\Omega|$, và chúng tiến tới $m(\xi)$ khi $\varepsilon \to 0$ và $R \to \infty$. Với $f \in L^2(\mathbb{R}^n)$ các tích phân bị cắt $T_{\varepsilon,R} f$ và $T_\varepsilon f$ hội tụ trong $L^2$ tới toán tử có nhân tử $m$.
:::

::: proof
Cho $s = \omega \cdot \theta$, $a = 2\pi \varepsilon |\xi|$ và $b = 2\pi R |\xi|$. Trong tọa độ cực với $t = 2\pi r |\xi|$ tích phân là
$$ \int_{S^{n-1}} \Omega(\theta) \int_a^b e^{-its} \, \frac{dt}{t} \, d\sigma(\theta) = \int_{S^{n-1}} \Omega(\theta) \int_a^b \big( e^{-its} - \cos t \big) \, \frac{dt}{t} \, d\sigma(\theta) , $$
vì $\Omega$ có trung bình $0$. Tập mà ở đó $s = 0$ có độ đo $0$ trên mặt cầu. Cho $s \ne 0$. Phần thực của tích phân bên trong là
$$ \int_{a|s|}^{b|s|} \frac{\cos u}{u} \, du - \int_a^b \frac{\cos u}{u} \, du = \int_{a|s|}^a \frac{\cos u}{u} \, du - \int_{b|s|}^b \frac{\cos u}{u} \, du . $$
Cả hai tích phân ở vế phải không quá $\log \frac{1}{|s|}$. Khi $a \to 0$ tích phân thứ nhất tiến tới $\log \frac{1}{|s|}$, vì $\cos u \to 1$. Khi $b \to \infty$ tích phân thứ hai tiến tới $0$ theo tích phân từng phần. Phần ảo là $-\operatorname{sgn}(s) \int_{a|s|}^{b|s|} \frac{\sin u}{u} \, du$. Theo @prop:res-dirichlet-integral nó bị chặn bởi một hằng số $C$ và tiến tới $-\frac\pi2 \operatorname{sgn}(s)$.

Vậy tích phân bên trong không quá $2 \log \frac{1}{|s|} + C$. Hàm này khả tích trên mặt cầu. Nhờ tính bất biến qua phép quay của $\sigma$ ta có thể lấy $\omega = e_1$, và
$$ \frac1n \int_{S^{n-1}} \log \frac{1}{|\theta_1|} \, d\sigma(\theta) \le \int_{|x| < 1} \log \frac{1}{|x_1|} \, dx \le 2^{n-1} \int_{-1}^1 \log \frac{1}{|t|} \, dt = 2^n , $$
ở đó bước đầu dùng $\log \frac{1}{r |\theta_1|} \ge \log \frac{1}{|\theta_1|}$ với $r < 1$. Hội tụ bị trội cho cận và giới hạn. Theo định lý Plancherel và hội tụ bị trội, $T_{\varepsilon,R} f$ hội tụ trong $L^2$. Vì $T_{\varepsilon,R} f \to T_\varepsilon f$ tại mỗi điểm khi $R \to \infty$, bổ đề Fatou cho cùng giới hạn đó với $T_\varepsilon f$.
:::

Ký hiệu không đổi trên các tia, $m(r\xi) = m(\xi)$. Một $\Omega$ chẵn chỉ thấy lôgarit, và một $\Omega$ lẻ chỉ thấy dấu.

::: example ex:hcz-symbol (Ký hiệu của $(x_1^2 - x_2^2) / |x|^4$)
Trong mặt phẳng cho $\theta = (\cos \varphi, \sin \varphi)$ và $\Omega(\theta) = \cos 2\varphi$, nên $K(x) = \frac{x_1^2 - x_2^2}{|x|^4}$. Cho $\omega = (\cos \psi, \sin \psi)$ và $t = \varphi - \psi$. Khi đó $\omega \cdot \theta = \cos t$ và $\cos 2\varphi = \cos 2t \cos 2\psi - \sin 2t \sin 2\psi$. Số hạng với $\sin 2t$ lẻ theo $t$, nên nó cho $0$. Tích phân từng phần cho
$$ m(\xi) = -\cos 2\psi \int_{-\pi}^\pi \cos 2t \, \log |\cos t| \, dt = -\cos 2\psi \int_{-\pi}^\pi \sin^2 t \, dt = -\pi \, \frac{\xi_1^2 - \xi_2^2}{|\xi|^2} . $$ {#eq:hcz-symbol-example}
Nếu một nhân được quay, ký hiệu của nó quay theo. Một phép quay $45$ độ đổi $x_1^2 - x_2^2$ thành $2 x_1 x_2$, nên $\frac{x_1 x_2}{|x|^4}$ có ký hiệu $-\pi \frac{\xi_1 \xi_2}{|\xi|^2}$. Điều này chứng minh rằng $T_{12}$ có nhân của @eq:hcz-mixed-kernel. Ta cũng có $\frac{\xi_1^2}{|\xi|^2} = \frac12 + \frac12 \cdot \frac{\xi_1^2 - \xi_2^2}{|\xi|^2}$, nên $T_{11}$ là $\frac12 I$ cộng với tích phân kỳ dị có nhân $-\frac{1}{2\pi} K$.
:::

## Các nhân lẻ

Với một $\Omega$ lẻ có một chứng minh của cận trên $L^p$ hoàn toàn không dùng độ trơn. Trong tọa độ cực, tích phân trên tia theo hướng $\theta$ và tích phân trên tia theo hướng $-\theta$ cùng nhau tạo thành một biến đổi Hilbert trên một đường thẳng. Trong @fig:hcz-rotations ta thấy các đường thẳng của một hướng lấp đầy mặt phẳng như thế nào.

::: figure fig:hcz-rotations {fig=n13-hcz-rotations width=0.95}
Trái: đường thẳng qua $x$ theo hướng $\theta$. Các điểm $x - t\theta$ với $|t| < \varepsilon$ bị cắt bỏ. Phải: với một $\theta$ cố định, mặt phẳng là hợp của các đường thẳng song song, mỗi đường ứng với một $x'$ trực giao với $\theta$. Trên mỗi đường thẳng $H_{\theta,\varepsilon}$ là biến đổi Hilbert bị cắt theo biến $s$ của $x = x' + s\theta$.
:::

::: theorem thm:hcz-rotations (Phương pháp quay) {lean="none: new; Mathlib has no singular integrals"}
Cho $\Omega \in L^1(S^{n-1})$ là lẻ, $\Omega(-\theta) = -\Omega(\theta)$, cho $K(x) = \Omega(x / |x|) |x|^{-n}$ và $1 < p < \infty$. Với $f \in L^p(\mathbb{R}^n)$ và $\varepsilon > 0$ tích phân $T_\varepsilon f(x)$ hội tụ tuyệt đối với hầu khắp $x$, và $T_\varepsilon f$ hội tụ trong $L^p$ khi $\varepsilon \to 0$. Giới hạn $Tf$ thỏa mãn
$$ \lVert Tf \rVert_p \le \frac\pi2 \, \lVert H \rVert_p \int_{S^{n-1}} |\Omega| \, d\sigma \ \lVert f \rVert_p , $$ {#eq:hcz-rotations}
ở đó $\lVert H \rVert_p$ là chuẩn của biến đổi Hilbert trên $L^p(\mathbb{R})$.
:::

::: proof
*Một hướng.* Với một vectơ đơn vị $\theta$ cho
$$ H_{\theta,\varepsilon} f(x) = \frac1\pi \int_{|t| > \varepsilon} f(x - t\theta) \, \frac{dt}{t} . $$
Viết $x = x' + s\theta$ với $x' \cdot \theta = 0$, và $f_{x'}(s) = f(x' + s\theta)$. Theo định lý Tonelli $f_{x'} \in L^p(\mathbb{R})$ với hầu khắp $x'$, và $H_{\theta,\varepsilon} f(x) = (H_\varepsilon f_{x'})(s)$. Ta lấy tích phân lũy thừa $p$ của @eq:hcz-hilbert theo $x'$. Điều này cho $\lVert H_{\theta,\varepsilon} f \rVert_p \le h_p \lVert f \rVert_p$. Nhờ hội tụ bị trội theo $x'$, với hàm trội $(2 h_p)^p \lVert f_{x'} \rVert_p^p$,
$$ \lVert H_{\theta,\varepsilon} f - H_{\theta,\varepsilon'} f \rVert_p \to 0 , \qquad \lim_{\varepsilon \to 0} \lVert H_{\theta,\varepsilon} f \rVert_p = \Big( \int \lVert H f_{x'} \rVert_p^p \, dx' \Big)^{1/p} \le \lVert H \rVert_p \lVert f \rVert_p . $$ {#eq:hcz-direction}

*Bất đẳng thức tích phân Minkowski.* Cho $G$ là một hàm Borel của $x$ và $\theta$, và cho $\mu$ là một độ đo hữu hạn trên mặt cầu. Khi đó
$$ \Big\lVert \int |G(\cdot, \theta)| \, d\mu(\theta) \Big\rVert_p \le \int \lVert G(\cdot, \theta) \rVert_p \, d\mu(\theta) . $$ {#eq:hcz-minkowski}
Giả sử vế phải hữu hạn. Với $h \ge 0$ và $\lVert h \rVert_{p'} \le 1$, định lý Tonelli và bất đẳng thức Hölder chặn tích phân của $h \int |G| \, d\mu$ bởi vế phải. Lấy $h$ là một bội của $1_E$, ta thấy rằng hàm này khả tích trên mỗi tập $E$ có độ đo hữu hạn. Bây giờ dùng @lem:hip-converse.

*Mọi hướng.* Hàm $\frac{1}{|t|} 1_{\{|t| > \varepsilon\}}$ thuộc $L^{p'}(\mathbb{R})$. Vậy $\int_{|t| > \varepsilon} |f(x - t\theta)| \frac{dt}{|t|} \le C \lVert f_{x'} \rVert_p$ theo bất đẳng thức Hölder. Chuẩn của hàm này của $x$ trong $L^p$ của một hình cầu bán kính $\rho$ không quá $C (2\rho)^{1/p} \lVert f \rVert_p$. Theo @eq:hcz-minkowski với $d\mu = |\Omega| d\sigma$, tích phân của $|\Omega(\theta)| \, |f(x - t\theta)| \frac{1}{|t|}$ theo $\theta$ và $|t| > \varepsilon$ hữu hạn với hầu khắp $x$. Vậy tọa độ cực và định lý Fubini, trước hết với biến $\theta$ rồi với biến $-\theta$, cho
$$ T_\varepsilon f(x) = \int_{S^{n-1}} \Omega(\theta) \int_\varepsilon^\infty f(x - r\theta) \, \frac{dr}{r} \, d\sigma = - \int_{S^{n-1}} \Omega(\theta) \int_\varepsilon^\infty f(x + r\theta) \, \frac{dr}{r} \, d\sigma . $$
Trung bình của hai dạng là
$$ T_\varepsilon f(x) = \frac\pi2 \int_{S^{n-1}} \Omega(\theta) \, H_{\theta,\varepsilon} f(x) \, d\sigma(\theta) . $$ {#eq:hcz-rotation-formula}
Theo @eq:hcz-minkowski, $\lVert T_\varepsilon f - T_{\varepsilon'} f \rVert_p \le \frac\pi2 \int |\Omega| \, \lVert H_{\theta,\varepsilon} f - H_{\theta,\varepsilon'} f \rVert_p \, d\sigma$. Số này tiến tới $0$ theo hội tụ bị trội, nên giới hạn $Tf$ tồn tại. Tương tự $\lVert T_\varepsilon f \rVert_p \le \frac\pi2 \int |\Omega| \, \lVert H_{\theta,\varepsilon} f \rVert_p \, d\sigma$, và @eq:hcz-direction cho @eq:hcz-rotations khi qua giới hạn.
:::

Đây là **phương pháp quay**. Với một $\Omega$ chẵn, hai tia sẽ cho nhân $\frac{1}{|t|}$ trên một đường thẳng, và nhân này không có cận nào. Lối ra là viết một toán tử chẵn bằng hai toán tử lẻ, như mục sau làm với $T_{ij}$.

::: check chk:hcz-homogeneous
1. Tính @eq:hcz-symbol với $n = 1$ và $\Omega(\pm 1) = \pm \frac1\pi$.
2. Chứng minh rằng ký hiệu $m$ trong @eq:hcz-symbol có trung bình $0$ trên mặt cầu. Vậy toán tử nào có ký hiệu $1$?
3. Chứng minh của @thm:hcz-rotations dùng việc $\Omega$ là lẻ ở đâu?
:::
