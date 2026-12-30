---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/solutions.md
source_hash: "4087e4ae"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hsp-opening

1. Có, với cả hai. Các tích giao hoán theo từng tọa độ. Nếu $h$ là toàn ánh, thì $h(a)h(b) = h(ab) = h(ba) = h(b)h(a)$.
2. Không, vì $(1, 0)(0, 1) = (0, 0)$. Vành $\mathbb{Z} \times \mathbb{Z}$ là một tích của hai miền nguyên, nên phép dựng làm mất tính chất này là phép lấy tích.
:::

::: answer chk:hsp-operators

1. Có, vì phép rút gọn môđulô $2$ là toàn ánh. Không: một ảnh của $\mathbb{Z}$ được sinh bởi một phần tử. Nếu $(a, b)$ sinh ra $\mathbb{Z} \times \mathbb{Z}$, thì $n(a, b) = (1, 0)$ buộc $a = \pm 1$ và $b = 0$, và khi đó $(0, 1)$ không phải là một bội của $(a, b)$.
2. Lớp đó đóng với cả hai. $\mathsf{S}\,\mathsf{SP} = \mathsf{SP}$ vì $\mathsf{SS} = \mathsf{S}$, và $\mathsf{P}\,\mathsf{SP} \leq \mathsf{SPP} = \mathsf{SP}$.
:::

::: answer chk:hsp-terms

1. Các ánh xạ $(a, b) \mapsto ma + nb$ với $m, n \in \mathbb{Z}$. Bằng quy nạp theo hạng thức, mỗi hạng thức cho một ánh xạ như vậy, và $ma + nb$ là giá trị của một hạng thức. Phép chiếu lên $a$ là $x_1^A$, với $m = 1$ và $n = 0$.
2. Các tổng của các số $2$ và các số $3$, có ít nhất một số hạng. Đó là mọi $n \geq 2$.
:::

::: answer chk:hsp-identities

1. Có, vì $1 + 1 = 0$ trong $\mathbb{Z}/2$. Không, vì $1 + 1 = 2 \ne 0$ trong $\mathbb{Z}/4$.
2. Có với $\mathbf{2}$: trong một xích, cả hai vế đều bằng phần tử nhỏ hơn trong hai phần tử: $x$ và phần tử lớn hơn trong $y$, $z$. Không với $N_5$: $b \wedge (a \vee c) = b \wedge 1 = b$, nhưng $(b \wedge a) \vee (b \wedge c) = a \vee 0 = a$.
:::

::: answer chk:hsp-free-algebras

1. Hai. Các phép toán hạng thức một ngôi của $\mathbb{Z}/2$ là $a \mapsto 0$ và $a \mapsto a$, nên $F_{\mathcal{K}}(X) = \{\bar{1}, \bar{x}\}$ theo @prop:hsp-free-identities.
2. Bốn phần tử $\bar{x}$, $\bar{y}$, $\overline{x \wedge y}$ và $\overline{x \vee y}$. Bốn hạng thức này có các phép toán khác nhau trên $\mathbf{2}$, và mỗi hạng thức dàn hai biến có phép toán của một trong bốn hạng thức đó.
:::

::: answer chk:hsp-birkhoff

1. Các đồng nhất thức của @def:rng-ring và $xy \approx yx$.
2. Không. Lớp đó đóng với $\mathsf{H}$ và $\mathsf{S}$, nhưng $(\mathbb{Z}/2)^{\mathbb{N}}$ thuộc $\mathsf{P}$ của lớp đó và là vô hạn.
:::

::: answer chk:hsp-equational-logic

1. Một lần áp dụng quy tắc 5, với $\sigma(x) = xx$ và $\sigma(y) = y$.
2. Quan hệ $\Delta$ trên $T(X)$ là một tương đẳng bất biến hoàn toàn, nên $\theta^{\vdash}_\varnothing(X) = \Delta$ theo @lem:hsp-derivable. Lớp $\operatorname{Mod} \varnothing$ gồm mọi đại số. Vậy theo @thm:hsp-completeness, $s \approx t$ đúng trong mọi đại số chỉ khi $s = t$.
:::

::: answer chk:hsp-locally-finite

1. Cận trên là $3^{3^2} = 3^9 = 19683$. Các phép toán hạng thức hai ngôi là các ánh xạ $(a, b) \mapsto ma + nb$ với $m, n \in \mathbb{Z}/3$, nên số phần tử là $9$.
2. Không. Nhóm $\mathbb{Z}$ được sinh bởi $1$ và là vô hạn.
:::

::: answer chk:hsp-next

1. Có, với cả hai. Nếu $x^n = 1$ trong một tích, thì $x_i^n = 1$ trong mỗi nhân tử, nên mỗi $x_i = 1$.
2. Tập $\Sigma_{\mathrm{Grp}} \cup \{xx \approx 1\}$. Theo @ex:hsp-exponent-two, các mô hình của nó lập thành $\mathsf{V}(\mathbb{Z}/2)$, và theo @thm:hsp-birkhoff, đa tạp này là $\operatorname{Mod} \operatorname{Id} \mathbb{Z}/2$.
:::

## Bài tập

::: solution exr:hsp-abelian
Lấy $\Sigma = \Sigma_{\mathrm{Grp}} \cup \{xy \approx yx\}$. Khi đó $\operatorname{Mod} \Sigma$ là lớp các nhóm abel, và nó là một đa tạp theo @lem:hsp-identities-preserved. Một ảnh của một nhóm cyclic được sinh bởi ảnh của một phần tử sinh. Một nhóm con của một nhóm cyclic là nhóm cyclic (@thm:cos-cyclic-subgroups). Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/2$ là một tích của các nhóm cyclic. Nó có bốn phần tử, và mỗi phần tử có cấp nhiều nhất là $2$, nên nó không phải là nhóm cyclic.
:::

::: solution exr:hsp-fields
Với $\mathsf{H}$, ánh xạ từ $\mathbb{Q}$ lên vành một phần tử là một đồng cấu, và vành đó có $0 = 1$. Với $\mathsf{S}$, $\mathbb{Z}$ là một vành con của $\mathbb{Q}$, và $2$ không có nghịch đảo trong đó. Với $\mathsf{P}$, $(1, 0)(0, 1) = (0, 0)$ trong $\mathbb{Z}/2 \times \mathbb{Z}/3$. Theo @thm:rcrt-crt, $n \mapsto (n \bmod 2, n \bmod 3)$ cảm sinh một đẳng cấu $\mathbb{Z}/6 \to \mathbb{Z}/2 \times \mathbb{Z}/3$. Trong $\mathbb{Z}/6$, ta có $2 \cdot 3 = 0$.
:::

::: solution exr:hsp-torsion-free
Cho $H$ là một nhóm con của một nhóm không xoắn $G$. Nếu $x \in H$ và $x^n = 1$, thì $x = 1$ trong $G$, nên cũng trong $H$. Cho $x$ thuộc một tích các nhóm không xoắn với $x^n = 1$. Khi đó $x_i^n = 1$ trong mỗi nhân tử, nên mỗi $x_i = 1$ và $x = 1$. Tích rỗng là nhóm một phần tử, và nhóm này không xoắn. Nhóm $(\mathbb{Z}, +, -, 0)$ không xoắn, nhưng ảnh $\mathbb{Z}/2$ của nó có $1 + 1 = 0$ với $1 \ne 0$.
:::

::: solution exr:hsp-trivial
Cho $\mathcal{V}$ là một đa tạp. Tích của họ rỗng có một phần tử, và nó thuộc $\mathsf{P}(\mathcal{V}) \subseteq \mathcal{V}$.

Một đại số $A$ thỏa mãn $x \approx y$ khi và chỉ khi $h(x) = h(y)$ với mọi đồng cấu $h \colon T(X_\omega) \to A$. Theo @lem:hsp-term-universal, $h(x)$ và $h(y)$ có thể là hai phần tử bất kỳ của $A$. Vậy $A \models x \approx y$ khi và chỉ khi $|A| = 1$. Do đó các đại số một phần tử lập thành $\operatorname{Mod}\{x \approx y\}$, là một đa tạp theo @lem:hsp-identities-preserved.

Lớp $\mathsf{P}(\varnothing)$ gồm các bản sao của tích rỗng, tức là các đại số một phần tử. Mỗi đại số con và mỗi ảnh của một đại số một phần tử đều có một phần tử. Vậy $\mathsf{V}(\varnothing) = \operatorname{Mod}\{x \approx y\}$. Mỗi đa tạp $\mathcal{V}$ chứa $\varnothing$, nên nó chứa $\mathsf{V}(\varnothing)$ theo @thm:hsp-tarski.
:::

::: solution exr:hsp-hs-not-sh
Vành $\mathbb{Z}$ là một vành con của $\mathbb{Q}$, và phép rút gọn môđulô $2$ là một toàn ánh từ nó lên $\mathbb{Z}/2$. Vậy $\mathbb{Z}/2 \in \mathsf{HS}(\mathcal{K})$.

Cho $h$ là một đồng cấu từ $\mathbb{Q}$ lên một vành $C$. Hạt nhân của nó là một iđêan của trường $\mathbb{Q}$, nên nó là $\{0\}$ hoặc $\mathbb{Q}$. Do đó $C$ là một bản sao của $\mathbb{Q}$, hoặc có một phần tử. Một vành con của một vành một phần tử có một phần tử. Một vành con của một bản sao của $\mathbb{Q}$ chứa phần tử $1$ của bản sao đó, và ở đó $1 + 1 \ne 0$. Trong $\mathbb{Z}/2$, ta có $1 + 1 = 0$, và một phép nhúng giữ $0$, $1$ và $+$. Vậy $\mathbb{Z}/2$ không nhúng được vào ảnh nào của $\mathbb{Q}$, và $\mathbb{Z}/2 \notin \mathsf{SH}(\mathcal{K})$.
:::

::: solution exr:hsp-sp-not-ps
Một vành con của $\mathbb{Z}/2$ chứa $0$ và $1$, nên nó là $\mathbb{Z}/2$. Vậy $\mathsf{PS}(\mathcal{K}) = \mathsf{P}(\mathcal{K})$, và các thành viên của nó là các bản sao của các lũy thừa $(\mathbb{Z}/2)^I$.

Tập $B$ chứa các dãy hằng $0$ và $1$. Nếu $a$ là hằng kể từ vị trí $m$ trở đi và $b$ là hằng kể từ vị trí $n$ trở đi, thì $a + b$, $ab$ và $-a$ là hằng kể từ vị trí $\max(m, n)$ trở đi. Vậy $B$ là một vành con của $(\mathbb{Z}/2)^{\mathbb{N}}$, và $B \in \mathsf{SP}(\mathcal{K})$.

Với mỗi $n$, có nhiều nhất $2^{n + 1}$ dãy là hằng kể từ vị trí $n$ trở đi, vì các giá trị tại các vị trí $0, \dots, n$ xác định chúng. Vậy $B$ là một hợp đếm được của các tập hữu hạn, nên nó đếm được. Nó là vô hạn, vì dãy có $1$ tại các vị trí $0, \dots, n - 1$ và $0$ sau các vị trí đó thuộc $B$ với mỗi $n$. Một lũy thừa $(\mathbb{Z}/2)^I$ với $I$ hữu hạn là hữu hạn. Nếu $I$ vô hạn, thì nó có một tập con vô hạn đếm được $J$. Phép mở rộng bằng $0$ nhúng $(\mathbb{Z}/2)^J$ vào $(\mathbb{Z}/2)^I$, và $(\mathbb{Z}/2)^J$ là không đếm được theo định lý Cantor. Vậy $B$ không đẳng cấu với lũy thừa nào của $\mathbb{Z}/2$, và $B \notin \mathsf{PS}(\mathcal{K})$.
:::

::: solution exr:hsp-semilattice
Cho $\mathrm{SL}$ là đa tạp các nửa dàn. Cho $P_n$ là tập các tập con khác rỗng của $X_n$ với phép toán $\cup$. Phép hợp có tính kết hợp, giao hoán và lũy đẳng, nên $P_n \in \mathrm{SL}$. Theo @thm:hsp-free-universal (2), có một đồng cấu $g \colon F_{\mathrm{SL}}(X_n) \to P_n$ có $g(\bar{x}_i) = \{x_i\}$. Bằng quy nạp theo hạng thức, $g(\bar{t})$ là tập $\operatorname{var}(t)$ các biến trong $t$. Vậy $g$ là toàn ánh.

Cho $\operatorname{var}(t) = \{x_{i_1}, \dots, x_{i_k}\}$ với $i_1 < \dots < i_k$, và đặt $p_t = x_{i_1}(x_{i_2}(\cdots x_{i_k}))$. Bằng quy nạp theo $t$, $\mathrm{SL} \models t \approx p_t$. Với $t = t_1 t_2$, tính kết hợp và tính giao hoán sắp xếp các biến của $p_{t_1} p_{t_2}$, và $xx \approx x$ bỏ các biến lặp lại. Bây giờ cho $g(\bar{s}) = g(\bar{t})$. Khi đó $p_s = p_t$, nên $\bar{s} = \bar{t}$ theo @prop:hsp-free-identities. Vậy $g$ là một đẳng cấu, và $F_{\mathrm{SL}}(X_n)$ có $2^n - 1$ phần tử.
:::

::: solution exr:hsp-boolean
Các luật của @def:bool-algebra, trừ $0 \ne 1$, là các đồng nhất thức. Với quy ước của @sec:stn-recall, đại số một phần tử cũng được tính, nên $\mathrm{BA}$ là lớp các mô hình của các đồng nhất thức này. Vậy $\mathrm{BA}$ là một đa tạp, và $\mathsf{V}(\mathbf{2}) \subseteq \mathrm{BA}$.

Ngược lại, cho $B \in \mathrm{BA}$. Theo @thm:alc-birkhoff-subdirect, $B$ đẳng cấu với một tích trực tiếp con của các đại số thương bất khả quy trực tiếp con của $B$. Mỗi đại số thương nằm trong đa tạp $\mathrm{BA}$, nên nó là một bản sao của $\mathbf{2}$ theo @ex:alc-si-boolean. Vậy $B \in \mathsf{SP}(\mathbf{2})$, và $\mathrm{BA} = \mathsf{V}(\mathbf{2})$.

Theo @prop:hsp-locally-finite (1) và nhận xét sau @def:hsp-free-algebra, $F_{\mathrm{BA}}(X_n) = F_{\mathbf{2}}(X_n)$ đẳng cấu với đại số các phép toán hạng thức $n$-ngôi của $\mathbf{2}$. Theo @thm:bool-functional-completeness, mỗi ánh xạ $\{0, 1\}^n \to \{0, 1\}$ là hàm của một công thức theo $\neg$, $\wedge$ và $\vee$. Đọc ${}'$ thay cho $\neg$, thì công thức trở thành một hạng thức có phép toán hạng thức này. Vậy $|F_{\mathrm{BA}}(X_n)| = 2^{2^n}$, là số phần tử mà @prop:stn-free cho.
:::

::: solution exr:hsp-left-axioms
Cho $G \in \operatorname{Mod} \Sigma$ và $x \in G$, và viết $w = (x^{-1})^{-1}$. Khi đó
$$ xx^{-1} = 1(xx^{-1}) = (wx^{-1})(xx^{-1}) = w((x^{-1}x)x^{-1}) = w(1x^{-1}) = wx^{-1} = 1 . $$
Các bước dùng $1y = y$, rồi $wx^{-1} = 1$, tính kết hợp hai lần, $x^{-1}x = 1$, $1y = y$ và $wx^{-1} = 1$. Tiếp theo, $x1 = x(x^{-1}x) = (xx^{-1})x = 1x = x$. Vậy $\operatorname{Mod} \Sigma \models xx^{-1} \approx 1$ và $\operatorname{Mod} \Sigma \models x1 \approx x$, và @thm:hsp-completeness cho hai phép suy dẫn. Vậy mỗi mô hình của $\Sigma$ là một nhóm. Mỗi nhóm thỏa mãn $\Sigma$, nên $\operatorname{Mod} \Sigma$ là lớp các nhóm.
:::

::: solution exr:hsp-compute
Hàm `Free` trong `examples/A14/free/free.go` lưu một ánh xạ $A^n \to A$ dưới dạng danh sách các giá trị của nó. Hàm bắt đầu từ các phép chiếu. Sau đó nó áp dụng mỗi phép toán cho mọi bộ các ánh xạ đã tìm được, cho đến khi không có ánh xạ mới nào xuất hiện.

```go file=examples/A14/free/free.go region=free
// Free returns the subalgebra of A^(A^n) generated by the projections, for n >= 1. An element is a map
// A^n -> A, stored as its values at the points of A^n in the order of algebra.Op. Each round applies each
// operation to all tuples of the elements found so far, until a round adds nothing.
func Free(a *algebra.Algebra, n int) [][]int {
    pts := 1
    for range n {
        pts *= a.N
    }
    var elems [][]int
    seen := map[string]bool{}
    add := func(f []int) {
        if k := key(f); !seen[k] {
            seen[k] = true
            elems = append(elems, f)
        }
    }
    for i := range n {
        f := make([]int, pts)
        for p := range pts {
            f[p] = coord(p, i, n, a.N)
        }
        add(f)
    }
    for grown := true; grown; {
        size := len(elems)
        for _, o := range a.Ops {
            idx := make([]int, o.Arity)
            args := make([]int, o.Arity)
            for {
                f := make([]int, pts)
                for p := range pts {
                    for j, e := range idx {
                        args[j] = elems[e][p]
                    }
                    f[p] = value(a.N, o, args)
                }
                add(f)
                if !next(idx, size) {
                    break
                }
            }
        }
        grown = len(elems) > size
    }
    return elems
}
```

Với $n = 1, 2, 3$, số phần tử là $1, 4, 18$ với dàn $\mathbf{2}$, $1, 3, 7$ với nửa dàn, và $3, 9, 27$ với $\mathbb{Z}/3$. Hàng thứ nhất khớp với @ex:hsp-free-distributive, và hàng thứ hai khớp với số $2^n - 1$ của @exr:hsp-semilattice. Với hàng thứ hai, biến mỗi $U \subseteq X_n$ khác rỗng thành bộ có $0$ ở vị trí $i$ khi $x_i \in U$ và $1$ ở các vị trí khác. Phép này nhúng nửa dàn $P_n$ của lời giải đó vào $(\{0, 1\}, \wedge)^n$, nên $F_{\mathrm{SL}}(X_n) \in \mathsf{SP}((\{0, 1\}, \wedge))$. Theo @lem:hsp-identities-preserved và @prop:hsp-free-identities, $\theta_{\mathrm{SL}}(X_n) = \theta_{(\{0, 1\}, \wedge)}(X_n)$, nên hai đại số tự do có cùng số phần tử. Với $\mathbb{Z}/3$, các phần tử là các ánh xạ $a \mapsto e_1 a_1 + \dots + e_n a_n$, nên có $3^n$ phần tử. Các phép thử trong `free_test.go` cũng kiểm tra số $166$ với dàn $\mathbf{2}$ và $n = 4$, và các số $4, 16, 256$ với đại số Boole $\mathbf{2}$.
:::

::: solution exr:hsp-integers
Nhóm $\mathbb{Z}$ là abel, và các nhóm abel lập thành một đa tạp, nên $\mathsf{V}(\mathbb{Z})$ gồm các nhóm abel. Cho $A$ là một nhóm abel. Cho $D$ là tập các ánh xạ $\varphi \colon A \to \mathbb{Z}$ sao cho chỉ có hữu hạn $a$ có $\varphi(a) \ne 0$. Nó là một nhóm con của $\mathbb{Z}^A$, nên $D \in \mathsf{SP}(\mathbb{Z})$. Ánh xạ $\varphi \mapsto \sum_{a \in A} \varphi(a) a$ là một đồng cấu $D \to A$, vì $A$ là abel. Nó là toàn ánh, vì ánh xạ có giá trị $1$ tại $a$ và $0$ ở mọi chỗ khác được biến thành $a$. Vậy $A \in \mathsf{HSP}(\mathbb{Z})$.
:::

::: solution exr:hsp-z6
Các nhóm $\mathbb{Z}/2$ và $\mathbb{Z}/3$ đẳng cấu với các nhóm con $\{0, 3\}$ và $\{0, 2, 4\}$ của $\mathbb{Z}/6$. Vậy chúng nằm trong $\mathsf{V}(\mathbb{Z}/6)$, và $\mathsf{V}(\{\mathbb{Z}/2, \mathbb{Z}/3\}) \subseteq \mathsf{V}(\mathbb{Z}/6)$ theo @thm:hsp-tarski. Ngược lại, $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ theo @exr:alc-z6, nên $\mathbb{Z}/6 \in \mathsf{P}(\{\mathbb{Z}/2, \mathbb{Z}/3\})$.

Ánh xạ $\mathbb{Z}/4 \to \mathbb{Z}/2$, $n \mapsto n \bmod 2$, là toàn ánh. Vậy $\mathbb{Z}/2 \times \mathbb{Z}/2 \in \mathsf{PH}(\mathbb{Z}/4) \subseteq \mathsf{V}(\mathbb{Z}/4)$, và $\mathsf{V}(\mathbb{Z}/2 \times \mathbb{Z}/2) \subseteq \mathsf{V}(\mathbb{Z}/4)$. Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/2$ thỏa mãn $xx \approx 1$, nên đa tạp của nó cũng vậy, theo @lem:hsp-identities-preserved. Nhóm $\mathbb{Z}/4$ thì không, vì $1 + 1 = 2$. Vậy hai đa tạp đó khác nhau.
:::

::: solution exr:hsp-periodic
Nếu $x^n = 1$, thì $h(x)^n = 1$ với mỗi đồng cấu $h$. Vậy các ảnh và các nhóm con của các nhóm xoắn là nhóm xoắn. Tích $\prod_{n \geq 1} \mathbb{Z}/n$ không phải là nhóm xoắn. Xét phần tử $a$ của tích có $a_n = 1$ với mọi $n$. Khi đó $ka \ne 0$ với mỗi $k \geq 1$, vì $k \cdot 1 \ne 0$ trong $\mathbb{Z}/(k + 1)$.

Cho $\mathrm{Grp}_{\mathrm{fin}}$ là lớp các nhóm hữu hạn, và cho $\mathrm{Grp} \not\models s \approx t$ với $s, t \in T(X_n)$. Ta tìm một nhóm hữu hạn trong đó $s \approx t$ không đúng. Khi đó $\operatorname{Id} \mathrm{Grp}_{\mathrm{fin}} = \operatorname{Id} \mathrm{Grp}$, và @thm:hsp-birkhoff cho $\mathsf{V}(\mathrm{Grp}_{\mathrm{fin}}) = \operatorname{Mod} \operatorname{Id} \mathrm{Grp} = \mathrm{Grp}$. Các nhóm xoắn nằm giữa $\mathrm{Grp}_{\mathrm{fin}}$ và $\mathrm{Grp}$, nên chúng cũng sinh ra $\mathrm{Grp}$.

Theo @prop:hsp-free-identities và @ex:hsp-free-groups, $s$ và $t$ có các ảnh khác nhau trong nhóm tự do trên $X_n$. Vậy từ rút gọn $w = y_1^{\epsilon_1} \cdots y_m^{\epsilon_m}$ của $st^{-1}$ trong nhóm đó có $m \geq 1$, với $y_j \in X_n$ và $\epsilon_j = \pm 1$. Cho các hoán vị tác động từ bên trái lên $\{0, \dots, m\}$. Với mỗi $x \in X_n$, định nghĩa một ánh xạ bộ phận $p_x$. Với mỗi $j$ có $y_j = x$, đặt $p_x(j) = j - 1$ nếu $\epsilon_j = 1$, và $p_x(j - 1) = j$ nếu $\epsilon_j = -1$.

Mỗi $p_x$ là một ánh xạ bộ phận được định nghĩa tốt và đơn ánh. Hai quy tắc cho $x$ tại các vị trí $j < k$ chỉ có thể xung đột khi $k = j + 1$. Với $\epsilon_j = 1$ và $\epsilon_{j + 1} = -1$, cả hai quy tắc đều định nghĩa $p_x(j)$. Với $\epsilon_j = -1$ và $\epsilon_{j + 1} = 1$, cả hai quy tắc đều cho giá trị $j$. Hai trường hợp này đặt $xx^{-1}$ hoặc $x^{-1}x$ vào $w$, trong khi từ này đã rút gọn.

Miền xác định và ảnh của $p_x$ là hữu hạn và có cùng số phần tử, nên các phần bù của chúng trong $\{0, \dots, m\}$ cũng vậy. Một song ánh giữa hai phần bù mở rộng $p_x$ thành một hoán vị $q_x$ của $\{0, \dots, m\}$. Bằng quy nạp từ bên phải, $y_j^{\epsilon_j} \cdots y_m^{\epsilon_m}$ biến $m$ thành $j - 1$ khi $x \mapsto q_x$. Vậy $w$ biến $m$ thành $0$. Theo @thm:pres-universal, nhóm tự do có một đồng cấu vào nhóm $\mathrm{Sym}(m + 1)$ các hoán vị của $\{0, \dots, m\}$ với $x \mapsto q_x$, và đồng cấu đó biến $w$ thành một hoán vị khác ánh xạ đồng nhất. Hợp nó với các ánh xạ $T(X_n) \to F_{\mathrm{Grp}}(X_n) \to$ nhóm tự do. Kết quả là một đồng cấu $h \colon T(X_n) \to \mathrm{Sym}(m + 1)$ có $h(s)h(t)^{-1} \ne 1$. Vậy $\mathrm{Sym}(m + 1) \not\models s \approx t$.
:::

::: solution exr:hsp-group-varieties
Cho $\theta_0 = \operatorname{Id} \mathrm{Grp}$ và $F = T(X_\omega)/\theta_0 = F_{\mathrm{Grp}}(X_\omega)$, với ánh xạ tự nhiên $\nu$. Theo @ex:hsp-free-groups, $F$ là nhóm tự do trên $X_\omega$. Theo @prop:hsp-theories (3), các đa tạp nằm trong $\mathrm{Grp}$ tương ứng với các tương đẳng bất biến hoàn toàn $\psi \supseteq \theta_0$ của $T(X_\omega)$, và quan hệ bao hàm bị đảo ngược.

Theo @prop:alc-correspondence, $\psi \mapsto \psi/\theta_0$ là một song ánh lên $\operatorname{Con} F$ giữ quan hệ bao hàm. Song ánh này giữ tính bất biến hoàn toàn theo cả hai chiều. Mỗi tự đồng cấu $\sigma$ của $T(X_\omega)$ cho một tự đồng cấu $\sigma'$ của $F$ với $\sigma' \circ \nu = \nu \circ \sigma$, theo @lem:alc-factor-through, vì $\theta_0$ là bất biến hoàn toàn. Mỗi tự đồng cấu $\varphi$ của $F$ là một $\sigma'$ như vậy. Ngôn ngữ là hữu hạn, nên $T(X_\omega)$ đếm được. Cho $\sigma(x)$ là hạng thức đầu tiên trong một danh sách cố định có $\nu(\sigma(x)) = \varphi(\bar{x})$. Khi đó $\varphi \circ \nu$ và $\nu \circ \sigma$ trùng nhau trên $X_\omega$, nên chúng bằng nhau. Từ $\varphi \circ \nu = \nu \circ \sigma$, tương đẳng $\psi$ đóng với $\sigma$ khi và chỉ khi $\psi/\theta_0$ đóng với $\varphi$.

Theo @exr:alc-group-class, $\theta \mapsto 1/\theta$ là một song ánh từ $\operatorname{Con} F$ lên các nhóm con chuẩn tắc, giữ quan hệ bao hàm. Nếu $\theta$ là bất biến hoàn toàn, thì $N = 1/\theta$ cũng vậy, vì mỗi $\varphi$ giữ cố định $1$. Nếu $N$ là bất biến hoàn toàn, thì $a^{-1}b \in N$ cho $\varphi(a)^{-1}\varphi(b) = \varphi(a^{-1}b) \in N$. Mỗi phép liên hợp là một tự đồng cấu, nên mỗi nhóm con bất biến hoàn toàn là chuẩn tắc. Hợp của ba song ánh chứng minh khẳng định.
:::

::: solution exr:hsp-jacobson
Cho $R$ là một vành có $x^3 = x$ với mọi $x$. Ta chứng tỏ mỗi $x$ nằm trong tâm.

Trước hết, $8x = 8x^3 = (2x)^3 = 2x$, nên $6x = 0$. Tiếp theo, $x^4 = x^3 x = x^2$, nên $e = x^2$ là lũy đẳng.

Mỗi phần tử lũy đẳng $e$ đều nằm trong tâm. Với $y \in R$, cho $u = ey - eye$. Khi đó
$$ u^2 = eyey - eyeye - eyey + eyeye = 0 , $$
nên $u = u^3 = 0$ và $ey = eye$. Tương tự, $v = ye - eye$ có $v^2 = yeye - yeye - eyeye + eyeye = 0$, nên $ye = eye$. Do đó $ey = ye$.

Bây giờ $(x + x^2)^2 = x^2 + 2x^3 + x^4 = 2x + 2x^2$. Vậy
$$ x + x^2 = (x + x^2)^3 = (2x + 2x^2)(x + x^2) = 2x^2 + 4x^3 + 2x^4 = 4x + 4x^2 . $$
Vậy $3x = -3x^2 = 3x^2$, vì $6x^2 = 0$. Bình phương $x^2$ nằm trong tâm, nên $3x$ nằm trong tâm. Tiếp theo, $2x = (x + 1)^2 - x^2 - 1$, và các bình phương $(x + 1)^2$ và $x^2$ nằm trong tâm, nên $2x$ nằm trong tâm. Do đó $x = 3x - 2x$ nằm trong tâm, và $xy = yx$.

Mỗi bước là một đẳng thức đúng trong mọi mô hình của $\Sigma$. Vậy $\operatorname{Mod} \Sigma \models xy \approx yx$, và @thm:hsp-completeness cho $\Sigma \vdash xy \approx yx$. Burris và Sankappanavar có nhắc đến định lý của Jacobson: trong các vành, $x^n \approx x$ với $n \geq 2$ cho $xy \approx yx$. Họ gọi các trường hợp $n = 2$ và $n = 3$ là một bài tập phổ biến [@burrissankappanavar1981, Chapter II, Section 14, p. 96].
:::

::: solution exr:hsp-lean
Giá trị thứ nhất rút gọn thành $3 + 4 = 7$ bằng tính toán, nên `rfl` chứng minh nó. Với mục tiêu thứ hai, `show` khai triển cả hai giá trị thành các tổng, và `add_comm` đóng mục tiêu.

```lean
import Mathlib.ModelTheory.Semantics

open FirstOrder FirstOrder.Language

/-- The function symbols of a language with one binary symbol. -/
inductive MagmaFunc : ℕ → Type
  | mul : MagmaFunc 2

/-- The language of magmas: one binary function symbol and no relation symbols. -/
def magma : Language := ⟨MagmaFunc, fun _ => Empty⟩

/-- The integers with addition as a structure of `magma`. -/
instance : magma.Structure ℤ where
  funMap := fun {_} f v => match f with
    | .mul => v 0 + v 1
  RelMap := fun r => Empty.elim r

/-- The terms `x * y` and `y * x` in the variables `0` and `1`. -/
def xy : magma.Term (Fin 2) := Term.func MagmaFunc.mul ![Term.var 0, Term.var 1]
def yx : magma.Term (Fin 2) := Term.func MagmaFunc.mul ![Term.var 1, Term.var 0]

example : xy.realize ![3, 4] = (7 : ℤ) := rfl

example : ∀ v : Fin 2 → ℤ, xy.realize v = yx.realize v := by
  intro v
  show v 0 + v 1 = v 1 + v 0
  exact add_comm _ _
```

Sách này đã kiểm tra lời giải với Lean 4.36.0 và Mathlib tại commit fc4f59e577f.
:::
