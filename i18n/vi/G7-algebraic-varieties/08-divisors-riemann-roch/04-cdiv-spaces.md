---
title: "Các không gian L(D)"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/04-cdiv-spaces.md
source_hash: "fd11786b"
translator: agent
reviewed_by: ""
---

## Hàm có cực điểm bị chặn

::: definition def:cdiv-space (Không gian $L(D)$)
Cho $D$ là một ước trên một đường cong $C$. **Không gian Riemann-Roch của đường cong** $C$ ứng với $D$ là
$$ L(D) = \{ f \in k(C) : f = 0 \ \text{hoặc} \ \operatorname{div} f + D \ge 0 \} , $$ {#eq:cdiv-space}
và $l(D) = \dim_k L(D)$.
:::

::: lean def:cdiv-space
:::

Vậy $f \in L(D)$ có nghĩa là $\operatorname{ord}_p f \ge -n_p(D)$ với mọi $p$. Một hệ số dương của $D$ cho phép một cực điểm có cấp không vượt quá hệ số đó. Một hệ số âm đòi hỏi một không điểm. Theo @eq:cdiv-order-rules, $L(D)$ là một không gian vectơ trên $k$.

Trên $\mathbb{P}^1$ không gian $L(n[\infty])$ gồm các đa thức bậc nhiều nhất $n$, nên $l(n[\infty]) = n + 1$ với $n \ge 0$. Trên mọi đường cong ta có $L(0) = k$, vì một hàm không có cực điểm là hằng. Nếu $\deg D < 0$ thì $L(D) = 0$: một hàm khác không $f \in L(D)$ sẽ cho $0 = \deg \operatorname{div} f \ge -\deg D > 0$.

::: lemma lem:cdiv-one-step (Thêm một điểm) {lean="none: thư viện này chỉ có bao hàm thức của hai không gian, chưa có các cận cho số chiều"}
Với mọi ước $D$ và mọi điểm $p$ ta có $L(D) \subseteq L(D + p)$ và $l(D) \le l(D + p) \le l(D) + 1$.
:::

::: proof
Đặt $n = n_p(D)$, và cho $t$ là một phần tử đơn trị hóa tại $p$. Với $f \in L(D + p)$ hàm $t^{n + 1}f$ chính quy tại $p$. Ánh xạ $f \mapsto (t^{n + 1}f)(p)$ từ $L(D + p)$ vào $k$ là tuyến tính. Hạt nhân của nó gồm các $f$ với $\operatorname{ord}_p f \ge -n$, nên nó là $L(D)$.
:::

::: proposition prop:cdiv-bound (Một cận trên) {lean="none: the Lean files state the step from D to D + p for L(D), but the bound by deg D + 1 needs the dimension of L(D + p)/L(D) at most 1, which needs the residue field at p equal to k"}
Nếu $\deg D \ge -1$ thì $l(D) \le \deg D + 1$. Đặc biệt, $l(D)$ hữu hạn với mọi ước $D$.
:::

Chứng minh là @exr:cdiv-bound. Đường thẳng có dấu bằng với mọi $D$ như thế. Mọi đường cong khác có $l(D)$ nhỏ hơn với một $D$ nào đó, chẳng hạn $l(p) = 1$ với mỗi điểm (@cor:cdiv-one-pole).

Nếu $D - E = \operatorname{div} h$ thì $f \mapsto fh$ là một đẳng cấu $L(D) \to L(E)$, vì $\operatorname{div}(fh) + E = \operatorname{div} f + D$. Vậy $l(D)$ chỉ phụ thuộc vào lớp của $D$.

## Một bảng cho đường bậc ba

::: example ex:cdiv-cubic-table (Cơ sở của $L(nO)$)
Cho $C$ là đường cong $y^2 = x^3 - x$, với $\operatorname{char} k \ne 2$. Theo Mục 8.1, một hàm không có cực điểm ngoài $O$ có dạng $A(x) + B(x)y$, và cấp cực điểm của nó tại $O$ là số lớn hơn trong hai số $2 \deg A$ và $2\deg B + 3$. Vậy $L(nO)$ có một cơ sở gồm các đơn thức $x^i$ và $x^iy$.

| $n$ | Cơ sở của $L(nO)$ | $l(nO)$ |
| --- | --- | --- |
| $0$ | $1$ | $1$ |
| $1$ | $1$ | $1$ |
| $2$ | $1, x$ | $2$ |
| $3$ | $1, x, y$ | $3$ |
| $4$ | $1, x, y, x^2$ | $4$ |
| $5$ | $1, x, y, x^2, xy$ | $5$ |
| $6$ | $1, x, y, x^2, xy, x^3$ | $6$ |

Bảy đơn thức $1, x, y, x^2, xy, x^3, y^2$ đều nằm trong $L(6O)$. Không gian này có số chiều $6$, nên có một hệ thức tuyến tính giữa chúng. Đó chính là phương trình $y^2 = x^3 - x$ của đường cong.
:::

Trong @exr:cdiv-genus-one-cubic ta đi theo chiều ngược lại: từ các số chiều $l(nO) = n$ ta tìm ra phương trình của một đường bậc ba. Phép đếm này cũng đúng cho mọi đường cong $y^2 = h(x)$ của @ex:cdiv-hyperelliptic-model với $\deg h = 2m + 1$.

::: algorithm alg:cdiv-rr-basis (Cơ sở của $L(nO)$ cho $y^2 = h(x)$)
Đầu vào: bậc lẻ $e = 2m + 1$ của một đa thức $h$ chỉ có nghiệm đơn, và $n \ge 0$. Đầu ra: một cơ sở của $L(nO)$, sắp theo cấp cực điểm tại $O$.

1. Liệt kê các hàm $x^i$ với $i \ge 0$ và $2i \le n$.
2. Liệt kê các hàm $x^iy$ với $i \ge 0$ và $2i + e \le n$.
3. Sắp chung hai danh sách theo các cấp cực điểm $2i$ và $2i + e$.
:::

```go file=examples/G7/divisors/divisors.go region=basis
// Monomial is the function x^I y^J, with J = 0 or 1.
type Monomial struct{ I, J, Pole int }

// Basis returns a basis of L(nO) for y^2 = h(x) with deg h = e odd. The
// functions are ordered by the order of their pole at O.
func Basis(e, n int) []Monomial {
    var r []Monomial
    for j := 0; j <= 1; j++ {
        for i := 0; 2*i+e*j <= n; i++ {
            r = append(r, Monomial{i, j, 2*i + e*j})
        }
    }
    sort.Slice(r, func(a, b int) bool { return r[a].Pole < r[b].Pole })
    return r
}
```

Các hàm không có cực điểm ngoài $O$ là các hàm $A(x) + B(x)y$, vì $k[x, y]/(y^2 - h)$ là vành tọa độ của phần afin. Các hàm được liệt kê có các cấp cực điểm khác nhau, nên chúng độc lập tuyến tính, và các hạng tử cao nhất của $A$ và $B$ không thể triệt tiêu nhau. Điều này chứng minh rằng đầu ra là một cơ sở. Các cấp cực điểm xuất hiện là mọi số chẵn và mọi số lẻ từ $2m + 1$ trở đi. Thiếu $m$ số lẻ $1, 3, \dots, 2m - 1$, và
$$ l(nO) = n + 1 - m \qquad \text{với } n \ge 2m . $$ {#eq:cdiv-hyperelliptic-count}
Với $m = 2$ các số chiều là $1, 1, 2, 2, 3, 4, 5$ khi $n = 0, \dots, 6$. Các phép kiểm thử của chương trình kiểm tra những số này bằng một cách thứ hai. Chúng tính hạng của ma trận các giá trị của mọi $x^iy^j$ với $2i + ej \le n$ và $j \le 3$ tại nhiều hơn $n$ điểm trên $\mathbb{F}_{101}$. Một hàm trong $L(nO)$ có nhiều hơn $n$ không điểm thì bằng $0$, nên hạng này là $l(nO)$.

## Hệ tuyến tính và ánh xạ

Cho $l(D) \ge 1$. Mỗi hàm khác không $f \in L(D)$ cho ước hữu hiệu $\operatorname{div} f + D$, và ta được mọi ước hữu hiệu trong lớp của $D$ theo cách này. Hai hàm cho cùng một ước khi và chỉ khi chúng sai khác một nhân tử hằng. Vậy tập
$$ |D| = \{ E \ge 0 : E \sim D \} $$ {#eq:cdiv-linear-system}
là một không gian xạ ảnh có số chiều $l(D) - 1$. Nó là *hệ tuyến tính đầy đủ* của $D$. Một điểm $p$ nằm trong mọi ước của $|D|$ là một *điểm cơ sở* của $|D|$. Theo định nghĩa của $L(D - p)$, điều này có nghĩa là $L(D - p) = L(D)$. Vậy $|D|$ không có điểm cơ sở khi và chỉ khi $l(D - p) = l(D) - 1$ với mọi $p \in C$.

Một cơ sở $f_0, \dots, f_r$ của $L(D)$ cho ánh xạ hữu tỉ
$$ \varphi_D : C \to \mathbb{P}^r , \qquad p \mapsto [f_0(p) : \dots : f_r(p)] , $$ {#eq:cdiv-map}
và ánh xạ này là một cấu xạ theo @prop:cdiv-extend. Một cơ sở khác làm nó thay đổi bởi một phép biến đổi xạ ảnh. Ảnh của nó không nằm trong một siêu phẳng nào, vì các $f_i$ độc lập tuyến tính.

Giả sử $|D|$ không có điểm cơ sở. Cho $p \in C$, $n = n_p(D)$, và cho $t$ là một phần tử đơn trị hóa tại $p$. Các hàm $g_i = t^nf_i$ chính quy tại $p$, và chúng không đồng thời bằng $0$ tại $p$. Vậy $\varphi_D = [g_0 : \dots : g_r]$ gần $p$. Với một dạng tuyến tính $\sum a_iX_i \ne 0$ và $f = \sum a_if_i$ ta có $\operatorname{ord}_p \sum a_ig_i = \operatorname{ord}_p f + n$. Do đó
$$ \text{siêu phẳng } \sum a_iX_i = 0 \text{ cắt ra ước } \operatorname{div} f + D \text{ của } |D| . $$ {#eq:cdiv-hyperplanes}

::: example ex:cdiv-maps (Ba ánh xạ)
Với $D = d[\infty]$ trên $\mathbb{P}^1$ và $d \ge 1$, ánh xạ là $t \mapsto [1 : t : \dots : t^d]$, và ảnh là đường cong hữu tỉ chuẩn tắc bậc $d$. Trên $y^2 = x^3 - x$ ước $2O$ cho $[1 : x]$, một ánh xạ bậc $2$ tới $\mathbb{P}^1$. Ước $3O$ cho $[1 : x : y]$. Đây chính là đường bậc ba phẳng, và các ước của $|3O|$ là các thiết diện đường thẳng của nó.
:::

Khi nào $\varphi_D$ là một đẳng cấu lên ảnh của nó? Có hai điều có thể gây trở ngại. Hai điểm có thể có cùng một ảnh, và ánh xạ có thể có đạo hàm $0$ tại một điểm, như $t \mapsto (t^2, t^3)$ tại $0$.

::: lemma lem:cdiv-closed-embedding (Phép thử cho một phép nhúng) {lean="none: Mathlib has no morphisms from a smooth projective curve to P^r and no criterion for isomorphisms of curves, so this test has no statement there"}
Cho $\varphi : C \to \mathbb{P}^r$ là một cấu xạ đơn ánh. Giả sử với mỗi $p \in C$ có một hàm hữu tỉ $g$ trên $\mathbb{P}^r$ chính quy tại $\varphi(p)$ và có $\operatorname{ord}_p(\varphi^*g) = 1$. Khi đó $C' = \varphi(C)$ là một đường cong xạ ảnh trơn, và $\varphi : C \to C'$ là một đẳng cấu.
:::

::: proof
Ảnh $C'$ là đóng (@cor:mrat-image) và bất khả quy. Mọi thớ của $\varphi : C \to C'$ chỉ gồm một điểm, nên $\varphi$ là một cấu xạ hữu hạn (@prop:vdim-finite-fibres). Mỗi điểm của $C'$ có một lân cận mở afin $V \subseteq C'$ sao cho $\varphi^{-1}(V)$ là afin và $B = k[\varphi^{-1}(V)]$ là một môđun hữu hạn sinh trên $A = k[V]$. Vì $\varphi$ toàn ánh, $A \to B$ đơn ánh, và ta xem $A$ như một vành con của $B$. Ta chứng minh $A = B$.

Cho $q \in V$, cho $\mathfrak{m}$ là iđêan tối đại của nó trong $A$, và cho $p$ là điểm nằm trên $q$. Như trong chứng minh của @thm:cdiv-degree, các iđêan tối đại của $B_{\mathfrak{m}}$ ứng với các điểm nằm trên $q$. Chỉ có một điểm như thế, nên $B_{\mathfrak{m}} = \mathcal{O}_{C,p}$. Hàm $\varphi^*g$ trong giả thiết là một phần tử đơn trị hóa tại $p$, nên $g(q) = 0$ và $\varphi^*g \in \mathfrak{m}A_{\mathfrak{m}}$. Do đó $\mathfrak{m}B_{\mathfrak{m}}$ là iđêan tối đại của $\mathcal{O}_{C,p}$, và $B_{\mathfrak{m}}/\mathfrak{m}B_{\mathfrak{m}} = k$. Điều này cho $B_{\mathfrak{m}} = A_{\mathfrak{m}} + \mathfrak{m}B_{\mathfrak{m}}$. Theo bổ đề Nakayama (A6, @thm:jrad-nakayama), $B_{\mathfrak{m}} = A_{\mathfrak{m}}$.

Vậy môđun $B/A$ bằng $0$ sau khi địa phương hóa tại mọi iđêan tối đại của $A$, nên chính nó bằng $0$ (A7, @prop:lclz-exact-local). Khi đó $\varphi : \varphi^{-1}(V) \to V$ là một đẳng cấu. Các tập $V$ này phủ $C'$, và $\varphi$ là song ánh, nên $\varphi^{-1}$ là một cấu xạ. Đường cong $C'$ trơn và có số chiều $1$, vì nó đẳng cấu với $C$.
:::

::: proposition prop:cdiv-embedding (Phép nhúng bằng $|D|$) {lean="none: Mathlib has no maps phi_D of a curve to projective space given by L(D), so the embedding by a linear system has no statement there"}
Cho $D$ là một ước trên $C$ với
$$ l(D - p - q) = l(D) - 2 \qquad \text{với mọi } p, q \in C , \text{ kể cả khi } p = q . $$ {#eq:cdiv-embedding}
Khi đó $|D|$ không có điểm cơ sở, và $\varphi_D$ là một đẳng cấu từ $C$ lên một đường cong xạ ảnh trơn trong $\mathbb{P}^r$ với $r = l(D) - 1$. Các thiết diện siêu phẳng của đường cong này có bậc $\deg D$.
:::

Chứng minh là @exr:cdiv-embedding. Điều kiện với $p \ne q$ tách các điểm, còn điều kiện với $p = q$ tách các phương. Trên đường bậc ba, ước $2O$ không thỏa mãn điều kiện: nếu $p = (a, b)$ và $q = (a, -b)$ thì $2O - p - q \sim 0$, và $l(2O - p - q) = 1 = l(2O) - 1$. Với $3O$ điều kiện là $l(E) = 1$ với mọi ước $E$ bậc $1$. Mục 8.7 cho ngay điều này.

::: check chk:cdiv-spaces
1. Trên $\mathbb{P}^1$ hãy tìm một cơ sở của $L(2[0] - [1] + [\infty])$.
2. Trên $y^2 = x^3 - x$ hãy tìm $L(3O - (0, 0))$ và một cơ sở của $L(4O - 2 \, (0, 0))$.
3. Những điểm nào là điểm cơ sở của $|O|$ và của $|3O|$ trên đường bậc ba này?
:::
