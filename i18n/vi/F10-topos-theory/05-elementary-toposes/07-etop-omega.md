---
title: "Đại số của chân lý"
source: content/F10-topos-theory/05-elementary-toposes/07-etop-omega.md
source_hash: "1f7944a6"
translator: agent
reviewed_by: ""
---

Với các tiền bó, Chương 1 đã thấy rằng mỗi $\operatorname{Sub}(P)$ là một đại số Heyting (@prop:pshf-complete-heyting). Mục này chứng minh điều đó trong mỗi topos, với các ánh xạ trên $\Omega$ tính các phép toán, và cho năm phép thử cho trường hợp Boole.

## Các phép toán trên $\Omega$

Cho $\mathcal{E}$ là một topos. Định nghĩa năm ánh xạ bằng các vật con của chúng:

1. $\bot \colon 1 \to \Omega$ phân loại vật con $0 \rightarrowtail 1$, đây là một đơn cấu theo @prop:etop-exactness.
2. $\wedge \colon \Omega \times \Omega \to \Omega$ phân loại $(\top, \top) \colon 1 \rightarrowtail \Omega \times \Omega$.
3. $\vee \colon \Omega \times \Omega \to \Omega$ phân loại ảnh của ánh xạ $[(1_\Omega, \top \, !_\Omega), (\top \, !_\Omega, 1_\Omega)] \colon \Omega + \Omega \to \Omega \times \Omega$.
4. $\Rightarrow \colon \Omega \times \Omega \to \Omega$ phân loại bộ cân bằng $\leq_\Omega \, \rightarrowtail \Omega \times \Omega$ của $\wedge$ và phép chiếu $\pi_1$.
5. $\neg \colon \Omega \to \Omega$ là $\Rightarrow (1_\Omega, \bot \, !_\Omega)$.

Trong các tập hợp, đây là các bảng chân trị của “sai”, “và”, “hoặc”, “kéo theo” và “không”. Trong các tập hợp, $\leq_\Omega$ chứa các cặp $(a, b)$ có $a \wedge b = a$, tức là các cặp khác $(\top, \bot)$.

Trên mỗi $\operatorname{Sub}(X)$ ta có thứ tự, phần tử nhỏ nhất $0$, phần tử lớn nhất $X$, và giao $A \wedge B$, chính là tích thớ. Cho *hợp* $A \vee B$ là ảnh của $[a, b] \colon A + B \to X$, với các đơn cấu $a$ và $b$. Nó là cận trên nhỏ nhất. Thật vậy, $A$ và $B$ nằm trong nó qua hai phép nhúng. Nếu $A, B \leq C$, thì $[a, b]$ phân tích qua $C$, và ảnh của nó cũng vậy, theo @thm:etop-image. Cho *phép kéo theo* là $A \Rightarrow B = (\chi_A, \chi_B)^{-1}(\leq_\Omega)$, và $\neg A = A \Rightarrow 0$.

::: proposition prop:etop-internal-heyting (Ω là một đại số Heyting) {lean="none: Mathlib có các đại số Heyting dưới tên HeytingAlgebra nhưng không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos và $X$ là một vật.

1. Với $A, B \in \operatorname{Sub}(X)$:
$$ \chi_0 = \bot \, !_X , \quad \chi_{A \wedge B} = \wedge (\chi_A, \chi_B) , \quad \chi_{A \vee B} = \vee (\chi_A, \chi_B) , \quad \chi_{A \Rightarrow B} = \Rightarrow (\chi_A, \chi_B) . $$
2. $\operatorname{Sub}(X)$ là một đại số Heyting (@def:pshf-heyting-algebra), và $\neg A$ là phủ định của $A$ trong đại số ấy.
3. Với mỗi ánh xạ $f \colon Y \to X$, ảnh ngược $f^{-1}$ bảo toàn $0$, $1$, $\wedge$, $\vee$ và $\Rightarrow$.
4. Mỗi đẳng thức đúng trong mọi đại số Heyting đều đúng trong $\Omega$, như một đẳng thức giữa các ánh xạ $\Omega^n \to \Omega$.
:::

::: proof
*1.* Kéo lùi của $0 \rightarrowtail 1$ theo $!_X$ là $X \times 0$, và đây là vật đầu (@prop:etop-exactness). Vậy $\bot \, !_X$ phân loại $0$. Một ánh xạ $x \colon T \to X$ phân tích qua $(\chi_A, \chi_B)^{-1}(\top, \top)$ khi và chỉ khi $\chi_A x = \top \, !_T$ và $\chi_B x = \top \, !_T$, tức là khi và chỉ khi $x$ phân tích qua $A$ và qua $B$. Vậy vật con này là $A \wedge B$. Đẳng thức cho $\Rightarrow$ là định nghĩa.

Với $\vee$, viết $j = [(1, \top !), (\top !, 1)]$. Theo phần 3 của @lem:etop-epi-stable, $(\chi_A, \chi_B)^{-1}(\operatorname{im} j)$ là ảnh của kéo lùi của $j$ theo $(\chi_A, \chi_B)$. Theo tính ổn định của các tổng (@prop:etop-exactness), kéo lùi này là tổng của các kéo lùi của hai mảnh của $j$. Một ánh xạ $x$ phân tích qua kéo lùi của $(1, \top !)$ khi và chỉ khi $(\chi_A x, \chi_B x) = (w, \top !)$ với một $w$ nào đó, và khi đó $w = \chi_A x$. Vậy kéo lùi này là $B$, và kéo lùi kia là $A$. Do đó kéo lùi của $j$ là $[b, a] \colon B + A \to X$, và ảnh của nó là $A \vee B$.

*2.* Còn phải chứng minh rằng $C \leq (A \Rightarrow B)$ khi và chỉ khi $C \wedge A \leq B$. Cho $c \colon C \rightarrowtail X$. Khi đó $C \leq (A \Rightarrow B)$ khi và chỉ khi $(\chi_A c, \chi_B c)$ phân tích qua bộ cân bằng $\leq_\Omega$, tức là khi và chỉ khi $\wedge (\chi_A c, \chi_B c) = \chi_A c$. Theo tính tự nhiên và phần 1, điều này nói rằng $\chi_{c^{-1}A \wedge c^{-1}B} = \chi_{c^{-1} A}$, tức là $c^{-1}(A) \leq c^{-1}(B)$ trong $\operatorname{Sub}(C)$. Theo (I1) của @sec:etop-images, điều này đúng khi và chỉ khi $\exists_c(c^{-1}(A)) \leq B$. Vì $c$ là một đơn cấu, $\exists_c(c^{-1}(A)) = C \wedge A$.

*3.* Theo phần 1, mỗi phép toán là phép hợp với một ánh xạ cố định. Chẳng hạn $\chi_{f^{-1}(A \vee B)} = \vee (\chi_A, \chi_B) f = \vee (\chi_{f^{-1}A}, \chi_{f^{-1}B}) = \chi_{f^{-1}A \vee f^{-1}B}$. Các phép toán khác cũng vậy, và $f^{-1}(X) = Y$.

*4.* Cho $s = t$ là một đẳng thức với $n$ biến. Cho $A_i$ là vật con của $\Omega^n$ được phân loại bởi phép chiếu $\pi_i$. Đẳng thức đúng trong đại số Heyting $\operatorname{Sub}(\Omega^n)$ cho các phần tử $A_1, \dots, A_n$. Theo phần 1, các ánh xạ phân loại của hai vế của nó là hai ánh xạ $\Omega^n \to \Omega$ dựng từ $\top$, $\bot$, $\wedge$, $\vee$, $\Rightarrow$ và $\pi_1, \dots, \pi_n$. Vậy hai ánh xạ này bằng nhau.
:::

Vậy $\Omega$ cùng các ánh xạ này là một *đại số Heyting nội tại*, và $\mathcal{E}(X, \Omega) \cong \operatorname{Sub}(X)$ là một đẳng cấu của các đại số Heyting với các phép toán lấy theo từng giai đoạn.

## Các topos Boole

Như trong Chương 1, ở đây một đại số Boole là một đại số Heyting có $a \vee \neg a = 1$ với mỗi $a$, và dàn có một phần tử cũng được tính.

::: definition def:etop-boolean (Topos Boole) {lean="none: Mathlib có các đại số Boole dưới tên BooleanAlgebra nhưng không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Một topos là một **topos Boole** nếu $A \vee \neg A = X$ với mỗi vật $X$ và mỗi $A \in \operatorname{Sub}(X)$, tức là mỗi $\operatorname{Sub}(X)$ là một đại số Boole.
:::

Hai vật con $A, C$ của $X$ là *phần bù* của nhau nếu $A \wedge C = 0$ và $A \vee C = X$. Khi đó $[a, c] \colon A + C \to X$ là một đẳng cấu. Thật vậy, các tổng là ổn định, nên cặp hạt nhân của nó là tổng của bốn tích thớ $A \times_X A$, $A \times_X C$, $C \times_X A$ và $C \times_X C$ (như trong chứng minh của @lem:gira-sum-pullback). Hai tích thớ ở giữa là $A \wedge C = 0$, và hai tích thớ ở ngoài là $A$ và $C$ với các phép chiếu bằng nhau, vì $a$ và $c$ là các đơn cấu. Vậy các phép chiếu của cặp hạt nhân bằng nhau, và $[a, c]$ là một đơn cấu. Ảnh của nó là $A \vee C = X$, nên nó cũng là một toàn cấu, và nó là một đẳng cấu.

::: theorem thm:etop-boolean-forms (Năm dạng của tính Boole) {lean="none: chương này không có liên kết với Lean"}
Với một topos $\mathcal{E}$, các điều kiện sau là tương đương.

1. $\mathcal{E}$ là Boole.
2. $\operatorname{Sub}(\Omega)$ là một đại số Boole.
3. $\neg \neg = 1_\Omega$.
4. $[\top, \bot] \colon 1 + 1 \to \Omega$ là một đẳng cấu.
5. Vật con $\top \colon 1 \rightarrowtail \Omega$ có một phần bù.
:::

::: proof
*Từ 1 suy ra 2.* Đây là một trường hợp riêng.

*Từ 2 suy ra 5.* Trong một đại số Boole, $\neg a$ là một phần bù của $a$, vì $a \wedge \neg a = 0$.

*Từ 5 suy ra 4.* Cho $c \colon C \rightarrowtail \Omega$ là một phần bù của $\top$. Theo nhận xét trước định lý, $[\top, c] \colon 1 + C \to \Omega$ là một đẳng cấu. Ánh xạ $c$ phân loại $c^{-1}(\top) = C \wedge \top = 0$, nên $c = \bot \, !_C$, và $C \leq \bot$ trong $\operatorname{Sub}(\Omega)$. Ngoài ra $\bot \wedge \top = 0$, vì $\bot^{-1}(\top) = 0$. Một đại số Heyting có luật phân phối (Chương 1, sau @def:pshf-heyting-algebra), nên $\bot = \bot \wedge (\top \vee C) = (\bot \wedge \top) \vee (\bot \wedge C) = \bot \wedge C$, và $\bot \leq C$. Vậy $C$ là vật con $\bot \colon 1 \rightarrowtail \Omega$, và $[\top, \bot]$ là một đẳng cấu.

*Từ 4 suy ra 3.* Theo phần 1 của @prop:etop-internal-heyting với $X = 1$, ánh xạ $\neg \top$ phân loại $\neg 1 = 0$ trong $\operatorname{Sub}(1)$, nên $\neg \top = \bot$. Tương tự, $\neg \bot$ phân loại $\neg 0 = 1$, nên $\neg \bot = \top$. Do đó $\neg\neg$ giữ cố định $\top$ và $\bot$, và $\neg \neg \, [\top, \bot] = [\top, \bot]$. Vì $[\top, \bot]$ là một đẳng cấu, $\neg\neg = 1_\Omega$.

*Từ 3 suy ra 1.* Cho $A \in \operatorname{Sub}(X)$. Trong mỗi đại số Heyting $\neg (a \vee b) = \neg a \wedge \neg b$, vì $x \wedge (a \vee b) = (x \wedge a) \vee (x \wedge b)$ bằng $0$ khi và chỉ khi cả hai số hạng đều bằng $0$. Vậy $\neg (A \vee \neg A) = \neg A \wedge \neg \neg A = 0$, và $\neg\neg(A \vee \neg A) = \neg 0 = X$. Theo phần 1 của @prop:etop-internal-heyting, $\chi_{\neg\neg U} = \neg\neg \chi_U = \chi_U$ với mỗi $U$, nên $\neg\neg U = U$. Với $U = A \vee \neg A$ ta được $A \vee \neg A = X$.
:::

Các topos tập hợp trong phần 1 của @prop:etop-examples là Boole, và các $G$-tập hữu hạn cũng vậy: phần bù của một $G$-tập con là một $G$-tập con. Các đồ thị hữu hạn không tạo thành một topos Boole.

::: example ex:etop-graph-implication (Phép kéo theo trên năm cạnh của Ω cho các đồ thị)
Trong các đồ thị hữu hạn, $\Omega$ có hai đỉnh $\top, \bot$ và năm cạnh, là các sàng trên $E$ của @ex:pshf-omega-graph. Viết $1$ cho sàng lớn nhất $\{1_E, s, t\}$, rồi $st = \{s, t\}$, $s = \{s\}$, $t = \{t\}$ và $0 = \varnothing$. Các cạnh của $\Omega \times \Omega$ là các cặp sàng. Ánh xạ $\Rightarrow$ gửi $(S, T)$ đến sàng của các mũi tên $f$ vào $E$ sao cho, với mọi $g$, từ $f g \in S$ suy ra $f g \in T$. Đây là bảng của nó, với $S$ ở các hàng và $T$ ở các cột.

| $S \Rightarrow T$ | $1$ | $st$ | $s$ | $t$ | $0$ |
|---|---|---|---|---|---|
| $1$ | $1$ | $st$ | $s$ | $t$ | $0$ |
| $st$ | $1$ | $1$ | $s$ | $t$ | $0$ |
| $s$ | $1$ | $1$ | $1$ | $t$ | $t$ |
| $t$ | $1$ | $1$ | $s$ | $1$ | $s$ |
| $0$ | $1$ | $1$ | $1$ | $1$ | $1$ |

Cột cuối là $\neg$. Nó cho $\neg st = 0$ và $\neg\neg st = 1 \neq st$. Vậy $\neg\neg \neq 1_\Omega$, và các đồ thị hữu hạn không tạo thành một topos Boole. Phạm trù mọi đồ thị cũng không phải là một topos Boole, theo @thm:pshf-boolean, vì phạm trù của $V$ và $E$ không phải là một grupoit. Tương tự, $1 + 1$ có hai cạnh còn $\Omega$ có năm cạnh, nên $[\top, \bot]$ không phải là một đẳng cấu. @fig:etop-truth-table vẽ bảng này. Phương thức `Implies` tính mỗi ô.

```go file=examples/F10/finitetopos/omega.go region=implies
// Implies returns the sieve S ⇒ T on c. It holds the arrows f into c such
// that, for each arrow g with fg defined, fg in S gives fg in T.
func (C *Cat) Implies(c int, S, T uint64) uint64 {
    var out uint64
    for _, f := range C.Into(c) {
        ok := true
        for g := range C.Dom {
            fg := C.Comp[f][g]
            if fg != None && S>>fg&1 == 1 && T>>fg&1 == 0 {
                ok = false
            }
        }
        if ok {
            out |= 1 << f
        }
    }
    return out
}
```
:::

::: figure fig:etop-truth-table {fig=f10-etop-truth-table width=0.95}
Bên trái: năm sàng trên $E$, sắp thứ tự theo quan hệ bao hàm, từ $0$ ở dưới cùng đến $1$ ở trên cùng. Bên phải: bảng của $S \Rightarrow T$ cho topos các đồ thị, với độ đậm của mỗi ô cho bởi cỡ của sàng. Chương trình tính bảng từ định nghĩa và kiểm tra rằng $R \leq (S \Rightarrow T)$ đúng khi và chỉ khi $R \wedge S \leq T$, cho cả $125$ bộ ba.
:::

::: check chk:etop-omega
1. Trong các tập hợp, liệt kê các cặp trong $\leq_\Omega$ và bốn giá trị của $\Rightarrow$.
2. Dùng bảng của @ex:etop-graph-implication để tính $s \vee \neg s$, trong đó hợp của hai sàng là hợp của chúng như các tập. Nó có bằng $1$ không?
3. Chỉ ra rằng trong mỗi topos $\neg \top = \bot$, mà không dùng phần 1 của @prop:etop-internal-heyting.
:::
