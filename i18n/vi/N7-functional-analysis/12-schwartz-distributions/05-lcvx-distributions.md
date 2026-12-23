---
title: "Phân bố"
source: content/N7-functional-analysis/12-schwartz-distributions/05-lcvx-distributions.md
source_hash: "29beb8a8"
translator: agent
reviewed_by: ""
---

Các hàm, các độ đo, delta và giá trị chính của $1/x$ đều cho các ánh xạ tuyến tính trên các hàm thử, với một cận ứng với mỗi tập compact.

::: definition def:lcvx-distribution (Phân bố)
Một **phân bố Schwartz** trên $\Omega$ là một phiếm hàm tuyến tính $u$ trên $C_c^\infty(\Omega)$ với tính chất sau. Với mỗi tập compact $K \subseteq \Omega$ có một hằng số $C$ và một số nguyên $m \ge 0$ với
$$ |\langle u, \varphi \rangle| \le C \, p_m(\varphi) \qquad (\varphi \in \mathcal{D}_K) . $$ {#eq:lcvx-distribution-bound}
Ở đây $\langle u, \varphi \rangle$ là giá trị của $u$ tại $\varphi$, và $p_m$ là chuẩn @eq:lcvx-pm. Các phân bố trên $\Omega$ lập thành không gian vectơ $\mathcal{D}'(\Omega)$.
:::

::: lean def:lcvx-distribution
:::

Theo @prop:lcvx-continuity, cận này nói rằng $u$ liên tục trên mỗi không gian Fréchet $\mathcal{D}_K$. Một cách tương đương, $\langle u, \varphi_j \rangle \to \langle u, \varphi \rangle$ với mỗi dãy $\varphi_j \to \varphi$ trong $\mathcal{D}(\Omega)$. Thật vậy, nếu cận không đúng trên $K$, có các $\varphi_m \in \mathcal{D}_K$ với $|\langle u, \varphi_m \rangle| > m \, p_m(\varphi_m)$. Khi đó $\theta_m = \varphi_m / (m \, p_m(\varphi_m))$ có $p_k(\theta_m) \le 1/m$ với $k \le m$, nên $\theta_m \to 0$, trong khi $|\langle u, \theta_m \rangle| > 1$.

## Hàm và độ đo

Cho $g \in L^1_{\mathrm{loc}}(\Omega)$, tức là $g$ khả tích trên mỗi tập con compact của $\Omega$. Khi đó
$$ \langle u_g, \varphi \rangle = \int_\Omega g(x) \, \varphi(x) \, dx $$
xác định một phân bố, với $|\langle u_g, \varphi \rangle| \le \big( \int_K |g| \big) \, p_0(\varphi)$ trên $\mathcal{D}_K$. Theo mệnh đề tiếp theo, $u_g$ xác định $g$, nên ta viết $g$ thay cho $u_g$. Cho $K_j$ như trong chứng minh của @thm:lcvx-mollifier-density.

::: proposition prop:lcvx-function-determined (Phân bố xác định hàm)
Cho $g \in L^1_{\mathrm{loc}}(\Omega)$ với $\int g \varphi \, dx = 0$ với mỗi $\varphi \in C_c^\infty(\Omega)$. Khi đó $g = 0$ hầu khắp nơi. Vậy $u_{g_1} = u_{g_2}$ khi và chỉ khi $g_1 = g_2$ hầu khắp nơi.
:::

::: proof
Cố định $j$, đặt $G = g \, \mathbf{1}_{K_{j+1}}$, mở rộng bằng $0$, và cho $0 < \varepsilon \le 1/(j (j + 1))$. Với $x \in K_j$, hình cầu $B(x, \varepsilon)$ nằm trong $K_{j+1}$, và $y \mapsto \rho_\varepsilon(x - y)$ là một hàm thử trên $\Omega$. Vậy
$$ G * \rho_\varepsilon(x) = \int g(y) \, \rho_\varepsilon(x - y) \, dy = 0 . $$
Theo @prop:ldiff-approximate-identity, $G * \rho_\varepsilon(x) \to G(x) = g(x)$ với hầu khắp $x \in K_j$. Vậy $g = 0$ hầu khắp nơi trên $K_j$, và trên hợp $\Omega$ của các $K_j$.
:::

::: lean prop:lcvx-function-determined
:::

Với $a \in \Omega$, **phân bố delta Dirac** $\delta_a$ là
$$ \langle \delta_a , \varphi \rangle = \varphi(a) , $$
với $|\langle \delta_a, \varphi \rangle| \le p_0(\varphi)$. Ta viết $\delta$ thay cho $\delta_0$. Nó là độ đo Dirac của N6 tác động lên các hàm thử, và nó không phải là một hàm. Nếu $g \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ có $\int g \varphi \, dx = \varphi(0)$ với mọi $\varphi$ thì @prop:lcvx-function-determined trên $\mathbb{R}^n \setminus \{0\}$ sẽ cho $g = 0$ hầu khắp nơi, và khi đó $\psi(0) = 0$, điều này sai.

Một độ đo Radon $\mu$ trên $\Omega$ (@def:rmk-radon) cho $\langle \mu, \varphi \rangle = \int \varphi \, d\mu$, với $|\langle \mu, \varphi \rangle| \le \mu(K) \, p_0(\varphi)$. Hai độ đo Radon cho cùng một phân bố thì bằng nhau trên $C_c(\Omega)$, theo phần 3 của @thm:lcvx-mollifier-density, nên chúng bằng nhau theo @thm:rmk-riesz.

## Giá trị chính của 1/x

Hàm $1/x$ không khả tích gần $0$, nhưng tính đối xứng lẻ của nó cho một phân bố.

::: proposition prop:lcvx-principal-value (Giá trị chính của 1/x)
Cho $\varphi \in C_c^\infty(\mathbb{R})$ với giá nằm trong $[-R, R]$. Giới hạn
$$ \Big\langle \operatorname{pv} \frac{1}{x} , \varphi \Big\rangle = \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx $$ {#eq:lcvx-pv}
tồn tại, nó bằng $\int_0^\infty \frac{\varphi(x) - \varphi(-x)}{x} \, dx$, và giá trị tuyệt đối của nó không vượt quá $2 R \sup |\varphi'|$. Vậy @eq:lcvx-pv xác định một phân bố trên $\mathbb{R}$.
:::

::: proof
Phép đổi biến $x \mapsto -x$ trên $(-\infty, -\varepsilon]$ cho
$$ \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx = \int_\varepsilon^R \frac{\varphi(x) - \varphi(-x)}{x} \, dx . $$
Theo định lý giá trị trung bình, $|\varphi(x) - \varphi(-x)| \le 2 x \sup |\varphi'|$. Vậy hàm dưới dấu tích phân bị chặn bởi $2 \sup |\varphi'|$, và giới hạn tồn tại với cận đã nêu, tức là @eq:lcvx-distribution-bound với $C = 2 R$ và $m = 1$.
:::

::: lean prop:lcvx-principal-value
:::

Phân bố này là **giá trị chính của 1/x**. @fig:lcvx-principal-value minh họa ý tưởng: gần khoảng trống, các giá trị lớn ở hai bên gần như triệt tiêu nhau.

::: figure fig:lcvx-principal-value {fig=n7-lcvx-principal-value width=0.95}
Trái: đồ thị của $1/x$ sau khi bỏ khoảng $(-\varepsilon, \varepsilon)$, với $\varepsilon = 0.2$. Phải: tích $\varphi(x)/x$ với một hàm thử $\varphi$ có $\varphi(0) \ne 0$. Các diện tích tô đậm ở hai bên khoảng trống có dấu ngược nhau.
:::

## Cấp của một phân bố

Trong @eq:lcvx-distribution-bound, số nguyên $m$ có thể phụ thuộc vào $K$. Một phân bố có cấp không quá $m$ nếu cận đúng với $m$ này trên mỗi $K$, với $C$ phụ thuộc vào $K$. Khi đó **cấp của phân bố** là số $m$ nhỏ nhất như vậy, hoặc $\infty$. Giá trị chính của $1/x$ có cấp không quá $1$.

Với một tập compact $K \subseteq \Omega$ và $s > 0$ với $K_{2 s} \subseteq \Omega$, hàm $\chi = \mathbf{1}_{K_s} * \rho_s$ là một hàm thử với $0 \le \chi \le 1$, $\chi = 1$ trên $K$ và giá nằm trong $K_{2 s}$, theo phần 1 của @thm:lcvx-mollifier-density. Ta gọi nó là một hàm cắt.

::: proposition prop:lcvx-order (Phân bố cấp 0 và phân bố cấp vô hạn)
1. Phân bố của một hàm trong $L^1_{\mathrm{loc}}(\Omega)$, của một độ đo Radon, hoặc của một delta $\delta_a$ có cấp $0$.
2. Phân bố $\langle u, \varphi \rangle = \sum_{k \ge 1} \varphi^{(k)}(k)$ trên $\mathbb{R}$ có cấp vô hạn.
:::

::: proof
Phần 1 là các cận ở trên. Trong phần 2, nếu $K \subseteq [-N, N]$ thì $|\langle u, \varphi \rangle| \le N \, p_N(\varphi)$ trên $\mathcal{D}_K$. Giả sử $u$ có cấp không quá $m$, với hằng số $C$ trên $[k - 1, k + 1]$ với $k = m + 1$. Đặt $\theta(x) = \chi(x) \, x^k / k!$ với một hàm cắt $\chi$ có $\chi = 1$ gần $0$ và giá nằm trong $(-1, 1)$. Với $0 < r \le 1$, hàm thử $\varphi_r(x) = r^k \theta((x - k)/r)$ có giá nằm trong $(k - 1, k + 1)$, nên $\langle u, \varphi_r \rangle = \theta^{(k)}(0) = 1$. Các đạo hàm cấp $j \le m$ của nó là $r^{k - j} \theta^{(j)}((x - k)/r)$, nên $p_m(\varphi_r) \le r \, p_m(\theta)$. Khi đó $1 \le C r \, p_m(\theta)$ với mọi $r$, điều này sai.
:::

::: lean prop:lcvx-order
:::

## Giá của một phân bố

Một phân bố $u$ triệt tiêu trên một tập mở $V \subseteq \Omega$ nếu $\langle u, \varphi \rangle = 0$ với mỗi $\varphi$ có giá nằm trong $V$. Ta gọi là **giá của phân bố** $u$, viết là $\operatorname{supp} u$, tập đóng gồm các điểm của $\Omega$ không có lân cận mở nào mà $u$ triệt tiêu trên đó.

::: lemma lem:lcvx-local (Sự triệt tiêu có tính địa phương)
Nếu $u \in \mathcal{D}'(\Omega)$ triệt tiêu trên mỗi tập của một họ các tập mở thì nó triệt tiêu trên hợp của chúng. Nói riêng, $u$ triệt tiêu trên $\Omega \setminus \operatorname{supp} u$.
:::

::: proof
Cho $\varphi$ có giá $K$ nằm trong hợp đó. Mỗi $x \in K$ có một hình cầu $B(x, 2 r)$ nằm trong một tập của họ, và hữu hạn hình cầu $B(x_l, r_l)$ phủ $K$. Các hàm thử $\eta_l(y) = \psi((y - x_l)/r_l)$ có giá nằm trong các tập của họ, và $\eta = \sum_l \eta_l$ dương trên hợp $U$ của các hình cầu. Đặt $\varphi_l = \varphi \, \eta_l / \eta$ trên $U$ và $\varphi_l = 0$ trên $\Omega \setminus K$. Hai công thức khớp nhau trên $U \setminus K$, nên $\varphi_l$ trơn. Khi đó $\varphi = \sum_l \varphi_l$, và $\langle u, \varphi_l \rangle = 0$.
:::

::: lean lem:lcvx-local
:::

Với $g$ liên tục, @prop:lcvx-function-determined chứng tỏ rằng $u_g$ triệt tiêu trên $V$ khi và chỉ khi $g = 0$ trên $V$. Vậy $\operatorname{supp} u_g = \operatorname{supp} g$.

::: proposition prop:lcvx-point-support (Phân bố có giá tại một điểm) {lean="none: the proof needs the Taylor formula in several variables with bounds for all the derivatives of the remainder, which Mathlib does not have"}
Cho $u \in \mathcal{D}'(\mathbb{R}^n)$ với $\operatorname{supp} u \subseteq \{0\}$. Khi đó có một $m$ và các hằng số $c_\alpha$ với
$$ \langle u, \varphi \rangle = \sum_{|\alpha| \le m} c_\alpha \, \partial^\alpha \varphi(0) \qquad (\varphi \in C_c^\infty(\mathbb{R}^n)) . $$
:::

::: proof
Cho $C$ và $m$ là các hằng số của @eq:lcvx-distribution-bound với $K = \overline{B}(0, 1)$. Lấy một hàm cắt $\chi$ với $\chi = 1$ trên $B(0, \frac12)$ và giá nằm trong $K$, và $\chi_r(x) = \chi(x/r)$ với $0 < r \le 1$.

Trước hết cho $\partial^\alpha \varphi(0) = 0$ với mọi $|\alpha| \le m$. Theo @lem:lcvx-local, $\langle u, (1 - \chi_r) \varphi \rangle = 0$. Do đó $|\langle u, \varphi \rangle| = |\langle u, \chi_r \varphi \rangle| \le C \, p_m(\chi_r \varphi)$. Với $|\beta| \le m$, quy tắc Leibniz viết $\partial^\beta (\chi_r \varphi)$ thành một tổng các số hạng $\partial^{\beta - \gamma} \chi_r \, \partial^\gamma \varphi$, và chúng triệt tiêu với $|x| > r$. Ở đây $|\partial^{\beta - \gamma} \chi_r| \le r^{-|\beta - \gamma|} p_m(\chi)$. Các đạo hàm của $\partial^\gamma \varphi$ có cấp không quá $m - |\gamma|$ triệt tiêu tại $0$. Công thức Taylor cấp $m - |\gamma|$ (@thm:taylor-higher-order-rn), hoặc định lý giá trị trung bình nếu $|\gamma| = m$, cho phần thực và phần ảo cho $|\partial^\gamma \varphi(x)| \le A |x|^{m + 1 - |\gamma|}$ với $|x| \le 1$, trong đó $A$ phụ thuộc vào $n$, $m$ và $p_{m+1}(\varphi)$. Vậy mỗi số hạng không vượt quá một hằng số nhân với $r^{m + 1 - |\beta|} \le r$. Do đó $p_m(\chi_r \varphi) \to 0$ khi $r \to 0$, và $\langle u, \varphi \rangle = 0$.

Với một $\varphi$ tổng quát, áp dụng điều này cho $\varphi - \chi \sum_{|\alpha| \le m} \partial^\alpha \varphi(0) \, x^\alpha / \alpha!$. Vậy $\langle u, \varphi \rangle = \sum_{|\alpha| \le m} c_\alpha \, \partial^\alpha \varphi(0)$ với $c_\alpha = \langle u, \chi x^\alpha \rangle / \alpha!$.
:::

## Phép ghép cặp trên máy tính

Trên máy tính, ta ghép cặp bằng phép cầu phương. Với giá trị chính, ta dùng dạng đối xứng của @prop:lcvx-principal-value, dạng này không có điểm kỳ dị.

::: algorithm alg:lcvx-pairing (Ghép cặp một phân bố với một hàm thử)
1. đầu vào: một hàm thử $\varphi$ có giá nằm trong $[-R, R]$, một số $N$ các khoảng con, và một phân bố: một mật độ $g$, một khối lượng điểm $c \, \delta_a$, hoặc $\operatorname{pv} \frac{1}{x}$
2. với một khối lượng điểm, trả về $c \, \varphi(a)$
3. với một mật độ, đặt $h = 2 R / N$ và $x_i = -R + (i + \frac12) h$, rồi trả về $h \sum_{i < N} g(x_i) \varphi(x_i)$
4. với giá trị chính, đặt $h = R/N$ và $x_i = (i + \frac12) h$, rồi trả về $h \sum_{i < N} (\varphi(x_i) - \varphi(-x_i)) / x_i$
:::

```go file=examples/N7/distrib/distrib.go region=pairing
switch d.Kind {
case Point:
    return d.C * phi(d.A)
case Density:
    h := 2 * r / float64(n)
    s := 0.0
    for i := range n {
        x := -r + (float64(i)+0.5)*h
        s += d.G(x) * phi(x)
    }
    return h * s
default:
    h := r / float64(n)
    s := 0.0
    for i := range n {
        x := (float64(i) + 0.5) * h
        s += (phi(x) - phi(-x)) / x
    }
    return h * s
}
```

Ở bước 4, các trung điểm đều dương, nên thương không bao giờ được lấy tại $x = 0$.

::: check chk:lcvx-distributions
1. Ánh xạ $\varphi \mapsto \varphi'(0)^2$ có phải là một phân bố không? Còn $\varphi \mapsto \int_0^1 \varphi'(x) \, dx$?
2. Tìm giá của phân bố $\varphi \mapsto \int_0^1 \varphi(x) \, dx + \varphi(3)$.
3. Tính $\langle \operatorname{pv} \frac1x, \varphi \rangle$ với một hàm thử chẵn $\varphi$.
:::
