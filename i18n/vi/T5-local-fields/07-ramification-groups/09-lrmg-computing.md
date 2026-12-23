---
title: "Đọc các điểm nhảy từ một đa thức"
source: content/T5-local-fields/07-ramification-groups/09-lrmg-computing.md
source_hash: "83341cb9"
translator: agent
reviewed_by: ""
---

Định nghĩa của các nhóm phân nhánh nói về các tự đẳng cấu. Trong thực hành, một trường được cho bởi một đa thức, và ta không biết các tự đẳng cấu. Với một mở rộng phân nhánh hoàn toàn, đa giác Newton vẫn cho thấy mọi điểm nhảy.

Cho $L/K$ phân nhánh hoàn toàn và có bậc $n$, và gọi $g(x) = \sum_i a_ix^i$ là đa thức tối tiểu của một phần tử đơn trị hóa $\Pi$. Đó là một đa thức Eisenstein. Ta xét
$$ h(x) = \frac{g(\Pi x + \Pi)}{\Pi^n} = \sum_{j = 1}^n c_jx^j . $$ {#eq:lrmg-shifted}
Các nghiệm của nó là các số $\frac{\Pi'}\Pi - 1$, trong đó $\Pi'$ là các phần tử liên hợp của $\Pi$. Vậy $0$ là một nghiệm, và là nghiệm đơn nếu $L/K$ tách được. Đa giác Newton của các điểm $(j, v_L(c_j))$ với $1 \leq j \leq n$ được gọi là *đa giác phân nhánh* của $g(x)$.

::: proposition prop:lrmg-ramification-polygon (Đa giác phân nhánh) {lean="none: phát biểu dùng đa giác phân nhánh, mà thư viện này chưa phát biểu"}
Cho $L/K$ là một mở rộng tách được, phân nhánh hoàn toàn, có bậc $n$.

1. Với $1 \leq j \leq n$, ta có
$$ v_L(c_j) = \min_{j \leq i \leq n} \Bigl( n\,v_K\bigl( \tbinom ij a_i \bigr) + i - n \Bigr) . $$ {#eq:lrmg-polygon-points}
2. Nếu $L/K$ là Galois với nhóm $G$ thì mọi hệ số góc của đa giác đều là số nguyên $\leq 0$. Với $m \geq 0$, cạnh có hệ số góc $-m$ có độ dài $\lvert G_m \rvert - \lvert G_{m + 1} \rvert$. Nếu không có cạnh như thế thì $G_m = G_{m + 1}$.
:::

::: proof
*Phần 1.* Ta khai triển $a_i(\Pi x + \Pi)^i = a_i\Pi^i(x + 1)^i$ và được
$$ c_j = \sum_{i = j}^n \binom ij a_i\Pi^{i - n} . $$
Số $\binom ij a_i$ thuộc $K$, nên định giá $v_L$ của nó là một bội của $n$ hoặc là $\infty$. Do đó các số hạng khác $0$ có định giá thuộc các lớp khác nhau modulo $n$. Định giá nhỏ nhất trong số đó là định giá của tổng.

*Phần 2.* Các nghiệm khác không của $h(x)$ là $n - 1$ số $\frac{\sigma(\Pi)}\Pi - 1$ với $\sigma \neq 1$. Theo @eq:lrmg-i-uniformizer, mỗi số như vậy có định giá $i_G(\sigma) - 1$. Theo @thm:lext-newton-polygon, cạnh có hệ số góc $-m$ của đa giác của $\frac{h(x)}x$ có độ dài bằng số nghiệm có định giá $m$. Đa giác của $h(x)$ chính là đa giác đó, dịch sang phải $1$ đơn vị. Mặt khác, $i_G(\sigma) - 1 = m$ có nghĩa là $\sigma \in G_m$ và $\sigma \notin G_{m + 1}$.
:::

Vậy không cần phép tính nào trong $L$: chỉ cần định giá của các hệ số và của các hệ số nhị thức.

::: example ex:lrmg-polygon-eight (Đa giác của $\mathbb{Q}_2(\zeta_8)$)
Đa thức tối tiểu của $\zeta - 1$ là $(x + 1)^4 + 1 = x^4 + 4x^3 + 6x^2 + 4x + 2$. Ở đây $n = 4$ và $v_L(2) = 4$. Với $j = 2$, số hạng $a_2 = 6$ cho $4 + 2 - 4 = 2$, số hạng $3a_3 = 12$ cho $8 + 3 - 4 = 7$, và số hạng $6a_4 = 6$ cho $4$. Do đó $v_L(c_2) = 2$. Theo cùng cách đó, ta được bốn điểm
$$ (1, 5), \quad (2, 2), \quad (3, 7), \quad (4, 0) . $$
Đa giác có một cạnh độ dài $1$ với hệ số góc $-3$ và một cạnh độ dài $2$ với hệ số góc $-1$. Do đó $\lvert G_4 \rvert = 1$, $\lvert G_3 \rvert = \lvert G_2 \rvert = 2$ và $\lvert G_1 \rvert = \lvert G_0 \rvert = 4$.
:::

Nếu $L/K$ không phải là Galois thì đa giác vẫn có ý nghĩa, nhưng các hệ số góc của nó có thể là phân số.

::: example ex:lrmg-polygon-cubic (Hai trường bậc ba trên $\mathbb{Q}_3$)
Với $g(x) = x^3 - 3$, chỉ có $a_3$ và $a_0$ khác $0$. Do đó $c_1 = c_2 = 3$ và $c_3 = 1$, với các điểm $(1, 3)$, $(2, 3)$, $(3, 0)$. Đa giác trong @fig:lrmg-polygon có một cạnh với hệ số góc $-\frac32$. Hai nghiệm có định giá $\frac32$ theo cách chuẩn hóa của $L = \mathbb{Q}_3(\sqrt[3]3)$. Bao đóng Galois $M$ có $e(M/L) = 2$. Do đó chúng có định giá $v_M = 3$, và đây là điểm nhảy $3$ trong @ex:lrmg-s3.

Với $g(x) = (x + 2)^3 - 2 = x^3 + 6x^2 + 12x + 6$, các điểm là $(1, 1)$, $(2, 2)$ và $(3, 0)$. Hệ số góc là $-\frac12$. Trong $M$, điều này cho định giá $1$, cũng giống như trong @ex:lrmg-s3.
:::

::: figure fig:lrmg-polygon {fig=t5-lrmg-polygon width=0.8}
Đa giác phân nhánh của $x^3 - 3$ trên $\mathbb{Q}_3$. Các điểm là $(1, 3)$, $(2, 3)$ và $(3, 0)$. Cạnh duy nhất có độ dài $2$ và hệ số góc $-\frac32$. Vậy $x^3 - 3$ không cho một mở rộng Galois của $\mathbb{Q}_3$.
:::

::: algorithm alg:lrmg-breaks (Cấp của các nhóm phân nhánh)
Đầu vào: một đa thức Eisenstein $g(x) = \sum_i a_ix^i$ bậc $n$ mà một nghiệm của nó sinh ra một mở rộng Galois $L/K$. Đầu ra: cấp của $G_0, G_1, \dots$ cho đến số $1$ đầu tiên.

1. Với $j = 1, \dots, n$, tính $v_L(c_j)$ theo @eq:lrmg-polygon-points.
2. Tìm các cạnh của bao lồi dưới của các điểm $(j, v_L(c_j))$, theo @alg:lext-newton-polygon.
3. Nếu có một hệ số góc không phải là số nguyên thì dừng: mở rộng không phải là Galois.
4. Với $m = 0, 1, 2, \dots$, đặt $\lvert G_m \rvert$ bằng $1$ cộng với tổng độ dài của mọi cạnh có hệ số góc $\leq -m$. Dừng sau số $1$ đầu tiên.
:::

Phép kiểm tra ở bước 3 phát hiện được một số lỗi của đầu vào, nhưng không phải mọi lỗi. Trường $\mathbb{Q}_2(\sqrt[4]2)$ không phải là Galois trên $\mathbb{Q}_2$, nhưng các điểm của $x^4 - 2$ là $(1, 8)$, $(2, 4)$, $(3, 8)$, $(4, 0)$, với các hệ số góc nguyên $-4$ và $-2$.

Nếu $L/K$ không phân nhánh hoàn toàn, ta dùng một đa thức Eisenstein trên trường $L_0$. Các nhóm $G_m$ với $m \geq 0$ không thay đổi.

```go file=examples/T5/ramify/ramify.go region=polygon
// Side is a side of the ramification polygon. Its slope is -Num/Den, and Len
// roots of the polynomial g(Pi x + Pi) have the valuation Num/Den.
type Side struct{ Num, Den, Len int }

// Points returns the valuations v_L(c_j) for j = 1, ..., n, where c_j is the
// coefficient of x^j in g(Pi x + Pi)/Pi^n. The polynomial g has the
// coefficients a[0], ..., a[n], and it is an Eisenstein polynomial for p.
func Points(p int64, a []*big.Int) []int {
    n := len(a) - 1
    c := make([]int, n+1)
    for j := 1; j <= n; j++ {
        c[j] = inf
        for i := j; i <= n; i++ {
            b := new(big.Int).Binomial(int64(i), int64(j))
            if v := val(b.Mul(b, a[i]), p); v < inf {
                c[j] = min(c[j], n*v+i-n)
            }
        }
    }
    return c[1:]
}

// Polygon returns the sides of the lower convex hull, from left to right.
func Polygon(c []int) []Side {
    var out []Side
    for j := 0; j+1 < len(c); {
        k := j + 1
        for i := k + 1; i < len(c); i++ { // the smallest slope, and the longest side
            if (c[i]-c[j])*(k-j) <= (c[k]-c[j])*(i-j) {
                k = i
            }
        }
        out = append(out, Side{c[j] - c[k], k - j, k - j})
        j = k
    }
    return out
}
```

```go file=examples/T5/ramify/ramify.go region=orders
// Orders returns the orders of G_0, G_1, ..., up to the first group of order 1.
// It fails if a slope is not a whole number: then the field is not Galois.
func Orders(p int64, a []*big.Int) ([]int, error) {
    g := []int{len(a) - 1}
    sides := Polygon(Points(p, a))
    for m := 1; g[m-1] > 1; m++ {
        order := 1
        for _, s := range sides {
            if s.Num%s.Den != 0 {
                return nil, fmt.Errorf("ramify: slope -%d/%d, not a Galois extension", s.Num, s.Den)
            }
            if s.Num >= m*s.Den {
                order += s.Len
            }
        }
        g = append(g, order)
    }
    return g, nil
}
```

Thuật toán thứ hai tính hàm Herbrand từ cấp của các nhóm. Ta dùng các phân số chính xác.

::: algorithm alg:lrmg-herbrand (Hàm Herbrand)
Đầu vào: các cấp $g_0 \geq g_1 \geq \dots \geq g_s = 1$ của $G_0, \dots, G_s$, và một phân số $u \geq 0$. Đầu ra: $\varphi_{L/K}(u)$, hoặc $\psi_{L/K}(v)$ với một $v \geq 0$ cho trước.

1. Để tính $\varphi_{L/K}(u)$, đi qua các khoảng từ $m - 1$ đến $m$ với $m = 1, 2, \dots$ cho đến khi tới $u$. Một đoạn có độ dài $\lambda$ đóng góp thêm $\lambda\frac{g_m}{g_0}$. Sau nhóm cuối cùng, hệ số góc là $\frac1{g_0}$.
2. Để tính $\psi_{L/K}(v)$, đi qua cùng các khoảng đó. Chừng nào phần còn lại của $v$ còn lớn hơn $\frac{g_m}{g_0}$ và $g_m > 1$, trừ số này khỏi phần còn lại và cộng $1$ vào kết quả. Cuối cùng, cộng thêm phần còn lại nhân với $\frac{g_0}{g_m}$.
:::

```go file=examples/T5/ramify/ramify.go region=herbrand
// Phi returns Herbrand's function at u. The orders of G_0, G_1, ... are g, and
// the last one is 1.
func Phi(g []int, u *big.Rat) *big.Rat {
    if u.Sign() <= 0 {
        return new(big.Rat).Set(u)
    }
    sum, rest := new(big.Rat), new(big.Rat).Set(u)
    one := big.NewRat(1, 1)
    for m := 1; rest.Sign() > 0; m++ {
        step, slope := rest, big.NewRat(1, int64(g[0]))
        if m < len(g)-1 {
            slope = big.NewRat(int64(g[m]), int64(g[0]))
            if rest.Cmp(one) > 0 {
                step = one
            }
        }
        sum.Add(sum, new(big.Rat).Mul(step, slope))
        rest = new(big.Rat).Sub(rest, step)
    }
    return sum
}

// Psi returns the inverse of Phi at v.
func Psi(g []int, v *big.Rat) *big.Rat {
    if v.Sign() <= 0 {
        return new(big.Rat).Set(v)
    }
    u, rest := new(big.Rat), new(big.Rat).Set(v)
    for m := 1; ; m++ {
        order := 1
        if m < len(g) {
            order = g[m]
        }
        slope := big.NewRat(int64(order), int64(g[0]))
        if order == 1 || rest.Cmp(slope) <= 0 {
            return u.Add(u, new(big.Rat).Quo(rest, slope))
        }
        rest.Sub(rest, slope)
        u.Add(u, big.NewRat(1, 1))
    }
}
```

Các phép thử so sánh cấp các nhóm phân nhánh của $\mathbb{Q}_p(\zeta_{p^n})$ với kết quả trong @prop:lrmg-cyclotomic, cho mọi $p^n \leq 128$ có $p \leq 11$. Trong trường hợp bậc lớn nhất, $p^n = 121$, đa thức có bậc $110$. Các phép thử cũng kiểm tra công thức cho các tháp mở rộng, và tìm nhóm chuẩn của bảy mở rộng bậc hai của $\mathbb{Q}_2$ bằng cách duyệt các $x$ và $y$ modulo $2^{10}$.

::: check chk:lrmg-computing
1. Tính đa giác phân nhánh của $x^2 - 2x - 2$ trên $\mathbb{Q}_2$. Đó là trường nào?
2. Chứng tỏ rằng $c_n = 1$ và $v_L(c_1) = v_L(g'(\Pi)) - (n - 1)$.
3. Các cấp $g_0, g_1, \dots$ nào ứng với $\varphi(1) = 1$, $\varphi(3) = \frac32$ và hệ số góc $\frac18$ sau $3$?
:::
