---
title: Phép thử Solovay-Strassen
source: content/T1-elementary-number-theory/11-primality-factoring/03-prt-solovay.md
source_hash: "cebca7fe"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn Euler (@thm:qres-euler-criterion) cho một phép thử tinh hơn định lý Fermat. Với một số nguyên tố lẻ $n$ và $\gcd(a, n) = 1$,
$$
a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n .
$$
Với một hợp số lẻ $n$, vế phải vẫn có nghĩa như một ký hiệu Jacobi (@def:rcp-jacobi), và @alg:rcp-jacobi tính nó bằng luật thuận nghịch, không cần các ước của $n$. Gọi một phần tử khả nghịch $a$ là một cơ sở nói dối Euler của $n$ nếu đồng dư thức đúng. **Phép thử Solovay-Strassen** năm 1977 chọn các cơ sở ngẫu nhiên $a$ và trả lời “hợp số” ngay khi $\gcd(a, n) > 1$ hoặc đồng dư thức sai [@solovay1977].

```go file=examples/T1/primality/primality.go region=solovay
// Euler reports whether the odd n >= 3 passes the Solovay-Strassen test to
// the base a, that is, whether a^((n-1)/2) ≡ (a/n) (mod n) with the Jacobi
// symbol (a/n), and (a/n) is not 0.
func Euler(n, a uint64) bool {
    j := qres.Jacobi(a, n)
    x := modarith.PowMod(a, (n-1)/2, n)
    return (j == 1 && x == 1) || (j == -1 && x == n-1)
}
```

Bình phương của đồng dư thức là $a^{n-1} \equiv 1$, nên mỗi cơ sở nói dối Euler là một cơ sở nói dối Fermat. Cái lợi là không có hợp số nào nói dối với mọi cơ sở.

::: proposition prop:prt-solovay (Các cơ sở nói dối Euler chiếm nhiều nhất một nửa)
Cho $n$ là một hợp số lẻ. Khi đó nhiều nhất $\varphi(n)/2$ phần tử khả nghịch modulo $n$ là cơ sở nói dối Euler.
:::

::: proof
Trước hết giả sử có một phần tử khả nghịch $b$ không phải là cơ sở nói dối Euler. Nếu $a$ là một cơ sở nói dối, thì $(ab)^{(n-1)/2} \equiv \left(\frac{a}{n}\right) b^{(n-1)/2}$ và $\left(\frac{ab}{n}\right) = \left(\frac{a}{n}\right)\left(\frac{b}{n}\right)$, theo @prop:rcp-jacobi-rules. Vì $\left(\frac{a}{n}\right) = \pm 1$, tích $ab$ không phải là cơ sở nói dối. Vậy $a \mapsto ab$ ánh xạ một đối một các cơ sở nói dối vào các phần tử khả nghịch còn lại, và các cơ sở nói dối chiếm nhiều nhất một nửa số phần tử khả nghịch.

Còn phải tìm $b$. Trước hết giả sử $p^e$ chia hết đúng $n$ với $e \geq 2$. Theo @thm:ord-which-n, có một căn nguyên thủy $g$ modulo $p^e$, có cấp $p^{e-1}(p - 1)$. Theo @thm:zn-crt-map, có $b$ với $b \equiv g \pmod{p^e}$ và $b \equiv 1 \pmod{n/p^e}$. Nếu $b$ là một cơ sở nói dối, thì $b^{n-1} \equiv 1 \pmod n$, nên $p^{e-1}(p - 1) \mid n - 1$ và $p \mid n - 1$, điều này sai.

Nếu không thì $n$ không có ước chính phương, và $n = pm$ với một số nguyên tố $p$ và $m \geq 3$ nguyên tố cùng nhau với $p$. Cho $c$ là một phi thặng dư bậc hai modulo $p$, và chọn $b \equiv c \pmod p$ và $b \equiv 1 \pmod m$. Khi đó $\left(\frac{b}{n}\right) = \left(\frac{c}{p}\right)\left(\frac{1}{m}\right) = -1$. Nếu $b$ là một cơ sở nói dối, thì $b^{(n-1)/2} \equiv -1 \pmod m$. Nhưng $b \equiv 1 \pmod m$ cho $b^{(n-1)/2} \equiv 1 \pmod m$, và $1 \not\equiv -1$ vì $m \geq 3$.
:::

Vậy với một hợp số $n$, mỗi vòng trả lời “có lẽ nguyên tố” với xác suất nhiều nhất $1/2$, và $t$ vòng độc lập với xác suất nhiều nhất $2^{-t}$. Với 561, có 320 phần tử khả nghịch là cơ sở nói dối Fermat nhưng chỉ 80 là cơ sở nói dối Euler. Cơ sở 2 là một trong số đó, vì $2^{280} \equiv 1$ và $\left(\frac{2}{561}\right) = 1$ do $561 \equiv 1 \pmod 8$. Phép thử của mục tiếp theo không cần ký hiệu Jacobi và nói dối ít hơn.

::: check chk:prt-solovay
1. Chứng tỏ rằng 5 không phải là cơ sở nói dối Euler của 561, biết $5^{280} \equiv 67 \pmod{561}$.
2. Chứng tỏ rằng $1$ và $n - 1$ là các cơ sở nói dối Euler của mọi số lẻ $n \equiv 1 \pmod 4$.
3. Vì sao phép thử phải loại một cơ sở có $\left(\frac{a}{n}\right) = 0$, ngay cả khi $a^{(n-1)/2} \equiv 0 \pmod n$? Hãy thử với $n = 9$ và $a = 3$.
:::
