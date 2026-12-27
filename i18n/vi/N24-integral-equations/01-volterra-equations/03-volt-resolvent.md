---
title: "Nhân giải"
source: content/N24-integral-equations/01-volterra-equations/03-volt-resolvent.md
source_hash: "2bbbb563"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ liên tục trên $\Delta$, và $M$ là giá trị lớn nhất của $|k|$. Với $g \in C[0, T]$, phương trình $u = g + Ku$ có đúng một nghiệm trong $C[0, T]$. Đó là @thm:cmap-volterra, và chứng minh của định lý ấy không thay đổi đối với giá trị phức. Bây giờ ta muốn có một nhân chung cho ra nghiệm ứng với mọi $g$, và muốn có tính duy nhất trong $L^1(0, T)$.

Thay $u = g + Ku$ vào chính vế phải của phương trình này. Ta được $u = g + Kg + K^2 u$, rồi $u = g + Kg + K^2 g + K^3 u$. Vậy ta cần các lũy thừa của $K$.

## Nhân lặp

Với các hàm liên tục $a$ và $b$ trên $\Delta$, đặt
$$ (a \circ b)(t, s) = \int_s^t a(t, x) \, b(x, s) \, dx . $$ {#eq:volt-composition}

::: lemma lem:volt-composition (Hợp thành của các nhân) {lean="none: Mathlib không có hợp thành của các nhân trên một tam giác"}
Cho $a, b, c$ liên tục trên $\Delta$, và cho $A, B$ là các toán tử với các nhân $a, b$. Khi đó $a \circ b$ liên tục trên $\Delta$, ta có $(a \circ b) \circ c = a \circ (b \circ c)$, và $AB$ là toán tử với nhân $a \circ b$ trên $L^1(0, T)$. Một toán tử với nhân liên tục ánh xạ $L^1(0, T)$ vào $C[0, T]$.
:::

::: proof
Với $x = s + (t - s) \tau$,
$$ (a \circ b)(t, s) = (t - s) \int_0^1 a \big( t, s + (t - s) \tau \big) \, b \big( s + (t - s) \tau, s \big) \, d\tau . $$
Hàm dưới dấu tích phân liên tục trên tập compact $\Delta \times [0, 1]$, nên hàm này liên tục đều, và tích phân là một hàm liên tục của $(t, s)$.

Đối với khẳng định thứ hai, cả hai vế tại $(t, s)$ đều là tích phân của $a(t, x) b(x, y) c(y, s)$ trên tam giác $s \le y \le x \le t$, theo định lý Fubini. Tương tự, với $u \in L^1(0, T)$,
$$ (ABu)(t) = \int_0^t a(t, x) \int_0^x b(x, s) u(s) \, ds \, dx = \int_0^t \Big( \int_s^t a(t, x) b(x, s) \, dx \Big) u(s) \, ds , $$
vì giá trị tuyệt đối của hàm dưới dấu tích phân không vượt quá một hằng số nhân với $|u(s)|$ trên tam giác bị chặn $0 \le s \le x \le t$.

Đối với khẳng định cuối, cho $t' \to t$. Các hàm $s \mapsto a(t', s) u(s) \mathbf{1}_{\{s < t'\}}$ hội tụ tới $a(t, s) u(s) \mathbf{1}_{\{s < t\}}$ với mỗi $s \ne t$, và bị chặn bởi một hằng số nhân với $|u|$. Vậy $(Au)(t') \to (Au)(t)$ theo định lý hội tụ bị trội.
:::

::: definition def:volt-iterated (Nhân lặp) {lean="none: Mathlib không có tên cho các nhân này"}
**Các nhân lặp** của $k$ là $k_1 = k$ và $k_{n+1} = k \circ k_n$ với $n \ge 1$.
:::

Theo @lem:volt-composition, $k_n$ là nhân của $K^n$, và ta cũng có $k_{n+1} = k_n \circ k$.

::: theorem thm:volt-resolvent (Nhân giải) {lean="none: Mathlib không có phương trình Volterra"}
Cho $k$ liên tục trên $\Delta$ với $|k| \le M$.

1. Với $(t, s) \in \Delta$ và $n \ge 1$,
$$ |k_n(t, s)| \le \frac{M^n (t - s)^{n-1}}{(n - 1)!} . $$ {#eq:volt-iterated-bound}
Chuỗi $r = \sum_{n=1}^\infty k_n$ hội tụ đều trên $\Delta$, tổng $r$ của chuỗi liên tục, ta có $|r(t, s)| \le M e^{M(t - s)}$, và
$$ r = k + k \circ r = k + r \circ k . $$ {#eq:volt-resolvent}
2. Cho $g \in C[0, T]$. Phương trình $u = g + Ku$ có đúng một nghiệm trong $C[0, T]$, và nghiệm đó là
$$ u(t) = g(t) + \int_0^t r(t, s) \, g(s) \, ds . $$ {#eq:volt-solution}
3. Cho $g \in L^1(0, T)$. Phương trình $u = g + Ku$, hiểu là một phương trình trong $L^1(0, T)$, có đúng một nghiệm trong $L^1(0, T)$. Nghiệm này được cho bởi @eq:volt-solution với hầu khắp $t$.
4. Hàm $r$ là hàm liên tục duy nhất trên $\Delta$ thỏa mãn $r = k + k \circ r$.
:::

::: proof
*Phần 1.* Cận đúng với $n = 1$. Nếu cận đúng với $n$, thì
$$ |k_{n+1}(t, s)| \le \int_s^t M \cdot \frac{M^n (x - s)^{n-1}}{(n-1)!} \, dx = \frac{M^{n+1} (t - s)^n}{n!} . $$
Vậy $|k_n| \le M^n T^{n-1} / (n-1)!$ trên $\Delta$. Các số này có tổng hữu hạn, nên chuỗi hội tụ đều. Tổng của chuỗi liên tục, và tổng của các cận @eq:volt-iterated-bound là $M e^{M(t-s)}$. Nhờ sự hội tụ đều, ta có thể lấy tích phân từng số hạng:
$$ k \circ r = \sum_{n=1}^\infty k \circ k_n = \sum_{n=1}^\infty k_{n+1} = r - k , $$
và tương tự $r \circ k = \sum k_n \circ k = r - k$.

*Phần 2 và phần 3.* Gọi $R$ là toán tử với nhân $r$. Trên $L^1(0, T)$, các toán tử $K$ và $R$ bị chặn, vì nhân của chúng bị chặn. Theo @lem:volt-composition, @eq:volt-resolvent nói rằng $R = K + KR = K + RK$. Vậy
$$ (I - K)(I + R) = I + R - K - KR = I , \qquad (I + R)(I - K) = I + R - K - RK = I $$
trên $L^1(0, T)$. Do đó $I - K$ là một song ánh của $L^1(0, T)$, và nghịch đảo của nó là $I + R$. Đó là phần 3. Nếu $g$ liên tục, thì $u = g + Rg$ liên tục theo @lem:volt-composition. Hai nghiệm trong $C[0, T]$ là hai nghiệm trong $L^1(0, T)$, nên chúng bằng nhau hầu khắp nơi, và do đó bằng nhau khắp nơi. Đó là phần 2.

*Phần 4.* Cho $r'$ liên tục với $r' = k + k \circ r'$, và cố định $s \in [0, T)$. Hàm $d(t) = r'(t, s) - r(t, s)$ thỏa mãn $d(t) = \int_s^t k(t, x) d(x) \, dx$ với $s \le t \le T$. Đây là một phương trình Volterra với $g = 0$ trên $[s, T]$ thay cho $[0, T]$, nên $d = 0$ theo phần 2. Tại điểm còn lại $(T, T)$ ta có $r' = r$ do tính liên tục.
:::

::: definition def:volt-resolvent (Nhân giải) {lean="none: Mathlib không có phương trình Volterra"}
Hàm $r$ của @thm:volt-resolvent là **nhân giải** của $k$.
:::

Định lý đúng với $k$ lớn tùy ý. Với một tích phân trên một khoảng cố định, như trong $u(x) - \lambda \int_0^1 k(x, y) u(y) \, dy = g(x)$, điều tương tự là sai. Khi đó một số giá trị $\lambda$ là giá trị đặc trưng, và Chương 2 nói về các giá trị này. Một toán tử Volterra với nhân liên tục không có giá trị đặc trưng nào.

## Các ví dụ

@fig:volt-iterated cho thấy trường hợp $k = 1$.

::: figure fig:volt-iterated {fig=n24-volt-iterated width=0.72}
Các nhân lặp $k_1, k_2, k_3$ khi $k = 1$, xem là hàm của $t - s$, và nhân giải $r = e^{t - s}$ (nét đứt).
:::

::: example ex:volt-resolvents (Ba nhân giải)
1. *Cho $k = \lambda$ là hằng số.* Phép tính tích phân trong phần 1 của chứng minh giờ là chính xác: $k_n(t, s) = \lambda^n \frac{(t - s)^{n-1}}{(n-1)!}$. Vậy $r(t, s) = \lambda e^{\lambda(t - s)}$.
2. *Cho $k(t, s) = -(t - s)$.* Ở đây $k_n(t, s) = (-1)^n \frac{(t - s)^{2n-1}}{(2n-1)!}$, bằng quy nạp với $\int_0^y (y - x) \frac{x^{2n-1}}{(2n-1)!} \, dx = \frac{y^{2n+1}}{(2n+1)!}$. Vậy $r(t, s) = -\sin(t - s)$. Với $g = 1$, ta được $u(t) = 1 - \int_0^t \sin(t - s) \, ds = \cos t$, tức là nghiệm của $u'' + u = 0$ với $u(0) = 1$ và $u'(0) = 0$.
3. *Cho $k(t, s) = e^{t - s}$.* Vì $e^{t - x} e^{x - s} = e^{t-s}$, ta đưa được hàm mũ ra ngoài mỗi tích phân, và $k_n(t, s) = e^{t - s} \frac{(t - s)^{n-1}}{(n-1)!}$. Vậy $r(t, s) = e^{2(t - s)}$. Với $g = 1$, nghiệm là $u(t) = \frac12 (1 + e^{2t})$.
:::

Nếu không có một điều kiện như $u \in L^1$, tính duy nhất là sai.

::: pitfall pit:volt-not-integrable (Một nghiệm không khả tích)
Đặt $k(t, s) = s^{t - s}$ với $0 < s \le t \le 1$, và $k(t, 0) = 0$. Nhân này thỏa mãn $0 \le k \le 1$. Hàm $u(t) = t^{t - 1}$ dương với $t > 0$, và
$$ \int_0^t s^{t - s} \, s^{s - 1} \, ds = \int_0^t s^{t - 1} \, ds = \frac{t^t}{t} = u(t) \qquad (0 < t \le 1) . $$
Vậy $u = Ku$, và $u \ne 0$. Nhưng $u(t)$ có dáng điệu như $\frac1t$ ở gần 0, và $u$ không thuộc $L^1(0, 1)$. Trong không gian này, nghiệm duy nhất của $u = Ku$ là 0. Nhân không liên tục tại $(0, 0)$, nhưng phần 3 đúng với mỗi nhân đo được bị chặn. Chứng minh chỉ cần cận @eq:volt-iterated-bound và định lý Fubini.
:::

## Một chương trình

Một chương trình thay tích phân bằng một tổng hữu hạn trên các điểm lưới $t_i = i d$ với bước $d = T/m$.

::: algorithm alg:volt-trapezoid (Công thức hình thang cho một phương trình loại hai)
**Đầu vào:** hàm $g$ trên $[0, T]$ và hàm $k$ trên $\Delta$, cả hai đều liên tục, và một số nguyên $m \ge 1$ với $\frac d2 \max |k| < 1$.

**Đầu ra:** các xấp xỉ $u_i$ của $u(t_i)$ với $i = 0, \dots, m$.

1. Đặt $u_0 = g(0)$.
2. Với $i = 1, \dots, m$, đặt
$$ u_i = \frac{1}{1 - \frac d2 k(t_i, t_i)} \Big( g(t_i) + d \, \Big( \frac12 k(t_i, 0) u_0 + \sum_{j=1}^{i-1} k(t_i, t_j) u_j \Big) \Big) . $$
:::

Bước 2 là công thức hình thang cho $\int_0^{t_i} k(t_i, s) u(s) \, ds$, đã giải ra ẩn cuối cùng $u_i$. Vậy không phải giải hệ phương trình nào, và khối lượng tính toán là khoảng $m^2/2$ giá trị của $k$. Hàm `Solve` trong gói Go `examples/N24/volterra` làm theo thuật toán từng dòng một.

```go file=examples/N24/volterra/volterra.go region=solve
func Solve(g func(float64) float64, k Kernel, T float64, m int) []float64 {
    d := T / float64(m)
    u := make([]float64, m+1)
    u[0] = g(0)
    for i := 1; i <= m; i++ {
        t := float64(i) * d
        sum := k(t, 0) * u[0] / 2
        for j := 1; j < i; j++ {
            sum += k(t, float64(j)*d) * u[j]
        }
        u[i] = (g(t) + d*sum) / (1 - d*k(t, t)/2)
    }
    return u
}
```

Dòng cuối cùng trong vòng lặp của hàm này là bước 2, và `sum` là biểu thức trong dấu ngoặc bên trong. Với @eq:volt-airy, các sai số tại $t = 1$ là $-1.95 \cdot 10^{-3}$, $-4.89 \cdot 10^{-4}$ và $-1.22 \cdot 10^{-4}$ với $m = 10, 20, 40$. Nếu bước giảm một nửa, sai số được chia cho khoảng 4.

::: check chk:volt-resolvent
1. Cho $k(t, s) = b(s)$ với $b$ liên tục. Tính $k_2$, và đoán $k_n$. Nhân giải $r$ là gì?
2. Dùng $r = -\sin(t - s)$ để giải $u(t) = t - \int_0^t (t - s) u(s) \, ds$.
3. Trong chứng minh của phần 3, chỗ nào dùng đến việc $k$ bằng 0 ở phía trên đường chéo?
:::
