---
title: "Dữ liệu trong Hệ F"
source: content/F7-type-theory/05-system-f/03-sysf-encodings.md
source_hash: "f436a76a"
translator: agent
reviewed_by: ""
---

Hệ F không có kiểu cơ sở, vậy mà nó định nghĩa được giá trị chân lý, số, cặp, tổng và danh sách. Ý tưởng là định nghĩa một mẩu dữ liệu bằng những gì có thể làm với nó. Một giá trị chân lý được dùng để chọn giữa hai giá trị của một kiểu bất kỳ, nên kiểu các giá trị chân lý là kiểu của các bộ chọn. Một số $n$ được dùng để lặp một hàm $n$ lần, ở một kiểu bất kỳ, nên một số chính là bộ lặp của nó.

## Các phép mã hóa

::: definition def:sysf-encoding (Các phép mã hóa dữ liệu)
Các kiểu của giá trị chân lý, số tự nhiên, tích, tổng, danh sách và kiểu rỗng là
$$ \mathrm{Bool} = \forall X.X \to X \to X, \qquad \mathrm{Nat} = \forall X.(X \to X) \to X \to X, \qquad \bot = \forall X.X, $$
$$ \begin{gathered} A \times B = \forall X.(A \to B \to X) \to X, \qquad A + B = \forall X.(A \to X) \to (B \to X) \to X, \\ \mathrm{List}\,A = \forall X.(A \to X \to X) \to X \to X, \end{gathered} $$
trong đó $X$ không tự do trong $A$ hay $B$. Các hàm tạo là các hạng thức $\mathrm{true}$, $\mathrm{false}$, các số $\overline{n} = \Lambda X.\lambda f{:}X \to X.\lambda x{:}X.f^n x$, $\mathrm{succ}$, $\mathrm{pair}$, $\mathrm{inl}$, $\mathrm{inr}$, $\mathrm{nil}$ và $\mathrm{cons}$ của thư viện dưới đây. Đây là các **mã hóa phi vị từ** của các kiểu dữ liệu.
:::

::: lean def:sysf-encoding
:::

Bộ kiểm tra kiểu định kiểu cho mọi mục của thư viện, và `sysf -defs` in ra các kiểu, chẳng hạn $\mathrm{pair} : \forall A.\forall B.A \to B \to A \times B$ và $\mathrm{map} : \forall A.\forall B.(A \to B) \to \mathrm{List}\,A \to \mathrm{List}\,B$:

```go file=examples/F7/sysf/encode.go region=sysf-encode
// Defs is the library of encodings. An entry may use the names before it.
var Defs = [][2]string{
    {"id", "ΛX.λx:X.x"},
    {"true", "ΛX.λx:X.λy:X.x"},
    {"false", "ΛX.λx:X.λy:X.y"},
    {"not", "λb:Bool.b [Bool] false true"},
    {"succ", "λn:Nat.ΛX.λf:X → X.λx:X.f (n [X] f x)"},
    {"add", "λm:Nat.λn:Nat.m [Nat] succ n"},
    {"mul", "λm:Nat.λn:Nat.m [Nat] (add n) 0"},
    {"iszero", "λn:Nat.n [Bool] (λb:Bool.false) true"},
    {"pair", "ΛA.ΛB.λa:A.λb:B.ΛX.λk:A → B → X.k a b"},
    {"fst", "ΛA.ΛB.λp:A × B.p [A] (λa:A.λb:B.a)"},
    {"snd", "ΛA.ΛB.λp:A × B.p [B] (λa:A.λb:B.b)"},
    {"inl", "ΛA.ΛB.λa:A.ΛX.λf:A → X.λg:B → X.f a"},
    {"inr", "ΛA.ΛB.λb:B.ΛX.λf:A → X.λg:B → X.g b"},
    {"case", "ΛA.ΛB.ΛC.λs:A + B.λf:A → C.λg:B → C.s [C] f g"},
    {"step", "λp:Nat × Nat.pair [Nat] [Nat] (snd [Nat] [Nat] p) (succ (snd [Nat] [Nat] p))"},
    {"pred", "λn:Nat.fst [Nat] [Nat] (n [Nat × Nat] step (pair [Nat] [Nat] 0 0))"},
    {"nil", "ΛA.ΛX.λc:A → X → X.λn:X.n"},
    {"cons", "ΛA.λh:A.λt:List A.ΛX.λc:A → X → X.λn:X.c h (t [X] c n)"},
    {"map", "ΛA.ΛB.λf:A → B.λl:List A.l [List B] (λa:A.λr:List B.cons [B] (f a) r) (nil [B])"},
    {"append", "ΛA.λk:List A.λl:List A.k [List A] (cons [A]) l"},
    {"rev", "ΛA.λl:List A.l [List A → List A] (λa:A.λk:List A → List A.λr:List A.k (cons [A] a r)) (λr:List A.r) (nil [A])"},
    {"twice", "ΛA.λl:List A.append [A] l l"},
    {"exfalso", "ΛA.λe:∀X.X.e [A]"},
}
```

Mỗi kiểu cho biết dữ liệu của nó được dùng như thế nào. Một phần tử $p$ của $A \times B$ nhận một hàm $k : A \to B \to X$ và đưa cho hàm đó hai thành phần, nên $\mathrm{fst}$ truyền vào $\lambda a.\lambda b.a$. Một phần tử của $A + B$ nhận hai hàm và gọi một trong hai, nên phép phân tích trường hợp $\mathrm{case}$ chỉ chuyển tiếp chúng. Danh sách $[a_1, a_2, a_3]$, được dựng bằng $\mathrm{cons}$ và $\mathrm{nil}$, có dạng chuẩn tắc $\Lambda X.\lambda c.\lambda n.c\,a_1\,(c\,a_2\,(c\,a_3\,n))$, với các kiểu được lược đi: đó là phép gấp của danh sách với $c$ thay cho $\mathrm{cons}$ và $n$ thay cho $\mathrm{nil}$. Các bước
$$ \mathrm{fst}\,[A]\,[B]\,(\mathrm{pair}\,[A]\,[B]\,a\,b) \twoheadrightarrow_\beta a, \qquad \mathrm{case}\,[A]\,[B]\,[C]\,(\mathrm{inl}\,[A]\,[B]\,a)\,f\,g \twoheadrightarrow_\beta f\,a $$
là các phép rút gọn đường vòng của Chương 3, được thực hiện bằng $\beta$ và $\beta\forall$. Kiểu rỗng $\bot$ có phép loại bỏ $\mathrm{exfalso} : \forall A.\bot \to A$, hạng thức áp dụng đối số của nó cho $A$.

## Giá trị chân lý và số

Một hạng thức của Hệ F ở dạng chuẩn tắc khi nó không có redex. Như trong @lem:cuho-normal-shape, một hạng thức chuẩn tắc là $\lambda x{:}A.N$, $\Lambda X.N$, hoặc $x\,P_1 \cdots P_k$ với mỗi $P_i$ là một hạng thức chuẩn tắc hoặc một kiểu $[B]$. Nếu đầu của một phép áp dụng không phải là một biến thì nó là một $\lambda$ hoặc một $\Lambda$ được áp dụng cho một thứ gì đó. Trong một hạng thức có kiểu, một $\lambda$ chỉ được áp dụng cho hạng thức và một $\Lambda$ chỉ được áp dụng cho kiểu, nên đây là một redex.

::: proposition prop:sysf-booleans (Giá trị chân lý và số đóng chuẩn tắc)
1. Các hạng thức đóng chuẩn tắc của kiểu $\mathrm{Bool}$ là $\mathrm{true}$ và $\mathrm{false}$.
2. Các hạng thức đóng chuẩn tắc của kiểu $\mathrm{Nat}$ là các số $\overline{n}$ với $n \ge 0$ và $\Lambda X.\lambda f{:}X \to X.f$.
:::

::: proof
Một hạng thức đóng chuẩn tắc không phải là một biến được áp dụng cho các đối số, vì khi đó đầu của nó sẽ tự do. Vậy một hạng thức đóng chuẩn tắc của một kiểu $\forall X.A$ là $\Lambda X.N$ với $\vdash N : A$, và một hạng thức như vậy của một kiểu $A \to B$ là $\lambda x{:}A.N$, theo tính duy nhất của kiểu.

1. Một hạng thức đóng chuẩn tắc của $\mathrm{Bool}$ là $\Lambda X.\lambda x{:}X.N$ với $x : X \vdash N : X \to X$ và $N$ chuẩn tắc. Nếu $N$ là $x\,P_1 \cdots P_k$ thì $k = 0$ và $N$ sẽ có kiểu $X$, vốn không phải $X \to X$. Vậy $N = \lambda y{:}X.N'$ với $x : X, y : X \vdash N' : X$, và $N'$ là $x$ hoặc $y$, vì một $\lambda$ hay một $\Lambda$ không có kiểu $X$ và không biến nào nhận đối số.
2. Một hạng thức đóng chuẩn tắc của $\mathrm{Nat}$ là $\Lambda X.\lambda f{:}X \to X.N$ với $f : X \to X \vdash N : X \to X$. Hoặc $N = f$, hoặc $N = \lambda x{:}X.N'$ với $f : X \to X, x : X \vdash N' : X$. Trong trường hợp thứ hai, $N'$ là một biến được áp dụng cho các đối số, và quy nạp theo $N'$, nó là $x$ hoặc $f\,N''$ với một $N''$ như vậy, nên $N' = f^n x$ với một $n$ nào đó.
:::

::: lean prop:sysf-booleans
:::

Với định lý Girard của Chương 6, mọi hạng thức đóng có một dạng chuẩn tắc, và với @thm:sysf-church-rosser, dạng này là duy nhất. Vậy mọi hạng thức đóng của $\mathrm{Bool}$ rút gọn về đúng một trong hai $\mathrm{true}$ và $\mathrm{false}$.

::: proposition prop:sysf-numerals (Số học trên các số)
Với mọi kiểu $A$, mọi hạng thức đóng $f : A \to A$ và $a : A$, và mọi $m, n \ge 0$:

1. $\overline{n}\,[A]\,f\,a \twoheadrightarrow_\beta f^n a$;
2. $\mathrm{succ}\,\overline{n} \twoheadrightarrow_\beta \overline{n + 1}$, $\mathrm{add}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \overline{m + n}$ và $\mathrm{mul}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \overline{m n}$;
3. $\mathrm{iszero}\,\overline{0} \twoheadrightarrow_\beta \mathrm{true}$ và $\mathrm{iszero}\,\overline{n + 1} \twoheadrightarrow_\beta \mathrm{false}$.
:::

::: proof
1. Một bước $\beta\forall$ và hai bước $\beta$.
2. $\mathrm{succ}\,\overline{n}$ rút gọn về $\Lambda X.\lambda f.\lambda x.f\,(\overline{n}\,[X]\,f\,x)$, và phần 1 bên dưới các phép ràng buộc cho $\overline{n + 1}$. Theo phần 1, $\mathrm{add}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta \mathrm{succ}^m\,\overline{n}$, hạng thức rút gọn về $\overline{m + n}$ theo khẳng định thứ nhất, dùng $m$ lần. Tương tự, $\mathrm{mul}\,\overline{m}\,\overline{n} \twoheadrightarrow_\beta (\mathrm{add}\,\overline{n})^m\,\overline{0}$, hạng thức rút gọn về $\overline{m n}$ bằng quy nạp theo $m$.
3. Theo phần 1, $\mathrm{iszero}\,\overline{n} \twoheadrightarrow_\beta (\lambda b{:}\mathrm{Bool}.\mathrm{false})^n\,\mathrm{true}$, hạng thức này là $\mathrm{true}$ khi $n = 0$ và rút gọn về $\mathrm{false}$ trong trường hợp còn lại.
:::

::: lean prop:sysf-numerals
:::

Các số của Chương 2 có kiểu $N_A = (A \to A) \to A \to A$ với một $A$ cố định, và @prop:stlc-no-predecessor đã chỉ ra rằng hàm đứng trước không định nghĩa được trên chúng. Trong Hệ F, một số duy nhất được dùng ở mọi kiểu, và một hàm trên $\mathrm{Nat}$ có thể lặp ở một kiểu được dựng từ chính $\mathrm{Nat}$. Hàm đứng trước lặp trên các cặp: từ $(0, 0)$, bước $(a, b) \mapsto (b, b + 1)$ áp dụng $n$ lần cho $(n - 1, n)$ với $n \ge 1$, và thành phần thứ nhất là câu trả lời.

::: proposition prop:sysf-predecessor (Hàm đứng trước)
$\mathrm{pred}\,\overline{0} \twoheadrightarrow_\beta \overline{0}$, và $\mathrm{pred}\,\overline{n + 1} \twoheadrightarrow_\beta \overline{n}$ với mọi $n \ge 0$.
:::

::: proof
Viết $\langle a, b \rangle$ thay cho $\mathrm{pair}\,[\mathrm{Nat}]\,[\mathrm{Nat}]\,a\,b$, và $\mathrm{snd}$ và $\mathrm{fst}$ thay cho các thể hiện của chúng tại $\mathrm{Nat}$, $\mathrm{Nat}$. Nếu $p \twoheadrightarrow_\beta \langle \overline{a}, \overline{b} \rangle$ thì $\mathrm{step}\,p \twoheadrightarrow_\beta \langle \mathrm{snd}\,p, \mathrm{succ}\,(\mathrm{snd}\,p) \rangle \twoheadrightarrow_\beta \langle \overline{b}, \overline{b + 1} \rangle$ theo @prop:sysf-numerals. Quy nạp theo $k$, $\mathrm{step}^k \langle \overline{0}, \overline{0} \rangle$ rút gọn về $\langle \overline{0}, \overline{0} \rangle$ khi $k = 0$ và về $\langle \overline{k - 1}, \overline{k} \rangle$ khi $k \ge 1$. Bây giờ $\mathrm{pred}\,\overline{n} \twoheadrightarrow_\beta \mathrm{fst}\,(\overline{n}\,[\mathrm{Nat} \times \mathrm{Nat}]\,\mathrm{step}\,\langle \overline{0}, \overline{0} \rangle) \twoheadrightarrow_\beta \mathrm{fst}\,(\mathrm{step}^n \langle \overline{0}, \overline{0} \rangle)$ theo phần 1 của @prop:sysf-numerals, và $\mathrm{fst}$ lấy thành phần thứ nhất.
:::

::: lean prop:sysf-predecessor
:::

Lệnh `sysf -norm "pred 3"` rút gọn hạng thức theo thứ tự chuẩn tắc và in ra:

```text
type      Nat
typed     59 steps: 36 β, 23 β∀; normal true
typed nf  ΛX.λf:X → X.λx:X.f (f x)
erased    36 steps in normal order; normal true
value     2
```

Ta đọc giá trị từ dạng chuẩn tắc theo kiểu của nó. @fig:sysf-pred cho thấy số bước với $n = 0, \dots, 10$: mỗi đơn vị của $n$ tốn $10$ bước $\beta$ và $6$ bước $\beta\forall$. Vậy hàm đứng trước của phép mã hóa này mất thời gian tuyến tính theo $n$, trong khi trên kiểu quy nạp của các số trong F4, nó là một bước của bộ đệ quy.

::: figure fig:sysf-pred {fig=f7-sysf-pred width=1.0}
Các bước rút gọn của $\mathrm{pred}\,\overline{n}$ theo thứ tự chuẩn tắc với $n = 0, \dots, 10$, lấy từ `sysf -norm`: mọi bước của hạng thức có kiểu, và các bước $\beta$ của nó, bằng số bước của hạng thức đã xóa kiểu. Từ $n = 1$ trở đi, số bước có kiểu là $16 n + 11$ và số bước đã xóa kiểu là $10 n + 6$.
:::

Các hàm mà Hệ F định nghĩa được trên $\mathrm{Nat}$ vượt xa các đa thức mở rộng của @thm:stlc-schwichtenberg: hàm Ackermann định nghĩa được, bằng một phép lặp ở kiểu $\mathrm{Nat} \to \mathrm{Nat}$. Chương 6 phát biểu những hàm nào định nghĩa được.

::: check chk:sysf-encodings
1. Hãy viết $\mathrm{and} : \mathrm{Bool} \to \mathrm{Bool} \to \mathrm{Bool}$ với một thể hiện của đối số thứ nhất của nó.
2. Vì sao $\Lambda X.\lambda f{:}X \to X.f$ không phải là một số, và nó hành xử giống số nào?
3. Hạng thức nào của thư viện là $[a, b]$ trong phép mã hóa danh sách, và $\mathrm{append}\,[A]\,[a]\,[b]$ ở dạng chuẩn tắc là gì?
:::
