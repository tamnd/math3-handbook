---
title: "Logic của một tập biến thiên"
source: content/F10-topos-theory/01-presheaf-categories/07-pshf-heyting.md
source_hash: "3b63ea26"
translator: agent
reviewed_by: ""
---

Các tiền bó con của $P$ có giao và hợp (@prop:pshf-sub-lattice), nhưng một tiền bó con không nhất thiết có phần bù. Mục này tìm cái thế chỗ cho phần bù và cho phép kéo theo, và tìm khi nào logic là cổ điển.

## Một phép kéo theo theo từng giai đoạn

Hãy bắt đầu với xích $[3]$ và tiền bó $P = \mathsf{y}(2)$, có một phần tử tại mỗi giai đoạn. Các tiền bó con của nó là các sàng trên $2$, nên chúng là $\varnothing$, $\{0\}$, $\{0, 1\}$ và $\{0, 1, 2\}$. Cho $A = \{0, 1\}$ và $B = \{0\}$. “$A$ kéo theo $B$” nên là gì? Trong lý thuyết tập hợp, nó là tập lớn nhất $C$ với $C \cap A \subseteq B$. Ở đây $C = \{0\}$ thỏa mãn, nhưng $\{0, 1\}$ và $\{0, 1, 2\}$ thì không. Vậy “$A$ kéo theo $B$” chính là $B$. Theo chiều ngược lại, mỗi $C$ đều có $C \cap B \subseteq A$, nên “$B$ kéo theo $A$” là toàn bộ $P$.

Công thức của lý thuyết tập hợp $(P \setminus A) \cup B$ cho $\{0, 2\}$ với phép kéo theo thứ nhất. Đây không phải là một tiền bó con. Tập $C$ lớn nhất mới là khái niệm đúng, và nó dẫn tới đại số sau đây.

::: definition def:pshf-heyting-algebra (Đại số Heyting) {lean="none: Mathlib có các đại số Heyting dưới tên HeytingAlgebra, và chương này không có liên kết với Lean"}
Một **đại số Heyting** là một tập sắp thứ tự bộ phận $H$ có một phần tử nhỏ nhất $0$ và một phần tử lớn nhất $1$. Hai phần tử bất kỳ $a$ và $b$ có một giao $a \wedge b$ và một hợp $a \vee b$. Nó còn có một phép toán $\Rightarrow$ sao cho với mọi $x, a, b \in H$
$$ x \le (a \Rightarrow b) \iff x \wedge a \le b . $$
Phép toán $\Rightarrow$ là **phép kéo theo Heyting**, và $\neg a = (a \Rightarrow 0)$ là phủ định của $a$.
:::

Vậy $a \Rightarrow b$ là phần tử $x$ lớn nhất với $x \wedge a \le b$, và $\neg a$ là phần tử $x$ lớn nhất với $x \wedge a = 0$. Đặc biệt $a \wedge (a \Rightarrow b) \le b$, và $a \le \neg\neg a$ vì $a \wedge \neg a = 0$. Quy tắc trên nói rằng $a \wedge -$ là liên hợp dưới của $a \Rightarrow -$ trong một liên thông Galois (@def:adj-galois). Một liên hợp dưới bảo toàn mọi hợp tồn tại (@thm:adj-preserves-limits). Vậy $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$, và mỗi đại số Heyting là một dàn phân phối.

Một đại số Boole (@def:bool-algebra) là một đại số Heyting với $a \Rightarrow b = a' \vee b$. Thật vậy, $x \wedge a \le b$ cho $x = (x \wedge a) \vee (x \wedge a') \le b \vee a'$. Ngược lại, $x \le a' \vee b$ cho $x \wedge a \le (a' \wedge a) \vee (b \wedge a) \le b$. Khi đó $\neg a = a'$. Trong chương này dàn có một phần tử cũng được tính là một đại số Boole, dù @def:bool-algebra đòi hỏi $0 \ne 1$. Nó là dàn các tiền bó con của tiền bó rỗng.

## Các tiền bó con tạo thành một đại số Heyting

::: proposition prop:pshf-complete-heyting (Các dàn đầy đủ có luật phân phối) {lean="none: Mathlib dựng kết quả này dưới tên Order.Frame.ofMinimalAxioms, và chương này không có liên kết với Lean"}
Cho $L$ là một dàn đầy đủ trong đó $a \wedge \bigvee_i b_i = \bigvee_i (a \wedge b_i)$ với mỗi $a$ và mỗi họ $(b_i)$. Khi đó
$$ a \Rightarrow b = \bigvee \{ x \in L : x \wedge a \le b \} $$
làm $L$ thành một đại số Heyting. Đặc biệt, $\operatorname{Sub}(P)$ là một đại số Heyting với mỗi tiền bó $P$.
:::

::: proof
Giả sử $x \wedge a \le b$. Khi đó $x$ là một trong các phần tử của hợp, nên $x \le a \Rightarrow b$. Ngược lại, giả sử $x \le a \Rightarrow b$. Theo luật phân phối,
$$ x \wedge a \le (a \Rightarrow b) \wedge a = \bigvee \{ y \wedge a : y \wedge a \le b \} \le b . $$
Vậy quy tắc của @def:pshf-heyting-algebra đúng. Dàn $\operatorname{Sub}(P)$ là đầy đủ và có luật phân phối theo @prop:pshf-sub-lattice.
:::

Phép hợp trong công thức là một hợp của các tiền bó con, nên nó không cho ta một hình ảnh nào. Kết quả tiếp theo tính phép kéo theo từng phần tử một.

::: proposition prop:pshf-implication (Phép kéo theo và phép phủ định theo từng giai đoạn) {lean="none: công thức nói về các tiền bó con như chương này định nghĩa chúng, và chương này không có liên kết với Lean"}
Cho $A$ và $B$ là các tiền bó con của $P$, và cho $x \in P(c)$. Khi đó $x \in (A \Rightarrow B)(c)$ khi và chỉ khi với mỗi mũi tên $f \colon d \to c$,
$$ x \cdot f \in A(d) \implies x \cdot f \in B(d) . $$
Đặc biệt, $x \in (\neg A)(c)$ khi và chỉ khi $x \cdot f \notin A(d)$ với mỗi mũi tên $f \colon d \to c$.
:::

::: proof
Cho $I(c)$ là tập các $x \in P(c)$ có tính chất trên. Thứ nhất, $I$ là một tiền bó con. Cho $x \in I(c)$, $f \colon d \to c$ và $h \colon e \to d$. Khi đó $(x \cdot f) \cdot h = x \cdot (fh)$, nên tính chất của $x$ với $fh$ là tính chất của $x \cdot f$ với $h$. Thứ hai, $I \wedge A \le B$: với $x \in I(c) \cap A(c)$, hãy lấy $f = 1_c$. Thứ ba, cho $C$ là một tiền bó con với $C \wedge A \le B$, và cho $x \in C(c)$. Với mỗi $f$, phần tử $x \cdot f$ nằm trong $C(d)$. Vậy nếu nó nằm trong $A(d)$, thì nó nằm trong $B(d)$. Do đó $x \in I(c)$, và $C \le I$. Vậy $I$ là tiền bó con $C$ lớn nhất với $C \wedge A \le B$, tức là $A \Rightarrow B$. Với $\neg A$, hãy lấy $B = \varnothing$.
:::

Vậy $x$ nằm trong $A \Rightarrow B$ tại giai đoạn $c$ khi nó nằm trong $B$ tại mỗi giai đoạn về sau mà tại đó nó nằm trong $A$. Kripke đưa ra quy tắc này cho các mô hình mà ông dựng cho logic trực giác [@kripke1965], và @sec:cuho-kripke của F7 nghiên cứu các mô hình ấy. Chương 6 của cuốn sách này biến nó thành một ngữ nghĩa đầy đủ. Hàm `Implies` của gói dùng quy tắc này.

```go file=examples/F10/sieves/sieves.go region=heyting
// Implies is the Heyting implication A ⇒ B.
func (P *Presheaf) Implies(A, B Sub) Sub {
    C := P.C
    out := make(Sub, len(P.Size))
    for c, n := range P.Size {
        out[c] = make([]bool, n)
        for x := 0; x < n; x++ {
            ok := true
            for f := 0; f < C.Arrows(); f++ {
                if C.Cod[f] == c {
                    y, b := P.Act[f][x], C.Dom[f]
                    if A[b][y] && !B[b][y] {
                        ok = false
                    }
                }
            }
            out[c][x] = ok
        }
    }
    return out
}

// Not is the pseudo-complement ¬A = A ⇒ 0.
func (P *Presheaf) Not(A Sub) Sub { return P.Implies(A, P.Empty()) }
```

::: example ex:pshf-negation (Phép phủ định trong một đồ thị)
Cho $X$ là tam giác của @ex:pshf-classify, và cho $A$ gồm các đỉnh $0$ và $1$ của nó, không có cạnh nào. Một đỉnh chỉ có chính nó là hạn chế, nên đỉnh $2$ nằm trong $\neg A$ còn các đỉnh $0$ và $1$ thì không. Mỗi cạnh có một đầu mút trong $A$, nên không cạnh nào nằm trong $\neg A$. Do đó $\neg A$ là đỉnh $2$. Bây giờ $\neg\neg A$ có các đỉnh $0$ và $1$. Cạnh $a \colon 0 \to 1$ nằm trong $\neg\neg A$, vì cả cạnh ấy lẫn các đầu mút của nó đều không nằm trong $\neg A$. Các cạnh $b$ và $c$ có đầu mút $2$, nên chúng không nằm trong $\neg\neg A$. Vậy $\neg\neg A$ là $A$ thêm cạnh $a$. @fig:pshf-negation cho thấy ba đồ thị con này.
:::

::: figure fig:pshf-negation {fig=f10-pshf-negation width=0.85}
Một đồ thị con $A$ của một tam giác, phủ định $\neg A$ của nó và phủ định kép $\neg\neg A$ của nó, mỗi đồ thị con được tô màu. Phủ định kép thêm cạnh nối hai đỉnh của $A$. Chương trình tính $\neg$ theo @prop:pshf-implication và so sánh kết quả với đồ thị con lớn nhất không có phần chung nào với $A$.
:::

Cùng lập luận ấy đúng với mỗi đồ thị con $A$ của mỗi đồ thị. Các đỉnh của $\neg\neg A$ là các đỉnh của $A$, và các cạnh của nó là mọi cạnh có cả hai đầu mút trong $A$. Vậy $A \vee \neg A$ là toàn bộ đồ thị chỉ khi mỗi cạnh có một đầu mút trong $A$ là một cạnh của $A$. Luật bài trung không đúng, và luật $\neg\neg A = A$ cũng vậy.

## Khi nào logic là cổ điển

Với các $G$-tập, ta đã thấy trong Mục 1.5 rằng mỗi tiền bó con có một phần bù. Định lý tiếp theo chỉ ra rằng điều này xảy ra khi và chỉ khi phạm trù là một grupoit.

::: theorem thm:pshf-boolean (Đại số Boole khi và chỉ khi phạm trù là grupoit) {lean="none: kế hoạch của cuốn sách đánh dấu một chứng minh Lean của định lý này là việc mới, và chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Các điều sau là tương đương.

1. $\mathcal{C}$ là một grupoit: mỗi mũi tên có một nghịch đảo.
2. Với mỗi tiền bó $P$ trên $\mathcal{C}$, đại số Heyting $\operatorname{Sub}(P)$ là một đại số Boole.
3. Với mỗi vật $c$, đại số Heyting $\operatorname{Sub}(\mathsf{y}(c))$ là một đại số Boole.
:::

::: proof
Từ 1 suy ra 2. Cho $A \subseteq P$, và cho $x \in P(c) \setminus A(c)$ và $f \colon d \to c$. Nếu $x \cdot f \in A(d)$, thì $x = (x \cdot f) \cdot f^{-1} \in A(c)$, điều này sai. Vậy các phần bù $P(c) \setminus A(c)$ tạo thành một tiền bó con $A'$. Nó có $A \wedge A' = \varnothing$ và $A \vee A' = P$. Luật phân phối đúng theo @prop:pshf-sub-lattice. Vậy $\operatorname{Sub}(P)$ là một đại số Boole.

Từ 2 suy ra 3 thì không có gì phải chứng minh.

Từ 3 suy ra 1. Cho $f \colon d \to c$. Các mũi tên $fg$, với mọi $g$ có đích $d$, tạo thành một sàng $\langle f \rangle$ trên $c$, tức một tiền bó con của $\mathsf{y}(c)$. Cho $B$ là phần bù của nó, với $\langle f \rangle \vee B = \mathsf{y}(c)$ và $\langle f \rangle \wedge B = \varnothing$. Hợp là hợp của các tập tại mỗi giai đoạn, nên $1_c \in \langle f \rangle$ hoặc $1_c \in B$. Nếu $1_c \in B$, thì $B$ chứa mỗi $1_c \cdot h = h$, nên $B = \mathsf{y}(c)$ và $\langle f \rangle = \langle f \rangle \wedge B = \varnothing$. Điều này sai, vì $f \in \langle f \rangle$. Vậy $1_c = fg$ với một $g \colon c \to d$ nào đó. Cùng lập luận ấy cho $g$ cho một $h \colon d \to c$ với $gh = 1_d$. Khi đó $f = f(gh) = (fg)h = h$, nên $gf = 1_d$ và $fg = 1_c$. Vậy $f$ có nghịch đảo $g$.
:::

Vậy logic của các tập biến thiên chỉ là cổ điển khi mỗi bước đi từ một giai đoạn sang một giai đoạn khác đều đảo ngược được. Dòng thời gian phá vỡ điều này, và phép bao hàm của một đỉnh vào một cạnh cũng vậy. Trong cả hai trường hợp, luật bài trung không đúng.

::: check chk:pshf-heyting
1. Trong xích $[3]$ với $P = \mathsf{y}(2)$, hãy tính $\neg A$ và $\neg\neg A$ với mỗi tiền bó con $A$.
2. Trong một đại số Heyting, hãy chỉ ra rằng nếu $a \le b$ thì $\neg b \le \neg a$.
3. Với các đồ thị, hãy cho một đồ thị con $A$ của $\mathsf{y}(E)$ với $\neg\neg A = A$ và $A \vee \neg A \ne \mathsf{y}(E)$.
:::
