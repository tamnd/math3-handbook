---
title: "Định lý cấu trúc"
source: content/A7-commutative-algebra/03-noetherian-artinian/06-nart-structure.md
source_hash: "c7242f70"
translator: agent
reviewed_by: ""
---

Ta có $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$, và mỗi nhân tử có một iđêan nguyên tố. Mọi vành Artin đều tách theo cách này. Các nhân tử là các vành địa phương của Chương 2 tại các điểm của phổ.

::: theorem thm:nart-structure (Định lý cấu trúc cho vành Artin)
Cho $A$ là một vành Artin với các iđêan tối đại $\mathfrak{m}_1, \dots, \mathfrak{m}_r$. Khi đó ánh xạ tự nhiên
$$ A \longrightarrow A_{\mathfrak{m}_1} \times A_{\mathfrak{m}_2} \times \dots \times A_{\mathfrak{m}_r} $$ {#eq:nart-structure}
là một đẳng cấu, và mỗi $A_{\mathfrak{m}_i}$ là một vành địa phương Artin. Nếu $A \cong B_1 \times \dots \times B_s$ với các vành địa phương Artin $B_j$, thì $s = r$, và sau khi đánh số lại, $B_i \cong A_{\mathfrak{m}_i}$.
:::

::: lean thm:nart-structure
:::

Đây là **định lý cấu trúc cho vành Artin**. Sau đây là chứng minh phần thứ nhất; tính duy nhất là @exr:nart-structure-unique.

::: proof
Theo @cor:nart-artinian-radical, $(\mathfrak{m}_1 \cdots \mathfrak{m}_r)^N = 0$ với một $N$ nào đó, nên $\mathfrak{m}_1^N \mathfrak{m}_2^N \cdots \mathfrak{m}_r^N = 0$. Các iđêan tối đại phân biệt thì nguyên tố cùng nhau, và các lũy thừa của chúng cũng vậy (A4, @lem:rcrt-coprime-product). Định lý phần dư Trung Hoa (A4, @thm:rcrt-crt) cho
$$ A \cong A/\mathfrak{m}_1^N \times \dots \times A/\mathfrak{m}_r^N . $$
Một iđêan nguyên tố của $A/\mathfrak{m}_i^N$ đến từ một iđêan nguyên tố của $A$ chứa $\mathfrak{m}_i^N$, do đó chứa $\mathfrak{m}_i$. Vậy $A/\mathfrak{m}_i^N$ có một iđêan nguyên tố duy nhất là $\mathfrak{m}_i/\mathfrak{m}_i^N$; nó là vành địa phương, và là Artin vì là một thương của $A$.

Còn lại là đồng nhất $A/\mathfrak{m}_i^N$ với $A_{\mathfrak{m}_i}$. Địa phương hóa tại $\mathfrak{m}_i$ giao hoán với các tích hữu hạn. Với $j \neq i$, chọn $s \in \mathfrak{m}_j^N$ với $s \notin \mathfrak{m}_i$. Phần tử này tác động như $0$ trên $A/\mathfrak{m}_j^N$ và trở thành khả nghịch tại $\mathfrak{m}_i$, nên $(A/\mathfrak{m}_j^N)_{\mathfrak{m}_i} = 0$. Trong vành địa phương $A/\mathfrak{m}_i^N$, mọi phần tử nằm ngoài $\mathfrak{m}_i$ đã khả nghịch sẵn, nên $(A/\mathfrak{m}_i^N)_{\mathfrak{m}_i} = A/\mathfrak{m}_i^N$. Do đó $A_{\mathfrak{m}_i} \cong A/\mathfrak{m}_i^N$. Ánh xạ hợp $A \to A_{\mathfrak{m}_i} \cong A/\mathfrak{m}_i^N$ gửi $a$ tới lớp của nó, nên nó là ánh xạ thương. Vậy ánh xạ @eq:nart-structure là đẳng cấu ở trên.
:::

Ngược lại, một tích hữu hạn các vành Artin là vành Artin, theo lập luận của phần 4 trong @prop:nart-stability với các xích giảm. Vậy các vành Artin chính là các tích hữu hạn của các vành địa phương Artin.

## Các phần tử lũy đẳng

Một vành địa phương chỉ có các phần tử lũy đẳng $0$ và $1$. Nếu $e^2 = e$, thì $e(1 - e) = 0$, và $e$ cùng $1 - e$ không thể cùng nằm trong iđêan tối đại, vì tổng của chúng là $1$. Một trong hai phần tử là khả nghịch, nên phần tử kia bằng $0$. Do đó các phần tử lũy đẳng của $\prod_{i = 1}^r A_{\mathfrak{m}_i}$ là $2^r$ bộ gồm các số không và số một. Điều này khớp với @prop:prsp-idempotents: phổ là rời rạc với $r$ điểm, và nó có $2^r$ tập con, tất cả đều vừa mở vừa đóng.

::: example ex:nart-z360 (Các phần tử lũy đẳng của $\mathbb{Z}/360$)
Ở đây $360 = 8 \cdot 9 \cdot 5$ và $\mathbb{Z}/360 \cong \mathbb{Z}/8 \times \mathbb{Z}/9 \times \mathbb{Z}/5$. Phần tử lũy đẳng bằng $1$ trong $\mathbb{Z}/8$ và bằng $0$ trong các nhân tử còn lại là $225$. Thật vậy, $225 = 28 \cdot 8 + 1$ và $225 = 45 \cdot 5 = 25 \cdot 9$. Tương tự, $280$ thuộc về $\mathbb{Z}/9$ và $216$ thuộc về $\mathbb{Z}/5$. Các tổng của chúng cho năm phần tử lũy đẳng còn lại $0$, $145$, $81$, $136$, $1$ (@fig:nart-structure).
:::

::: figure fig:nart-structure {fig=a7-nart-structure width=0.7}
Tám phần tử lũy đẳng của $\mathbb{Z}/360$ là các đỉnh của một hình lập phương. Ba cạnh tại $0$ dẫn tới $225$, $280$ và $216$, các phần tử lũy đẳng của các nhân tử $\mathbb{Z}/8$, $\mathbb{Z}/9$ và $\mathbb{Z}/5$. Mỗi đỉnh là tổng của các phần tử lũy đẳng của những nhân tử mà tại đó nó bằng $1$, lấy theo môđun $360$.
:::

::: algorithm alg:nart-split-zn (Các nhân tử địa phương của $\mathbb{Z}/n$)
Đầu vào: $n \ge 2$. Đầu ra: với mỗi số nguyên tố $p \mid n$, lũy thừa nguyên tố $q = p^e$ là lũy thừa lớn nhất chia hết $n$, cùng phần tử lũy đẳng của nhân tử $\mathbb{Z}/q$.

1. Phân tích $n$ thành các lũy thừa nguyên tố $q_1, \dots, q_r$.
2. Với mỗi $q = q_i$, đặt $m = n/q$ và tìm $u$ với $mu \equiv 1 \pmod q$ bằng thuật toán Euclid.
3. Phần tử lũy đẳng là $e = mu \bmod n$. Nó bằng $1$ theo môđun $q$ và bằng $0$ theo môđun $m$.
4. Các phần tử lũy đẳng của $\mathbb{Z}/n$, gồm $2^r$ phần tử, là các tổng của các tập con của $\{e_1, \dots, e_r\}$.
:::

```go file=examples/A7/artinian/artinian.go region=split-zn
for i, q := range rings.PrimePowers(n) {
    e := 0
    for r := q; r > 1; r /= ps[i] {
        e++
    }
    m := n / q           // the product of the other prime powers
    u := inverse(m%q, q) // m u = 1 modulo q, by the Euclidean algorithm
    idem := m * u % n    // 1 modulo q and 0 modulo m
    fs = append(fs, Factor{P: ps[i], E: e, Q: q, Idem: idem})
}
```

## Vành đa thức theo môđun $f$

Cho $k$ là một trường và $f \in k[x]$ là đa thức monic bậc $d \ge 1$, với phân tích $f = g_1^{e_1} \cdots g_r^{e_r}$ thành các đa thức monic bất khả quy phân biệt. Các iđêan tối đại của $k[x]/(f)$ là các $(g_i)$, và định lý phần dư Trung Hoa cho
$$ k[x]/(f) \cong k[x]/(g_1^{e_1}) \times \dots \times k[x]/(g_r^{e_r}) . $$ {#eq:nart-split-poly}
Nhân tử $k[x]/(g_i^{e_i})$ là vành địa phương với trường thặng dư $k[x]/(g_i)$. Vậy hình dạng của $k[x]/(f)$ phụ thuộc vào cách $f$ phân tích trên $k$.

::: example ex:nart-x4 (Vành $k[x]/(x^4 - 1)$ trên ba trường)
Trên $\mathbb{Q}$, ta có $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, nên $\mathbb{Q}[x]/(x^4 - 1) \cong \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(i)$, một tích các trường. Trên $\mathbb{F}_5$, đa thức này có bốn nghiệm $1, 2, 3, 4$, nên vành là $\mathbb{F}_5^4$. Trên $\mathbb{F}_2$, ta có $x^4 - 1 = (x + 1)^4$, nên $\mathbb{F}_2[x]/(x^4 - 1)$ là vành địa phương, với iđêan tối đại $(x + 1)$ và chỉ có các phần tử lũy đẳng $0$ và $1$.
:::

::: algorithm alg:nart-split-poly (Các nhân tử địa phương của $\mathbb{F}_p[x]/(f)$)
Đầu vào: một số nguyên tố $p$ và một đa thức monic $f \in \mathbb{F}_p[x]$ có bậc ít nhất $1$. Đầu ra: các nhân tử $g^e$ của @eq:nart-split-poly, mỗi nhân tử cùng phần tử lũy đẳng của nó.

1. Với $d = 1, 2, \dots$ chừng nào $2d$ còn không vượt quá bậc của phần còn lại của $f$, chia bỏ mọi đa thức monic $g$ bậc $d$ nhiều lần nhất có thể. Một đa thức $g$ như vậy là bất khả quy, vì các nhân tử bậc thấp hơn của nó đã bị chia bỏ hết.
2. Nếu còn lại một phần có bậc ít nhất $1$, thì phần đó bất khả quy, với số mũ $1$.
3. Với mỗi nhân tử $q = g^e$, đặt $m = f/q$. Khi đó $e_q = m \cdot (m^{-1} \bmod q) \bmod f$ bằng $1$ theo môđun $q$ và bằng $0$ theo môđun $m$.
:::

```go file=examples/A7/artinian/artinian.go region=split-poly
rest := f
for d := 1; 2*d <= len(rest)-1; d++ {
    pd := 1
    for i := 0; i < d; i++ {
        pd *= p
    }
    for c := 0; c < pd; c++ { // every monic g of degree d; one that divides rest is irreducible
        g, e := monic(d, c, p), 0
        for {
            q, r := divmod(rest, g, p)
            if len(r) > 0 {
                break
            }
            rest, e = q, e+1
        }
        if e > 0 {
            fs = append(fs, PolyFactor{G: g, E: e})
        }
    }
}
if len(rest) > 1 { // what is left has no factor of degree at most half its own, so it is irreducible
    fs = append(fs, PolyFactor{G: rest, E: 1})
}
for i := range fs {
    q := Poly{1}
    for j := 0; j < fs[i].E; j++ {
        q = mul(q, fs[i].G, p)
    }
    m, _ := divmod(f, q, p)                                  // f = q m with q and m coprime
    _, fs[i].Idem = divmod(mul(m, invMod(m, q, p), p), f, p) // 1 modulo q and 0 modulo m
}
```

Các bài kiểm thử xác nhận rằng $\mathbb{F}_2[x]/(x^4 - 1)$ có một nhân tử $(x + 1)^4$ với phần tử lũy đẳng $1$. Trên $\mathbb{F}_5$, chúng tìm được bốn nhân tử tuyến tính có các phần tử lũy đẳng cộng lại bằng $1$. Trên $\mathbb{F}_3$, các nhân tử là $x - 1$, $x + 1$ và $x^2 + 1$. Phép chia thử chậm khi bậc lớn. Phương pháp Berlekamp của A4, Chương 6, phân tích nhanh hơn, bằng đại số tuyến tính trên $\mathbb{F}_p$ (A4, @ex:irrt-berlekamp).

::: check chk:nart-structure
1. Tách $\mathbb{Z}/72$ thành các vành địa phương và liệt kê các phần tử lũy đẳng của nó.
2. Vành $\mathbb{R}[x]/(x^2 + 1)^2$ có là vành địa phương không? Còn $\mathbb{C}[x]/(x^2 + 1)^2$ thì sao?
3. Tìm phần tử lũy đẳng của nhân tử $\mathbb{F}_5[x]/(x - 1)$ của $\mathbb{F}_5[x]/(x^4 - 1)$.
:::
