---
title: "Một cuốn từ điển"
source: content/N16-ergodic-theory/07-spectral-theory/05-kpm-dictionary.md
source_hash: "260611be"
translator: agent
reviewed_by: ""
---

Các hệ số của một khối lượng điểm không đổi về độ lớn, còn các hệ số của độ đo Lebesgue bằng $0$ kể từ $n = 1$. Theo một định lý của Wiener, các trung bình của $\lvert \hat\sigma(n) \rvert^2$ nhìn thấy các khối lượng điểm và không nhìn thấy gì khác. Một điểm $x$ với $\sigma(\{x\}) > 0$ là một *nguyên tử* của $\sigma$. Một độ đo hữu hạn chỉ có hữu hạn hoặc đếm được nguyên tử.

::: theorem thm:kpm-wiener (Wiener)
Cho $\sigma$ là một độ đo Borel hữu hạn trên $\mathbb{T}$.

1. Với mỗi $a \in \mathbb{T}$ ta có $\frac1N \sum_{n=0}^{N-1} e^{-2\pi i n a} \, \hat\sigma(n) \to \sigma(\{a\})$.
2. Ta có $\frac1N \sum_{n=0}^{N-1} \lvert \hat\sigma(n) \rvert^2 \to \sum_x \sigma(\{x\})^2$, với tổng lấy trên các nguyên tử của $\sigma$.
:::

::: proof
Đặt $D_N(t) = \frac1N \sum_{n<N} e^{2\pi i n t}$. Khi đó $\lvert D_N \rvert \le 1$ và $D_N(0) = 1$. Với $t \ne 0$ trong $\mathbb{T}$, tổng hình học cho $\lvert D_N(t) \rvert \le \frac{2}{N \lvert 1 - e^{2\pi i t} \rvert} \to 0$. Vậy $D_N$ dần tới $1_{\{0\}}$ tại mỗi điểm.

1. Trung bình trong phần 1 là $\int D_N(x - a) \, d\sigma(x)$. Theo định lý hội tụ bị trội nó dần tới $\sigma(\{a\})$.
2. Theo @thm:fub-fubini ta có $\lvert \hat\sigma(n) \rvert^2 = \int \int e^{2\pi i n(x - y)} \, d\sigma(x) \, d\sigma(y)$. Vậy trung bình này là tích phân của $D_N(x - y)$ đối với $\sigma \times \sigma$. Theo định lý hội tụ bị trội nó dần tới độ đo của đường chéo, và độ đo đó là $\int \sigma(\{y\}) \, d\sigma(y) = \sum_y \sigma(\{y\})^2$.
:::

Vậy $\sigma$ không có nguyên tử khi và chỉ khi các trung bình của $\lvert \hat\sigma(n) \rvert^2$ dần tới $0$. Theo @lem:wmx-density-one điều này nói rằng $\hat\sigma(n) \to 0$ theo mật độ.

::: example ex:kpm-wiener (Hai nguyên tử và một mật độ)
Cho $\sigma = 0.3 \, \delta_{0.2} + 0.2 \, \delta_{\sqrt2 - 1} + 0.5 \, \rho$, trong đó $\rho$ có các hệ số $0.9^{\lvert n \rvert}$. Khi đó $\hat\sigma(n) = 0.3 e^{0.4 \pi i n} + 0.2 e^{2\pi i n(\sqrt2 - 1)} + 0.5 \cdot 0.9^{\lvert n \rvert}$. Các trung bình của $\lvert \hat\sigma(n) \rvert^2$ dần tới $0.3^2 + 0.2^2 = 0.13$ (@fig:kpm-atoms).
:::

::: figure fig:kpm-atoms {fig=n16-kpm-atoms width=0.9}
Các số $\lvert \hat\sigma(n) \rvert^2$ của @ex:kpm-wiener (các điểm xám) và các trung bình của chúng trên $0 \le n < N$ (đường liền). Đường đứt nét có độ cao $0.13$.
:::

## Các tính chất của hệ

::: proposition prop:kpm-dictionary (Từ điển)
Cho một hệ, khả nghịch hay không, chuẩn hay không. Với $a \in \mathbb{T}$ gọi $P_a$ là phép chiếu của $L^2(\mu)$ lên không gian con đóng $\{ h : Uh = e^{2\pi i a} h \}$.

1. Với mọi $f \in L^2(\mu)$ ta có $\sigma_f(\{a\}) = \lVert P_a f \rVert^2$. Vậy $e^{2\pi i a}$ là một trị riêng khi và chỉ khi có một $\sigma_f$ nào đó có nguyên tử tại $a$.
2. Ánh xạ $T$ là ergodic khi và chỉ khi $\sigma_f(\{0\}) = \big\lvert \int f \, d\mu \big\rvert^2$ với mọi $f \in L^2(\mu)$.
3. Ánh xạ $T$ trộn yếu khi và chỉ khi $\sigma_f$ không có nguyên tử với mỗi $f \in L^2(\mu)$ có $\int f \, d\mu = 0$.
4. Ánh xạ $T$ là trộn khi và chỉ khi $\hat\sigma_f(n) \to 0$ khi $n \to \infty$ với mỗi $f \in L^2(\mu)$ có $\int f \, d\mu = 0$.
:::

::: proof
1. Toán tử $V = e^{-2\pi i a} U$ là một toán tử co, và các vectơ bất động của nó là các $h$ với $Uh = e^{2\pi i a}h$. Theo @thm:bkh-von-neumann ta có $\frac1N \sum_{n<N} V^n f \to P_a f$. Tích trong với $f$ cho $\frac1N \sum_{n<N} e^{-2\pi i n a} \, \hat\sigma_f(n) \to \langle P_a f, f \rangle = \lVert P_a f \rVert^2$. Theo @thm:kpm-wiener giới hạn này là $\sigma_f(\{a\})$.
2. Nếu $T$ là ergodic, thì $P_0 f$ là hằng số $\int f \, d\mu$. Ngược lại, cho $f \in L^2(\mu)$ là một hàm bất biến, và trừ đi một hằng số để $\int f \, d\mu = 0$. Khi đó $\lVert f \rVert^2 = \lVert P_0 f \rVert^2 = \sigma_f(\{0\}) = 0$. Vậy mỗi hàm bất biến trong $L^2$ là hằng số, và $T$ là ergodic theo @thm:mps-ergodic-forms.
3. Cho $T$ trộn yếu và $\int f \, d\mu = 0$. Theo @thm:wmx-eigenfunctions mỗi $P_a f$ là một hằng số $c$. Vì $U1 = 1$, điều này chỉ có thể xảy ra với $c \ne 0$ khi $a = 0$. Nhưng $\langle P_0 f, 1 \rangle = \langle f, 1 \rangle = 0$, nên trong trường hợp đó cũng có $c = 0$, và $\sigma_f$ không có nguyên tử. Bây giờ cho $T$ không trộn yếu, và cho $h$ là một hàm riêng không phải là hằng số. Nếu trị riêng của nó khác $1$, thì $h$ trực giao với các hằng số, và $\sigma_h$ là một khối lượng điểm. Nếu trị riêng đó là $1$, lấy $h - \int h \, d\mu$.
4. Nếu $T$ là trộn, thì $\langle U^n f, f \rangle \to 0$ theo @prop:wmx-dense-family. Ngược lại, cho $A \in \mathcal{B}$ và $f = 1_A - \mu(A)$. Khi đó $\hat\sigma_f(n) = \mu(A \cap T^{-n}A) - \mu(A)^2 \to 0$ với mỗi $A$, và $T$ là trộn theo @prop:wmx-renyi.
:::

Phần 1 và @thm:kpm-wiener cho một chứng minh thứ hai rằng $\langle U^n f, f \rangle \to 0$ theo mật độ, như trong @eq:wmx-weak-functions, nếu mỗi hàm riêng là hằng số và $\int f \, d\mu = 0$. Chứng minh của @thm:wmx-eigenfunctions dùng một toán tử compact. Ở đây, định lý ergodic trung bình làm công việc đó.

::: example ex:kpm-dictionary (Sáu hệ)
- *Phép quay vô tỉ.* Với $f = e_1$ độ đo này là $\delta_\alpha$. Nó không có nguyên tử tại $0$. Nguyên tử tại $\alpha$ cho thấy rằng phép quay không trộn yếu.
- *Ánh xạ nhân đôi, các phép dịch Bernoulli hai phía và ánh xạ con mèo.* Theo @ex:kpm-first-measures ta có $\sigma_f = m$ với một số hàm $f$. @sec:kpm-lebesgue tìm ra một mật độ cho mỗi $f$ có $\int f \, d\mu = 0$.
- *Phép dịch Markov.* Độ đo của @ex:kpm-markov có một mật độ, và phép dịch này là trộn.
- *Phép biến đổi Chacon.* Nó trộn yếu và không trộn (@thm:wmx-chacon). Với một tầng $A$ của tháp $1$ và $f = 1_A - m(A)$, độ đo $\sigma_f$ không có nguyên tử. Nhưng chứng minh của định lý đó cho $\hat\sigma_f(h_n) \ge \frac{2}{27} - \frac{4}{81} = \frac{2}{81}$ tại mọi chiều cao $h_n$ với $n \ge 1$, nên các hệ số của nó không dần tới $0$.
:::

Nếu $\sigma_f$ có một mật độ, thì $\hat\sigma_f(n) \to 0$ (@exr:kpm-riemann-lebesgue). Vậy một hệ là trộn nếu $\sigma_f$ có một mật độ với mỗi $f$ có tích phân $0$. Với các toán tử unita nói chung, điều ngược lại sai (@exr:kpm-wiener-wintner).

::: check chk:kpm-dictionary
1. Một độ đo trên $\mathbb{T}$ có $\lvert \hat\sigma(n) \rvert = 1$ với mọi $n$. Bạn có thể nói gì về nó?
2. Cho $T$ là phép quay theo $\frac14$ và $f = 1_{[0, 1/4)}$. Tìm $\sigma_f(\{0\})$. Giá trị này có bằng $\big( \int f \, dm \big)^2$ không?
3. Vì sao phần 2 của @prop:kpm-dictionary cần mọi $f$, chứ không phải chỉ một hàm?
:::
