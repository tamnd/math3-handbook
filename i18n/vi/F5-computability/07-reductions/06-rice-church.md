---
title: Định lý Church
source: content/F5-computability/07-reductions/06-rice-church.md
source_hash: "377ab2de"
translator: agent
reviewed_by: ""
---

Năm 1928, Hilbert và Ackermann đòi hỏi một phương pháp quyết định một câu của logic bậc nhất có hằng đúng hay không, và gọi nó là bài toán chính của logic toán, *Entscheidungsproblem*. F2 đã phát biểu rằng không có phương pháp nào như vậy, dưới tên **định lý Church** (@thm:henk-church), và để phần chứng minh cho cuốn sách này. Chứng minh viết lần chạy của một máy thành một câu.

## Lần chạy như một câu

Cho $M$ là một máy một chiều, với các ô $0, 1, 2, \dots$ và một bước sang trái tại ô $0$ giữ đầu đọc ở đó. Theo @thm:turm-one-way, mọi máy đều có một máy một chiều dừng trên cùng các đầu vào. Ngôn ngữ $\mathcal{L}_M$ có một hằng $0$ và một ký hiệu hàm một ngôi $S$. Với mỗi trạng thái $q$ và mỗi ký hiệu băng $a$, nó có các ký hiệu quan hệ hai ngôi $\mathsf{Q}_q$ và $\mathsf{C}_a$. Trong cấu trúc dự kiến, miền là $\mathbb{N}$ và $S$ là $n \mapsto n + 1$. Ở đó $\mathsf{Q}_q(t, x)$ nói “sau $t$ bước, trạng thái là $q$ và đầu đọc ở ô $x$”, và $\mathsf{C}_a(t, x)$ nói “sau $t$ bước, ô $x$ chứa $a$”. Số hạng số $\bar{n}$ là $S$ áp dụng $n$ lần vào $0$, như trong F2.

Với một đầu vào $w = a_0 \cdots a_{n - 1}$, câu $\sigma_w$ là $(\alpha \wedge \iota \wedge \rho) \to \eta$, được dựng từ bốn phần.

1. $\alpha$ nói rằng $S$ là đơn ánh và không bao giờ bằng $0$:
$$ \forall x \, \forall y \, (S(x) = S(y) \to x = y) \wedge \forall x \, \neg (S(x) = 0). $$
2. $\iota$ mô tả điểm bắt đầu: $\mathsf{Q}_{q_0}(0, 0)$, các công thức $\mathsf{C}_{a_j}(0, \bar{j})$ với $j < n$, và
$$ \forall y \, (\neg (y = \bar{0}) \wedge \cdots \wedge \neg (y = \overline{n - 1}) \to \mathsf{C}_{\sqcup}(0, y)). $$
3. $\rho$ là hội của một công thức cho mỗi hàng của $M$. Gọi $F(t, x)$ là công thức nói rằng mọi ô khác $x$ giữ nguyên ký hiệu của nó:
$$ F(t, x) = \forall y \, \Bigl( \neg (y = x) \to \bigwedge_{c} \bigl( \mathsf{C}_c(t, y) \to \mathsf{C}_c(S(t), y) \bigr) \Bigr), $$
với $c$ chạy trên các ký hiệu băng. Một hàng $q, a \mapsto b, \mathrm{R}, p$ cho
$$ \forall t \, \forall x \, \bigl( \mathsf{Q}_q(t, x) \wedge \mathsf{C}_a(t, x) \to \mathsf{Q}_p(S(t), S(x)) \wedge \mathsf{C}_b(S(t), x) \wedge F(t, x) \bigr). $$
Một hàng $q, a \mapsto b, \mathrm{L}, p$ cho
$$ \forall t \, \forall x \, \bigl( \mathsf{Q}_q(t, S(x)) \wedge \mathsf{C}_a(t, S(x)) \to \mathsf{Q}_p(S(t), x) \wedge \mathsf{C}_b(S(t), S(x)) \wedge F(t, S(x)) \bigr), $$
và một công thức thứ hai cho đầu đọc ở ô $0$, nơi nó đứng yên:
$$ \forall t \, \bigl( \mathsf{Q}_q(t, 0) \wedge \mathsf{C}_a(t, 0) \to \mathsf{Q}_p(S(t), 0) \wedge \mathsf{C}_b(S(t), 0) \wedge F(t, 0) \bigr). $$
4. $\eta$ nói rằng máy dừng tại một thời điểm nào đó: nó là $\exists t \, \exists x \, \bigvee (\mathsf{Q}_q(t, x) \wedge \mathsf{C}_a(t, x))$, trên các cặp $q, a$ mà $M$ không có hàng nào.

Câu $\sigma_w$ được tính từ $M$ và $w$ bằng cách viết ra các phần này. @fig:rice-tableau cho thấy lần chạy mà nó mô tả, dưới dạng một bảng có một hàng cho mỗi thời điểm.

::: figure fig:rice-tableau {fig=f5-rice-tableau width=1.0}
Lần chạy của hải ly bận rộn có hai trạng thái như một máy một chiều, dưới dạng một bảng: hàng $t$ cho thấy các ô sau $t$ bước, với trạng thái ở phía trên đầu đọc. Trong cấu trúc dự kiến, $\mathsf{C}_a(t, x)$ đúng khi ô ở hàng $t$ và cột $x$ chứa $a$, và $\mathsf{Q}_q(t, x)$ đúng khi đầu đọc ở đó trong trạng thái $q$. Là một máy một chiều, nó dừng sau $4$ bước, không phải $6$, vì bước sang trái tại ô $0$ giữ đầu đọc ở đó. Các mũi tên cho thấy công thức của $\rho$ cho đầu đọc ở ô $0$ nói gì về bước từ $t = 2$ tới $t = 3$. Ở hàng $4$, trạng thái $H$ không có hàng nào, nên $\eta$ đúng.
:::

::: proposition prop:rice-tableau-sentence (Hằng đúng đúng khi máy dừng) {lean="none: chứng minh cần một câu bậc nhất mô tả các lần chạy của một máy, và chứng minh này dài"}
$\sigma_w$ hằng đúng đúng khi lần chạy của $M$ trên $w$ dừng.
:::

::: proof
Giả sử lần chạy dừng sau $T$ bước. Gọi $q_t$, $\tau_t$ và $i_t$ là trạng thái, băng và vị trí đầu đọc sau $t$ bước. Cho $\mathfrak{A}$ là một cấu trúc cho $\mathcal{L}_M$ thỏa mãn $\alpha$, $\iota$ và $\rho$. Theo $\alpha$, $\bar{m}$ và $\bar{n}$ có các giá trị khác nhau trong $\mathfrak{A}$ khi $m \ne n$, bằng quy nạp theo số nhỏ hơn trong hai số. Ta chứng minh bằng quy nạp theo $t \le T$ rằng
$$ \mathfrak{A} \models \mathsf{Q}_{q_t}(\bar{t}, \bar{i_t}) \quad \text{and} \quad \mathfrak{A} \models \mathsf{C}_{\tau_t(x)}(\bar{t}, \bar{x}) \text{ for every cell } x. $$
Với $t = 0$, đây là $\iota$, vì giá trị của $\bar{x}$ với $x \ge n$ khác các giá trị của $\bar{0}, \dots, \overline{n - 1}$. Với bước từ $t$ tới $t + 1$, áp dụng công thức của $\rho$ cho hàng mà $M$ dùng, với $\bar{t}$ thay cho $t$ và số hạng số của vị trí đầu đọc. Nó cho trạng thái và đầu đọc mới, ký hiệu mới tại đầu đọc, và, qua $F$ và các giá trị phân biệt của các số hạng số, ký hiệu cũ tại mọi ô khác. Tại $t = T$, cặp $q_T, \tau_T(i_T)$ không có hàng nào, nên $\eta$ đúng với $\bar{T}$ và $\bar{i_T}$. Vậy mọi cấu trúc đều thỏa mãn $\sigma_w$.

Giả sử lần chạy không dừng. Lấy cấu trúc dự kiến với miền $\mathbb{N}$ và với $\mathsf{Q}_q$ và $\mathsf{C}_a$ đọc ra từ lần chạy, lần chạy này kéo dài với mọi $t$. Nó thỏa mãn $\alpha$ và $\iota$. Nó thỏa mãn mỗi công thức của $\rho$: nếu $\mathsf{Q}_q(t, x)$ và $\mathsf{C}_a(t, x)$ đúng, thì sau $t$ bước máy ở trạng thái $q$ trên ô $x$, đang đọc $a$, và hàng cho $q, a$ mô tả bước $t + 1$. Nó không thỏa mãn $\eta$, vì không lúc nào máy gặp một cặp không có hàng. Vậy $\sigma_w$ sai trong cấu trúc đó, và không hằng đúng.
:::

::: theorem thm:rice-church (Church, Turing) {lean="none: phát biểu dùng một cách đánh số các câu bậc nhất, mà Mathlib không có"}
Có một ngôn ngữ hữu hạn $\mathcal{L}$ sao cho tập các câu hằng đúng của $\mathcal{L}$ không quyết định được, và $K$ quy dẫn nhiều-một được về nó. Điều này chứng minh @thm:henk-church.
:::

::: proof
Cho $M$ là một máy một chiều dừng trên $1^e$ đúng khi $e \in K$, lấy từ máy $M_K$ của @thm:rice-pcp và @thm:turm-one-way. Ánh xạ $e \mapsto \sigma_{1^e}$, với các câu được mã hóa bằng số, là tính được, và theo @prop:rice-tableau-sentence nó quy dẫn $K$ về các câu hằng đúng của ngôn ngữ hữu hạn $\mathcal{L}_M$.
:::

Ngôn ngữ chỉ cần các ký hiệu quan hệ hai ngôi, một ký hiệu hàm một ngôi và một hằng. Chứng minh của chính Church năm 1936 đi qua phép tính λ, và chứng minh của Turing cùng năm đi qua các máy của ông.

## Chứng minh và việc tìm kiếm chúng

Định lý Church không làm cho các chứng minh khó kiểm tra. Theo @prop:henk-listable, một chương trình liệt kê các câu hằng đúng, bằng cách chạy một bộ kiểm tra trên mọi xâu. Kiểm tra một chứng minh cho trước là quyết định được, và một trợ lý chứng minh như Lean làm đúng việc đó. Phần khó là tìm ra một chứng minh. Một chương trình tìm chứng minh cho $\sigma$ sẽ dừng khi $\sigma$ hằng đúng, nhưng khi nó chưa dừng, nó không thể biết $\sigma$ không hằng đúng hay chứng minh chỉ đơn giản là dài. Cùng với @prop:henk-listable, định lý cho thấy các câu không hằng đúng không thể liệt kê được. Chương 8 đặt tên cho hai loại tập này.

::: check chk:rice-church
1. Vì sao $\alpha$ cần $\neg (S(x) = 0)$? Hãy cho một cấu trúc có một phần tử thỏa mãn phần còn lại của $\alpha$.
2. Viết công thức của $\rho$ cho hàng $A, \sqcup \mapsto 1, \mathrm{R}, B$ của hải ly bận rộn.
3. Nếu không có $F$, $\sigma_w$ có còn hằng đúng với một máy dừng không? Nó có còn không hằng đúng với một máy không dừng không?
:::
