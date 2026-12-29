---
title: "Phán đoán"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/02-mltt-judgements.md
source_hash: "f4dd73da"
translator: agent
reviewed_by: ""
---

Một lý thuyết kiểu phát biểu các sự kiện của nó dưới dạng phán đoán. Một phán đoán không phải là một phát biểu bên trong lý thuyết. Nó là một phát biểu về lý thuyết, được dẫn ra bằng một quy tắc và được một bộ kiểm tra xác nhận. Cuốn sách này dùng bốn loại phán đoán. F7 đã nêu quy tắc của phần lớn các loại này cho các hệ của nó (@def:cic-judgement, @def:dept-conversion), và ở đây ta cố định các dạng mà cuốn sách dùng.

## Ngữ cảnh và bốn dạng

Một *ngữ cảnh* $\Gamma$ là một danh sách $x_1 : A_1, \dots, x_n : A_n$ gồm các biến đôi một khác nhau cùng với kiểu của chúng. Mỗi kiểu $A_k$ có thể dùng các biến $x_1, \dots, x_{k-1}$ đứng trước nó. Ngữ cảnh rỗng cũng được phép, và khi đó ta không viết gì trước dấu $\vdash$. Bốn dạng phán đoán là

$$ \Gamma \vdash A \ \mathsf{type}, \qquad \Gamma \vdash A \equiv B \ \mathsf{type}, \qquad \Gamma \vdash a : A, \qquad \Gamma \vdash a \equiv b : A. $$

Ta đọc chúng như sau. Trong ngữ cảnh $\Gamma$, $A$ là một kiểu; $A$ và $B$ là cùng một kiểu; $a$ là một phần tử của $A$; $a$ và $b$ là cùng một phần tử của $A$. @fig:mltt-judgements cho một ví dụ của mỗi dạng.

::: figure fig:mltt-judgements {fig=f11-mltt-judgements width=1.0}
Bốn dạng phán đoán, mỗi dạng có một ví dụ. Một phán đoán $A \ \mathsf{type}$ nói rằng $A$ là một kiểu. Một phán đoán $A \equiv B \ \mathsf{type}$ nói rằng hai biểu thức gọi tên cùng một kiểu; ở đây kiểu hàm $\mathbf{2} \to \mathbf{2}$ theo định nghĩa là một kiểu Π. Một phán đoán $a : A$ cho một phần tử của một kiểu, ở đây trong một ngữ cảnh có một biến $x$. Một phán đoán $a \equiv b : A$ nói rằng hai phần tử là một, chỉ nhờ phép tính.
:::

Từ @sec:mltt-universes trở đi, mỗi kiểu nằm trong một vũ trụ $\mathcal{U}_i$, và ta viết $\Gamma \vdash A : \mathcal{U}_i$ thay cho $\Gamma \vdash A \ \mathsf{type}$. Một *họ* kiểu trên $A$ là một kiểu $B$ trong ngữ cảnh $\Gamma, x : A$. Ta viết $B(x)$ cho họ đó, và viết $B(a)$ cho kết quả của phép thế $B[x := a]$.

Các quy tắc cấu trúc là các quy tắc của F7, Chương 7 và 9. Một biến của ngữ cảnh là một phần tử của kiểu của nó. Một phán đoán vẫn đúng khi ta thêm một biến vào ngữ cảnh. Quy tắc thế cũng đúng: từ $\Gamma, x : A \vdash b : B(x)$ và $\Gamma \vdash a : A$ ta được $\Gamma \vdash b[x := a] : B(a)$, và với ba dạng kia cũng vậy. Đẳng thức phán đoán có tính phản xạ, đối xứng và bắc cầu, và mỗi phép dựng của lý thuyết đều bảo toàn nó. Cuối cùng, *quy tắc chuyển đổi* đưa một phần tử từ một kiểu sang một kiểu bằng nó theo phán đoán: từ $\Gamma \vdash a : A$ và $\Gamma \vdash A \equiv B \ \mathsf{type}$ ta được $\Gamma \vdash a : B$.

## Hai loại đẳng thức

Phán đoán $a \equiv b : A$ và kiểu $a =_A b$ là hai thứ khác nhau, và cuốn sách cần cả hai. Ta nhắc lại ngay kiểu đồng nhất của F7 (@def:idty-identity), còn @sec:mltt-identity nêu đầy đủ các quy tắc của nó. Với $a, b : A$ có một kiểu $a =_A b$, và với mỗi $a : A$ có một phần tử $\mathrm{refl}_a : a =_A a$. Ta viết $a = b$ khi kiểu $A$ đã rõ. Một phần tử $p : a = b$ là một *đường* từ $a$ tới $b$.

Một đẳng thức phán đoán là một sự kiện về hai biểu thức. F4 gọi nó là đẳng thức định nghĩa. Một bộ kiểm tra thử nó bằng cách tính: nó mở các định nghĩa, áp dụng các quy tắc tính, rồi so sánh các kết quả. Đẳng thức phán đoán không bao giờ là một giả thiết. Một ngữ cảnh liệt kê các biến cùng với kiểu của chúng, mà $a \equiv b$ không phải là một kiểu, nên không ngữ cảnh nào giả thiết được nó. Không chứng minh bằng quy nạp nào cho ta được nó, vì quy nạp chỉ tạo ra các phần tử của các kiểu.

Một đường là một phần tử của một kiểu. Nó có thể là một giả thiết $p : a = b$ trong một ngữ cảnh, một hàm có thể tạo ra nó, và các chương sau đếm các đường. Hai loại đẳng thức gặp nhau ở một quy tắc. Nếu $a \equiv b : A$, thì hai kiểu $a = a$ và $a = b$ bằng nhau theo phán đoán, nên quy tắc chuyển đổi cho $\mathrm{refl}_a : a = b$. Chiều ngược lại không đúng. Trong @sec:mltt-data, với một biến $n : \mathbb{N}$, ta dựng một đường $0 + n = n$, nhưng $0 + n \equiv n$ không phải là một phán đoán của lý thuyết.

## Định nghĩa

Một *định nghĩa* $c := t$ đưa vào một tên mới $c$ cho một hạng thức $t$, cùng với phán đoán $c \equiv t$. Đây là quy tắc δ của F7 (@def:dept-conversion). Ta viết $f(x) := t$ cho định nghĩa $f := \lambda x.\, t$, nên $f(a) \equiv t[x := a]$ theo quy tắc β của @sec:mltt-pi-sigma. Một định nghĩa theo trường hợp, như định nghĩa của $\mathrm{exch}$ trong @sec:mltt-opening, là một cách viết ngắn cho việc áp dụng một hàm khử. Các dòng của nó trở thành phán đoán nhờ quy tắc sau.

::: definition def:mltt-computation-rule (Quy tắc tính theo phán đoán) {lean="none: a rule of the type theory, not a statement of Lean or Mathlib"}
Cho $T$ là một kiểu của chương này có các hàm tạo và một hàm khử. Đó là các kiểu $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, các kiểu tổng $A + B$, các kiểu Σ, $\mathbb{N}$, $\mathbb{Z}$ và các kiểu đồng nhất. Hàm khử của $T$ nhận một họ trên $T$, một trường hợp cho mỗi hàm tạo, và một phần tử của $T$. Một **quy tắc tính theo phán đoán** của $T$ nói hàm khử làm gì trên một hàm tạo. Khi áp dụng cho $c(a_1, \dots, a_k)$, giá trị của hàm khử bằng, theo phán đoán, trường hợp của $c$ tại $a_1, \dots, a_k$, trong đó hàm khử lại được áp dụng tại mỗi đối số $a_j$ có kiểu $T$.
:::

Quy tắc này là quy tắc ι của F7 (@def:indt-recursor), được viết như một phán đoán $\equiv$. Chẳng hạn, dòng thứ nhất của $\mathrm{exch}$ là quy tắc tính $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Mọi kiểu của chương này đều có các quy tắc tính dưới dạng phán đoán. Các kiểu quy nạp bậc cao (higher inductive type) của Chương 6 thì khác: các quy tắc của chúng trên điểm là phán đoán, nhưng các quy tắc của chúng trên đường chỉ đúng nhờ một đường. @sec:mltt-axioms liệt kê cả hai loại.

## Những gì ta không dùng từ Lean

Lean có một vũ trụ $\mathrm{Prop}$ với [[definitional-proof-irrelevance|tính không phân biệt chứng minh theo định nghĩa]]: hai chứng minh bất kỳ của cùng một mệnh đề bằng nhau theo phán đoán (@prop:univ-irrelevance). Cuốn sách này không có vũ trụ nào như vậy. Mỗi kiểu, kể cả mỗi kiểu đồng nhất, nằm trong một vũ trụ $\mathcal{U}_i$, và hai phần tử của một kiểu đồng nhất có thể khác nhau. Mục mở đầu cần đúng điều này. F7 đã chứng minh rằng tiên đề đơn trị mâu thuẫn với $\mathrm{Prop}$ của Lean (@thm:idty-not-lean). Vì vậy một bài tập bằng Lean của cuốn sách này chỉ dùng $\mathrm{Eq}$ của Lean cho những sự kiện không phụ thuộc vào số lượng các đường.

::: check chk:mltt-judgements

1. Hãy viết phán đoán nói rằng $\mathrm{exch}(1_{\mathbf{2}})$ và $0_{\mathbf{2}}$ là cùng một phần tử của $\mathbf{2}$. Nó thuộc dạng nào trong bốn dạng?
2. Hãy giải thích vì sao một ngữ cảnh không thể chứa giả thiết $x \equiv 0_{\mathbf{2}}$, trong khi nó có thể chứa $p : x = 0_{\mathbf{2}}$.
3. Chỉ ra rằng $\mathrm{refl}_{1_{\mathbf{2}}}$ là một phần tử của $\mathrm{exch}(0_{\mathbf{2}}) = 1_{\mathbf{2}}$. Hãy nêu tên mỗi quy tắc mà bộ kiểm tra dùng.
:::
