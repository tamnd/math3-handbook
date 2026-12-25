---
title: "Lấy mẫu vượt mức"
source: content/C6-signal-processing/02-sampling/04-smpl-oversampling.md
source_hash: "04d290cc"
translator: agent
reviewed_by: ""
---

Mẫu thật có những sai số nhỏ, và đôi khi một mẫu bị mất. Ở tốc độ Nyquist, vấn đề thứ nhất là nghiêm trọng, còn vấn đề thứ hai thì không có cách sửa. Một tốc độ cao hơn một chút giải quyết cả hai.

## Điểm yếu của sinc

Cho tốc độ bằng $1$, và cho mỗi mẫu có một sai số với độ lớn không quá $\varepsilon$. Tại một điểm $t$, chuỗi lấy mẫu thay đổi không quá $\varepsilon \sum_n |\operatorname{sinc}(t - n)|$. Nếu $t$ không nguyên thì $|\sin \pi(t - n)| = |\sin \pi t|$ với mọi $n$. Vậy tổng này là $\frac{|\sin \pi t|}{\pi} \sum_n \frac{1}{|t - n|} = \infty$. Tại $t = \frac12$, các số hạng có $|n| \le 10$ cho $2.75$, và các số hạng có $|n| \le 1000$ cho $5.65$. Nếu mỗi sai số là $\varepsilon$ mang dấu của $\operatorname{sinc}(\frac12 - n)$ thì các sai số cộng dồn lại mà không có cận nào.

::: definition def:smpl-oversampling (Lấy mẫu vượt mức)
Cho $f$ có băng tần giới hạn trong $[-\frac W2, \frac W2]$. Lấy mẫu $f$ ở một tốc độ $F = \lambda W$ với $\lambda > 1$ là **lấy mẫu vượt mức** với thừa số $\lambda$.
:::

::: lean def:smpl-oversampling
:::

Khi $\lambda > 1$, giữa các bản sao của phổ có những khoảng trống rộng $F - W$. Khi đó hàm hộp dùng để cắt lấy một bản sao có thể có các cạnh dốc nằm trong khoảng trống, và nhân của nó giảm nhanh hơn.

::: proposition prop:smpl-fast-kernel (Nhân giảm nhanh) {lean="none: the formula with a fast kernel needs the sampling theorem with oversampling and Fourier inversion for the kernel, which Mathlib does not give in this form"}
Cho $f$ liên tục và có băng tần giới hạn trong $[-\frac W2, \frac W2]$, và cho $F = \lambda W$ với $\lambda > 1$. Cho $\hat g$ là một hàm đo được bị chặn, bằng $1$ khi $|\xi| \le \frac W2$ và bằng $0$ khi $|\xi| \ge F - \frac W2$, và cho $g(t) = \int \hat g(\xi)\, e^{2\pi i t\xi} \, d\xi$.

1. Với mọi $t$ thực
$$ f(t) = \frac1F \sum_n f(n/F)\, g(t - n/F) , $$ {#eq:smpl-kernel-series}
và các tổng trên $|n| \le N$ hội tụ đều theo $t$.
2. Nếu $\hat g$ giảm từ $1$ xuống $0$ dọc theo một đường thẳng ở mỗi bên thì $g(t) = F \operatorname{sinc}(Ft) \operatorname{sinc}((F - W)t)$. Với các mẫu $x[n]$ thỏa mãn $|x[n] - f(\frac nF)| \le \varepsilon$, chuỗi trong phần 1 sai khác $f(t)$ không quá $\varepsilon \sqrt{\frac{\lambda}{\lambda - 1}}$ tại mọi $t$.
3. Nếu $\hat g$ có đạo hàm mọi cấp thì với mỗi $m$ có một hằng số $C_m$ sao cho $|g(t)| \le C_m (1 + |t|)^{-m}$.
:::

::: proof
*Phần 1.* Cho $T_N(\xi) = \frac1F \sum_{|n| \le N} f(\frac nF)\, e^{-2\pi i n\xi/F}$. Theo @thm:smpl-spectrum, $T_N$ hội tụ trong $L^2$ của mỗi khoảng bị chặn tới $\sum_k \hat f(\xi + kF)$. Các bản sao với $k \ne 0$ bằng $0$ khi $|\xi| < F - \frac W2$, sai khác một tập có độ đo không, và ở những chỗ khác thì $\hat g$ bằng $0$. Ở đâu $\hat f \ne 0$ thì ở đó $\hat g = 1$. Vậy $\hat g\, T_N \to \hat f$ trong $L^2(\mathbb{R})$. Tất cả các hàm này bằng $0$ khi $|\xi| > F$, nên theo bất đẳng thức Cauchy-Schwarz, sự hội tụ cũng xảy ra trong $L^1(\mathbb{R})$. Biến đổi ngược của $\hat g\, T_N$ là $\frac1F \sum_{|n| \le N} f(\frac nF)\, g(t - \frac nF)$. Nó sai khác $f(t)$ không quá $\int |\hat g\, T_N - \hat f| \to 0$, tại mọi $t$.

*Phần 2.* Cho $c = F - W$. Tích chập của hai hàm hộp $\mathbf{1}_{[-F/2, F/2]}$ và $\frac1c \mathbf{1}_{[-c/2, c/2]}$ tại $\xi$ là tỉ lệ phần nằm trong $[-\frac F2, \frac F2]$ của khoảng có độ dài $c$ quanh $\xi$. Nó bằng $1$ khi $|\xi| \le \frac W2$, bằng $0$ khi $|\xi| \ge F - \frac W2$, và tuyến tính ở khoảng giữa. Vậy nó là $\hat g$, và $g$ là tích của hai biến đổi ngược, $F \operatorname{sinc}(Ft)$ và $\operatorname{sinc}(ct)$ (@ex:ftr-four, @thm:ftr-convolution).

Đặt $u = Ft$ và $a = \frac cF = 1 - \frac1\lambda$. Sai số không quá $\varepsilon \sum_n |\operatorname{sinc}(u - n) \operatorname{sinc}(a(u - n))|$. Theo bất đẳng thức Cauchy-Schwarz, tổng này không quá căn bậc hai của $\sum_n \operatorname{sinc}(u - n)^2$ nhân với $\sum_n \operatorname{sinc}(a(u - n))^2$. Tổng thứ nhất bằng $1$ theo @eq:psum-sinc-squares. Hàm $\operatorname{sinc}(a(u - s))$ của $s$ có băng tần giới hạn trong $[-\frac12, \frac12]$. Vậy theo @eq:psum-sampling-energy, tổng thứ hai là $\int \operatorname{sinc}(as)^2 \, ds = \frac1a = \frac{\lambda}{\lambda - 1}$.

*Phần 3.* Với $t \ne 0$, lấy tích phân từng phần $m$ lần. Điều này cho thấy $|g(t)|$ không quá một hằng số nhân với $|t|^{-m}$. Với $|t| \le 1$, dùng $|g(t)| \le \int |\hat g|$.
:::

@fig:smpl-kernels so sánh hai nhân khi $\lambda = 2$.

::: figure fig:smpl-kernels {fig=c6-smpl-kernels width=0.95}
(a) Nhân $\operatorname{sinc}(u)$ (nét đứt) và nhân giảm nhanh $\operatorname{sinc}(u) \operatorname{sinc}(\frac u2)$ (nét liền), với $u = Ft$. (b) Biến đổi của chúng, sai khác thừa số $\frac1F$, là một hàm hộp và một hàm hình thang.
:::

Tại $\lambda = 2$, hằng số sai số không quá $\sqrt2$, so với $\infty$ ở tốc độ Nyquist.

## Một mẫu bị mất

Cho các mẫu $f(\frac nF)$ đã biết với mọi $n$ nằm ngoài một tập hữu hạn $E$. Ở tốc độ Nyquist, các mẫu còn thiếu có thể là bất cứ số nào. Khi $\lambda > 1$ thì không.

::: theorem thm:smpl-missing (Các mẫu bị mất) {lean="none: the linear system for lost samples needs the oversampled sampling formula and the invertibility of an operator on band-limited functions, which Mathlib does not have"}
Cho $f$ liên tục và có băng tần giới hạn trong $[-\frac W2, \frac W2]$, cho $F = \lambda W$ với $\lambda > 1$, và cho $E \subset \mathbb{Z}$ hữu hạn. Khi đó các số $f(\frac nF)$ với $n \notin E$ xác định tất cả các số còn lại. Các số $v_m = f(\frac mF)$, $m \in E$, là nghiệm duy nhất của hệ tuyến tính
$$ v_m - \frac1\lambda \sum_{n \in E} \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) v_n = \frac1\lambda \sum_{n \notin E} \operatorname{sinc}\Big( \frac{m - n}{\lambda} \Big) f(n/F) \qquad (m \in E) , $$ {#eq:smpl-missing}
và ma trận của hệ này đối xứng và xác định dương.
:::

::: proof
Lấy $\hat g = \mathbf{1}_{[-W/2, W/2]}$ trong @prop:smpl-fast-kernel. Khi đó @eq:smpl-kernel-series tại $t = \frac mF$ trở thành $f(\frac mF) = \frac1\lambda \sum_n \operatorname{sinc}(\frac{m - n}{\lambda})\, f(\frac nF)$. Chuỗi hội tụ tuyệt đối, vì cả hai thừa số có tổng bình phương hữu hạn. Chuyển các số hạng có $n \in E$ sang vế trái. Ta được @eq:smpl-missing.

Cho $A$ là ma trận có các phần tử $\frac1\lambda \operatorname{sinc}(\frac{m - n}{\lambda}) = \frac{1}{2\pi} \int_{-\pi/\lambda}^{\pi/\lambda} e^{i(m - n)\omega} \, d\omega$, nên $I - A$ là ma trận của hệ. Với các số phức $v_n$, $n \in E$, cho $V(\omega) = \sum_{n \in E} v_n e^{-in\omega}$. Khi đó $\sum_{m,n} \overline{v_m} A_{mn} v_n$ là tích phân của $\frac{1}{2\pi} |V|^2$ trên $|\omega| \le \frac\pi\lambda$, và $\sum_n |v_n|^2$ là chính tích phân đó trên $|\omega| \le \pi$. Vậy $\sum_{m,n} \overline{v_m} (I - A)_{mn} v_n$ là tích phân trên phần còn lại, $\frac\pi\lambda < |\omega| \le \pi$, và nó ít nhất bằng $0$. Nhưng $V$ là một lũy thừa của $z = e^{-i\omega}$ nhân với một đa thức theo $z$. Nếu $v \ne 0$ thì nó chỉ có hữu hạn không điểm trên đường tròn $|z| = 1$, nên tích phân trên phần còn lại là dương. Vậy ma trận xác định dương, và hệ có đúng một nghiệm.
:::

Với một mẫu bị mất, $E = \{0\}$, hệ chỉ gồm một phương trình, và nó cho
$$ f(0) = \frac{1}{\lambda - 1} \sum_{n \ne 0} \operatorname{sinc}\Big( \frac n\lambda \Big) f(n/F) . $$ {#eq:smpl-one-lost}

::: example ex:smpl-lost-sample (Một mẫu bị mất ở hai lần tốc độ Nyquist)
Cho $\lambda = 2$ và $F = 1$, nên $f$ có băng tần giới hạn trong $[-\frac14, \frac14]$. Với $n \ne 0$ chẵn, thừa số $\operatorname{sinc}(\frac n2)$ bằng $0$. Vậy $f(0) = \frac2\pi ( f(1) + f(-1) ) - \frac{2}{3\pi} ( f(3) + f(-3) ) + \cdots$. Hãy thử công thức này với $f(t) = \operatorname{sinc}(\frac t4)^2$, có $f(0) = 1$. Các mẫu là $f(\pm1) = \frac{8}{\pi^2}$ và $f(\pm3) = \frac{8}{9\pi^2}$. Các số hạng có $|n| = 1$ cho $1.0320$, các số hạng có $|n| \le 3$ cho $0.9938$, và các số hạng có $|n| \le 5$ cho $1.0021$.
:::

::: pitfall pit:smpl-many-lost
Trị riêng nhỏ nhất của $I - A$ cho biết sai số của các mẫu khác có thể tăng lên đến đâu. Khi $\lambda = 2$, trị riêng đó là $0.5$ nếu mất một mẫu và là $5.4 \cdot 10^{-7}$ nếu mất mười mẫu liền nhau. Với mười mẫu, công thức vẫn đúng nhưng vô dụng.
:::

::: check chk:smpl-oversampling
1. Trong @ex:smpl-lost-sample, mỗi mẫu có chỉ số lẻ có một sai số với độ lớn không quá $\varepsilon$. Công thức cho $f(0)$ có thể có sai số lớn tùy ý không?
2. Vì sao chứng minh của @thm:smpl-missing không dùng được cho một tập $E$ vô hạn?
:::
