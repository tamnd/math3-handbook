---
title: "Các bậc c.e."
source: content/F5-computability/11-turing-degrees/07-tdeg-structure.md
source_hash: "47708454"
translator: agent
reviewed_by: ""
---

Các bậc c.e. nằm giữa $\mathbf{0}$ và $\mathbf{0}'$. Nếu $A$ và $B$ là c.e., thì $A \oplus B$ cũng vậy, nên phép nối của hai bậc c.e. là c.e. Friedberg và Muchnik đã chỉ ra rằng thứ tự này không tuyến tính. Phương pháp của họ, khi dùng cẩn thận hơn, cho nhiều hơn thế. Ta phát biểu ba kết quả mà không chứng minh.

::: theorem thm:tdeg-sacks (Định lý trù mật của Sacks; chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Với các bậc c.e. $\mathbf{a} < \mathbf{b}$ có một bậc c.e. $\mathbf{c}$ với $\mathbf{a} < \mathbf{c} < \mathbf{b}$ [@sacks1964].
:::

Vậy không có bậc c.e. nhỏ nhất nằm trên $\mathbf{0}$, và giữa hai bậc c.e. bất kỳ $\mathbf{a} < \mathbf{b}$ có vô hạn bậc c.e. Chứng minh dùng các yêu cầu có thể bị tổn thương vô hạn lần. Một năm trước đó, Sacks đã chứng minh *định lý tách*: mọi bậc c.e. $\mathbf{b} > \mathbf{0}$ là phép nối của hai bậc c.e. không so sánh được nằm dưới $\mathbf{b}$ [@sacks1963].

::: theorem thm:tdeg-minimal-pair (Các cặp cực tiểu; chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Có các bậc c.e. $\mathbf{a}, \mathbf{b} > \mathbf{0}$ sao cho $\mathbf{0}$ là bậc duy nhất nằm dưới cả hai [@lachlan1966; @yates1966].
:::

Các bậc $\mathbf{a}$ và $\mathbf{b}$ như vậy tạo thành một *cặp cực tiểu*. Trong một cặp cực tiểu, một tập tính được từ một tập bậc $\mathbf{a}$ và từ một tập bậc $\mathbf{b}$ thì quyết định được. Lachlan và Yates tìm ra kết quả này một cách độc lập. Nhiều câu hỏi về các bậc c.e. vẫn còn mở, và tập sách sau đại học về tính toán được sẽ bàn đến phương pháp tổn thương vô hạn.

::: check chk:tdeg-structure
1. Có một bậc c.e. $\mathbf{c}$ với $\mathbf{0} < \mathbf{c} < \mathbf{a}$ không, với $\mathbf{a} = \deg(A)$ và $A$ của @thm:tdeg-friedberg-muchnik?
2. Một cặp cực tiểu có thể chứa $\mathbf{0}'$ không?
3. $\mathbf{0}'$ có phải là phép nối của hai bậc c.e. không so sánh được không? Chúng có nằm thực sự dưới $\mathbf{0}'$ không?
:::
