---
title: Công thức là kiểu
source: content/F7-type-theory/03-curry-howard/02-cuho-correspondence.md
source_hash: "ecb7fbc8"
translator: agent
reviewed_by: ""
---

Mục này ghép các phép suy dẫn của suy diễn tự nhiên với các hạng thức có kiểu của Chương 2, trước hết cho phép kéo theo, nơi sự ghép đôi đã trọn vẹn, và chứng minh rằng hai hệ suy dẫn ra cùng các công thức. @sec:cuho-connectives thêm các phép nối khác.

## Hai hệ đặt cạnh nhau

Đây là các quy tắc cho phép kéo theo trong F2 và các quy tắc định kiểu cho $\lambda$ và phép áp dụng trong Chương 2:
$$ \dfrac{\begin{matrix} [A]^{n} \\ \vdots \\ B \end{matrix}}{A \to B}\ {\to}\mathrm{I}^{n} \qquad \dfrac{A \to B \quad A}{B}\ {\to}\mathrm{E} \qquad\qquad \dfrac{\Gamma, x : A \vdash M : B}{\Gamma \vdash \lambda x{:}A.M : A \to B}\ {\to}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : A \to B \quad \Gamma \vdash N : A}{\Gamma \vdash M N : B}\ {\to}\mathrm{E} $$
Nếu ta xóa các hạng thức và các ngữ cảnh khỏi các quy tắc định kiểu, ta được các quy tắc của logic. Các hạng thức ghi lại điều mà phép suy dẫn làm. Một biến $x$ trong ngữ cảnh là một giả thiết, và quy tắc var, quy tắc suy dẫn ra $\Gamma \vdash x : A$ khi $x : A$ nằm trong $\Gamma$, là lá $A$ của một phép suy dẫn. Quy tắc ${\to}\mathrm{I}$ bỏ $x$ khỏi ngữ cảnh, và $\lambda$ ràng buộc nó: đây là việc rút bỏ các giả thiết có nhãn $n$. Quy tắc ${\to}\mathrm{E}$ là modus ponens, và phép áp dụng $M N$ ghi lại phép suy dẫn nào của $A \to B$ và phép suy dẫn nào của $A$ mà nó kết hợp.

Tên của một biến đóng vai trò của một nhãn. Hai giả thiết của cùng một công thức với các nhãn khác nhau có thể được rút bỏ bởi các quy tắc khác nhau, và các biến giữ chúng tách biệt. Công thức $p \to p \to p$ có hai phép suy dẫn chỉ khác nhau ở các nhãn: trong một phép, quy tắc ${\to}\mathrm{I}^{1}$ ở dưới cùng rút bỏ lá $p$; trong phép kia, quy tắc ${\to}\mathrm{I}^{2}$ ở trên rút bỏ nó. Chúng là các hạng thức $\lambda x{:}p.\lambda y{:}p.x$ và $\lambda x{:}p.\lambda y{:}p.y$, là hai hàm khác nhau.

## Hạng thức chứng minh

::: definition def:cuho-proof-term (Hạng thức chứng minh)
Một [[proof-term|hạng thức chứng minh]] là một hạng thức theo phong cách Church của Chương 2 có các kiểu là các công thức, dựng bằng văn phạm
$$ M ::= x \mid \lambda x{:}A.M \mid M N \mid \langle M, N \rangle \mid \operatorname{fst} M \mid \operatorname{snd} M \mid \operatorname{inl}_B M \mid \operatorname{inr}_A M \mid \operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 \mid \operatorname{abort}_A M. $$
Các quy tắc định kiểu là var, ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ của @def:stlc-typing, các quy tắc của @sec:stlc-rules cho các tích và các tổng với $A \wedge B$ viết thay cho $A \times B$ và $A \vee B$ thay cho $A + B$, và một quy tắc cho $\bot$:
$$ \dfrac{\Gamma \vdash M : \bot}{\Gamma \vdash \operatorname{abort}_A M : A}\ {\bot}\mathrm{E} $$
Một hạng thức chứng minh của $A$ trong ngữ cảnh $\Gamma$ là một hạng thức $M$ với $\Gamma \vdash M : A$.
:::

Ngữ cảnh $\Gamma$ là một danh sách các biến khác nhau với các công thức, như trong @def:stlc-context. Một hạng thức trong đó chỉ có $\lambda$ và phép áp dụng xuất hiện là một hạng thức của mảnh kéo theo; phần còn lại của mục này nói về các hạng thức này, và @sec:cuho-connectives xét các hạng thức khác. Vì mỗi cách dựng hạng thức có một quy tắc định kiểu, mỗi hạng thức có nhiều nhất một kiểu trong một ngữ cảnh cho trước, và phép suy dẫn của $\Gamma \vdash M : A$ được xác định bởi $M$, như với @prop:stlc-unique-type.

## Từ phép suy dẫn tới hạng thức và ngược lại

Ánh xạ từ các phép suy dẫn tới các hạng thức đọc phép suy dẫn từ kết luận đi lên. Mỗi giả thiết có nhãn $n$ trở thành biến $x_n$; một giả thiết mà không quy tắc nào rút bỏ giữ biến của nó trong ngữ cảnh.

::: algorithm alg:cuho-extract (Hạng thức chứng minh của các phép suy dẫn)
Đầu vào: một phép suy dẫn trực giác $D$ theo định dạng của @alg:pnd-check. Đầu ra: một hạng thức chứng minh $M$ và một ngữ cảnh $\Delta$ của các giả thiết mở với $\Delta \vdash M : A$, trong đó $A$ là kết luận của $D$.

1. Nếu $D$ là một giả thiết của $B$ có nhãn $n$, thì $M = x_n$. Nếu không quy tắc nào ở dưới rút bỏ nhãn $n$, thêm $x_n : B$ vào $\Delta$, trừ khi nó đã có ở đó. Nếu $n = 0$, hoặc nếu $x_n$ nằm trong $\Delta$ với một công thức khác, dùng một biến mới $u_k$ cho $B$ thay cho $x_n$, mỗi công thức một biến.
2. Nếu $D$ kết thúc bằng ${\to}\mathrm{I}^{n}$ với kết luận $B \to C$ và phép suy dẫn tiền đề $D_1$, thì $M = \lambda x_n{:}B.M_1$, trong đó $M_1$ là hạng thức của $D_1$.
3. Nếu $D$ kết thúc bằng ${\to}\mathrm{E}$ với các phép suy dẫn tiền đề $D_1$ của $B \to C$ và $D_2$ của $B$, thì $M = M_1 M_2$.
4. Với các quy tắc khác, dùng cách dựng hạng thức mà bảng trong @sec:cuho-connectives cho, theo cùng cách.
5. Nếu $D$ dùng RAA, thất bại: phép suy dẫn không phải là trực giác.

Ánh xạ ngược lại, từ một hạng thức chứng minh $M$ với $\Delta \vdash M : A$ tới một phép suy dẫn, gán cho các biến của $\Delta$ các nhãn $1, 2, \dots$ theo thứ tự và cho mỗi $\lambda$ nhãn tự do kế tiếp, từ ngoài vào trong, và đảo ngược các bước 1 tới 4.
:::

Hàm `Extract` của gói là ánh xạ thứ nhất. Nó gọi `TypeOf` ở cuối, hàm này kiểm tra hạng thức bằng các quy tắc định kiểu, để một lỗi trong phép suy dẫn mà các bước bỏ sót sẽ hiện ra thành một lỗi kiểu.

```go file=examples/F7/cuho/check.go region=cuho-extract
// Extract turns an intuitionistic derivation of examples/F2/nd into a proof term. The assumption with the label n
// becomes the variable xn, and each rule becomes its term former. An open assumption with the label 0, or with a
// label that an open assumption of another formula has, becomes a variable un instead, one for each formula.
// Extract also gives the context of the open assumptions.
func Extract(d *nd.Derivation) (*Term, Context, error) {
    var open Context
    var ext func(d *nd.Derivation, bound map[int]bool) (*Term, error)
    ext = func(d *nd.Derivation, bound map[int]bool) (*Term, error) {
        a := FromF2(d.Concl)
        x := func(i int) string { return fmt.Sprintf("x%d", d.Labels[i]) }
        with := func(ls ...int) map[int]bool {
            b := map[int]bool{}
            for k := range bound {
                b[k] = true
            }
            for _, l := range ls {
                b[l] = true
            }
            return b
        }
        var ms []*Term
        for k, s := range d.Sub {
            b := bound
            if d.Rule == "impI" {
                b = with(d.Labels[0])
            } else if d.Rule == "orE" && k > 0 {
                b = with(d.Labels[k-1])
            }
            m, err := ext(s, b)
            if err != nil {
                return nil, err
            }
            ms = append(ms, m)
        }
        switch d.Rule {
        case "hyp":
            if bound[d.Labels[0]] {
                return Va(x(0)), nil
            }
            for _, b := range open {
                if b.Type.String() == a.String() && (b.Name == x(0) || d.Labels[0] == 0 && b.Name[0] == 'u') {
                    return Va(b.Name), nil
                }
            }
            name := x(0)
            if _, used := open.lookup(name); used || d.Labels[0] == 0 {
                name = fmt.Sprintf("u%d", len(open)+1)
            }
            open = append(open, Binding{name, a})
            return Va(name), nil
        case "impI":
            return La(x(0), a.A, ms[0]), nil
        case "impE":
            return Ap(ms[0], ms[1]), nil
        case "andI":
            return &Term{Kind: Pair, M: ms[0], N: ms[1]}, nil
        case "andE1":
            return &Term{Kind: Fst, M: ms[0]}, nil
        case "andE2":
            return &Term{Kind: Snd, M: ms[0]}, nil
        case "orI1":
            return &Term{Kind: Inl, T: a.B, M: ms[0]}, nil
        case "orI2":
            return &Term{Kind: Inr, T: a.A, M: ms[0]}, nil
        case "orE":
            return &Term{Kind: Case, M: ms[0], X: x(0), N: ms[1], Y: x(1), P: ms[2]}, nil
        case "botE":
            return &Term{Kind: Abort, T: a, M: ms[0]}, nil
        }
        return nil, fmt.Errorf("the rule %s has no proof term: the derivation is not intuitionistic", d.Rule)
    }
    m, err := ext(d, map[int]bool{})
    if err != nil {
        return nil, nil, err
    }
    if _, err := TypeOf(open, m); err != nil {
        return nil, nil, err
    }
    return m, open, nil
}
```

Hàm `Derive` là ánh xạ ngược lại, và `Show` in một phép suy dẫn với mỗi tiền đề thụt vào sâu hơn kết luận của nó một bậc, quy tắc và nhãn của nó đứng trước. `ExampleExtract` chạy cả hai ánh xạ trên một phép suy dẫn của mệnh đề phản đảo $(p \to q) \to (\neg q \to \neg p)$ theo định dạng của F2. Phần trên của nó là phép suy dẫn của $\neg p$ từ $p \to q$ và $\neg q$ trong @sec:pnd-or-negation, và ba quy tắc ${\to}\mathrm{I}$ với các nhãn $1$, $2$, $3$ tính từ trên xuống rút bỏ các giả thiết của nó:

```text
(impI 3 {(p → q) → (¬q → ¬p)} (impI 2 {¬q → ¬p} (impI 1 {¬p}
  (impE {⊥} (hyp 2 {¬q}) (impE {q} (hyp 3 {p → q}) (hyp 1 {p}))))))
```

Chương trình in hạng thức cùng với kiểu của nó, và sau đó là phép suy dẫn mà `Derive` dựng từ hạng thức:

```text
λx3:p → q.λx2:¬q.λx1:p.x2 (x3 x1) : (p → q) → ¬q → ¬p
→I 1  (p → q) → ¬q → ¬p
  →I 2  ¬q → ¬p
    →I 3  ¬p
      →E  ⊥
        [2]  ¬q
        →E  q
          [1]  p → q
          [3]  p
```

Hạng thức nói chứng minh trong một dòng: cho $x_3 : p \to q$, $x_2 : \neg q$ và $x_1 : p$, áp dụng $x_3$ cho $x_1$ để được $q$, và áp dụng $x_2$ cho kết quả đó để được $\bot$. Phép suy dẫn mà `Derive` dựng là đầu vào với các nhãn được đánh số từ dưới lên, và bộ kiểm tra của F2 chấp nhận nó mà không có giả thiết mở nào. Phép thử `TestExtractDerive` lấy 300 công thức ngẫu nhiên, và với mỗi hạng thức đóng mà cuộc tìm kiếm của @sec:cuho-inhabitation tìm ra, nó kiểm tra rằng `Extract` sau `Derive` cho một hạng thức có cùng phép suy dẫn.

## Sự tương ứng

::: proposition prop:cuho-proof-to-term (Phép suy dẫn và hạng thức)
1. Nếu $D$ là một phép suy dẫn trực giác của $A$, thì @alg:cuho-extract cho một hạng thức $M$ và một ngữ cảnh $\Delta$ với $\Delta \vdash M : A$, và các công thức của $\Delta$ là các công thức của các giả thiết mở của $D$.
2. Nếu $\Delta \vdash M : A$, thì ánh xạ ngược lại cho một phép suy dẫn trực giác của $A$ mà các giả thiết mở của nó có các công thức nằm trong $\Delta$.
3. Hai ánh xạ là ngược của nhau, sai khác tên của các biến ràng buộc và số của các nhãn.
:::

::: proof
Phần 1 chứng minh bằng quy nạp theo $D$, và ta cho các trường hợp của phép kéo theo. Nếu $D$ là một giả thiết của $B$, thì $M$ là một biến mà $\Delta$ gán kiểu $B$, và quy tắc var suy dẫn ra $\Delta \vdash M : B$. Nếu $D$ kết thúc bằng ${\to}\mathrm{I}^{n}$ với kết luận $B \to C$, thì phép suy dẫn tiền đề $D_1$ của $C$ có hạng thức $M_1$ với $\Delta_1 \vdash M_1 : C$ theo giả thiết quy nạp, trong đó $\Delta_1$ liệt kê các giả thiết mở của $D_1$. Các giả thiết mở có nhãn $n$ của nó có công thức $B$ theo điều kiện phụ của ${\to}\mathrm{I}$, nên $\Delta_1$ là $\Delta$ với $x_n : B$ được thêm vào (hoặc chính $\Delta$, nếu $D_1$ không có giả thiết như thế, và khi đó phép làm yếu, @prop:stlc-weakening, thêm nó vào). Quy tắc ${\to}\mathrm{I}$ cho $\Delta \vdash \lambda x_n{:}B.M_1 : B \to C$. Nếu $D$ kết thúc bằng ${\to}\mathrm{E}$, hai phép suy dẫn tiền đề cho $\Delta_1 \vdash M_1 : B \to C$ và $\Delta_2 \vdash M_2 : B$, cả hai ngữ cảnh là các phần của $\Delta$, và phép làm yếu cùng ${\to}\mathrm{E}$ cho $\Delta \vdash M_1 M_2 : C$. Bước gán cho hai giả thiết mở có công thức khác nhau các biến khác nhau giữ cho $\Delta$ là một ngữ cảnh.

Phần 2 chứng minh bằng quy nạp theo phép suy dẫn của $\Delta \vdash M : A$, và mỗi quy tắc định kiểu trở thành quy tắc logic cùng tên: var thành một lá với nhãn của biến, ${\to}\mathrm{I}$ cho $\lambda x{:}B.M_1$ thành quy tắc ${\to}\mathrm{I}$ với nhãn của $x$, quy tắc này rút bỏ các lá của $x$ và không lá nào khác, vì nhãn của các biến khác nhau thì khác nhau, và ${\to}\mathrm{E}$ thành quy tắc ${\to}\mathrm{E}$. Phần 3 đúng vì mỗi bước của một ánh xạ hoàn tác một bước của ánh xạ kia.
:::

::: theorem thm:cuho-curry-howard (Tương ứng Curry-Howard)
Cho $\Gamma = B_1, \dots, B_k$ là các công thức. Khi đó $\Gamma \vdash_{\mathrm{i}} A$ khi và chỉ khi có một hạng thức chứng minh $M$ với $x_1 : B_1, \dots, x_k : B_k \vdash M : A$. Nói riêng $\vdash_{\mathrm{i}} A$ khi và chỉ khi $A$, đọc như một kiểu, có một hạng thức đóng.
:::

::: proof
Nếu $\Gamma \vdash_{\mathrm{i}} A$, lấy một phép suy dẫn trực giác $D$ của $A$ với các giả thiết mở trong $\Gamma$. Phần 1 của @prop:cuho-proof-to-term cho $\Delta \vdash M : A$ với các công thức của $\Delta$ nằm trong $\Gamma$. Thay mỗi biến của $\Delta$ có công thức $B_i$ bằng $x_i$; hai biến có cùng công thức trở thành một, điều này giữ nguyên kiểu của $M$. Phép làm yếu thêm các $x_i$ không xuất hiện. Ngược lại, phần 2 biến một hạng thức thành một phép suy dẫn trực giác của $A$ mà các giả thiết mở của nó có công thức nằm trong số $B_1, \dots, B_k$.
:::

Sự tương ứng đúng cho mỗi phép nối: @sec:cuho-connectives cho các trường hợp của chứng minh cho $\wedge$, $\vee$ và $\bot$. Đó là **tương ứng Curry-Howard**: các công thức là các kiểu, các phép suy dẫn trực giác là các hạng thức chứng minh, và các công thức suy dẫn được là các kiểu có hạng thức đóng. Năm 1934 Curry thấy rằng các kiểu của các tổ hợp tử $K$ và $S$ là các tiên đề của logic kéo theo của Hilbert [@curry1934], và Howard mở rộng sự ghép đôi tới suy diễn tự nhiên với mọi phép nối trong một ghi chú năm 1969 [@howard1980].

Sự tương ứng biến các câu hỏi về chứng minh thành các câu hỏi về hạng thức. @thm:stlc-strong-normalization trở thành một định lý về các phép suy dẫn trong @sec:cuho-normalization. Câu hỏi “$A$ có suy dẫn được không?” trở thành “kiểu $A$ có một hạng thức đóng không?”, bài toán cư trú của @sec:cuho-inhabitation. Và Lean, trong đó một chứng minh của một mệnh đề là một hạng thức của mệnh đề đó xem như một kiểu (@def:typ-propositions-as-types), là một hệ trong đó cách đọc này là định nghĩa.

::: check chk:cuho-correspondence
1. Cho hạng thức chứng minh của phép suy dẫn của $p \to (q \to p)$ theo định dạng của F2: `(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))`.
2. Cho phép suy dẫn của hạng thức $\lambda f{:}p \to q.\lambda x{:}p.f(f x)$, hoặc quy tắc thất bại.
3. Có bao nhiêu hạng thức đóng có kiểu $p \to p \to p \to p$ không có redex? Có bao nhiêu phép suy dẫn của công thức đó chỉ dùng ${\to}\mathrm{I}$ và các giả thiết?
:::
