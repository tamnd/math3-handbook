---
title: "Một chương trình cho mọi kiểu"
source: content/F7-type-theory/05-system-f/01-sysf-why.md
source_hash: "b279e8f4"
translator: agent
reviewed_by: ""
---

Trong phép tính λ có kiểu đơn giản, một hạng thức có các kiểu của nó được viết bên trong. Hàm đồng nhất trên nguyên tử $o$ là $\lambda x{:}o.x$, có kiểu $o \to o$, và hàm đồng nhất trên $o \to o$ là $\lambda x{:}o \to o.x$, một hạng thức khác. Phép hợp, phép hoán đổi một cặp và mọi hàm trên danh sách đều có một bản cho mỗi kiểu, và các bản chỉ khác nhau ở các nhãn. Phép tính toán là như nhau trong mỗi bản: sau khi xóa các kiểu, mọi hàm đồng nhất đều là $\lambda x.x$.

Lean không làm việc như vậy. Hàm đồng nhất trong thư viện của nó được khai báo một lần, là `def id {α : Sort u} (a : α) : α := a`, và `id 3`, `id true` và `id id` đều qua được kiểm tra. Kiểu `α` là một đối số của `id`, được viết trong dấu ngoặc nhọn vì Lean tìm ra nó từ đối số còn lại.

Hệ F biến đối số kiểu thành một phần của phép tính. Một kiểu có thể là một biến $X$, một hạng thức có thể nhận một kiểu làm đối số, viết là $\Lambda X.M$, và một hạng thức có thể được áp dụng cho một kiểu, viết là $M\,[A]$. Hàm đồng nhất là
$$ \mathrm{id} = \Lambda X.\lambda x{:}X.x \quad\text{of the type}\quad \forall X.X \to X, $$
và $\mathrm{id}\,[A]$ là hàm đồng nhất $\lambda x{:}A.x$ của mỗi kiểu $A$. Kiểu $\forall X.X \to X$ nói rằng: với mọi kiểu $X$, một hàm từ $X$ tới $X$.

Phép hợp cũng là một hạng thức duy nhất loại này:
$$ \begin{aligned} \mathrm{comp} &= \Lambda X.\Lambda Y.\Lambda Z.\lambda g{:}Y \to Z.\lambda f{:}X \to Y.\lambda x{:}X.g\,(f\,x) \\ &:\ \forall X.\forall Y.\forall Z.(Y \to Z) \to (X \to Y) \to X \to Z. \end{aligned} $$
Kiểu của một hạng thức của Hệ F cho biết nhiều điều về việc hạng thức làm, vì hạng thức phải hoạt động theo cùng một cách ở mọi kiểu. @sec:sysf-parametricity làm cho điều này chính xác.

Girard tìm ra phép tính này năm 1972 như hệ các hạng thức chứng minh của logic bậc hai, và đặt tên nó là Hệ F [@girard1972]. Reynolds tìm ra nó năm 1974 như phép tính λ đa hình, một ngôn ngữ trong đó một chương trình phục vụ nhiều kiểu [@reynolds1974]. Đây là hai mặt của tương ứng Curry-Howard của Chương 3, và chương này dùng cả hai.
