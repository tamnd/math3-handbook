---
title: "Mở rộng"
source: content/A10-homological-algebra/05-ext-tor/04-exto-extensions.md
source_hash: "ea42a699"
translator: agent
reviewed_by: ""
---

## Lớp của một mở rộng

Một mở rộng của $A$ bởi $B$ là một dãy khớp ngắn
$$ \xi\colon \quad 0 \to B \xrightarrow{\ i\ } E \xrightarrow{\ p\ } A \to 0 . $$ {#eq:exto-extension}
Hai mở rộng *tương đương* khi một đồng cấu $\varphi\colon E \to E'$ thỏa mãn $\varphi i = i'$ và $p'\varphi = p$ (@def:exsq-module-extension). Theo bổ đề năm ngắn, một $\varphi$ như vậy là một đẳng cấu. Đây là một **tương đương của các mở rộng môđun**. A6 đã tìm $p$ lớp cho $\mathbb{Z}/p$ bởi $\mathbb{Z}/p$, với một phép tính bằng tay, và đã hứa một nhóm.

Dãy $\xi$ cho một cấu xạ nối $\delta\colon \operatorname{Hom}(A, A) \to \operatorname{Ext}^1(A, B)$ trong @eq:exto-ext-long với $M = A$.

::: definition def:exto-class (Lớp của một mở rộng)
*Lớp* của mở rộng $\xi$ là $c(\xi) = \delta(1_A) \in \operatorname{Ext}^1(A, B)$.
:::

::: lean def:exto-class
:::

Lớp là $0$ đúng khi $1_A$ đến từ $\operatorname{Hom}(A, E)$, tức là khi $\xi$ chẻ ra. Vậy $c(\xi)$ là cản trở đối với việc chẻ ra. Bổ đề tiếp theo tính nó.

::: lemma lem:exto-class (Lớp tính bằng một giải thức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\varepsilon\colon P \to A$ là một giải thức xạ ảnh. Cho $\lambda\colon P_0 \to E$ thỏa mãn $p\lambda = \varepsilon$, và cho $h\colon P_1 \to B$ là đồng cấu với $ih = \lambda d_1$. Khi đó $hd_2 = 0$ và $c(\xi) = -[h]$.
:::

::: proof
Ta có $p\lambda d_1 = \varepsilon d_1 = 0$, nên $h$ tồn tại, và $ihd_2 = \lambda d_1d_2 = 0$. Trong $\operatorname{Hom}^\bullet(P, A)$ đối chu trình của $1_A$ là $\varepsilon$. Nó nâng lên thành $\lambda \in \operatorname{Hom}(P_0, E)$. Theo @eq:exto-ext-sign, $d(\lambda) = -\lambda d_1 = -ih$. Vậy $\delta[\varepsilon] = -[h]$ theo @prop:lexh-delta-formula.
:::

Không có các dấu của @eq:exto-ext-sign thì lớp là $+[h]$. Đây là nhân tử $\varepsilon_1 = -1$ của @eq:exto-epsilon.

::: theorem thm:exto-extensions (Ext và các mở rộng) {lean="none: Mathlib có Ext cùng với lớp của một dãy khớp ngắn, nhưng không có song ánh của nhóm Ext thứ nhất với các lớp mở rộng"}
Ánh xạ $\xi \mapsto c(\xi)$ là một song ánh từ các lớp tương đương của các mở rộng của $A$ bởi $B$ đến $\operatorname{Ext}^1(A, B)$. Các mở rộng chẻ ra đi đến $0$.
:::

::: proof
Các mở rộng tương đương có cùng một lớp, vì $\delta$ là tự nhiên. Cố định một giải thức xạ ảnh $P \to A$, và cho $K = \operatorname{im} d_1 = \ker \varepsilon$. Một đồng cấu $h\colon P_1 \to B$ với $hd_2 = 0$ có dạng $h = \bar hd_1$ với $\bar h\colon K \to B$, vì $K \cong P_1/\operatorname{im} d_2$.

*Toàn ánh.* Cho $h$ là một đồng cấu như vậy. Đặt
$$ E_h = (B \oplus P_0)/\{(\bar hk, -k) : k \in K\}, \qquad i(b) = [b, 0], \qquad p[b, x] = \varepsilon x . $$ {#eq:exto-pushout}
Nếu $[b, 0] = 0$, thì $k = 0$ và $b = 0$, nên $i$ là đơn ánh. Ánh xạ $p$ là toàn ánh. Nếu $\varepsilon x = 0$, thì $x \in K$ và $[b, x] = [b + \bar hx, 0]$. Vậy đây là một mở rộng $\xi_h$. Cấu xạ nâng $\lambda x = [0, x]$ thỏa mãn $\lambda d_1y = [0, d_1y] = [hy, 0]$, nên $c(\xi_h) = -[h]$ theo @lem:exto-class. Mỗi phần tử của $\operatorname{Ext}^1(A, B)$ là $-[h]$ với $h$ nào đó.

*Đơn ánh.* Cho $\xi$ và $\xi'$ có cùng một lớp, với $\lambda, h$ và $\lambda', h'$ như trong bổ đề. Khi đó $h' - h = gd_1$ với $g\colon P_0 \to B$ nào đó. Thay $\lambda$ bằng $\lambda + ig$. Đây cũng là một cấu xạ nâng của $\varepsilon$, và nó thay $h$ bằng $h + gd_1 = h'$. Vậy ta có thể giả sử $h = h'$. Mỗi phần tử của $E$ là $ib + \lambda x$ với $b \in B$ và $x \in P_0$. Đặt
$$ \varphi(ib + \lambda x) = i'b + \lambda'x . $$
Ánh xạ này được định nghĩa tốt: nếu $ib + \lambda x = 0$, thì $\varepsilon x = 0$, nên $x \in K$ và $\lambda x = i\bar hx$. Do đó $b = -\bar hx$ và $i'b + \lambda'x = 0$. Ta có $\varphi i = i'$ và $p'\varphi = p$, nên $\xi$ và $\xi'$ tương đương.
:::

::: example ex:exto-cyclic (Các mở rộng của các nhóm cyclic)
Cho $m, n \geq 1$, $A = \mathbb{Z}/m$ và $B = \mathbb{Z}/n$. Với $P_1 = P_0 = \mathbb{Z}$ và $d_1 = m$ một đồng cấu $h\colon \mathbb{Z} \to \mathbb{Z}/n$ được cho bởi $k = h(1)$. Theo @eq:exto-pushout
$$ E_k = \langle u, e \mid nu = 0,\ me = ku \rangle, \qquad i(1) = u, \qquad p(u) = 0,\ p(e) = 1 . $$ {#eq:exto-ek}
Các lớp là các phần tử của $\operatorname{Ext}^1(\mathbb{Z}/m, \mathbb{Z}/n) = (\mathbb{Z}/n)/m(\mathbb{Z}/n) \cong \mathbb{Z}/\gcd(m, n)$. Ma trận quan hệ của $E_k$ có định thức $mn$, sai khác dấu, và các phần tử của nó có ước chung lớn nhất $g = \gcd(m, n, k)$. Vậy $E_k \cong \mathbb{Z}/g \oplus \mathbb{Z}/(mn/g)$.

Với $m = n = p$ nguyên tố có $p$ lớp, như trong @fig:exto-classes với $p = 3$. Lớp $k = 0$ là $\mathbb{Z}/p \oplus \mathbb{Z}/p$. Cả $p - 1$ lớp còn lại đều có nhóm $\mathbb{Z}/p^2$, và chúng khác nhau ở các ánh xạ $i$ và $p$. Đây là @prop:exsq-zp-extensions.
:::

::: figure fig:exto-classes {fig=a10-exto-classes width=0.95}
Ba lớp các mở rộng của $\mathbb{Z}/3$ bởi $\mathbb{Z}/3$. Mỗi cột là một lớp kề của $B$, và các mũi tên cộng thêm phần tử nâng $e$ của $1$. Sau ba bước ta trở lại trong $B$, tại $3e = ku$. Các lớp $k = 1$ và $k = 2$ có cùng nhóm $\mathbb{Z}/9$.
:::

## Đối tích thớ và tích thớ

Một đồng cấu $b\colon B \to B'$ biến $\xi$ thành *đối tích thớ* $b_\ast\xi$ với $E'' = (B' \oplus E)/\{(bx, -ix) : x \in B\}$. Một đồng cấu $a\colon A' \to A$ biến nó thành *tích thớ* $a^\ast\xi$ với $E' = \{(e, y) \in E \oplus A' : pe = ay\}$. Cả hai là các mở rộng, của $A$ bởi $B'$ và của $A'$ bởi $B$. Chúng đi kèm với các ánh xạ $\xi \to b_\ast\xi$ và $a^\ast\xi \to \xi$, như trong @fig:exto-extension.

::: figure fig:exto-extension {fig=a10-exto-extension width=0.95}
Hàng giữa: mở rộng $\xi$. Hàng trên: tích thớ của nó dọc theo $a$. Hàng dưới: đối tích thớ của nó dọc theo $b$. Các hình vuông có màu là hình vuông tích thớ và hình vuông đối tích thớ.
:::

::: proposition prop:exto-morphism (Các cấu xạ của các mở rộng)
Cho $(b, e, a)$ là một cấu xạ từ một mở rộng $\xi$ của $A$ bởi $B$ đến một mở rộng $\xi'$ của $A'$ bởi $B'$. Khi đó $b_\ast c(\xi) = a^\ast c(\xi')$ trong $\operatorname{Ext}^1(A, B')$. Nói riêng, $c(b_\ast\xi) = b_\ast c(\xi)$, và $c(a^\ast\xi) = a^\ast c(\xi)$ với $a\colon A' \to A$.
:::

::: proof
Cấu xạ của các mở rộng cho một cấu xạ của các dãy khớp dài của $\operatorname{Hom}(A, -)$. Vậy $b_\ast\delta(1_A) = \delta'(a)$ với $\delta'\colon \operatorname{Hom}(A, A') \to \operatorname{Ext}^1(A, B')$. Hợp thành với $a$ là một biến đổi tự nhiên $\operatorname{Hom}(A', -) \to \operatorname{Hom}(A, -)$, và các cấu xạ nối giao hoán với nó. Vậy $\delta'(a) = \delta'(a^\ast 1_{A'}) = a^\ast c(\xi')$. Các khẳng định cuối là các trường hợp $a = 1$ và $b = 1$.
:::

::: lean prop:exto-morphism
:::

Trong @sec:exto-opening mở rộng $E$ là tích thớ của $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$ dọc theo $g$.

## Tổng của hai mở rộng

$\operatorname{Ext}^1(A, B)$ là một nhóm, nên ta có thể cộng các mở rộng. Baer đã làm điều đó trước khi hàm tử Ext tồn tại.

::: definition def:exto-baer-sum (Tổng Baer) {lean="none: Mathlib không có tổng Baer của các mở rộng"}
Cho $\xi$ và $\xi'$ là các mở rộng của $A$ bởi $B$ với các số hạng ở giữa $E$ và $E'$. **Tổng Baer** $\xi + \xi'$ là mở rộng với số hạng ở giữa
$$ E'' = \{(e, e') \in E \oplus E' : pe = p'e'\} \,/\, \{(ix, -i'x) : x \in B\} , $$ {#eq:exto-baer}
với $B \to E''$, $x \mapsto [ix, 0]$, và $E'' \to A$, $[e, e'] \mapsto pe$.
:::

::: theorem thm:exto-baer-sum (Tổng Baer) {lean="none: phát biểu dùng tổng Baer của các mở rộng, mà Mathlib không có"}
$\xi + \xi'$ là một mở rộng của $A$ bởi $B$, và $c(\xi + \xi') = c(\xi) + c(\xi')$. Vậy các lớp mở rộng lập thành một nhóm abel đẳng cấu với $\operatorname{Ext}^1(A, B)$. Mở rộng chẻ ra là phần tử không của nó, và nghịch đảo của $(E, i, p)$ là $(E, -i, p)$.
:::

::: proof
Cho $i''$ và $p''$ là hai ánh xạ của @eq:exto-baer. Nếu $[ix, 0] = 0$, thì $(ix, 0) = (iy, -i'y)$, nên $y = 0$ và $x = 0$. Ánh xạ $p''$ là toàn ánh, vì $p$ và $p'$ là toàn ánh. Nếu $pe = 0 = p'e'$, thì $e = ix$ và $e' = i'x'$, và $[ix, i'x'] = [i(x + x'), 0]$. Vậy $\xi + \xi'$ là một mở rộng.

Lấy các cấu xạ nâng $\lambda$, $\lambda'$ của $\varepsilon$ với $h$ và $h'$ như trong @lem:exto-class. Khi đó $\lambda''x = [\lambda x, \lambda'x]$ là một cấu xạ nâng của $\varepsilon$ đến $E''$, và
$$ \lambda''d_1y = [ihy,\ i'h'y] = i''(hy + h'y) . $$
Vậy $h'' = h + h'$, và các lớp cộng với nhau. Lớp của $(E, -i, p)$ là $-c(\xi)$, vì $-h$ thay chỗ của $h$. Phần còn lại được suy ra từ @thm:exto-extensions.
:::

@fig:exto-baer cho thấy một tổng. Nói chung tổng Baer của $E_k$ và $E_{k'}$ trong @eq:exto-ek là $E_{k + k'}$: ta có $m(e, e') = (ku, k'u') \sim ((k + k')u, 0)$.

::: figure fig:exto-baer {fig=a10-exto-baer width=0.95}
Tổng Baer của hai mở rộng của $\mathbb{Z}/3$ bởi $\mathbb{Z}/3$, cả hai có lớp $k = 1$. Các cặp $(e, e')$ trên cùng một phần tử của $A$ lập thành ba khối. Thương đồng nhất các cặp trên một đường có màu. Ba bước của $(e, e')$ dẫn đến $(u, u) \sim (2u, 0)$, nên tổng có $k = 2$.
:::

::: algorithm alg:exto-baer (Tổng Baer của các mở rộng của các nhóm cyclic hữu hạn)
Đầu vào: $m, n \geq 1$ và hai mở rộng của $\mathbb{Z}/m$ bởi $\mathbb{Z}/n$, mỗi mở rộng được cho bởi $k$ của nó trong @eq:exto-ek. Đầu ra: $k$ của tổng Baer, tìm từ nhóm $E''$.

1. Viết các phần tử của $E_k$ là $ye + xu$ với $0 \leq y < m$ và $0 \leq x < n$. Trong một tổng, trừ $m$ khỏi $y$ và cộng $k$ vào $x$ khi $y \geq m$.
2. Liệt kê các cặp $(e_1, e_2)$ có cùng $y$, và chọn cặp với $x_2 = 0$ trong mỗi lớp của @eq:exto-baer.
3. Cộng cặp $(e, e)$ với chính nó $m$ lần, và đọc kết quả trong ảnh của $B$.
:::

```go file=examples/A10/exto/baer.go region=baer
// Add returns the sum of two elements of E, with the carry M e = K u.
func (e Extension) Add(a, b [2]int) [2]int {
    y, x := a[0]+b[0], a[1]+b[1]
    if y >= e.M {
        y, x = y-e.M, x+e.K
    }
    return [2]int{y, x % e.N}
}

// BaerSum returns the K of the Baer sum of e and f, which have the same M
// and the same N. A pair (a, b) with a[0] = b[0] is an element of the sum.
func BaerSum(e, f Extension) int {
    var a, b [2]int
    for range e.M {
        a, b = e.Add(a, [2]int{1, 0}), f.Add(b, [2]int{1, 0})
        a, b[1] = e.Add(a, [2]int{0, b[1]}), 0 // (a, b + x u) ~ (a + x u, b)
    }
    return a[1]
}
```

::: check chk:exto-extensions
1. Có bao nhiêu lớp mở rộng của $\mathbb{Z}/6$ bởi $\mathbb{Z}/4$, và những nhóm nào xuất hiện?
2. Lớp nào trong $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z}) = \mathbb{Z}/4$ ứng với mở rộng $E$ của @sec:exto-opening, sai khác dấu?
3. Cho $B$ là một nhóm chia được. @thm:exto-extensions nói gì về $E$?
:::
