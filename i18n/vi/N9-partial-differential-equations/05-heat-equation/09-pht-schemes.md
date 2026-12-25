---
title: "Tính nghiệm"
source: content/N9-partial-differential-equations/05-heat-equation/09-pht-schemes.md
source_hash: "3bd64644"
translator: agent
reviewed_by: ""
---

## Một lược đồ hiện

Với một thanh có hai đầu lạnh, không có tích phân đơn giản nào, nên ta tính toán trên một lưới. Bài toán là
$$ u_t = u_{xx} \ \text{ trên } (0, 1) \times (0, T] , \qquad u(0, t) = u(1, t) = 0 , \qquad u(x, 0) = g(x) . $$ {#eq:pht-rod}
Cho $h = \frac1N$ với $N \ge 2$ là bước theo không gian và $\tau > 0$ là bước theo thời gian. Như trong Chương 2, $U_j^k$ là giá trị tính được tại điểm $x = jh$ ở thời điểm $t_k = k\tau$. Ở đây $0 \le j \le N$, $U_j^0 = g(jh)$ và $U_0^k = U_N^k = 0$. Ta thay $u_t$ bằng một tỉ sai phân hướng tới tương lai và $u_{xx}$ bằng sai phân cấp hai tại thời điểm $t_k$:
$$ \frac{U_j^{k+1} - U_j^k}{\tau} = \frac{U_{j-1}^k - 2U_j^k + U_{j+1}^k}{h^2} . $$
Với số $\lambda = \frac{\tau}{h^2}$, đây là *lược đồ hiện*
$$ U_j^{k+1} = \lambda U_{j-1}^k + (1 - 2\lambda) U_j^k + \lambda U_{j+1}^k , \qquad 0 < j < N . $$ {#eq:pht-explicit}
Nếu $\lambda \le \frac12$ thì giá trị mới là một trung bình của ba giá trị cũ, với các trọng số $\ge 0$ có tổng bằng $1$. Vậy nó nằm giữa giá trị nhỏ nhất và giá trị lớn nhất trong ba giá trị đó. Đây là một nguyên lý cực đại cho lược đồ. Nếu $\lambda > \frac12$ thì trọng số $1 - 2\lambda$ âm.

::: proposition prop:pht-explicit (Lược đồ hiện)
1. Nếu $\lambda \le \frac12$ thì mọi giá trị thỏa mãn $\min(0, \min_j U_j^0) \le U_j^k \le \max(0, \max_j U_j^0)$.
2. Cho $u$ giải @eq:pht-rod, và cho $u_t$, $u_{tt}$ và các đạo hàm của $u$ theo $x$ đến cấp $4$ liên tục trên $[0, 1] \times [0, T]$, với $|u_{tt}| \le M$ và $|u_{xxxx}| \le M$. Nếu $\lambda \le \frac12$ thì
$$ \max_j \big| U_j^k - u(jh, t_k) \big| \le t_k M \Big( \frac\tau2 + \frac{h^2}{12} \Big) , \qquad t_k \le T . $$ {#eq:pht-scheme-error}
3. Trên cả đường thẳng, với $j \in \mathbb{Z}$, lược đồ với dữ kiện $U_j^0 = (-1)^j$ cho $U_j^k = (1 - 4\lambda)^k (-1)^j$. Với $\lambda > \frac12$, các giá trị này không bị chặn khi $k \to \infty$.
:::

::: lean prop:pht-explicit
:::

@exr:pht-explicit yêu cầu chứng minh mệnh đề này. Nghiệm chính xác thỏa mãn lược đồ với một sai số nhỏ ở mỗi bước, và theo nguyên lý cực đại, các sai số này chỉ cộng dồn lại.

Vì $u_{tt} = u_{xxxx}$ nên một cận $M$ dùng được cho cả hai. Với $\tau = \lambda h^2$, sai số có cấp $h^2$, đối với các nghiệm trơn đến tận thời điểm ban đầu.

Điều kiện
$$ \tau \le \frac{h^2}{2} $$ {#eq:pht-parabolic-condition}
thuộc về trường hợp không gian một chiều. Với cùng lược đồ đó trên một lưới trong $\mathbb{R}^n$, trọng số của điểm giữa là $1 - 2n\lambda$, nên điều kiện là $\tau \le \frac{h^2}{2n}$. Nếu $h$ chia cho $10$ thì $\tau$ phải chia cho $100$. Với phương trình vận chuyển, điều kiện $b\tau \le h$ là đủ. Nếu $\tau$ tỉ lệ với $h$ thì lược đồ sẽ có tốc độ hữu hạn với mọi $h$, nhưng phương trình thì không có tốc độ hữu hạn nào.

::: example ex:pht-schemes (Hai bước gần như bằng nhau)
Lấy $N = 20$ và giá trị ban đầu bằng $1$ khi $0.3 \le jh \le 0.7$ và bằng $0$ ở những nơi khác. Sau $20$ bước với $\lambda = 0.45$, các giá trị nằm giữa $0$ và $0.709$. Với $\lambda = 0.55$, chúng nằm giữa $-1.48$ và $2.73$, và sau $40$ bước thì nằm giữa $-68.8$ và $70.5$. @fig:pht-schemes cho thấy cả hai trường hợp.

Dạng tăng nhanh nhất trên lưới này là $\sin \frac{(N-1)j\pi}{N}$, đổi dấu sau mỗi bước theo $j$. Lược đồ nhân nó với $1 - 4\lambda \cos^2 \frac{\pi}{2N} = -1.1865$ ở mỗi bước, và $1.1865^{20} = 30.6$.
:::

::: figure fig:pht-schemes {fig=n9-pht-schemes width=0.95}
Lược đồ hiện @eq:pht-explicit với $N = 20$ sau $20$ bước, với giá trị ban đầu bằng $1$ trên $0.3 \le x \le 0.7$ và bằng $0$ ở những nơi khác (đường mảnh). (a) $\lambda = 0.45$. (b) $\lambda = 0.55$. Hai hình có thang dọc khác nhau.
:::

## Một lược đồ ẩn

Bước thời gian trở nên tự do nếu sai phân cấp hai được lấy tại thời điểm mới $t_{k+1}$:
$$ -\lambda U_{j-1}^{k+1} + (1 + 2\lambda) U_j^{k+1} - \lambda U_{j+1}^{k+1} = U_j^k , \qquad 0 < j < N , $$ {#eq:pht-implicit}
với $U_0^{k+1} = U_N^{k+1} = 0$. Đây là *lược đồ ẩn*. Giờ đây mỗi bước phải giải $N - 1$ phương trình tuyến tính.

::: proposition prop:pht-implicit (Lược đồ ẩn) {lean="none: needs the invertibility of the tridiagonal matrix of the implicit scheme and the error bound of the scheme, a long computation not done here"}
Với mọi $\lambda > 0$, hệ phương trình @eq:pht-implicit có đúng một nghiệm, và các phần 1 và 2 của @prop:pht-explicit đúng cho lược đồ ẩn, với cùng cận @eq:pht-scheme-error.
:::

::: proof
Cho $W_0, \dots, W_N$ là các số với $W_0 = W_N = 0$ và
$$ -\lambda W_{j-1} + (1 + 2\lambda) W_j - \lambda W_{j+1} = r_j \qquad (0 < j < N) . $$
Gọi $W_i$ là số lớn nhất trong các số $W_j$. Nếu $0 < i < N$ thì $(1 + 2\lambda) W_i = r_i + \lambda W_{i-1} + \lambda W_{i+1} \le r_i + 2\lambda W_i$, nên $W_i \le r_i$. Do đó
$$ \max_j W_j \le \max(0, \max_j r_j) , \qquad \max_j |W_j| \le \max_j |r_j| , $$ {#eq:pht-implicit-maximum}
trong đó cận thứ hai suy ra từ cận thứ nhất áp dụng cho $W$ và $-W$. Nếu mọi $r_j = 0$ thì $W = 0$. Vậy hệ tuyến tính vuông này chỉ có nghiệm $0$ khi vế phải bằng $0$, và nó có đúng một nghiệm với mỗi vế phải. Cận thứ nhất cho $W = U^{k+1}$, $r = U^k$, cùng với cận tương tự cho $-W$, cho phần 1 bằng quy nạp theo $k$.

Với sai số, đặt $u_j^k = u(jh, t_k)$. Theo công thức Taylor, có các số $|\varrho_j| \le M \big( \frac\tau2 + \frac{h^2}{12} \big)$ sao cho
$$ \frac{u_j^{k+1} - u_j^k}{\tau} = \frac{u_{j-1}^{k+1} - 2u_j^{k+1} + u_{j+1}^{k+1}}{h^2} + \varrho_j . $$
Thật vậy, vế trái sai khác $u_t(jh, t_{k+1})$ không quá $\frac\tau2 M$. Phân thức ở vế phải sai khác $u_{xx}(jh, t_{k+1})$ không quá $\frac{h^2}{12} M$ (@prop:hder-five-point có cùng ước lượng). Khi đó sai số $E_j^k = U_j^k - u_j^k$ thỏa mãn @eq:pht-implicit với $E_j^k - \tau\varrho_j$ ở vế phải, và theo @eq:pht-implicit-maximum
$$ \max_j |E_j^{k+1}| \le \max_j |E_j^k| + \tau M \Big( \frac\tau2 + \frac{h^2}{12} \Big) . $$
Vì $E^0 = 0$ nên quy nạp cho $\max_j |E_j^k| \le k\tau M\big( \frac\tau2 + \frac{h^2}{12} \big)$, và $k\tau = t_k$.
:::

Mỗi phương trình có nhiều nhất ba ẩn. Đi từ trái sang phải và viết $U_j^{k+1}$ dưới dạng $d_j + c_j U_{j+1}^{k+1}$. Sau đó đi ngược lại từ bên phải, nơi $U_N^{k+1} = 0$. Khối lượng tính toán của một bước tỉ lệ với $N$, giống như với lược đồ hiện.

::: algorithm alg:pht-schemes (Hai lược đồ cho phương trình truyền nhiệt)
Đầu vào: các giá trị ban đầu $U_0, \dots, U_N$, số $\lambda = \frac{\tau}{h^2}$ và số bước. Đầu ra: các giá trị sau các bước đó. Các giá trị ở hai đầu không thay đổi. Ở mỗi bước, thực hiện một trong hai cách sau.

1. Hiện: thay đồng thời mọi $U_j$ với $0 < j < N$ bằng $\lambda U_{j-1} + (1 - 2\lambda) U_j + \lambda U_{j+1}$.
2. Ẩn: đặt $c_0 = 0$ và $d_0 = U_0$. Với $j = 1, \dots, N - 1$, đặt $p = 1 + 2\lambda - \lambda c_{j-1}$, $c_j = \frac{\lambda}{p}$ và $d_j = \frac{U_j + \lambda d_{j-1}}{p}$. Sau đó với $j = N - 1, \dots, 1$, thay $U_j$ bằng $d_j + c_j U_{j+1}$.
:::

```go file=examples/N9/heat/heat.go region=explicit
// Explicit does the given number of steps of the explicit scheme with
// lambda = tau/h^2, and keeps the two end values.
func Explicit(u []float64, lambda float64, steps int) []float64 {
    u = append([]float64(nil), u...)
    next := append([]float64(nil), u...)
    for ; steps > 0; steps-- {
        for j := 1; j < len(u)-1; j++ {
            next[j] = lambda*u[j-1] + (1-2*lambda)*u[j] + lambda*u[j+1]
        }
        u, next = next, u
    }
    return u
}
```

```go file=examples/N9/heat/heat.go region=implicit
// Implicit does the same with the implicit scheme. Each step solves the
// linear system by elimination from the left and substitution from the right.
func Implicit(u []float64, lambda float64, steps int) []float64 {
    u = append([]float64(nil), u...)
    n := len(u) - 1
    c := make([]float64, n)
    for ; steps > 0; steps-- {
        for j := 1; j < n; j++ {
            d := 1 + 2*lambda - lambda*c[j-1]
            c[j] = lambda / d
            u[j] = (u[j] + lambda*u[j-1]) / d
        }
        for j := n - 1; j > 0; j-- {
            u[j] += c[j] * u[j+1]
        }
    }
    return u
}
```

## Các cấp chính xác

Hãy thử cả hai lược đồ với $g(x) = \sin \pi x$ và nghiệm $u = e^{-\pi^2 t} \sin \pi x$ tại $t = 0.2$. Ở đây $M = \pi^4$. Các số trong bảng là sai số lớn nhất trên các điểm lưới.

| $N$ | hiện, $\tau = 0.4 h^2$ | ẩn, $\tau = 0.4 h^2$ | ẩn, $\tau = h$ |
|---|---|---|---|
| $10$ | $3.18 \cdot 10^{-3}$ | $7.64 \cdot 10^{-3}$ | $1.17 \cdot 10^{-1}$ |
| $20$ | $7.91 \cdot 10^{-4}$ | $1.92 \cdot 10^{-3}$ | $6.26 \cdot 10^{-2}$ |
| $40$ | $1.97 \cdot 10^{-4}$ | $4.79 \cdot 10^{-4}$ | $3.25 \cdot 10^{-2}$ |
| $80$ | $4.93 \cdot 10^{-5}$ | $1.20 \cdot 10^{-4}$ | $1.66 \cdot 10^{-2}$ |

Với $\tau = 0.4 h^2$, sai số giảm theo thừa số $4$ khi $h$ giảm một nửa: cấp chính xác là $2$ theo $h$. Với $\tau = h$, lược đồ ẩn chỉ cần $16$ bước khi $N = 80$, thay vì $3200$. Lược đồ vẫn ổn định, nhưng sai số có cấp $\tau$, và nó chỉ giảm theo một thừa số gần bằng $2$.

::: example ex:pht-sixth (Một bước may mắn)
Với lược đồ hiện, hai phần của sai số có dấu ngược nhau. Theo công thức Taylor, sai số của một bước, chia cho $\tau$, bằng $\frac\tau2 u_{tt} - \frac{h^2}{12} u_{xxxx}$ cộng với các số hạng nhỏ hơn, và $u_{tt} = u_{xxxx}$. Hai số hạng triệt tiêu nhau nếu $\tau = \frac{h^2}{6}$. Với $\lambda = \frac16$, chương trình cho sai số $4.99 \cdot 10^{-6}$ khi $N = 10$ và $3.10 \cdot 10^{-7}$ khi $N = 20$. Thừa số giờ là $16$, nên cấp chính xác là $4$ theo $h$.
:::

::: check chk:pht-schemes
1. Với những bước $\tau$ nào thì lược đồ hiện với $h = 0.01$ nằm trong phạm vi của @prop:pht-explicit? Nó cần bao nhiêu bước để đến $t = 1$?
2. Hãy làm bằng tay một bước của lược đồ hiện với $N = 4$, $\lambda = \frac12$ và giá trị ban đầu $0, 0, 1, 0, 0$. Sau đó làm một bước với $\lambda = 1$.
3. Trong chứng minh của @prop:pht-implicit, giả thiết hai đầu bằng $0$ được dùng ở đâu?
:::
