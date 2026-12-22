---
title: Bài tập
source: content/F7-type-theory/02-simple-types/exercises.md
source_hash: "177f9e92"
translator: agent
reviewed_by: ""
---

::: exercise exr:stlc-first-types {level=1}
Hãy suy dẫn mỗi phán đoán bằng các quy tắc của @def:stlc-typing, hoặc tìm quy tắc thất bại.

1. $\vdash \lambda x{:}o \to o.\lambda y{:}o.x y : (o \to o) \to o \to o$
2. $\vdash \lambda x{:}o.\lambda f{:}o \to o \to o.f x x : o \to (o \to o \to o) \to o$
3. $\vdash \lambda g{:}(o \to o) \to o.g(\lambda z{:}o.z) : ((o \to o) \to o) \to o$
4. $\vdash \lambda x{:}o \to o.x x : (o \to o) \to o$
:::

::: exercise exr:stlc-typable {level=1}
Hãy xác định hạng thức thuần nào trong các hạng thức sau có một kiểu theo phong cách Curry. Hãy cho kiểu chính của mỗi hạng thức có kiểu, bằng @alg:stlc-infer, và nói vì sao các hạng thức còn lại không có kiểu.

1. $\lambda x.\lambda y.y x$
2. $\lambda x.x(\lambda y.y)$
3. $\lambda x.\lambda y.x y y$
4. $(\lambda x.\lambda y.y)(\lambda z.z z)$
5. $\lambda f.\lambda x.x$
:::

::: exercise exr:stlc-twice {level=1}
Cho $\mathit{twice} = \lambda f.\lambda x.f(f x)$, số Church không định kiểu $\overline{2}$.

1. Hãy tìm các kiểu chính của $\overline{0} = \lambda f.\lambda x.x$, $\overline{1} = \lambda f.\lambda x.f x$, $\overline{2}$ và $\overline{3}$. Vì sao kiểu chính của $\overline{1}$ tổng quát hơn kiểu chính của $\overline{2}$?
2. Hãy chứng tỏ rằng $\mathit{twice}\,\mathit{twice}$ có một kiểu theo phong cách Curry, và cho các kiểu của hai bản sao của $\mathit{twice}$ trong một phép suy dẫn kiểu chính của nó.
:::

::: exercise exr:stlc-church-s {level=2}
Hãy cho các phiên bản phong cách Church $S_{A,B,C}$ của $S = \lambda x.\lambda y.\lambda z.x z(y z)$ và $K_{A,B}$ của $K = \lambda x.\lambda y.x$, với các kiểu $A$, $B$ và $C$ trên các biến ràng buộc, và cho các kiểu của chúng. Rồi hãy chọn các kiểu của ba phần của $S K K$ sao cho hạng thức phong cách Church có kiểu $A \to A$. Hãy kiểm tra câu trả lời của bạn với $A = o$ bằng lệnh `stlc` của gói.
:::

::: exercise exr:stlc-expansion {level=2}
1. Hãy chứng tỏ rằng $(\lambda x.\lambda y.y)(\lambda z.z z) \to_\beta \lambda y.y$, trong đó kết quả rút gọn có một kiểu còn hạng thức thì không có.
2. Hãy làm tương tự với $(\lambda i.i\,i)(\lambda x.x) \to_\beta (\lambda x.x)(\lambda x.x)$, trong đó biến của redex xuất hiện trong thân của nó.
3. Theo phong cách Church, cho $\Gamma \vdash Q : A$, với $x \notin \operatorname{dom}(\Gamma)$ và không biến ràng buộc nào của $P$ là tự do trong $Q$. Hãy chứng minh rằng nếu $\Gamma \vdash P[x := Q] : B$, thì $\Gamma, x : A \vdash P : B$, và do đó $\Gamma \vdash (\lambda x{:}A.P) Q : B$. Trường hợp $P = x$ dùng mệnh đề nào của @sec:stlc-properties?
:::

::: exercise exr:stlc-skk {level=2}
Cho $M = S K K$, với $S$ và $K$ như trong @exr:stlc-church-s, được viết ra như một hạng thức thuần. Hãy viết kiểu $\tau(M)$ và năm phương trình của $E(M)$, đánh số các biến kiểu như trong ví dụ về $S$ ở @sec:stlc-inference, và giải chúng bằng @alg:stlc-infer. Hãy kiểm tra các bước bằng `go run ./F7/stlc/cmd/stlc -infer`, lệnh in chúng ra.
:::

::: exercise exr:stlc-weak-trace {level=2}
Hãy chạy @alg:stlc-normalize bằng tay trên hạng thức
$$ (\lambda x{:}o \to o.\lambda y{:}o.x(x y))((\lambda z{:}o \to o.z)(\lambda w{:}o.w)). $$
Hãy cho bậc của mỗi redex, cặp $(d, n)$ ở mỗi bước và dạng chuẩn tắc. Điều gì xảy ra với cặp đó nếu redex ở gốc được co trước?
:::

::: exercise exr:stlc-closed-normal {level=2}
Hãy dùng phương pháp của chứng minh của @lem:stlc-closed-normal để liệt kê các hạng thức phong cách Church chuẩn tắc đóng của mỗi kiểu.

1. $o \to o \to o$
2. $(o \to o) \to o$
3. $o \to (o \to o) \to o$
:::

::: exercise exr:stlc-infer-combinators {level=2 compute=true}
Hãy tìm các kiểu chính của $S K$, $K I$, $C = \lambda x.\lambda y.\lambda z.x z y$, $B = \lambda x.\lambda y.\lambda z.x(y z)$ và $\lambda x.\lambda y.x(\lambda z.y)$, với $I = \lambda x.x$, bằng tay với $C$ và $B$, và bằng `go run ./F7/stlc/cmd/stlc -infer` với cả năm. Kiểu nào trong năm kiểu là trường hợp riêng của nhau?
:::

::: exercise exr:stlc-tower-count {level=2 compute=true}
Hãy chạy chiến lược của @alg:stlc-normalize bằng lệnh `stlc -weak` trên các hạng thức $2_{o \to o}\,3_o$, $3_{o \to o}\,2_o$ và $3_{o \to o}\,3_o$, trong đó $3_A = \lambda f{:}A \to A.\lambda x{:}A.f(f(f x))$. Với mỗi hạng thức, hãy cho số bước, các cặp của bốn bước đầu tiên, và số Church mà dạng chuẩn tắc là. Hãy kiểm tra các số Church đó với quy tắc $\overline{m}\,\overline{n}$ rút gọn về $\overline{n^m}$.
:::

::: exercise exr:stlc-lean-numerals {level=2 lean=true}
Trong Lean, hãy định nghĩa `Num (α : Type) := (α → α) → α → α`, các số Church `two` và `four` với một kiểu ẩn, và một hàm `num : Nat → Num α` cho số Church của mỗi số tự nhiên. Hãy chứng minh `two (α := Nat → Nat) two = (four : Num Nat)` bằng `rfl`. Hãy định nghĩa `pow (m : Num (α → α)) (n : Num α) : Num α := m n`, và kiểm tra hai giá trị của nó bằng `rfl`. Rồi hãy thử `two (α := Nat) two`, và giải thích lỗi bằng @sec:stlc-weak.
:::

::: lean exr:stlc-lean-numerals
:::

::: exercise exr:stlc-strengthening {level=3}
Hãy chứng minh phần 3 của @prop:stlc-weakening: nếu $\Gamma \vdash M : A$ và $\Gamma'$ là phần của $\Gamma$ với các biến trong $\operatorname{FV}(M)$, thì $\Gamma' \vdash M : A$.
:::

::: exercise exr:stlc-unify-size {level=3}
Cho $D = \lambda y.\lambda f.f y y$, và cho $M_k = \lambda x.D(D(\cdots(D x)\cdots))$ với $k$ bản sao của $D$.

1. Hãy chứng tỏ rằng $D$ có kiểu chính $\alpha \to (\alpha \to \alpha \to \beta) \to \beta$, và kích thước của $M_k$ là $8k + 2$.
2. Hãy chứng minh rằng kiểu chính của $M_k$ có $3 \cdot 2^k - 1$ lần xuất hiện của các biến kiểu. Vậy kiểu chính, khi được viết ra như một cây, có thể lớn hơn hạng thức theo hàm mũ.
3. Hãy kiểm tra các kiểu của $M_1$, $M_2$ và $M_3$ bằng `stlc -infer`.
:::

::: exercise exr:stlc-creation {level=3}
Cho $M = \lambda x{:}o \to o.3_o(2_o\,x)$, với $3_o$ như trong @exr:stlc-tower-count.

1. Hãy tìm các redex của $M$ và bậc của chúng, và cặp $(d, n)$.
2. Hãy co redex bậc $d$ trái nhất, và chứng tỏ rằng hạng thức mới có cặp $(d, n + 1)$.
3. Hãy chứng minh rằng chứng minh của @thm:stlc-weak-normalization đúng với mọi chiến lược co một redex có bậc lớn nhất mà không chứa redex nào có bậc đó bên trong. Sau đó hãy chứng minh rằng redex có bậc lớn nhất bắt đầu xa nhất về bên phải là một redex như vậy.
:::

::: exercise exr:stlc-products {level=3}
Hãy thêm các kiểu tích $A \times B$, các cặp và các phép chiếu của @sec:stlc-rules vào phép tính chỉ có mũi tên, với các bước $\operatorname{fst} \langle M, N \rangle \to M$ và $\operatorname{snd} \langle M, N \rangle \to N$ bên cạnh β.

1. Hãy mở rộng @prop:stlc-generation và @thm:stlc-subject-reduction cho các hạng thức mới.
2. Gọi một hạng thức là trung tính nếu nó không phải là một phép trừu tượng hóa cũng không phải là một cặp, và cho $\mathrm{Red}_{A \times B}$ là tập các hạng thức $M$ với $\operatorname{fst} M \in \mathrm{Red}_A$ và $\operatorname{snd} M \in \mathrm{Red}_B$. Hãy chứng minh CR1 tới CR3 cho $A \times B$.
3. Hãy chứng minh rằng $\langle M, N \rangle \in \mathrm{Red}_{A \times B}$ khi $M \in \mathrm{Red}_A$ và $N \in \mathrm{Red}_B$, và mở rộng @thm:stlc-tait và @thm:stlc-strong-normalization.
:::

::: exercise exr:stlc-extended {level=3}
Hãy chứng minh một chiều của @thm:stlc-schwichtenberg: mọi đa thức mở rộng là định nghĩa được tại $N$. Hãy dùng các hạng thức $\mathit{add}$, $\mathit{mul}$ và $\mathit{zero}$ của @sec:stlc-expressive và hạng thức $\mathit{nz} = \lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.n\,(\lambda y{:}o.f x)\,x$ của @chk:stlc-expressive, và viết $\operatorname{ifzero}(f, g, h)$ bằng các tổng và các tích.
:::

::: exercise exr:stlc-tait1967 {level=4 source=tait1967}
Hệ T của Gödel là phép tính của @sec:stlc-expressive với kiểu cơ sở $\mathbb{N}$, các hằng $0$, $S$ và $R_A$, và hai bước của $R_A$ bên cạnh β. Hãy chứng minh rằng mọi hạng thức có kiểu của Hệ T là chuẩn hóa mạnh. Hãy luôn viết $S$ và $R_A$ với đủ các đối số của chúng, như $S\,n$ và $R_A\,a\,g\,n$. Hãy lấy $\mathrm{Red}_{\mathbb{N}} = \mathrm{SN}$, gọi một hạng thức là trung tính nếu nó không phải là một phép trừu tượng hóa, không phải là $0$ và không có dạng $S\,n$, và chứng tỏ rằng $R_A\,a\,g\,n \in \mathrm{Red}_A$ với mọi $a \in \mathrm{Red}_A$, $g \in \mathrm{Red}_{\mathbb{N} \to A \to A}$ và $n \in \mathrm{SN}$. Hãy dùng một phép quy nạp theo $\nu(a) + \nu(g) + \nu(n)$ bên trong một phép quy nạp theo số ký hiệu $S$ trong dạng chuẩn tắc của $n$, và nói phép quy nạp thứ hai cần ở đâu.
:::

::: exercise exr:stlc-milner {level=4 source=milner1978}
Hãy mở rộng các hạng thức thuần với $\operatorname{let} x = N \operatorname{in} M$, hạng thức rút gọn về $M[x := N]$. Một lược đồ kiểu là $\forall \alpha_1 \dots \alpha_n.A$, một ngữ cảnh cho mỗi biến một lược đồ kiểu, và các quy tắc là var, quy tắc cho $x$ một trường hợp riêng bất kỳ của lược đồ của nó, ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ cho các kiểu, và
$$ \dfrac{\Gamma \vdash N : A \quad \Gamma, x : \forall \vec{\alpha}.A \vdash M : B}{\Gamma \vdash \operatorname{let} x = N \operatorname{in} M : B}\ \mathrm{let}, $$
trong đó $\vec{\alpha}$ là các biến kiểu của $A$ không tự do trong $\Gamma$.

1. Hãy suy dẫn $\vdash \operatorname{let} i = \lambda x.x \operatorname{in} i\,i : \alpha \to \alpha$.
2. Hãy chứng minh rằng với $N$ đóng, $\vdash \operatorname{let} x = N \operatorname{in} M : B$ đúng khi và chỉ khi $N$ có một kiểu và $\vdash M[x := N] : B$ đúng, với $M$ không có $\operatorname{let}$.
3. Hãy mở rộng @alg:stlc-infer cho $\operatorname{let}$: suy luận kiểu chính của $N$ trước, tổng quát hóa các biến tự do của nó, và cho mỗi lần xuất hiện của $x$ trong $M$ một trường hợp riêng mới. Đây là thuật toán W của Milner.
:::
