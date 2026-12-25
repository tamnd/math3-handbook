---
title: Bài tập
source: content/F7-type-theory/07-dependent-types/exercises.md
source_hash: "e82ae243"
translator: agent
reviewed_by: ""
---

::: exercise exr:dept-replicate {level=1}
Một hàm $\mathrm{replicate}$ nhận $n$ và $a : \mathrm{Nat}$, và trả về vectơ độ dài $n$ có mọi phần tử bằng $a$. Hãy viết kiểu Π của nó, và dùng $\Pi\mathrm{E}$ hai lần để tìm kiểu của $\mathrm{replicate}\,(\mathrm{succ}\,\mathrm{zero})\,\mathrm{zero}$.
:::

::: exercise exr:dept-arrow {level=1}
Những kiểu Π nào sau đây là mũi tên? Hãy viết mỗi mũi tên dưới dạng $A \to B$.

1. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$.
2. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Nat}$.
3. $\Pi v{:}\mathrm{Vec}\,\mathrm{zero}.\,\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
4. $\Pi A{:}\mathrm{Type}.\,A \to A$.
:::

::: exercise exr:dept-pair-projections {level=1}
Cho $p = (\mathrm{succ}\,\mathrm{zero}, \mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}) : \Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$. Hãy tìm kiểu của $\mathrm{fst}\,p$ và $\mathrm{snd}\,p$, và chứng minh rằng kiểu thứ hai chuyển đổi được với $\mathrm{Vec}\,(\mathrm{succ}\,\mathrm{zero})$.
:::

::: exercise exr:dept-corner {level=1}
Trong ngữ cảnh $A : *$, hãy cho kiểu của mỗi hạng thức và đỉnh nhỏ nhất mà ở đó nó có kiểu.

1. $\lambda F{:}* \to *.\,\lambda X{:}*.\,F\,(F\,X)$.
2. $\lambda P{:}A \to *.\,\lambda x{:}A.\,P\,x \to P\,x$.
3. $\lambda X{:}*.\,\lambda Y{:}*.\,\Pi Z{:}*.\,(X \to Y \to Z) \to Z$.
:::

::: exercise exr:dept-elim-from-proj {level=2}
Hãy thêm quy tắc η $p \equiv (\mathrm{fst}\,p, \mathrm{snd}\,p)$ vào tổng mạnh. Chứng minh rằng khi đó $c[x := \mathrm{fst}\,p, y := \mathrm{snd}\,p]$ có kiểu của $\Sigma\mathrm{E}$ và thỏa quy tắc tính toán của nó. Vì sao cần quy tắc η?
:::

::: exercise exr:dept-place {level=2}
Hãy đặt Hệ F, $F\omega$ (Hệ F với các toán tử kiểu) và khung logic LF vào khối lập phương λ. Với mỗi hệ, hãy cho một hạng thức có kiểu ở đó và không có kiểu ở đỉnh nào bên dưới nó.
:::

::: exercise exr:dept-conversion {level=2}
Hãy chứng minh bằng các quy tắc của @eq:dept-infer và @eq:dept-check rằng

$$ \mathrm{cons}\,(\mathrm{succ}\,\mathrm{zero})\,\mathrm{zero}\,(\mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil}) $$

kiểm tra được theo $\mathrm{Vec}\,((\lambda m.\,\mathrm{succ}\,m : \mathrm{Nat} \to \mathrm{Nat})\,(\mathrm{succ}\,\mathrm{zero}))$. Ở phép đổi chế độ nào thì hai kiểu khác nhau khi viết ra?
:::

::: exercise exr:dept-exists-snd {level=2}
1. Một phép chiếu thứ hai của $\exists x{:}A.\,P\,x$ sẽ có kiểu $P\,w$ với một hạng thức $w$ của $A$ được dựng từ chứng minh $h$, với $w = n$ khi $h$ là $\langle n, q\rangle$. Hãy dùng @prop:dept-exists để chứng minh rằng với $A = \mathrm{Nat}$ nói chung không có $w$ như vậy.
2. Trong Lean, `fun h : ∃ n : Nat, n > 2 => match h with | ⟨n, _⟩ => n` bị từ chối. Thông báo lỗi thực thi quy tắc nào của @sec:dept-sigma?
3. Hãy chứng tỏ rằng được phép dùng phần tử chứng bên trong một chứng minh: hãy cho một chứng minh Lean của `(∃ n : Nat, n > 2) → ∃ n : Nat, n > 1`.
:::

::: exercise exr:dept-leibniz {level=2}
Hãy chứng minh tính đối xứng của đẳng thức Leibniz: cho một hạng thức có kiểu $\Pi A{:}*.\,\Pi x\,y{:}A.\,\mathrm{Eq}\,A\,x\,y \to \mathrm{Eq}\,A\,y\,x$, với $\mathrm{Eq}$ như trong @eq:dept-leibniz, và kiểm tra kiểu của nó.
:::

::: exercise exr:dept-nbe-hand {level=2}
Hãy chạy @alg:dept-nbe bằng tay trên $(\lambda x\,y.\,x)\,y$, với $y$ tự do. Hãy cho giá trị, lời gọi mà bước đọc ngược thực hiện, và kết quả. Vì sao phải đổi tên biến bị buộc?
:::

::: exercise exr:dept-compute {level=2}
Hãy chạy lệnh `dept -check` của `examples/F7/dept` trên ví dụ Π $\lambda n\,v.\,\mathrm{cons}\,n\,\mathrm{zero}\,v$ theo $\Pi n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n \to \mathrm{Vec}\,(\mathrm{succ}\,n)$ và trên ví dụ Σ $(\mathrm{one}, \mathrm{cons}\,\mathrm{zero}\,\mathrm{zero}\,\mathrm{nil})$ theo $\Sigma n{:}\mathrm{Nat}.\,\mathrm{Vec}\,n$. Hãy đếm số dòng của mỗi chế độ. Ở bước chuyển đổi nào của ví dụ Σ thì kiểu đã thay đổi trước phép so sánh, và theo quy tắc nào?
:::

::: exercise exr:dept-sr-sigma {level=3}
Hãy mở rộng tính bảo toàn kiểu qua rút gọn (@thm:dept-subject-reduction) cho các quy tắc chiếu của tổng mạnh, trong hệ của bộ kiểm tra. Hãy phát biểu các trường hợp của bổ đề sinh và của tính đơn ánh cho Σ mà bạn dùng.
:::

::: exercise exr:dept-decidable-go {level=3}
Hãy chứng minh rằng `conv` trả lời có trên các giá trị của hai kiểu có kiểu $A$ và $B$ đúng khi $A \equiv B$. Sau đó hãy cho một hạng thức không định kiểu có dạng chuẩn tắc mà trên đó `Normalize` không dừng, và chỉ ra bước nào của chứng minh thất bại.
:::

::: exercise exr:dept-bidir-annotate {level=3}
Cho $\Gamma \vdash t : A$ trong hệ của bộ kiểm tra, với $t$ không chuẩn tắc. Hãy chú thích kiểu cho mỗi λ được áp dụng và mỗi cặp bị chiếu, và xóa miền của mọi λ. Hãy chứng minh rằng kết quả kiểm tra được theo $A$.
:::

::: exercise exr:dept-fomega {level=3}
Hãy mở rộng @prop:dept-system-f cho $F\omega$: dịch các kind, kiểu và hạng thức của nó vào $\lambda\omega$, và chứng minh rằng phép định kiểu được bảo toàn.
:::

::: exercise exr:dept-coquand1988 {level=4 source=coquand1988}
Theo Coquand và Huet. Làm việc trong $\lambda C$ và dùng @thm:dept-coc-sn.

1. Hãy chứng minh rằng không có hạng thức chuẩn tắc đóng nào có kiểu $\bot = \Pi C{:}*.\,C$, và suy ra rằng $\lambda C$ phi mâu thuẫn.
2. Hãy tìm mọi hạng thức đóng ở dạng chuẩn tắc có kiểu $\Pi X{:}*.\,X \to X$.
:::

::: exercise exr:dept-barendregt1992 {level=4 source=barendregt1992}
Theo Barendregt. Hãy định nghĩa một ánh xạ $|\cdot|$ từ $\lambda P$ vào $\lambda{\to}$ xóa sự phụ thuộc của kiểu vào hạng thức. Một biến $P$ có kind trở thành một biến kiểu, $|P\,t| = |P|$, $|\lambda x{:}A.B| = |B|$ với một họ, $|\Pi x{:}A.B| = |A| \to |B|$, và trên các hạng thức $|\lambda x{:}A.t| = \lambda x{:}|A|.\,|t|$ và $|t\,u| = |t|\,|u|$.

1. Hãy chứng minh rằng $A \equiv B$ với hai kiểu $A$ và $B$ cho $|A| = |B|$.
2. Hãy chứng minh rằng $\Gamma \vdash t : A$ với $A$ là một kiểu cho $|\Gamma| \vdash |t| : |A|$, trong đó $|\Gamma|$ giữ các biến hạng thức với kiểu đã bị xóa.
3. Hãy chứng minh rằng một bước β trên một redex của các hạng thức chuyển thành một bước β, và cho một bước β không chuyển thành bước nào.
:::

::: exercise exr:dept-lean-sigma {level=2 lean=true}
Cho `p : (n : Nat) × Fin (n + 1)` là `⟨3, 2⟩`. Hãy chứng minh trong Lean bằng `rfl` rằng `p.fst = 3` và `p.snd = 2`. Vì sao mệnh đề thứ hai có nghĩa, và chữ số `2` nhận kiểu gì?
:::

::: lean exr:dept-lean-sigma
:::
