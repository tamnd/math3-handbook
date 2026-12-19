---
title: Bài toán cư trú
source: content/F7-type-theory/03-curry-howard/05-cuho-inhabitation.md
source_hash: "7da8272b"
translator: agent
reviewed_by: ""
---

Theo @thm:cuho-curry-howard, một công thức suy dẫn được trong logic trực giác khi và chỉ khi, xem như một kiểu, nó có một hạng thức đóng. Mục này đặt câu hỏi thứ hai một cách trực tiếp: cho một kiểu, tìm một hạng thức đóng hoặc chỉ ra rằng không có hạng thức nào. Với các công thức không có $\vee$ một cuộc tìm kiếm qua các hạng thức chuẩn tắc trả lời câu hỏi này, và cây tìm kiếm thất bại giải thích tại sao một công thức như luật Peirce không có chứng minh.

## Bài toán

Một kiểu $A$ là *có cư dân* nếu có một hạng thức đóng $M$ với $\vdash M : A$, và $M$ là một cư dân của $A$. **Bài toán cư trú** hỏi, với một kiểu cho trước, xem nó có cư dân hay không. Nó là bài toán kiểm tra kiểu của Chương 2 lật ngược lại: ở đó hạng thức được cho và kiểu được tìm, còn ở đây kiểu được cho và một hạng thức được tìm. Qua sự tương ứng nó là bài toán quyết định $\vdash_{\mathrm{i}} A$, bài toán chứng minh được của logic trực giác.

Cuộc tìm kiếm có hai sự kiện để dựa vào. Theo @thm:cuho-normalization, nếu $A$ có cư dân thì nó có một cư dân chuẩn tắc, nên cuộc tìm kiếm chỉ cần nhìn vào các hạng thức chuẩn tắc. Và theo @thm:cuho-subformula, mọi kiểu trong một cư dân chuẩn tắc của $A$ đều là công thức con của $A$, nên cuộc tìm kiếm chỉ thấy hữu hạn công thức của $\operatorname{Sub}(A)$. Trong mục này các công thức không có $\vee$; @sec:cuho-kripke xử lý mọi công thức.

## Mục tiêu và cuộc tìm kiếm

Cuộc tìm kiếm làm việc trên các mục tiêu. Một *mục tiêu* $\Gamma \vdash A$ là một tập $\Gamma$ các công thức và một công thức $A$, và nó đòi một hạng thức của $A$ trong một ngữ cảnh có một biến cho mỗi công thức của $\Gamma$. Chỉ tập các công thức là quan trọng: hai biến có cùng công thức có thể được dùng ở cùng các chỗ.

Hình dạng của một hạng thức chuẩn tắc (@lem:cuho-normal-shape) nói một mục tiêu có thể được đáp ứng như thế nào. Nếu $A = B \to C$, hạng thức có thể lấy là $\lambda x{:}B.N$, và mục tiêu trở thành $\Gamma, B \vdash C$. Nếu $A = B \wedge C$, hạng thức có thể lấy là một cặp, và có hai mục tiêu $\Gamma \vdash B$ và $\Gamma \vdash C$. Nếu $A$ là một biến hoặc $\bot$, hạng thức là một xương sống $x\,E_1 \cdots E_k$, hoặc abort của một xương sống của $\bot$. Đầu $x$ có một kiểu $H$ trong $\Gamma$, và các phép loại bỏ $E_1, \dots, E_k$ đi theo một *đường đi* trong $H$: tại một phép kéo theo $D \to D'$ đường đi đi tới $D'$ và đòi một đối số của $D$, và tại một phép hội $D \wedge D'$ nó đi tới $D$ bằng $\operatorname{fst}$ hoặc tới $D'$ bằng $\operatorname{snd}$. Đường đi phải kết thúc tại chính $A$, hoặc tại $\bot$ nếu $A$ không phải là $\bot$. Các đối số trở thành các mục tiêu mới với cùng $\Gamma$.

Việc hạng thức “có thể lấy là” một $\lambda$ hoặc một cặp khi $A$ là một phép kéo theo hoặc một phép hội là một khẳng định, vì một hạng thức chuẩn tắc của $B \to C$ cũng có thể là một xương sống. Chứng minh của @thm:cuho-inhabitation-decidable dưới đây chỉ ra rằng không mất gì cả.

::: algorithm alg:cuho-inhabit (Tìm một cư dân)
Đầu vào: một công thức $A$ không có $\vee$. Đầu ra: một hạng thức chuẩn tắc đóng của $A$, hoặc câu trả lời rằng không có hạng thức nào, và cây tìm kiếm.

1. Tìm kiếm mục tiêu $\vdash A$ với danh sách rỗng các mục tiêu ở trên nó. Để tìm kiếm một mục tiêu $\Gamma \vdash A$:
2. Nếu mục tiêu nằm trong danh sách các mục tiêu ở trên nó, thất bại.
3. Nếu $A = B \to C$, tìm kiếm $\Gamma, B \vdash C$ với một biến mới $x$ cho $B$; nếu nó cho $N$, trả về $\lambda x{:}B.N$.
4. Nếu $A = B \wedge C$, tìm kiếm $\Gamma \vdash B$ và $\Gamma \vdash C$; nếu chúng cho $N_1$ và $N_2$, trả về $\langle N_1, N_2 \rangle$.
5. Nếu $A$ là một biến hoặc $\bot$: với mỗi biến $x$ của $\Gamma$, biến mới nhất trước, và mỗi đường đi trong kiểu của nó kết thúc tại $A$, hoặc tại $\bot$ khi $A \neq \bot$, tìm kiếm các mục tiêu $\Gamma \vdash D$ của các đối số của đường đi. Nếu tất cả chúng đều cho hạng thức, trả về xương sống, với một abort bao quanh nếu đường đi kết thúc tại $\bot \neq A$.
6. Nếu không trường hợp nào cho một hạng thức, thất bại.

Trong các bước 3 tới 5, mục tiêu $\Gamma \vdash A$ được thêm vào danh sách các mục tiêu ở trên cho các cuộc tìm kiếm mà nó khởi động.
:::

```go file=examples/F7/cuho/inhabit.go region=cuho-inhabit
// Inhabit searches for a closed term of the type a, a formula built with →, ∧ and ⊥. It gives the term, or nil if
// there is none, and the search tree. A goal Γ ⊢ A → B becomes Γ, x : A ⊢ B, and Γ ⊢ A ∧ B becomes two goals. For
// a goal Γ ⊢ p with p a variable or ⊥, each y : H of Γ is tried with each way of eliminating H down to p, or down
// to ⊥ followed by abort, the latest y first, and the arguments become goals in the same Γ. A goal that is already
// on the path from the root fails.
func Inhabit(a *Prop) (*Term, *Node, error) {
    for _, b := range Subformulas(a) {
        if b.Kind == Or {
            return nil, nil, fmt.Errorf("the search is for formulas without ∨")
        }
    }
    onPath := map[string]bool{}
    var search func(g Context, a *Prop) (*Term, *Node)
    search = func(g Context, a *Prop) (*Term, *Node) {
        k := key(g, a)
        n := &Node{Goal: k}
        if onPath[k] {
            n.Note = "repeats a goal above: fail"
            return nil, n
        }
        onPath[k] = true
        defer delete(onPath, k)
        switch a.Kind {
        case Imp:
            x := fmt.Sprintf("x%d", len(g)+1)
            m, kid := search(g.extend(x, a.A), a.B)
            n.Kids = []*Node{kid}
            if m == nil {
                n.Note = "λ" + x + ": fail"
                return nil, n
            }
            n.Note = "λ" + x
            return La(x, a.A, m), n
        case And:
            m1, k1 := search(g, a.A)
            n.Kids = []*Node{k1}
            if m1 == nil {
                n.Note = "pair: fail"
                return nil, n
            }
            m2, k2 := search(g, a.B)
            n.Kids = append(n.Kids, k2)
            if m2 == nil {
                n.Note = "pair: fail"
                return nil, n
            }
            n.Note = "pair"
            return &Term{Kind: Pair, M: m1, N: m2}, n
        }
        var tried []string
        for i := len(g) - 1; i >= 0; i-- {
            b := g[i]
            for _, q := range paths(b.Type) {
                abort := false
                switch {
                case Equal(q.target, a):
                case q.target.Kind == Bot && a.Kind != Bot:
                    abort = true
                default:
                    continue
                }
                m := Va(b.Name)
                ok := true
                for _, s := range q.steps {
                    switch s.kind {
                    case "fst":
                        m = &Term{Kind: Fst, M: m}
                    case "snd":
                        m = &Term{Kind: Snd, M: m}
                    default:
                        arg, kid := search(g, s.arg)
                        n.Kids = append(n.Kids, kid)
                        if arg == nil {
                            ok = false
                        } else {
                            m = Ap(m, arg)
                        }
                    }
                    if !ok {
                        break
                    }
                }
                if abort {
                    m = &Term{Kind: Abort, T: a, M: m}
                }
                tried = append(tried, b.Name)
                if ok {
                    n.Note = "try " + strings.Join(tried, ", then ") + ": " + m.String()
                    return m, n
                }
            }
        }
        if len(tried) == 0 {
            n.Note = "no hypothesis ends in " + a.String() + ": fail"
        } else {
            n.Note = "try " + strings.Join(tried, ", then ") + ": fail"
        }
        return nil, n
    }
    m, root := search(nil, a)
    return m, root, nil
}
```

Hàm `key` viết một mục tiêu với các công thức của nó được sắp xếp, để hai ngữ cảnh có cùng tập công thức cho cùng một mục tiêu, và `paths` liệt kê các đường đi trong một kiểu. `ExampleInhabit` in cây tìm kiếm của tam đoạn luận, với mục tiêu và ghi chú của mỗi nút:

```text
⊢ (p → q) → (q → r) → p → r   λx1
  p → q ⊢ (q → r) → p → r   λx2
    p → q, q → r ⊢ p → r   λx3
      p, p → q, q → r ⊢ r   try x2: x2 (x1 x3)
        p, p → q, q → r ⊢ q   try x1: x1 x3
          p, p → q, q → r ⊢ p   try x3: x3
term: λx1:p → q.λx2:q → r.λx3:p.x2 (x1 x3)
```

Ba bước đầu đưa vào các $\lambda$ cho tới khi mục tiêu là biến $r$. Khi đó công thức duy nhất kết thúc bằng $r$ là $q \to r$, nên hạng thức là $x_2$ áp dụng cho một đối số của $q$, và cùng lập luận đó cho $x_1 x_3$ cho $q$. Đây là hạng thức mà @fig:cuho-opening đã vẽ. Trên $p \to p \to p$ cuộc tìm kiếm trả về $\lambda x_1{:}p.\lambda x_2{:}p.x_2$, vì nó thử biến mới nhất trước; $\lambda x_1{:}p.\lambda x_2{:}p.x_1$ là cư dân chuẩn tắc còn lại. Một mục tiêu có thể lặp lại. Trên $\neg\neg\neg p \to \neg p$ cây đi tới mục tiêu $p, \neg p, \neg\neg\neg p \vdash p$ và thử $x_3 : \neg p$ trước, vì $p \to \bot$ kết thúc tại $\bot$ và một abort sẽ cho $p$; nhưng đối số của $x_3$ lại chính là mục tiêu đó, và nhánh đó thất bại trước khi cuộc tìm kiếm dùng $x_2 : p$.

## Luật Peirce

F2 đã chứng minh bằng một bảng ba giá trị chân lý rằng luật Peirce $((p \to q) \to p) \to p$ không có phép suy dẫn trực giác nào (@prop:psc-peirce-not-intuitionistic). Bảng chỉ ra rằng không tồn tại phép suy dẫn, nhưng không chỉ ra tại sao. Cây tìm kiếm chỉ ra tại sao:

```text
⊢ ((p → q) → p) → p   λx1: fail
  (p → q) → p ⊢ p   try x1: fail
    (p → q) → p ⊢ p → q   λx2: fail
      (p → q) → p, p ⊢ q   no hypothesis ends in q: fail
```

@fig:cuho-search vẽ cây này bên cạnh cây của tam đoạn luận. Trong cây của tam đoạn luận mỗi mục tiêu có một cách để thành công; trong cây của luật Peirce cách duy nhất tại mỗi mục tiêu dẫn tới một mục tiêu mà không giả thiết nào đáp ứng được.

::: figure fig:cuho-search {fig=f7-cuho-search width=1.0}
Hai cây tìm kiếm của @alg:cuho-inhabit, với gốc ở trên cùng. Mỗi nút là một mục tiêu $\Gamma \vdash A$, và mỗi cạnh được ghi điều mà cuộc tìm kiếm làm: một $\lambda$ cho một phép kéo theo, hoặc biến ở đầu của một xương sống. Bên trái: tam đoạn luận $(p \to q) \to (q \to r) \to p \to r$, ở đó mọi mục tiêu đều được đáp ứng và hạng thức $\lambda x_1.\lambda x_2.\lambda x_3.x_2(x_1 x_3)$ có thể đọc ra từ các cạnh. Bên phải: luật Peirce $((p \to q) \to p) \to p$, ở đó mục tiêu lá $(p \to q) \to p, p \vdash q$ thất bại, vì không giả thiết nào kết thúc bằng $q$, và sự thất bại truyền ngược về gốc.
:::

::: proposition prop:cuho-peirce (Luật Peirce không có cư dân)
Kiểu $((p \to q) \to p) \to p$ không có hạng thức đóng nào. Vậy $\nvdash_{\mathrm{i}} ((p \to q) \to p) \to p$.
:::

::: proof
Giả sử nó có một hạng thức đóng. Theo @thm:cuho-normalization nó có một hạng thức chuẩn tắc đóng $N$, và theo @lem:cuho-normal-shape $N$ là một phép đưa vào, vì một hạng thức đóng không phải là một xương sống, một abort hay một case. Vậy $N = \lambda x{:}(p \to q) \to p.N_1$ với $x : (p \to q) \to p \vdash N_1 : p$. Hạng thức $N_1$ không phải là một phép đưa vào, vì $p$ là một biến, và nó không phải là một case, vì không có $\vee$. Một xương sống trong ngữ cảnh này có đầu $x$, và kiểu của nó là $(p \to q) \to p$ hoặc $p$; không kiểu nào kết thúc tại $\bot$, nên $N_1$ không phải là một abort, và $N_1 = x\,M$ với $x : (p \to q) \to p \vdash M : p \to q$. Một xương sống trong ngữ cảnh này không có kiểu $p \to q$, và $M$ không phải là một abort, vì không kiểu xương sống nào kết thúc tại $\bot$, cũng không phải là một case, vì không có $\vee$; vậy $M$ là một phép đưa vào, $M = \lambda y{:}p.M_1$ với $x : (p \to q) \to p, y : p \vdash M_1 : q$. Bây giờ $M_1$ không phải là một phép đưa vào, vì $q$ là một biến, và nó không phải là một xương sống hay một abort của một xương sống, vì các kiểu của các xương sống có đầu $x$ và $y$ là $(p \to q) \to p$, $p$ và $p$, không kiểu nào là $q$ hay $\bot$. Đây là một mâu thuẫn.
:::

Chứng minh đi theo cây: để chứng minh $p$, cách duy nhất là dùng $(p \to q) \to p$, công thức này đòi $p \to q$; để chứng minh điều đó, ta có thể giả sử $p$, nhưng khi đó không có gì cho $q$. Chứng minh cổ điển dùng luật bài trung ở chỗ này: nếu $p$ đúng thì ta xong, và nếu $\neg p$ đúng thì $p \to q$ đúng và giả thiết cho $p$.

## Tính quyết định được

::: theorem thm:cuho-inhabitation-decidable (Bài toán cư trú là quyết định được)
Với mỗi công thức $A$ không có $\vee$, @alg:cuho-inhabit dừng, và nó trả về một hạng thức đóng của $A$ khi và chỉ khi $A$ có cư dân. Vậy tính chứng minh được của các công thức không có $\vee$ trong logic mệnh đề trực giác là quyết định được.
:::

::: proof
Cuộc tìm kiếm dừng. Mỗi mục tiêu $\Gamma \vdash B$ trong cây có $B$ và các công thức của $\Gamma$ nằm trong $\operatorname{Sub}(A)$: điều này đúng tại gốc, và các bước 3 tới 5 chỉ tạo mục tiêu từ các phần của $B$ và của các công thức của $\Gamma$. Dọc theo một nhánh tập $\Gamma$ chỉ lớn lên, vì bước 3 thêm một công thức còn các bước 4 và 5 giữ nguyên $\Gamma$, nên nó thay đổi nhiều nhất $s$ lần, trong đó $s$ là số công thức trong $\operatorname{Sub}(A)$. Trong khi $\Gamma$ giữ nguyên, các mục tiêu trên nhánh khác nhau theo bước 2, nên có nhiều nhất $s$ mục tiêu như thế. Vậy mỗi nhánh có nhiều nhất $s(s + 1)$ nút, và mỗi nút có hữu hạn nút con. Vậy cây là hữu hạn.

Cuộc tìm kiếm là đúng đắn: mỗi bước trả về một hạng thức của mục tiêu theo các quy tắc định kiểu, nên một hạng thức mà nó trả về là một hạng thức đóng của $A$.

Cuộc tìm kiếm là đầy đủ. Gọi một *cây tìm kiếm* cho một mục tiêu là một cây hữu hạn các mục tiêu đi theo các bước 3 tới 5 và thành công tại mỗi nút, không có phép thử của bước 2. Ta chỉ ra ba điều.

(a) Nếu $\Gamma \vdash N : B$ với $N$ chuẩn tắc, thì mục tiêu $\Gamma \vdash B$ có một cây tìm kiếm. Chỗ khó là một hạng thức chuẩn tắc của một phép kéo theo hoặc một phép hội mà là một xương sống, vì bước 5 chỉ tạo xương sống cho các biến và $\bot$. Trước hết ta chỉ ra: nếu một công thức $H$ của $\Gamma$ có một đường đi tới $B$ mà các mục tiêu đối số của nó có cây tìm kiếm, thì $\Gamma \vdash B$ có một cây tìm kiếm, và nếu đường đi kết thúc tại $\bot$, thì $\Gamma \vdash C$ cũng vậy với mỗi $C$. Chứng minh bằng quy nạp theo $B$, hoặc theo $C$. Nếu $B$ là một biến hoặc $\bot$, bước 5 dùng đường đi. Nếu $B = D \to D'$, bước 3 cho mục tiêu $\Gamma, D \vdash D'$; đường đi được kéo dài thêm một đối số của $D$ đi từ $H$ tới $D'$, mục tiêu $\Gamma, D \vdash D$ của đối số mới có một cây tìm kiếm theo khẳng định cho công thức ngắn hơn $D$ với đường đi rỗng từ $D$, và các mục tiêu đối số cũ có cùng các cây với $D$ được thêm vào mỗi ngữ cảnh. Khi đó khẳng định cho $D'$ cho một cây. Nếu $B = D \wedge D'$, bước 4 và các đường đi được kéo dài bằng $\operatorname{fst}$ và $\operatorname{snd}$ cho nó theo cùng cách, và trường hợp của $C$ cũng vậy. Với khẳng định này, (a) suy ra bằng quy nạp theo $N$, dùng các dạng của @lem:cuho-normal-shape trừ case.

(b) Nếu một mục tiêu có một cây tìm kiếm, nó có một cây tìm kiếm trong đó không mục tiêu nào lặp lại trên một nhánh. Nếu một mục tiêu $G$ xuất hiện tại một nút $u$ và lại xuất hiện tại một nút $v$ dưới $u$, đặt cây con tại $v$ vào chỗ cây con tại $u$. Nó là một cây tìm kiếm cho $G$ tại chỗ của $u$, vì một cây tìm kiếm chỉ phụ thuộc vào các mục tiêu, và cây có ít nút hơn. Lặp lại cho tới khi không mục tiêu nào lặp lại.

(c) Nếu một mục tiêu $G$ có một cây tìm kiếm trong đó không mục tiêu nào lặp lại trên một nhánh và không mục tiêu nào nằm trong một danh sách $L$, thì cuộc tìm kiếm $G$ với danh sách $L$ ở trên nó trả về một hạng thức. Điều này chứng minh bằng quy nạp theo chiều cao của cây. Gốc của cây dùng một trường hợp nào đó của các bước 3 tới 5 với một số mục tiêu con, và mỗi mục tiêu con có một cây con với cùng tính chất cho danh sách $L$ có thêm $G$. Cuộc tìm kiếm thử các trường hợp theo một thứ tự nào đó. Nếu nó đi tới trường hợp mà cây dùng, nó tìm kiếm cùng các mục tiêu con với cùng danh sách, và theo giả thiết quy nạp tất cả chúng đều trả về hạng thức. Vậy cuộc tìm kiếm trả về một hạng thức, tại trường hợp đó hoặc tại một trường hợp trước đó.

Nếu $A$ có cư dân, thì nó có một hạng thức đóng chuẩn tắc theo @thm:cuho-normalization, mục tiêu $\vdash A$ có một cây tìm kiếm theo (a), và một cây không có mục tiêu lặp lại theo (b). Theo (c) với danh sách rỗng, cuộc tìm kiếm trả về một hạng thức.
:::

Một nhánh thì ngắn, nhưng cây có thể rộng: một nút có thể thử nhiều biến và nhiều đường đi, mỗi cái có cây con riêng, và thời gian của cuộc tìm kiếm có thể tăng theo hàm mũ theo $A$. Statman đã chứng minh rằng không phương pháp nào làm tốt hơn nhiều, trừ khi một câu hỏi mở nổi tiếng của lý thuyết độ phức tạp có một câu trả lời bất ngờ.

::: theorem thm:cuho-statman (Statman)
Bài toán cư trú cho phép tính λ có kiểu đơn giản chỉ với $\to$, và vì thế bài toán chứng minh được của mảnh kéo theo của logic mệnh đề trực giác, là PSPACE-đầy đủ [@statman1979].
:::

PSPACE là lớp các bài toán mà một máy có thể quyết định với một lượng bộ nhớ bị chặn bởi một đa thức theo kích thước của đầu vào. Cuộc tìm kiếm của @alg:cuho-inhabit thuộc lớp này nếu nó chỉ giữ nhánh hiện tại, gồm nhiều nhất $s(s + 1)$ mục tiêu, và quên mỗi cây con khi đã tìm kiếm xong nó. Chương trình của gói giữ toàn bộ cây để có thể in nó ra, nên nó dùng nhiều bộ nhớ hơn. Chứng minh cận dưới của Statman mã hóa giá trị chân lý của các công thức Boole có lượng từ, một bài toán PSPACE-đầy đủ chuẩn, thành tính có cư dân của các kiểu kéo theo. Ta không chứng minh nó; @exr:cuho-statman1979 cho một phép quy dẫn đơn giản hơn cùng loại.

Chương trình trên hai mươi công thức, `cuho -twenty`, in ra một hạng thức cho mỗi công thức có cư dân và một phản mô hình của @sec:cuho-kripke cho mỗi công thức không có cư dân. Mười lăm trong hai mươi công thức có cư dân. Năm công thức kia là luật Peirce, $\neg\neg p \to p$, $(\neg q \to \neg p) \to p \to q$, $(\neg p \to p) \to p$ và $((p \to q) \to q) \to (q \to p) \to p$, tất cả đều là các hằng đúng cổ điển.

::: check chk:cuho-inhabitation
1. Chạy cuộc tìm kiếm bằng tay trên $(p \to q \to r) \to q \to p \to r$ và cho hạng thức.
2. Các công thức nào kết thúc các đường đi của $p \wedge (q \to r)$, và mỗi đường đi đòi những đối số nào?
3. Tại sao mục tiêu $(p \to q) \to p, p \vdash q$ thất bại trong cây của luật Peirce?
:::
