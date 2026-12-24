---
title: "Nghiệm cơ bản"
source: content/N7-functional-analysis/12-schwartz-distributions/07-lcvx-fundamental.md
source_hash: "2a0bf820"
translator: agent
reviewed_by: ""
---

Cho $L = \sum_{|\alpha| \le k} a_\alpha \partial^\alpha$ là một toán tử vi phân trên $\mathbb{R}^n$ với hệ số hằng $a_\alpha \in \mathbb{C}$. Để giải $L u = f$ với nhiều vế phải $f$, chỉ cần giải nó một lần, với $f = \delta$.

::: definition def:lcvx-fundamental (Nghiệm cơ bản)
Một **nghiệm cơ bản của toán tử vi phân** $L$ với hệ số hằng trên $\mathbb{R}^n$ là một phân bố $E \in \mathcal{D}'(\mathbb{R}^n)$ với $L E = \delta$.
:::

::: lean def:lcvx-fundamental
:::

Theo @prop:lcvx-heaviside, $H$ là một nghiệm cơ bản của $d/dx$, và $\frac12 |x|$ là một nghiệm cơ bản của $d^2/dx^2$. Nếu $L h = 0$ thì $E + h$ là một nghiệm cơ bản khác, chẳng hạn $\frac12 |x| + a x + b$ với $d^2/dx^2$.

## Toán tử Laplace trong mặt phẳng và trong không gian

Đặt $\Delta = \partial_1^2 + \dots + \partial_n^2$. Với một hàm đối xứng qua tâm $e(r)$ với $r = |x|$, $\Delta e = e'' + e'/r$ trong mặt phẳng và $e'' + 2 e'/r$ trong không gian. Vậy $\log |x|$ trên $\mathbb{R}^2$ và $1/|x|$ trên $\mathbb{R}^3$ điều hòa bên ngoài $0$. Cả hai khả tích địa phương, vì trong tọa độ cực $\int_0^1 r |\log r| \, dr$ và $\int_0^1 r^2 \, r^{-1} \, dr$ hữu hạn. Delta đến từ các số hạng biên của Green và Gauss tại $0$. @fig:lcvx-fundamental cho thấy hai hàm này.

::: figure fig:lcvx-fundamental {fig=n7-lcvx-fundamental width=0.95}
Trái: các đường mức của $E_2(x) = \frac{1}{2 \pi} \log |x|$ trong mặt phẳng, là các đường tròn tâm $0$. Phải: $E_2$ và $E_3(x) = -\frac{1}{4 \pi |x|}$ dọc theo một đường thẳng qua $0$, với $|x| \le 2$. Cả hai tiến tới $-\infty$ tại $0$, $E_3$ nhanh hơn.
:::

::: theorem thm:lcvx-fundamental-laplace (Các nghiệm cơ bản của toán tử Laplace) {lean="none: Mathlib has no Green formula for the region outside a ball"}
1. Trên $\mathbb{R}^2$, $E_2(x) = \frac{1}{2 \pi} \log |x|$ thỏa mãn $\Delta E_2 = \delta$.
2. Trên $\mathbb{R}^3$, $E_3(x) = - \frac{1}{4 \pi |x|}$ thỏa mãn $\Delta E_3 = \delta$.
:::

::: proof
Phần 1. Cho $\varphi$ có giá nằm trong $B(0, R)$. Theo hội tụ bị trội,
$$ \langle \Delta E_2, \varphi \rangle = \int E_2 \, \Delta \varphi \, dx = \lim_{\varepsilon \to 0} \iint_{D_\varepsilon} E_2 \, \Delta \varphi \, dA , $$
trong đó $D_\varepsilon$ là hình vành khăn $\varepsilon \le |x| \le R$. Viết $E = E_2$ và $x = (x_1, x_2)$, và đặt
$$ P = - (E \, \partial_2 \varphi - \varphi \, \partial_2 E) , \qquad Q = E \, \partial_1 \varphi - \varphi \, \partial_1 E . $$
Khi đó $\partial_1 Q - \partial_2 P = E \Delta \varphi - \varphi \Delta E = E \Delta \varphi$ trên $D_\varepsilon$. Áp dụng @thm:green-general với đường tròn ngoài đi ngược chiều kim đồng hồ và đường tròn trong đi cùng chiều kim đồng hồ. Trên đường tròn ngoài, $\varphi = 0$ cùng với các đạo hàm của nó. Trên đường tròn $(\varepsilon \cos t, \varepsilon \sin t)$, $P \, dx_1 + Q \, dx_2 = (E \, \partial_r \varphi - \varphi \, \partial_r E) \, \varepsilon \, dt$, trong đó $\partial_r$ là đạo hàm dọc theo $x/|x|$. Vậy
$$ \iint_{D_\varepsilon} E \, \Delta \varphi \, dA = - \int_0^{2 \pi} \Big( \frac{\log \varepsilon}{2 \pi} \partial_r \varphi - \frac{\varphi}{2 \pi \varepsilon} \Big) \varepsilon \, dt . $$
Phần đầu không vượt quá $\varepsilon |\log \varepsilon| \sup |\nabla \varphi| \to 0$. Phần sau là trung bình của $\varphi$ trên đường tròn, và nó tiến tới $\varphi(0)$.

Phần 2. Cho $S_\varepsilon$ là vỏ cầu $\varepsilon \le |x| \le R$ trong $\mathbb{R}^3$, $E = E_3$, và $\mathbf{F} = E \nabla \varphi - \varphi \nabla E$. Khi đó $\operatorname{div} \mathbf{F} = E \Delta \varphi$ trên $S_\varepsilon$, và theo @thm:gauss-general, $\iiint_{S_\varepsilon} E \Delta \varphi \, dV$ là thông lượng của $\mathbf{F}$ ra khỏi $S_\varepsilon$. Trên mặt cầu trong, pháp tuyến hướng ra ngoài là $- x/\varepsilon$, $E = -1/(4 \pi \varepsilon)$ và $\partial_r E = 1/(4 \pi \varepsilon^2)$. Vậy thông lượng là
$$ \iint_{|x| = \varepsilon} \Big( \frac{1}{4 \pi \varepsilon} \partial_r \varphi + \frac{\varphi}{4 \pi \varepsilon^2} \Big) \, dS . $$
Phần đầu không vượt quá $\varepsilon \sup |\nabla \varphi|$, và phần sau là trung bình của $\varphi$ trên mặt cầu, nó tiến tới $\varphi(0)$.
:::

Không kể dấu, các hằng số là nghịch đảo của độ dài đường tròn đơn vị và của diện tích mặt cầu đơn vị. @exr:lcvx-heat xét toán tử nhiệt.

## Tích chập và nghiệm của Lu = f

Với $u \in \mathcal{D}'(\mathbb{R}^n)$ và $f \in C_c^\infty(\mathbb{R}^n)$, tích chập là hàm
$$ (u * f)(x) = \langle u , f(x - \cdot) \rangle , $$
trong đó $f(x - \cdot)$ là hàm thử $y \mapsto f(x - y)$. Với $u = u_g$, nó là tích chập $g * f$ của N6, và $\delta * f = f$.

::: proposition prop:lcvx-solve (Giải Lu = f) {lean="none: Mathlib has no convolution of a distribution and a test function"}
Cho $u \in \mathcal{D}'(\mathbb{R}^n)$ và $f \in C_c^\infty(\mathbb{R}^n)$.

1. Hàm $u * f$ trơn, và $\partial^\alpha (u * f) = u * \partial^\alpha f = (\partial^\alpha u) * f$.
2. Nếu $E$ là một nghiệm cơ bản của $L$ thì $L (E * f) = f$.
:::

::: proof
Phần 1. Cố định $x$ và một vectơ đơn vị $e_j$, và đặt $\theta_t(y) = (f(x + t e_j - y) - f(x - y))/t$ với $0 < |t| \le 1$. Các hàm này có giá nằm trong cùng một tập compact, và theo định lý giá trị trung bình $\partial^\beta \theta_t \to \partial^\beta [(\partial_j f)(x - \cdot)]$ đều. Vậy $\theta_t \to (\partial_j f)(x - \cdot)$ trong $\mathcal{D}(\mathbb{R}^n)$, và $\partial_j (u * f)(x) = (u * \partial_j f)(x)$. Theo cùng cách đó, $u * f$ liên tục, và quy nạp cho mọi đạo hàm. Vì $(\partial_j f)(x - y) = - \partial_{y_j} [f(x - y)]$, ta cũng có $u * \partial_j f = (\partial_j u) * f$.

Phần 2. Theo phần 1, $L (E * f) = (L E) * f = \delta * f = f$.
:::

Với $n = 2$ và $f \in C_c^\infty(\mathbb{R}^2)$, điều này nói rằng
$$ u(x) = \frac{1}{2 \pi} \int_{\mathbb{R}^2} \log |x - y| \, f(y) \, dy $$ {#eq:lcvx-log-potential}
giải $\Delta u = f$. Mỗi nghiệm khác sai khác nó một hàm điều hòa.

Có phải mọi toán tử với hệ số hằng đều có nghiệm cơ bản? Malgrange và Ehrenpreis đã trả lời là có, độc lập với nhau [@malgrange1956; @ehrenpreis1954].

::: theorem thm:lcvx-malgrange-ehrenpreis (Malgrange-Ehrenpreis) {lean="none: Mathlib has no theorem on fundamental solutions of operators with constant coefficients"}
Mỗi toán tử vi phân $L \ne 0$ với hệ số hằng trên $\mathbb{R}^n$ có một nghiệm cơ bản.
:::

Các chứng minh dùng biến đổi Fourier của N8 và định lý Hahn-Banach. @exr:lcvx-malgrange1956 xét các toán tử vi phân thường.

## Phương trình Poisson trên một lưới

Ta kiểm tra @eq:lcvx-log-potential trên máy tính bằng cách so với phương trình sai phân năm điểm.

::: algorithm alg:lcvx-poisson (Giải phương trình Poisson bằng tích chập)
1. đầu vào: $f$ có giá nằm trong hình vuông $[-1, 1]^2$ và một số chẵn $N$; đặt $h = 2/N$, và cho $y_{i j}$ là tâm của $N^2$ ô cạnh $h$ trong hình vuông
2. với mỗi nút $x$ của lưới bước $h$ trên $[-2, 2]^2$, đặt $u(x) = \frac{h^2}{2 \pi} \sum_{i, j} f(y_{i j}) \log |x - y_{i j}|$
3. tìm $v$ trên cùng các nút đó với $v = u$ trên biên của $[-2, 2]^2$ và, tại mỗi nút trong, $v(x + h e_1) + v(x - h e_1) + v(x + h e_2) + v(x - h e_2) - 4 v(x) = h^2 f(x)$, bằng phương pháp giảm dư liên tiếp
4. trả về $\max |u - v|$ trên các nút
:::

```go file=examples/N7/distrib/distrib.go region=poisson
u := make([][]float64, m+1)
for a := range m + 1 {
    u[a] = make([]float64, m+1)
    for b := range m + 1 {
        x1, x2 := -2+float64(a)*h, -2+float64(b)*h
        s := 0.0
        for i := range n {
            for j := range n {
                y1, y2 := -1+(float64(i)+0.5)*h, -1+(float64(j)+0.5)*h
                s += f(y1, y2) * math.Log(math.Hypot(x1-y1, x2-y2))
            }
        }
        u[a][b] = h * h / (2 * math.Pi) * s
    }
}
```

Các nút không bao giờ là tâm của ô, nên lôgarit hữu hạn. Phép kiểm thử của gói chạy thuật toán với $f(x) = \psi(|x|)$. Hiệu là $6.37 \times 10^{-4}$ với $N = 16$ và $1.69 \times 10^{-4}$ với $N = 32$. Nó giảm theo hệ số $3.78$, gần $4$, như với một phương pháp cấp $2$.

::: check chk:lcvx-fundamental
1. Chứng tỏ rằng $\frac12 \operatorname{sign} x$ là một nghiệm cơ bản của $d/dx$. Những hàm $c H + d$ nào với các hằng số $c$ và $d$ cũng vậy?
2. Kiểm tra rằng $\Delta \log |x| = 0$ trên $\mathbb{R}^2 \setminus \{0\}$ trong các tọa độ $x$ và $y$.
3. Với $f \in C_c^\infty(\mathbb{R})$, viết $H * f$ dưới dạng một tích phân, và kiểm tra rằng đạo hàm của nó là $f$.
:::
