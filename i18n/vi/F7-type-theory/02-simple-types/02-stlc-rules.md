---
title: Phép tính λ có kiểu đơn giản
source: content/F7-type-theory/02-simple-types/02-stlc-rules.md
source_hash: "9f6cb212"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các kiểu đơn giản, các ngữ cảnh định kiểu và phán đoán định kiểu, với ba quy tắc suy dẫn ra nó. Nó cho các quy tắc theo hai phong cách, với một kiểu trên mỗi biến ràng buộc theo Church và với các hạng thức không định kiểu theo Curry, và nó kết thúc với các tích và các tổng.

## Kiểu và ngữ cảnh

::: definition def:stlc-type (Kiểu đơn giản)
Cố định một tập các kiểu cơ sở $o, o', o'', \dots$ và một tập các biến kiểu $\alpha, \beta, \gamma, \dots$; cả hai đều là nguyên tử. Các **kiểu đơn giản** là các biểu thức được dựng bằng hai quy tắc sau.

1. Mọi nguyên tử là một kiểu đơn giản.
2. Nếu $A$ và $B$ là các kiểu đơn giản, thì $A \to B$ là một kiểu đơn giản.

$A \to B$ là kiểu của các hàm từ $A$ tới $B$. Mũi tên kết hợp về bên phải: $A \to B \to C$ là $A \to (B \to C)$, kiểu của các hàm nhận một đối số kiểu $A$ và cho một hàm kiểu $B \to C$.
:::

::: lean def:stlc-type
:::

Các kiểu đơn giản được dựng như các công thức của logic mệnh đề, với các nguyên tử là các biến mệnh đề và mũi tên là phép nối duy nhất. Vì thế một phát biểu về mọi kiểu được chứng minh bằng [[induction-on-formulas|quy nạp theo công thức]]. Một kiểu là một cây, và hai kiểu bằng nhau khi chúng là cùng một cây. Các kiểu cơ sở đại diện cho các tập cho trước, như kiểu `Nat` của Lean, và các biến kiểu đại diện cho một kiểu bất kỳ; chúng cần đến trong @sec:stlc-inference, nơi kiểu của một hạng thức được tính ra.

::: definition def:stlc-context (Ngữ cảnh định kiểu)
Một **ngữ cảnh định kiểu** là một danh sách hữu hạn $\Gamma = x_1 : A_1, \dots, x_n : A_n$ các biến với các kiểu, trong đó các biến $x_1, \dots, x_n$ khác nhau. Tập $\{ x_1, \dots, x_n \}$ là miền $\operatorname{dom}(\Gamma)$ của $\Gamma$. Với một biến $x \notin \operatorname{dom}(\Gamma)$, ngữ cảnh $\Gamma, x : A$ là $\Gamma$ với $x : A$ được thêm vào cuối. Ngữ cảnh rỗng được viết là không gì cả: $\vdash M : A$ nghĩa là $\emptyset \vdash M : A$.
:::

::: lean def:stlc-context
:::

Một ngữ cảnh liệt kê các kiểu của các biến tự do của một hạng thức, như các giả thiết của một chứng minh suy diễn tự nhiên liệt kê các công thức mà chứng minh giả định. Thứ tự của danh sách không quan trọng với các quy tắc dưới đây, vì mỗi biến xuất hiện một lần.

## Các quy tắc

Các hạng thức theo phong cách Church là các λ-hạng thức thuần của @def:ulc-term với một kiểu trên mỗi biến ràng buộc:
$$ M, N ::= x \mid \lambda x{:}A.M \mid M N. $$
Các biến tự do, tương đương α, phép thế và phép rút gọn β như trong Chương 1, và kiểu trên một $\lambda$ ở nguyên chỗ của nó: $(\lambda x{:}A.M)N \to_\beta M[x := N]$. Đổi tên một biến ràng buộc giữ nguyên kiểu của nó, nên $\lambda x{:}A.x =_\alpha \lambda y{:}A.y$. Các hạng thức theo phong cách Curry chính là các λ-hạng thức thuần của Chương 1.

::: definition def:stlc-typing (Phán đoán định kiểu)
Một **phán đoán định kiểu** là một phát biểu $\Gamma \vdash M : A$, đọc là “$M$ có kiểu $A$ trong ngữ cảnh $\Gamma$”. Một phán đoán là suy dẫn được trong **phép tính λ có kiểu đơn giản** theo phong cách Church nếu nó là kết luận của một cây hữu hạn được dựng bằng ba quy tắc
$$ \begin{gathered} \dfrac{}{\Gamma \vdash x : A}\ \mathrm{var}\ (x : A \text{ trong } \Gamma) \qquad \dfrac{\Gamma, x : A \vdash M : B}{\Gamma \vdash \lambda x{:}A.M : A \to B}\ {\to}\mathrm{I} \\[1ex] \dfrac{\Gamma \vdash M : A \to B \quad \Gamma \vdash N : A}{\Gamma \vdash M N : B}\ {\to}\mathrm{E} \end{gathered} $$
trong đó ở ${\to}\mathrm{I}$ biến $x$ không thuộc $\operatorname{dom}(\Gamma)$. Một cây như vậy là một phép suy dẫn định kiểu. Theo phong cách Curry, $M$ và $N$ là các λ-hạng thức thuần, và quy tắc ${\to}\mathrm{I}$ kết luận $\Gamma \vdash \lambda x.M : A \to B$ từ $\Gamma, x : A \vdash M : B$. Một hạng thức $M$ là định kiểu được nếu $\Gamma \vdash M : A$ suy dẫn được với một $\Gamma$ và một $A$ nào đó.
:::

::: lean def:stlc-typing
:::

Phán đoán $\Gamma \vdash M : A$ dùng ký hiệu $\vdash$ của F2, nơi $\Gamma \vdash \varphi$ nói rằng $\varphi$ suy dẫn được từ $\Gamma$. Sự trùng hợp này không phải một trò chơi chữ. Nếu các hạng thức bị xóa khỏi một phép suy dẫn định kiểu, các quy tắc trở thành các quy tắc của F2 cho phép kéo theo: var là một giả thiết, ${\to}\mathrm{I}$ là phép đưa vào $\to$ và ${\to}\mathrm{E}$ là modus ponens. Tên của các quy tắc đến từ đó, và Chương 3 nói về sự tương ứng này.

Điều kiện $x \notin \operatorname{dom}(\Gamma)$ ở ${\to}\mathrm{I}$ không tốn gì, vì các hạng thức được xét sai khác tương đương α: biến ràng buộc của $\lambda x{:}A.M$ có thể được đổi tên thành một biến ngoài $\operatorname{dom}(\Gamma)$ trước khi quy tắc được áp dụng. Vậy $x : o \vdash \lambda x{:}o \to o.x : (o \to o) \to o \to o$ được suy dẫn như phán đoán cho $\lambda x'{:}o \to o.x'$.

@fig:stlc-rules trình bày ba quy tắc. Mỗi quy tắc có một dạng hạng thức ở dưới vạch, nên quy tắc cuối của một phép suy dẫn của $\Gamma \vdash M : A$ được xác định bởi dạng của $M$. Các quy tắc là hướng cú pháp. Đây là điều làm cho bộ kiểm tra của F4 là một thuật toán. Để tìm kiểu của $M$, hãy áp dụng quy tắc duy nhất khớp với $M$, và tìm kiểu của các phần của $M$ theo cùng cách đó.

::: figure fig:stlc-rules {fig=f7-stlc-rules width=1.0}
Ba quy tắc của phép tính λ có kiểu đơn giản. Mỗi hộp có các tiền đề ở trên vạch và kết luận ở dưới vạch. Dạng của hạng thức trong kết luận, một biến, một $\lambda$ hay một phép áp dụng, chọn quy tắc; kiểu của kết luận được dựng từ các kiểu của các tiền đề.
:::

Đây là phép suy dẫn của $\vdash \lambda f{:}o \to o.\lambda x{:}o.f(f x) : (o \to o) \to o \to o$, với $\Gamma$ là ngữ cảnh $f : o \to o, x : o$:
$$ \dfrac{\dfrac{\dfrac{\dfrac{}{\Gamma \vdash f : o \to o}\ \mathrm{var} \qquad \dfrac{\dfrac{}{\Gamma \vdash f : o \to o}\ \mathrm{var} \quad \dfrac{}{\Gamma \vdash x : o}\ \mathrm{var}}{\Gamma \vdash f x : o}\ {\to}\mathrm{E}}{\Gamma \vdash f(f x) : o}\ {\to}\mathrm{E}}{f : o \to o \vdash \lambda x{:}o.f(f x) : o \to o}\ {\to}\mathrm{I}}{\vdash \lambda f{:}o \to o.\lambda x{:}o.f(f x) : (o \to o) \to o \to o}\ {\to}\mathrm{I} $$
Đọc từ dưới lên, mỗi bước lấy quy tắc duy nhất khớp với hạng thức. Quy tắc ${\to}\mathrm{I}$ được dùng hai lần cho hai $\lambda$, việc này chuyển $f$ và $x$ vào ngữ cảnh, rồi ${\to}\mathrm{E}$ cho mỗi phép áp dụng và var cho mỗi biến. Phép suy dẫn có hình dạng của cây của hạng thức, như @fig:stlc-opening cho thấy.

::: algorithm alg:stlc-check (Kiểm tra kiểu theo phong cách Church)
Đầu vào: một ngữ cảnh $\Gamma$ và một hạng thức $M$ theo phong cách Church. Đầu ra: một phép suy dẫn của $\Gamma \vdash M : A$ với một $A$ nào đó, hoặc quy tắc thất bại.

1. Nếu $M$ là một biến $x$, tìm $x$ trong $\Gamma$. Nếu $x : A$ có trong $\Gamma$, phép suy dẫn là quy tắc var với kết luận $\Gamma \vdash x : A$; nếu không, thất bại tại var.
2. Nếu $M = \lambda x{:}A.P$, tìm một phép suy dẫn của $\Gamma, x : A \vdash P : B$ bằng thuật toán này, đổi tên $x$ trước nếu nó thuộc $\operatorname{dom}(\Gamma)$. Thêm quy tắc ${\to}\mathrm{I}$ bên dưới nó, với kết luận $\Gamma \vdash M : A \to B$.
3. Nếu $M = P Q$, tìm các phép suy dẫn của $\Gamma \vdash P : C$ và $\Gamma \vdash Q : A$. Nếu $C$ không phải là một kiểu mũi tên, hoặc $C = A' \to B$ với $A' \ne A$, thất bại tại ${\to}\mathrm{E}$. Nếu không, đặt hai phép suy dẫn bên trên quy tắc ${\to}\mathrm{E}$, với kết luận $\Gamma \vdash P Q : B$.
:::

::: lean alg:stlc-check
:::

Hàm `Check` của gói là thuật toán này. Nó giữ ngữ cảnh như một danh sách trong đó một mục sau che một mục trước có cùng tên, điều này có tác dụng của phép đổi tên ở bước 2. Vì thế một ngữ cảnh được in ra có thể lặp lại một tên, và mục sau là mục có hiệu lực. Mỗi lỗi nêu tên quy tắc thất bại và các kiểu không khớp.

```go file=examples/F7/stlc/check.go region=stlc-check
// Check finds the type of m in the context g and returns its derivation, or
// an error that names the first rule that cannot be applied.
func Check(g Context, m *Term) (*Deriv, error) {
    d := &Deriv{Ctx: g, Term: m}
    switch m.Kind {
    case Var:
        a, ok := g.lookup(m.Name)
        if !ok {
            return nil, fmt.Errorf("(var) %s is not in the context", m.Name)
        }
        d.Rule, d.Type = "var", a
    case Lam:
        p, err := Check(g.extend(m.Name, m.Ann), m.M)
        if err != nil {
            return nil, err
        }
        d.Rule, d.Type, d.Premises = "→I", Fn(m.Ann, p.Type), []*Deriv{p}
    case App:
        p, err := Check(g, m.M)
        if err != nil {
            return nil, err
        }
        q, err := Check(g, m.N)
        if err != nil {
            return nil, err
        }
        if p.Type.Kind != Arrow {
            return nil, fmt.Errorf("(→E) %s has type %s, not a function type", m.M, p.Type)
        }
        if !TEqual(p.Type.L, q.Type) {
            return nil, fmt.Errorf("(→E) %s needs an argument of type %s, but %s has type %s",
                m.M, p.Type.L, m.N, q.Type)
        }
        d.Rule, d.Type, d.Premises = "→E", p.Type.R, []*Deriv{p, q}
```

`ExampleCheck` kiểm tra hạng thức của @fig:stlc-opening và hai hạng thức không có kiểu. Phép suy dẫn được in ra với kết luận trước và mỗi tiền đề ở dưới kết luận của nó, thụt vào thêm một bậc, và quy tắc trong ngoặc ở đầu mỗi dòng:

```text
(→I) ⊢ λf:o → o.λx:o.f(fx) : (o → o) → o → o
  (→I) f:o → o ⊢ λx:o.f(fx) : o → o
    (→E) f:o → o, x:o ⊢ f(fx) : o
      (var) f:o → o, x:o ⊢ f : o → o
      (→E) f:o → o, x:o ⊢ fx : o
        (var) f:o → o, x:o ⊢ f : o → o
        (var) f:o → o, x:o ⊢ x : o
 <nil>
(→E) x has type o, not a function type
(→E) x needs an argument of type o, but x has type o → o
```

Dòng `<nil>` là lỗi rỗng của hạng thức thứ nhất. Hai dòng cuối là các lỗi cho $\lambda x{:}o.x x$ và $\lambda x{:}o \to o.x x$. Dù $x$ được cho kiểu nào, một trong hai lỗi này xảy ra, như @sec:stlc-why đã lập luận. Lệnh `stlc` của gói chạy bộ kiểm tra trên một hạng thức do người đọc gõ vào, nên `go run ./F7/stlc/cmd/stlc 'λf:o->o.λx:o.f(fx)'`, chạy trong `examples`, in ra phép suy dẫn ở trên.

## Church và Curry

Theo phong cách Church một hạng thức mang các kiểu của các biến ràng buộc của nó, và @prop:stlc-unique-type ở mục sau chứng minh rằng nó có nhiều nhất một kiểu trong một ngữ cảnh cho trước. Theo phong cách Curry một hạng thức có thể có nhiều kiểu. Bản xóa kiểu $|M|$ của một hạng thức phong cách Church $M$ là hạng thức thuần với các kiểu bị bỏ đi: $|x| = x$, $|\lambda x{:}A.M| = \lambda x.|M|$ và $|M N| = |M|\,|N|$. Một phép suy dẫn theo phong cách Church trở thành một phép suy dẫn theo phong cách Curry khi mọi hạng thức trong nó bị xóa kiểu, vì các quy tắc tương ứng một đối một. Ngược lại, một phép suy dẫn phong cách Curry của $\Gamma \vdash P : A$ cho một hạng thức phong cách Church $M$ với $|M| = P$ và $\Gamma \vdash M : A$: hãy viết lên mỗi $\lambda x$ của $P$ kiểu mà quy tắc ${\to}\mathrm{I}$ của phép suy dẫn cho $x$. Vậy các phán đoán phong cách Curry là các bản xóa kiểu của các phán đoán phong cách Church.

@fig:stlc-church-curry cho thấy một hạng thức theo cả hai phong cách. Hạng thức phong cách Curry có kiểu $\alpha \to \beta \to \alpha$, với các biến kiểu, và mọi kiểu mà nó có đều có dạng $A \to B \to A$. Lean làm việc theo phong cách Church: trong `fun (x : Nat) => x` kiểu của biến ràng buộc là một phần của hạng thức. Nhưng Lean cũng cho người dùng bỏ kiểu đi, như trong `fun x => x + 1`, và khi đó bộ tinh chế tìm ra kiểu, như @sec:stlc-inference làm cho các hạng thức phong cách Curry. Chương 5 thêm các kiểu $\forall \alpha.\,A$ cho phép một hạng thức phong cách Church đại diện cho mọi kiểu $A \to A$ của hàm đồng nhất cùng một lúc.

::: figure fig:stlc-church-curry {fig=f7-stlc-church-curry width=1.0}
Một hạng thức theo hai phong cách. Trái: theo phong cách Church, $\lambda x{:}o.\lambda y{:}o \to o.x$ có đúng một kiểu, $o \to (o \to o) \to o$. Phải: bản xóa kiểu $\lambda x.\lambda y.x$ của nó theo phong cách Curry có kiểu tổng quát nhất $\alpha \to \beta \to \alpha$, kiểu chính của nó theo nghĩa của @sec:stlc-inference. Mỗi kiểu của nó nhận được bằng cách đặt các kiểu vào chỗ $\alpha$ và $\beta$. Kiểu Church ở bên trái là trường hợp $\alpha := o$, $\beta := o \to o$.
:::

## Tích và tổng

Hai dạng kiểu nữa, $A \times B$ và $A + B$, thêm các cặp và sự lựa chọn giữa hai trường hợp. Chúng là các kiểu `A × B` và `A ⊕ B` của Lean (`Prod` và `Sum`), và trong Chương 3 chúng trở thành phép hội và phép tuyển. Các hạng thức là
$$ M ::= \dots \mid \langle M, N \rangle \mid \operatorname{fst} M \mid \operatorname{snd} M \mid \operatorname{inl}_B M \mid \operatorname{inr}_A M \mid \operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2, $$
trong đó ở dạng cuối $x$ bị ràng buộc trong $N_1$ và $y$ trong $N_2$. Các quy tắc là
$$ \dfrac{\Gamma \vdash M : A \quad \Gamma \vdash N : B}{\Gamma \vdash \langle M, N \rangle : A \times B}\ {\times}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : A \times B}{\Gamma \vdash \operatorname{fst} M : A}\ {\times}\mathrm{E}_1 \qquad \dfrac{\Gamma \vdash M : A \times B}{\Gamma \vdash \operatorname{snd} M : B}\ {\times}\mathrm{E}_2 $$
$$ \begin{gathered} \dfrac{\Gamma \vdash M : A}{\Gamma \vdash \operatorname{inl}_B M : A + B}\ {+}\mathrm{I}_1 \qquad \dfrac{\Gamma \vdash M : B}{\Gamma \vdash \operatorname{inr}_A M : A + B}\ {+}\mathrm{I}_2 \\[8pt] \dfrac{\Gamma \vdash M : A + B \quad \Gamma, x : A \vdash N_1 : C \quad \Gamma, y : B \vdash N_2 : C}{\Gamma \vdash \operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 : C}\ {+}\mathrm{E} \end{gathered} $$
và có thêm bốn bước rút gọn, mỗi bước cho một cách tháo rời cái mà phép đưa vào đã dựng:
$$ \begin{gathered} \operatorname{fst} \langle M, N \rangle \to M, \qquad \operatorname{snd} \langle M, N \rangle \to N, \\ \operatorname{case} (\operatorname{inl}_B M) \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 \to N_1[x := M], \end{gathered} $$
và tương tự với $\operatorname{inr}_A M$ và $N_2[y := M]$. Kiểu $B$ trên $\operatorname{inl}_B M$ là nửa kia của tổng, mà hạng thức $M$ không cho thấy; với nó, mỗi hạng thức phong cách Church lại có nhiều nhất một kiểu. Tích kết hợp chặt hơn tổng, và cả hai kết hợp chặt hơn mũi tên, nên $o \times o \to o + o$ là $(o \times o) \to (o + o)$.

Bộ phân tích cú pháp của gói đọc các dạng này, với `inl[B] M` cho $\operatorname{inl}_B M$, và `Check` có một trường hợp cho mỗi quy tắc. `ExampleParse` kiểm tra hàm đổi chỗ hai nửa của một cặp và hàm đổi chỗ hai vế của một tổng:

```text
λp:o × o.⟨snd p, fst p⟩ : o × o → o × o <nil>
λs:o + o.case s of inl x ⇒ inr[o] x | inr y ⇒ inl[o] y : o + o → o + o <nil>
```

Các định lý của chương này được phát biểu và chứng minh chỉ cho mũi tên, thứ mang các ý tưởng. @exr:stlc-products mở rộng các chứng minh của @sec:stlc-properties và @sec:stlc-tait cho các tích.

::: check chk:stlc-rules
1. Hãy viết phép suy dẫn định kiểu của $\vdash \lambda x{:}o.\lambda y{:}o \to o.y x : o \to (o \to o) \to o$.
2. Phán đoán nào trong các phán đoán $x : o \to o \vdash x x : o$, $\ f : o \to o \vdash \lambda x{:}o.f x : o \to o$ và $\ \vdash \lambda x{:}o.\lambda x{:}o \to o.x : o \to (o \to o) \to o$ là suy dẫn được?
3. Hãy cho một hạng thức phong cách Church $M$ với $|M| = \lambda x.x$ và $\vdash M : (o \to o) \to o \to o$.
:::
