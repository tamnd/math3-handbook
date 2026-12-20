---
title: Định lý cấu trúc, dạng ước sơ cấp
source: content/A4-rings/09-pid-modules/06-snf-elementary.md
source_hash: "8c27e46a"
translator: agent
reviewed_by: ""
---

Các nhân tử bất biến có thể được tách thêm nữa. Định lý phần dư Trung Hoa của Chương 7 tách một môđun cyclic $R/(d)$ thành các mảnh, mỗi mảnh ứng với một nhân tử bất khả quy của $d$.

::: proposition prop:snf-crt-split (Tách một môđun cyclic)
Cho $R$ là một miền iđêan chính, và cho $d = u p_1^{e_1} \cdots p_k^{e_k}$ với $u$ khả nghịch, $p_1, \dots, p_k$ bất khả quy và đôi một không liên kết, và $e_i \geq 1$. Khi đó
$$ R/(d) \cong R/(p_1^{e_1}) \oplus \dots \oplus R/(p_k^{e_k}) $$
như các $R$-môđun, qua $a + (d) \mapsto (a + (p_1^{e_1}), \dots, a + (p_k^{e_k}))$.
:::

::: proof
Với $i \neq j$, các phần tử $p_i^{e_i}$ và $p_j^{e_j}$ không có nhân tử bất khả quy chung, nên theo tính phân tích duy nhất chúng có ước chung lớn nhất $1$. Theo @prop:ufd-pid-bezout, $(p_i^{e_i}) + (p_j^{e_j}) = R$, nên các iđêan đôi một nguyên tố cùng nhau. Tích của chúng là $(p_1^{e_1} \cdots p_k^{e_k}) = (d)$. Theo @thm:rcrt-crt, ánh xạ trong phát biểu là một đẳng cấu vành $R/(d) \to R/(p_1^{e_1}) \times \dots \times R/(p_k^{e_k})$. Nó bảo toàn tổng và phép nhân với các phần tử của $R$, nên nó là một đẳng cấu $R$-môđun, và tích của hữu hạn môđun là tổng trực tiếp của chúng.
:::

::: lean prop:snf-crt-split
:::

::: definition def:snf-elementary-divisors (Ước sơ cấp của một môđun)
Cho $M$ là một $R$-môđun hữu hạn sinh với các nhân tử bất biến $d_1, \dots, d_t$. Viết mỗi $d_i$ thành một phần tử khả nghịch nhân với một tích các lũy thừa $p^e$, $e \geq 1$, của các phần tử bất khả quy đôi một không liên kết. Các lũy thừa $p^e$ xuất hiện, với mọi $i$ gộp lại và tính cả lặp lại, là **các ước sơ cấp của môđun** $M$. Mỗi ước được xác định sai khác một phần tử khả nghịch.
:::

::: theorem thm:snf-elementary (Dạng ước sơ cấp)
Cho $M$ là một môđun hữu hạn sinh trên một miền iđêan chính $R$, có hạng $s$.

1. $M \cong R^s \oplus R/(q_1) \oplus \dots \oplus R/(q_l)$, trong đó $q_1, \dots, q_l$ là các ước sơ cấp của $M$.
2. Cho $q_1, \dots, q_l$ là các lũy thừa $p^e$ bất kỳ, $e \geq 1$, của các phần tử bất khả quy. Với mỗi $p$ bất khả quy, sai khác phần tử liên kết, liệt kê các số mũ của các lũy thừa của $p$ trong các $q_j$ là $a_1(p) \geq a_2(p) \geq \dots$, với $a_i(p) = 0$ sau cuối danh sách. Cho $t$ là độ dài lớn nhất của một danh sách như vậy, và đặt
$$ d_{t + 1 - i} = \prod_p p^{a_i(p)} \qquad (1 \leq i \leq t) . $$
Khi đó $d_1 \mid d_2 \mid \dots \mid d_t$, không $d_i$ nào khả nghịch, và $R/(q_1) \oplus \dots \oplus R/(q_l) \cong R/(d_1) \oplus \dots \oplus R/(d_t)$.
:::

::: proof
Phần 1. Theo @thm:snf-structure, $M \cong R^s \oplus R/(d_1) \oplus \dots \oplus R/(d_t)$. Tách mỗi $R/(d_i)$ theo @prop:snf-crt-split.

Phần 2. Với mỗi $p$ các số mũ giảm dần, nên $a_{i+1}(p) \leq a_i(p)$, và $d_{t - i}$ chia hết $d_{t + 1 - i}$. Có một $p$ có danh sách độ dài $t$, nên $a_i(p) \geq 1$ với mọi $i \leq t$, và $p$ chia hết mọi $d_i$. Vậy không $d_i$ nào khả nghịch. Theo @prop:snf-crt-split, $R/(d_{t + 1 - i})$ là tổng trực tiếp của các $R/(p^{a_i(p)})$ với $a_i(p) \geq 1$. Gộp mọi $i$ lại, mỗi $q_j$ xuất hiện đúng một lần.
:::

Vậy hai dạng mang cùng một lượng thông tin. Để đi từ nhân tử bất biến sang ước sơ cấp, phân tích mỗi $d_i$. Để đi ngược lại, viết các lũy thừa của mỗi số nguyên tố thành một hàng, các lũy thừa lớn nhất ở bên phải, và nhân các cột. @fig:snf-two-forms-table cho thấy điều này với một nhóm cấp $720$.

::: figure fig:snf-two-forms-table {fig=a4-snf-two-forms-table width=0.75}
Từ ước sơ cấp đến nhân tử bất biến, với nhóm abel có các ước sơ cấp $2, 2, 4, 3, 3, 5$. Mỗi hàng chứa các lũy thừa của một số nguyên tố, lũy thừa lớn nhất ở bên phải, và một chỗ trống được tính là $1$. Tích của ba cột là các nhân tử bất biến $2$, $6$ và $60$, và $2 \cdot 6 \cdot 60 = 720$.
:::

::: example ex:snf-order-720 (Các nhóm abel cấp 720)
Vì $720 = 2^4 \cdot 3^2 \cdot 5$, một nhóm abel cấp $720$ có các ước sơ cấp mà các lũy thừa của $2$ có số mũ cộng lại bằng $4$, các lũy thừa của $3$ có số mũ cộng lại bằng $2$, và một lũy thừa $5$. Có $5$ phân hoạch của $4$ và $2$ phân hoạch của $2$, nên có $10$ nhóm như vậy, như @prop:fab-count-p-power của A3 đếm. Bảng cho cả hai dạng của mỗi nhóm.

| ước sơ cấp | nhân tử bất biến |
| --- | --- |
| $16, 9, 5$ | $720$ |
| $16, 3, 3, 5$ | $3, 240$ |
| $2, 8, 9, 5$ | $2, 360$ |
| $2, 8, 3, 3, 5$ | $6, 120$ |
| $4, 4, 9, 5$ | $4, 180$ |
| $4, 4, 3, 3, 5$ | $12, 60$ |
| $2, 2, 4, 9, 5$ | $2, 2, 180$ |
| $2, 2, 4, 3, 3, 5$ | $2, 6, 60$ |
| $2, 2, 2, 2, 9, 5$ | $2, 2, 2, 90$ |
| $2, 2, 2, 2, 3, 3, 5$ | $2, 2, 6, 30$ |

Nhóm là cyclic chỉ ở hàng đầu tiên. @sec:snf-uniqueness chỉ ra rằng mười nhóm này đôi một không đẳng cấu.
:::

Trên $F[x]$, các ước sơ cấp là các lũy thừa của các đa thức bất khả quy. Trên $\mathbb{C}$, mọi đa thức bất khả quy đều là $x - \lambda$, sai khác một phần tử khả nghịch, nên các ước sơ cấp của $V_A$ là các lũy thừa $(x - \lambda)^e$. Mỗi lũy thừa cho một khối Jordan cỡ $e$ ứng với trị riêng $\lambda$, và đó là cách Chương 10 thu lại dạng Jordan.

## Tính cấu trúc

Trên $\mathbb{Z}$, toàn bộ phép tính là máy móc.

::: algorithm alg:snf-structure (Cấu trúc của một môđun trên các số nguyên)
Đầu vào: một ma trận nguyên $A$ cỡ $n \times k$. Đầu ra: hạng, các nhân tử bất biến và các ước sơ cấp của $\mathbb{Z}^n / A\mathbb{Z}^k$.

1. tìm dạng chuẩn Smith $\operatorname{diag}(d_1, \dots, d_r, 0, \dots)$ của $A$ bằng @alg:snf-smith
2. hạng là $s = n - r$
3. các nhân tử bất biến là các $d_i$ với $d_i > 1$
4. phân tích mỗi nhân tử bất biến thành các lũy thừa nguyên tố; đó là các ước sơ cấp
:::

Hàm `StructureOf` của gói thực hiện thuật toán này. Nó phân tích bằng phép chia thử, phù hợp với các ví dụ có nhân tử bất biến nhỏ.

```go file=examples/A4/smith/structure.go region=structure
// StructureOf reads the structure of Z^n / A Z^k from the Smith form of A.
func StructureOf(a [][]int64) Structure {
    n := len(a)
    s := Smith[*big.Int](Int{}, Ints(a))
    st := Structure{Free: n - s.Rank}
    for _, d := range s.Diagonal() {
        if d.Cmp(big.NewInt(1)) == 0 {
            continue // Z/(1) = 0 adds nothing
        }
        st.Invariant = append(st.Invariant, d)
        for _, pe := range primePowers(d) {
            st.Elementary = append(st.Elementary, pe)
        }
    }
    sort.Slice(st.Elementary, func(i, j int) bool {
        x, y := st.Elementary[i], st.Elementary[j]
        if c := x[0].Cmp(y[0]); c != 0 {
            return c < 0
        }
        return x[1].Cmp(y[1]) < 0
    })
    return st
}

// primePowers splits d > 1 into the prime powers p^e of the Chinese
// remainder theorem, by trial division.
func primePowers(d *big.Int) [][2]*big.Int {
    var out [][2]*big.Int
    m := new(big.Int).Set(d)
    for p := big.NewInt(2); new(big.Int).Mul(p, p).Cmp(m) <= 0; p = new(big.Int).Add(p, big.NewInt(1)) {
        e := 0
        for new(big.Int).Mod(m, p).Sign() == 0 {
            m.Quo(m, p)
            e++
        }
        if e > 0 {
            out = append(out, [2]*big.Int{new(big.Int).Set(p), big.NewInt(int64(e))})
        }
    }
    if m.Cmp(big.NewInt(1)) > 0 {
        out = append(out, [2]*big.Int{m, big.NewInt(1)})
    }
    return out
}
```

Với $A = \operatorname{diag}(4, 6)$, nó trả về hạng $0$, các nhân tử bất biến $2, 12$ và các ước sơ cấp $2, 4, 3$, được liệt kê dưới dạng các cặp $(2, 1)$, $(2, 2)$ và $(3, 1)$.

::: check chk:snf-elementary
1. Tìm các nhân tử bất biến và các ước sơ cấp của $\mathbb{Z}/12 \oplus \mathbb{Z}/18$.
2. Tìm các nhân tử bất biến của nhóm abel có các ước sơ cấp $2, 4, 8, 3, 9$, và kiểm tra cấp của nó.
3. Tìm các ước sơ cấp của $\mathbb{Q}[x]$-môđun $\mathbb{Q}[x]/(x^3 - x)$.
:::
