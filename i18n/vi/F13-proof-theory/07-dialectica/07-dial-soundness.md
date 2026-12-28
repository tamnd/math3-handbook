---
title: "Mỗi chứng minh có một hạng thức"
source: content/F13-proof-theory/07-dialectica/07-dial-soundness.md
source_hash: "5885af5d"
translator: agent
reviewed_by: ""
---

Công thức $A^D$ khẳng định rằng có một nhân chứng. Bây giờ ta chỉ ra rằng một chứng minh của $A$ cung cấp một nhân chứng như vậy, dưới dạng một hạng thức của Hệ T. Để kiểm tra rằng nhân chứng này dùng được, ta không cần lượng từ. Chỉ cần các phép tính với hạng thức, cùng với phép quy nạp cho những công thức tính được, là đủ.

## Một lý thuyết gồm các đẳng thức

Gọi $\mathsf{T}$ là phần sau đây của $\mathsf{HA}^\omega$. Các công thức của $\mathsf{T}$ được lập từ các đẳng thức giữa các hạng thức có kiểu $\mathbb{N}$ bằng $\wedge$, $\rightarrow$ và $\bot$. Không có lượng từ, nhưng các biến có kiểu bất kỳ được phép xuất hiện. Các công thức có những hạng thức chuyển đổi được cho nhau được xem là cùng một công thức. Các quy tắc là:

- mọi luật cổ điển của logic mệnh đề, các quy tắc cho đẳng thức, và hai tiên đề về $S$;
- *phép thế*: từ $A(x)$ suy ra $A(t)$, với một biến và một hạng thức có cùng kiểu;
- *quy nạp*: từ $A(0)$ và $A(x) \rightarrow A(S x)$ suy ra $A(t)$, trong đó $x$ và $t$ có kiểu $\mathbb{N}$.

Ta gọi $\mathsf{T}$ là “các đẳng thức của Hệ T”. Các luật cổ điển không gây hại gì, vì ta quyết định được các đẳng thức giữa các số. Lý thuyết $\mathsf{T}$ chứa các phép tính của $\mathsf{PRA}$ không dùng lượng từ. Nói riêng, mỗi công thức $A$ của $\mathsf{T}$ có hạng thức đặc trưng $\chi_A$, và $\mathsf{T} \vdash A \leftrightarrow \chi_A = \underline{1}$ và $\mathsf{T} \vdash \neg A \leftrightarrow \chi_A = 0$: chứng minh của @lem:hilp-indicator chỉ dùng các công thức không có lượng từ.

Trong các chứng minh bằng quy nạp, bước quy nạp thường dùng khẳng định cho một giá trị khác của một biến thứ hai. Quy tắc ở trên không trực tiếp cho phép làm như vậy, vì ta không thể viết $\forall y$ trong khẳng định. Nhưng ta có thể lần theo các giá trị theo chiều ngược.

::: lemma lem:dial-parameter (Quy nạp với một tham số thay đổi) {lean="none: Mathlib không có Hệ T"}
Cho $y$ là một danh sách biến và $p(x, y)$ là một danh sách hạng thức có cùng các kiểu. Nếu $\mathsf{T}$ chứng minh $A(0, y)$ và $A(x, p(x, y)) \rightarrow A(S x, y)$ thì $\mathsf{T}$ chứng minh $A(x, y)$.
:::

::: proof
Cố định $n$ và $y$. Theo @lem:dial-lists, có một danh sách hạng thức $q(k)$ với $q(0) = y$ và $q(S k) = p(n \mathbin{\dot -} S k, q(k))$. Gọi $B(x)$ là công thức $x \le n \rightarrow A(x, q(n \mathbin{\dot -} x))$. Ta chứng minh $B(x)$ bằng quy nạp theo $x$. Với $x = 0$, đây là một trường hợp riêng của tiền đề thứ nhất. Giả sử $B(x)$ đúng và $S x \le n$. Đặt $k = n \mathbin{\dot -} S x$. Khi đó $n \mathbin{\dot -} x = S k$ và $n \mathbin{\dot -} S k = x$, nên $q(n \mathbin{\dot -} x) = p(x, q(k))$. Theo $B(x)$, ta có $A(x, p(x, q(k)))$, và tiền đề thứ hai cho ta $A(S x, q(k))$. Đây là $B(S x)$. Với $x = n$, ta được $A(n, q(0)) = A(n, y)$.
:::

## Một giả thiết được dùng hai lần

Trong một phép suy dẫn của $B$ từ $A$, giả thiết $A$ có thể được dùng ở hai chỗ. Mỗi chỗ có đòn tấn công riêng vào nhân chứng $u$ của $A$. Vậy ta được hai thách thức $s$ và $s'$, nhưng mệnh đề cho $\rightarrow$ chỉ có chỗ cho một thách thức. Ta nên lấy thách thức nào? Hãy hỏi chính $A_D$. Nếu $u$ thất bại tại $s$ thì $s$ là một đòn tấn công tốt, và ta lấy $s$. Nếu $u$ đứng vững trước $s$ thì ta lấy $s'$.

::: lemma lem:dial-contraction (Hai thách thức trở thành một) {lean="none: Mathlib không có Hệ T"}
Cho $s$ và $s'$ là các danh sách hạng thức có các kiểu của những thách thức của $A$. Đặt $s'' = \operatorname{if}(\chi_{A_D(u, s)}, s, s')$. Khi đó
$$ \mathsf{T} \vdash A_D(u, s'') \rightarrow A_D(u, s) \wedge A_D(u, s') . $$
:::

::: proof
Nếu $\neg A_D(u, s)$ thì hạng thức đặc trưng bằng 0 và $A_D(u, s'')$ tương đương với $A_D(u, s)$, là một công thức sai. Nếu $A_D(u, s)$ thì hạng thức đặc trưng bằng $\underline{1}$ và $A_D(u, s'')$ tương đương với $A_D(u, s')$. Trong cả hai trường hợp, phép kéo theo đều đúng.
:::

Đây là chỗ mà việc $A_D$ quyết định được có ý nghĩa. Khi dùng bổ đề này nhiều lần, ta biến mỗi danh sách hữu hạn khác rỗng gồm các thách thức đối với cùng một giả thiết thành một thách thức. Nếu không có thách thức nào thì ta lấy $0^\sigma$.

## Định lý

::: theorem thm:dial-soundness (Tính đúng của phép diễn giải Dialectica) {lean="none: Mathlib không có Hệ T"}
Cho $A$ là một định lý của $\mathsf{HA}^\omega$ với các tiên đề $\mathsf{MP}^\omega$, $\mathsf{IP}_\forall$ và $\mathsf{AC}$ của @eq:dial-principles. Khi đó có một danh sách $t$ gồm các hạng thức của Hệ T, không có biến tự do nào ngoài các biến tự do của $A$, sao cho $\mathsf{T} \vdash A_D(t, x)$. Nếu $A$ là một câu thì các hạng thức này đóng.
:::

::: proof
Ta chứng minh một điều mạnh hơn. *Giả sử $A_1, \dots, A_m \vdash B$ trong lý thuyết của định lý. Khi đó có các danh sách hạng thức $t(\vec{u})$ và $s_i(\vec{u}, y)$ sao cho*
$$ \mathsf{T} \vdash (A_1)_D \bigl( u_1, s_1(\vec{u}, y) \bigr) \wedge \dots \wedge (A_m)_D \bigl( u_m, s_m(\vec{u}, y) \bigr) \rightarrow B_D \bigl( t(\vec{u}), y \bigr) . $$ {#eq:dial-sequent}
Vậy $t$ là một nhân chứng cho $B$, được làm từ các nhân chứng $\vec{u}$ của các giả thiết, và mỗi $s_i$ biến một thách thức $y$ đối với $t$ thành một thách thức đối với $u_i$. Theo @lem:dial-contraction, chỉ cần đưa ra với mỗi $i$ một danh sách hữu hạn các thách thức sao cho tất cả các thách thức ấy cùng nhau kéo theo $B_D(t, y)$. Vậy với một quy tắc có nhiều tiền đề, ta gom các thách thức từ mọi tiền đề. Các biến tự do của những tiền đề mà không xuất hiện trong kết luận nhận giá trị $0^\sigma$. Ta bỏ $\vec{u}$ khỏi cách viết ở những chỗ có thể, và ta quy nạp theo phép suy dẫn.

- *Giả thiết $A_i$.* Lấy $t = u_i$ và thách thức $s_i(y) = y$.
- *Các quy tắc cho $\wedge$.* Với quy tắc đưa vào, hãy nối hai nhân chứng. Một thách thức đối với $A \wedge B$ là một cặp $x, y$. Dùng $x$ trong tiền đề thứ nhất và $y$ trong tiền đề thứ hai. Với quy tắc loại bỏ dẫn từ $A \wedge B$ đến $A$, lấy phần thứ nhất của nhân chứng, và dùng thách thức $x, 0^\sigma$ trong tiền đề. Quy tắc loại bỏ còn lại cũng tương tự.
- *Đưa vào $\vee$.* Lấy $0, t, 0^\sigma$ hoặc $\underline{1}, 0^\sigma, t$, và dùng phần của thách thức ứng với vế được chọn.
- *Loại bỏ $\vee$.* Gọi $z, a, b$ là nhân chứng cho $A \vee B$. Phép suy dẫn của $C$ từ $A$ cho ta một nhân chứng $c(v)$ và một thách thức $p(v, w)$ đối với $A$, trong đó $w$ là một thách thức đối với $C$. Phép suy dẫn từ $B$ cho $c'(v')$ và $p'(v', w)$. Lấy $\operatorname{if}(z, c(a), c'(b))$ làm nhân chứng cho $C$. Dùng thách thức $p(a, w), p'(b, w)$ trong tiền đề $A \vee B$. Trong $\mathsf{T}$, ta có $z = 0$ hoặc không, và trong trường hợp thứ hai $z = S(\mathit{pred} \, z)$, bằng quy nạp theo $z$. Ở đây $\mathit{pred} \, z = R_{\mathbb{N}} \, 0 \, (\lambda k . \lambda r . \, k) \, z$ là số liền trước. Nếu $z = 0$ thì tiền đề cho ta $A_D(a, p(a, w))$, và công thức này kéo theo $C_D(c(a), w)$. Trường hợp kia cũng tương tự, với $B$.
- *Đưa vào $\rightarrow$.* Phép suy dẫn của $B$ từ $A$ và $\Gamma$ cho $t(v)$ và một thách thức $p(v, y)$ đối với $A$. Lấy $V = \lambda v . \, t(v)$ và $X = \lambda v . \lambda y . \, p(v, y)$. Khi đó @eq:dial-sequent cho tiền đề trùng với @eq:dial-sequent cho kết luận, chỉ khác ở cách đặt các dấu ngoặc.
- *Loại bỏ $\rightarrow$ (modus ponens).* Gọi $V, X$ là nhân chứng cho $A \rightarrow B$ và $a$ là nhân chứng cho $A$. Lấy $V a$ cho $B$. Khi có một thách thức $y$ đối với $V a$, dùng thách thức $a, y$ trong tiền đề $A \rightarrow B$ và thách thức $X a y$ trong tiền đề $A$. Khi đó ta có $A_D(a, X a y)$ và $A_D(a, X a y) \rightarrow B_D(V a, y)$, do đó có $B_D(V a, y)$.
- *Quy tắc cho $\bot$.* Công thức $\bot$ có các danh sách rỗng. Vậy các thách thức đối với những $A_i$ có được từ tiền đề không phụ thuộc vào gì cả, và hội của các $(A_i)_D$ kéo theo $\bot$. Khi đó hội này kéo theo $B_D(0^\sigma, y)$.
- *Các quy tắc cho $\forall$.* Nếu $t(z)$ là nhân chứng cho $A(z)$ thì lấy $U = \lambda z . \, t(z)$. Một thách thức đối với $\forall z \, A(z)$ là một cặp $z, x$. Với quy tắc loại bỏ dùng một hạng thức $q$, lấy $U q$ và dùng thách thức $q, x$.
- *Các quy tắc cho $\exists$.* Nếu $t$ là nhân chứng cho $A(q)$ thì lấy $q, t$. Với quy tắc loại bỏ, gọi $q, a$ là nhân chứng cho $\exists z \, A(z)$. Phép suy dẫn của $C$ từ $A(z)$ cho $c(z, v)$ và một thách thức $p(z, v, w)$ đối với $A(z)$. Lấy $c(q, a)$, và dùng thách thức $p(q, a, w)$ trong tiền đề thứ nhất.
- *Đẳng thức và các tiên đề.* Đẳng thức $q = q$ là một tiên đề của $\mathsf{T}$. Từ $q = q'$ và $A(q)$ với nhân chứng $a$, ta được $A(q')$ với cùng nhân chứng và cùng thách thức, nhờ quy tắc cho đẳng thức trong $\mathsf{T}$. Các tiên đề về $S$ không có lượng từ, nên chúng là phép diễn giải của chính mình.
- *Ba nguyên lý.* Ta đã xét $\mathsf{MP}^\omega$ trong @ex:dial-markov. Với $\mathsf{AC}$, cả $\forall x \, \exists y \, A$ và $\exists Y \, \forall x \, A$ đều có phép diễn giải $\exists Y, U \, \forall x, w \, A_D(U x, w, x, Y x)$. Với $\mathsf{IP}_\forall$, cả hai vế đều có phép diễn giải $\exists y, u, X \, \forall w \, ( B(X w) \rightarrow A_D(u, w, y) )$. Nếu hai vế của một phép kéo theo có cùng một phép diễn giải thì $V = \lambda u . \, u$ và $X = \lambda u . \lambda y . \, y$ là các nhân chứng.

*Quy nạp.* Giả sử tiền đề $A(0)$ cho ta nhân chứng $a$ và các thách thức $s_i(y)$. Giả sử phép suy dẫn của $A(S x)$ từ $A(x)$ cho nhân chứng $g(x, v)$, thách thức $p(x, v, y)$ đối với $A(x)$ và các thách thức $r_i(x, v, y)$ đối với $A_i$. Nhân chứng cho $A(x)$ có được từ phép đệ quy
$$ U(0) = a , \qquad U(S x) = g(x, U(x)) . $$
Bây giờ ta cần các thách thức $S_i(x, y)$ đối với những $A_i$. Trong bước từ $x$ đến $S x$, giả thiết $A_i$ bị tấn công ở hai chỗ: trực tiếp bởi $r_i$, và trong chứng minh của $A(x)$. Vậy ta gộp các thách thức như trong @lem:dial-contraction:
$$ S_i(0, y) = s_i(y) , \qquad S_i(S x, y) = \operatorname{if} \bigl( \chi_{(A_i)_D(u_i, r)}, \, r , \, S_i(x, p(x, U(x), y)) \bigr) \quad \text{với} \quad r = r_i(x, U(x), y) . $$ {#eq:dial-induction-challenge}
Đây là một phép đệ quy cho hàm $\lambda y . \, S_i(x, y)$, nên các hạng thức của nó tồn tại theo @lem:dial-lists. Gọi $G(x, y)$ là công thức $\bigwedge_i (A_i)_D(u_i, S_i(x, y)) \rightarrow A_D(U(x), y, x)$. Ta có $\mathsf{T} \vdash G(0, y)$ theo tiền đề thứ nhất. Ta chỉ ra $G(x, p(x, U(x), y)) \rightarrow G(S x, y)$. Giả sử mọi $(A_i)_D(u_i, S_i(S x, y))$ đều đúng. Theo @lem:dial-contraction, mọi $(A_i)_D(u_i, r_i(x, U(x), y))$ và mọi $(A_i)_D(u_i, S_i(x, p(x, U(x), y)))$ đều đúng. Nhóm thứ hai và $G(x, p(x, U(x), y))$ cho ta $A_D(U(x), p(x, U(x), y), x)$. Cùng với nhóm thứ nhất, tiền đề thứ hai cho ta $A_D(g(x, U(x)), y, S x)$. Đây là $G(S x, y)$. Theo @lem:dial-parameter, ta có $\mathsf{T} \vdash G(x, y)$, và ta đặt hạng thức của kết luận vào chỗ của $x$.
:::

@fig:dial-soundness cho thấy các hạng thức của một phép suy dẫn nhỏ. Các nhân chứng là những kết quả chảy về phía trước, còn các thách thức chỉ đòi hỏi ở mỗi đầu vào những gì đã được dùng.

::: figure fig:dial-soundness {fig=f13-dial-soundness width=0.95}
Các hạng thức của một phép suy dẫn có hai bước, modus ponens rồi một phép gộp. Các nhân chứng đi xuống từ các giả thiết đến kết luận. Các thách thức đi lên. Giả thiết $C$ được dùng hai lần và nhận hai thách thức. Hạng thức “if” gửi lên thách thức nào đánh trúng.
:::

::: remark rem:dial-extensionality (Vì sao không có tính ngoại diên)
Giả sử ta thêm tiên đề @eq:dial-extensionality. Phép diễn giải của tiên đề này đòi hỏi một hạng thức $X$ với
$$ f(X F f g) = g(X F f g) \rightarrow F f = F g . $$
Nếu $F f \ne F g$ thì $X$ phải tìm ra một chỗ mà tại đó $f$ và $g$ khác nhau. Lấy $g$ là hàm hằng 0, lấy $f_n$ là hàm có giá trị 1 tại $n$ và giá trị 0 ở những chỗ khác, và lấy $F h$ bằng 0 nếu $h$ là hàm hằng 0 và bằng 1 nếu không phải. Khi đó $X F f_n g$ phải là $n$. Nhưng các hạng thức đóng của Hệ T không làm được điều này trong mô hình chuẩn. W. A. Howard đã chứng minh rằng với mỗi hạng thức đóng $X$, có một cận cho $X F f_n g$ chỉ phụ thuộc vào các cận của những đầu vào [@troelstra1973, phụ lục]. Mọi $f_n$ đều có cận 1, nên $X F f_n g$ sẽ bị chặn bởi một cận chung cho mọi $n$. Vậy không có hạng thức đóng nào của Hệ T diễn giải tính ngoại diên.
:::

## Từ số học Peano đến các hạng thức

::: corollary cor:dial-peano (Số học Peano) {lean="none: Mathlib không có Hệ T"}

1. Nếu $\mathsf{PA} \vdash A$ thì có một danh sách $t$ gồm các hạng thức của Hệ T với $\mathsf{T} \vdash (A^N)_D(t, x)$.
2. Cho $P(\vec{x}, y)$ là một công thức không có lượng từ. Nếu $\mathsf{PA} \vdash \forall \vec{x} \, \exists y \, P(\vec{x}, y)$ thì có một hạng thức đóng $t$ của Hệ T với $\mathsf{T} \vdash P(\vec{x}, t \vec{x})$.
3. Nếu $\mathsf{T}$ không chứng minh $0 = \underline{1}$ thì $\mathsf{PA}$ phi mâu thuẫn. Phép kéo theo này có một chứng minh trong $\mathsf{PRA}$.
:::

::: proof
*Phần 1.* Theo @thm:dial-negative, $\mathsf{HA} \vdash A^N$. Đây là một định lý của $\mathsf{HA}^\omega$, và ta áp dụng được @thm:dial-soundness.

*Phần 2.* Ta viết $P$ không có $\vee$, dưới dạng một đẳng thức nếu bạn muốn. Bản dịch âm là $\forall \vec{x} \, \neg \forall y \, \neg P$. Công thức $\forall y \, \neg P$ có thách thức $y$ và không có nhân chứng. Vậy phủ định của nó có nhân chứng $y$, và phép diễn giải của toàn bộ câu là $\exists Y \, \forall \vec{x} \; \neg \neg P(\vec{x}, Y \vec{x})$. Theo phần 1, có một hạng thức đóng $t$ cho $Y$ với $\mathsf{T} \vdash \neg \neg P(\vec{x}, t \vec{x})$, và $\mathsf{T}$ có logic mệnh đề cổ điển.

*Phần 3.* Nếu $\mathsf{PA} \vdash \bot$ thì theo phần 1, $\mathsf{T} \vdash \bot$, vì $\bot$ có các danh sách rỗng. Từ $\bot$ suy ra $0 = \underline{1}$. Chứng minh của định lý là một thủ tục đệ quy nguyên thủy biến một phép suy dẫn trong $\mathsf{PA}$ thành các hạng thức và một phép suy dẫn trong $\mathsf{T}$. Tính đúng của thủ tục này là một mệnh đề về các đối tượng hữu hạn, được chứng minh bằng quy nạp theo phép suy dẫn với một tính chất kiểm tra được. Vậy $\mathsf{PRA}$ thực hiện được chứng minh ấy.
:::

Trong phần 2, ta không cần mẹo của Friedman. Phép diễn giải của $\neg \neg \exists y \, P$ vẫn còn nhân chứng $y$, như ta đã thấy trong @ex:dial-markov.

Hãy so sánh phần 3 với định lý của Gentzen (@thm:gent-consistency). Gentzen quy tính phi mâu thuẫn của $\mathsf{PA}$ về một phép quy nạp dọc theo $\varepsilon_0$ cho một tính chất kiểm tra được. Gödel quy nó về một lý thuyết không có lượng từ nói về các phiếm hàm có mọi kiểu hữu hạn. Cả hai đều phải trả giá, theo định lý thứ hai của Gödel (@thm:hilp-second): $\mathsf{PA}$ không chứng minh được rằng $\mathsf{T}$ phi mâu thuẫn, nếu chính $\mathsf{PA}$ phi mâu thuẫn. Mục tiếp theo cho thấy cái giá ấy. Mỗi hạng thức đóng có kiểu $\mathbb{N}$ đều có một giá trị, và $\mathsf{PA}$ không chứng minh được điều này cho mọi hạng thức cùng một lúc.

::: check chk:dial-soundness

1. Một phép suy dẫn của $B$ dùng giả thiết $A$ ba lần. Thách thức sau khi gộp chứa bao nhiêu phép thử của $A_D$?
2. Trong modus ponens, hạng thức nào trong hai hạng thức $V$ và $X$ được dùng trên đường đi xuống, và hạng thức nào trên đường đi lên?
3. Vì sao thách thức trong @eq:dial-induction-challenge được định nghĩa bằng một phép đệ quy có kiểu hàm chứ không phải có kiểu $\mathbb{N}$?
:::
