---
title: "Cũng chính là các phủ"
source: content/F10-topos-theory/08-lawvere-tierney/03-lawt-grothendieck.md
source_hash: "14eb9b71"
translator: agent
reviewed_by: ""
---

Cho $\mathcal{C}$ là một phạm trù nhỏ. Trong $\mathsf{PSh}(\mathcal{C})$, các giá trị chân lý tại giai đoạn $c$ là các sàng trên $c$, với phép hạn chế $S \cdot f = f^\ast S$ (@def:pshf-sieve, @thm:pshf-classifier). Giá trị của $\top$ tại $c$ là sàng cực đại $\top_c$. Với một tiền bó con $A$ của $P$ và $x \in P(c)$, ánh xạ phân loại là $\chi_A(x) = \{ f : x \cdot f \in A \}$, và $\chi_A(x) = \top_c$ khi và chỉ khi $x \in A(c)$ (Mục 1.4). Với một mũi tên $f$ vào $c$ và một sàng $T$ trên $c$, sàng $f^\ast T$ chứa $1_d$ khi và chỉ khi $f \in T$. Vậy $f \in T$ khi và chỉ khi $f^\ast T$ là cực đại.

Ánh xạ $\wedge$ phân loại $(\top, \top) \colon 1 \rightarrowtail \Omega \times \Omega$. Tại giai đoạn $c$, nó gửi $(S, R)$ đến các mũi tên $f$ mà $f^\ast S$ và $f^\ast R$ đều cực đại, tức là đến $S \cap R$. Một ánh xạ $j \colon \Omega \to \Omega$ là một họ các hàm $j_c$ trên các sàng trên $c$, tự nhiên theo $c$:
$$ j_d (f^\ast S) = f^\ast (j_c S) \qquad \text{với mỗi } f \colon d \to c . $$
Các ánh xạ tiền bó bằng nhau khi chúng trùng nhau tại mỗi giai đoạn. Vậy $j$ là một toán tử khi và chỉ khi, tại mỗi giai đoạn $c$, $j_c \top_c = \top_c$, $j_c j_c = j_c$, và $j_c (S \cap R) = j_c S \cap j_c R$.

## Các toán tử là các tôpô

::: theorem thm:lawt-grothendieck (Các toán tử trên các tiền bó là các tôpô Grothendieck) {lean="none: Mathlib có song ánh với các toán tử bao đóng tự nhiên trên các sàng dưới tên CategoryTheory.topologyOfClosureOperator, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Các ánh xạ
$$ j \longmapsto J_j , \quad J_j(c) = \{ S : j_c S = \top_c \} , \qquad J \longmapsto j_J , \quad (j_J)_c (S) = \{ f \colon d \to c : f^\ast S \in J(d) \} $$
là các song ánh ngược nhau giữa các toán tử trên $\mathsf{PSh}(\mathcal{C})$ và các tôpô Grothendieck trên $\mathcal{C}$. Chúng bảo toàn thứ tự: $j_c S \subseteq k_c S$ với mọi $c$ và $S$ khi và chỉ khi $J_j(c) \subseteq J_k(c)$ với mỗi $c$. Với một tiền bó con $A$ của $P$, bao đóng đối với $j$ là
$$ \overline{A}(c) = \{ x \in P(c) : \chi_A(x) \in J_j(c) \} . $$
Vậy các giá trị chân lý trù mật của $j$ là các sàng phủ của $J_j$.
:::

::: proof
*Từ $j$ đến một tôpô.* Cho $j$ là một toán tử. Tính cực đại đúng vì $j_c \top_c = \top_c$. Với tính ổn định, cho $S \in J_j(c)$ và $f \colon d \to c$. Khi đó $j_d (f^\ast S) = f^\ast (j_c S) = f^\ast \top_c = \top_d$. Với tính bắc cầu, cho $S \in J_j(c)$, và cho $R$ là một sàng trên $c$ với $f^\ast R \in J_j(d)$ với mỗi $f \colon d \to c$ trong $S$. Với một $f$ như vậy, $f^\ast (j_c R) = j_d (f^\ast R) = \top_d$, nên $f \in j_c R$. Do đó $S \subseteq j_c R$. Một toán tử là đơn điệu (Mục 8.2), nên $\top_c = j_c S \le j_c j_c R = j_c R$, và $R \in J_j(c)$.

*Từ $J_j$ trở lại $j$.* Với $f \colon d \to c$ và một sàng $S$ trên $c$,
$$ f \in j_c S \iff f^\ast (j_c S) = \top_d \iff j_d (f^\ast S) = \top_d \iff f^\ast S \in J_j(d) . $$
Vậy $j_{J_j} = j$, và ánh xạ $j \mapsto J_j$ là đơn ánh.

*Từ một tôpô đến $j$.* Cho $J$ là một tôpô. Khi đó $(j_J)_c (S)$ là bao đóng $\overline{S}$ của @def:shfs-closed-sieve. Theo @lem:shfs-closure, $\overline{S}$ là sàng đóng nhỏ nhất chứa $S$, $g^\ast \overline{S} = \overline{g^\ast S}$ với mỗi mũi tên $g$, và $S$ phủ $c$ khi và chỉ khi $\overline{S} = \top_c$. Sự kiện thứ hai là tính tự nhiên của $j_J$. Sự kiện thứ ba nói rằng $J_{j_J} = J$. Ta kiểm tra ba quy tắc tại $c$. Thứ nhất, $f^\ast \top_c = \top_d \in J(d)$ với mỗi $f$, nên $\overline{\top_c} = \top_c$. Thứ hai, $\overline{S}$ là đóng, nên $\overline{\overline{S}} = \overline{S}$. Thứ ba, $S \cap R \subseteq S \subseteq \overline{S}$ và $\overline{S}$ là đóng, nên $\overline{S \cap R} \subseteq \overline{S}$, và tương tự $\overline{S \cap R} \subseteq \overline{R}$. Ngược lại, nếu $f \in \overline{S} \cap \overline{R}$, thì $f^\ast S$ và $f^\ast R$ phủ, nên $f^\ast (S \cap R) = f^\ast S \cap f^\ast R$ phủ theo @prop:gtop-saturation. Vậy $\overline{S \cap R} = \overline{S} \cap \overline{R}$, và $j_J$ là một toán tử.

*Thứ tự.* Nếu $j_c S \subseteq k_c S$ với mọi $c$ và $S$, thì $j_c S = \top_c$ cho $k_c S = \top_c$, nên $J_j \subseteq J_k$. Nếu $J_j \subseteq J_k$, thì công thức của $j_J$ cho $j_c S \subseteq k_c S$.

*Bao đóng.* Bao đóng $\overline{A}$ là vật con mà $j \chi_A$ phân loại. Vậy $x \in \overline{A}(c)$ khi và chỉ khi $j_c (\chi_A(x)) = \top_c$, tức là khi $\chi_A(x) \in J_j(c)$.
:::

Định lý nói rằng một tôpô Grothendieck cũng chính là một toán tử trên các giá trị chân lý của các tiền bó. Với một tôpô $J$, bao đóng của một tiền bó con $A$ là bao đóng của Chương 3: $x$ nằm trong nó khi $x \cdot f \in A$ với các mũi tên $f$ của một sàng phủ. Hai cách nói khác nhau gọi tên cùng một thứ. “$S$ phủ $c$” là “$S$ là một giá trị chân lý trù mật tại $c$”.

Với một phạm trù hữu hạn, ta có thể tìm mọi toán tử bằng một phép tìm kiếm. Tại mỗi vật $c$, chương trình liệt kê các ánh xạ trên các sàng trên $c$ thỏa mãn ba quy tắc tại đó, và nó giữ lại các họ tự nhiên. Phép thử cho một toán tử như sau.

```go file=examples/F10/operators/operator.go region=rules
// IsOperator tests the three rules of a Lawvere-Tierney topology at each
// stage, j(true) = true, j(j(S)) = j(S) and j(S and R) = j(S) and j(R),
// and the naturality of j: j(f*S) = f*(j(S)) for each arrow f.
func (C *Cat) IsOperator(j Op) bool {
    for c := 0; c < C.Objects; c++ {
        if !localRules(C.Sieves(c), C.Max(c), j[c]) {
            return false
        }
        for _, f := range C.Into(c) {
            for _, S := range C.Sieves(c) {
                if j[C.Dom[f]][C.Pullback(S, f)] != C.Pullback(j[c][S], f) {
                    return false
                }
            }
        }
    }
    return true
}
```

Các phép thử so sánh các toán tử với các tôpô, mà chương trình tìm bằng một phép tìm kiếm riêng trên các tập sàng. Các số đếm trùng nhau. Có $2$ toán tử cho phạm trù có một mũi tên, $4$ cho các đồ thị và $2^n$ cho các xích có $n \le 4$ phần tử. Có $8$ cho tập sắp thứ tự bộ phận $0 < 2$, $1 < 2$, và $16$ cho hình vuông $\{0, 1\} \times \{0, 1\}$ với thứ tự tích. Mỗi toán tử tìm được cũng có $S \subseteq j_c S$, như Mục 8.2 nói là phải có.

## Bốn toán tử trên các đồ thị

Cho $\mathbb{G}$ là phạm trù có các vật $V$ và $E$ và các mũi tên $s, t \colon V \to E$, khi đó $\mathsf{PSh}(\mathbb{G})$ là topos các đồ thị có hướng. Tại $V$ có hai sàng, $\varnothing$ và $\top_V$. Tại $E$ có năm sàng, là năm cạnh của $\Omega$ (@ex:pshf-omega-graph): ta viết $1$ cho $\{1_E, s, t\}$, rồi $st$, $s$, $t$ và $0$.

::: example ex:lawt-graph-operators (Bốn toán tử trên các đồ thị)
Chương 2 đã tìm được bốn tôpô trên $\mathbb{G}$. Theo @thm:lawt-grothendieck, đây là bốn toán tử. Sau đây là các toán tử đó tại $E$, như chương trình in ra, cùng với câu trả lời cho câu hỏi “$\varnothing$ có phủ $V$ không?”.

| toán tử | $1$ | $st$ | $s$ | $t$ | $0$ | $\varnothing$ phủ $V$ |
|---|---|---|---|---|---|---|
| $1_\Omega$ | $1$ | $st$ | $s$ | $t$ | $0$ | không |
| $\neg\neg$ | $1$ | $1$ | $s$ | $t$ | $0$ | không |
| $v \vee {-}$ | $1$ | $st$ | $st$ | $st$ | $st$ | có |
| $\top \, !_\Omega$ | $1$ | $1$ | $1$ | $1$ | $1$ | có |

Một đồ thị dưới cuối là một tiền bó con của $1$, đồ thị có một đỉnh và một khuyên. Có ba đồ thị như vậy: đồ thị rỗng $0$, đồ thị $v$ có một đỉnh và không có cạnh nào, và $1$. Chương trình kiểm tra rằng $1_\Omega = (1 \Rightarrow {-}) = (0 \vee {-})$, rằng $\top \, !_\Omega = (0 \Rightarrow {-}) = (1 \vee {-})$, và rằng $\neg\neg = (v \Rightarrow {-})$. Mỗi toán tử trong bốn toán tử là “$u$ hoặc” hay “$u$ kéo theo” với một vật dưới cuối $u$ nào đó.

Toán tử $\neg\neg$ là tôpô trong đó $\{s, t\}$ phủ $E$. Toán tử $v \vee {-}$ là tôpô trong đó $\varnothing$ phủ $V$. Trong thứ tự của các toán tử, $1_\Omega$ là nhỏ nhất và $\top \, !_\Omega$ là lớn nhất, và $\neg\neg$ và $v \vee {-}$ nằm giữa chúng, không toán tử nào nằm dưới toán tử kia. Vậy bốn toán tử tạo thành một hình vuông, và giao của $\neg\neg$ và $v \vee {-}$ tại mỗi giai đoạn là $1_\Omega$.
:::

@fig:lawt-graph-operators vẽ bảng: mỗi toán tử di chuyển năm cạnh của $\Omega$.

::: figure fig:lawt-graph-operators {fig=f10-lawt-graph-operators width=0.9}
Bốn toán tử trên năm cạnh $1, st, s, t, 0$ của các giá trị chân lý của các đồ thị. Mỗi ô vẽ các cạnh thành các chấm trên một hàng và một mũi tên từ mỗi cạnh đến ảnh của nó. Một cạnh không di chuyển thì không có mũi tên. Chương trình tìm bốn toán tử bằng phép tìm kiếm của mục này, và nó kiểm tra rằng mỗi ô là bảng của một trong bốn toán tử đó.
:::

Bây giờ lấy một đồ thị $X$ có các đỉnh $a, b, c$ và các cạnh $e \colon a \to b$, $f \colon b \to c$ và $g \colon c \to c$. Cho $A$ là đồ thị con có các đỉnh $a, b$ và không có cạnh nào. Theo công thức của @thm:lawt-grothendieck, một đỉnh hay một cạnh $x$ nằm trong $\overline{A}$ khi $\chi_A(x)$ phủ. Ở đây $\chi_A(a) = \chi_A(b) = \top_V$ và $\chi_A(c) = \varnothing$, còn $\chi_A(e) = st$, $\chi_A(f) = s$ và $\chi_A(g) = 0$.

1. Với $1_\Omega$, chỉ các sàng cực đại phủ, nên $\overline{A} = A$.
2. Với $\neg\neg$, sàng $st$ cũng phủ. Vậy $\overline{A}$ là $A$ cùng với cạnh $e$, cạnh có hai đầu nằm trong $A$.
3. Với $v \vee {-}$, mọi sàng trên $V$ đều phủ, và tại $E$ chỉ $1$ phủ. Vậy $\overline{A}$ có cả ba đỉnh và không có cạnh nào.
4. Với $\top \, !_\Omega$, mỗi sàng đều phủ, nên $\overline{A} = X$.

::: check chk:lawt-grothendieck
Với đồ thị $X$ ở trên, cho $B$ là đồ thị con có đỉnh $c$ và khuyên $g$. Hãy tính bao đóng của $B$ đối với mỗi toán tử trong bốn toán tử. Với những toán tử nào thì $B$ là đóng?
:::
