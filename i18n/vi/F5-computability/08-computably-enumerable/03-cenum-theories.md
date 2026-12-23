---
title: Các định lý của một lý thuyết
source: content/F5-computability/08-computably-enumerable/03-cenum-theories.md
source_hash: "6504b1a0"
translator: agent
reviewed_by: ""
---

F2 đã chứng minh rằng một chương trình liệt kê được các câu bậc nhất hằng đúng (@prop:henk-listable). Mục này phát biểu lại kết quả đó, và hai hệ quả của nó, bằng ngôn ngữ của các tập c.e. Các câu được mã hóa bằng số, như trong @sec:inc-numbering. Tập các mã của câu là quyết định được, và quan hệ “$d$ mã hóa một phép suy dẫn $\sigma$ từ các giả thiết $\alpha_1, \dots, \alpha_n$” cũng vậy (@prop:inc-derivation-check).

::: theorem thm:cenum-theories (Các định lý tạo thành một tập c.e.) {lean="none: Mathlib không có cách đánh số các công thức, cũng không có hệ chứng minh cho logic bậc nhất"}
Cho $T$ là một lý thuyết trong một ngôn ngữ hữu hạn có tập tiên đề là c.e. Khi đó tập $\{ \sigma : T \models \sigma \}$ các hệ quả của nó là c.e.
:::

::: proof
Nếu $T$ không có tiên đề nào, các hệ quả của nó là các câu hằng đúng, và @prop:henk-listable liệt kê chúng. Ngược lại, theo @thm:cenum-equivalent-forms, các tiên đề là các giá trị $g(0), g(1), \dots$ của một hàm toàn phần tính được $g$. Cho $R(\sigma, z)$ nói rằng $z = \pi(d, n)$ và $d$ mã hóa một phép suy dẫn $\sigma$ có các giả thiết mở nằm trong số $g(0), \dots, g(n)$. Khi đó $R$ quyết định được. Theo định lý đầy đủ, $T \models \sigma$ khi và chỉ khi $\exists z \, R(\sigma, z)$, và đó là dạng 4.
:::

Danh sách được sắp theo kích thước của bằng chứng $z$, đại khái theo độ dài của phép suy dẫn. @fig:cenum-theory liệt kê các định lý của hệ MIU của Hofstadter theo cách này [@hofstadter1979]. Hệ có một tiên đề là $\mathrm{MI}$, và bốn quy tắc viết lại. Danh sách đến được mỗi định lý trong thời gian hữu hạn. Nó không bao giờ nói rằng $\mathrm{MU}$ vắng mặt, và câu hỏi đó cần một bất biến: số chữ $\mathrm{I}$ không bao giờ là bội của $3$.

::: figure fig:cenum-theory {fig=f5-cenum-theory width=1.0}
Các định lý của hệ MIU theo độ dài của phép suy dẫn ngắn nhất của chúng, từ $0$ đến $3$ bước. Các quy tắc là $x\mathrm{I} \to x\mathrm{IU}$ (1), $\mathrm{M}x \to \mathrm{M}xx$ (2), $\mathrm{III} \to \mathrm{U}$ (3) và $\mathrm{UU} \to$ rỗng (4). Mỗi mũi tên mang số của quy tắc mà nó áp dụng. Mức tiếp theo thêm $14$ định lý. Từ $\mathrm{MU}$ không bao giờ xuất hiện.
:::

Với ngôn ngữ hữu hạn của định lý Church (@thm:rice-church), các câu hằng đúng là c.e. và không quyết định được. Vậy chúng là một ví dụ thứ hai về một tập c.e. và không đối c.e. Các câu không hằng đúng là các câu có một phản mô hình, và không chương trình nào liệt kê được chúng.

Một lý thuyết đầy đủ ở vị thế tốt hơn. Với mỗi câu, nó chứng minh câu đó hoặc phủ định của câu đó, và một chương trình có thể chờ điều nào đến trước.

::: proposition prop:cenum-complete-decidable (Lý thuyết đầy đủ thì quyết định được) {lean="none: Mathlib không có cách đánh số các công thức, cũng không có hệ chứng minh cho logic bậc nhất"}
Một lý thuyết đầy đủ trong một ngôn ngữ hữu hạn với tập tiên đề c.e. là quyết định được: tập các hệ quả của nó quyết định được.
:::

::: proof
Cho $C$ là tập các hệ quả, tập này là c.e. theo @thm:cenum-theories. Một lý thuyết đầy đủ có một mô hình (@def:dfn-complete-theory), nên nó không chứng minh cả $\sigma$ lẫn $\neg \sigma$. Do đó một số nằm ngoài $C$ khi và chỉ khi nó không phải là một câu hoặc mã của $\neg \sigma$ thuộc $C$. Hai điều kiện này định nghĩa các tập c.e., nên $\overline{C}$ là c.e. theo @prop:cenum-union, và @thm:cenum-complement áp dụng được.
:::

Điều này chứng minh @rem:dfn-complete-decidable của F2 cho một ngôn ngữ hữu hạn. Đọc theo chiều ngược lại, nó nói rằng một lý thuyết đầy đủ không quyết định được thì không có tập tiên đề c.e. Lý thuyết của các số tự nhiên là đầy đủ. Vậy sự kiện không chương trình nào liệt kê được nó (@exr:inc-th-not-listable) chính là phát biểu rằng nó không quyết định được. Chương 9 chứng minh điều này từ bài toán dừng.

::: check chk:cenum-theories
1. Tập các câu không hằng đúng có là c.e. không?
2. Vì sao danh sách của @fig:cenum-theory không bao giờ cho thấy $\mathrm{MU}$ không phải là một định lý?
3. Một lý thuyết đầy đủ $T$ có tập tiên đề c.e. Trên đầu vào $\sigma$, bộ quyết định chờ hai câu nào?
:::
