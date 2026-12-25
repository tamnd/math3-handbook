---
title: "Phương trình truyền nhiệt trên cả không gian"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/02-fpde-heat.md
source_hash: "94c4a4ae"
translator: agent
reviewed_by: ""
---

Ta giải $u_t = \Delta u$ trên $\mathbb{R}^n$ với $t > 0$, trong đó $u = f$ tại $t = 0$. Thừa số trong bảng là biến đổi của hàm Gauss trong @eq:ftr-gauss-kernel với $\delta = 4\pi t$.

::: definition def:fpde-heat-kernel (Nhân nhiệt)
Ta gọi là **nhân nhiệt** trên $\mathbb{R}^n$ họ các hàm
$$ K_t(x) = \frac{1}{(4\pi t)^{n/2}} \, e^{-|x|^2/(4t)} , \qquad t > 0 , \qquad \text{với } \hat K_t(\xi) = e^{-4\pi^2 t |\xi|^2} . $$ {#eq:fpde-heat-kernel}
:::

::: lean def:fpde-heat-kernel
:::

::: proposition prop:fpde-heat-good-kernel (Nhân nhiệt là một nhân tốt) {lean="none: thư viện này chỉ có việc nhân nhiệt dương và có tích phân bằng `1`, chưa có việc khối lượng của nó dồn về `0`"}
1. $K_t > 0$ và $\int_{\mathbb{R}^n} K_t = 1$ với mỗi $t > 0$.
2. Với mỗi $\delta > 0$, $\int_{|x| \ge \delta} K_t(x) \, dx \to 0$ khi $t \to 0$.
3. $K_s * K_t = K_{s + t}$ với $s, t > 0$.
4. Là một hàm của $x$ và $t > 0$, $K_t$ có đạo hàm mọi cấp, và $\partial_t K_t = \Delta K_t$.
:::

::: proof
Tích phân là $\hat K_t(0) = 1$. Trong phần 2 phép đổi biến $x = \sqrt t \, z$ cho $\int_{|z| \ge \delta/\sqrt t} K_1(z) \, dz$, đuôi của một hàm khả tích. Với phần 3, cả hai vế có biến đổi $e^{-4\pi^2 (s + t) |\xi|^2}$ theo @thm:ftr-convolution, và cả hai vế liên tục, nên @cor:ftr-injective cho đẳng thức ở mọi nơi. Với phần 4, $\partial_j^2 K_t = \big( \frac{x_j^2}{4t^2} - \frac{1}{2t} \big) K_t$, và tổng theo $j$ là $\big( \frac{|x|^2}{4t^2} - \frac{n}{2t} \big) K_t = \partial_t K_t$.
:::

@fig:fpde-heat cho thấy nhân trên đường thẳng. Độ rộng tăng như $\sqrt t$.

::: figure fig:fpde-heat {fig=n8-fpde-heat width=0.8}
Nhân nhiệt trên $\mathbb{R}$ tại các thời điểm $t = 0.01$, $0.1$ và $1$. Các chiều cao tại $0$ là $2.821$, $0.892$ và $0.282$, và mỗi diện tích là $1$.
:::

Bổ đề tiếp theo mở rộng @prop:lsp-mollify cho các nhân không có giá compact. Ở đây nó được dùng với $K = K_1$ và $\varepsilon = \sqrt t$, vì $K_t(x) = \varepsilon^{-n} K_1(x/\varepsilon)$.

::: lemma lem:fpde-means (Lấy trung bình với một nhân dương) {lean="none: Mathlib has no Lp and uniform convergence of means with a general positive kernel"}
Cho $K \ge 0$ trên $\mathbb{R}^n$ với $\int K = 1$, và cho $K_\varepsilon(x) = \varepsilon^{-n} K(x/\varepsilon)$ với $\varepsilon > 0$.

1. Cho $f \in L^p(\mathbb{R}^n)$ với $1 \le p < \infty$. Khi đó $\lVert K_\varepsilon * f \rVert_p \le \lVert f \rVert_p$, và $K_\varepsilon * f \to f$ trong $L^p$ khi $\varepsilon \to 0$.
2. Cho $f$ bị chặn và đo được. Khi đó $|K_\varepsilon * f| \le \sup |f|$. Nếu $f$ liên tục tại $x_0$, thì $(K_\varepsilon * f)(x) \to f(x_0)$ khi $(x, \varepsilon) \to (x_0, 0)$. Nếu $f$ liên tục đều, thì $K_\varepsilon * f \to f$ đều.
:::

::: proof
Phần 1. Cận là bất đẳng thức Young. Với $y = \varepsilon z$ ta được $(K_\varepsilon * f)(x) - f(x) = \int K(z) \big( f(x - \varepsilon z) - f(x) \big) \, dz$. Ở đây $K(z) \, dz$ là một độ đo xác suất, nên theo bất đẳng thức Jensen và định lý Tonelli $\lVert K_\varepsilon * f - f \rVert_p^p$ nhiều nhất là $\int K(z) \, \lVert f(\cdot - \varepsilon z) - f \rVert_p^p \, dz$. Với mỗi $z$ chuẩn dần đến $0$ (@prop:lsp-translation), và lũy thừa bậc $p$ của nó nhiều nhất là $2^p \lVert f \rVert_p^p$. Sự hội tụ bị trội kết thúc chứng minh.

Phần 2. Ta có $|(K_\varepsilon * f)(x) - f(x_0)| \le \int K(z) \, |f(x - \varepsilon z) - f(x_0)| \, dz$. Hàm dưới dấu tích phân nhiều nhất là $2 \sup |f| \, K(z)$, và với mỗi $z$ nó dần đến $0$ khi $(x, \varepsilon) \to (x_0, 0)$. Sự hội tụ bị trội áp dụng được dọc theo mọi dãy. Nếu $f$ liên tục đều, thì $\sup_x |f(x - \varepsilon z) - f(x)|$ dần đến $0$ với mỗi $z$, và cùng lập luận ấy cho khẳng định về sự hội tụ đều.
:::

## Nghiệm

Với $f \in \mathcal{S}'(\mathbb{R}^n)$ tích chập $K_t * f$ là hàm $x \mapsto f(K_t(x - \cdot))$ của Chương 8. Nếu $f \in L^p$, nó là tích phân $\int K_t(x - y) f(y) \, dy$.

::: theorem thm:fpde-heat (Phương trình truyền nhiệt trên cả không gian) {lean="none: Mathlib has no heat equation and no convolution of a tempered distribution with the heat kernel"}
Cho $f \in \mathcal{S}'(\mathbb{R}^n)$ và $u(\cdot, t) = K_t * f$ với $t > 0$.

1. Hàm $u$ có đạo hàm mọi cấp trên $\mathbb{R}^n \times (0, \infty)$, $u_t = \Delta u$, và $u(\cdot, t)$ có biến đổi $e^{-4\pi^2 t |\xi|^2} \hat f$.
2. Khi $t \to 0$, $u(\cdot, t) \to f$ trong $\mathcal{S}'(\mathbb{R}^n)$. Nếu $f \in \mathcal{S}(\mathbb{R}^n)$, thì $u(\cdot, t) \to f$ trong $\mathcal{S}(\mathbb{R}^n)$.
3. Nếu $f \in L^p(\mathbb{R}^n)$ với $1 \le p < \infty$, thì $\lVert u(\cdot, t) \rVert_p \le \lVert f \rVert_p$, và $u(\cdot, t) \to f$ trong $L^p$.
4. Nếu $f \in L^\infty(\mathbb{R}^n)$, thì $|u| \le \lVert f \rVert_\infty$, và $u(x, t) \to f(x_0)$ khi $(x, t) \to (x_0, 0)$ tại mỗi điểm $x_0$ mà $f$ liên tục. Nếu $f$ bị chặn và liên tục đều, thì $u(\cdot, t) \to f$ đều.
:::

::: proof
Kế hoạch là chuyển mọi đạo hàm trong phần 1 sang nhân, chứng minh phần 2 ở bên các tần số, và lấy các phần 3 và 4 từ bổ đề.

Phần 1. Cho $k(x, t; y) = K_t(x - y)$. Mỗi đạo hàm của $k$ theo $x$, $t$ và $y$ là một đa thức theo $x - y$ và các lũy thừa của $\frac1t$, nhân với $k$. Vậy với $(x, t)$ trong một tập compact $M \subset \mathbb{R}^n \times (0, \infty)$ nó nhiều nhất là $C_m (1 + |y|)^{-m}$, với mọi $m$. Theo công thức Taylor các tỉ sai phân của $k$ theo $x_j$ và theo $t$ dần đến các đạo hàm trong $\mathcal{S}(\mathbb{R}^n)$, xem như các hàm của $y$. Phiếm hàm $f$ liên tục trên $\mathcal{S}(\mathbb{R}^n)$. Vậy $u(x, t) = f(k(x, t; \cdot))$ có các đạo hàm riêng $f(\partial_{x_j} k)$ và $f(\partial_t k)$. Cùng bước ấy áp dụng cho các đạo hàm này, nên $u$ có đạo hàm mọi cấp. Nói riêng $u_t - \Delta u = f(\partial_t k - \Delta_x k) = 0$. Biến đổi là phần 3 của @prop:tdis-rules.

Phần 2. Cho $\psi \in \mathcal{S}(\mathbb{R}^n)$. Ta khẳng định rằng $\hat K_t \psi \to \psi$ trong $\mathcal{S}(\mathbb{R}^n)$. Với $0 < t \le 1$ ta có $|\hat K_t(\xi) - 1| \le 4\pi^2 t |\xi|^2$. Mỗi đạo hàm của $\hat K_t$ có cấp ít nhất $1$ là $t \, \hat K_t$ nhân với một đa thức theo $t$ và $\xi$. Vậy mọi đạo hàm của $\hat K_t - 1$ nhiều nhất là $t$ nhân với một lũy thừa của $1 + |\xi|$, sai khác một hằng số, và quy tắc Leibniz cho khẳng định. Với $f \in \mathcal{S}(\mathbb{R}^n)$ nó cho $\hat u(\cdot, t) = \hat K_t \hat f \to \hat f$ trong $\mathcal{S}(\mathbb{R}^n)$, và biến đổi ngược liên tục ở đó (phần 1 của @thm:ftr-inversion). Với $f \in \mathcal{S}'(\mathbb{R}^n)$ nó cho $(\hat K_t \hat f)(\psi) = \hat f(\hat K_t \psi) \to \hat f(\psi)$, và @thm:tdis-isomorphism áp dụng được.

Các phần 3 và 4 là @lem:fpde-means với $K = K_1$ và $\varepsilon = \sqrt t$. Thay đổi $f$ trên một tập có độ đo không thì không thay đổi $K_t * f$, nên $\sup |f|$ có thể được thay bằng $\lVert f \rVert_\infty$.
:::

Phần 3 sai với $p = \infty$. Mọi $u(\cdot, t)$ đều liên tục, và giới hạn đều của các hàm liên tục là liên tục. Vậy hàm chỉ thị của $[-1, 1]$ không phải là giới hạn của $u(\cdot, t)$ của nó trong $L^\infty$.

::: corollary cor:fpde-heat-smoothing (Tính làm trơn) {lean="none: Mathlib has no convolution of a tempered distribution with the heat kernel"}
Cho $t > 0$.

1. Với mọi $f \in \mathcal{S}'(\mathbb{R}^n)$, $K_t * f$ là một hàm tăng ôn hòa, có đạo hàm mọi cấp.
2. Nếu $f \in L^p(\mathbb{R}^n)$ với $1 \le p \le \infty$, thì $|(K_t * f)(x)| \le (4\pi t)^{-n/(2p)} \lVert f \rVert_p$ với mọi $x$.
3. Nếu $f \ge 0$ bị chặn hoặc khả tích và không bằng $0$ hầu khắp nơi, thì $(K_t * f)(x) > 0$ với mọi $x$.
:::

::: proof
Phần 1 là @prop:tdis-convolution-smooth. Với phần 2 cho $q$ là số mũ liên hợp của $p$. Nếu $q < \infty$, thì $\int K_t^q \le (\sup K_t)^{q - 1} \int K_t = (4\pi t)^{-n(q - 1)/2}$. Vậy $\lVert K_t \rVert_q \le (4\pi t)^{-n/(2p)}$, cả với $q = \infty$, và bất đẳng thức Hölder kết thúc chứng minh. Trong phần 3 hàm dưới dấu tích phân $K_t(x - y) f(y)$ dương trên một tập có độ đo dương.
:::

::: example ex:fpde-heat-box (Một đoạn nóng)
Cho $f = \mathbf{1}_{[-1, 1]}$ trên đường thẳng. Khi đó
$$ u(x, t) = \int_{-1}^{1} K_t(x - y) \, dy = \frac{1}{\sqrt \pi} \int_{(x - 1)/(2\sqrt t)}^{(x + 1)/(2\sqrt t)} e^{-s^2} \, ds . $$
Tại mép $x = 1$ giới hạn khi $t \to 0$ là $\frac12$, trung bình của hai phía. Tại tâm, $u(0, 0.1) = 0.975$ và $u(0, 1) = 0.520$. Tại $x = 3$ và $t = 0.01$ nhiệt độ vào khoảng $10^{-45}$, nhưng không phải $0$: nhiệt không có tốc độ lớn nhất. @fig:fpde-heat-solution cho thấy các đường cong.
:::

::: figure fig:fpde-heat-solution {fig=n8-fpde-heat-solution width=0.8}
Nhiệt độ bắt đầu là hàm chỉ thị của $[-1, 1]$ (nét mảnh), tại $t = 0.01$, $0.1$ và $1$. Các giá trị tại $x = 0$ là $1.000$, $0.975$ và $0.520$. Mọi đường cong có diện tích $2$.
:::

## Tính duy nhất

::: proposition prop:fpde-heat-uniqueness (Tính duy nhất với độ tăng đa thức) {lean="none: Mathlib has no heat equation and no uniqueness for it"}
Cho $T > 0$, và cho $u$ liên tục trên $\mathbb{R}^n \times [0, T]$. Cho $u_t$ và các đạo hàm của $u$ theo $x$ đến cấp $2$ liên tục trên $\mathbb{R}^n \times (0, T)$, với $u_t = \Delta u$ ở đó. Giả sử
$$ |u(x, t)| \le C (1 + |x|)^N \qquad \text{với mọi } x \in \mathbb{R}^n , \ 0 \le t \le T . $$ {#eq:fpde-growth}
Khi đó $u(\cdot, t) = K_t * f$ với $0 < t \le T$, trong đó $f = u(\cdot, 0)$.
:::

::: proof
Kế hoạch là chuyển sang các biến đổi, và thử chúng với một nghiệm đi ngược thời gian.

Cho $u(t)$ là phân bố ôn hòa $\psi \mapsto \int u(x, t) \psi(x) \, dx$. Theo @eq:fpde-growth chúng tạo thành một họ bị chặn trên $[0, T]$, và $t \mapsto u(t)(\psi)$ liên tục theo sự hội tụ bị trội.

Trước hết cho $\psi \in C_c^\infty(\mathbb{R}^n)$. Với $0 < t < T$ ta lấy đạo hàm dưới dấu tích phân và tích phân từng phần: $\frac{d}{dt} u(t)(\psi) = \int \Delta u \, \psi \, dx = u(t)(\Delta \psi)$. Vậy $u(t)(\psi) = u(0)(\psi) + \int_0^t u(s)(\Delta \psi) \, ds$ với $0 \le t \le T$. Cả hai vế bị chặn bởi một hằng số nhân với một $q_m(\psi)$ nào đó, và $C_c^\infty(\mathbb{R}^n)$ trù mật trong $\mathcal{S}(\mathbb{R}^n)$ (@lem:tdis-dense). Do đó công thức đúng với mọi $\psi \in \mathcal{S}(\mathbb{R}^n)$, và công thức cho đạo hàm cũng vậy. Với các biến đổi nó nói rằng $\hat u'(t) = -4\pi^2 |\xi|^2 \, \hat u(t)$.

Bây giờ cho $\chi \in C_c^\infty(\mathbb{R}^n)$ và $\varphi_t = e^{4\pi^2 t |\xi|^2} \chi$. Thừa số tăng nhanh, nhưng $\chi$ có giá compact, nên $\varphi_t \in C_c^\infty(\mathbb{R}^n)$ và $\varphi_t' = 4\pi^2 |\xi|^2 \varphi_t$. Theo @lem:fpde-product đạo hàm của $\hat u(t)(\varphi_t)$ trên $(0, T)$ là $\hat u(t)(-4\pi^2 |\xi|^2 \varphi_t + \varphi_t') = 0$. Hàm này cũng liên tục tại $0$ và $T$: trong $\hat u(t)(\varphi_t - \varphi_s) + (\hat u(t) - \hat u(s))(\varphi_s)$ cả hai số hạng dần đến $0$ khi $t \to s$, vì họ bị chặn. Vậy $\hat u(t)(\varphi_t) = \hat f(\chi)$. Với $t$ cho trước, mọi $\theta \in C_c^\infty(\mathbb{R}^n)$ là $\varphi_t$ với cách chọn $\chi = e^{-4\pi^2 t |\xi|^2} \theta$. Vậy $\hat u(t) = e^{-4\pi^2 t |\xi|^2} \hat f$ trên $C_c^\infty(\mathbb{R}^n)$, và theo tính trù mật trên $\mathcal{S}(\mathbb{R}^n)$. Do đó $u(\cdot, t) = K_t * f$ xem như các phân bố. Cả hai là các hàm liên tục, nên chúng bằng nhau ở mọi nơi.
:::

Không có một cận như @eq:fpde-growth, tính duy nhất sai. Tychonoff tìm ra một hàm $u$ trên $\mathbb{R} \times \mathbb{R}$ có đạo hàm mọi cấp sao cho $u_t = u_{xx}$, $u = 0$ với $t \le 0$, và $u \ne 0$ tại một số điểm có $t > 0$ [@tychonoff1935b]. Theo mệnh đề nó không thỏa mãn cận nào có dạng @eq:fpde-growth. Ta phát biểu điều này không kèm chứng minh; @exr:fpde-tychonoff dẫn đến một chứng minh, và N9 trình bày chứng minh đầy đủ. Cùng bài báo ấy chứng tỏ rằng trên đường thẳng một cận $|u(x, t)| \le C e^{a x^2}$ với $0 \le t \le T$, với $a$ và $T$ bất kỳ, vẫn cho tính duy nhất.

## Chương trình

Trên máy tính ta dùng một khoảng lớn $[-\frac L2, \frac L2)$ và $N$ mẫu. Biến đổi rời rạc (@def:fagr-fourier) coi hàm là có chu kỳ $L$, nên các tần số của nó là các bội của $\frac1L$.

::: algorithm alg:fpde-heat (Phương trình truyền nhiệt trên một khoảng lớn)
1. đầu vào: $N$ mẫu $f_j = f(x_j)$ với $x_j = -\frac L2 + \frac{jL}{N}$, $N$ là một lũy thừa của $2$, và một thời gian $t > 0$
2. $c \leftarrow$ biến đổi nhanh của $f_0, \dots, f_{N - 1}$
3. với $k = 0, \dots, N - 1$: $\xi \leftarrow \frac kL$ nếu $k \le \frac N2$, ngược lại $\frac{k - N}{L}$; $c_k \leftarrow e^{-4\pi^2 t \xi^2} c_k$
4. trả về biến đổi nhanh ngược của $c$
:::

```go file=examples/N8/pde/pde.go region=heat
c := Forward(f)
for k := range c {
    xi := Freq(k, len(c), length)
    c[k] *= complex(math.Exp(-4*math.Pi*math.Pi*t*xi*xi), 0)
}
u := Backward(c)
```

Chương trình giải phương trình cho hàm có chu kỳ $L$ bằng $f$ trên khoảng ấy. Nếu $f$ gần $0$ ở ngoài khoảng, hàm này gần như là $\sum_m f(x + mL)$, và sai số là lượng nhiệt đi vào từ các bản sao lân cận của $f$. @exr:fpde-heat-compute đo nó.

::: check chk:fpde-heat
1. Cho $f = K_1$. Tìm $K_t * f$ mà không dùng tích phân.
2. Cho $f(x) = x^2$ trên đường thẳng. Chứng tỏ rằng $u = x^2 + 2t$ là nghiệm của phương trình truyền nhiệt. Vì sao nó là $K_t * f$?
3. Bản thân $K_t$ dần đến $\delta$ theo nghĩa nào khi $t \to 0$? Đây có phải là sự hội tụ trong $L^1$ không?
:::
