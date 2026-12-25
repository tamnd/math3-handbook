---
title: "Đa thức của Thue"
source: content/T8-diophantine-approximation/07-siegels-lemma/04-dsie-polynomial.md
source_hash: "9686b428"
translator: agent
reviewed_by: ""
---

Cho $\alpha$ là một số đại số thực bậc $n \geq 2$, và gọi
$$ f(x) = a_nx^n + a_{n-1}x^{n-1} + \dots + a_0 $$
là đa thức tối tiểu của nó trên $\mathbb{Z}$, với $a_n \geq 1$ và $H = H(f)$. Ta tìm các đa thức $P_0, P_1 \in \mathbb{Z}[x]$ có bậc không quá $k$ sao cho $P_0(x) - \alpha P_1(x)$ có không điểm cấp ít nhất $m$ tại $\alpha$.

## Phép đếm

Các ẩn là các hệ số của $P_0$ và $P_1$. Có $2(k + 1)$ ẩn. Với mỗi cấp $j$ mà $0 \leq j < m$, có một điều kiện:
$$ \partial_{j0}P(\alpha, \alpha) = 0 . $$
Các ẩn là số hữu tỉ, và $1, \alpha, \dots, \alpha^{n-1}$ độc lập trên $\mathbb{Q}$. Vì vậy, mỗi điều kiện là $n$ phương trình tuyến tính với hệ số hữu tỉ, và tổng cộng có $nm$ phương trình. Một nghiệm khác không tồn tại ngay khi $2(k + 1) > nm$, tức là với $k$ gần $\frac n2m$.

Bổ đề Siegel cần nhiều ẩn dư hơn: số mũ $M/(N - M)$ của nó phải bị chặn khi $m$ tăng. Vì vậy, ta hi sinh một phần $\delta$ của bậc. Các lũy thừa của $\alpha$ có mẫu số nếu $a_n > 1$, và bổ đề sau kiểm soát chúng.

::: lemma lem:dsie-powers (Tọa độ của các lũy thừa) {lean="none: Mathlib has no bound for the coordinates of the powers of a root"}
Với mỗi số nguyên $s \geq 0$, ta có
$$ a_n^s\alpha^s = u_0 + u_1\alpha + \dots + u_{n-1}\alpha^{n-1} \quad\text{với } u_i \in \mathbb{Z}, \ \lvert u_i\rvert \leq (2H)^s . $$
:::

::: proof
Với $s = 0$, điều này đúng. Giả sử nó đúng với $s$. Nhân với $a_n\alpha$, và thay $a_n\alpha^n$ bằng $-(a_0 + \dots + a_{n-1}\alpha^{n-1})$. Tọa độ mới tại $\alpha^i$ là $a_nu_{i-1} - u_{n-1}a_i$, với $u_{-1} = 0$. Nó là một số nguyên có giá trị tuyệt đối không quá $2H(2H)^s$.
:::

::: proposition prop:dsie-thue-polynomial (Đa thức của Thue) {lean="none: Mathlib has Siegel's lemma but no auxiliary polynomials in two variables"}
Cho $\alpha$ là một số đại số thực bậc $n \geq 2$, cho $H$ như trên, và cho $0 < \delta < 1$. Đặt
$$ c = (8H)^{n/\delta} . $$ {#eq:dsie-c}
Với mỗi số nguyên $m \geq 1$, có $P_0, P_1 \in \mathbb{Z}[x]$, không cùng bằng $0$, với các tính chất sau.

1. Các bậc của $P_0$ và $P_1$ không quá $k = \lfloor\frac n2(1 + \delta)m\rfloor$, và $k < nm$.
2. Các hệ số của $P_0$ và $P_1$ có giá trị tuyệt đối không quá $c^m$.
3. $(x - \alpha)^m$ là ước của $P_0(x) - \alpha P_1(x)$ trong $\mathbb{R}[x]$.
4. $P_0$ và $P_1$ độc lập tuyến tính trên $\mathbb{Q}$.
:::

::: proof
Vì $\delta < 1$, ta có $\frac n2(1 + \delta)m < nm$, và điều này cho $k < nm$.

*Các phương trình.* Cho $P_0 = \sum_{i \leq k}g_ix^i$ và $P_1 = \sum_{i \leq k}h_ix^i$ với các ẩn $g_i$ và $h_i$. Tính chất 3 có nghĩa là
$$ \sum_{i=j}^k\binom ij(g_i\alpha^{i-j} - h_i\alpha^{i-j+1}) = 0 \qquad (0 \leq j < m) . $$ {#eq:dsie-conditions}
Nhân với $a_n^{k+1}$ và viết mỗi $a_n^{k+1}\alpha^s$ với $s \leq k + 1$ theo các tọa độ của @lem:dsie-powers. Các tọa độ là các số nguyên có giá trị tuyệt đối không quá $a_n^{k+1-s}(2H)^s \leq (2H)^{k+1}$. Mỗi $j$ cho $n$ phương trình với hệ số nguyên. Các hệ số nhị thức không quá $2^k$. Vậy ta có $M = nm$ phương trình với $N = 2(k + 1)$ ẩn, và các hệ số nguyên có giá trị tuyệt đối không quá
$$ A = (4H)^{k+1} \leq (4H)^{nm} . $$

*Bổ đề Siegel.* Ta có $k + 1 > \frac n2(1 + \delta)m$. Vậy $N - M > \delta nm$, và $M/(N - M) < 1/\delta$. Ngoài ra, $N \leq 2nm \leq 2^{nm}$, vì $k + 1 \leq nm$ và $2t \leq 2^t$ với mỗi số nguyên $t \geq 1$. Theo @lem:dgsc-siegel, có một nghiệm nguyên khác không với giá trị tuyệt đối không quá
$$ (NA)^{M/(N-M)} \leq \bigl(2^{nm}(4H)^{nm}\bigr)^{1/\delta} = c^m . $$

*Tính độc lập.* Nếu $P_0$ và $P_1$ phụ thuộc trên $\mathbb{Q}$, thì $P_0 = uR$ và $P_1 = vR$ với $R \neq 0$ trong $\mathbb{Q}[x]$ và $u, v$ hữu tỉ, không cùng bằng $0$. Khi đó $P_0 - \alpha P_1 = (u - v\alpha)R$ với $u - v\alpha \neq 0$, vì $\alpha$ vô tỉ. Vậy $(x - \alpha)^m$ là ước của $R$. Vì $f$ bất khả quy và chỉ có các nghiệm đơn, $f^m$ là ước của $R$. Khi đó $R$ có bậc ít nhất $nm > k$, mâu thuẫn.
:::

Với $\delta \geq 1$, cặp vô dụng $P_0 = f^m$, $P_1 = 0$ sẽ được phép. Hằng số $c$ phụ thuộc vào $\alpha$ và $\delta$ nhưng không phụ thuộc vào $m$. Với $\alpha = \sqrt[3]{2}$ và $\delta = \frac1{60}$, nó là $16^{180}$, một số có $217$ chữ số.

## Căn bậc ba của 2

::: example ex:dsie-cube-root (Một không điểm cấp hai tại căn bậc ba của 2)
Cho $\alpha = \sqrt[3]{2}$, $m = 2$ và $k = 3$: sáu phương trình với tám ẩn. Với $P_0 = \sum g_ix^i$ và $P_1 = \sum h_ix^i$, các điều kiện cho $j = 0$ là
$$ g_0 + 2g_3 - 2h_2 = 0, \qquad g_1 - h_0 - 2h_3 = 0, \qquad g_2 - h_1 = 0 , $$
từ các tọa độ tại $1$, $\alpha$ và $\alpha^2$. Cho $j = 1$, các điều kiện là
$$ g_1 - 6h_3 = 0, \qquad 2g_2 - h_1 = 0, \qquad 3g_3 - 2h_2 = 0 . $$
@fig:dsie-unknowns cho thấy ma trận. Không gian nghiệm có số chiều $2$. Ta được $g_2 = h_1 = 0$, và hai số nguyên $s, t$ vẫn tự do:
$$ P_0 = 2t(x^3 + 1) + 6sx, \qquad P_1 = 3tx^2 + s(x^3 + 4) . $$ {#eq:dsie-two-parameters}
Với $t = 1$ và $s = 0$, đa thức là $P = 2x^3 + 2 - 3x^2y$. Ta kiểm tra không điểm: $P(x, \alpha) = 2x^3 - 3\alpha x^2 + \alpha^3 = (x - \alpha)^2(2x + \alpha)$, vì $\alpha^3 = 2$.
:::

::: figure fig:dsie-unknowns {fig=t8-dsie-unknowns width=0.85}
Hệ tuyến tính với $\sqrt[3]{2}$, $m = 2$ và $k = 3$. Các cột là tám ẩn, và các hàng là các tọa độ tại $1$, $\alpha$ và $\alpha^2$ cho các cấp $j = 0$ và $j = 1$. Một ô trống là một số không.
:::

Phương trình $P = 0$ cho $y = P_0(x)/P_1(x)$. Với đa thức của ví dụ này, đó là
$$ y = \frac{2x^3 + 2}{3x^2} = x - \frac{x^3 - 2}{3x^2} , $$
một bước của phương pháp Newton cho $x^3 = 2$. Cho $P_1(\alpha) \neq 0$. Khi đó, một không điểm cấp $m$ của $P_0 - \alpha P_1$ nói rằng $P_0/P_1$ gần $\alpha$ khi $x$ cũng gần số đó, với sai số cỡ $(x - \alpha)^m$. Từ $x = \frac54$, phương pháp Newton cho $\frac{63}{50}$.

Với $m$ lớn hơn, một chương trình giải hệ bằng các số nguyên chính xác. Bảng sau dùng bậc nhỏ nhất $k = \lfloor\frac{3m}2\rfloor$ có nhiều ẩn hơn phương trình, và nghiệm ngắn nhất mà chương trình tìm được.

| $m$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $k$ | $1$ | $3$ | $4$ | $6$ | $7$ | $9$ |
| Hệ số lớn nhất | $1$ | $3$ | $4$ | $24$ | $70$ | $672$ |

Với $m = 3$, đa thức là $x^4 + 4x - (2x^3 + 2)y$. Nó biến $x = \frac54$ thành $y = \frac{635}{504}$, phân số thứ ba của @sec:dsie-opening. Các hệ số nhỏ hơn $c^m$ rất nhiều. Với số này, các hệ có nghiệm tường minh, và Chương 10 dùng chúng. Với một $\alpha$ tổng quát, bổ đề Siegel thay cho các nghiệm đó.

```go file=examples/T8/auxiliary/dsie_thue.go region=system
// System returns the equations for the coefficients g_0..g_k, h_0..h_k
// of P0, P1. Row (j, e) is lead^(k+1) times coordinate e of order j.
func System(f []int64, m, k int) [][]int64 {
    n := len(f) - 1
    pw := powers(f, k)
    var rows [][]int64
    for j := 0; j < m; j++ {
        for e := 0; e < n; e++ {
            row := make([]int64, 2*(k+1))
            for i := j; i <= k; i++ {
                row[i] = binom(i, j) * pw[i-j][e]
                row[k+1+i] = -binom(i, j) * pw[i-j+1][e]
            }
            rows = append(rows, row)
        }
    }
    return rows
}
```

::: check chk:dsie-polynomial
1. Cho $n = 4$, $m = 10$ và $\delta = \frac15$. Tính $k$, số ẩn, số phương trình, và số mũ trong bổ đề Siegel.
2. Vì sao $P = f(x)^m$ là vô ích, dù nó bằng $0$ đến cấp cao tại $x = \alpha$?
3. Lấy $m = 1$ và $k = 1$ cho $\sqrt[3]{2}$. Tìm $P$.
:::
