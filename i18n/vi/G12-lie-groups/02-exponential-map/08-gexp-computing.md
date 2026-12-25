---
title: "Tính toán với các móc"
source: content/G12-lie-groups/02-exponential-map/08-gexp-computing.md
source_hash: "709700fc"
translator: agent
reviewed_by: ""
---

Số các từ trong chuỗi Dynkin tăng nhanh theo bậc. Một hệ thức truy hồi theo bậc cần ít móc hơn nhiều.

::: proposition prop:gexp-recursion (Một hệ thức truy hồi cho các phần) {lean="none: phát biểu dùng các phần của chuỗi Baker, Campbell và Hausdorff, mà thư viện này chưa định nghĩa"}
Cho $\kappa(z) = \frac{z}{2} \coth \frac{z}{2} = \sum_{p \ge 0} b_{2p} z^{2p} = 1 + \frac{z^2}{12} - \frac{z^4}{720} + \frac{z^6}{30240} - \cdots$. Đường cong $Z(s) = (sX) * (sY)$ là nghiệm, với $s$ nhỏ, của
$$ Z' = \kappa(\operatorname{ad} Z)(X + Y) + \tfrac{1}{2} [X - Y, Z] , \qquad Z(0) = 0 . $$ {#eq:gexp-ode}
Vậy $Z_1 = X + Y$, và với $n \ge 1$
$$ (n + 1) Z_{n + 1} = \tfrac{1}{2} [X - Y, Z_n] + \sum_{p \ge 1} b_{2p} T_{2p, n} , \qquad T_{j, n} = \sum_{k = 1}^{n} [Z_k, T_{j - 1, n - k}] , $$ {#eq:gexp-recursion}
với $T_{0, 0} = X + Y$ và $T_{0, n} = 0$ khi $n \ge 1$. Ở đây $T_{j, n} = 0$ với $n < j$.
:::

::: proof
Cho $A = \operatorname{ad} Z(s)$ và $g(s) = \exp Z(s)$. Trong chứng minh của @thm:gexp-bch-integral, $\frac{e^A - 1}{A} Z' = X + e^{s \operatorname{ad} X} Y$. Vì $e^{-s \operatorname{ad} Y} Y = Y$, số hạng cuối là $\operatorname{Ad}(g) Y = e^A Y$. Vậy
$$ Z' = \frac{A}{e^A - 1} X + \frac{A}{1 - e^{-A}} Y = \big( \kappa(A) - \tfrac{1}{2} A \big) X + \big( \kappa(A) + \tfrac{1}{2} A \big) Y , $$
tức là @eq:gexp-ode. Đặt $Z = \sum s^n Z_n$. Khi đó $T_{j, n}$ là hệ số của $s^n$ trong $(\operatorname{ad} Z)^j (X + Y)$, và hệ số của $s^n$ trong @eq:gexp-ode là @eq:gexp-recursion.
:::

::: algorithm alg:gexp-bch (Các phần của $X * Y$ theo bậc)
Đầu vào: móc của $\mathfrak{g}$, các phần tử $X$ và $Y$, một bậc $N$.

1. Tính $b_0, b_2, \dots$ bằng cách chia chuỗi của $\cosh \frac{z}{2}$ cho chuỗi của $\frac{2}{z} \sinh \frac{z}{2}$.
2. Với $n = 1, \dots, N - 1$, tính $T_{j, n}$ với $1 \le j \le n$, rồi tính $Z_{n + 1}$ theo @eq:gexp-recursion.

Đầu ra: $Z_1, \dots, Z_N$, sau khoảng $N^3/6$ móc. Với $C(|X| + |Y|) < \ln 2$, sai số của tổng nhiều nhất là cận @eq:gexp-remainder.
:::

```go file=examples/G12/bch/bch.go region=parts
// Parts returns Z[1], ..., Z[n], the homogeneous parts of X * Y. T[j][m] is the part of degree m+1 of
// (ad Z)^j (X + Y).
func Parts(br Bracket, x, y Vec, n int) []Vec {
    b, zero := CothCoefficients(n), make(Vec, len(x))
    d, z := Comb(1, x, -1, y), make([]Vec, n+1)
    z[0], z[1] = zero, Comb(1, x, 1, y)
    T := [][]Vec{{z[1]}}
    for m := 1; m < n; m++ {
        T[0] = append(T[0], zero)
        T = append(T, make([]Vec, m))
        next := Comb(0.5, br(d, z[m]), 0, zero)
        for j := 1; j <= m; j++ {
            t := zero
            for k := 1; k <= m-j+1; k++ {
                t = Comb(1, t, 1, br(z[k], T[j-1][m-k]))
            }
            T[j] = append(T[j], t)
            next = Comb(1, next, b[j], t)
        }
        z[m+1] = Comb(1/float64(m+1), next, 0, zero)
    }
    return z
}
```

Móc là một đối số, nên cùng một đoạn mã dùng được cho tích có hướng và cho các ma trận. Các phép kiểm thử so sánh $Z_2$, $Z_3$ và $Z_4$ với @eq:gexp-low cho $200$ cặp ma trận ngẫu nhiên. Với hai phép xoay góc $90^\circ$, các sai số sau các bậc $3$, $6$ và $12$ là $0.0599$, $0.0040$ và $0.000020$, mặc dù tổng của các góc vượt xa $\ln 2$.

::: algorithm alg:gexp-dexp (Đạo hàm của exp và nghịch đảo của nó)
Đầu vào: ma trận $A$ của $\operatorname{ad} X$ trong một cơ sở, và một vectơ $v$.

1. Chọn $m \ge 0$ nhỏ nhất sao cho $A/2^m$ có chuẩn tổng hàng nhiều nhất là $\frac{1}{2}$. Tính tổng chuỗi của $\beta$ và của $e^{-z}$ tại $A/2^m$ đến bậc $18$.
2. Nhân đôi $m$ lần: $\beta(2B) = \frac{1}{2}(I + e^{-B}) \beta(B)$ và $e^{-2B} = (e^{-B})^2$.
3. Giải $\beta(A) x = v$ bằng phép khử. Nếu một phần tử trụ bằng $0$ sai khác lỗi làm tròn, báo rằng $\exp$ không phải là một vi phôi địa phương tại $X$.

Đầu ra: $\beta(A)$, và vận tốc $x = X'$ mà với nó $\exp X(t)$ có vận tốc trái $v$.
:::

Công thức cho $\beta(2B)$ là đồng nhất thức $1 - e^{-2z} = (1 + e^{-z})(1 - e^{-z})$. Trên $100$ ma trận ngẫu nhiên, kết quả khớp với một tỉ sai phân của $e^{X(t)}$ đến $10^{-8}$.

## Các phương pháp tách

Cho $A, B \in \mathfrak{g}$. Giả sử rằng $\exp(tA)$ và $\exp(tB)$ có các công thức đóng, nhưng $\exp(t(A + B))$ thì không có. Một phương pháp tách đi $n$ bước với độ dài $h = \frac{1}{n}$ và dùng một trong các tích
$$ P_h = \exp(hA) \exp(hB) , \qquad S_h = \exp(\tfrac{h}{2} A) \exp(hB) \exp(\tfrac{h}{2} A) $$ {#eq:gexp-splitting}
ở mỗi bước. Các lũy thừa $P_h^n$ tiến đến $\exp(A + B)$. Với các ma trận, đó là [[lie-product-formula|công thức tích Lie]] (@eq:lgp-lie-product). Mệnh đề tiếp theo chứng minh nó cho mỗi nhóm Lie và cho tốc độ.

::: proposition prop:gexp-splitting (Sai số của một phương pháp tách) {lean="none: phát biểu dùng lôgarit của một ma trận, mà Mathlib không có"}
Với $h = \frac{1}{n}$ và $n \to \infty$,
$$ \log P_h^n = A + B + \tfrac{h}{2} [A, B] + O(h^2) , \qquad \log S_h^n = A + B - \tfrac{h^2}{24} [A, [A, B]] - \tfrac{h^2}{12} [B, [A, B]] + O(h^4) , $$
ở đó $\log$ là vectơ $n \log P_h$, hoặc $n \log S_h$, có ảnh qua $\exp$ là lũy thừa đó.
:::

::: proof
Theo @eq:gexp-low, $\log P_h = h(A + B) + \frac{h^2}{2} [A, B] + O(h^3)$. Vì $(\exp V)^n = \exp(nV)$, hãy nhân với $n = \frac{1}{h}$. Với $S_h$, dùng @eq:gexp-low hai lần, trước hết cho $\frac{h}{2} A$ và $hB$, rồi cho kết quả và $\frac{h}{2} A$. Các số hạng bậc $2$ triệt tiêu, và các số hạng bậc $3$ cho công thức. Theo @exr:gexp-symmetric, không có số hạng bậc $4$.
:::

Vậy phương pháp thứ hai, với chi phí gần như bằng nhau, có sai số cỡ $h^2$ thay cho $h$. Lấy hai phép xoay góc $90^\circ$ làm $\exp A$ và $\exp B$. Sau $1$, $2$, $4$, $8$ và $16$ bước, phương pháp thứ nhất lệch khỏi phép quay $\exp(A + B)$ các góc $62.35^\circ$, $29.18^\circ$, $14.34^\circ$, $7.14^\circ$ và $3.57^\circ$. Phương pháp thứ hai lệch $18.63^\circ$, $4.38^\circ$, $1.08^\circ$, $0.27^\circ$ và $0.07^\circ$ (@fig:gexp-splitting).

::: figure fig:gexp-splitting {fig=g12-gexp-splitting width=0.85}
Góc giữa kết quả của một phương pháp tách và $\exp(A + B)$, theo số bước $n$, với các thang lôgarit. Các đường thẳng nhạt có hệ số góc $-1$ và $-2$, mà hai sai số tiến gần đến khi $n$ lớn.
:::

::: check chk:gexp-computing
1. Tìm $Z_3$ từ @eq:gexp-recursion với $n = 2$. Vì sao $T_{2, 2} = 0$?
2. $\log P_h^n$ là gì nếu $[A, B] = 0$?
3. Phương pháp thứ nhất có sai số $3.57^\circ$ với $n = 16$. Cần bao nhiêu bước để có khoảng $0.5^\circ$, và phương pháp thứ hai cần bao nhiêu bước?
:::
