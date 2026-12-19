---
title: Mô hình Kripke
source: content/F7-type-theory/03-curry-howard/06-cuho-kripke.md
source_hash: "833598ac"
translator: agent
reviewed_by: ""
---

Một cuộc tìm kiếm hạng thức chỉ ra rằng một công thức không có $\vee$ không có chứng minh. Với mọi công thức có một phương pháp thứ hai, phương pháp đóng vai trò đối với logic trực giác như các bảng chân trị đối với logic cổ điển: một công thức không có chứng minh trực giác bị bác bỏ bởi một mô hình hữu hạn thuộc một loại mới. Kripke đưa ra các mô hình này năm 1965 [@kripke1965]. Mục này định nghĩa chúng, chứng minh rằng chúng đúng đắn và đầy đủ đối với logic mệnh đề trực giác, và cho một chương trình tìm một phản mô hình.

## Thế giới và quan hệ cưỡng bức

Hãy nghĩ về một thế giới như một trạng thái hiểu biết, tại một giai đoạn nghiên cứu. Tại mỗi giai đoạn một số sự kiện nguyên tử đã được xác lập, và việc nghiên cứu có thể đi tiếp tới các giai đoạn sau, tại đó biết được nhiều hơn. Một sự kiện đã được xác lập thì vẫn được xác lập, nhưng một sự kiện chưa được xác lập bây giờ có thể được xác lập sau này, và các hướng nghiên cứu khác nhau có thể xác lập các sự kiện khác nhau.

::: definition def:cuho-kripke (Mô hình Kripke)
Một **mô hình Kripke** $K = (W, \leq, V)$ là một tập khác rỗng $W$ các thế giới với một thứ tự bộ phận $\leq$ và một ánh xạ $V$ gán cho mỗi thế giới $w$ một tập $V(w)$ các biến, sao cho $w \leq v$ kéo theo $V(w) \subseteq V(v)$. Mô hình là hữu hạn nếu $W$ hữu hạn. Nếu $w \leq v$, ta nói rằng $v$ ở trên $w$.
:::

::: definition def:cuho-forcing (Quan hệ cưỡng bức)
Trong một mô hình Kripke, quan hệ $w \Vdash A$, đọc là “$w$ cưỡng bức $A$”, được định nghĩa bằng quy nạp theo $A$:

1. $w \Vdash p$ nếu $p \in V(w)$, và $w \Vdash \bot$ không bao giờ đúng;
2. $w \Vdash A \wedge B$ nếu $w \Vdash A$ và $w \Vdash B$;
3. $w \Vdash A \vee B$ nếu $w \Vdash A$ hoặc $w \Vdash B$;
4. $w \Vdash A \to B$ nếu với mọi $v \geq w$ có $v \Vdash A$, cũng có $v \Vdash B$.

Ta viết $w \nVdash A$ nếu $w$ không cưỡng bức $A$, và $w \Vdash \Gamma$ nếu $w$ cưỡng bức mỗi công thức của $\Gamma$.
:::

Chỉ mệnh đề 4 nhìn sang các thế giới khác. Nó đọc mệnh đề BHK cho phép kéo theo theo ngôn ngữ của hiểu biết: $A \to B$ được xác lập tại $w$ khi tại mỗi giai đoạn sau mà $A$ được xác lập thì $B$ cũng vậy. Với một phủ định, $w \Vdash \neg A$ nếu không thế giới nào ở trên $w$ cưỡng bức $A$: $\neg A$ được xác lập khi $A$ không bao giờ có thể được xác lập. Một mô hình có một thế giới là một phép gán giá trị của F2, và trong nó quan hệ cưỡng bức là chân lý.

::: lemma lem:cuho-persistence (Tính bền vững)
Nếu $w \Vdash A$ và $w \leq v$, thì $v \Vdash A$.
:::

::: proof
Bằng quy nạp theo $A$. Với một biến đây là điều kiện đặt lên $V$, và với $\bot$ không có gì phải chỉ ra. Các trường hợp $\wedge$ và $\vee$ suy ra từ giả thiết quy nạp. Nếu $w \Vdash A \to B$ và $w \leq v$, thì mỗi $u \geq v$ cũng $\geq w$ theo tính bắc cầu, nên mỗi $u \geq v$ cưỡng bức $A$ đều cưỡng bức $B$.
:::

## Một mô hình bác bỏ luật bài trung

Lấy hai thế giới $w_0 \leq w_1$, với $V(w_0) = \emptyset$ và $V(w_1) = \{p\}$. Tại $w_0$ sự kiện $p$ chưa được xác lập, nhưng sẽ được. Khi đó $w_0 \nVdash p$, và $w_0 \nVdash \neg p$ vì $w_1 \Vdash p$. Vậy $w_0 \nVdash p \vee \neg p$. Trong cùng mô hình đó, không thế giới nào cưỡng bức $\neg p$, nên $w_0 \Vdash \neg\neg p$; vì $w_0 \nVdash p$, nên $w_0 \nVdash \neg\neg p \to p$. Với luật Peirce, $w_0 \nVdash p \to q$ vì $w_1 \Vdash p$ và $w_1 \nVdash q$, và $w_1 \Vdash p$; nên cả hai thế giới đều cưỡng bức $(p \to q) \to p$, và $w_0$ không cưỡng bức $p$. @fig:cuho-kripke vẽ mô hình này cùng với hai mô hình khác.

::: figure fig:cuho-kripke {fig=f7-cuho-kripke width=1.0}
Ba mô hình Kripke, vẽ với thứ tự đi lên. Mỗi thế giới cho thấy các biến của nó, và các công thức dưới mỗi mô hình không được cưỡng bức tại gốc của nó. Trái: $w_0 \leq w_1$ với $p$ tại $w_1$, mô hình này bác bỏ $p \vee \neg p$, $\neg\neg p \to p$ và luật Peirce. Giữa: một gốc $w_0$ với hai thế giới ở trên nó, $p$ tại một thế giới và không có gì tại thế giới kia, mô hình này bác bỏ $\neg p \vee \neg\neg p$: gốc không cưỡng bức $\neg p$, vì thế giới bên trái, và cũng không cưỡng bức $\neg\neg p$, vì thế giới bên phải. Phải: một gốc với $p$ và $q$ tại một thế giới ở trên nó và $p$ và $r$ tại thế giới kia, mô hình này bác bỏ $(p \to q \vee r) \to (p \to q) \vee (p \to r)$.
:::

## Tính đúng đắn

::: proposition prop:cuho-kripke-sound (Tính đúng đắn)
Nếu $\Gamma \vdash_{\mathrm{i}} A$, thì trong mọi mô hình Kripke mọi thế giới $w$ có $w \Vdash \Gamma$ đều cưỡng bức $A$. Nói riêng, nếu một thế giới nào đó của một mô hình nào đó không cưỡng bức $A$, thì $\nvdash_{\mathrm{i}} A$.
:::

::: proof
Bằng quy nạp theo một phép suy dẫn trực giác của $A$ có các giả thiết mở nằm trong $\Gamma$, cho mọi $\Gamma$ và $w$ cùng một lúc. Một giả thiết nằm trong $\Gamma$, nên $w$ cưỡng bức nó. Các quy tắc cho $\wedge$ và ${\vee}\mathrm{I}$ suy ra từ các mệnh đề 2 và 3. Với ${\to}\mathrm{E}$, $w \Vdash B \to A$ và $w \Vdash B$ cho $w \Vdash A$, với $v = w$ trong mệnh đề 4. Với ${\to}\mathrm{I}$, với kết luận $A = B \to C$, phép suy dẫn của $C$ có các giả thiết mở nằm trong $\Gamma \cup \{B\}$; lấy $v \geq w$ với $v \Vdash B$. Theo tính bền vững $v \Vdash \Gamma$, nên giả thiết quy nạp tại $v$ cho $v \Vdash C$, và vì thế $w \Vdash B \to C$. Với ${\vee}\mathrm{E}$, $w \Vdash B \vee C$ cho $w \Vdash B$ hoặc $w \Vdash C$, và giả thiết quy nạp cho phép suy dẫn của nhánh tương ứng, với $\Gamma \cup \{B\}$ hoặc $\Gamma \cup \{C\}$, cho $w \Vdash A$. Với ${\bot}\mathrm{E}$, tiền đề sẽ cho $w \Vdash \bot$, điều không bao giờ đúng, nên trường hợp này không xảy ra.
:::

Quy tắc RAA không đúng đắn đối với các mô hình Kripke: mô hình ở trên cưỡng bức $\neg\neg p$ tại $w_0$, nhưng không cưỡng bức $p$. Vậy chứng minh gãy tại RAA, như nó phải thế.

## Tìm một phản mô hình

Chương trình thử mọi mô hình nhỏ. Nó lấy các thứ tự là các cây có gốc $w_0$, điều này là đủ theo @exr:cuho-unravel, và nó lấy $V$ được cho bởi một tập thế giới đóng lên trên cho mỗi biến.

::: algorithm alg:cuho-kripke (Tìm một phản mô hình)
Đầu vào: một công thức $A$ và một số $m$. Đầu ra: một mô hình Kripke có thứ tự là một cây với nhiều nhất $m$ thế giới và gốc của nó không cưỡng bức $A$, với ít thế giới nhất có thể, hoặc câu trả lời rằng không có mô hình nào cỡ đó.

1. Với $n = 1, 2, \dots, m$:
2. Với mỗi cây trên các thế giới $w_0, \dots, w_{n-1}$, cho bởi một cha $w_j$ với $j < i$ cho mỗi $w_i$ với $i \geq 1$:
3. Với mỗi cách chọn một tập thế giới đóng lên trên cho mỗi biến của $A$, đặt $V(w)$ là tập các biến mà tập của chúng chứa $w$. Nếu $w_0 \nVdash A$, trả về mô hình.
4. Trả về rằng không có mô hình nào.
:::

```go file=examples/F7/cuho/kripke.go region=cuho-forces
// Forces reports whether the world w forces a: a variable by Val, never ⊥, A ∧ B and A ∨ B part by part at w, and
// A → B when every world v ≥ w that forces A forces B.
func (k *Model) Forces(w int, a *Prop) bool {
    switch a.Kind {
    case Atom:
        return k.Val[w][a.Name]
    case Bot:
        return false
    case And:
        return k.Forces(w, a.A) && k.Forces(w, a.B)
    case Or:
        return k.Forces(w, a.A) || k.Forces(w, a.B)
    }
    for v := w; v < k.N; v++ {
        if k.Le[w][v] && k.Forces(v, a.A) && !k.Forces(v, a.B) {
            return false
        }
    }
    return true
}
```

```go file=examples/F7/cuho/kripke.go region=cuho-kripke
// Countermodel searches the Kripke models whose order is a tree with at most max worlds, fewest worlds first, for
// one whose root does not force a. It gives nil if there is none of that size.
func Countermodel(a *Prop, max int) *Model {
    atoms := Atoms(a)
    for n := 1; n <= max; n++ {
        parent := make([]int, n)
        var found *Model
        var trees func(w int) bool
        trees = func(w int) bool {
            if w == n {
                k := &Model{N: n, Le: tree(parent)}
                found = valuations(k, atoms, a)
                return found != nil
            }
            for p := 0; p < w; p++ {
                parent[w] = p
                if trees(w + 1) {
                    return true
                }
            }
            return false
        }
        if trees(1) {
            return found
        }
    }
    return nil
}

// valuations tries each choice of an up-closed set of worlds for each variable.
func valuations(k *Model, atoms []string, a *Prop) *Model {
    var ups []int
    for s := 0; s < 1<<k.N; s++ {
        up := true
        for w := 0; w < k.N && up; w++ {
            for v := 0; v < k.N; v++ {
                if s>>w&1 == 1 && k.Le[w][v] && s>>v&1 == 0 {
                    up = false
                }
            }
        }
        if up {
            ups = append(ups, s)
        }
    }
    choice := make([]int, len(atoms))
    var try func(i int) bool
    try = func(i int) bool {
        if i == len(atoms) {
            k.Val = make([]map[string]bool, k.N)
            for w := 0; w < k.N; w++ {
                k.Val[w] = map[string]bool{}
                for j, x := range atoms {
                    if choice[j]>>w&1 == 1 {
                        k.Val[w][x] = true
                    }
                }
            }
            return !k.Forces(0, a)
        }
        for _, s := range ups {
            choice[i] = s
            if try(i + 1) {
                return true
            }
        }
        return false
    }
    if try(0) {
        return k
    }
    return nil
}
```

Các thế giới được đánh số để một thế giới đứng sau các thế giới ở dưới nó, và vì thế `Forces` chỉ cần nhìn vào các thế giới có số lớn hơn. Mô hình in mỗi thế giới cùng với các thế giới ngay dưới nó và các biến của nó. `ExampleCountermodel` cho ba mô hình của @fig:cuho-kripke, cho luật Peirce, cho $\neg p \vee \neg\neg p$ và cho $(p \to q \vee r) \to (p \to q) \vee (p \to r)$:

```text
w0 {}; w1 > w0 {p}
w0 {}; w1 > w0 {p}; w2 > w0 {}
w0 {}; w1 > w0 {p q}; w2 > w0 {p r}
```

Các mô hình có một thế giới là các phép gán giá trị, nên một công thức mà chương trình bác bỏ bằng một thế giới không phải là một hằng đúng cổ điển. Phép thử `TestInhabitOrCountermodel` chạy cuộc tìm kiếm của @sec:cuho-inhabitation và chương trình này trên 3000 công thức ngẫu nhiên không có $\vee$ trên các biến $p$ và $q$, và kiểm tra rằng mỗi công thức có đúng một trong hai thứ, một hạng thức hoặc một phản mô hình có nhiều nhất bốn thế giới: 715 công thức có một hạng thức và 2285 công thức có một phản mô hình. Phép thử không chứng minh điều gì về các công thức khác; định lý tiếp theo làm điều đó.

## Tính đầy đủ

::: theorem thm:cuho-kripke-complete (Tính đầy đủ đối với các mô hình Kripke hữu hạn)
Nếu $\nvdash_{\mathrm{i}} A$, thì một mô hình Kripke hữu hạn nào đó có một thế giới không cưỡng bức $A$. Có thể lấy mô hình có nhiều nhất $2^{s}$ thế giới, trong đó $s$ là số công thức trong $\operatorname{Sub}(A)$.
:::

Chứng minh dựng một mô hình từ các công thức của $S = \operatorname{Sub}(A)$. Nó dùng phép làm yếu và phép cắt cho các phép suy dẫn trực giác: nếu $\Gamma \vdash_{\mathrm{i}} B$ và $\Gamma \subseteq \Delta$ thì $\Delta \vdash_{\mathrm{i}} B$, và nếu $\Gamma \vdash_{\mathrm{i}} B$ và $\Gamma \cup \{B\} \vdash_{\mathrm{i}} C$ thì $\Gamma \vdash_{\mathrm{i}} C$. Các chứng minh của @prop:pnd-weakening và @prop:pnd-cut trong F2 không dùng RAA, nên chúng đúng cho $\vdash_{\mathrm{i}}$.

Gọi một tập $w \subseteq S$ là một *lý thuyết nguyên tố* của $S$ nếu nó đóng (nếu $B \in S$ và $w \vdash_{\mathrm{i}} B$, thì $B \in w$), phi mâu thuẫn ($w \nvdash_{\mathrm{i}} \bot$), và nguyên tố (nếu $B \vee C \in w$, thì $B \in w$ hoặc $C \in w$). *Mô hình chính tắc* của $A$ có các lý thuyết nguyên tố của $S$ làm các thế giới, quan hệ bao hàm làm thứ tự, và các biến của $w$ làm $V(w)$.

::: lemma lem:cuho-prime (Mở rộng nguyên tố)
Cho $\Delta \subseteq S$ và $C \in S$ với $\Delta \nvdash_{\mathrm{i}} C$. Khi đó có một lý thuyết nguyên tố $w \supseteq \Delta$ của $S$ với $w \nvdash_{\mathrm{i}} C$.
:::

::: proof
Trong số các tập $v$ với $\Delta \subseteq v \subseteq S$ và $v \nvdash_{\mathrm{i}} C$, mà $\Delta$ là một tập như thế, lấy một tập lớn nhất, $w$; có một tập như thế, vì $S$ hữu hạn. Nó đóng: nếu $w \vdash_{\mathrm{i}} B$ với $B \in S$ và $B \notin w$, thì $w \cup \{B\} \vdash_{\mathrm{i}} C$ vì $w$ lớn nhất, và phép cắt cho $w \vdash_{\mathrm{i}} C$, điều này sai. Nó phi mâu thuẫn: nếu $w \vdash_{\mathrm{i}} \bot$, thì $w \vdash_{\mathrm{i}} C$ theo ${\bot}\mathrm{E}$. Nó nguyên tố: nếu $B \vee B' \in w$ với $B \notin w$ và $B' \notin w$, thì $w \cup \{B\} \vdash_{\mathrm{i}} C$ và $w \cup \{B'\} \vdash_{\mathrm{i}} C$ vì $w$ lớn nhất, và ${\vee}\mathrm{E}$ cho $w \vdash_{\mathrm{i}} C$.
:::

::: lemma lem:cuho-truth (Bổ đề chân lý)
Trong mô hình chính tắc của $A$, với mỗi lý thuyết nguyên tố $w$ và mỗi $B \in S$: $w \Vdash B$ khi và chỉ khi $B \in w$.
:::

::: proof
Bằng quy nạp theo $B$. Với một biến đây là định nghĩa của $V$. Với $\bot$: không thế giới nào cưỡng bức $\bot$, và $\bot \notin w$ vì $w$ phi mâu thuẫn. Với $B \wedge C$: vì $w$ đóng và $B$ và $C$ nằm trong $S$, các quy tắc ${\wedge}\mathrm{E}$ và ${\wedge}\mathrm{I}$ cho rằng $B \wedge C \in w$ khi và chỉ khi $B \in w$ và $C \in w$, và giả thiết quy nạp áp dụng được. Với $B \vee C$: nếu $B \vee C \in w$, thì $B \in w$ hoặc $C \in w$ vì $w$ nguyên tố; nếu $B \in w$, thì $w \vdash_{\mathrm{i}} B \vee C$ theo ${\vee}\mathrm{I}$, nên $B \vee C \in w$, và tương tự cho $C$.

Với $B \to C$, trước hết cho $B \to C \in w$, và cho $v \supseteq w$ là một lý thuyết nguyên tố với $v \Vdash B$. Khi đó $B \in v$ theo giả thiết quy nạp, và $B \to C \in v$, nên $v \vdash_{\mathrm{i}} C$ theo ${\to}\mathrm{E}$ và $C \in v$. Theo giả thiết quy nạp, $v \Vdash C$. Vậy $w \Vdash B \to C$. Bây giờ cho $B \to C \notin w$. Vì $w$ đóng, $w \nvdash_{\mathrm{i}} B \to C$, và vì thế $w \cup \{B\} \nvdash_{\mathrm{i}} C$, vì nếu không thì ${\to}\mathrm{I}$ sẽ cho $w \vdash_{\mathrm{i}} B \to C$. Theo @lem:cuho-prime có một lý thuyết nguyên tố $v \supseteq w \cup \{B\}$ với $v \nvdash_{\mathrm{i}} C$, nên $C \notin v$. Theo giả thiết quy nạp $v \Vdash B$ và $v \nVdash C$, và $v \geq w$. Vậy $w \nVdash B \to C$.
:::

::: proof
Của @thm:cuho-kripke-complete. Mô hình chính tắc là một mô hình Kripke: quan hệ bao hàm là một thứ tự bộ phận, và $w \subseteq v$ cho $V(w) \subseteq V(v)$. Nó có nhiều nhất $2^{s}$ thế giới. Nếu $\nvdash_{\mathrm{i}} A$, thì @lem:cuho-prime với $\Delta = \emptyset$ và $C = A$ cho một lý thuyết nguyên tố $w$ với $A \notin w$, và theo @lem:cuho-truth, $w \nVdash A$.
:::

Hàm `Canonical` dựng mô hình chính tắc của một công thức không có $\vee$, mà với nó mọi tập đóng và phi mâu thuẫn đều nguyên tố. Nó quyết định $w \vdash_{\mathrm{i}} B$ bằng cuộc tìm kiếm của @sec:cuho-inhabitation trên công thức $w_1 \to \cdots \to w_k \to B$, trong đó $w_1, \dots, w_k$ là các công thức của $w$. `ExampleCanonical` dựng nó cho $\neg\neg p \to p$, có các công thức con là $\neg\neg p \to p$, $\neg\neg p$, $\neg p$, $p$ và $\bot$, và in mỗi thế giới cùng với câu trả lời của nó cho câu hỏi nó có cưỡng bức $\neg\neg p \to p$ không:

```text
w0 = {}  false
w1 = {¬¬p → p}  true
w2 = {¬¬p}  false
w3 = {¬¬p → p, ¬p}  true
w4 = {¬¬p → p, ¬¬p, p}  true
w0 {}; w1 > w0 {}; w2 > w0 {}; w3 > w1 {}; w4 > w1, w2 {p}
```

Phép thử `TestCanonical` kiểm tra bổ đề chân lý trên các mô hình chính tắc của các công thức ngẫu nhiên có nhiều nhất bảy công thức con, và kiểm tra rằng có một thế giới không cưỡng bức công thức đúng khi cuộc tìm kiếm không tìm thấy hạng thức nào. @fig:cuho-canonical vẽ mô hình. Thế giới $w_2$ biết $\neg\neg p$ nhưng không biết $p$, và $w_4$ ở trên nó biết $p$; nên $w_2$ không cưỡng bức $\neg\neg p \to p$, và $w_0$ ở dưới nó cũng không. Đây lại là phản mô hình hai thế giới, nằm bên trong một mô hình lớn hơn.

::: figure fig:cuho-canonical {fig=f7-cuho-canonical width=0.8}
Mô hình chính tắc của $\neg\neg p \to p$. Mỗi thế giới là một lý thuyết nguyên tố của năm công thức con, vẽ thành một hộp chứa các công thức của nó, và một đoạn thẳng nối hai thế giới khi thế giới dưới là một tập con của thế giới trên mà không có thế giới nào ở giữa. Các thế giới không cưỡng bức $\neg\neg p \to p$, $w_0$ và $w_2$, được đánh dấu. Chỉ $w_4$ chứa $p$.
:::

Định lý cho một phương pháp quyết định thứ hai, dùng được cho mọi công thức. Để quyết định $\vdash_{\mathrm{i}} A$, kiểm tra $A$ tại các thế giới của hữu hạn mô hình Kripke có nhiều nhất $2^{s}$ thế giới, sai khác tên của các thế giới: $A$ suy dẫn được khi và chỉ khi mọi thế giới như thế đều cưỡng bức nó, theo tính đúng đắn và tính đầy đủ. Cuộc tìm kiếm của @alg:cuho-kripke không làm điều này với $m = 2^{s}$: nó chỉ nhìn vào các cây, và cây mà @exr:cuho-unravel tạo ra từ một mô hình có $2^{s}$ thế giới có thể có nhiều thế giới hơn rất nhiều. Mô hình chính tắc tránh được cuộc tìm kiếm: theo chứng minh của định lý, $A$ suy dẫn được khi và chỉ khi mọi thế giới của mô hình chính tắc của $A$ đều cưỡng bức $A$. Cả hai phương pháp có thể mất thời gian mũ, và theo @thm:cuho-statman không phương pháp nào mất thời gian đa thức trên mọi công thức trừ khi câu hỏi mở đứng sau định lý đó có một câu trả lời bất ngờ.

Các mô hình cho một chứng minh thứ hai, bên cạnh chứng minh từ tính chất tuyển (@prop:cuho-disjunction), của một sự kiện mà F2 đã chứng minh bằng bảng: $\nvdash_{\mathrm{i}} p \vee \neg p$. Chứng minh bằng mô hình ngắn hơn, và @exr:cuho-glue cho một chứng minh của chính tính chất tuyển bằng các mô hình.

::: check chk:cuho-kripke
1. Trong mô hình hai thế giới với $p$ chỉ tại $w_1$, những thế giới nào cưỡng bức $\neg p$, $\neg\neg p$ và $p \to \neg\neg p$?
2. Tìm một mô hình bác bỏ $(\neg q \to \neg p) \to p \to q$, và nói tại sao nó bác bỏ.
3. Tại sao một mô hình có một thế giới không bao giờ bác bỏ một hằng đúng cổ điển?
:::
