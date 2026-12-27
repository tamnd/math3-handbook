---
title: "Một bộ kiểm chứng biết đặt câu hỏi"
source: content/D14-computational-complexity/10-interactive-proofs/02-ipsp-protocols.md
source_hash: "54db3c90"
translator: agent
reviewed_by: ""
---

## Các quy tắc

::: definition def:ipsp-protocol (Bộ kiểm chứng, bên chứng minh, cuộc trao đổi) {lean="none: Mathlib chưa có các máy trao đổi thông điệp"}
Cho $p$ là một đa thức với $p(n) \geq 1$. Một *bộ kiểm chứng* $V$ với cận $p$ là một máy tất định. Với một đầu vào $x$ có độ dài $n$, máy có một từ $r \in \{0, 1\}^{p(n)}$ gồm các đồng xu cân đối. Từ $x$, $r$ và danh sách các câu trả lời đã nhận cho đến lúc đó, máy tính ra một trong ba thứ: câu hỏi tiếp theo, kết quả “chấp nhận”, hoặc kết quả “bác bỏ”. Máy thực hiện nhiều nhất $p(n)$ bước trong toàn bộ cuộc trao đổi. Một câu trả lời dài hơn $p(n)$ bị cắt sau $p(n)$ chữ cái.

Một *bên chứng minh* $P$ là một hàm. Hàm này nhận $x$ và các câu hỏi $q_1, \dots, q_i$ rồi cho câu trả lời $a_i$.

*Cuộc trao đổi* của $V$ và $P$ trên $x$ với các đồng xu $r$ là danh sách $q_1, a_1, q_2, a_2, \dots$ mà hai bên tạo ra, cho đến khi $V$ chấp nhận hoặc bác bỏ. Một câu hỏi cùng với câu trả lời tương ứng là một *vòng*.
:::

Cận cho số bước là một đồng hồ như trong @lem:tihi-clock. Một bộ kiểm chứng chưa dừng sau $p(n)$ bước thì bác bỏ. Vậy có nhiều nhất $p(n)$ vòng, và mỗi câu hỏi có nhiều nhất $p(n)$ chữ cái. @fig:ipsp-rounds cho thấy các thông điệp.

::: figure fig:ipsp-rounds {fig=d14-ipsp-rounds width=0.9}
Một cuộc trao đổi có hai vòng, đọc từ trên xuống dưới. Các đồng xu ở lại phía bộ kiểm chứng.
:::

Các đồng xu là *bí mật*: bên chứng minh thấy các câu hỏi, nhưng không thấy $r$. Bên chứng minh nhớ mọi câu hỏi trước đó, và nhớ cả các câu trả lời của chính mình, vì có thể tính lại chúng. Và không có cận nào cho thời gian của $P$. Một bên chứng minh tung các đồng xu riêng của mình không làm tốt hơn hàm tốt nhất, vì cơ hội của bên này là một trung bình theo các hàm.

Với $V$, $P$ và $x$ cố định, xác suất để $V$ chấp nhận là một số đếm: số các $r \in \{0, 1\}^{p(n)}$ có cuộc trao đổi dẫn đến chấp nhận, chia cho $2^{p(n)}$.

::: definition def:ipsp-class (Lớp IP) {lean="none: Mathlib chưa có chứng minh tương tác"}
Một tập $A$ thuộc [[complexity-class-ip|**lớp IP**]], viết là $\mathrm{IP}$, nếu có một bộ kiểm chứng $V$ với hai tính chất sau.

1. *Tính đầy đủ.* Có một bên chứng minh $P$ sao cho với mỗi $x \in A$, bộ kiểm chứng chấp nhận $x$ với xác suất ít nhất là $\frac23$ trong cuộc trao đổi với $P$.
2. *Tính đúng đắn.* Với mỗi $x \notin A$ và với mỗi bên chứng minh $P^*$, bộ kiểm chứng chấp nhận $x$ với xác suất nhiều nhất là $\frac13$ trong cuộc trao đổi với $P^*$.
:::

Bên chứng minh trong Phần 1 được gọi là *bên chứng minh trung thực*. C9 Mật mã học, Chương 9, dùng cùng loại cuộc trao đổi này cho một mục đích khác.

::: pitfall pit:ipsp-soundness (Hãy thử bộ kiểm chứng với những bên chứng minh gian dối)
Một chương trình cho $V$ trao đổi với bên chứng minh trung thực chỉ thử tính đầy đủ. Tính đúng đắn nói về mỗi hàm $P^*$. Một bên chứng minh gian dối có thể gửi một từ tùy ý. Vì vậy bộ kiểm chứng phải kiểm tra dạng của mỗi câu trả lời trước khi dùng câu trả lời đó.
:::

## Cuộc trao đổi không có đồng xu

::: proposition prop:ipsp-deterministic (Không có đồng xu, lớp này là NP) {lean="none: một mệnh đề về các máy tương tác"}
Một tập thuộc $\mathrm{NP}$ khi và chỉ khi tập đó thuộc $\mathrm{IP}$ với một bộ kiểm chứng bỏ qua các đồng xu của mình.
:::

::: proof
Cho $A \in \mathrm{NP}$. Bộ kiểm chứng đặt một câu hỏi rỗng, lấy câu trả lời làm chứng chỉ và kiểm tra chứng chỉ đó. Sai số là $0$.

Ngược lại, giả sử $V$ bỏ qua các đồng xu của mình. Khi đó mỗi cuộc trao đổi được chấp nhận với xác suất $0$ hoặc $1$. Với $x \in A$, có một danh sách các câu trả lời $a_1, a_2, \dots$ làm cho $V$ chấp nhận. Danh sách này là một chứng chỉ: danh sách có nhiều nhất $p(n)$ từ với độ dài nhiều nhất là $p(n)$, và một máy tất định chạy $V$ với các câu trả lời này. Nếu $V$ chấp nhận một danh sách như vậy, thì bên chứng minh có các câu trả lời này làm cho $V$ chấp nhận, và do đó $x \in A$ theo tính đúng đắn.
:::

## Chạy lặp lại

::: proposition prop:ipsp-repeat (Sai số nhỏ) {lean="none: Mathlib chưa có chứng minh tương tác"}
Cho $A \in \mathrm{IP}$ và cho $q$ là một đa thức với $q(n) \geq 1$. Khi đó có một bộ kiểm chứng cho $A$ có sai số nhiều nhất là $2^{-q(n)}$ với mỗi đầu vào có độ dài $n$, cả đối với bên chứng minh trung thực lẫn đối với mỗi bên chứng minh khác.
:::

::: proof
Bộ kiểm chứng mới chạy $V$ tất cả $k = 12 q(n)$ lần, lần này sau lần kia, mỗi lần với các đồng xu mới. Bộ kiểm chứng này viết số thứ tự của lần chạy vào đầu mỗi câu hỏi, và chấp nhận nếu có hơn $\frac k2$ lần chạy chấp nhận. Vậy bên chứng minh trung thực biết một lần chạy bắt đầu ở đâu, và xử lý mỗi lần chạy như thể đó là lần đầu tiên.

*Một bên chứng minh gian dối.* Cho $x \notin A$. Trong lần chạy $i$, một bên chứng minh có thể dùng những gì đã thấy ở các lần chạy trước, nên các lần chạy không nhất thiết độc lập. Đặt $X_i = 1$ nếu lần chạy $i$ chấp nhận, và $X_i = 0$ trong trường hợp còn lại. Cố định mọi đồng xu của các lần chạy $1, \dots, i - 1$. Khi đó cuộc trao đổi trước lần chạy $i$ được cố định, và trong lần chạy $i$ bên chứng minh là một hàm cố định của các câu hỏi trong lần chạy này. Đó là một trong các bên chứng minh ở Phần 2 của @def:ipsp-class. Vậy với điều kiện này, $X_i = 1$ có xác suất nhiều nhất là $\frac13$, và kỳ vọng của $2^{X_i}$ nhiều nhất là $1 + \frac13 = \frac43$. Điều này đúng với mọi giá trị của các đồng xu trước đó. Vậy ta có thể tách lần lượt từng thừa số ra, bắt đầu từ thừa số cuối cùng, và với $S = X_1 + \dots + X_k$ ta được
$$ \mathbb{E} \bigl[ 2^{S} \bigr] \leq \Bigl( \frac43 \Bigr)^k . $$
Theo bất đẳng thức Markov (@thm:markov-inequality)
$$ \Pr \Bigl[ S \geq \frac k2 \Bigr] \leq \Bigl( \frac43 \Bigr)^k 2^{-k/2} = \Bigl( \frac89 \Bigr)^{k/2} = \Bigl( \frac89 \Bigr)^{6 q(n)} < 2^{-q(n)} , $$ {#eq:ipsp-repeat}
vì $\bigl( \frac89 \bigr)^6 = 0.493\ldots < \frac12$.

*Bên chứng minh trung thực.* Cho $x \in A$. Cùng phép tính này với số lần chạy bác bỏ cho cùng một cận đối với xác suất để có ít nhất $\frac k2$ lần chạy bác bỏ.
:::

## Bên chứng minh tốt nhất

::: example ex:ipsp-game (Một bộ kiểm chứng có hai đồng xu)
Bộ kiểm chứng có các đồng xu $b$ và $c$. Bộ kiểm chứng gửi câu hỏi $q = bc$, tức là tích của hai đồng xu, và chấp nhận nếu câu trả lời là $b$.

Đây là một trò chơi giữa sự ngẫu nhiên và một người chơi. Câu hỏi $1$ chỉ đến từ các kết quả tung $11$, và câu trả lời $1$ là đúng. Câu hỏi $0$ đến từ $00$, $01$ và $10$. Câu trả lời $0$ đúng với hai trong các từ này, và câu trả lời $1$ đúng với một từ. Vậy bên chứng minh tốt nhất đúng với $1 + 2 = 3$ từ trong số $4$ từ. @fig:ipsp-game-tree vẽ cây của trò chơi. Ở một câu hỏi, các số của các nhánh được cộng lại, vì nhánh được chọn ngẫu nhiên. Ở một câu trả lời, bên chứng minh lấy giá trị lớn nhất.
:::

::: figure fig:ipsp-game-tree {fig=d14-ipsp-game-tree width=0.95}
Trò chơi của @ex:ipsp-game. Mỗi lá ghi số các từ gồm các kết quả tung dẫn đến lá đó và được chấp nhận. Các nhánh vẽ đậm là những lựa chọn của bên chứng minh tốt nhất, và giá trị của trò chơi là $\frac34$.
:::

::: proposition prop:ipsp-in-pspace (IP là tập con của PSPACE) {lean="none: Mathlib chưa có chứng minh tương tác và chưa có các lớp không gian"}
Ta có $\mathrm{IP} \subseteq \mathrm{PSPACE}$. Hơn nữa, với mỗi bộ kiểm chứng có một bên chứng minh đạt được xác suất chấp nhận lớn nhất với mỗi đầu vào, và một máy tính được các câu trả lời của bên chứng minh này trong không gian đa thức.
:::

::: proof
Cố định $V$ và $x$, và đặt $p = p(n)$. Một *lịch sử* là một danh sách $h = (q_1, a_1, \dots, q_i, a_i)$ gồm các câu hỏi và câu trả lời có độ dài nhiều nhất là $p$, kể cả với $i = 0$. Một từ $r$ gồm các kết quả tung *khớp* với $h$ nếu $V$ với các đồng xu $r$ hỏi đúng $q_1, \dots, q_i$ khi nhận được các câu trả lời $a_1, a_2, \dots$. Gọi $N(h)$ là số lớn nhất các từ gồm các kết quả tung khớp với $h$ và dẫn đến chấp nhận nếu một bên chứng minh tiếp tục cuộc trao đổi từ $h$. Giá trị lớn nhất này tồn tại: các câu trả lời bị cắt sau $p$ chữ cái và có nhiều nhất $p$ vòng, nên chỉ có hữu hạn hàm khác nhau về tác dụng của chúng trên $x$.

Gọi $c(h)$ là số các từ gồm các kết quả tung khớp với $h$ mà với chúng $V$ chấp nhận ngay sau $h$. Ta khẳng định rằng
$$ N(h) = c(h) + \sum_{q} \max_{a} N(h, q, a) , $$ {#eq:ipsp-tree}
trong đó $q$ và $a$ chạy qua mọi từ có độ dài nhiều nhất là $p$. Mỗi từ gồm các kết quả tung khớp với $h$ làm cho $V$ dừng lại hoặc đặt một câu hỏi $q$. Các trường hợp này loại trừ lẫn nhau. Sau các câu hỏi khác nhau, bên chứng minh có thể đưa ra những câu trả lời không liên quan gì đến nhau. Vậy giá trị lớn nhất của tổng là tổng của các giá trị lớn nhất.

*Không gian.* Phép đệ quy @eq:ipsp-tree có độ sâu nhiều nhất là $p$. Mỗi mức lưu $h$, $q$, $a$, một tổng riêng và một giá trị lớn nhất. Các số nhiều nhất là $2^p$, nên có nhiều nhất $p + 1$ bit. Máy tìm $c(h)$ bằng cách chạy $V$ với mọi từ gồm các kết quả tung, lần lượt từng từ. Vậy không gian đa thức là đủ, và mọi số đều chính xác.

*Lớp.* Cho $V$ là một bộ kiểm chứng cho $A$. Khi đó $x \in A$ khi và chỉ khi $3 N(h_0) \geq 2 \cdot 2^p$ với lịch sử rỗng $h_0$.

*Bên chứng minh.* Sau lịch sử $h$ và câu hỏi $q$, bên chứng minh trả lời bằng từ $a$ đầu tiên làm cho $N(h, q, a)$ lớn nhất. Theo @eq:ipsp-tree và quy nạp, bên chứng minh này đạt được $N(h_0)$. Để biết $h$, bên chứng minh tính lại các câu trả lời trước đó của chính mình.
:::

Sự ngẫu nhiên và bên chứng minh luân phiên nhau như $\forall$ và $\exists$ trong một công thức của $\mathrm{TQBF}$ (@sec:spcx-tqbf), với một tổng ở chỗ của $\forall$.

Các chứng minh của mục này tương đối hóa được (@def:phie-relativized). Nếu $V$ có một lời sấm $A$, thì @prop:ipsp-in-pspace cho $\mathrm{IP}^A \subseteq \mathrm{PSPACE}^A$, vì một máy dùng không gian đa thức với lời sấm $A$ có thể chạy $V$. Ở đây các ô của băng câu hỏi cũng được tính vào không gian.

::: check chk:ipsp-protocols
1. Ở chỗ nào của @def:ipsp-class bên chứng minh phụ thuộc vào $x$, và vì sao không ai phải tính bên chứng minh đó?
2. Vì sao cận trong @eq:ipsp-repeat vẫn đúng ngay cả khi bên chứng minh biết mọi đồng xu của các lần chạy đã kết thúc?
3. Tính giá trị của trò chơi trong @ex:ipsp-game nếu bộ kiểm chứng gửi $q = b + c$, một số từ $0$ đến $2$, và vẫn muốn nhận được $b$.
:::
