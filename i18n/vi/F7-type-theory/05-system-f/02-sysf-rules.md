---
title: "Các quy tắc"
source: content/F7-type-theory/05-system-f/02-sysf-rules.md
source_hash: "1295439c"
translator: agent
reviewed_by: ""
---

Hệ F có hai loại biến: các biến hạng thức $x, y, z, \dots$ như trước, và các biến kiểu $X, Y, Z, \dots$.

## Kiểu và hạng thức

::: definition def:sysf-types (Các kiểu của Hệ F)
Các kiểu của Hệ F được dựng bởi văn phạm
$$ A, B ::= X \mid A \to B \mid \forall X.A. $$
Trong $\forall X.A$, biến kiểu $X$ bị ràng buộc, với phạm vi $A$. Các biến kiểu tự do $\operatorname{FTV}(A)$ được định nghĩa như các biến tự do của một λ-hạng thức, và các kiểu chỉ khác nhau ở tên các biến ràng buộc được đồng nhất với nhau, như trong @def:ulc-alpha. Phép thế $A[X := B]$ thay các $X$ tự do trong $A$ bằng $B$ và đổi tên các biến ràng buộc của $A$ để không có biến tự do nào của $B$ bị bắt, như trong @def:ulc-substitution. Một kiểu có chứa $\forall$ là một **kiểu đa hình**.
:::

::: lean def:sysf-types
:::

Vậy $\forall X.X \to X$ và $\forall Y.Y \to Y$ là cùng một kiểu, và $(\forall Y.X \to Y)[X := Y] = \forall Z.Y \to Z$. Mũi tên kết hợp về bên phải, và $\forall X$ vươn sang phải xa nhất có thể: $\forall X.X \to X$ là $\forall X.(X \to X)$.

::: definition def:sysf-typing (Hệ F)
Các hạng thức của Hệ F theo phong cách Church là
$$ M, N ::= x \mid \lambda x{:}A.M \mid M N \mid \Lambda X.M \mid M\,[A]. $$
Hạng thức $\Lambda X.M$ ràng buộc $X$ trong $M$, và $M\,[A]$ áp dụng $M$ cho kiểu $A$. Một ngữ cảnh $\Gamma$ là một danh sách các biến hạng thức phân biệt kèm theo kiểu, và $\operatorname{FTV}(\Gamma)$ là tập các biến kiểu tự do trong các kiểu của nó. **Hệ F** suy dẫn các phán đoán $\Gamma \vdash M : A$ bằng các quy tắc var, ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ của @def:stlc-typing và hai quy tắc nữa:
$$ \dfrac{\Gamma \vdash M : A}{\Gamma \vdash \Lambda X.M : \forall X.A}\ {\forall}\mathrm{I}\ (X \notin \operatorname{FTV}(\Gamma)) \qquad \dfrac{\Gamma \vdash M : \forall X.A}{\Gamma \vdash M\,[B] : A[X := B]}\ {\forall}\mathrm{E} $$
Phép rút gọn $\to_\beta$ là quan hệ nhỏ nhất đóng dưới các phép tạo hạng thức và chứa hai quy tắc
$$ (\lambda x{:}A.M)\,N \to_\beta M[x := N], \qquad (\Lambda X.M)\,[B] \to_\beta M[X := B], $$
trong đó $M[X := B]$ thế $B$ cho $X$ trong các kiểu bên trong $M$. Khi cần phân biệt hai quy tắc, quy tắc thứ hai là một bước $\beta\forall$. Ta viết $\twoheadrightarrow_\beta$ cho không hoặc nhiều bước và $=_\beta$ cho quan hệ tương đương mà chúng sinh ra, như trong Chương 1.
:::

::: lean def:sysf-typing
:::

Mỗi dạng hạng thức có một quy tắc, nên hạng thức xác định quy tắc cuối cùng của một phép suy dẫn. Quy nạp theo $M$, một hạng thức có nhiều nhất một kiểu trong một ngữ cảnh, sai khác tên các biến kiểu ràng buộc, như trong @prop:stlc-unique-type. Điều kiện phụ của ${\forall}\mathrm{I}$ nói rằng kiểu $X$ là tùy ý: không có giả thiết nào của $\Gamma$ nói gì về nó. Nếu không có điều kiện này, $x : X \vdash x : X$ sẽ cho $x : X \vdash \Lambda X.x : \forall X.X$, rồi $x : X \vdash (\Lambda X.x)\,[\mathrm{Bool}] : \mathrm{Bool}$ với kiểu $\mathrm{Bool}$ của @sec:sysf-encodings, và hạng thức $\Lambda X.\lambda x{:}X.(\Lambda X.x)\,[\mathrm{Bool}]$ sẽ có kiểu $\forall X.X \to \mathrm{Bool}$, dù nó trả về đối số của nó. Quy tắc vẫn áp dụng được cho $\Lambda X.x$ trong ngữ cảnh $x : X$ sau khi đổi tên thành $\Lambda X_1.x$, và nó cho kiểu vô hại $\forall X_1.X$.

## Một bộ kiểm tra

Bộ kiểm tra của `examples/F7/sysf` là bộ kiểm tra của Chương 2 thêm hai trường hợp. Một hạng thức của thư viện, chẳng hạn `id` hay một số, là một lá `def` với kiểu trong định nghĩa của nó. Đây là các trường hợp mới:

```go file=examples/F7/sysf/check.go region=sysf-check
case TLam:
    if g.freeIn(m.Name) { // rename the bound variable, so that it is not free in g
        y := fresh(m.Name, func(z string) bool { return g.freeIn(z) || ftv(z, m.M) })
        m = TL(y, SubstT(m.M, m.Name, TV(y)))
        d.Term = m
    }
    p, err := Check(g, m.M)
    if err != nil {
        return nil, err
    }
    d.Rule, d.Type, d.Premises = "∀I", All(m.Name, p.Type), []*Deriv{p}
case TApp:
    p, err := Check(g, m.M)
    if err != nil {
        return nil, err
    }
    if p.Type.Kind != Forall {
        return nil, fmt.Errorf("(∀E) %s has type %s, not a type ∀X.A", m.M, p.Type)
    }
    d.Rule, d.Type, d.Premises = "∀E", TSubst(p.Type.R, p.Type.Name, m.Ann), []*Deriv{p}
```

::: algorithm alg:sysf-check (Kiểm tra kiểu trong Hệ F)
`Check(g, m)` đi theo quy tắc duy nhất cho dạng của `m`, kiểm tra các tiền đề trước, và trả về phép suy dẫn hoặc quy tắc bị thất bại. Tại $\Lambda X.M$, nó đổi tên $X$ khi $X$ tự do trong $\Gamma$; tại $M\,[B]$, nó đòi một kiểu $\forall X.A$ cho $M$ và thế $B$ cho $X$ bằng phép thế tránh bắt biến `TSubst`. Nó thăm mỗi hạng thức con một lần, và tại mỗi hạng thức con nó so sánh hoặc thế các kiểu.
:::

::: lean alg:sysf-check
:::

Lệnh `sysf -check "id [Nat] 2"` in ra phép suy dẫn, với các tiền đề được thụt lề bên dưới kết luận của chúng:

```text
(→E) ⊢ id [Nat] 2 : Nat
  (∀E) ⊢ id [Nat] : Nat → Nat
    (def) ⊢ id : ∀X.X → X
  (def) ⊢ 2 : Nat
```

Kiểu $\mathrm{Nat}$ được định nghĩa trong @sec:sysf-encodings. Hạng thức $\lambda x{:}\forall X.X \to X.x\,[\forall X.X \to X]\,x$ có kiểu $(\forall X.X \to X) \to \forall X.X \to X$: nó áp dụng đối số của nó cho chính nó, sau khi lấy một thể hiện ở kiểu của đối số. Bản xóa kiểu $\lambda x.x x$ của nó không có kiểu đơn giản nào.

## Phép thế và tính bảo toàn kiểu qua rút gọn

::: proposition prop:sysf-substitution (Phép thế)
1. Nếu $\Gamma, x : A \vdash M : B$ và $\Gamma \vdash N : A$ thì $\Gamma \vdash M[x := N] : B$.
2. Nếu $\Gamma \vdash M : A$ thì $\Gamma[X := B] \vdash M[X := B] : A[X := B]$, trong đó $\Gamma[X := B]$ thế trong từng kiểu của $\Gamma$.
:::

::: proof
1. Quy nạp theo $M$, như trong @prop:stlc-substitution, với hai trường hợp nữa. Nếu $M = \Lambda Y.P$, đổi tên $Y$ để nó không tự do trong $\Gamma$, $A$ hay $N$. Khi đó $B = \forall Y.C$ với $\Gamma, x : A \vdash P : C$; giả thiết quy nạp cho $\Gamma \vdash P[x := N] : C$, và ${\forall}\mathrm{I}$ áp dụng được, vì $Y \notin \operatorname{FTV}(\Gamma)$. Nếu $M = P\,[C]$, áp dụng giả thiết quy nạp cho $P$ rồi dùng ${\forall}\mathrm{E}$.
2. Quy nạp theo phép suy dẫn. Với var, $x : A$ trong $\Gamma$ cho $x : A[X := B]$ trong $\Gamma[X := B]$. Các quy tắc cho $\to$ giao hoán với phép thế. Với ${\forall}\mathrm{I}$, cho $M = \Lambda Y.P$ và $A = \forall Y.C$ với $\Gamma \vdash P : C$ và $Y \notin \operatorname{FTV}(\Gamma)$; đổi tên $Y$ để cũng có $Y \ne X$ và $Y \notin \operatorname{FTV}(B)$. Giả thiết quy nạp cho $\Gamma[X := B] \vdash P[X := B] : C[X := B]$, và $Y$ không tự do trong $\Gamma[X := B]$, nên ${\forall}\mathrm{I}$ cho kiểu $\forall Y.C[X := B] = A[X := B]$. Với ${\forall}\mathrm{E}$, cho $M = P\,[D]$ và $A = C[Y := D]$ với $\Gamma \vdash P : \forall Y.C$, với $Y$ được đổi tên như trước. Giả thiết quy nạp và ${\forall}\mathrm{E}$ cho kiểu $C[X := B][Y := D[X := B]]$, bằng $C[Y := D][X := B]$ theo bổ đề thế cho các kiểu, được chứng minh bằng quy nạp theo $C$ như @thm:ulc-substitution-lemma.
:::

::: lean prop:sysf-substitution
:::

::: theorem thm:sysf-subject-reduction (Tính bảo toàn kiểu qua rút gọn)
Nếu $\Gamma \vdash M : A$ và $M \to_\beta N$ thì $\Gamma \vdash N : A$.
:::

::: proof
Quy nạp theo bước rút gọn, đồng thời cho mọi $\Gamma$ và $A$. Một bước $\beta$ tại gốc là trường hợp của @thm:stlc-subject-reduction, với phần 1 của @prop:sysf-substitution. Với một bước $\beta\forall$ tại gốc, $M = (\Lambda X.P)\,[B]$ và $N = P[X := B]$. Quy tắc cuối cùng của phép suy dẫn là ${\forall}\mathrm{E}$, nên $A = C[X := B]$ với $\Gamma \vdash \Lambda X.P : \forall X.C$, và quy tắc ngay trên nó là ${\forall}\mathrm{I}$, nên $\Gamma \vdash P : C$ với $X \notin \operatorname{FTV}(\Gamma)$, sau khi đổi tên $X$ đồng thời trong $P$ và $C$. Phần 2 cho $\Gamma[X := B] \vdash P[X := B] : C[X := B]$, và $\Gamma[X := B] = \Gamma$ vì $X$ không tự do trong $\Gamma$. Một bước bên trong một hạng thức suy ra từ giả thiết quy nạp và quy tắc cho dạng của hạng thức, như trong @thm:stlc-subject-reduction. Với $\Lambda X.P$ và $P\,[B]$, các quy tắc là ${\forall}\mathrm{I}$ và ${\forall}\mathrm{E}$, và điều kiện phụ của ${\forall}\mathrm{I}$ vẫn đúng, vì $\Gamma$ không đổi.
:::

::: lean thm:sysf-subject-reduction
:::

Phép kiểm thử `TestArithmetic` của gói kiểm tra định lý dọc theo mỗi dãy rút gọn mà nó thực hiện: mọi hạng thức của dãy rút gọn đều nhận kiểu của hạng thức đầu tiên.

::: theorem thm:sysf-church-rosser (Church-Rosser cho Hệ F) {lean="none: chứng minh cần phép rút gọn song song cho các hạng thức và kiểu của System F cùng các bổ đề về hai loại phép thế, một việc dài"}
Nếu $M \twoheadrightarrow_\beta N_1$ và $M \twoheadrightarrow_\beta N_2$ thì $N_1 \twoheadrightarrow_\beta P$ và $N_2 \twoheadrightarrow_\beta P$ với một $P$ nào đó.
:::

::: proof
Chứng minh của @thm:ulc-church-rosser vẫn đi qua được. Thêm vào phép rút gọn song song của @def:ulc-parallel các quy tắc: $\Lambda X.M \Rightarrow \Lambda X.M'$ và $M\,[B] \Rightarrow M'\,[B]$ nếu $M \Rightarrow M'$, và $(\Lambda X.M)\,[B] \Rightarrow M'[X := B]$ nếu $M \Rightarrow M'$. Thêm vào khai triển đầy đủ các mục $(\Lambda X.M)^* = \Lambda X.M^*$, $((\Lambda X.M)\,[B])^* = M^*[X := B]$, và $(M\,[B])^* = M^*\,[B]$ khi $M$ không phải là một $\Lambda$. @lem:ulc-parallel đúng với thêm một phần, rằng $M \Rightarrow M'$ cho $M[X := B] \Rightarrow M'[X := B]$, được chứng minh bằng quy nạp theo các quy tắc của $\Rightarrow$; các kiểu không bị rút gọn, nên một phép thế trong các kiểu không làm thay đổi các redex. Trong chứng minh của @thm:ulc-triangle, trường hợp mới $M = (\Lambda X.P)\,[B]$ là trường hợp 4 với phần này thay cho phần 3 của @lem:ulc-parallel. Phần còn lại của chứng minh giữ nguyên.
:::

## Phong cách Church và phong cách Curry

Bản xóa kiểu $|M|$ của một hạng thức bỏ đi các kiểu của nó: $|x| = x$, $|\lambda x{:}A.M| = \lambda x.|M|$, $|M N| = |M|\,|N|$, $|\Lambda X.M| = |M|$ và $|M\,[A]| = |M|$. Một bước $\beta$ của $M$ cho một bước $\beta$ của $|M|$, và một bước $\beta\forall$ không làm thay đổi $|M|$. Vậy một dãy rút gọn của $M$ và dãy rút gọn của $|M|$ mà nó sinh ra có cùng số bước $\beta$, và dãy rút gọn có kiểu có thêm các bước $\beta\forall$. Với $\mathrm{add}\,\overline{2}\,\overline{3}$ và $\mathrm{mul}\,\overline{2}\,\overline{3}$, `sysf -norm` đếm được $10$ và $30$ bước $\beta$, với $3$ và $9$ bước $\beta\forall$, và $10$ và $30$ bước đã xóa kiểu.

Theo phong cách Curry, các hạng thức là các λ-hạng thức thuần, và các quy tắc cho $\forall$ không làm thay đổi hạng thức:
$$ \dfrac{\Gamma \vdash M : A}{\Gamma \vdash M : \forall X.A}\ (X \notin \operatorname{FTV}(\Gamma)) \qquad \dfrac{\Gamma \vdash M : \forall X.A}{\Gamma \vdash M : A[X := B]} $$
Quy nạp theo các phép suy dẫn, $\Gamma \vdash M : A$ đúng theo phong cách Curry đúng khi $M = |M'|$ với một hạng thức phong cách Church $M'$ có $\Gamma \vdash M' : A$, trong đó các biến hạng thức trong $\Gamma$ mang cùng các kiểu. Các quy tắc của phong cách Curry không được dẫn dắt bởi cú pháp: không có gì trong $M$ cho thấy hai quy tắc mới được dùng ở đâu, hay với $B$ nào. Với các kiểu đơn giản, Chương 2 đã tìm các kiểu chính bằng phép hợp nhất. Với Hệ F, không có thuật toán như vậy.

::: theorem thm:sysf-wells (Wells) {lean="none: chứng minh cần một phép quy dẫn từ bài toán bán hợp nhất, một việc dài"}
Với các λ-hạng thức thuần $M$, việc có tồn tại $\Gamma$ và $A$ với $\Gamma \vdash M : A$ trong Hệ F phong cách Curry hay không là không quyết định được. Với $\Gamma$, $M$ và $A$ cho trước, việc $\Gamma \vdash M : A$ có đúng hay không cũng không quyết định được.
:::

Ta phát biểu định lý mà không chứng minh [@wells1999]. Chứng minh quy dẫn bài toán nửa hợp nhất, một bài toán không quyết định được về các phương trình giữa các hạng thức, về bài toán kiểm tra kiểu. Theo phong cách Church, @alg:sysf-check quyết định được cả hai câu hỏi, vì hạng thức mang theo các thể hiện. Đây là lý do Lean đòi các đối số kiểu, hoặc tìm chúng từ các đối số còn lại.

::: check chk:sysf-rules
1. Hãy cho phép suy dẫn của $\vdash \mathrm{id}\,[\forall X.X \to X]\,\mathrm{id} : \forall X.X \to X$.
2. $(\forall Y.X \to Y \to Z)[Z := Y]$ là gì?
3. $(\Lambda X.\lambda x{:}X.x)\,[A]\,N$ đi qua những bước $\beta$ và $\beta\forall$ nào, và bản xóa kiểu của các hạng thức là gì?
:::
