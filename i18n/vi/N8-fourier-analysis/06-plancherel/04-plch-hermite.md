---
title: "Các hàm Hermite"
source: content/N8-fourier-analysis/06-plancherel/04-plch-hermite.md
source_hash: "39a72c4f"
translator: agent
reviewed_by: ""
---

Mục 6.2 tìm ra rằng $e^{-\pi x^2}$ và $x e^{-\pi x^2}$ là các vectơ riêng của phép biến đổi, với các trị riêng $1$ và $-i$. Mục này tìm một hệ trực chuẩn đầy đủ gồm các vectơ riêng. Khi đó $\mathcal{F}$ tác động lên $L^2(\mathbb{R})$ như một ma trận đường chéo với các phần tử $1, -i, -1, i$, lặp lại.

## Các đa thức Hermite

Các đa thức Hermite được cho bởi công thức Rodrigues
$$ H_n(y) = (-1)^n e^{y^2} \frac{d^n}{dy^n} e^{-y^2} , \qquad n \ge 0 . $$ {#eq:plch-rodrigues}
Lấy đạo hàm $(-1)^n \frac{d^n}{dy^n} e^{-y^2} = H_n(y) e^{-y^2}$ thêm một lần và nhân với $-e^{y^2}$. Điều này cho
$$ H_{n+1}(y) = 2y H_n(y) - H_n'(y) . $$ {#eq:plch-hermite-step}
Theo quy nạp, $H_n$ là một đa thức thực bậc $n$ có hệ số đầu $2^n$, và $H_n(-y) = (-1)^n H_n(y)$. Năm đa thức đầu là
$$ H_0 = 1 , \quad H_1 = 2y , \quad H_2 = 4y^2 - 2 , \quad H_3 = 8y^3 - 12y , \quad H_4 = 16y^4 - 48y^2 + 12 . $$

Ta cũng cần $H_n' = 2n H_{n-1}$ với $n \ge 1$. Nó đúng với $n = 1$. Giả sử nó đúng với một $n \ge 1$ nào đó. Lấy đạo hàm @eq:plch-hermite-step và dùng @eq:plch-hermite-step tại $n - 1$,
$$ H_{n+1}' = 2H_n + 2y H_n' - H_n'' = 2H_n + 2n \big( 2y H_{n-1} - H_{n-1}' \big) = 2(n+1) H_n . $$
Vậy nó đúng với mọi $n \ge 1$, và @eq:plch-hermite-step trở thành hệ thức truy hồi ba số hạng
$$ H_{n+1}(y) = 2y H_n(y) - 2n H_{n-1}(y) . $$ {#eq:plch-hermite-recurrence}

::: definition def:plch-hermite (Các hàm Hermite)
Với $n \ge 0$, **hàm Hermite** thứ $n$ là
$$ h_n(x) = H_n(\sqrt{2\pi} \, x) \, e^{-\pi x^2} . $$
:::

::: lean def:plch-hermite
:::

Mỗi $h_n$ là một đa thức nhân với một hàm Gauss, nên nó nằm trong $\mathcal{S}(\mathbb{R})$. Với $y = \sqrt{2\pi} \, x$ ta có $\pi x^2 = \frac{y^2}{2}$, nên $h_n(x) = H_n(y) e^{-y^2/2}$, và $h_0(x) = e^{-\pi x^2}$.

## Tính trực giao và phép biến đổi

Cho $m \le n$. Đổi biến $y = \sqrt{2\pi} \, x$, thay @eq:plch-rodrigues cho $H_n$, và lấy tích phân từng phần $n$ lần. Các số hạng biên là các đa thức nhân với $e^{-y^2}$, chúng triệt tiêu tại $\pm\infty$. Vậy
$$ \langle h_m, h_n \rangle = \frac{1}{\sqrt{2\pi}} \int H_m(y) H_n(y) e^{-y^2} \, dy = \frac{1}{\sqrt{2\pi}} \int \Big( \frac{d^n}{dy^n} H_m(y) \Big) e^{-y^2} \, dy . $$
Với $m < n$ đạo hàm cấp $n$ của $H_m$ bằng $0$. Với $m = n$ nó là hằng số $2^n n!$, và $\int e^{-y^2} dy = \sqrt{\pi}$. Do đó các $h_n$ trực giao, với
$$ \lVert h_n \rVert_2^2 = 2^{n - 1/2} \, n! , \qquad e_n = \frac{h_n}{\lVert h_n \rVert_2} . $$ {#eq:plch-hermite-norm}
@fig:plch-hermite vẽ $e_0$ đến $e_4$.

Tính chất vectơ riêng đến từ một toán tử nâng chỉ số. Với $g \in \mathcal{S}(\mathbb{R})$ đặt $C g(x) = x g(x) - \frac{1}{2\pi} g'(x)$. Theo các quy tắc cho đạo hàm và mômen trong @prop:ftr-derivative, biến đổi của $g'$ là $2\pi i \xi \hat g$, và biến đổi của $x g$ là $\frac{i}{2\pi} \hat g'$. Do đó
$$ \widehat{C g}(\xi) = \frac{i}{2\pi} \hat g'(\xi) - i \xi \hat g(\xi) = -i \, C \hat g(\xi) . $$ {#eq:plch-ladder}

::: proposition prop:plch-hermite-transform (Biến đổi của các hàm Hermite) {lean="none: Mathlib has no Hermite functions"}
Với mọi $n \ge 0$, $\hat h_n = (-i)^n h_n$.
:::

::: proof
Với $y = \sqrt{2\pi} \, x$ ta có $\frac{1}{2\pi} \frac{d}{dx} = \frac{1}{\sqrt{2\pi}} \frac{d}{dy}$, nên $C = \frac{1}{\sqrt{2\pi}} (y - \frac{d}{dy})$. Theo @eq:plch-hermite-step,
$$ C h_n = \frac{1}{\sqrt{2\pi}} \big( 2y H_n(y) - H_n'(y) \big) e^{-y^2/2} = \frac{1}{\sqrt{2\pi}} \, h_{n+1} . $$
Ta dùng quy nạp theo $n$. Với $n = 0$, $\hat h_0 = h_0$ là biến đổi của hàm Gauss. Nếu $\hat h_n = (-i)^n h_n$, thì theo @eq:plch-ladder
$$ \hat h_{n+1} = \sqrt{2\pi} \, \widehat{C h_n} = -i \sqrt{2\pi} \, C \hat h_n = (-i)^{n+1} \sqrt{2\pi} \, C h_n = (-i)^{n+1} h_{n+1} . $$
:::

::: figure fig:plch-hermite {fig=n8-plch-hermite width=0.95}
Các hàm Hermite chuẩn hóa $e_0, \dots, e_4$ trên $[-3, 3]$. Hàm $e_n$ có $n$ không điểm và cùng tính chẵn lẻ với $n$. Tại $0$ các hàm chẵn nhận các giá trị $1.1892$, $-0.8409$ và $0.7282$.
:::

::: theorem thm:plch-hermite-basis (Cơ sở Hermite) {lean="none: Mathlib has no Hermite functions and no Hermite basis of L2 of the line"}
Các hàm $e_0, e_1, e_2, \dots$ tạo thành một [[complete-orthonormal-system|hệ trực chuẩn đầy đủ]] của $L^2(\mathbb{R})$.
:::

::: proof
Chúng trực chuẩn theo @eq:plch-hermite-norm. Cho $f \in L^2(\mathbb{R})$ với $\langle h_n, f \rangle = 0$ cho mọi $n$. Vì $H_n$ có bậc $n$ và hệ số đầu $2^n$, mỗi lũy thừa $x^k$ là một tổ hợp của $H_0(\sqrt{2\pi} x), \dots, H_k(\sqrt{2\pi} x)$. Vậy $\int x^k \varphi(x) \, dx = 0$ với mọi $k \ge 0$, trong đó $\varphi(x) = f(x) e^{-\pi x^2}$.

Cố định $\xi$. Các tổng riêng của $e^{-2\pi i x \xi} = \sum_k \frac{(-2\pi i x \xi)^k}{k!}$ bị chặn bởi $e^{2\pi |x \xi|}$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \int |f(x)| e^{-\pi x^2 + 2\pi |x \xi|} \, dx \le \lVert f \rVert_2 \Big( \int e^{-2\pi x^2 + 4\pi |x \xi|} \, dx \Big)^{1/2} < \infty . $$
Vậy sự hội tụ bị trội cho phép ta lấy tích phân chuỗi theo từng số hạng, và $\hat \varphi(\xi) = \sum_k \frac{(-2\pi i \xi)^k}{k!} \int x^k \varphi(x) \, dx = 0$. Hàm $\varphi$ khả tích, nên $\varphi = 0$ hầu khắp nơi theo @cor:ftr-injective. Do đó $f = 0$ hầu khắp nơi, và hệ đầy đủ theo @def:hilb-complete-system.
:::

::: corollary cor:plch-eigenvalues (Phép biến đổi là đường chéo) {lean="none: Mathlib has no Hermite basis and no spectral decomposition of the transform"}
Với $f \in L^2(\mathbb{R})$,
$$ \mathcal{F} f = \sum_{n=0}^{\infty} (-i)^n \langle e_n, f \rangle \, e_n . $$
Các trị riêng của $\mathcal{F}$ là $1, -i, -1, i$ (@fig:plch-eigenvalues). Không gian riêng của $(-i)^k$ là bao đóng của không gian sinh bởi các $e_n$ với $n \equiv k \pmod 4$, và $L^2(\mathbb{R})$ là tổng trực giao của bốn không gian riêng. Hơn nữa $\mathcal{F}^4 = I$, và $\mathcal{F}^2 f(x) = f(-x)$.
:::

::: proof
Theo @thm:hilb-parseval, $f = \sum \langle e_n, f \rangle e_n$. Áp dụng ánh xạ tuyến tính liên tục $\mathcal{F}$ và @prop:plch-hermite-transform. Khi đó $\langle e_n, \mathcal{F} f \rangle = (-i)^n \langle e_n, f \rangle$. Nếu $\mathcal{F} f = \lambda f$ với $f \ne 0$, chọn $n$ với $\langle e_n, f \rangle \ne 0$; so sánh các hệ số cho $\lambda = (-i)^n$. Mỗi giá trị trong bốn giá trị đều đạt được, bởi $e_0, e_1, e_2, e_3$. Và $\mathcal{F} f = (-i)^k f$ khi và chỉ khi $\langle e_n, f \rangle = 0$ với mọi $n \not\equiv k \pmod 4$. Vì $(-i)^{4n} = 1$, $\mathcal{F}^4 f = f$. Cuối cùng $(-i)^{2n} = (-1)^n$ và $e_n(-x) = (-1)^n e_n(x)$, nên $\mathcal{F}^2 f = \sum \langle e_n, f \rangle e_n(-x) = f(-x)$.
:::

::: figure fig:plch-eigenvalues {fig=n8-plch-eigenvalues width=0.6}
Bốn trị riêng $1, -i, -1, i$ của $\mathcal{F}$ trên đường tròn đơn vị, mỗi trị riêng cùng các hàm Hermite trong không gian riêng của nó. Phép biến đổi quay mỗi $e_n$ một góc $-\frac{n\pi}{2}$.
:::

Theo @exr:plch-oscillator các $h_n$ cũng là các hàm riêng của dao động tử điều hòa $-\frac{d^2}{dx^2} + 4\pi^2 x^2$, vốn giao hoán với $\mathcal{F}$.

## Tính các hàm Hermite

Với $n$ và $|y|$ lớn, đa thức $H_n(y)$ tràn số trong số học dấu phẩy động còn $e^{-y^2/2}$ tràn dưới, nên không thể lập tích của chúng, ngay cả nơi $e_n$ có độ lớn vừa phải. Thay vào đó, chia @eq:plch-hermite-recurrence cho $(2^{n+1} (n+1)!)^{1/2}$. Với $u_n = H_n(y) e^{-y^2/2} / (2^n n!)^{1/2}$ nó trở thành
$$ u_{n+1} = \sqrt{\tfrac{2}{n+1}} \, y \, u_n - \sqrt{\tfrac{n}{n+1}} \, u_{n-1} , \qquad e_n(x) = 2^{1/4} \, u_n(\sqrt{2\pi} \, x) , $$
theo @eq:plch-hermite-norm. Các số $u_n$ giữ độ lớn vừa phải.

::: algorithm alg:plch-hermite (Các hàm Hermite bằng hệ thức truy hồi chuẩn hóa)
1. đầu vào: số $n \ge 1$ các hàm và một điểm $x$
2. đặt $y = \sqrt{2\pi} \, x$, $u_{-1} = 0$ và $u_0 = e^{-y^2/2}$
3. với $k = 0, \dots, n-2$, đặt $u_{k+1} = \sqrt{2/(k+1)} \, y \, u_k - \sqrt{k/(k+1)} \, u_{k-1}$
4. trả về $e_k(x) = 2^{1/4} u_k$ với $k = 0, \dots, n-1$
:::

```go file=examples/N8/plancherel/plancherel.go region=hermite
y := math.Sqrt(2*math.Pi) * x
prev, cur := 0.0, math.Exp(-y*y/2)
for k := 0; k < n; k++ {
    e[k] = math.Pow(2, 0.25) * cur
    next := math.Sqrt(2/float64(k+1))*y*cur - math.Sqrt(float64(k)/float64(k+1))*prev
    prev, cur = cur, next
}
```

Bài tập tính toán dùng thuật toán này để kiểm tra tính trực chuẩn và @prop:plch-hermite-transform cho $20$ hàm đầu tiên.

::: check chk:plch-hermite
1. Tính $H_2$ từ $H_1$ bằng @eq:plch-hermite-step, và $H_3$ bằng @eq:plch-hermite-recurrence.
2. $\lVert h_2 \rVert_2^2$ bằng bao nhiêu?
3. Cho $f = e_1 + e_3$. Tính $\mathcal{F} f$, và quyết định xem $f$ có là một vectơ riêng không.
:::
