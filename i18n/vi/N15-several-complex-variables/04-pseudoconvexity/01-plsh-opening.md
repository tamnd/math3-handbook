---
title: "Một phép kiểm tra ở biên"
source: content/N15-several-complex-variables/04-pseudoconvexity/01-plsh-opening.md
source_hash: "c52f05e0"
translator: agent
reviewed_by: ""
---

Hình cầu $B_2$ vượt qua mọi phép kiểm tra của Chương 3. Hình cầu này lồi, nên là một miền chỉnh hình theo phần 1 của @prop:dhol-operations. Bây giờ lấy vỏ cầu
$$ S = \{ (z, w) \in \mathbb{C}^2 : \tfrac12 < \lvert (z, w) \rvert < 1 \} . $$ {#eq:plsh-shell}
Theo @thm:hart-extension, mỗi $f \in \mathcal{O}(S)$ thác triển được lên $B_2$, nên $S$ không là miền chỉnh hình. Mặt cầu ngoài không phải là lý do, vì hình cầu cũng có mặt cầu đó. Lý do nằm ở mặt cầu trong.

Xét một cách địa phương, hai mặt cầu là cùng một mặt. Một phép vị tự biến mặt này thành mặt kia. Khác biệt duy nhất là phía: ở gần mặt cầu ngoài, vỏ cầu ở phía trong, còn ở gần mặt cầu trong, vỏ cầu ở phía ngoài, như trong @fig:plsh-two-sides. Vậy một phía của mặt là tốt và phía kia là xấu, và ta có thể thấy điều này khi chỉ nhìn gần một điểm.

## Một đường thẳng chạm mặt cầu

Cho $p = (\frac12, 0)$, một điểm của mặt cầu trong. Đường thẳng phức $\{ (\frac12, \tau) : \tau \in \mathbb{C} \}$ đi qua $p$, và
$$ \bigl\lvert (\tfrac12, \tau) \bigr\rvert^2 = \tfrac14 + \lvert \tau \rvert^2 . $$ {#eq:plsh-line}
Vậy đường thẳng này chỉ cắt hình cầu đóng bán kính $\frac12$ tại điểm $p$. Bây giờ ta dịch đường thẳng một chút. Với $\frac12 \le x \le \frac35$, đặt $\varphi_x(\zeta) = (x, \frac12 \zeta)$, trong đó $\lvert \zeta \rvert \le 1$. Mỗi $\varphi_x$ là một đĩa trong $\mathbb{C}^2$. Các đường tròn biên của những đĩa này tạo thành tập compact $K$ gồm mọi $(x, w)$ có $\frac12 \le x \le \frac35$ và $\lvert w \rvert = \frac12$. Các điểm của tập này có chuẩn từ $\sqrt{0.5} \approx 0.707$ đến $\sqrt{0.61} \approx 0.781$, nên $K \subset S$. Với $x > \frac12$, toàn bộ đĩa là tập con của $S$. Nguyên lý cực đại trên đĩa này cho ta $\lvert f(x, 0) \rvert \le \max_K \lvert f \rvert$ với mỗi $f \in \mathcal{O}(S)$. Vậy các điểm $(x, 0)$ với $\frac12 < x \le \frac35$ thuộc bao $\hat K_S$. Các điểm này dần tới $p \notin S$ khi $x \to \frac12$, nên bao không compact.

Chứng minh này chỉ dùng một phần nhỏ của $S$ ở gần $p$. Lập luận có hiệu quả vì tâm của đĩa $\varphi_x$ rơi ra khỏi miền trước tiên, trong khi biên của đĩa vẫn ở lại bên trong. Ở mặt cầu ngoài, cùng đường thẳng đó không gây hại gì: ở gần $(1, 0)$, đường thẳng nằm ngoài hình cầu, trừ một điểm.

## Số nào quyết định?

Ta hãy xét một mặt cong theo một cách khác. Cho $\alpha \in \mathbb{C}$ và $c \in \mathbb{R}$, và lấy miền
$$ \Omega = \{ (z, w) : \operatorname{Re} w + \operatorname{Re}(\alpha z^2) + c \lvert z \rvert^2 < 0 \} $$ {#eq:plsh-model}
ở gần điểm biên 0. Đường thẳng $w = 0$ chạm biên tại đó. Trên đường thẳng này, vế trái là $\operatorname{Re}(\alpha z^2) + c \lvert z \rvert^2$, và khi $\lvert \alpha \rvert > \lvert c \rvert$, hàm này nhận cả hai dấu ở gần 0. Vậy đường thẳng có một phần ở trong và một phần ở ngoài. Nhưng số hạng chứa $\alpha$ không tạo ra một khác biệt thực sự. Ánh xạ $(z, w) \mapsto (z, w + \alpha z^2)$ song chỉnh hình và khử số hạng này. Ta không thể khử số $c$ theo cách đó, và dấu của $c$ sẽ quyết định.

Có một công thức cho $c$ mà trong đó không thấy $\alpha$. Trung bình của $\operatorname{Re}(\alpha z^2)$ trên một đường tròn quanh 0 bằng 0. Vậy $c$ là trung bình của vế trái trên đường tròn $\lvert z \rvert = r$, $w = 0$, chia cho $r^2$.

Tính lồi so sánh giá trị ở giữa một đoạn thẳng với các giá trị ở hai đầu mút. Trong lý thuyết phức, ta so sánh giá trị tại tâm của một đĩa với trung bình trên đường tròn biên, trước hết trong mặt phẳng rồi sau đó trên mỗi đường thẳng phức trong $\mathbb{C}^n$.

::: check chk:plsh-opening
1. Vì sao vỏ cầu trong trường hợp một biến, $\{ \frac12 < \lvert z \rvert < 1 \} \subset \mathbb{C}$, không có khuyết điểm của $S$? Phần nào của lập luận bị thiếu?
2. Lấy $c = -1$ trong @eq:plsh-model. Tìm các đĩa trong $\Omega$ có tâm dần tới 0 trong khi các đường tròn biên vẫn là tập con của một tập con compact của $\Omega$.
:::
