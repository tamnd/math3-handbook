---
title: Bài tập
source: content/F7-type-theory/05-system-f/exercises.md
source_hash: "06abccbc"
translator: agent
reviewed_by: ""
---

::: exercise exr:sysf-derive {level=1}
Hãy cho các phép suy dẫn của $\vdash \mathrm{id}\,[\mathrm{Bool}]\,\mathrm{true} : \mathrm{Bool}$ và của $\vdash \mathrm{comp} : \forall X.\forall Y.\forall Z.(Y \to Z) \to (X \to Y) \to X \to Z$, với $\mathrm{comp}$ như trong @sec:sysf-why. Hãy gọi tên quy tắc ở mỗi bước, và so sánh với `sysf -check`.
:::

::: exercise exr:sysf-typable {level=1}
Với mỗi hạng thức, hãy cho kiểu của nó, hoặc quy tắc mà tại đó mọi cố gắng đều thất bại và lý do.

1. $\Lambda X.\lambda x{:}X.\lambda f{:}X \to X.f\,(f\,x)$
2. $\lambda x{:}\forall X.X \to X.x\,x$
3. $\Lambda X.\lambda x{:}X.x\,[X]$
:::

::: exercise exr:sysf-bool-ops {level=1}
Hãy viết $\mathrm{or} : \mathrm{Bool} \to \mathrm{Bool} \to \mathrm{Bool}$ với một thể hiện của đối số thứ nhất. Hãy rút gọn $\mathrm{or}\,\mathrm{false}\,\mathrm{true}$ bằng tay theo thứ tự chuẩn, đếm các bước $\beta$ và $\beta\forall$, và so sánh với `sysf -norm`.
:::

::: exercise exr:sysf-exp {level=2}
Cho $\mathrm{exp}_1 = \lambda m{:}\mathrm{Nat}.\lambda n{:}\mathrm{Nat}.n\,[\mathrm{Nat}]\,(\mathrm{mul}\,m)\,\overline{1}$ và $\mathrm{exp}_2 = \lambda m{:}\mathrm{Nat}.\lambda n{:}\mathrm{Nat}.\Lambda X.n\,[X \to X]\,(m\,[X])$.

1. Hãy chứng tỏ rằng cả hai đều có kiểu $\mathrm{Nat} \to \mathrm{Nat} \to \mathrm{Nat}$, và cả hai đều gửi $\overline{m}$, $\overline{n}$ tới một hạng thức β-bằng $\overline{m^n}$ khi $n \ge 1$. $\mathrm{exp}_2$ cho gì khi $n = 0$?
2. Hãy đếm số bước của cả hai trên $\overline{2}$, $\overline{3}$ bằng `sysf -norm`, và giải thích sự khác biệt.
3. Hạng thức nào trong hai hạng thức có thể được định kiểu trong phép tính λ có kiểu đơn giản, với $\mathrm{Nat}$ được thay bằng $N_A$ cho một $A$ cố định?
:::

::: exercise exr:sysf-sum-swap {level=2}
Hãy viết một hạng thức đóng $\mathrm{swap} : \forall A.\forall B.A + B \to B + A$ bằng thư viện của @sec:sysf-encodings, và chứng tỏ rằng $\mathrm{swap}\,[A]\,[B]\,(\mathrm{inl}\,[A]\,[B]\,a) =_\beta \mathrm{inr}\,[B]\,[A]\,a$. Hãy kiểm tra trường hợp $A = \mathrm{Nat}$, $B = \mathrm{Bool}$, $a = \overline{2}$ bằng `sysf -norm`.
:::

::: exercise exr:sysf-two-points {level=2}
Cho $\vdash M : \mathrm{Bool}$. Bằng @thm:sysf-abstraction và quan hệ $R : \mathrm{Bool} \leftrightarrow B$ gồm các cặp $(u, v)$ với $u\,[B]\,b\,c =_\beta v$, hãy chứng tỏ rằng $M\,[B]\,b\,c =_\beta M\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}\,[B]\,b\,c$ với mọi kiểu đóng $B$ và mọi hạng thức đóng $b$, $c$ có kiểu $B$. Không dùng tính chuẩn hóa.
:::

::: exercise exr:sysf-exists {level=2}
Cho $T = \exists Y.Y \times (Y \to \mathrm{Bool})$, một kiểu của các đối tượng có một trạng thái ẩn và một phương thức.

1. Hãy chứng tỏ rằng $\mathrm{pack} = \Lambda X.\lambda k{:}(\forall Y.Y \times (Y \to \mathrm{Bool}) \to X).k\,[\mathrm{Bool}]\,(\mathrm{pair}\,[\mathrm{Bool}]\,[\mathrm{Bool} \to \mathrm{Bool}]\,\mathrm{true}\,\mathrm{not})$ có kiểu $T$, bằng phần 4 của @prop:sysf-connectives.
2. Hãy viết một hạng thức đóng $\mathrm{run} : T \to \mathrm{Bool}$ áp dụng phương thức lên trạng thái, và rút gọn $\mathrm{run}\,\mathrm{pack}$ bằng `sysf -norm`.
3. Vì sao quy tắc loại bỏ của $\exists$ không cho phép một chương trình lấy trạng thái ra khỏi một hạng thức có kiểu $T$?
:::

::: exercise exr:sysf-lean-connectives {level=2 lean=true}
Theo phong cách của @sec:sysf-logic, hãy định nghĩa trong Lean `ImpOr (A B : Prop) : Prop` và `ImpEx {α : Type} (P : α → Prop) : Prop` bằng các định nghĩa phi vị từ của $\vee$ và $\exists$, chứng minh `ImpOr A B ↔ A ∨ B` và `ImpEx P ↔ ∃ a, P a`, và kiểm tra bằng `#print axioms` rằng các chứng minh không dùng tiên đề nào.
:::

::: lean exr:sysf-lean-connectives
:::

::: exercise exr:sysf-erasure {level=3}
1. Hãy chứng tỏ rằng $|M[x := N]| = |M|[x := |N|]$ và $|M[X := B]| = |M|$.
2. Hãy chứng tỏ rằng một bước $\beta$ $M \to_\beta N$ cho $|M| \to_\beta |N|$, và một bước $\beta\forall$ cho $|M| = |N|$.
3. Hãy chứng tỏ rằng mọi phép rút gọn chỉ dùng các bước $\beta\forall$ đều hữu hạn.
4. Hãy kết luận rằng $M$ chuẩn hóa mạnh nếu $|M|$ chuẩn hóa mạnh.
:::

::: exercise exr:sysf-numeral-free {level=3}
Cho $\vdash M : \mathrm{Nat}$, và cho $h : B \to C$, $k : B \to B$, $k' : C \to C$ và $b : B$ là các hạng thức đóng với $h\,(k\,u) =_\beta k'\,(h\,u)$ với mọi hạng thức đóng $u$ có kiểu $B$. Hãy chứng tỏ rằng $h\,(M\,[B]\,k\,b) =_\beta M\,[C]\,k'\,(h\,b)$. Điều này nói gì với $M = \overline{n}$, và với $M = \Lambda X.\lambda f{:}X \to X.f$?
:::

::: exercise exr:sysf-identity-extension {level=3}
Hãy chứng tỏ rằng $(b, b\,[\mathrm{Bool}]\,\mathrm{true}\,\mathrm{false}) \in [\![\mathrm{Bool}]\!]$ với mọi hạng thức đóng $b$ có kiểu $\mathrm{Bool}$, không dùng tính chuẩn hóa. Hãy dùng @thm:sysf-abstraction cho $b$ và, với $R : B \leftrightarrow C$ và $(u, u'), (v, v') \in R$ cho trước, quan hệ $R'' : B \leftrightarrow \mathrm{Bool}$ gồm các cặp $(x, y)$ với $(x, y\,[C]\,u'\,v') \in R$.
:::

::: exercise exr:sysf-filter {level=3}
Hãy phát biểu và chứng minh định lý miễn phí của kiểu $\forall X.(X \to \mathrm{Bool}) \to \mathrm{List}\,X \to \mathrm{List}\,X$, theo dạng của @prop:sysf-map. Với một hạng thức $s$ có kiểu này, các hạng thức đóng $f : B \to C$ và $p : C \to \mathrm{Bool}$, và các danh sách chuẩn $l$ và $l'$ như ở đó, hãy liên hệ $\mathrm{map}\,[B]\,[C]\,f\,(s\,[B]\,(\lambda u{:}B.p\,(f\,u))\,l)$ với $s\,[C]\,p\,l'$. Định lý nói gì về một hàm lọc một danh sách?
:::

::: exercise exr:sysf-wadler1989 {level=4 source=wadler1989b}
Cho $\vdash m : \forall X.\forall Y.(X \to Y) \to \mathrm{List}\,X \to \mathrm{List}\,Y$, cho $f : B \to C$ là một hạng thức đóng và $l = [b_1, \dots, b_n]_B$. Hãy chứng tỏ rằng
$$ m\,[B]\,[C]\,f\,l\,[\mathrm{List}\,C]\,(\mathrm{cons}\,[C])\,(\mathrm{nil}\,[C]) =_\beta \mathrm{map}\,[B]\,[C]\,f\,(m\,[B]\,[B]\,(\lambda x{:}B.x)\,l). $$
Vậy một hạng thức có kiểu của $\mathrm{map}$ được xác định, sai khác việc dựng lại, bởi những gì nó làm với hàm đồng nhất. Hãy dùng @thm:sysf-abstraction với $X$ được gửi tới quan hệ β-bằng nhau trên $B$ và $Y$ được gửi tới đồ thị của $f$.
:::

::: exercise exr:sysf-reynolds1984 {level=4 source=reynolds1984}
Cho $D$ là một tập có ít nhất hai phần tử, và cho $F(S) = (S \to D) \to D$ với các tập $S$, trong đó $S \to D$ là tập mọi hàm. Với $g \colon S \to S'$, đặt $F(g)(\varphi) = \lambda q.\varphi(q \circ g)$.

1. Hãy chứng tỏ rằng $F$ là một hàm tử từ $\mathsf{Set}$ tới $\mathsf{Set}$.
2. Một $F$-đại số là một tập $T$ cùng một hàm $\mathrm{in} \colon F(T) \to T$, và nó là một đại số đầu nếu với mỗi đại số $(S, a)$ có đúng một $h \colon T \to S$ với $h \circ \mathrm{in} = a \circ F(h)$. Hãy chứng tỏ rằng khi đó $\mathrm{in}$ là một song ánh.
3. Hãy chứng tỏ bằng định lý Cantor rằng không có đơn ánh nào từ $F(S)$ vào $S$, với mọi tập $S$.
4. Cho một mô hình như trong @thm:sysf-reynolds, và cho $D$ là tập của $\mathrm{Bool}$. Bước khó của chứng minh dựng, từ tập của kiểu $\forall X.(F(X) \to X) \to X$, một $F$-đại số đầu. Hãy coi bước này là đã có, và hoàn tất chứng minh.
:::
