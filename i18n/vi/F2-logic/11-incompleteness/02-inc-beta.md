---
title: Mã hóa dãy trong số học
source: content/F2-logic/11-incompleteness/02-inc-beta.md
source_hash: "12e23198"
translator: agent
reviewed_by: ""
---

Chương trình của @prop:inc-derivation-check làm việc với các dãy hữu hạn: dãy ký hiệu của một công thức, và các nút của một cây. Một công thức của $\mathcal{L}_A$ chỉ nói về các số, với $0$, $S$, $+$, $\cdot$ và $<$. Nó không có ký hiệu cho phép lũy thừa trong $p_i^{a_i + 1}$, và không có cách trực tiếp nào để nói “có một dãy”. Hàm $\beta$ của Gödel giải quyết vấn đề này. Nó mã hóa một dãy hữu hạn có độ dài bất kỳ bằng hai số, và nó được định nghĩa chỉ với $+$ và $\cdot$.

::: definition def:inc-beta (Hàm β của Gödel)
**Hàm β của Gödel** là hàm $\beta : \mathbb{N}^3 \to \mathbb{N}$ với
$$ \beta(c, d, i) = \text{số dư của } c \text{ khi chia cho } 1 + (i + 1) d . $$
:::

::: lean def:inc-beta
:::

Đồ thị của $\beta$ được định nghĩa trong $\mathfrak{N}$ bởi một công thức bị chặn. Công thức $B(c, d, i, w)$ dưới đây nói rằng $w = \beta(c, d, i)$:
$$ w < S(S(i) \cdot d) \wedge \exists q < S(c) \; \bigl( c = q \cdot S(S(i) \cdot d) + w \bigr) . $$
Theo @prop:pa-delta-zero-absolute, $\mathsf{Q}$ quyết định mỗi trường hợp riêng của $B$ với các số hạng số.

::: theorem thm:inc-beta (Bổ đề β)
Với mỗi dãy hữu hạn $a_0, a_1, \dots, a_k$ các số tự nhiên, có $c, d \in \mathbb{N}$ với $\beta(c, d, i) = a_i$ với mỗi $i \leq k$.
:::

::: proof
Cho $s$ là số lớn nhất trong các số $k, a_0, \dots, a_k$, và đặt $d = s!$. Đặt $m_i = 1 + (i + 1) d$ với $i \leq k$.

Thứ nhất, các $m_i$ nguyên tố cùng nhau từng đôi. Cho $i < j \leq k$, và giả sử một số nguyên tố $p$ chia hết $m_i$ và $m_j$. Khi đó $p$ chia hết
$$ (j + 1) m_i - (i + 1) m_j = (j + 1) - (i + 1) = j - i . $$
Vậy $p \leq j - i \leq k \leq s$, và $p$ chia hết $s! = d$. Nhưng $p$ chia hết $m_i = 1 + (i + 1) d$, nên $p$ chia hết $1$, điều này sai.

Thứ hai, $a_i \leq s \leq d < m_i$ với mỗi $i$. Theo định lý phần dư Trung Hoa (@thm:chinese-remainder), áp dụng $k$ lần, có $c$ với $c \equiv a_i \pmod{m_i}$ với mỗi $i \leq k$. Vì $0 \leq a_i < m_i$, số dư của $c$ khi chia cho $m_i$ là $a_i$, tức là $\beta(c, d, i) = a_i$.
:::

::: lean thm:inc-beta
:::

Số $d$ của chứng minh thường lớn hơn mức cần thiết rất nhiều. Với dãy $3, 1, 4, 1, 5$, chứng minh lấy $s = 5$ và $d = 120$, và các môđun $121, 241, 361, 481, 601$. Nhưng $d = 6$ cũng dùng được: các môđun $7, 13, 19, 25, 31$ nguyên tố cùng nhau từng đôi và lớn hơn các phần tử của dãy. @fig:inc-beta cho thấy việc giải mã.

::: figure fig:inc-beta {fig=f2-inc-beta width=0.95}
Dãy $3, 1, 4, 1, 5$ được mã hóa bằng hai số $c = 763\,101$ và $d = 6$. Phần tử thứ $i$ là số dư của $c$ khi chia cho $1 + (i + 1) d$, nên năm môđun là $7, 13, 19, 25, 31$. Số $c$ là số nhỏ nhất có năm số dư này, tìm được nhờ định lý phần dư Trung Hoa.
:::

::: algorithm alg:inc-beta (Tham số cho hàm β)
Đầu vào: một dãy $a_0, \dots, a_k$. Đầu ra: $c$ và $d$ với $\beta(c, d, i) = a_i$ với $i \leq k$.

1. cho $s$ là số lớn nhất trong $k, a_0, \dots, a_k$, và $d = s!$
2. đặt $c = 0$ và $M = 1$
3. với $i = 0, 1, \dots, k$: đặt $m = 1 + (i + 1) d$; tìm $t < m$ với $c + t M \equiv a_i \pmod{m}$, dùng nghịch đảo của $M$ theo môđun $m$; thay $c$ bằng $c + t M$ và $M$ bằng $M m$
4. trả về $c$ và $d$
:::

Sau bước 3 với $i$, số $c$ có các số dư đúng với các môđun $m_0, \dots, m_i$, và $M$ là tích của chúng. Nghịch đảo tồn tại vì $M$ và $m$ nguyên tố cùng nhau. Đây là chứng minh của @thm:chinese-remainder thực hiện từng môđun một.

```go file=examples/F2/godel/beta.go region=beta

// FindBeta returns c and d with β(c, d, i) = a[i] for each i, as in the proof of Theorem thm:inc-beta. It takes
// d = s! for s the largest of k and the entries, where a has k + 1 entries, so that the moduli 1 + (i + 1)d are
// pairwise coprime and larger than the entries. Then the Chinese remainder theorem gives c below their product.
func FindBeta(a []int64) (c, d *big.Int) {
    s := int64(len(a) - 1)
    for _, x := range a {
        s = max(s, x)
    }
    d = big.NewInt(1)
    for j := int64(2); j <= s; j++ {
        d.Mul(d, big.NewInt(j))
    }
    c, M := big.NewInt(0), big.NewInt(1) // c solves the congruences for the entries so far, modulo M
    for i, x := range a {
        m := new(big.Int).Mul(big.NewInt(int64(i)+1), d)
        m.Add(m, big.NewInt(1))
        // Find c' = c + tM with c' ≡ x (mod m): t = (x − c)·M⁻¹ mod m.
        t := new(big.Int).Sub(big.NewInt(x), c)
        t.Mul(t, new(big.Int).ModInverse(M, m))
        t.Mod(t, m)
        c.Add(c, t.Mul(t, M))
        M.Mul(M, m)
    }
    return c, d
}
```

Các bài kiểm thử chạy @alg:inc-beta trên mỗi dãy có độ dài không quá $3$ với các phần tử không quá $20$, và trên $3000$ dãy ngẫu nhiên có độ dài từ $4$ đến $6$, và kiểm tra từng phần tử bằng $\beta$.

## Đệ quy với phép cộng và phép nhân

Bổ đề $\beta$ cho phép một công thức nói “có một dãy hữu hạn với các tính chất này”. Một hàm định nghĩa bằng đệ quy là giá trị ở cuối một dãy các phép tính, nên đồ thị của nó trở nên định nghĩa được. Chẳng hạn, $y = 2^x$ đúng trong $\mathfrak{N}$ khi và chỉ khi có một dãy $a_0, \dots, a_x$ với $a_0 = 1$, $a_{i + 1} = 2 a_i$ với $i < x$, và $a_x = y$. Theo @thm:inc-beta, điều này đúng khi và chỉ khi
$$ \exists c \, \exists d \; \Bigl( B(c, d, 0, \bar{1}) \wedge \forall i < x \; \exists w < S(c) \; \bigl( B(c, d, i, w) \wedge B(c, d, S(i), w + w) \bigr) \wedge B(c, d, x, y) \Bigr) $$
đúng tại $x$ và $y$. Cùng phương pháp đó định nghĩa $p_i$, mã $\langle a_1, \dots, a_k \rangle$ và mỗi bước của chương trình của @prop:inc-derivation-check. Lượng từ $\exists w$ bị chặn, vì $\beta(c, d, i) \leq c$. Vậy công thức có dạng $\exists c \, \exists d \; \theta$ với $\theta$ bị chặn, và nó tương đương trong $\mathfrak{N}$ với một công thức $\Sigma_1$ $\exists e \; \theta'$, trong đó $e$ chặn $c$ và $d$. @sec:inc-representable phát biểu những gì suy ra từ đó.

::: check chk:inc-beta
1. Tính $\beta(100, 2, i)$ với $i = 0, 1, 2, 3$.
2. Tại sao chứng minh của @thm:inc-beta cần $s \geq k$, chứ không chỉ $s \geq a_i$ với mỗi $i$?
3. Viết một công thức định nghĩa tập $\{(x, y) : y = x!\}$ trong $\mathfrak{N}$, theo kiểu của công thức cho $2^x$.
:::
