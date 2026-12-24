---
title: "Tính mật độ, tải và năng lượng"
source: content/N20-geometric-measure-theory/05-densities-marstrand/09-mdns-computing.md
source_hash: "75379860"
translator: agent
reviewed_by: ""
---

## Thương tại một điểm hữu tỉ

Cho $D$ là một tập gồm $q \ge 2$ chữ số trong cơ số $b$. Xét tập các số trong $[0, 1]$ có một khai triển với các chữ số thuộc $D$, và cho $\nu$ là độ đo tự nhiên của tập này. Khối lượng của một hình cầu là $F(x + r) - F(x - r)$, trong đó $F(t) = \nu([0, t])$, vì $\nu$ không có khối lượng điểm. Nếu $t \in [0, 1)$ có chữ số đầu tiên $a$ và phần dư $t' = bt - a$ thì
$$ F(t) = \frac{\# \{ d \in D : d < a \}}{q} + \begin{cases} \frac1q F(t') & \text{nếu } a \in D , \\ 0 & \text{nếu } a \notin D . \end{cases} $$ {#eq:mdns-digit-rule}
Với một số hữu tỉ $t$ có mẫu số $N$, các phần dư có cùng mẫu số đó. Vậy có không quá $N$ phần dư, và một phần dư nào đó phải lặp lại.

::: algorithm alg:mdns-density (Khối lượng chính xác của một hình cầu)
Đầu vào: $b$, $D$, và các số hữu tỉ $x$ và $r > 0$. Đầu ra: khối lượng chính xác $\nu(\overline{B}(x, r))$ và thương của nó với $(2r)^s$, trong đó $s = \log q/\log b$.
1. Với $t = x + r$ và $t = x - r$, thực hiện các bước từ 2 đến 4. Với $t \le 0$ lấy $F(t) = 0$, và với $t \ge 1$ lấy $F(t) = 1$.
2. Áp dụng @eq:mdns-digit-rule nhiều lần liên tiếp. Giữ tổng $\Sigma$ của các số hạng thứ nhất và trọng số $w = q^{-k}$ sau $k$ chữ số, và lưu cả hai ứng với mỗi phần dư.
3. Nếu một chữ số không thuộc $D$ thì trả về $\Sigma$.
4. Nếu một phần dư $t'$ xuất hiện lại, với các giá trị cũ $\Sigma_1, w_1$ và các giá trị mới $\Sigma_2, w_2$, thì $\Sigma_1 + w_1 F(t') = \Sigma_2 + w_2 F(t')$. Giải phương trình này để tìm $F(t')$ và trả về $\Sigma_1 + w_1 F(t')$.
5. Trừ hai giá trị cho nhau, và chia cho $(2r)^s$.
:::

Chẳng hạn, $\frac14$ có các phần dư $\frac14, \frac34, \frac14$. Phương trình là $F(\frac14) = \frac14 + \frac14 F(\frac14)$, nên $F(\frac14) = \frac13$.

```go file=examples/N20/densities/densities.go region=distribution
// Distribution returns the mass of [0, t] for the natural measure of the set
// of all numbers in [0, 1] with digits from the given list in the given base.
// The list has at least two digits. The remainders of a rational t repeat, and
// then the mass x beyond the repeated remainder solves a linear equation.
func Distribution(base int64, digits []int64, t *big.Rat) *big.Rat {
    one := big.NewRat(1, 1)
    if t.Sign() <= 0 {
        return new(big.Rat)
    }
    if t.Cmp(one) >= 0 {
        return one
    }
    sum, w := new(big.Rat), one
    seen := map[string][2]*big.Rat{}
    for {
        if p, ok := seen[t.RatString()]; ok {
            x := new(big.Rat).Sub(sum, p[0])
            x.Quo(x, new(big.Rat).Sub(p[1], w))
            return x.Add(p[0], x.Mul(x, p[1]))
        }
        seen[t.RatString()] = [2]*big.Rat{sum, w}
        u := new(big.Rat).Mul(t, big.NewRat(base, 1))
        a := new(big.Int).Quo(u.Num(), u.Denom()).Int64()
        t = u.Sub(u, big.NewRat(a, 1))
        below, hit := int64(0), false
        for _, d := range digits {
            if d < a {
                below++
            }
            hit = hit || d == a
        }
        w = new(big.Rat).Mul(w, big.NewRat(1, int64(len(digits))))
        sum = new(big.Rat).Add(sum, new(big.Rat).Mul(w, big.NewRat(below, 1)))
        if !hit {
            return sum
        }
    }
}
```

Các phép kiểm thử tìm các giá trị cực trị của @sec:mdns-opening và @sec:mdns-density trên một lưới mịn của một chu kỳ. Với tập bốn góc, hàm `Corner` đếm các hình vuông nằm trong một hình tròn quanh $0$ và các hình vuông bị đường tròn cắt. Cách này cho một cận dưới và một cận trên của khối lượng.

## Các tải

Hàm `Loads` trong cùng tệp là cách dựng của @lem:mdns-greedy với $s = 1$ trong hình vuông đơn vị, với các số nguyên tính theo đơn vị là cạnh nhỏ nhất. Với $21$ hình vuông của @fig:mdns-frostman, tổng tải là $7$ đơn vị $\frac18$, theo mỗi thứ tự trong hai thứ tự.

## Năng lượng của các bước hữu hạn

Bước $k$ của tập Cantor có $2^k$ đầu mút trái. Gán cho mỗi đầu mút đó khối lượng $2^{-k}$, và cho $E_k(t)$ là năng lượng bậc $t$ không tính các cặp $x = y$. Nếu tính cả các cặp này thì nó sẽ là $\infty$. Ta được

| $k$ | $E_k(0.5)$ | $E_k(s)$, $s = 0.6309$ | $E_k(0.7)$ |
| --- | --- | --- | --- |
| $4$ | $2.040$ | $2.650$ | $3.073$ |
| $6$ | $2.702$ | $3.988$ | $5.016$ |
| $8$ | $3.199$ | $5.327$ | $7.277$ |
| $10$ | $3.572$ | $6.665$ | $9.908$ |

Các cặp nằm trong cùng một nửa là hai bản sao của bước $k - 1$ với tỉ số $\frac13$. Vậy
$$ E_k(t) = \frac{3^t}{2} E_{k-1}(t) + J_k(t) , \qquad \tfrac12 \le J_k(t) \le \tfrac12 \cdot 3^t , $$
trong đó $J_k$ đến từ các cặp nằm trong hai nửa khác nhau, có khoảng cách nằm giữa $\frac13$ và $1$. Với $t < s$, nhân tử $\frac{3^t}{2}$ nhỏ hơn $1$, và các năng lượng bị chặn. Với $t = s$ chúng tăng tuyến tính, và với $t > s$ chúng tăng như $(3^t/2)^k$.

::: check chk:mdns-computing
1. Số $t = \frac{5}{36}$ có thể có bao nhiêu phần dư khác nhau trong cơ số $3$?
2. Tính $F(\frac{1}{10})$ của độ đo Cantor bằng @alg:mdns-density.
3. Vì sao ta bỏ các cặp $x = y$ trong $E_k(t)$, và vì sao với chính $\nu$ ta không cần làm vậy?
:::
