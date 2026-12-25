---
title: "Hàm thử"
source: content/N7-functional-analysis/12-schwartz-distributions/04-lcvx-test-functions.md
source_hash: "77862952"
translator: agent
reviewed_by: ""
---

Một phân bố tác động lên các hàm trơn triệt tiêu ngoài một tập compact. Mục này dựng các hàm đó và chứng tỏ rằng chúng xấp xỉ được các hàm khả tích và các hàm liên tục.

## Hàm bướu

Một hàm giải tích triệt tiêu trên một khoảng thì triệt tiêu ở mọi nơi, nên một hàm trơn khác không có giá compact không phải là hàm giải tích. Hàm $e^{-1/t}$ cho một hàm như vậy.

::: proposition prop:lcvx-bump (Hàm bướu)
Đặt $h(t) = e^{-1/t}$ với $t > 0$ và $h(t) = 0$ với $t \le 0$.

1. Hàm $h$ có đạo hàm mọi cấp trên $\mathbb{R}$. Với $t > 0$, $h^{(k)}(t) = P_k(1/t) \, e^{-1/t}$ với một đa thức $P_k$ bậc $2 k$, và $h^{(k)}(t) = 0$ với $t \le 0$.
2. Hàm $\psi(x) = h(1 - |x|^2)$ trên $\mathbb{R}^n$ có đạo hàm mọi cấp. Nó dương với $|x| < 1$, bằng $0$ với $|x| \ge 1$, và $\psi(0) = 1/e$.
:::

::: proof
Phần 1. Đặt $P_0 = 1$ và $P_{k+1}(s) = s^2 \big( P_k(s) - P_k'(s) \big)$. Với $s = 1/t$ và $ds/dt = -s^2$, đạo hàm của $P_k(s) e^{-s}$ là $-s^2 (P_k'(s) - P_k(s)) e^{-s} = P_{k+1}(s) e^{-s}$. Vậy công thức đúng trên $t > 0$ theo quy nạp. Tại $t = 0$, giả sử $h^{(k)}(0) = 0$. Tỉ sai phân bên phải là $h^{(k)}(t)/t = s P_k(s) e^{-s} \to 0$ khi $s \to \infty$, và tỉ sai phân bên trái là $0$. Vậy $h^{(k+1)}(0) = 0$.

Phần 2 suy ra từ quy tắc dây chuyền, và từ việc $h(t) > 0$ khi và chỉ khi $t > 0$.
:::

::: lean prop:lcvx-bump
:::

Trên $\mathbb{R}$, $\psi(x) = e^{-1/(1 - x^2)}$ với $|x| < 1$. Gần $0$, $\psi(x) = e^{-1} e^{-x^2 - x^4 - \cdots}$, nên $\psi'(0) = 0$ và $\psi''(0) = -2/e$. @fig:lcvx-bump cho thấy $\psi$ và hai đạo hàm đầu của nó.

::: figure fig:lcvx-bump {fig=n7-lcvx-bump width=0.95}
Hàm bướu $\psi$ trên $\mathbb{R}$, đạo hàm cấp một và đạo hàm cấp hai của nó, trên $[-1.2, 1.2]$. Cả ba triệt tiêu ngoài $[-1, 1]$.
:::

Hàm $\psi((x - a)/r)$ dương đúng trên hình cầu $B(a, r)$.

## Không gian các hàm thử

Giá $\operatorname{supp} f$ của một hàm liên tục $f$ trên $\Omega$ là bao đóng trong $\Omega$ của tập nơi $f \ne 0$, như trong G1.

::: definition def:lcvx-test-function (Hàm thử)
Một **hàm trơn có giá compact** trên $\Omega$ là một hàm $\varphi \in C^\infty(\Omega)$ có giá là một tập con compact của $\Omega$. Các hàm này lập thành không gian $C_c^\infty(\Omega)$. Với một tập compact $K \subseteq \Omega$, $\mathcal{D}_K$ là không gian con gồm các $\varphi$ với $\operatorname{supp} \varphi \subseteq K$, với các chuẩn
$$ p_m(\varphi) = \max_{|\alpha| \le m} \sup_{x \in \Omega} |\partial^\alpha \varphi(x)| \qquad (m = 0, 1, 2, \ldots) . $$ {#eq:lcvx-pm}
Ta gọi là **không gian các hàm thử** $\mathcal{D}(\Omega)$ không gian $C_c^\infty(\Omega)$ với sự hội tụ sau. Một dãy $\varphi_j \to \varphi$ trong $\mathcal{D}(\Omega)$ nếu có một tập compact $K \subseteq \Omega$ với $\operatorname{supp} \varphi_j \subseteq K$ với mọi $j$, và $\partial^\alpha \varphi_j \to \partial^\alpha \varphi$ đều với mỗi đa chỉ số $\alpha$.
:::

::: lean def:lcvx-test-function
:::

Vậy $\varphi_j \to \varphi$ trong $\mathcal{D}(\Omega)$ khi và chỉ khi mọi $\varphi_j$ và $\varphi$ nằm trong cùng một $\mathcal{D}_K$ và hội tụ theo tôpô của nó. Mỗi $\mathcal{D}_K$ là một không gian Fréchet, theo chứng minh của @exr:lcvx-smooth-complete với các đạo hàm riêng.

Chẳng hạn, $\frac1j \psi \to 0$ trong $\mathcal{D}(\mathbb{R})$. Các hàm $\theta_j(x) = \psi(x - j)$ tiến tới $0$ tại mỗi $x$, nhưng chúng không hội tụ trong $\mathcal{D}(\mathbb{R})$, vì các giá $[j - 1, j + 1]$ không cùng nằm trong một tập compact nào.

## Không có chuẩn nào cho sự hội tụ

Ví dụ thứ hai cho thấy vì sao $\mathcal{D}(\Omega)$ không có chuẩn. Cho $\lVert \cdot \rVert$ là một chuẩn bất kỳ trên $C_c^\infty(\Omega)$. Chọn các điểm $x_k \in \Omega$ rời khỏi mọi tập con compact của $\Omega$, và các bán kính $r_k > 0$ với $\overline{B}(x_k, r_k) \subseteq \Omega$. Đặt $\psi_k(x) = \psi((x - x_k)/r_k)$, và đặt
$$ \theta_k = \frac{1}{k \, \lVert \psi_k \rVert} \, \psi_k . $$
Khi đó $\lVert \theta_k \rVert = 1/k \to 0$. Nhưng $\theta_k(x_k) > 0$, nên các giá của $\theta_k$ không cùng nằm trong một tập con compact nào của $\Omega$, và $\theta_k$ không hội tụ tới $0$ trong $\mathcal{D}(\Omega)$. Vậy sự hội tụ trong $\mathcal{D}(\Omega)$ không phải là sự hội tụ của một chuẩn nào.

Schwartz đã cho $\mathcal{D}(\Omega)$ một tôpô lồi địa phương có các dãy hội tụ là đúng các dãy của @def:lcvx-test-function, và tôpô đó không được cho bởi một mêtric nào [@rudin1991]. Chương này chỉ dùng các dãy.

## Hàm làm trơn

Đặt $\rho = \psi / \int \psi$ trên $\mathbb{R}^n$, và $\rho_\varepsilon(x) = \varepsilon^{-n} \rho(x/\varepsilon)$. Khi đó $\rho_\varepsilon \ge 0$, $\rho_\varepsilon = 0$ với $|x| \ge \varepsilon$, và $\int \rho_\varepsilon = 1$. Đây là hàm làm trơn của N6 (@def:lsp-mollifier), ở đây viết là $\rho_\varepsilon$ vì $\varphi$ là một hàm thử. Với một tập $A$, cho $A_\varepsilon$ là tập các điểm có khoảng cách không quá $\varepsilon$ đến $A$.

::: theorem thm:lcvx-mollifier-density (Hàm làm trơn và tính trù mật)
1. Cho $g$ khả tích trên mỗi tập con compact của $\mathbb{R}^n$. Khi đó $g * \rho_\varepsilon \in C^\infty(\mathbb{R}^n)$ và $\partial^\alpha (g * \rho_\varepsilon) = g * \partial^\alpha \rho_\varepsilon$. Nếu $g = 0$ hầu khắp nơi ngoài một tập $A$ thì $g * \rho_\varepsilon = 0$ ngoài $A_\varepsilon$.
2. Cho $\varphi$ là hàm liên tục có giá compact trong $\mathbb{R}^n$. Khi đó $\varphi * \rho_\varepsilon \to \varphi$ đều khi $\varepsilon \to 0$. Nếu $\varphi \in C_c^\infty(\mathbb{R}^n)$ thì $\partial^\alpha (\varphi * \rho_\varepsilon) \to \partial^\alpha \varphi$ đều với mỗi $\alpha$, nên $\varphi * \rho_\varepsilon \to \varphi$ trong $\mathcal{D}(\mathbb{R}^n)$.
3. Cho $1 \le p < \infty$. Khi đó $C_c^\infty(\Omega)$ trù mật trong $L^p(\Omega)$. Mỗi hàm liên tục có giá compact trong $\Omega$ là một giới hạn đều của các hàm trong $C_c^\infty(\Omega)$ có giá nằm trong cùng một tập con compact của $\Omega$.
:::

::: proof
Phần 1. Lấy đạo hàm của $\int g(y) \, \rho_\varepsilon(x - y) \, dy$ dưới dấu tích phân (@thm:mct-parameter-derivative), như sau @prop:lsp-mollify. Gần $x_0$, cận là $|g(y)| \sup |\partial_j \rho_\varepsilon|$ trên $|y - x_0| \le \varepsilon + 1$. Nếu $x \notin A_\varepsilon$ thì $\rho_\varepsilon(x - y) = 0$ với $y \in A$.

Phần 2. Vì $\int \rho_\varepsilon = 1$,
$$ |\varphi * \rho_\varepsilon(x) - \varphi(x)| \le \int |\varphi(x - y) - \varphi(x)| \, \rho_\varepsilon(y) \, dy \le \sup_{|y| \le \varepsilon, \ z \in \mathbb{R}^n} |\varphi(z - y) - \varphi(z)| , $$
và nó tiến tới $0$ vì $\varphi$ liên tục đều. Với $\varphi$ trơn, lấy đạo hàm của $\int \varphi(x - y) \, \rho_\varepsilon(y) \, dy$ cho $\partial^\alpha (\varphi * \rho_\varepsilon) = (\partial^\alpha \varphi) * \rho_\varepsilon \to \partial^\alpha \varphi$ đều. Với $\varepsilon \le 1$, mọi giá nằm trong $(\operatorname{supp} \varphi)_1$.

Phần 3. N6 đã chứng minh tính trù mật với $\Omega = \mathbb{R}^n$ bằng @thm:lsp-dense. Với $\Omega$ tổng quát, cho $K_j$ là tập các $x \in \Omega$ với $|x| \le j$ và khoảng cách ít nhất $1/j$ đến $\mathbb{R}^n \setminus \Omega$; với $\Omega = \mathbb{R}^n$, $K_j$ là hình cầu $|x| \le j$. Các $K_j$ là compact, chúng tăng, và hợp của chúng là $\Omega$. Cho $f \in L^p(\Omega)$ và $\eta > 0$. Theo hội tụ bị trội, $g = f \mathbf{1}_{K_j}$ có $\lVert f - g \rVert_p < \eta$ với một $j$ nào đó. Theo phần 1 và @prop:lsp-mollify, với $\varepsilon < 1/(2 j)$ đủ nhỏ, hàm $g * \rho_\varepsilon$ trơn với giá nằm trong $(K_j)_\varepsilon \subseteq \Omega$, và $\lVert g * \rho_\varepsilon - g \rVert_p < \eta$. Với $\varphi$ liên tục có giá compact $K \subseteq \Omega$, lấy $\varepsilon$ nhỏ hơn một nửa khoảng cách từ $K$ đến $\mathbb{R}^n \setminus \Omega$ ($\varepsilon$ tùy ý nếu $\Omega = \mathbb{R}^n$), và dùng phần 2.
:::

::: lean thm:lcvx-mollifier-density
:::

@fig:lcvx-mollifier minh họa phần 1 cho một hàm bậc thang với ba bước nhảy. Mỗi hàm được làm trơn chỉ khác hàm bậc thang trong phạm vi $\varepsilon$ quanh các bước nhảy.

::: figure fig:lcvx-mollifier {fig=n7-lcvx-mollifier width=0.95}
Hàm bậc thang bằng $1$ trên $[-1, 0)$, bằng $2$ trên $[0, 1)$ và bằng $0$ ở nơi khác, cùng các bản làm trơn $g * \rho_\varepsilon$ của nó với $\varepsilon = 0.5$, $0.2$ và $0.05$.
:::

Trên máy tính, một hàm là một danh sách các mẫu trên một lưới, và hàm làm trơn trở thành một danh sách các trọng số có tổng $1$.

::: algorithm alg:lcvx-mollify (Làm trơn một hàm đã lấy mẫu)
1. đầu vào: các mẫu $g_i$ của một hàm tại các điểm $a + i h$ với $0 \le i < N$, và một độ rộng $\varepsilon \ge h$
2. đặt $M = \lfloor \varepsilon / h \rfloor$, và đặt $w_m = \psi(m h / \varepsilon)$ với $|m| \le M$
3. chia mỗi $w_m$ cho $\sum_m w_m$, để các trọng số có tổng $1$
4. với mỗi $i$, đặt $s_i = \sum_{|m| \le M} w_m \, g_{i - m}$, trong đó $g_{i - m} = 0$ ngoài lưới
5. trả về các mẫu $s_i$
:::

```go file=examples/N7/distrib/distrib.go region=mollify
m := int(eps / h)
w := make([]float64, 2*m+1)
sum := 0.0
for k := -m; k <= m; k++ {
    w[k+m] = Bump(float64(k) * h / eps)
    sum += w[k+m]
}
s := make([]float64, len(g))
for i := range g {
    for k := -m; k <= m; k++ {
        if j := i - k; j >= 0 && j < len(g) {
            s[i] += w[k+m] / sum * g[j]
        }
    }
}
return s
```

Bước 3 là dạng rời rạc của $\int \rho_\varepsilon = 1$.

::: check chk:lcvx-test-functions
1. Tính $P_1$ và $P_2$ trong @prop:lcvx-bump.
2. Dãy $\varphi_j(x) = \psi(x) \sin(j x)/j$ có hội tụ trong $\mathcal{D}(\mathbb{R})$ không? Dãy $\varphi_j(x) = \psi(x) \sin(j x)/j^5$ thì sao?
3. Cho một hàm thử trên $\mathbb{R}$ dương đúng trên $(0, 1) \cup (2, 3)$.
:::
