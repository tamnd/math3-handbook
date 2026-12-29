---
title: "Chân lý tại một giai đoạn"
source: content/F10-topos-theory/06-internal-logic/03-intl-kripke-joyal.md
source_hash: "8c15e3d5"
translator: agent
reviewed_by: ""
---

Mục 6.1 đọc một công thức trên một tập mở $U$, với một hàm trên $U$ ở chỗ của biến. Trong một topos, vai trò của $U$ do một vật bất kỳ đảm nhận, và vai trò của hàm do một mũi tên đi ra từ vật đó. Mục này chứng minh các quy tắc của Mục 6.1 trong mức tổng quát này, rồi cho các site và cho các tiền bó.

::: definition def:intl-forcing (Cưỡng bức) {lean="none: chương này không có liên kết với Lean"}
Cho $\vec{x} . \phi$ là một công thức trong ngữ cảnh với $X = [\![ \vec{x} ]\!]$. Cho $U$ là một vật, gọi là *giai đoạn*, và $a \colon U \to X$ là một mũi tên, gọi là một *phần tử suy rộng* của $X$. Khi đó ta nói $U$ *cưỡng bức* $\phi(a)$, và viết $U \Vdash \phi(a)$, nếu $a$ phân tích qua $[\![ \vec{x} . \phi ]\!] \rightarrowtail X$, tức là nếu $a^{-1} [\![ \vec{x} . \phi ]\!] = U$.
:::

Với $U = X$ và $a = 1_X$, định nghĩa nói rằng $\phi$ là hằng đúng. Quan hệ $\Vdash$ cùng các mục của @thm:intl-kripke-joyal dưới đây là **ngữ nghĩa Kripke-Joyal** của topos. Trong $\mathsf{Sh}(\mathbb{R})$, với $U$ là một bó biểu diễn được $\mathsf{y}(U)$, một mũi tên $\mathsf{y}(U) \to C_{\mathbb{R}}$ là một hàm $f \in C_{\mathbb{R}}(U)$ theo bổ đề Yoneda, và đây là cách đọc của Mục 6.1.

::: proposition prop:intl-local (Chân lý là ổn định và địa phương) {lean="none: chương này không có liên kết với Lean"}
Cho $\vec{x} . \phi$ là một công thức trong ngữ cảnh với $X = [\![ \vec{x} ]\!]$, và cho $a \colon U \to X$.

1. Nếu $U \Vdash \phi(a)$ và $p \colon V \to U$, thì $V \Vdash \phi(a p)$.
2. Cho $p_i \colon V_i \to U$ với $i = 1, \dots, n$, sao cho $[p_1, \dots, p_n] \colon V_1 + \dots + V_n \to U$ là một toàn cấu. Nếu $V_i \Vdash \phi(a p_i)$ với mỗi $i$, thì $U \Vdash \phi(a)$.
:::

::: proof
*1.* Nếu $a$ phân tích qua $[\![ \phi ]\!]$, thì $a p$ cũng vậy.

*2.* Cho $m \colon M \rightarrowtail U$ là $a^{-1} [\![ \phi ]\!]$. Mỗi $a p_i$ phân tích qua $[\![ \phi ]\!]$, nên mỗi $p_i$ phân tích qua $m$. Khi đó $[p_1, \dots, p_n] = m h$ với một $h$ nào đó, và $m$ là một toàn cấu. Một đơn cấu đồng thời là toàn cấu thì là một đẳng cấu (@prop:etop-balanced). Vậy $a$ phân tích qua $[\![ \phi ]\!]$.
:::

Với $n = 0$, tổng là $0$, và phần 2 nói rằng giai đoạn $0$ cưỡng bức mọi công thức. Với $n = 1$, nó nói rằng có thể kiểm tra chân lý sau một toàn cấu $V \twoheadrightarrow U$.

## Các mục

::: theorem thm:intl-kripke-joyal (Các mục Kripke-Joyal) {lean="none: chương này không có liên kết với Lean"}
Cho $\phi$ và $\psi$ là các công thức trong ngữ cảnh $\vec{x}$, với $X = [\![ \vec{x} ]\!]$, và cho $a \colon U \to X$.

1. Luôn có $U \Vdash \top(a)$, và $U \Vdash \bot(a)$ khi và chỉ khi $U \cong 0$.
2. $U \Vdash (\sigma = \tau)(a)$ khi và chỉ khi $[\![ \sigma ]\!] a = [\![ \tau ]\!] a$. Và $U \Vdash (\sigma \in \tau)(a)$ khi và chỉ khi $([\![ \tau ]\!] a, [\![ \sigma ]\!] a)$ phân tích qua $\in_B$.
3. $U \Vdash (\phi \wedge \psi)(a)$ khi và chỉ khi $U \Vdash \phi(a)$ và $U \Vdash \psi(a)$.
4. $U \Vdash (\phi \vee \psi)(a)$ khi và chỉ khi có $p_1 \colon V_1 \to U$ và $p_2 \colon V_2 \to U$ sao cho $[p_1, p_2]$ là một toàn cấu, $V_1 \Vdash \phi(a p_1)$ và $V_2 \Vdash \psi(a p_2)$.
5. $U \Vdash (\phi \Rightarrow \psi)(a)$ khi và chỉ khi với mỗi $p \colon V \to U$ có $V \Vdash \phi(a p)$, ta cũng có $V \Vdash \psi(a p)$.
6. $U \Vdash (\neg \phi)(a)$ khi và chỉ khi mỗi $p \colon V \to U$ có $V \Vdash \phi(a p)$ đều có $V \cong 0$.
7. Cho $\phi$ ở trong ngữ cảnh $\vec{x}, y \colon B$. Khi đó $U \Vdash (\exists y \, \phi)(a)$ khi và chỉ khi có một toàn cấu $e \colon V \twoheadrightarrow U$ và một mũi tên $b \colon V \to B$ với $V \Vdash \phi(a e, b)$.
8. Cho $\phi$ ở trong ngữ cảnh $\vec{x}, y \colon B$. Khi đó $U \Vdash (\forall y \, \phi)(a)$ khi và chỉ khi $V \Vdash \phi(a p, b)$ với mỗi $p \colon V \to U$ và mỗi $b \colon V \to B$. Điều này xảy ra khi và chỉ khi $U \times B \Vdash \phi(a \pi_1, \pi_2)$.
:::

::: proof
Viết $A = [\![ \phi ]\!]$ và $C = [\![ \psi ]\!]$.

*Từ 1 đến 3.* $[\![ \top ]\!] = X$. Nếu $a$ phân tích qua $0$, thì $U$ có một mũi tên đến $0$, nên $U \cong 0$, vì $0$ là vật đầu ngặt (@prop:etop-exactness). Phần 2 là tính chất của một bộ cân bằng và của một ảnh ngược. Một giao là một tích thớ, nên $a$ phân tích qua $A \wedge C$ khi và chỉ khi nó phân tích qua cả hai.

*4.* Cho $U \Vdash (\phi \vee \psi)(a)$. Hợp $A \vee C$ là ảnh của $A + C \to X$. Theo phần 3 của @lem:etop-epi-stable, ảnh ngược $U$ của nó là ảnh của kéo lùi của $A + C \to X$ theo $a$. Các tổng là ổn định (@prop:etop-exactness), nên kéo lùi này là $a^{-1} A + a^{-1} C \to U$. Lấy $V_1 = a^{-1} A$ và $V_2 = a^{-1} C$. Ngược lại, mỗi $a p_i$ phân tích qua $A$ hoặc qua $C$, nên qua $A \vee C$, và ta áp dụng phần 2 của @prop:intl-local.

*5 và 6.* Cho $a$ phân tích qua $A \Rightarrow C$, và cho $a p$ phân tích qua $A$. Khi đó $a p$ phân tích qua $A \wedge (A \Rightarrow C) \leq C$. Ngược lại, lấy $V = a^{-1} A$ cùng đơn cấu $p$ của nó. Giả thiết cho $a^{-1} A \leq a^{-1} C$. Vậy $U = (a^{-1} A \Rightarrow a^{-1} C) = a^{-1} (A \Rightarrow C)$, vì $a^{-1}$ bảo toàn $\Rightarrow$ (@prop:etop-internal-heyting). Phần 6 suy ra từ phần 5 và phần 1.

*7.* Ở đây $A \rightarrowtail X \times B$, và $[\![ \exists y \, \phi ]\!]$ là ảnh của $\pi A$, trong đó $\pi A$ là hợp thành $A \to X$. Cho $U \Vdash (\exists y \, \phi)(a)$. Theo phần 3 của @lem:etop-epi-stable, $U$ là ảnh của kéo lùi $e \colon V \to U$ của $\pi A$ theo $a$. Vậy $e$ là một toàn cấu. Mũi tên $V \to A \to X \times B$ có dạng $(a e, b)$, và nó phân tích qua $A$. Ngược lại, $a e$ phân tích qua ảnh của $\pi A$, và ta áp dụng phần 2 của @prop:intl-local.

*8.* Hình vuông có các cạnh $a \times 1_B$, $a$ và hai phép chiếu là một tích thớ. Theo @lem:intl-beck-chevalley, $a^{-1} \forall_\pi A = \forall_{\pi'} (a \times 1_B)^{-1} A$. Vật con này là toàn bộ $U$ khi và chỉ khi $\pi'^{-1}(U) = U \times B$ nằm dưới $(a \times 1_B)^{-1} A$, tức là khi $U \times B \Vdash \phi(a \pi_1, \pi_2)$. Nếu điều này đúng, thì với $p$ và $b$, phần 1 của @prop:intl-local theo $(p, b) \colon V \to U \times B$ cho $V \Vdash \phi(a p, b)$. Chiều ngược lại là trường hợp $V = U \times B$.
:::

Định lý có hai nhóm mục, như @fig:intl-clauses cho thấy. Các mục cho $\vee$ và $\exists$ cho phép một phủ: nhân chứng có thể chỉ tồn tại sau một toàn cấu. Các mục cho $\Rightarrow$, $\neg$ và $\forall$ xét mọi giai đoạn sau $p \colon V \to U$.

::: figure fig:intl-clauses {fig=f10-intl-clauses width=0.95}
Các mục của @thm:intl-kripke-joyal trong một bảng. Mỗi hàng cho một phép nối hoặc một lượng từ, điều kiện tại một giai đoạn $U$, và một hình vẽ nhỏ. Trong các hàng cho “hoặc” và “có”, giai đoạn được phủ bởi các giai đoạn sau mang một nhân chứng. Trong các hàng cho “kéo theo”, “không” và “với mọi”, nhiều giai đoạn sau $V$ có mũi tên đến $U$, và điều kiện xét từng giai đoạn đó. Chương trình vẽ bảng từ một danh sách tám mục và kiểm tra rằng mỗi hàng có một hình vẽ.
:::

## Site và tiền bó

Cho $\mathcal{E} = \mathsf{Sh}(\mathcal{C}, J)$ và cho $\mathbf{a}$ là phép bó hóa. Với một vật $c$ và một bó $X$, các mũi tên $\mathbf{a} \mathsf{y}(c) \to X$ chính là các mũi tên $\mathsf{y}(c) \to X$, theo @thm:shfs-sheafification, và đó là các phần tử của $X(c)$, theo bổ đề Yoneda (@thm:yon-lemma). Với $x \in X(c)$, viết $c \Vdash \phi(x)$ khi $\mathbf{a} \mathsf{y}(c)$ cưỡng bức $\phi$ tại mũi tên của $x$. Theo bổ đề Yoneda, điều này nói rằng $x \in [\![ \phi ]\!](c)$.

::: corollary cor:intl-site-forcing (Cưỡng bức trên một site) {lean="none: chương này không có liên kết với Lean"}
Trong $\mathsf{Sh}(\mathcal{C}, J)$, cho $x \in X(c)$, và cho $\phi$, $\psi$ là các công thức trong ngữ cảnh $\vec{x}$ với $[\![ \vec{x} ]\!] = X$.

1. $c \Vdash \bot(x)$ khi và chỉ khi sàng rỗng phủ $c$.
2. $c \Vdash (\phi \vee \psi)(x)$ khi và chỉ khi sàng gồm các $f \colon d \to c$ có $d \Vdash \phi(x \cdot f)$ hoặc $d \Vdash \psi(x \cdot f)$ phủ $c$.
3. $c \Vdash (\phi \Rightarrow \psi)(x)$ khi và chỉ khi với mỗi $f \colon d \to c$, từ $d \Vdash \phi(x \cdot f)$ suy ra $d \Vdash \psi(x \cdot f)$.
4. $c \Vdash (\exists y \colon B \, \phi)(x)$ khi và chỉ khi sàng gồm các $f \colon d \to c$ sao cho $d \Vdash \phi(x \cdot f, b)$ với một $b \in B(d)$ nào đó phủ $c$.
5. $c \Vdash (\forall y \colon B \, \phi)(x)$ khi và chỉ khi $d \Vdash \phi(x \cdot f, b)$ với mỗi $f \colon d \to c$ và mỗi $b \in B(d)$.

Phép hội và các công thức nguyên tử được đọc tại chính $c$. Với các tiền bó, nơi chỉ các sàng chứa $1_c$ là phủ, $\bot$ không đúng tại giai đoạn nào, còn $\vee$ và $\exists$ cần $\phi$, $\psi$ hoặc một nhân chứng tại chính $c$.
:::

::: proof
Các phép toán của @def:intl-interpretation được xác định bởi các tính chất của chúng: một đại số Heyting có đúng một phép kéo theo, và một phép liên hợp là duy nhất. Vậy Chương 3 tính được chúng. Theo @prop:shfs-subsheaves, bó con nhỏ nhất của $X$ là bao đóng của $\varnothing$, có một phần tử tại $c$ khi và chỉ khi sàng rỗng phủ $c$. Hợp của $A$ và $C$ là bao đóng của $A \cup C$, nên $x$ nằm trong nó khi sàng $\{ f : x \cdot f \in A \cup C \}$ phủ $c$. Phép kéo theo là phép kéo theo của các tiền bó (@prop:pshf-implication). Theo @prop:shfs-quantifiers, $\exists_\pi$ là bao đóng của ảnh, và $\forall_\pi$ được cho bởi công thức của $\forall_\phi$ trong đoạn văn trước @prop:shfs-quantifiers. Các giao và các công thức nguyên tử được lấy tại từng giai đoạn. Với các tiền bó, một sàng trên $c$ phủ trong tôpô nhỏ nhất khi và chỉ khi nó chứa $1_c$ (@ex:gtop-extremes).
:::

Cho $(W, \leq)$ là một tập sắp thứ tự bộ phận gồm các thế giới, trong đó $v \geq w$ nghĩa là $v$ là một thế giới sau. Lấy phạm trù có một mũi tên $v \to w$ khi $w \leq v$. Một tiền bó trên phạm trù đó gán cho mỗi thế giới một tập hợp, và cho mỗi thế giới sau một ánh xạ đi tới. Với các tiền bó trên phạm trù này, các mục của @cor:intl-site-forcing là các mục của ngữ nghĩa Kripke cho logic trực giác, mà F7 nghiên cứu ở @sec:cuho-kripke. Hàm `Forces` của gói `examples/F10/forcing` tính giá trị các mục trên một site hữu hạn.

```go file=examples/F10/forcing/formula.go region=clauses
// Forces reports whether the stage c forces phi, where env gives each free
// variable of phi an element at stage c.
func (M *Model) Forces(c int, env Env, phi *Formula) bool {
    C := M.C
    switch phi.Kind {
    case Top:
        return true
    case Bot: // the empty sieve covers c
        return M.J[c][0]
    case Eq:
        return env[phi.Args[0]].X == env[phi.Args[1]].X
    case Atom:
        xs := make([]int, len(phi.Args))
        for i, name := range phi.Args {
            xs[i] = env[name].X
        }
        return M.Rels[phi.Rel].In(c, xs)
    case And:
        return M.Forces(c, env, phi.L) && M.Forces(c, env, phi.R)
    case Or: // on a covering sieve, one of the two holds
        return M.covers(c, func(f int) bool {
            e := M.restrict(env, f)
            return M.Forces(C.Dom[f], e, phi.L) || M.Forces(C.Dom[f], e, phi.R)
        })
    case Imp: // at each later stage, L gives R
        for _, f := range C.Into(c) {
            e := M.restrict(env, f)
            if M.Forces(C.Dom[f], e, phi.L) && !M.Forces(C.Dom[f], e, phi.R) {
                return false
            }
        }
        return true
    case Exists: // on a covering sieve, a witness exists
        return M.covers(c, func(f int) bool {
            d := C.Dom[f]
            e := M.restrict(env, f)
            for b := 0; b < M.Sorts[phi.Sort].Size[d]; b++ {
                e[phi.Var] = Val{phi.Sort, b}
                if M.Forces(d, e, phi.L) {
                    return true
                }
            }
            return false
        })
    case Forall: // at each later stage, for each element
        for _, f := range C.Into(c) {
            d := C.Dom[f]
            e := M.restrict(env, f)
            for b := 0; b < M.Sorts[phi.Sort].Size[d]; b++ {
                e[phi.Var] = Val{phi.Sort, b}
                if !M.Forces(d, e, phi.L) {
                    return false
                }
            }
        }
        return true
    }
    panic(fmt.Sprintf("forcing: unknown kind %d", phi.Kind))
}
```

## Ví dụ

::: example ex:intl-or-cover (Một phép tuyển trên một phủ)
Trong $\mathsf{Sh}(\mathbb{R})$, cho $C_{< 1}$ và $C_{> 0}$ là các bó con của $C_{\mathbb{R}}$ gồm các hàm có giá trị nhỏ hơn $1$ và lớn hơn $0$. Cho $f \in C_{\mathbb{R}}(\mathbb{R})$ là $f(t) = t$. Công thức $x \in C_{< 1} \vee x \in C_{> 0}$ đúng tại $\mathbb{R}$ cho $f$, vì $(-\infty, 1)$ và $(0, \infty)$ phủ $\mathbb{R}$. Không vế nào đúng tại $\mathbb{R}$. @fig:intl-or vẽ phủ này.
:::

::: figure fig:intl-or {fig=f10-intl-or width=0.85}
Hàm $t$ trên đường thẳng, cùng hai tập mở $(-\infty, 1)$, nơi hàm nhỏ hơn $1$, và $(0, \infty)$, nơi hàm lớn hơn $0$. Hai tập này cùng nhau phủ đường thẳng, nên phép tuyển đúng trên cả đường thẳng. Chương trình kiểm tra rằng mỗi điểm mẫu của đường thẳng nằm trong một trong hai tập, và rằng không điều kiện nào đúng trên cả đường thẳng.
:::

::: example ex:intl-tree (Một phép kéo theo trên một cây)
Lấy tập sắp thứ tự bộ phận có một gốc $r$ và hai giai đoạn sau $u$ và $v$. Cho $P$ và $Q$ là các vật con của $1$ trong các tiền bó trên nó, với $P$ và $Q$ chỉ đúng tại $u$. Khi đó $P \Rightarrow Q$ đúng tại $r$: tại mỗi giai đoạn mà $P$ đúng, $Q$ cũng đúng. Nhưng $P$ không đúng tại $r$, và $\neg P$ cũng không đúng tại $r$, vì $P$ đúng tại giai đoạn sau $u$. @fig:intl-implies vẽ cây này với thêm một giai đoạn.
:::

::: figure fig:intl-implies {fig=f10-intl-implies width=0.8}
Một cây các giai đoạn, với gốc ở dưới và các giai đoạn sau ở trên. Mỗi nút ghi các công thức trong số $P$ và $Q$ đúng tại đó. Công thức $P \Rightarrow Q$ đúng tại gốc, vì $Q$ đúng tại mỗi nút mà $P$ đúng, còn $\neg P$ không đúng tại gốc. Chương trình tính giá trị cả hai công thức tại mỗi nút theo mục cho phép kéo theo, và kiểm tra rằng các tập nút đúng là đóng lên trên.
:::

::: example ex:intl-square-roots (Căn bậc hai chỉ tồn tại địa phương)
Cho $X = \mathbb{C} \setminus \{ 0 \}$, và cho $G = C(-, \mathbb{C}^\times)$ là bó các hàm liên tục không có không điểm, một nhóm với phép nhân. Câu $\forall x \colon G \, \exists y \colon G \; y y = x$ là hằng đúng trong $\mathsf{Sh}(X)$.

Cho $f \in G(V)$ và $t_0 \in V$. Cho $W$ là tập mở gồm các $t \in V$ có $\lvert f(t) - f(t_0) \rvert < \lvert f(t_0) \rvert$. Trên $W$, giá trị $f(t) / f(t_0)$ nằm trong nửa mặt phẳng phải. Cho $y(t) = \lambda \sqrt{f(t)/f(t_0)}$, với căn bậc hai chính và $\lambda^2 = f(t_0)$. Khi đó $y y = f$ trên $W$. Các tập $W$ này phủ $V$, nên phần 4 của @cor:intl-site-forcing cho khẳng định.

Nhưng phần tử toàn cục $z \in G(X)$, tức là phép bao hàm, không có căn bậc hai trên $X$. Giả sử $y y = z$ trên $X$, và cho $h(s) = y(e^{i s}) e^{- i s / 2}$ với $s \in [0, 2 \pi]$. Khi đó $h$ liên tục và $h(s)^2 = 1$, nên $h$ là hằng. Nhưng $h(2 \pi) = - y(1) = - h(0)$, và $h(0) \neq 0$. Vậy nhân chứng của “có $y$” tồn tại trên một phủ mà không tồn tại trên $X$, như với lôgarit của @ex:shfs-exp.
:::

::: example ex:intl-loops (Một khuyên, và một khuyên tại mỗi đỉnh)
Với các đồ thị, các giai đoạn là $V$ và $E$, và các mũi tên vào $E$ là $1_E$, $s$ và $t$. Cho $P$ là một đồ thị, và cho $L \subseteq P$ là đồ thị con gồm các khuyên cùng các đỉnh của chúng.

1. “$\exists x \colon P \, \top$” đúng tại $V$ khi và chỉ khi $P$ có một đỉnh, và đúng tại $E$ khi và chỉ khi $P$ có một cạnh. Nó là hằng đúng khi và chỉ khi $P$ có một cạnh.
2. “$\exists x \colon P \; x \in L$” là hằng đúng khi và chỉ khi $P$ có một khuyên, tức là một phần tử toàn cục $1 \to P$.
3. “$\forall x \colon P \; x \in L$” đúng tại $V$ khi mỗi đỉnh có một khuyên. Tại $E$ nó đòi hỏi nhiều hơn, vì mục cho $\forall$ cũng xét theo $s$ và $t$: mỗi cạnh phải là một khuyên, và mỗi đỉnh phải có một khuyên.

Vậy đồ thị có một cạnh từ $a$ đến $b$ thỏa mãn 1 và không có phần tử toàn cục. Đồ thị có các đỉnh $u$, $v$, một khuyên tại mỗi đỉnh và một cạnh từ $u$ đến $v$ thỏa mãn 3 tại $V$ nhưng không thỏa mãn 3 tại $E$. Các phép thử của gói kiểm tra cả hai đồ thị.
:::

::: example ex:intl-chain-double-negation (Phủ định kép trên một xích)
Cho $n \geq 2$, và cho xích có các giai đoạn $0 < 1 < \dots < n - 1$, với một mũi tên $d \to c$ khi $d \leq c$. Giai đoạn $n - 1$ là giai đoạn đầu tiên và $0$ là giai đoạn cuối cùng. Tiền bó $\mathsf{y}(0)$ có một phần tử tại giai đoạn $0$ và không có phần tử nào tại các giai đoạn khác. Vậy “$\exists x \colon \mathsf{y}(0) \, \top$” chỉ đúng tại $0$. Khi đó $\neg \exists x \, \top$ không đúng tại giai đoạn nào, vì mỗi giai đoạn có giai đoạn sau $0$. Do đó $\neg \neg \exists x \, \top$ đúng tại mỗi giai đoạn và là hằng đúng, còn “có $x$” thì không. Với $n = 4$, gói tìm được các tập giai đoạn này.
:::

::: pitfall
Mục cho “hoặc” không nói rằng $\phi$ đúng tại $U$ hoặc $\psi$ đúng tại $U$. Trên một site có một phủ, nó đòi hỏi một trong hai công thức đúng trên mỗi mảnh, như trong @ex:intl-or-cover. Với các tiền bó, mục cho “hoặc” là mục của các tập hợp. Ngay cả khi đó, “kéo theo” và “không” vẫn xét mọi giai đoạn sau, nên $\phi \vee \neg \phi$ có thể không đúng.
:::

::: check chk:intl-kripke-joyal
1. Dùng phần 7 của @thm:intl-kripke-joyal để chỉ ra rằng câu $\exists x \colon X \, \top$ là hằng đúng khi và chỉ khi $X \to 1$ là một toàn cấu.
2. Trong @ex:intl-tree, $\neg \neg P$ đúng tại những giai đoạn nào?
3. Trong $\mathsf{Sh}(X)$ với một không gian $X$, cho câu $\phi$ có giá trị chân lý $A$, một tập mở. Chỉ ra rằng $\neg \phi$ có giá trị chân lý $\operatorname{int}(X \setminus A)$.
:::
