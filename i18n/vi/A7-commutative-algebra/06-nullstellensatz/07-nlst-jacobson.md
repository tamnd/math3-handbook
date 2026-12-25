---
title: "Vành Jacobson"
source: content/A7-commutative-algebra/06-nullstellensatz/07-nlst-jacobson.md
source_hash: "c9f90b0c"
translator: agent
reviewed_by: ""
---

Định lý không điểm mạnh nói rằng một iđêan căn của $k[x_1, \dots, x_n]$ là một giao của các iđêan tối đại. Tính chất này cũng đúng cho $\mathbb{Z}[x_1, \dots, x_n]$.

::: definition def:nlst-jacobson (Vành Jacobson)
Một **vành Jacobson** là một vành mà trong đó mọi iđêan nguyên tố đều là một giao của các iđêan tối đại.
:::

::: lean def:nlst-jacobson
:::

Một tên gọi khác là vành Hilbert. Theo @cor:prsp-radical-primes, mọi iđêan căn đều là một giao của các iđêan nguyên tố. Vậy $A$ là một vành Jacobson đúng khi
$$ \operatorname{rad}(I) = \bigcap_{\mathfrak{m} \supseteq I} \mathfrak{m} \quad \text{với mọi iđêan } I , $$ {#eq:nlst-jacobson}
trong đó $\mathfrak{m}$ chạy qua các iđêan tối đại chứa $I$. Một vành thương của một vành Jacobson lại là một vành Jacobson, vì các iđêan của nó tương ứng với các iđêan chứa hạt nhân.

Một trường là một vành Jacobson. Vành $\mathbb{Z}$ cũng vậy. Các iđêan nguyên tố khác không của nó là tối đại, và $(0)$ là giao của tất cả các $(p)$, vì một số nguyên khác không chỉ có hữu hạn ước nguyên tố. Một vành địa phương $(A, \mathfrak{m})$ là một vành Jacobson chỉ khi $\mathfrak{m}$ là iđêan nguyên tố duy nhất của nó. Vậy $\mathbb{Z}_{(p)}$ và $k[[x]]$ không phải là vành Jacobson.

Vậy với một vành Jacobson $A$, các điểm đóng của $\operatorname{Spec} A$ trù mật trong mọi tập con đóng $V(I)$, vì bao đóng của các điểm đóng nằm trong $V(I)$ là tập đóng của $\bigcap_{\mathfrak{m} \supseteq I}\mathfrak{m}$. @fig:nlst-jacobson minh họa điều này cho $\mathbb{Z}[x]$.

::: figure fig:nlst-jacobson {fig=a7-nlst-jacobson width=0.85}
Các điểm đóng của $\operatorname{Spec}\mathbb{Z}[x]$, ứng với các số nguyên tố $2$, $3$, $5$ và $7$. Các điểm tô đặc trên cột phía trên $p$ là các điểm đóng $(p, x - r)$ với các thặng dư $r$ modulo $p$. Các điểm lớn hơn nằm trên đường cong của $x^2 + 1$. Một điểm rỗng phía trên $3$ hoặc $7$ là điểm đóng $(p, x^2 + 1)$, có trường thặng dư với $p^2$ phần tử. Mỗi đường cong và mỗi cột đều có vô hạn điểm đóng, và giao của các iđêan tối đại này là iđêan nguyên tố của đường cong hay của cột đó.
:::

## Đại số trên một vành Jacobson

::: lemma lem:nlst-jacobson (Một trường trên một miền Jacobson)
Cho $A \subseteq B$ là các miền nguyên, trong đó $A$ là một vành Jacobson và $B$ được sinh bởi hữu hạn phần tử như một $A$-đại số. Nếu $B[1/b]$ là một trường với một $b \in B$ khác không nào đó thì $A$ và $B$ là các trường, và $B$ là một mở rộng hữu hạn của $A$.
:::

::: proof
Đặt $L = B[1/b]$, và cho $F \subseteq L$ là trường các thương của $A$. Trường $L$ được sinh trên $A$, do đó trên $F$, bởi hữu hạn phần tử $b_1, \dots, b_s$. Theo @thm:nlst-zariski, nó là một mở rộng hữu hạn của $F$. Theo @lem:intx-denominators, có một $c \in A$ khác không sao cho mọi $c\,b_j$ đều nguyên trên $A$. Vậy các $b_j$ nguyên trên $A[1/c]$, và $L$ cũng vậy, theo phần 3 của @prop:intx-tower. Theo @prop:intx-field, $A[1/c]$ là một trường.

Cho $\mathfrak{p}$ là một iđêan nguyên tố khác không của $A$. Nếu $c \notin \mathfrak{p}$ thì $\mathfrak{p}$ sẽ cho một iđêan thực sự khác không của trường $A[1/c]$. Vậy $c \in \mathfrak{p}$. Nếu $A$ không phải là một trường thì mọi iđêan tối đại của nó đều khác không, và $c$ sẽ nằm trong tất cả các iđêan đó. Vì $A$ là một vành Jacobson và là một miền nguyên, giao của chúng là $(0)$, nên $c = 0$, mâu thuẫn.

Vậy $A$ là một trường, $A = F$, và $L$ hữu hạn trên $A$. Miền nguyên $B$ nằm giữa $A$ và $L$. Do đó nó nguyên trên $A$, và nó là một trường theo @prop:intx-field. Bậc của nó trên $A$ là hữu hạn.
:::

::: lean lem:nlst-jacobson
:::

::: proposition prop:nlst-jacobson (Đại số hữu hạn sinh trên vành Jacobson)
Cho $A$ là một vành Jacobson, và cho $B$ là một $A$-đại số được sinh bởi hữu hạn phần tử, với ánh xạ cấu trúc $\varphi : A \to B$.

1. Vành $B$ là một vành Jacobson.
2. Nếu $\mathfrak{n}$ là một iđêan tối đại của $B$ thì $\mathfrak{m} = \varphi^{-1}(\mathfrak{n})$ là một iđêan tối đại của $A$, và $B/\mathfrak{n}$ là một mở rộng hữu hạn của $A/\mathfrak{m}$.

Đặc biệt, mọi đại số afin trên một trường đều là vành Jacobson, và các vành $\mathbb{Z}[x_1, \dots, x_n]$ cùng các vành thương của chúng cũng vậy.
:::

::: proof
Ta chứng minh phần 2 trước. Miền nguyên $A/\mathfrak{m}$ là một vành Jacobson, và nó nằm trong trường $B/\mathfrak{n}$, trường này được sinh trên nó bởi hữu hạn phần tử. Áp dụng @lem:nlst-jacobson với $b = 1$.

Với phần 1, cho $\mathfrak{q}$ là một iđêan nguyên tố của $B$ và $b \in B$ với $b \notin \mathfrak{q}$. Ta cần một iđêan tối đại của $B$ chứa $\mathfrak{q}$ nhưng không chứa $b$. Chuyển sang miền nguyên $B' = B/\mathfrak{q}$, trong đó lớp của $b$ là một phần tử khác không $b'$. Vành $B'[1/b']$ khác không, nên nó có một iđêan tối đại. Cho $\mathfrak{n}'$ là nghịch ảnh của iđêan này trong $B'$. Nó là một iđêan nguyên tố không chứa $b'$. Miền nguyên $B'/\mathfrak{n}'$ trở thành một trường khi lớp của $b'$ được nghịch đảo. Nó được sinh bởi hữu hạn phần tử trên ảnh của $A$, mà ảnh này là một miền nguyên và là một vành thương của $A$, do đó là một vành Jacobson. Theo @lem:nlst-jacobson, $B'/\mathfrak{n}'$ là một trường. Vậy $\mathfrak{n}'$ tối đại trong $B'$, và nghịch ảnh của nó trong $B$ là iđêan tối đại ta cần.
:::

::: lean prop:nlst-jacobson
:::

Mệnh đề này cho một chứng minh thứ hai của định lý không điểm mạnh. Vì $P = k[x_1, \dots, x_n]$ là một vành Jacobson, $\operatorname{rad}(J)$ là giao của các iđêan tối đại chứa $J$. Khi $k$ đóng đại số, đó là các $\mathfrak{m}_a$ với $a \in V(J)$, và giao của chúng là $I(V(J))$.

## Trường thặng dư của các vành đa thức hệ số nguyên

::: proposition prop:nlst-z-residue (Trường thặng dư hữu hạn)
Cho $\mathfrak{n}$ là một iđêan tối đại của $\mathbb{Z}[x_1, \dots, x_n]$. Khi đó $\mathfrak{n} \cap \mathbb{Z} = (p)$ với một số nguyên tố $p$, và $\mathbb{Z}[x_1, \dots, x_n]/\mathfrak{n}$ là một trường hữu hạn có đặc số $p$. Đặc biệt, một trường hữu hạn sinh như một vành thì là trường hữu hạn.
:::

::: proof
Vành $\mathbb{Z}$ là một vành Jacobson, và các iđêan tối đại của nó là các $(p)$. Theo phần 2 của @prop:nlst-jacobson, $\mathfrak{n} \cap \mathbb{Z} = (p)$ và trường thặng dư là một mở rộng hữu hạn của $\mathbb{F}_p$, nên nó hữu hạn. Một trường hữu hạn sinh như một vành có dạng $\mathbb{Z}[x_1, \dots, x_n]/\mathfrak{n}$ với một $n$ và một iđêan tối đại $\mathfrak{n}$ nào đó.
:::

::: lean prop:nlst-z-residue
:::

Nếu $f_1, \dots, f_m \in \mathbb{Z}[x_1, \dots, x_n]$ không có không điểm chung trong bất kỳ trường hữu hạn nào thì $1 = \sum g_i f_i$ với các đa thức hệ số nguyên $g_i$. Nếu không, chúng sẽ nằm trong một iđêan tối đại $\mathfrak{n}$, và các lớp của các biến sẽ là một không điểm trong trường hữu hạn $\mathbb{Z}[x_1, \dots, x_n]/\mathfrak{n}$.

Với $n = 1$, các iđêan tối đại của $\mathbb{Z}[x]$ là các iđêan $(p, g)$, trong đó $g$ là một đa thức hệ số nguyên monic bất khả quy modulo $p$. Điều này suy ra từ $\mathbb{Z}[x]/(p) = \mathbb{F}_p[x]$, một miền iđêan chính. Trường thặng dư là $\mathbb{F}_p[x]/(g)$, có $p^{\deg g}$ phần tử. @fig:nlst-z-residue cho thấy một trường hợp với $4$ phần tử.

::: figure fig:nlst-z-residue {fig=a7-nlst-z-residue width=0.85}
Iđêan tối đại $(2, x^2 + x + 1)$ của $\mathbb{Z}[x]$. Bên trái là các đa thức monic bậc không quá $2$ trên $\mathbb{F}_2$, không kể $1$. Các đa thức tô đặc là bất khả quy, và mỗi đa thức đó cho một điểm đóng phía trên $2$. Bên phải là trường thặng dư của $x^2 + x + 1$, với $4$ phần tử $0, 1, \theta, \theta + 1$, trong đó $\theta$ là lớp của $x$. Các mũi tên là phép nhân với $\theta$.
:::

::: algorithm alg:nlst-residue (Trường thặng dư tại $(p, g)$)
Đầu vào: một số nguyên tố $p$ và một đa thức monic $g \in \mathbb{Z}[x]$ có bậc $r \geq 1$. Đầu ra: số phần tử $p^r$ của $\mathbb{Z}[x]/(p, g)$, và vành này có phải là một trường hay không.

```go file=examples/A7/nullstellensatz/nullstellensatz.go region=residue
r := len(g) - 1
size := pow(p, r) // the residue classes are the polynomials of degree below r over F_p
for d := 1; 2*d <= r; d++ {
    for _, h := range monic(p, d) { // the p^d monic polynomials of degree d
        if isZero(rem(g, h, p)) {
            return size, false // h divides g modulo p, so its class is a zero divisor
        }
    }
}
return size, true // g is irreducible modulo p, and the quotient is a field
```
:::

Các bài kiểm thử trong `examples/A7/nullstellensatz` tìm được $4$ phần tử và một trường với $p = 2$ và $g = x^2 + x + 1$. Với $x^2 + 1$, chúng tìm được một trường với $p = 3$ và $p = 7$, và không có trường nào với $p = 2$ và $p = 5$ (so sánh với @sec:intx-gaussian).

::: check chk:nlst-jacobson
1. Vành $\mathbb{Z}[1/6]$ có phải là một vành Jacobson không? Vành $\mathbb{Z}_{(2)}[x]/(2x - 1)$ có phải là một trường không, và điều này nói gì về $\mathbb{Z}_{(2)}$?
2. Hãy tìm một iđêan tối đại của $\mathbb{Z}[x]$ có trường thặng dư với $9$ phần tử và một iđêan có trường thặng dư với $8$ phần tử.
3. Chứng minh rằng một vành có hữu hạn iđêan nguyên tố là một vành Jacobson chỉ khi mọi iđêan nguyên tố của nó đều tối đại.
:::
