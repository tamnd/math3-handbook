---
title: "Lời giải"
source: content/N12-spectral-theory/08-essential-spectrum/solutions.md
source_hash: "0a8bb348"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:essp-opening
1. $\int \operatorname{sech}^2 x \, dx = [\tanh x]_{-\infty}^{\infty} = 2$. Với $t = \tanh x$, $dt = \operatorname{sech}^2 x \, dx$ và $\operatorname{sech}^2 = 1 - t^2$, nên $\int \operatorname{sech}^4 x \, dx = \int_{-1}^1 (1 - t^2) \, dt = \frac43$.
2. Tích $s^2 \cdot st$ là hàm lẻ, nên tích phân của nó là $0$. Ngoài ra, chúng là các vectơ riêng của toán tử tự liên hợp $H_V$ ứng với hai trị riêng khác nhau $-4$ và $-1$.
:::

::: answer chk:essp-parts
1. Không có gì thay đổi: $\sigma_d(A_1) = \{ -3, -2 \} \cup \{ -\frac1n : n \ge 2 \}$ và $\sigma_{ess}(A_1) = \{0\}$, vì bội $5$ là hữu hạn.
2. Theo @thm:spub-compact-resolvent, $\sigma(A) = \{ \lambda_n \}$ với các trị riêng có bội hữu hạn và $|\lambda_n| \to \infty$. Vậy một khoảng bị chặn chỉ chứa hữu hạn $\lambda_n$, mọi điểm của $\sigma(A)$ đều cô lập, và $\sigma(A) = \sigma_d(A)$.
:::

::: answer chk:essp-weyl-sequences
1. Với $c_n = 0$, các thừa số $e^{ikx}$ triệt tiêu nhau trong $\bar u_n u_m$, và $\langle u_n, u_m \rangle = (L_n L_m)^{-1/2} \int \varphi(x/L_n) \varphi(x/L_m) \, dx$, nói chung khác $0$, chẳng hạn khi $\varphi \ge 0$. Vậy $(u_n)$ không trực chuẩn. Nó là một dãy Weyl kỳ dị: cận của $\lVert (H_0 - k^2) u_n \rVert$ không dùng $c_n$, và với $g \in L^1 \cap L^2$, $|\langle g, u_n \rangle| \le L_n^{-1/2} \lVert \varphi \rVert_\infty \lVert g \rVert_1 \to 0$, nên $u_n \rightharpoonup 0$, vì các $u_n$ bị chặn và $L^1 \cap L^2$ trù mật.
2. Một dãy trực chuẩn bất kỳ trong $\ker(A - \lambda)$, vì khi đó $(A - \lambda) x_n = 0$.
:::

::: answer chk:essp-weyl
1. Theo phần 3 của @prop:sadj-sum-product, $(A + B)^* = A^* + B^* = A + B$ trên $D(A)$. Nếu $B$ có hạng hữu hạn thì $B (A - i)^{-1}$ cũng vậy, và một toán tử bị chặn có hạng hữu hạn thì compact.
2. Với $n \ne 0$, phương trình cho $E = r + \frac1r$, và tại $n = 0$ nó cho $E = 2r - 2$. Vậy $r^2 - 2r - 1 = 0$, và $|r| < 1$ cho $r = 1 - \sqrt2$. Khi đó $E = -2\sqrt2$.
:::

::: answer chk:essp-schrodinger
1. Có. Với $R > 0$, $V \chi_{\{|x| < R\}}$ bị chặn với giá compact, nên nó thuộc $L^2$, và $|V \chi_{\{|x| \ge R\}}| \le (1 + R)^{-1/4}$, nhỏ khi $R$ lớn. $V$ không thuộc $L^2$, vì $4\pi \int_0^\infty (1 + r)^{-1/2} r^2 \, dr = \infty$.
2. $V \in L^2(\mathbb{R})$, nên $\sigma_{ess}(H) = [0, \infty)$ theo @thm:essp-schrodinger. Vì $V \ge 0$ nên $H \ge 0$, do đó không có phổ ở dưới $0$.
:::

::: answer chk:essp-confining
1. $\log(1 + x^2) \ge 0$ liên tục và dần tới $\infty$, nên có. $-x^2$ không bị chặn dưới, nên không.
2. Với $|x| > 1$, lát cắt $\{ y : x^2 y^2 < 1 \}$ có độ dài $\frac{2}{|x|}$, và $\int_{|x| > 1} \frac{2}{|x|} \, dx = \infty$. Một vectơ đơn vị có giá ở xa trong kênh có $\int |\partial_y u|^2 \ge \frac{\pi^2 x^2}{4}$, nói một cách thô, vì kênh có độ rộng $\frac{2}{|x|}$. Vậy các vectơ như thế có năng lượng lớn, và chúng không cho một dãy Weyl nào. Định lý chỉ đưa ra một điều kiện đủ.
:::

::: answer chk:essp-fredholm
1. Hạt nhân của $P$ là ảnh của $I - P$, vô hạn chiều, nên $P$ không phải là một toán tử Fredholm. $(P - \frac12)^2 = \frac14$, nên $P - \frac12$ khả nghịch, và nó là một toán tử Fredholm với chỉ số $0$.
2. $C$ tự liên hợp nên nó đóng, và $D(C)$ với chuẩn đồ thị của $C$ đầy đủ theo @prop:ubd-closed-graph-norm.
:::

::: answer chk:essp-periodic
1. $H(\theta) = c + 2 \cos\theta$ nhận mọi giá trị trong $[c - 2, c + 2]$. $\Delta(E) = E - c$, và $|E - c| \le 2$ cho cùng đoạn này.
2. $a^2 + 2 + 2 \cos\theta$ nhỏ nhất tại $\theta = \pi$ và lớn nhất tại $\theta = 0$. Vậy $\pm |a|$ là các trị riêng của $H(\pi)$ và $\pm \sqrt{a^2 + 4}$ là các trị riêng của $H(0)$.
:::

::: answer chk:essp-computing
1. Ma trận này thuộc về một toán tử khác: nó có điều kiện Dirichlet tại $\pm L$, nơi $\operatorname{sech} x$ khác $0$, và có tỉ sai phân ở chỗ của $-u''$. Hai điều này gây ra các sai số có cỡ $e^{-2L}$ và $h^2$.
2. Theo @thm:essp-floquet-bloch, $\{ |\Delta| \le 2 \}$ là hợp của $p$ dải $B_k$, và mỗi đoạn mà thuật toán trả về là hợp của những dải chạm nhau.
:::

::: solution exr:essp-projection
$\sigma(P) \subset \{0, 1\}$, $1$ là một trị riêng nếu $\operatorname{ran} P \ne 0$, với bội $\dim \operatorname{ran} P$, và $0$ là một trị riêng nếu $\ker P \ne 0$, với bội $\dim \ker P$. Cả hai điểm đều cô lập, nên mỗi điểm thuộc $\sigma_d$ nếu không gian riêng của nó hữu hạn chiều và khác không, và thuộc $\sigma_{ess}$ nếu không gian riêng vô hạn chiều.

| $\operatorname{ran} P$ | $\ker P$ | $\sigma_d(P)$ | $\sigma_{ess}(P)$ |
| --- | --- | --- | --- |
| hữu hạn chiều | hữu hạn chiều | $\sigma(P)$ | $\emptyset$ |
| vô hạn chiều | hữu hạn chiều | $\{0\}$ nếu $\ker P \ne 0$ | $\{1\}$ |
| hữu hạn chiều | vô hạn chiều | $\{1\}$ nếu $P \ne 0$ | $\{0\}$ |
| vô hạn chiều | vô hạn chiều | $\emptyset$ | $\{0, 1\}$ |
:::

::: solution exr:essp-compact
*Bằng định lý Weyl.* $T$ compact, nên nó compact tương đối đối với toán tử không, và $T = 0 + T$ tự liên hợp. Trên một không gian vô hạn chiều, $\sigma_{ess}(0) = \{0\}$, nên $\sigma_{ess}(T) = \{0\}$.

*Trực tiếp.* Cho $\delta > 0$ và $J = \{ t : |t| \ge \delta \}$. Nếu $E(J)$ có hạng vô hạn thì có một dãy trực chuẩn $(x_n)$ trong ảnh của nó. Khi đó $x_n \rightharpoonup 0$, nên $T x_n \to 0$ theo @prop:fred-weak-to-norm, trong khi $\lVert T x_n \rVert^2 = \int_J t^2 \, d\mu_{x_n} \ge \delta^2$. Vậy $E(J)$ có hạng hữu hạn. Với $\lambda \ne 0$ và $\delta = |\lambda|/2$, điều này cho thấy $E((\lambda - \delta, \lambda + \delta))$ có hạng hữu hạn, nên $\lambda \notin \sigma_{ess}(T)$ theo phần 2 của @prop:essp-characterization. Nếu $0 \notin \sigma_{ess}(T)$ thì $E((-\delta, \delta))$ có hạng hữu hạn với một $\delta$ nào đó, và $\mathcal{H} = \operatorname{ran} E((-\delta, \delta)) \oplus \operatorname{ran} E(J)$ sẽ hữu hạn chiều. Vậy $\sigma_{ess}(T) = \{0\}$.
:::

::: solution exr:essp-multiplication
$\lVert x_n \rVert^2 = n \cdot \frac1n = 1$, và $\lVert (M_x - \lambda) x_n \rVert^2 = n \int_{I_n} (x - \lambda)^2 \, dx \le \frac{1}{n^2}$. Với $g \in L^2(0, 1)$, bất đẳng thức Cauchy-Schwarz cho $|\langle g, x_n \rangle| \le \lVert \chi_{I_n} g \rVert \to 0$, theo định lý hội tụ bị trội. Vậy $(x_n)$ là một dãy Weyl kỳ dị, và $\lambda \in \sigma_{ess}(A)$ theo @thm:essp-weyl-criterion. Vì $\sigma(M_x) = [0, 1]$, miền giá trị cốt yếu của $x$, ta có $\sigma_{ess}(A) = [0, 1]$.
:::

::: solution exr:essp-free-band
Với $p = 1$, $H(\theta) = 2 \cos\theta$, có các giá trị lấp đầy $[-2, 2]$. Biệt thức là $\operatorname{tr} M_0 = E$, và $|E| \le 2$ là cùng tập này. Với $a = 0$, @ex:essp-period-two cho $[-2, 0] \cup [0, 2]$.
:::

::: solution exr:essp-characterization
Cho $I_\varepsilon = (\lambda - \varepsilon, \lambda + \varepsilon)$. Theo phần 1 của @prop:spub-spectrum-support, một tập Borel không gặp $\sigma(A)$ có $E = 0$.

*Phần 1.* Cho $\lambda \in \sigma_d(A)$. Chọn $\varepsilon$ với $I_\varepsilon \cap \sigma(A) = \{\lambda\}$. Khi đó $E(I_\varepsilon) = E(\{\lambda\})$, phép chiếu lên $\ker(A - \lambda)$ theo phần 2 của @prop:spub-spectrum-support, và nó có hạng hữu hạn. Đảo lại, cho $\lambda \in \sigma(A)$ và cho $E(I_\varepsilon)$ có hạng hữu hạn $m$. Nếu $I_\varepsilon \cap \sigma(A)$ có $m + 1$ điểm thì các khoảng mở rời nhau trong $I_\varepsilon$ quanh chúng có các phép chiếu khác không, trực giao với nhau $E(J_k) \le E(I_\varepsilon)$, và hạng sẽ ít nhất là $m + 1$. Vậy $I_\varepsilon \cap \sigma(A)$ hữu hạn, và $\lambda$ cô lập. Với một $\varepsilon'$ nhỏ hơn mà $I_{\varepsilon'} \cap \sigma(A) = \{\lambda\}$, $E(\{\lambda\}) = E(I_{\varepsilon'}) \ne 0$ có hạng hữu hạn, nên $\lambda$ là một trị riêng có bội hữu hạn.

*Phần 2.* Nếu mọi $E(I_\varepsilon)$ có hạng vô hạn thì mọi $E(I_\varepsilon) \ne 0$, nên $\lambda \in \sigma(A)$, và $\lambda \notin \sigma_d(A)$ theo phần 1. Nếu $\lambda \in \sigma_{ess}(A)$ thì $\lambda \in \sigma(A) \setminus \sigma_d(A)$, nên theo phần 1 không có $E(I_\varepsilon)$ nào có hạng hữu hạn.

*Phần 3.* Cho $\lambda_k \to \lambda$ với $\lambda_k \in \sigma_{ess}(A)$, và $\varepsilon > 0$. Với $|\lambda_k - \lambda| < \frac\varepsilon2$, $(\lambda_k - \frac\varepsilon2, \lambda_k + \frac\varepsilon2) \subset I_\varepsilon$, nên $E(I_\varepsilon)$ có hạng vô hạn, và $\lambda \in \sigma_{ess}(A)$ theo phần 2. Nếu $\lambda$ là giới hạn của các điểm phân biệt $\mu_k \in \sigma_d(A)$ thì mọi $I_\varepsilon$ chứa vô hạn $\mu_k$, có các vectơ riêng trực giao với nhau và nằm trong $\operatorname{ran} E(I_\varepsilon)$. Vậy $E(I_\varepsilon)$ có hạng vô hạn, và $\lambda \in \sigma_{ess}(A)$.
:::

::: solution exr:essp-compact-resolvent
Nếu $A$ có giải thức compact thì @thm:spub-compact-resolvent cho các trị riêng có bội hữu hạn với $|\lambda_n| \to \infty$, nên mọi điểm của $\sigma(A)$ đều cô lập và $\sigma_{ess}(A) = \emptyset$. Đảo lại, cho $\sigma_{ess}(A) = \emptyset$. Theo phần 2 của @prop:essp-characterization, mỗi $\lambda \in \mathbb{R}$ có một khoảng $I_\lambda$ quanh nó với $E(I_\lambda)$ có hạng hữu hạn. Hữu hạn khoảng trong số đó phủ $[-N, N]$, nên $E([-N, N])$ có hạng hữu hạn. Khi đó $\sigma(A) \cap [-N, N]$ là một tập hữu hạn các trị riêng có bội hữu hạn, như trong chứng minh của phần 1, và $E([-N, N])$ là tổng của các phép chiếu $E(\{\lambda\})$ lên các không gian riêng của chúng. Các cơ sở trực chuẩn của mọi không gian riêng cho một dãy trực chuẩn $(e_n)$ gồm các vectơ riêng. Dãy này đầy đủ, vì $E([-N, N]) x \to x$ với mọi $x$. Mỗi $[-N, N]$ chỉ chứa hữu hạn $\lambda_n$, nên $|\lambda_n| \to \infty$, và $A$ có giải thức compact theo @thm:spub-compact-resolvent. Với phát biểu thứ hai, $\sigma_{ess}(A + B) = \sigma_{ess}(A) = \emptyset$ theo phần 2 của @thm:essp-weyl.
:::

::: solution exr:essp-confining
*Dạng.* $|V| \le V + 2c$ và $V + c \le |V| + c$, nên $Q(q)$ là miền xác định của dạng $\int (V + c) |u|^2$ trên $H^1$. Dạng này đóng và không âm theo @exr:qfrm-multiplication, và $\int |\nabla u|^2$ cũng vậy, nên tổng $q + c$ của chúng đóng theo @exr:qfrm-form-sum, và $q \ge -c$.

*Tính compact.* Cho $\lVert u \rVert_+^2 = q(u) + (c + 1) \lVert u \rVert^2 = \lVert \nabla u \rVert^2 + \int (V + c + 1) |u|^2$, và cho $K$ là quả cầu đơn vị của $Q(q)$ theo chuẩn này. $K$ bị chặn trong $L^2$, vì $V + c + 1 \ge 1$. Các phần đuôi nhỏ đều theo @eq:essp-tails. Với các phép tịnh tiến, $\lVert \tau_h u - u \rVert \le |h| \lVert \nabla u \rVert \le |h|$, trước hết với $u \in C_c^\infty$ rồi theo tính trù mật trong $H^1$. Vậy $K$ hoàn toàn bị chặn trong $L^2(\mathbb{R}^n)$ theo @thm:lsp-kolmogorov-riesz. Theo @thm:qfrm-representation, $Q(q) = D((H + c + 1)^{1/2})$ với $\lVert (H + c + 1)^{1/2} u \rVert = \lVert u \rVert_+$, nên $(H + c + 1)^{-1/2}$ biến quả cầu đơn vị của $L^2$ vào $K$ và do đó compact. Khi đó $(H + c + 1)^{-1} = (H + c + 1)^{-1/2} (H + c + 1)^{-1/2}$ compact, và $H$ có giải thức compact.

*Phổ.* Theo @thm:spub-compact-resolvent, $\sigma(H)$ là một dãy các trị riêng có bội hữu hạn với $|\lambda_n| \to \infty$. Vì $H \ge -c$ nên $\lambda_n \to \infty$, và $\sigma_{ess}(H) = \emptyset$ theo @cor:essp-compact-resolvent.
:::

::: solution exr:essp-fredholm
*$\lambda \notin \sigma_{ess}$ cho một toán tử Fredholm.* Nếu $\lambda \in \rho(A)$ thì $A - \lambda$ là một song ánh từ $D_A$ lên $\mathcal{H}$. Nếu $\lambda \in \sigma_d(A)$, chọn $\varepsilon$ với $E((\lambda - \varepsilon, \lambda + \varepsilon)) = E(\{\lambda\}) = P$, như trong @exr:essp-characterization. Hạt nhân là $\operatorname{ran} P$, hữu hạn chiều. Cho $f(t) = (t - \lambda)^{-1}$ với $|t - \lambda| \ge \varepsilon$ và $f(t) = 0$ ở những chỗ khác. Khi đó $|f| \le \frac1\varepsilon$ và $t f(t)$ bị chặn, nên với $y \in \operatorname{ran} P^\perp$, vectơ $x = f(A) y$ nằm trong $D(A)$, và $(A - \lambda) x = E(\{ |t - \lambda| \ge \varepsilon \}) y = (I - P) y = y$. Ta cũng có $\langle e, (A - \lambda) x \rangle = \langle (A - \lambda) e, x \rangle = 0$ với $e \in \operatorname{ran} P$. Vậy $\operatorname{ran}(A - \lambda) = \operatorname{ran} P^\perp$ đóng với đối chiều $\dim \ker(A - \lambda)$, và chỉ số là $0$.

*Một toán tử Fredholm cho $\lambda \notin \sigma_{ess}$.* Cho $N = \ker(A - \lambda)$, hữu hạn chiều, với phép chiếu $Q$, và cho ảnh đóng. Thu hẹp của $A - \lambda$ lên $D(A) \cap N^\perp$, một không gian con đóng của $D_A$, là một song ánh bị chặn lên $\operatorname{ran}(A - \lambda)$, một không gian Hilbert. Theo @thm:omap-bounded-inverse, $\lVert w \rVert \le \lVert w \rVert_A \le M \lVert (A - \lambda) w \rVert$ với $w \in D(A) \cap N^\perp$. Nếu $\lambda \in \sigma_{ess}(A)$, lấy một dãy Weyl kỳ dị $(x_n)$. Khi đó $Q x_n \to 0$, vì $Q$ có hạng hữu hạn và $x_n \rightharpoonup 0$. Vậy $w_n = x_n - Q x_n$ có $\lVert w_n \rVert \to 1$ và $(A - \lambda) w_n = (A - \lambda) x_n \to 0$, mâu thuẫn với bất đẳng thức vừa nêu.

*Chỉ số.* Với $\lambda$ thực, $\operatorname{ran}(A - \lambda)^\perp = \ker(A - \lambda)$ theo @prop:sadj-kernel-range, và ảnh đóng, nên đối chiều của nó là $\dim \ker(A - \lambda)$.
:::

::: solution exr:essp-sech-one
Với $s' = -st$ và $t' = s^2$, $u' = (s^2 + ikt + k^2) e^{ikx}$ và $u'' = (-2s^2 t + 2ik s^2 - k^2 t + ik^3) e^{ikx}$. Vậy $-u'' - 2s^2 u = (k^2 t - ik^3) e^{ikx} = k^2 u$.

Cho $a = \frac{d}{dx} + t$, nên $a^* = -\frac{d}{dx} + t$. Trên $H^2(\mathbb{R})$, $a^* a = -\frac{d^2}{dx^2} + t^2 - s^2 = H + 1$ và $a a^* = -\frac{d^2}{dx^2} + t^2 + s^2 = H_0 + 1$. Cho $H u = E u$ với $E < 0$. Nếu $a u \ne 0$ thì $a a^* (a u) = a (H + 1) u = (E + 1) a u$, nên $H_0 (a u) = E (a u)$, điều không thể xảy ra vì $H_0 \ge 0$. Vậy $a u = 0$, tức là $u' = -t u$ và $u = C \operatorname{sech} x$, và $E = -1$.

Khi $x \to \infty$, $u \approx (1 - ik) e^{ikx}$, và khi $x \to -\infty$, $u \approx -(1 + ik) e^{ikx}$. Cả hai đều là bội của $e^{ikx}$, với tỉ số $-\frac{1 - ik}{1 + ik}$ có môđun $1$. Một sóng đến từ bên trái đi qua với một sự thay đổi về pha, và không phần nào của nó quay lại.
:::

::: solution exr:essp-sech-family
Với $t^2 = 1 - s^2$, $a_n^* a_n = -\frac{d^2}{dx^2} + n^2 t^2 - n s^2 = H_n + n^2$ và $a_n a_n^* = -\frac{d^2}{dx^2} + n^2 t^2 + n s^2 = H_{n-1} + n^2$. Phương trình $f' = -n t f$ cho $f = C \operatorname{sech}^n x$, và $-f' + n t f = 0$ cho $f = C \cosh^n x$, không thuộc $L^2$. Vậy $\ker a_n = \operatorname{span} \{\operatorname{sech}^n\}$ và $\ker a_n^* = 0$.

Trường hợp $n = 0$ là $H_0$, với $\sigma_d = \emptyset$. Giả sử khẳng định đúng với $n - 1$. Cho $H_n u = E u$ với $E < 0$. Nếu $a_n u = 0$ thì $u$ là một bội của $\operatorname{sech}^n$ và $E = -n^2$. Nếu không thì $H_{n-1} (a_n u) = a_n (a_n^* a_n - n^2) u = E \, a_n u$, nên $E \in \{ -1, \ldots, -(n - 1)^2 \}$. Đảo lại, nếu $H_{n-1} w = -j^2 w$ với $j < n$ và $w \ne 0$ thì $a_n^* w \ne 0$ và $H_n (a_n^* w) = a_n^* (a_n a_n^* - n^2) w = -j^2 a_n^* w$. Với $E \ne -n^2$, $a_n$ đơn ánh trên không gian riêng của $E$, nên không gian này có số chiều nhiều nhất là $1$; với $E = -n^2$, mọi vectơ riêng nằm trong $\ker a_n$, vì $-n^2 \notin \sigma(H_{n-1})$. Vậy các trị riêng âm của $H_n$ là $-1, \ldots, -n^2$, tất cả đều đơn. $V = -n(n + 1) \operatorname{sech}^2 x$ thuộc $L^2(\mathbb{R})$, nên $\sigma_{ess}(H_n) = [0, \infty)$ theo @thm:essp-schrodinger, và phổ âm là $\sigma_d(H_n)$. Các hàm riêng là $\operatorname{sech}^n x$, $a_n^* \operatorname{sech}^{n-1} x$, $a_n^* a_{n-1}^* \operatorname{sech}^{n-2} x$, và cứ thế tiếp tục.
:::

::: solution exr:essp-step
$M_V$ bị chặn, nên nó có cận tương đối $0$ (@exr:krel-bounded), và $H = H_0 + V$ tự liên hợp trên $H^2(\mathbb{R})$. Vì $\langle u, H u \rangle = \lVert u' \rVert^2 - \int_0^\infty |u|^2 \ge -\lVert u \rVert^2$, $\sigma(H) \subset [-1, \infty)$. Với $\lambda = k^2 - 1$, lấy các $u_n$ của @ex:essp-cutoff-waves. Giá của chúng nằm trong $(0, \infty)$, nơi $V = -1$, nên $(H - \lambda) u_n = (H_0 - k^2) u_n \to 0$, và $\lambda \in \sigma_{ess}(H)$. Vậy $\sigma_{ess}(H) = [-1, \infty)$. Nếu $M_V$ compact tương đối thì phần 2 của @thm:essp-weyl sẽ cho $[0, \infty)$. Trực tiếp: $(H_0 - i) u_n \rightharpoonup 0$, nhưng $V (H_0 - i)^{-1} (H_0 - i) u_n = -u_n$ có chuẩn $1$, nên $V (H_0 - i)^{-1}$ không compact theo @prop:fred-weak-to-norm.
:::

::: solution exr:essp-jacobi-limit
$(H - H_b) u(n) = (a_n - 1) u(n + 1) + (a_{n-1} - 1) u(n - 1) + (b_n - b) u(n)$. Mỗi số hạng là một toán tử đường chéo $D$ có các phần tử dần tới $0$, nhân với một phép dịch. $D$ là giới hạn theo chuẩn của các bản cắt cụt của nó trên $|n| \le N$, có hạng hữu hạn, nên nó compact theo phần 1 của @prop:fred-ideal. Theo phần 2 của @prop:fred-ideal, $D$ nhân với một phép dịch là compact, và theo phần 1 tổng $H - H_b$ cũng vậy. Theo phần 2 của @thm:essp-weyl, $\sigma_{ess}(H) = \sigma_{ess}(H_{free}) + b = [b - 2, b + 2]$, với @exr:essp-free-band và @thm:essp-floquet-bloch.

Trên $\ell^2(\mathbb{N})$ với $\mathbb{N} = \{1, 2, \ldots\}$, viết $\ell^2(\mathbb{Z}) = \ell^2(\mathbb{N}) \oplus \ell^2(\mathbb{Z} \setminus \mathbb{N})$. Khi đó $H_{free} = H_+ \oplus H_- + F$, trong đó $F$ có hạng $2$ và đến từ liên kết giữa $0$ và $1$. Phép đối xứng $n \mapsto 1 - n$ làm cho $H_-$ tương đương unita với $H_+$, nên $[-2, 2] = \sigma_{ess}(H_+ \oplus H_+) = \sigma_{ess}(H_+)$ theo phần 2 của @prop:essp-characterization. Khi đó phần đầu của lời giải áp dụng được trên $\ell^2(\mathbb{N})$.
:::

::: solution exr:essp-kronig-limit
Tại $k = m\pi$, $f(k) = (-1)^m$. Cho $k = (m - 1)\pi + \delta$ với $0 < \delta < \pi$. Khi đó $(-1)^{m-1} f(k) = \cos\delta + \frac{\alpha}{2k} \sin\delta$, và $|f(k)| \le 1$ đòi hỏi $\frac{\alpha}{2k} \le \frac{1 - \cos\delta}{\sin\delta} = \tan\frac\delta2$. Vì $k < m\pi$, điều này cho $\delta \ge 2 \arctan \frac{\alpha}{2m\pi}$, nên $k \ge m\pi - \varepsilon_m(\alpha)$ với $\varepsilon_m(\alpha) = \pi - 2 \arctan \frac{\alpha}{2m\pi} \to 0$. Với $E \le 0$, $\Delta(E) = 2 \cosh\kappa + \frac{\alpha}{\kappa} \sinh\kappa > 2$, nên không có phổ ở đó. Vậy phổ nằm trong $\bigcup_m [(m\pi - \varepsilon_m)^2, m^2\pi^2]$. Khi $\alpha \to \infty$, bước nhảy $\alpha u(n)$ của $u'$ buộc $u(n) \to 0$ với các trạng thái có năng lượng bị chặn. Khi đó các ô $(n, n + 1)$ tách rời nhau thành các bản sao của bài toán Dirichlet trên $(0, 1)$, với các trị riêng $m^2\pi^2$, mỗi trị riêng có bội vô hạn.
:::

::: solution exr:essp-period-three
Với $w = e^{i\theta}$,
$$ H(\theta) = \begin{pmatrix} v_0 & 1 & \bar w \\ 1 & v_1 & 1 \\ w & 1 & v_2 \end{pmatrix} . $$
Trong $(H u)(3m)$, số hạng $u(3m - 1) = u(2 + 3(m - 1))$ cho $\sum_m u(2 + 3(m - 1)) e^{-im\theta} = \bar w (U u)_2$, và trong $(H u)(3m + 2)$, số hạng $u(3(m + 1))$ cho $w (U u)_0$; các số hạng khác cho các phần tử $1$ và $v_j$. Với $e_j = E - v_j$, khai triển theo hàng thứ nhất cho
$$ \det (E - H(\theta)) = e_0 (e_1 e_2 - 1) - (e_2 + w) - (\bar w + e_1) = \Delta(E) - 2 \cos\theta , $$
và $\operatorname{tr}(M_2 M_1 M_0) = e_0 e_1 e_2 - e_0 - e_1 - e_2 = \Delta(E)$. Vậy $E \in \sigma(H(\theta))$ khi và chỉ khi $\Delta(E) = 2 \cos\theta$.

Với mỗi $y \in [-2, 2]$, $\Delta(E) = y$ có ba nghiệm thực kể cả bội, là các trị riêng của một ma trận Hermite. Nếu $\Delta'(E_0) = 0$ với $|\Delta(E_0)| < 2$ thì các giá trị $y$ gần $\Delta(E_0)$ ở một phía sẽ chỉ có một nghiệm, nên $\Delta$ đơn điệu ngặt ở nơi $|\Delta| < 2$. Vậy $\{ |\Delta| \le 2 \}$ gồm ba đoạn mà trên mỗi đoạn $\Delta$ chạy giữa $\pm 2$, và hai đoạn chạm nhau đúng tại một nghiệm kép của $\Delta \mp 2$, tức là tại một trị riêng kép của $H(0)$ hoặc $H(\pi)$.

Với $v = (0, 0, c)$, $\Delta(E) = E^3 - c E^2 - 3E + c$. Với $c = 0$, $\Delta - 2 = (E + 1)^2 (E - 2)$ và $\Delta + 2 = (E - 1)^2 (E + 2)$, nên các dải chạm nhau tại $\pm 1$ và lấp đầy $[-2, 2]$. Với $H(0)$, vectơ $(1, -1, 0)$ có trị riêng $-1$, và trên không gian sinh bởi $(1, 1, 0)/\sqrt2$ và $(0, 0, 1)$, ma trận là $\begin{pmatrix} 1 & \sqrt2 \\ \sqrt2 & c \end{pmatrix}$, với các trị riêng $\frac12 (1 + c \pm \sqrt{(c - 1)^2 + 8})$. Một trong hai số này là $-1$ chỉ khi $(3 + c)^2 = (c - 1)^2 + 8$, tức là $c = 0$. Với $H(\pi)$, phép liên hợp bởi $\operatorname{diag}(1, 1, -1)$ cho các phần tử $1, -1, 1$ ngoài đường chéo; $(1, 1, 0)$ có trị riêng $1$, và phần còn lại là $\begin{pmatrix} -1 & \sqrt2 \\ \sqrt2 & c \end{pmatrix}$, có trị riêng $1$ chỉ khi $(3 - c)^2 = (c + 1)^2 + 8$, tức là $c = 0$. Vậy với $c \ne 0$, mọi trị riêng của $H(0)$ và $H(\pi)$ đều đơn, và ba dải tách nhau bởi hai khe.
:::

::: solution exr:essp-weyl-form
1. Vì $\sigma(A)$ đóng, tập của Weyl nằm trong $\sigma(A)$. Một điểm của $\sigma(A)$ ở ngoài tập này là cô lập và không phải là một trị riêng có bội vô hạn. Một điểm cô lập $\lambda$ của $\sigma(A)$ là một trị riêng, vì $E(\{\lambda\}) = E((\lambda - \varepsilon, \lambda + \varepsilon)) \ne 0$ với $\varepsilon$ nhỏ. Vậy các điểm của phổ ở ngoài tập của Weyl lập thành $\sigma_d(A)$, và tập này là $\sigma_{ess}(A)$. Một toán tử tự liên hợp compact $K$ là compact tương đối đối với $A$, và $A + K$ bị chặn và tự liên hợp, nên @thm:essp-weyl cho kết quả của Weyl.
2. $E(\Omega)$ của $D$ là phép chiếu lên bao tuyến tính đóng của các $e_j$ với $r_j \in \Omega$, nên $\sigma(D)$ là bao đóng của $\{ r_j \}$, tức là $[0, 1]$. Mọi điểm của $[0, 1]$ là giới hạn của các $r_j$ khác nó, nên $\sigma_d(D) = \emptyset$ và $\sigma_{ess}(D) = [0, 1]$. $\sigma_{ess}(M_x) = [0, 1]$ theo @exr:essp-multiplication, và $M_x$ không có trị riêng, vì $(x - \lambda) f = 0$ hầu khắp nơi buộc $f = 0$.
3. @thm:essp-weyl chỉ nói rằng hai phổ cốt yếu bằng nhau, và $\sigma_{ess}(U D U^{-1}) = [0, 1] = \sigma_{ess}(M_x)$. Nó không nói gì về các trị riêng nằm bên trong $\sigma_{ess}$, và một nhiễu loạn compact có thể tạo ra hoặc phá hủy chúng.
:::

::: solution exr:essp-kronig-wells
1. Qua một đoạn tự do có độ dài $\ell = 1 - b$, $(u, u')$ được nhân với $\begin{pmatrix} \cos k\ell & \frac{\sin k\ell}{k} \\ -k \sin k\ell & \cos k\ell \end{pmatrix}$, và qua rào thế nó được nhân với $\begin{pmatrix} \cosh \kappa b & \frac{\sinh \kappa b}{\kappa} \\ \kappa \sinh \kappa b & \cosh \kappa b \end{pmatrix}$. Vết của tích là $2 \cos k\ell \cosh \kappa b + (\frac\kappa k - \frac k\kappa) \sin k\ell \sinh \kappa b$, chính là công thức cần tìm. Vết không phụ thuộc vào chỗ bắt đầu của chu kỳ.
2. Với $V_0 = \alpha/b$, $\kappa b = (\alpha b - k^2 b^2)^{1/2} \to 0$, nên $\cosh \kappa b \to 1$ và $\frac{\sinh \kappa b}{\kappa} = b (1 + o(1))$. Khi đó $\frac{\kappa^2 - k^2}{k \kappa} \sinh \kappa b = \frac{(\kappa^2 - k^2) b}{k} (1 + o(1)) \to \frac{\alpha}{k}$, và $\Delta(E) \to 2 \cos k + \frac{\alpha}{k} \sin k$.
3. Với $E = -\kappa^2 < 0$, $u_1 = \cosh \kappa x$ và $u_2 = \frac{\sinh \kappa x}{\kappa}$, nên $\Delta = 2 \cosh\kappa + \frac\alpha\kappa \sinh\kappa$. Với $\alpha \ge 0$, $\Delta > 2$. Nói chung $\Delta - 2 = \frac{\sinh\kappa}{\kappa} (2\kappa \tanh\frac\kappa2 + \alpha)$, và $\kappa \tanh\frac\kappa2$ tăng từ $0$ tới $\infty$. Vậy với $\alpha < 0$ có đúng một $\kappa_0 > 0$ với $\Delta = 2$, $\Delta > 2$ khi $\kappa > \kappa_0$, và phổ bắt đầu tại $-\kappa_0^2$.
:::

::: solution exr:essp-box-sech
Với $h = 10^{-3}$:

| $L$ | $E_0$ | $E_1$ | $E_2$ | $E_3$ |
| --- | --- | --- | --- | --- |
| $5$ | $-3.999999993$ | $-0.998908784$ | $0.19406665$ | $0.72168811$ |
| $10$ | $-4.000000191$ | $-1.000000320$ | $0.03405031$ | $0.13509834$ |
| $20$ | $-4.000000191$ | $-1.000000369$ | $0.00720722$ | $0.02880429$ |
| $40$ | $-4.000000191$ | $-1.000000369$ | $0.00166456$ | $0.00665767$ |

Sai số của $E_0$ và $E_1$ với $L \ge 20$ là sai số của tỉ sai phân; chúng giảm $4$ lần khi $h$ giảm một nửa. Dự đoán $(\frac{m\pi}{2(L - 3/2)})^2$ là $0.20142$, $0.034151$, $0.0072094$, $0.0016646$ với $m = 1$ và $0.80568$, $0.13660$, $0.028837$, $0.0066585$ với $m = 2$, gần với $E_2$ và $E_3$ khi $L$ lớn.

Với $k > 0$, $u_k = (3t^2 - 3ikt - 1 - k^2) e^{ikx}$ là $(1 - ik)(2 - ik) e^{ikx}$ ở gần $+\infty$ và $(1 + ik)(2 + ik) e^{ikx}$ ở gần $-\infty$, sai khác $O(e^{-2|x|})$. Viết $(1 - ik)(2 - ik) = \rho e^{-i\beta}$ với $\beta = \arctan k + \arctan\frac k2$. Các nghiệm thực là $\operatorname{Re}(e^{i\gamma} u_k)$, và các điều kiện Dirichlet tại $\pm L$ cho $\cos(kL - \beta + \gamma) = 0 = \cos(-kL + \beta + \gamma)$, nên $2(kL - \beta) = m\pi$. Với $k$ nhỏ, $\beta \approx \frac32 k$, nên $k (2L - 3) \approx m\pi$.
:::

::: solution exr:essp-lean-compact
```lean
import Mathlib

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]

theorem isCompactOperator_of_sub (S T : E →L[ℂ] E) (hS : IsCompactOperator S)
    (hTS : IsCompactOperator (T - S)) : IsCompactOperator T := by
  have h := hS.add hTS
  have e : (⇑S + ⇑(T - S) : E → E) = ⇑T := by
    ext x
    simp
  rwa [e] at h

theorem isCompactOperator_sub_trans (A C D : E →L[ℂ] E)
    (hCA : IsCompactOperator (C - A)) (hDC : IsCompactOperator (D - C)) :
    IsCompactOperator (D - A) := by
  have h := hDC.add hCA
  have e : (⇑(D - C) + ⇑(C - A) : E → E) = ⇑(D - A) := by
    ext x
    simp
  rwa [e] at h
```

`IsCompactOperator` là một tính chất của hàm, nên `hS.add hTS` nói về tổng theo từng điểm $S + (T - S)$, và `simp` cho thấy hàm này là $T$. Quan hệ này phản xạ, vì $0$ compact, và đối xứng nhờ `IsCompactOperator.neg`; định lý thứ hai làm cho nó bắc cầu. Với $A$ và $C$ tự liên hợp, bị chặn và $C - A$ compact, phần 2 của @thm:essp-weyl cho $\sigma_{ess}(C) = \sigma_{ess}(A)$, nên $\sigma_{ess}$ không đổi trên mỗi lớp.

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
