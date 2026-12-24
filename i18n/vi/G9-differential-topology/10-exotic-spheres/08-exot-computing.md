---
title: "Tính toán"
source: content/G9-differential-topology/10-exotic-spheres/08-exot-computing.md
source_hash: "5287c80a"
translator: agent
reviewed_by: ""
---

Các chứng minh đã xong, và phần còn lại là số học với các số nguyên và các phân số. Ta để một chương trình làm việc này. Nó nhận hai số của một đa tạp $W$ và cho ra hai số của biên. Một chương trình thứ hai tính cấp của các nhóm $bP_{4k}$.

## Các số của một biên

::: algorithm alg:exot-numbers (Các số modulo 7 và 28)
Đầu vào: các số nguyên $p = p_1^2[W]$ và $\sigma = \sigma(W)$ của một 8-đa tạp compact có định hướng $W$ có biên $\Sigma$ là một mặt cầu đồng luân. Với phân thớ $W_{h,1-h}$, đặt $k = 2h - 1$, $p = 4k^2$ và $\sigma = 1$.

1. Số $\ell$ là số dư của $2p - \sigma$ modulo $7$.
2. Chia $p - 4\sigma$ cho $32$. Nếu phép chia có dư, hãy dừng lại: $W$ không 3-liên thông, hoặc đầu vào sai.
3. Lấy thương modulo $28$.

Đầu ra: $\ell(\Sigma)$ và $28\mu(\Sigma)$.
:::

*Tại sao thuật toán đúng.* Bước 1 là @eq:exot-invariant. Với $W$ 3-liên thông, @thm:exot-eells-kuiper nói rằng $28\mu = (p - 4\sigma)/32$ là một số nguyên, và các Bước 2 và 3 tính số này modulo $28$. Với các phân thớ, $p$ và $\sigma$ đến từ chứng minh của @thm:exot-seven-spheres. Trong Go, số dư của một số âm có thể âm, nên hàm `mod` sửa lại điều này.

```go file=examples/G9/spheres/numbers.go region=numbers
// Bounding holds the two numbers of a compact oriented 8-manifold W whose
// boundary is a homotopy sphere: the square of the first Pontryagin class
// and the signature.
type Bounding struct {
    P1Square, Signature int64
}

// Bundle returns the numbers of the disc bundle with the boundary M(h, 1-h).
func Bundle(h int64) Bounding {
    k := 2*h - 1
    return Bounding{P1Square: 4 * k * k, Signature: 1}
}

// Mod7 returns Milnor's invariant 2 p - s modulo 7.
func (w Bounding) Mod7() int64 {
    return mod(2*w.P1Square-w.Signature, 7)
}

// Mod28 returns (p - 4 s)/32 modulo 28, which is 28 times the number of Eells
// and Kuiper. It returns false if 32 does not divide p - 4 s.
func (w Bounding) Mod28() (int64, bool) {
    d := w.P1Square - 4*w.Signature
    return mod(d/32, 28), d%32 == 0
}

func mod(a, n int64) int64 { return (a%n + n) % n }
```

Các số đều nhỏ, nên `int64` là đủ. Hàm tiếp theo đi qua mọi $h$ có $|h| \leq 100$ và đếm các giá trị. Hàm sau đó giữ lại một số của mỗi cặp $m$, $-m$.

```go file=examples/G9/spheres/numbers.go region=classes
// Values returns the set of all Mod28 values of the bundles with |h| <= top
// in increasing order, and how often each value occurs.
func Values(top int64) ([]int64, map[int64]int) {
    count := map[int64]int{}
    for h := -top; h <= top; h++ {
        m, _ := Bundle(h).Mod28()
        count[m]++
    }
    var list []int64
    for m := range count {
        list = append(list, m)
    }
    sort.Slice(list, func(i, j int) bool { return list[i] < list[j] })
    return list, count
}

// WithoutOrientation returns one number for each pair m, -m modulo 28 that
// meets the list: the smaller one of the two.
func WithoutOrientation(list []int64) []int64 {
    seen := map[int64]bool{}
    var out []int64
    for _, m := range list {
        if r := min(m, mod(-m, 28)); !seen[r] {
            seen[r] = true
            out = append(out, r)
        }
    }
    sort.Slice(out, func(i, j int) bool { return out[i] < out[j] })
    return out
}
```

Với $201$ phân thớ, ta được các số sau. Hàng thứ ba cho $h \geq 1$ nhỏ nhất có giá trị này, và hàng cuối cùng cho biết có bao nhiêu trong số $201$ số $h$ có giá trị đó.

| $28\mu$ | 0 | 1 | 3 | 6 | 7 | 8 | 10 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | 0 | 1 | 3 | 6 | 0 | 1 | 3 | 6 |
| $h \geq 1$ nhỏ nhất | 1 | 2 | 3 | 4 | 14 | 9 | 5 | 18 |
| số các $h$ | 12 | 14 | 14 | 6 | 16 | 14 | 13 | 8 |

| $28\mu$ | 14 | 15 | 17 | 20 | 21 | 22 | 24 | 27 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | 0 | 1 | 3 | 6 | 0 | 1 | 3 | 6 |
| $h \geq 1$ nhỏ nhất | 21 | 6 | 10 | 25 | 7 | 13 | 17 | 11 |
| số các $h$ | 16 | 14 | 14 | 8 | 14 | 16 | 16 | 6 |

Đó là $16$ giá trị của @eq:exot-sixteen. Hàm $h(h-1)/2$ modulo $28$ có chu kỳ $56$, nên các $h$ lớn hơn không cho giá trị nào mới. Khi không có định hướng, còn lại $11$ lớp, như trong @ex:exot-sixteen.

Vậy $12$ trong số $201$ phân thớ là mặt cầu chuẩn tắc $S^7$. Chúng ứng với $h = -63, -56, -55, -48, -7, 0, 1, 8, 49, 56, 57$ và $64$. Với $46$ phân thớ khác, $\ell = 0$ và $28\mu$ là $7$, $14$ hoặc $21$. Đó là các mặt cầu lạ, và số của Milnor không thấy được điều đó. Với $143$ phân thớ còn lại, $\ell \neq 0$, và @thm:exot-seven-spheres chứng minh rằng chúng là các mặt cầu lạ. Với chúng, ta không cần định lý nào được phát biểu không chứng minh ngoài các sự kiện của @thm:exot-pontryagin-facts.

*Phép dán ống.* Phần kiểm thử của chương trình cũng chứa $E_8$. Nó cho thấy định thức là $1$, mọi định thức con chính ở góc trên bên trái đều dương, và ma trận nghịch đảo có các phần tử nguyên. Với $p = 0$ và $\sigma = 8$, thuật toán cho $\ell = 6$ và $28\mu = 27$.

## Cấp của các nhóm gồm các biên

@eq:exot-bp-order cần các số Bernoulli. Chúng bắt đầu với $B_0 = 1$, và với $m \geq 1$, ta có
$$ B_m = -\frac{1}{m+1} \sum_{i=0}^{m-1} \binom{m+1}{i} B_i . $$ {#eq:exot-bernoulli}

::: algorithm alg:exot-boundary-orders (Cấp của $bP_{4k}$)
Đầu vào: một số nguyên $K \geq 2$.

1. Đặt $B_0 = 1$. Với $m = 1, \dots, 2K$, tính $B_m$ bằng @eq:exot-bernoulli.
2. Với $k = 2, \dots, K$, viết $4|B_{2k}|/k$ thành một phân số tối giản. Nhân tử số của nó với $2^{2k-2}(2^{2k-1} - 1)$.

Đầu ra: cấp của $bP_8, bP_{12}, \dots, bP_{4K}$.
:::

*Tại sao thuật toán đúng.* Các số Bernoulli được định nghĩa bằng $x/(e^x - 1) = \sum B_m x^m/m!$. Hãy nhân phương trình này với $e^x - 1 = \sum_{r \geq 1} x^r/r!$ và so sánh các hệ số của $x^{m+1}$ ở hai vế. Với $m \geq 1$, ta được $\sum_{i=0}^{m} \binom{m+1}{i} B_i = 0$. Số hạng ứng với $i = m$ là $(m+1)B_m$, và @eq:exot-bernoulli suy ra từ đó. Bước 2 là @eq:exot-bp-order.

Tử số cần các phân số chính xác: một số đã làm tròn thì không có tử số. Kiểu `big.Rat` của Go giữ mỗi phân số ở dạng tối giản.

```go file=examples/G9/spheres/orders.go region=bernoulli
// Bernoulli returns the numbers B_0, B_1, ..., B_top with B_1 = -1/2. They
// come from the rule that binom(m+1, 0) B_0 + ... + binom(m+1, m) B_m = 0 for
// all m >= 1.
func Bernoulli(top int) []*big.Rat {
    b := []*big.Rat{big.NewRat(1, 1)}
    for m := 1; m <= top; m++ {
        sum := new(big.Rat)
        for i, bi := range b {
            c := new(big.Int).Binomial(int64(m+1), int64(i))
            sum.Add(sum, new(big.Rat).Mul(new(big.Rat).SetInt(c), bi))
        }
        b = append(b, sum.Mul(sum, big.NewRat(-1, int64(m+1))))
    }
    return b
}
```

```go file=examples/G9/spheres/orders.go region=orders
// BoundaryOrder returns the order of the group of homotopy spheres of
// dimension 4k-1 that bound a parallelizable manifold, for k >= 2. The
// argument b2k is the Bernoulli number B_2k.
func BoundaryOrder(k int, b2k *big.Rat) *big.Int {
    c := new(big.Rat).Mul(big.NewRat(4, int64(k)), new(big.Rat).Abs(b2k))
    one := big.NewInt(1)
    order := new(big.Int).Lsh(one, uint(2*k-1))
    order.Sub(order, one)
    order.Lsh(order, uint(2*k-2))
    return order.Mul(order, c.Num())
}

// BoundaryOrders returns the orders for k = 2, ..., top. Entry i belongs to
// k = i + 2, and so to the dimension 4i + 7.
func BoundaryOrders(top int) []*big.Int {
    b := Bernoulli(2 * top)
    var list []*big.Int
    for k := 2; k <= top; k++ {
        list = append(list, BoundaryOrder(k, b[2*k]))
    }
    return list
}
```

| $k$ | số chiều $4k - 1$ | $2^{2k-2}(2^{2k-1} - 1)$ | tử số của $4\lvert B_{2k} \rvert/k$ | cấp của $bP_{4k}$ |
| --- | --- | --- | --- | --- |
| 2 | 7 | 28 | 1 | 28 |
| 3 | 11 | 496 | 2 | 992 |
| 4 | 15 | 8128 | 1 | 8128 |
| 5 | 19 | 130816 | 2 | 261632 |
| 6 | 23 | 2096128 | 691 | 1448424448 |
| 7 | 27 | 33550336 | 2 | 67100672 |
| 8 | 31 | 536854528 | 3617 | 1941802827776 |
| 9 | 35 | 8589869056 | 87734 | 753623571759104 |
| 10 | 39 | 137438691328 | 174611 | 23998307331473408 |

Bốn hàng đầu tiên là @ex:exot-bp-orders. Với $k = 6$, số nguyên tố $691$ xuất hiện. Nó là tử số của $|B_{12}| = \frac{691}{2730}$. Với $k$ lớn, cấp tăng nhanh hơn các lũy thừa của mọi số cố định, vì các số Bernoulli cũng tăng như thế. Trong số chiều $39$ đã có hơn $10^{16}$ mặt cầu lạ.

::: check chk:exot-computing
1. Hãy dùng @alg:exot-numbers cho $M_{5,-4}$. Hai kết quả có phù hợp với nhau không?
2. Hãy chứng tỏ trực tiếp rằng $32$ là ước của $p - 4\sigma$ với mọi phân thớ $W_{h,1-h}$.
3. Một người bạn quên tử số trong Bước 2 của @alg:exot-boundary-orders. Với những $k$ nào trong bảng, kết quả vẫn đúng? Người bạn đó được số nào với $k = 3$?
:::
