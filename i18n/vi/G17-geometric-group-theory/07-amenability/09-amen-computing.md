---
title: "Tính toán"
source: content/G17-geometric-group-theory/07-amenability/09-amen-computing.md
source_hash: "2f7723ea"
translator: agent
reviewed_by: ""
---

Ba số $h(G, S)$, $\|A\|$ và $p_{2n}(1)$ thuộc về một đồ thị vô hạn. Một máy tính có thể xét các phần hữu hạn của nó. Khi đó ta được giá trị ở phía nào của giá trị thật?

::: proposition prop:amen-finite-bounds (Các cận từ những phần hữu hạn)
1. Cho $\lambda_R$ là giá trị lớn nhất của $\langle Af, f \rangle$ với các hàm $f$ có $\|f\| = 1$ và bằng $0$ bên ngoài hình cầu $B(R)$. Khi đó $\lambda_R$ tăng theo $R$, và $\lambda_R \to \|A\|$.
2. Các căn $p_{2n}(1)^{1/2n}$ tăng theo $n$, và giới hạn của chúng là $\|A\|$.
3. Mỗi tập hữu hạn khác rỗng $F$ cho $h(G, S) \leq |\partial F| / |F|$ và $\|A\| \geq 1 - |\partial F| / (|S| \, |F|)$.
:::

::: proof
*1.* Một hình cầu lớn hơn cho phép nhiều hàm hơn. Mỗi $f$ có giá hữu hạn đều bằng $0$ bên ngoài một hình cầu nào đó, và $|\langle Af, f \rangle| \leq \langle A|f|, |f| \rangle$. Để tính chuẩn, chỉ cần các $f$ này, như ta đã thấy trong Mục 7.6. *2.* Trong chứng minh của @thm:amen-return, $p_{2n}(1)^{1/2n}$ là trung bình nhân của $n$ thương đầu tiên, và các thương này tăng. *3.* Đây là định nghĩa của $h$ và @eq:amen-indicator.
:::

Vậy cả ba phương pháp đều cho một cận dưới của $\|A\|$. Nếu một nhóm là amenable, chúng có thể cho thấy rằng $\|A\|$ gần $1$. Chúng không bao giờ chứng minh được rằng một nhóm không amenable. Muốn vậy, ta cần một lập luận xét toàn bộ nhóm, chẳng hạn một ánh xạ như trong @thm:amen-two-to-one.

::: algorithm alg:amen-returns (Đếm chính xác các lần quay lại)
Đầu vào: một dạng chuẩn tắc cho các phần tử, tập phần tử sinh $S$, và $n$. Đầu ra: số $c_{2k}$ các từ độ dài $2k$ với giá trị $1$, với $k \leq n$.

1. Bắt đầu với hàm $w_0 = \delta_1$. Hàm này đếm các từ độ dài $0$ theo giá trị của chúng.
2. Với $k = 1, \dots, n$, tính $w_k(y) = \sum_{s \in S} w_{k-1}(ys^{-1})$ và $c_{2k} = \sum_x w_k(x)^2$.
:::

Bước 2 là đúng. Thật vậy, một từ độ dài $2k$ với giá trị $1$ gồm một từ với giá trị $x$ và một từ với giá trị $x^{-1}$. Hai loại từ này có số lượng bằng nhau. Vậy ta chỉ cần hình cầu $B(n)$ để đếm các lần quay lại đến $2n$ bước.

```go file=examples/G17/amenable/amenable.go region=returns
// Returns gives, for k = 0, ..., n, the number of words of length 2k over
// gens whose product is 1. It needs len(gens)^n < 2^64. The list gens
// contains the inverse of each of its elements.
func Returns[E comparable](one E, gens []E, mul func(g, s E) E, n int) []*big.Int {
    words := map[E]uint64{one: 1} // the number of words of length k that end at x
    counts := []*big.Int{big.NewInt(1)}
    for k := 1; k <= n; k++ {
        next := map[E]uint64{}
        for x, c := range words {
            for _, s := range gens {
                next[mul(x, s)] += c
            }
        }
        words = next
        sum, sq := new(big.Int), new(big.Int)
        for _, c := range words {
            sq.SetUint64(c)
            sum.Add(sum, sq.Mul(sq, sq))
        }
        counts = append(counts, sum)
    }
    return counts
}
```

::: algorithm alg:amen-ratio (Tỉ số nhỏ nhất trong một họ)
Đầu vào: các tập hữu hạn khác rỗng $F_1, \dots, F_m$ và các phần tử sinh. Đầu ra: một chỉ số $i$ mà $|\partial F_i| / |F_i|$ nhỏ nhất, cùng với tỉ số này dưới dạng phân số.

1. Với mỗi $i$, đếm các cặp $(x, s)$ có $x \in F_i$ và $xs \notin F_i$, như trong @eq:amen-count.
2. So sánh các phân số một cách chính xác.
:::

```go file=examples/G17/amenable/amenable.go region=ratio
// Boundary counts the edges of the Cayley graph that leave the finite set f.
func Boundary[E comparable](f map[E]bool, gens []E, mul func(g, s E) E) int {
    edges := 0
    for x := range f {
        for _, s := range gens {
            if !f[mul(x, s)] {
                edges++
            }
        }
    }
    return edges
}

// Least returns the index of a set with the least ratio of boundary to size
// in a family of finite nonempty sets, and this ratio as a fraction.
func Least[E comparable](sets []map[E]bool, gens []E, mul func(g, s E) E) (int, *big.Rat) {
    best, least := -1, new(big.Rat)
    for i, f := range sets {
        r := big.NewRat(int64(Boundary(f, gens, mul)), int64(len(f)))
        if best < 0 || r.Cmp(least) < 0 {
            best, least = i, r
        }
    }
    return best, least
}
```

Với các tập $F_1, \dots, F_{10}$ của @ex:amen-lamplighter, chương trình trả về tập cuối cùng và tỉ số $\frac15$. Trong nhóm Heisenberg, lấy hình hộp gồm các phần tử $(p, q, r) = z^ry^qx^p$ với $0 \leq p, q < n$ và $0 \leq r < n^2$. Các phần tử sinh $x^{\pm 1}$ thay đổi $p$, và có $2n^3$ cạnh đi ra khỏi hình hộp theo các hướng này. Phần tử sinh $y$ đổi $q$ thành $q + 1$ và $r$ thành $r + p$. Nó đi ra khỏi hình hộp từ $n^3$ phần tử có $q = n - 1$, và từ $(n - 1) \sum_p p = \frac12n(n - 1)^2$ phần tử khác. Với $y^{-1}$, ta đếm được cùng số cạnh như vậy, từ phía bên kia của hình hộp. Tổng cộng, ta có
$$ \frac{|\partial F|}{|F|} = \frac{4n^3 + n(n - 1)^2}{n^4} < \frac5n . $$ {#eq:amen-heisenberg}
Với $n = 10$, có $4810$ cạnh cho $10000$ phần tử. Bảng tiếp theo có các căn từ @alg:amen-returns và các cận $\lambda_R$ từ phép lặp $f \mapsto \frac12(f + Af)$ trên hình cầu.

| Cận dưới của $\lVert A \rVert$ | $\mathbb{Z}^2$ | Heisenberg | $L_2$ | $F_2$ |
| --- | --- | --- | --- | --- |
| căn của $p_{10}(1)$ | 0.7555 | 0.6793 | 0.7565 | 0.6726 |
| căn của $p_{20}(1)$ | 0.8406 | 0.7672 | 0.8218 | 0.7336 |
| căn của $p_{40}(1)$ | 0.9014 | 0.8460 | 0.8741 | 0.7798 |
| $\lambda_5$ | | 0.8623 | | 0.7958 |
| $\lambda_{10}$ | | 0.9604 | | 0.8404 |
| $\lVert A \rVert$ | 1 | 1 | 1 | 0.8660 |

Với cùng một bán kính, hình cầu cho một cận tốt hơn các căn, vì $f$ tốt nhất được chọn cho hình cầu đó. Sau $40$ bước, căn của nhóm Heisenberg vẫn nhỏ hơn $\frac{\sqrt3}{2}$, nên số này thậm chí không loại trừ được chuẩn của nhóm tự do. Cận $\lambda_{10}$ thì loại trừ được.

::: pitfall
Các quan hệ của một nhóm có thể dài. Ba số đầu tiên đếm các lần quay lại của nhóm Heisenberg là $4$, $28$ và $232$, giống như của $F_2$. Lý do là quan hệ ngắn nhất của nó mà không phải là hệ quả của $ss^{-1} = 1$ có độ dài $8$. Các hình cầu nhỏ không quyết định được một nhóm có amenable hay không.
:::

::: check chk:amen-computing
1. Số $\lambda_{10} = 0.9604$ cho cận nào của $h$ đối với nhóm Heisenberg theo @thm:amen-cheeger? Hình hộp với $n = 10$ có tốt hơn không?
2. Dùng @alg:amen-returns để tính tay $c_2$ và $c_4$ của $\mathbb{Z}$.
3. Một chương trình tìm ra $p_{2n}(1)^{1/2n} = 0.97$ cho một nhóm. Nhóm đó có thể không amenable không?
:::
