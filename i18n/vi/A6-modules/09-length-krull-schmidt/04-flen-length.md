---
title: Độ dài
source: content/A6-modules/09-length-krull-schmidt/04-flen-length.md
source_hash: "f7ac277c"
translator: agent
reviewed_by: ""
---

## Độ dài là cộng tính

::: theorem thm:flen-length-additive (Độ dài là cộng tính)
Cho $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ là một dãy khớp ngắn các môđun. Khi đó $B$ có độ dài hữu hạn đúng khi $A$ và $C$ có độ dài hữu hạn, và khi đó
$$ \ell(B) = \ell(A) + \ell(C) . $$ {#eq:flen-additive}
:::

::: proof
Đặt $N = f(A) = \ker g$. Khi đó $N \cong A$, và $B/N \cong C$ theo định lý đẳng cấu thứ nhất. Theo @thm:flen-finite-length và @prop:flen-extension, áp dụng cho cả hai điều kiện dây chuyền, $B$ có độ dài hữu hạn đúng khi $N$ và $B/N$ có độ dài hữu hạn.

Cho $N = N_0 \supset \dots \supset N_r = 0$ và $B/N = Q_0 \supset \dots \supset Q_s = 0$ là các dãy hợp thành. Theo phép tương ứng, $Q_i = P_i/N$ với các môđun con $B = P_0 \supset \dots \supset P_s = N$, và $P_{i-1}/P_i \cong Q_{i-1}/Q_i$ theo định lý đẳng cấu thứ ba. Vậy
$$ B = P_0 \supset \dots \supset P_s = N_0 \supset \dots \supset N_r = 0 $$
là một dãy hợp thành của $B$, có độ dài $s + r = \ell(C) + \ell(A)$.
:::

::: lean thm:flen-length-additive
:::

Các nhân tử hợp thành của $B$ là các nhân tử hợp thành của $A$ cùng với các nhân tử hợp thành của $C$. Từ đó suy ra ba quy tắc.

::: corollary cor:flen-length-rules (Các quy tắc cho độ dài)
Cho $M$ và $N$ có độ dài hữu hạn.

1. $\ell(M \oplus N) = \ell(M) + \ell(N)$.
2. Nếu $N \subseteq M$ và $\ell(N) = \ell(M)$ thì $N = M$.
3. Với một tự đồng cấu $f$ của $M$, ba điều kiện sau là tương đương: $f$ là đơn ánh, $f$ là toàn ánh, và $f$ là một đẳng cấu.
:::

::: proof
Phần 1 là @eq:flen-additive cho $0 \to M \to M \oplus N \to N \to 0$. Trong phần 2, $\ell(M/N) = 0$, nên $M/N = 0$. Với phần 3, dãy $0 \to \ker f \to M \to f(M) \to 0$ cho $\ell(M) = \ell(\ker f) + \ell(f(M))$. Nếu $f$ là đơn ánh thì $\ell(f(M)) = \ell(M)$, và $f(M) = M$ theo phần 2. Nếu $f$ là toàn ánh thì $\ell(\ker f) = 0$, nên $\ker f = 0$.
:::

::: lean cor:flen-length-rules
:::

Phần 3 không đúng với $\mathbb{Z}$: phép nhân với $2$ là đơn ánh nhưng không là toàn ánh. Trong $\mathbb{Z}(p^\infty)$, phép nhân với $p$ là toàn ánh, vì nhóm này chia được, nhưng không là đơn ánh.

## Môđun cyclic trên một miền iđêan chính

::: proposition prop:flen-zn-length (Độ dài của $R/(a)$) {lean="none: chứng minh cần một dãy hợp thành dựng từ một phân tích thành thừa số nguyên tố, một lập luận dài mà Lean chưa có"}
Cho $R$ là một miền iđêan chính, và cho $a = p_1 p_2 \cdots p_t$ với các $p_i$ nguyên tố, không nhất thiết khác nhau.

1. $R/(a)$ có độ dài $t$, và các nhân tử hợp thành của nó là các $R/(p_i)$, mỗi cái xuất hiện với số lần bằng số lần nó xuất hiện trong $a$.
2. Nói riêng, với $n \geq 1$, $\ell(\mathbb{Z}/n)$ là số $\Omega(n)$ các thừa số nguyên tố của $n$, tính cả bội, và $\ell(k[x]/(f))$ là số các nhân tử monic bất khả quy của $f \neq 0$, tính cả bội.
3. Một nhóm abel hữu hạn $G$ có $\ell(G) = \Omega(|G|)$.
:::

::: proof
Các môđun con của $R/(p)$ là các $I/(p)$ với các iđêan $I \supseteq (p)$. Vì $(p)$ là tối đại (@prop:ufd-pid-irreducible-maximal), $R/(p)$ là đơn. Với phần 1, ta quy nạp theo $t$. Nếu $t = 0$ thì $R/(a) = 0$. Ngược lại, $a = p_1 b$, và phép nhân với $p_1$ ánh xạ $R/(b)$ lên $(p_1)/(a)$. Ánh xạ này là đơn ánh vì $R$ là miền nguyên. Vậy
$$ 0 \to R/(b) \xrightarrow{p_1} R/(a) \to R/(p_1) \to 0 $$
là khớp, và @thm:flen-length-additive cho phần 1. Phần 2 là phần 1 cho $\mathbb{Z}$ và cho $k[x]$. Với phần 3, $G$ hữu hạn nên có độ dài hữu hạn. Một $\mathbb{Z}$-môđun đơn được sinh bởi mỗi phần tử khác không của nó, nên nó là $\mathbb{Z}/n$ với $n \neq 0$, vì $\mathbb{Z}$ không đơn. Theo phần 1, $n$ là một số nguyên tố. Theo định lý Lagrange, tích các cấp của các thương của một dãy hợp thành bằng $|G|$, nên có $\Omega(|G|)$ thương như vậy.
:::

Ví dụ $\ell(\mathbb{Z}/60) = \Omega(2^2 \cdot 3 \cdot 5) = 4$, như trong @ex:flen-z60. Trên $\mathbb{Q}$, $x^4 - x^2 = x^2(x - 1)(x + 1)$, nên $\ell(\mathbb{Q}[x]/(x^4 - x^2)) = 4$. Trên $\mathbb{Q}$, $x^2 + 1$ bất khả quy, nên $\ell(\mathbb{Q}[x]/(x^2 + 1)) = 1$, và trên $\mathbb{C}$ độ dài là $2$. Độ dài phụ thuộc vào vành: như một $\mathbb{Q}$-không gian vectơ, $\mathbb{Q}[x]/(x^2 + 1)$ có độ dài $2$. @fig:flen-length cho thấy $\Omega(n)$ với $n \leq 30$.

::: figure fig:flen-length {fig=a6-flen-length width=0.95}
Độ dài $\ell(\mathbb{Z}/n) = \Omega(n)$ với $n = 1, \dots, 30$, dưới dạng các cột. Màu nhấn đánh dấu các số nguyên tố, có độ dài $1$. Các cột cao nhất là $n = 16$ và $n = 24$, có độ dài $4$.
:::

Theo phần 3, mọi nhóm abel cấp $n$ đều có cùng độ dài và cùng các nhân tử hợp thành. Vậy độ dài không phân biệt được $\mathbb{Z}/4$ với $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.

::: algorithm alg:flen-length (Độ dài từ một phân tích thành nhân tử) {lean="none: chứng minh rằng phương pháp đúng dựa vào độ dài của một thương của một miền iđêan chính, mà Lean chưa có"}
Đầu vào: các nhân tử bất biến $d_1, \dots, d_s \geq 1$ của một nhóm abel hữu hạn $G = \bigoplus \mathbb{Z}/d_i$. Đầu ra: $\ell(G)$ và các nhân tử hợp thành.

1. $\ell \gets 0$, và $c(p) \gets 0$ với mỗi số nguyên tố $p$
2. với $i = 1, \dots, s$: $\quad m \gets d_i$
3. $\quad$ với $p = 2, 3, \dots$ chừng nào $p^2 \leq m$: chừng nào $p \mid m$: $m \gets m/p$, $c(p) \gets c(p) + 1$, $\ell \gets \ell + 1$
4. $\quad$ nếu $m > 1$: $c(m) \gets c(m) + 1$, $\ell \gets \ell + 1$
5. trả về $\ell$ và các $\mathbb{Z}/p$ với $c(p) > 0$, mỗi cái $c(p)$ lần
:::

Theo @cor:flen-length-rules và @prop:flen-zn-length, đầu ra là đúng. Khối lượng công việc là $O(\sqrt{d_i})$ phép chia cho mỗi $i$. Gói `examples/A6/length` làm theo thuật toán này, và làm điều tương tự cho $\mathbb{F}_p[x]/(f)$, bằng phép chia thử cho các đa thức monic của lần lượt từng bậc:

```go file=examples/A6/length/length.go region=factors
for _, d := range inv {
    m := d
    for p := int64(2); p*p <= m; p++ {
        for m%p == 0 {
            m /= p
            c[p]++
        }
    }
    if m > 1 {
        c[m]++ // the last prime factor is larger than the square root
    }
}
```

## Không gian vectơ trên một vành chia

::: proposition prop:flen-vector-space (Độ dài trên một vành chia)
Cho $D$ là một vành chia.

1. $D$ là đơn khi xem như môđun trái trên chính nó.
2. $\ell(D^n) = n$. Vậy $D^m \cong D^n$ chỉ khi $m = n$, và một dây chuyền ngặt các không gian con của $D^n$ có nhiều nhất $n + 1$ số hạng.
:::

::: proof
Một iđêan trái $L \neq 0$ của $D$ chứa một $d \neq 0$ nào đó, nên nó chứa $d^{-1}d = 1$, và $L = D$. Đây là phần 1. Phần 2 suy ra từ phần 1 của @cor:flen-length-rules, và từ phần 2 của @thm:flen-jordan-holder.
:::

::: lean prop:flen-vector-space
:::

Vậy số chiều của một không gian trên $D$ là độ dài của nó, như trên một trường. Điều này lại cho thấy một vành chia có số cơ sở bất biến, như @thm:lmod-ibn-division đã chứng minh.

::: check chk:flen-length
1. Tìm $\ell(\mathbb{Z}/72)$ và các nhân tử hợp thành.
2. Tìm độ dài của $\mathbb{F}_2[x]/(x^4 + x)$ như một $\mathbb{F}_2[x]$-môđun.
3. Cho $0 \to \mathbb{Z}/4 \to B \to \mathbb{Z}/6 \to 0$ là khớp. Tìm $\ell(B)$ và $|B|$.
:::
