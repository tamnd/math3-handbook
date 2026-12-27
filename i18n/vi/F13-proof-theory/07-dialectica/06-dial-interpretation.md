---
title: "Một trò chơi với hai hạng thức"
source: content/F13-proof-theory/07-dialectica/06-dial-interpretation.md
source_hash: "922a28c1"
translator: agent
reviewed_by: ""
---

Trong bằng chứng cho $\neg A$, phải có điều gì đó xảy ra. Nếu bạn khẳng định rằng $A$ sai thì bạn phải trả lời được mỗi nỗ lực bảo vệ $A$. Năm 1958, Gödel công bố một phép diễn giải làm được điều này trên tạp chí *Dialectica*, và tên của phép diễn giải lấy từ tên tạp chí. Mỗi công thức trở thành một trò chơi có hai nước đi. Bạn nêu một nhân chứng $u$. Đối thủ của bạn xem nó rồi nêu một thách thức $x$. Sau đó một phép tính quyết định ai thắng.

## Định nghĩa

::: definition def:dial-dialectica (Phép diễn giải Dialectica) {lean="none: dự kiến làm trong math3-lean cho các mệnh đề của Lean"}
**Phép diễn giải Dialectica** gán cho mỗi công thức $A$ của $\mathsf{HA}^\omega$ một công thức $A^D = \exists u \, \forall x \, A_D(u, x)$. Ở đây $u$ và $x$ là các danh sách biến, có thể rỗng, còn $A_D$ không có lượng từ và cũng không có $\vee$. Các biến tự do của $A$ cũng có thể xuất hiện trong $A_D$. Nếu $A$ là công thức nguyên tử thì $A^D = A_D = A$. Với $A^D = \exists u \, \forall x \, A_D(u, x)$ và $B^D = \exists v \, \forall y \, B_D(v, y)$, ta đặt
$$ \begin{aligned} (A \wedge B)^D &= \exists u, v \; \forall x, y \; \bigl( A_D(u, x) \wedge B_D(v, y) \bigr) , \\ (A \vee B)^D &= \exists z, u, v \; \forall x, y \; \bigl( (z = 0 \rightarrow A_D(u, x)) \wedge (\neg \, z = 0 \rightarrow B_D(v, y)) \bigr) , \\ (A \rightarrow B)^D &= \exists V, X \; \forall u, y \; \bigl( A_D(u, X u y) \rightarrow B_D(V u, y) \bigr) , \\ (\forall z \, A(z))^D &= \exists U \; \forall z, x \; A_D(U z, x, z) , \\ (\exists z \, A(z))^D &= \exists z, u \; \forall x \; A_D(u, x, z) . \end{aligned} $$ {#eq:dial-clauses}
:::

Ta gọi $u$ là các *nhân chứng* và $x$ là các *thách thức* của $A$. Bốn trong năm mệnh đề không có gì bất ngờ. Với $\wedge$, hai trò chơi được chơi song song. Với $\vee$, nhân chứng bắt đầu bằng việc chọn một vế. Với $\forall z$, đối thủ chọn $z$, và nhân chứng có thể phụ thuộc vào $z$. Với $\exists z$, nhân chứng chứa $z$. Nếu $P$ không có lượng từ và cũng không có $\vee$ thì mọi danh sách đều rỗng và $P^D = P$.

Mệnh đề cho $\rightarrow$ cần được giải thích. Một nhân chứng cho $A \rightarrow B$ phải làm được hai việc. Hạng thức $V$ biến một nhân chứng $u$ của $A$ thành một nhân chứng $V u$ của $B$. Điều này ta đã biết từ các cách đọc khác. Hạng thức $X$ thì mới. Giả sử có người tấn công nhân chứng $V u$ bằng thách thức $y$. Khi đó $X u y$ là một đòn tấn công vào $u$. Nếu $u$ đứng vững trước đúng một đòn tấn công này thì $V u$ đứng vững trước $y$. Nói dưới dạng phản đảo: nếu $y$ là một phản ví dụ cho $V u$ thì $X u y$ là một phản ví dụ cho $u$. @fig:dial-game cho thấy bốn nước đi.

::: figure fig:dial-game {fig=f13-dial-game width=0.95}
Phép kéo theo được xem như một trò chơi. Đối thủ khẳng định $A$ và nêu một nhân chứng $u$. Bạn trả lời bằng $V u$, một nhân chứng cho $B$. Đối thủ tấn công nhân chứng này bằng $y$. Bạn chuyển đòn tấn công đi tiếp dưới dạng $X u y$. Bạn thắng nếu $u$ thất bại tại $X u y$ hoặc $V u$ đúng tại $y$.
:::

## Bốn bước đến phép kéo theo

Làm thế nào để tìm ra mệnh đề này? Hãy bắt đầu với $\exists u \, \forall x \, A_D(u, x) \rightarrow \exists v \, \forall y \, B_D(v, y)$ và đưa lần lượt từng lượng từ ra phía trước. Mỗi lần, hãy chọn cách đòi hỏi ít nhất.

1. Nhân chứng $u$ của tiền đề được cho sẵn. Vậy công thức tương đương với $\forall u \, \bigl( \forall x \, A_D(u, x) \rightarrow \exists v \, \forall y \, B_D(v, y) \bigr)$, theo logic trực giác.
2. Ta nêu $v$ trước khi biết $\forall x \, A_D$ có đúng hay không: $\forall u \, \exists v \, \bigl( \forall x \, A_D(u, x) \rightarrow \forall y \, B_D(v, y) \bigr)$. Bước này dùng *tính độc lập của các tiền đề phổ dụng*. Sau đó $\forall y$ được đưa ra phía trước nhờ logic: $\forall u \, \exists v \, \forall y \, \bigl( \forall x \, A_D(u, x) \rightarrow B_D(v, y) \bigr)$.
3. Tiền đề $\forall x \, A_D(u, x)$ chỉ được dùng cho một $x$: $\forall u \, \exists v \, \forall y \, \exists x \, \bigl( A_D(u, x) \rightarrow B_D(v, y) \bigr)$. Bước này dùng nguyên lý Markov. Nếu $B_D$ đúng thì $x$ nào cũng được. Nếu $B_D$ sai thì không phải mọi $x$ đều thỏa mãn $A_D$, nên theo nguyên lý này, có một $x$ với $\neg A_D$.
4. Bây giờ $v$ phụ thuộc vào $u$, còn $x$ phụ thuộc vào $u$ và $y$. Tiên đề chọn cho ta các hàm $V$ và $X$, và ta đi đến mệnh đề trong @eq:dial-clauses.

Vậy ba nguyên lý sau là cơ sở của phép diễn giải, với mọi kiểu và với $P$, $B$ không có lượng từ:
$$ \begin{aligned} \mathsf{MP}^\omega &: \ \neg \neg \exists x \, P(x) \rightarrow \exists x \, P(x) , \\ \mathsf{IP}_\forall &: \ \bigl( \forall x \, B(x) \rightarrow \exists y \, A(y) \bigr) \rightarrow \exists y \, \bigl( \forall x \, B(x) \rightarrow A(y) \bigr) , \\ \mathsf{AC} &: \ \forall x \, \exists y \, A(x, y) \rightarrow \exists Y \, \forall x \, A(x, Y x) . \end{aligned} $$ {#eq:dial-principles}
Trong $\mathsf{IP}_\forall$, biến $y$ không tự do trong $B$. Với ba tiên đề này, mỗi công thức $A$ tương đương với $A^D$ trong $\mathsf{HA}^\omega$. Với $\rightarrow$, ta vừa thấy điều này, còn với các phép nối khác thì chỉ cần logic và $\mathsf{AC}$ là đủ.

## Mệnh đề sai và phủ định kép

Từ định nghĩa, ta đọc ra mệnh đề cho phép phủ định. Công thức $\bot$ có các danh sách rỗng, nên $V$ và $y$ không còn nữa:
$$ (\neg A)^D = \exists X \, \forall u \; \neg A_D(u, X u) , \qquad (\neg \neg A)^D = \exists U \, \forall X \; \neg \neg A_D \bigl( U X, X (U X) \bigr) . $$ {#eq:dial-double-negation}
Một nhân chứng cho $\neg A$ là một hàm tìm ra một phản ví dụ cho mỗi nhân chứng $u$ của $A$. Trong trò chơi về $\neg \neg A$, đối thủ đưa ra một hàm $X$ như vậy, và bạn phải tìm một nhân chứng $u = U X$ mà tại đó $X$ thất bại. Điều này yếu hơn một nhân chứng $u$ của $A$, vì nhân chứng của $A$ phải đứng vững trước mọi thách thức.

::: example ex:dial-bounded (Một hàm bị chặn)
Cho $f$ là một biến có kiểu $\mathbb{N} \to \mathbb{N}$, và gọi $A$ là công thức $\exists b \, \forall x \, (f x \le b)$. Công thức này đã có dạng cần thiết, với nhân chứng $b$ và thách thức $x$. Với phủ định kép của nó, @eq:dial-double-negation cho ta
$$ \exists B \, \forall X \; \bigl( f (X (B X)) \le B X \bigr) , $$
trong đó ta đã bỏ hai dấu phủ định đứng trước một đẳng thức. Ở đây $X$ có kiểu $\mathbb{N} \to \mathbb{N}$ và $B$ có kiểu $(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}$, có bậc 2. Một hàm $X$ nói với mỗi cận $b$ được đề xuất: “hãy nhìn vào chỗ $X(b)$”. Nhân chứng phải đưa ra một số $b$ đứng vững trước đúng một phép thử này.

Nếu $f$ có các giá trị $0, 3, 1, 5, 2$ và sau đó chỉ còn 0 thì số 5 vượt qua mọi phép thử. Với $X(b) = b + 1$, số $b = 1$ cũng đủ tốt, vì $f(2) = 1$.
:::

::: example ex:dial-markov (Nguyên lý Markov có một hạng thức)
Cho $P(y)$ là một công thức không có lượng từ và không có $\vee$. Công thức $\exists y \, P(y)$ có nhân chứng $y$ và không có thách thức nào. Vậy $(\neg \exists y \, P)^D$ là $\forall y \, \neg P(y)$, không có nhân chứng, và $(\neg \neg \exists y \, P)^D$ là $\exists y \, \neg \neg P(y)$. Nhân chứng $y$ đã trở lại. Với nguyên lý Markov, mệnh đề cho $\rightarrow$ cho ta
$$ \bigl( \neg \neg \exists y \, P(y) \rightarrow \exists y \, P(y) \bigr)^D = \exists Y \, \forall y \; \bigl( \neg \neg P(y) \rightarrow P(Y y) \bigr) . $$
Hạng thức $Y = \lambda y . \, y$ là một nhân chứng. Vậy phủ định kép đã giữ lại thứ ta cần, và nguyên lý Markov không còn phải làm gì thêm.
:::

Trong tính hiện thực hóa được cải biên, tiền đề $\neg \neg \exists y \, P(y)$ có bằng chứng rỗng, và khi đó ta không có gì để lấy ra $y$.

Với câu $E$ của ta, phép diễn giải cho đúng ba hàm như trong @ex:dial-even-modified, vì $E$ không chứa phép kéo theo nào. Một câu $\forall x \, \exists y \, \forall z \, P(x, y, z)$ trở thành $\exists Y \, \forall x, z \; P(x, Y x, z)$. Vậy ở đây, một định lý của $\mathsf{HA}$ có dạng này cho ta một hàm $Y$ dùng được với mọi $z$. Sau phép dịch âm, cũng câu ấy trở thành
$$ \exists Y \, \forall x, Z \; P \bigl( x, Y x Z, Z (Y x Z) \bigr) , $$ {#eq:dial-three-quantifiers}
và đây là điều mà một chứng minh trong $\mathsf{PA}$ sẽ cho ta. Trong @sec:dial-opening, hàm $K$ đã đóng vai trò của $Z$.

::: check chk:dial-interpretation

1. Viết ra $A^D$ với $A = \forall x \, (f x = 0) \rightarrow \forall y \, (g y = 0)$. Hạng thức $X$ làm gì?
2. Trong bước 3, tiền đề chỉ được dùng cho một $x$. Một chứng minh có thể dùng $\forall x \, A_D$ cho hai $x$ khác nhau. Khi đó ta có thể làm gì? Mục tiếp theo trả lời câu hỏi này.
3. Hãy đưa ra một $B$ như trong @ex:dial-bounded dùng được với mỗi $X$, nếu bạn biết rằng $f$ có các giá trị không lớn hơn 7.
:::
