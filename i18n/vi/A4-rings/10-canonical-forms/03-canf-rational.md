---
title: Dạng chính tắc hữu tỉ
source: content/A4-rings/10-canonical-forms/03-canf-rational.md
source_hash: "e69bd5ab"
translator: agent
reviewed_by: ""
---

Bây giờ ta áp dụng định lý cấu trúc của Chương 9 cho $V_A$. Vành $F[x]$ là một miền iđêan chính, và $V_A$ hữu hạn sinh, nên @thm:snf-structure áp dụng được. Dạng chính tắc hữu tỉ của A2 là điều định lý nói ra trong cơ sở mà nó gợi ý.

::: definition def:canf-rational-form (Dạng hữu tỉ của một ma trận)
Cho $A$ là một ma trận cỡ $n \times n$ trên $F$ với các nhân tử bất biến $d_1 \mid d_2 \mid \dots \mid d_s$, các phần tử đơn khởi có bậc ít nhất $1$ trên đường chéo của dạng chuẩn Smith của $xI - A$. Ma trận
$$ R(A) = C(d_1) \oplus C(d_2) \oplus \dots \oplus C(d_s) $$
là [[rational-canonical-form|dạng chính tắc hữu tỉ]] của $A$. Ở đây $C(d)$ là ma trận đồng hành của A2 (@def:rcf-companion), với các số một ở dưới đường chéo và $-a_0, \dots, -a_{k-1}$ ở cột cuối, với $d = x^k + a_{k-1}x^{k-1} + \dots + a_0$.
:::

::: lean def:canf-rational-form
:::

Bước đầu tiên là một cơ sở của một hạng tử cyclic.

::: lemma lem:canf-companion-basis (Một môđun cyclic và ma trận đồng hành của nó)
Cho $d = x^k + a_{k-1}x^{k-1} + \dots + a_0$ đơn khởi bậc $k \geq 1$, và cho $\bar f$ là lớp của $f$ trong $F[x]/(d)$. Các lớp $\bar 1, \bar x, \dots, \bar x^{k-1}$ tạo thành một cơ sở của $F[x]/(d)$ trên $F$. Trong cơ sở này, phép nhân với $x$ có ma trận $C(d)$.
:::

::: proof
Mỗi $f$ có một số dư $r$ bậc nhỏ hơn $k$ khi chia cho $d$, và $\bar f = \bar r$, nên các lớp sinh ra không gian. Nếu $c_0 \bar 1 + \dots + c_{k-1}\bar x^{k-1} = 0$, thì $d$ chia hết một đa thức bậc nhỏ hơn $k$, nên đa thức đó bằng $0$ và mọi $c_i = 0$. Phép nhân với $x$ biến $\bar x^{i}$ thành $\bar x^{i+1}$ với $i < k - 1$: đây là các số một ở dưới đường chéo. Nó biến $\bar x^{k-1}$ thành $\bar x^k = -a_0 \bar 1 - \dots - a_{k-1}\bar x^{k-1}$, cột cuối.
:::

::: lean lem:canf-companion-basis
:::

::: theorem thm:canf-rational (Dạng chính tắc hữu tỉ)
Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$ với các nhân tử bất biến $d_1 \mid \dots \mid d_s$. Khi đó
$$ V_A \cong F[x]/(d_1) \oplus \dots \oplus F[x]/(d_s) $$
như các $F[x]$-môđun, và $A$ đồng dạng với $R(A)$. Nếu $A$ đồng dạng với $C(e_1) \oplus \dots \oplus C(e_t)$ với các $e_i$ đơn khởi có bậc ít nhất $1$ và $e_1 \mid \dots \mid e_t$, thì $t = s$ và $e_i = d_i$ với mỗi $i$.
:::

::: proof
Theo @thm:canf-presentation, $xI - A$ biểu diễn $V_A$. Dạng chuẩn Smith $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ của nó cũng biểu diễn $V_A$ (@prop:modh-change-presentation). Vậy
$$ V_A \cong \big(F[x]/(1)\big)^{n - s} \oplus F[x]/(d_1) \oplus \dots \oplus F[x]/(d_s) , $$
và $F[x]/(1) = 0$. Ghép các cơ sở của @lem:canf-companion-basis cho các hạng tử. Kết quả là một cơ sở của $V_A$ trên $F$, và $x$ tác động lên nó bởi $R(A)$. Mà $x$ tác động lên $V_A$ như $A$, nên $A$ và $R(A)$ là các ma trận của cùng một toán tử trong hai cơ sở, và chúng đồng dạng.

Về tính duy nhất, cho $A$ đồng dạng với $B = C(e_1) \oplus \dots \oplus C(e_t)$. Khi đó $V_A \cong V_B$ (@prop:modh-operator-presentation, hoặc trực tiếp: $S$ với $B = S^{-1}AS$ cho đẳng cấu $v \mapsto Sv$ từ $V_B$ đến $V_A$). Theo @lem:canf-companion-basis, $V_B \cong F[x]/(e_1) \oplus \dots \oplus F[x]/(e_t)$. Các $e_i$ không khả nghịch, vì bậc của chúng ít nhất là $1$. Vậy cả hai danh sách đều là các nhân tử bất biến của cùng một môđun, và @thm:snf-uniqueness cho $t = s$ và $e_i = d_i$, vì cả hai danh sách đều đơn khởi.
:::

Đây là @thm:rcf-rational-form của A2. Phần tồn tại là chứng minh của A2, nay bằng ngôn ngữ môđun. Phần duy nhất là mới. A2 lấy nó từ các định thức con của $xI - A$, một tính chất của ma trận. Ở đây nó đến từ @thm:snf-uniqueness, một tính chất của môđun $V_A$, và không có ma trận nào tham gia. Cùng lập luận đó với @thm:snf-elementary thay cho @thm:snf-structure cho dạng ước sơ cấp của A2 (@thm:rcf-elementary-form): $A$ đồng dạng với tổng trực tiếp của các $C(q)$ lấy trên các ước sơ cấp $q$ của nó.

::: example ex:canf-rational (Hai dạng khối của một ma trận)
Cho $B = I_2 \oplus \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ trên $\mathbb{Q}$, cỡ $4$. Khi đó $xI - B$ là $\operatorname{diag}(x - 1, x - 1)$ cạnh một khối $2 \times 2$ có định thức $x^2 + 1$ với một phần tử khả nghịch. Vậy $xI - B$ tương đương với $\operatorname{diag}(1, x - 1, x - 1, x^2 + 1)$. Đường chéo này không ở dạng chuẩn Smith, vì $x - 1$ không chia hết $x^2 + 1$. Theo @prop:snf-crt-split,
$$ V_B \cong \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x^2 + 1) \cong \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/\big((x - 1)(x^2 + 1)\big) . $$
Vậy các ước sơ cấp là $x - 1$, $x - 1$, $x^2 + 1$, và các nhân tử bất biến là $d_1 = x - 1$ và $d_2 = (x - 1)(x^2 + 1) = x^3 - x^2 + x - 1$. @fig:canf-companion-blocks cho thấy hai dạng:
$$ R(B) = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & 1 \end{pmatrix} , \qquad C(x - 1) \oplus C(x - 1) \oplus C(x^2 + 1) = B . $$
:::

::: figure fig:canf-companion-blocks {fig=a4-canf-companion-blocks width=0.9}
Hai dạng khối của ma trận $B$ của @ex:canf-rational. Bên trái: dạng chính tắc hữu tỉ $C(x - 1) \oplus C(x^3 - x^2 + x - 1)$, mỗi nhân tử bất biến một khối. Bên phải: dạng ước sơ cấp $C(x - 1) \oplus C(x - 1) \oplus C(x^2 + 1)$, mỗi ước sơ cấp một khối.
:::

Chứng minh cũng là một phương pháp. Ta tính dạng chuẩn Smith của $xI - A$ trên $F[x]$ bằng @alg:snf-smith, giữ lại các phần tử trên đường chéo có bậc ít nhất $1$, và viết ra các ma trận đồng hành của chúng.

::: algorithm alg:canf-rational (Dạng chính tắc hữu tỉ)
Đầu vào: một ma trận $A$ cỡ $n \times n$ trên $\mathbb{Q}$. Đầu ra: các nhân tử bất biến $d_1 \mid \dots \mid d_s$ của $A$ và ma trận $R(A)$.

1. lập ma trận $xI - A$ trên $\mathbb{Q}[x]$
2. tìm dạng chuẩn Smith $\operatorname{diag}(e_1, \dots, e_n)$ của nó bằng @alg:snf-smith, với các $e_i$ đơn khởi
3. đặt $d_1, \dots, d_s$ là các $e_i$ có bậc ít nhất $1$, theo thứ tự
4. với mỗi $i$, viết ra $C(d_i)$
5. trả về $d_1, \dots, d_s$ và $C(d_1) \oplus \dots \oplus C(d_s)$
:::

Gói `examples/A4/canonical` làm theo thuật toán này. Ở bước 2, nó gọi `smith.Smith` với vành `smith.QX` của Chương 9. Các bài kiểm thử của nó lấy các ma trận $A$ ngẫu nhiên và các $S$ khả nghịch ngẫu nhiên, rồi kiểm tra rằng $SAS^{-1}$ có cùng các nhân tử bất biến với $A$, rằng tích của chúng là $\det(xI - A)$, và rằng $A$ đồng dạng với $R(A)$.

```go file=examples/A4/canonical/canonical.go region=rational
// InvariantFactors returns the invariant factors d_1 | d_2 | ... | d_s of a:
// the monic diagonal entries of degree at least 1 of the Smith normal form
// of x I - a over Q[x].
func InvariantFactors(a Matrix) []smith.Poly {
    var ds []smith.Poly
    for _, d := range smith.Smith[smith.Poly](smith.QX{}, CharMatrix(a)).Diagonal() {
        if d.Deg() >= 1 {
            ds = append(ds, d)
        }
    }
    return ds
}

// Companion returns the companion matrix of a monic polynomial p of degree
// d >= 1: ones below the diagonal and -a_0, ..., -a_{d-1} in the last column.
func Companion(p smith.Poly) Matrix {
    d := p.Deg()
    c := Zero(d)
    for i := 1; i < d; i++ {
        c[i][i-1].SetInt64(1)
    }
    for i := range d {
        c[i][d-1].Neg(p[i])
    }
    return c
}

// BlockDiagonal returns the block diagonal matrix with the given blocks.
func BlockDiagonal(blocks []Matrix) Matrix {
    n := 0
    for _, b := range blocks {
        n += len(b)
    }
    m := Zero(n)
    at := 0
    for _, b := range blocks {
        for i := range b {
            for j := range b {
                m[at+i][at+j].Set(b[i][j])
            }
        }
        at += len(b)
    }
    return m
}

// Rational returns the rational canonical form of a, the block diagonal
// matrix C(d_1) + ... + C(d_s) of the companion matrices of its invariant
// factors.
func Rational(a Matrix) Matrix {
    var blocks []Matrix
    for _, d := range InvariantFactors(a) {
        blocks = append(blocks, Companion(d))
    }
    return BlockDiagonal(blocks)
}
```

::: check chk:canf-rational
1. Viết ra $R(A)$ cho một ma trận $A$ cỡ $5 \times 5$ với các nhân tử bất biến $x - 2$, $x - 2$ và $(x - 2)(x^2 + 3)$.
2. Một ma trận $A$ có $R(A) = A$. Bạn có thể nói gì về $A$?
3. Những ma trận cỡ $2 \times 2$ nào trên $F$ có hai nhân tử bất biến?
:::
