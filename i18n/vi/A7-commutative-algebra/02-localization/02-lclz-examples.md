---
title: Địa phương hóa tại một phần tử và tại một iđêan nguyên tố
source: content/A7-commutative-algebra/02-localization/02-lclz-examples.md
source_hash: "8d074989"
translator: agent
reviewed_by: ""
---

Có hai loại tập nhân gặp đi gặp lại: các lũy thừa của một phần tử, và phần bù của một iđêan nguyên tố.

::: definition def:lclz-away (Địa phương hóa tại một phần tử)
Cho $f \in A$ và $S = \{1, f, f^2, \dots\}$. Vành $A_f = S^{-1}A$ là địa phương hóa của $A$ tại phần tử $f$. Các phần tử của nó là các phân số $a/f^n$.
:::

::: lean def:lclz-away
:::

Nếu $f$ lũy linh, với $f^n = 0$, thì $0 \in S$ và $A_f = 0$. @exr:lclz-nilpotent chứng minh chiều ngược lại. Vành $A_f$ cũng có một trình bày bằng cách thêm một biến.

::: proposition prop:lclz-away-quotient (Nghịch đảo một phần tử)
Với $f \in A$ có một đẳng cấu $A[x]/(fx - 1) \to A_f$, trùng với ánh xạ chính tắc trên $A$ và biến $x$ thành $1/f$.
:::

::: lean prop:lclz-away-quotient
:::

Chứng minh là @exr:lclz-away-quotient. Trong $B = A[x]/(fx - 1)$ lớp của $f$ là phần tử khả nghịch với nghịch đảo $x$, nên @thm:lclz-universal cho một ánh xạ theo chiều ngược lại. Vậy $k[x]_x \cong k[x, y]/(xy - 1)$, vành của hypebol, và $k[x, y]_x \cong k[x, y, z]/(xz - 1)$, một mặt trong không gian. Phổ của $k[x, y]_x$ là $D(x)$, mặt phẳng bỏ đi một đường thẳng (@fig:lclz-away), như @sec:lclz-ideals chứng minh.

::: figure fig:lclz-away {fig=a7-lclz-away width=0.55}
Tập mở cơ bản $D(x)$ trong các điểm thực của mặt phẳng. Đường thẳng $V(x)$ bị bỏ đi. Vành các hàm trên phần còn lại là $k[x, y]_x$, trong đó $x$ có nghịch đảo $1/x$.
:::

Với một iđêan nguyên tố $\mathfrak{p}$, tập $A \setminus \mathfrak{p}$ là một tập nhân. Nó chứa $1$, và nếu $s, t \notin \mathfrak{p}$ thì $st \notin \mathfrak{p}$, vì $\mathfrak{p}$ là nguyên tố.

::: definition def:lclz-at-prime (Địa phương hóa tại một iđêan nguyên tố)
Cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$ và $S = A \setminus \mathfrak{p}$. Vành $A_{\mathfrak{p}} = S^{-1}A$ là địa phương hóa của $A$ tại iđêan nguyên tố $\mathfrak{p}$. Các phần tử của nó là các phân số $a/s$ với $s \notin \mathfrak{p}$.
:::

::: lean def:lclz-at-prime
:::

Các phần tử nằm ngoài $\mathfrak{p}$ là các hàm không triệt tiêu tại điểm $\mathfrak{p}$. Vậy $A_{\mathfrak{p}}$ nhận làm mẫu số mọi hàm khác không tại $\mathfrak{p}$. Với $A = \mathbb{Z}$ và $\mathfrak{p} = (p)$, ta được $\mathbb{Z}_{(p)}$, các phân số $a/b$ với $p \nmid b$ của A4 (@prop:idom-local). Với một miền nguyên và $\mathfrak{p} = (0)$, ta được trường các thương. Trong $k[x, y]_{(x, y)}$ các mẫu số là các đa thức $h$ với $h(0, 0) \neq 0$. Các phần tử của nó là các hàm hữu tỉ xác định tại gốc tọa độ. @sec:lclz-ideals tìm các iđêan nguyên tố của $A_{\mathfrak{p}}$: chúng là các iđêan nguyên tố nằm trong $\mathfrak{p}$. Với $\mathbb{Z}_{(5)}$ đó là $(0)$ và $(5)$ (@fig:lclz-z-p).

::: pitfall
Hai ký hiệu này chỉ khác nhau một cặp ngoặc. Vành $\mathbb{Z}_2$ là $\mathbb{Z}$ với $2$ được nghịch đảo, gồm các phân số $a/2^n$. Vành $\mathbb{Z}_{(2)}$ là $\mathbb{Z}$ với mọi số lẻ được nghịch đảo, gồm các phân số $a/b$ với $b$ lẻ. Chúng chỉ giao nhau trong $\mathbb{Z}$, và iđêan nguyên tố chung duy nhất của chúng là $(0)$. Lý thuyết số cũng viết $\mathbb{Z}_2$ cho các số nguyên $2$-adic, một vành thứ ba, mà Chương 8 sẽ dựng.
:::

::: figure fig:lclz-z-p {fig=a7-lclz-z-p width=0.9}
Phổ của $\mathbb{Z}_{(5)}$ nằm dưới phổ của $\mathbb{Z}$. Trong mọi điểm của $\operatorname{Spec}\mathbb{Z}$, phép địa phương hóa chỉ giữ lại điểm đóng $(5)$ và điểm tổng quát $(0)$.
:::

Tập các phần tử không phải ước của không của $A$ cũng là một tập nhân. **Vành các thương toàn phần** $Q(A)$ là $S^{-1}A$ với tập $S$ này. Theo @eq:lclz-kernel, ánh xạ chính tắc $A \to Q(A)$ là đơn ánh, và $S$ là tập nhân lớn nhất có tính chất này. Với một miền nguyên, $Q(A) = \operatorname{Frac} A$. Trong một vành hữu hạn, mỗi phần tử $s$ không phải ước của không đều khả nghịch, vì $a \mapsto sa$ là đơn ánh nên là toàn ánh. Vậy $Q(\mathbb{Z}/12) = \mathbb{Z}/12$.

Vành $\mathbb{Z}/12$ có hai iđêan nguyên tố, $(2)$ và $(3)$, và các vành địa phương của nó đều nhỏ.

::: proposition prop:lclz-z12 (Các vành địa phương của $\mathbb{Z}/12$)
Ta có $(\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$ và $(\mathbb{Z}/12)_{(3)} \cong \mathbb{Z}/3$.
:::

::: proof
Tại $(2)$ tập $S$ gồm các lớp lẻ. Ánh xạ $\mathbb{Z}/12 \to \mathbb{Z}/4$ biến các lớp lẻ thành phần tử khả nghịch, nên @thm:lclz-universal cho $\psi(a/s) = as^{-1}$, và ánh xạ này là toàn ánh. Nếu $as^{-1} = 0$ trong $\mathbb{Z}/4$ thì $4 \mid a$, nên $3a = 0$ trong $\mathbb{Z}/12$. Vì $3 \in S$ nên $a/s = 0$, và $\psi$ là đơn ánh. Tại $(3)$, lập luận tương tự đúng với $\mathbb{Z}/3$, dùng việc $4 \notin (3)$ triệt tiêu mọi bội của $3$.
:::

::: lean prop:lclz-z12
:::

Hạt nhân của $\mathbb{Z}/12 \to (\mathbb{Z}/12)_{(2)}$ là $(4)$: thừa số $3$ của $12$ trở thành phần tử khả nghịch, và chỉ còn lại thừa số $4$. Tương tự, $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$, trong đó $p^e$ là lũy thừa lớn nhất của $p$ chia hết $n$ (@exr:lclz-z12).

::: algorithm alg:lclz-zn-local (Các vành địa phương của $\mathbb{Z}/n$)
Đầu vào: $n \ge 2$. Đầu ra: với mỗi số nguyên tố $p \mid n$, vành $(\mathbb{Z}/n)_{(p)} \cong \mathbb{Z}/p^e$.

1. Phân tích $n$ ra thừa số, và với mỗi số nguyên tố $p \mid n$ tìm số mũ $e$ sao cho $p^e \mid n$ và $p^{e + 1} \nmid n$.
2. Trả về $\mathbb{Z}/p^e$. Ánh xạ $\mathbb{Z}/n \to (\mathbb{Z}/n)_{(p)}$ là $a \mapsto a \bmod p^e$.
:::

```go file=examples/A7/localize/localize.go region=zn-local
var out []Local
for _, p := range rings.PrimeFactors(n) {
    e, q := 0, 1
    for m := n; m%p == 0; m /= p {
        e, q = e+1, q*p // q = p^e is the largest power of p that divides n
    }
    out = append(out, Local{p, e, q}) // the other factors of n are units at p, so (Z/n)_(p) = Z/q
}
return out
```

Các phép kiểm thử so sánh các vành này với các vành các thương mà @alg:lclz-fraction dựng. Với $n = 360$ cả hai cách đều cho $\mathbb{Z}/8$, $\mathbb{Z}/9$ và $\mathbb{Z}/5$. Chúng cũng kiểm tra rằng $a \mapsto (a \bmod 8, a \bmod 9, a \bmod 5)$ là đơn ánh trên $\mathbb{Z}/360$. @sec:lclz-local giải thích vì sao một vành luôn nhúng được vào tích các vành địa phương của nó.

::: check chk:lclz-examples
1. Tìm $\mathbb{Z}_6$, địa phương hóa của $\mathbb{Z}$ tại phần tử $6$, dưới dạng một vành con của $\mathbb{Q}$.
2. Tìm $(\mathbb{Z}/12)_4$.
3. Những đa thức nào là phần tử khả nghịch trong $k[x, y]_{(x, y)}$?
:::
