---
title: "Nguyên lý min-max"
source: content/N7-functional-analysis/10-compact-spectral-theorem/03-cst-min-max.md
source_hash: "0137e06d"
translator: agent
reviewed_by: ""
---

Với một ma trận đối xứng, trị riêng lớn nhất là giá trị lớn nhất của [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh), và định lý của Courant và Fischer cho mỗi trị riêng như một giá trị lớn nhất của các giá trị nhỏ nhất (@thm:man-courant-fischer). Cả hai sự kiện đều đúng cho các trị riêng dương của một toán tử tự liên hợp compact, và chúng cho các cận dưới từ các hàm thử.

Trong mục này $T \in B(H)$ là compact và tự liên hợp, và thương Rayleigh của nó là
$$ R_T(x) = \frac{\langle x, T x \rangle}{\langle x, x \rangle} , \qquad x \ne 0 . $$
Thương này là số thực. Ta liệt kê các trị riêng dương của $T$ theo thứ tự giảm dần, mỗi trị riêng lặp lại đúng bằng số chiều của không gian riêng của nó, thành $\mu_1^+ \ge \mu_2^+ \ge \cdots > 0$, với các vectơ riêng trực chuẩn $e_1^+, e_2^+, \ldots$. Chúng nằm trong số các $\mu_n$ của @thm:cst-spectral. Với $K$, mọi trị riêng đều dương, và $\mu_n^+ = \mu_n = 1/(n^2 \pi^2)$.

## Trị riêng lớn nhất

::: proposition prop:cst-rayleigh-bound (Thương Rayleigh và trị riêng lớn nhất)
Cho $T \in B(H)$ là compact và tự liên hợp, và giả sử $T$ có một trị riêng dương. Khi đó $R_T(x) \le \mu_1^+$ với mỗi $x \ne 0$, và dấu bằng xảy ra khi $x$ là một vectơ riêng ứng với $\mu_1^+$. Vậy $\mu_1^+$ là giá trị lớn nhất của $R_T$.
:::

::: proof
Cho $x \ne 0$. Theo @eq:cst-expansion, $\langle x, T x \rangle = \sum_n \mu_n |\langle e_n, x \rangle|^2$. Bỏ đi các số hạng với $\mu_n < 0$, và chặn mỗi $\mu_n > 0$ bởi $\mu_1^+$. Khi đó bất đẳng thức Bessel cho $\langle x, T x \rangle \le \mu_1^+ \sum_n |\langle e_n, x \rangle|^2 \le \mu_1^+ \lVert x \rVert^2$. Với $T x = \mu_1^+ x$, thương bằng $\mu_1^+$.
:::

::: lean prop:cst-rayleigh-bound
:::

Vậy mỗi vectơ thử cho một cận dưới của $\mu_1^+$. Với $K$, lấy $f(x) = x (1 - x)$. Khi đó $K f$ là nghiệm của $-u'' = x - x^2$ với $u(0) = u(1) = 0$, nên
$$ K f(x) = \frac{x - 2 x^3 + x^4}{12} , \qquad \langle f, f \rangle = \frac{1}{30} , \qquad \langle f, K f \rangle = \frac{17}{5040} . $$
Do đó $R_K(f) = 17/168 = 0.1011905$, trong khi $\mu_1 = 1/\pi^2 = 0.1013212$. Cận này thấp hơn $0.13$ phần trăm, vì $f$ nằm gần vectơ riêng $e_1 = \sqrt2 \sin(\pi x)$. @fig:cst-rayleigh so sánh hai hàm này.

::: figure fig:cst-rayleigh {fig=n7-cst-rayleigh width=0.6}
Hàm thử $4 x (1 - x)$ (nét liền) và hàm riêng thứ nhất $\sin(\pi x)$ của $K$ (nét đứt), được co giãn để trùng nhau tại $x = \frac12$. Hai đường cong chênh nhau nhiều nhất $0.06$, và $4 x (1 - x)$ nằm phía trên $\sin(\pi x)$.
:::

## Nguyên lý min-max

Trị riêng thứ hai là giá trị lớn nhất của $R_T$ trên các vectơ trực giao với $e_1^+$, nhưng điều này cần đến $e_1^+$. Dạng của Courant và Fischer không cần vectơ riêng nào.

::: theorem thm:cst-min-max (Nguyên lý min-max)
Cho $T \in B(H)$ là compact và tự liên hợp, cho $n \ge 1$, và giả sử $T$ có ít nhất $n$ trị riêng dương, tính cả bội. Khi đó
$$ \mu_n^+ = \max_{\dim E = n} \; \min_{x \in E, \, x \ne 0} R_T(x) , $$ {#eq:cst-min-max}
trong đó $E$ chạy trên các không gian con của $H$ có số chiều $n$. Giá trị lớn nhất đạt được tại bao tuyến tính của $e_1^+, \dots, e_n^+$.
:::

::: lean thm:cst-min-max
:::

@exr:cst-min-max-proof cho chứng minh, theo hướng của @thm:man-courant-fischer, với @eq:cst-expansion thay cho cơ sở vectơ riêng của $\mathbb{C}^n$. Định lý này được gọi là **nguyên lý min-max cho toán tử compact**. Áp dụng cho $-T$, nó cho các trị riêng âm theo cùng cách đó.

## Các cận Rayleigh-Ritz

Ta giới hạn các không gian con $E$ của @eq:cst-min-max vào các không gian con của một không gian cố định $E_m$ có số chiều $m$. Giá trị lớn nhất chỉ có thể giảm. Trên $E_m$, bài toán là một bài toán cho một ma trận đối xứng cỡ $m \times m$, và kết quả là một cận dưới cho mỗi trị riêng trong $m$ trị riêng đầu tiên.

::: algorithm alg:cst-rayleigh-ritz (Các cận Rayleigh-Ritz)
Cho $\varphi_1, \dots, \varphi_m$ là một cơ sở của $E_m$. Lập ma trận Gram $G_{ij} = \langle \varphi_i, \varphi_j \rangle$ và ma trận $A_{ij} = \langle \varphi_i, T \varphi_j \rangle$. Phân tích $G = L L^{\mathsf T}$ bằng phương pháp Cholesky, và tìm các trị riêng $\rho_1 \ge \cdots \ge \rho_m$ của ma trận đối xứng $C = L^{-1} A L^{-\mathsf T}$. Nếu $T$ có ít nhất $j$ trị riêng dương và $\rho_j > 0$, thì $\rho_j \le \mu_j^+$.

```go file=examples/N7/compactspec/compactspec.go region=rayleigh-ritz
g := make([][]float64, m)
a := make([][]float64, m)
for i := range m {
    g[i] = make([]float64, m)
    a[i] = make([]float64, m)
    for j := range m {
        g[i][j] = integral(phi[i], phi[j])
        a[i][j] = integral(phi[i], applyK(phi[j]))
    }
}
l := cholesky(g)
c := lowerSolve(l, transpose(lowerSolve(l, a)))
vals, _ := Jacobi(c)
```
:::

Cận này đúng vì lý do sau. Với $x = \sum_i c_i \varphi_i$, thương Rayleigh là $R_T(x) = c^{\mathsf T} A c / c^{\mathsf T} G c$, và với $d = L^{\mathsf T} c$ nó bằng $d^{\mathsf T} C d / d^{\mathsf T} d$. Theo @thm:man-courant-fischer cho $C$, $\rho_j$ là giá trị lớn nhất của giá trị nhỏ nhất của $R_T$ trên các không gian con $j$ chiều của $E_m$. Các không gian con này nằm trong số các không gian con trong @eq:cst-min-max, nên $\rho_j \le \mu_j^+$.

Với $K$, chương trình dùng các đa thức $\varphi_j = x^j (1 - x)$, $j = 1, \dots, m$. Khi đó $K \varphi_j$ là một đa thức, và các phần tử của $G$ và $A$ là các tích phân chính xác của đa thức. Với $m = 1$, cận lại là $17/168$. Với $m = 4$, chương trình cho các giá trị sau.

| $j$ | $\rho_j$ với $m = 4$ | $\mu_j = 1/(j^2 \pi^2)$ |
|---|---|---|
| 1 | 0.101321135 | 0.101321184 |
| 2 | 0.025328922 | 0.025330296 |
| 3 | 0.010800077 | 0.011257909 |
| 4 | 0.005806609 | 0.006332574 |

Mỗi $\rho_j$ đều nhỏ hơn $\mu_j$. Cận thứ nhất đúng tới sáu chữ số (sai số $5 \cdot 10^{-8}$), và các cận kém dần khi $j$ tăng, vì các đa thức bậc thấp không thể bám theo các không điểm của $\sin(j \pi x)$.

Các trị riêng của $C$ được tính bằng phương pháp Jacobi của A1 (@alg:jacobi-eigen).

::: algorithm alg:cst-jacobi (Phương pháp Jacobi)
Với mỗi vị trí $p < q$ có $b_{pq} \ne 0$, đặt $\theta = (b_{qq} - b_{pp}) / (2 b_{pq})$, cho $t$ là nghiệm có môđun nhỏ hơn của $t^2 + 2 \theta t - 1 = 0$, và đặt $c = 1/\sqrt{t^2 + 1}$ và $s = t c$. Thay $B$ bởi $J^{\mathsf T} B J$ và $W$ bởi $W J$, trong đó $J$ là phép quay theo $c$ và $s$ trong mặt phẳng của các tọa độ $p$ và $q$, và $W$ ban đầu là ma trận đơn vị. Lặp lại các lượt quét cho tới khi các phần tử ngoài đường chéo không đáng kể.

```go file=examples/N7/compactspec/compactspec.go region=jacobi
theta := (b[q][q] - b[p][p]) / (2 * b[p][q])
t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
if theta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
s := t * c
rotate(b, v, p, q, c, s)
```
:::

::: check chk:cst-min-max
1. Tính $R_K(f)$ với $f = 1$. Nó có phải là một cận dưới của $1/\pi^2$ không, và nó tốt đến mức nào?
2. Cho $T$ là toán tử đường chéo $T x = (x_1, -x_2/2, x_3/3, -x_4/4, \ldots)$ trên $\ell^2$, với $T e_k = (-1)^{k+1} e_k / k$. Tìm $\mu_1^+$ và $\mu_2^+$.
3. Vì sao cận Rayleigh-Ritz $\rho_1$ không bao giờ giảm khi $E_m$ lớn lên?
:::
