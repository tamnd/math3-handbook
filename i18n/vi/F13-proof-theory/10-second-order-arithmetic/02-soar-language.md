---
title: "Số và tập hợp"
source: content/F13-proof-theory/10-second-order-arithmetic/02-soar-language.md
source_hash: "001f090b"
translator: agent
reviewed_by: ""
---

Để so sánh các khẳng định về tập hợp, ta cần một ngôn ngữ trong đó có thể viết ra tất cả các khẳng định ấy. Ngôn ngữ này cần nói về các số và về các tập hợp số, và không nói về gì khác. Các hàm, các phân số, các số thực và các cây sẽ được mã hóa.

## Hai loại biến

Ngôn ngữ $\mathcal{L}_2$ có hai loại biến. Các chữ thường $x, y, n, \dots$ dành cho các số, và các chữ hoa $X, Y, \dots$ dành cho các tập hợp số. Các hạng thức là các hạng thức của ngôn ngữ số học (@def:pa-language), chỉ có các biến dành cho số. Có một công thức nguyên tử mới, $t \in X$, với $t$ là một hạng thức. Cả hai loại biến đều có lượng từ. Ta dùng $X = Y$ làm cách viết tắt của $\forall n \, ( n \in X \leftrightarrow n \in Y )$.

::: definition def:soar-second-order-arithmetic (Số học bậc hai) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
**Số học bậc hai** $\mathsf{PA}_2$ là lý thuyết trong $\mathcal{L}_2$ với các tiên đề sau:

1. tám tiên đề của $\mathsf{Q}$ (@def:pa-robinson);
2. *tiên đề quy nạp* $\forall X \, \bigl( 0 \in X \wedge \forall n \, ( n \in X \rightarrow S(n) \in X ) \rightarrow \forall n \; n \in X \bigr)$;
3. *tiên đề nội hàm*: bao đóng phổ dụng của $\exists X \, \forall n \, \bigl( n \in X \leftrightarrow A(n) \bigr)$ cho mỗi công thức $A(n)$ của $\mathcal{L}_2$ mà trong đó $X$ không tự do.
:::

F7 dùng cùng ký hiệu $\mathsf{PA}_2$ (@sec:girsn-consistency). Simpson và phần lớn các bài báo viết $\mathsf{Z}_2$.

Tên gọi này có thể gây hiểu lầm. Từ “bậc hai” chỉ có nghĩa là có các biến cho tập hợp. Logic ở đây là logic bậc nhất thông thường, cho hai loại biến. Một cấu trúc cho $\mathcal{L}_2$ là một cặp $(M, \mathcal{S})$. Ở đây $M$ là một cấu trúc cho số học, và $\mathcal{S}$ là một họ khác rỗng các tập con của $M$. Lượng từ $\forall X$ có nghĩa là “với mọi $X$ thuộc $\mathcal{S}$”, và $\mathcal{S}$ không nhất thiết chứa tất cả các tập con. Định lý đầy đủ vẫn đúng: dùng một loại biến với hai vị từ “là một số” và “là một tập hợp” cùng với một ký hiệu quan hệ cho $\in$, rồi áp dụng @prop:henk-any-language. Vậy nếu một lý thuyết trong $\mathcal{L}_2$ không chứng minh một câu thì có một cặp $(M, \mathcal{S})$ là mô hình của lý thuyết mà trong đó câu ấy sai.

@fig:soar-sorts cho thấy hai loại đối tượng và việc mà các tiên đề làm giữa chúng.

::: figure fig:soar-sorts {fig=f13-soar-sorts width=0.9}
Số và tập hợp. Một tiên đề nội hàm nhận một công thức và cho ta một tập hợp số. Tiên đề quy nạp đi theo chiều ngược lại: nếu một tập chứa 0 và đóng đối với phép lấy số kế tiếp thì nó chứa mọi số. Năm lý thuyết có cùng các tiên đề cho số, và khác nhau ở những tập mà chúng đòi hỏi.
:::

## Lý thuyết nền

Toàn bộ lược đồ tiên đề nội hàm cho ta nhiều tập hơn hẳn so với những gì giải tích cần. Bây giờ ta chỉ đòi hỏi ít tập. Một lý thuyết dành cho các câu hỏi của @sec:soar-opening nên chứng minh những gì một chương trình làm được, và không hơn.

Ta chuyển các lớp của @def:frag-classes sang $\mathcal{L}_2$. Một công thức là *bị chặn* nếu mỗi lượng từ của nó là một lượng từ bị chặn, lấy trên các số. Công thức ấy có thể chứa các biến tập hợp. Các lớp $\Sigma^0_n$ và $\Pi^0_n$ được định nghĩa từ các công thức bị chặn như trước. Vậy một công thức $\Sigma^0_1$ có dạng $\exists \vec{y} \, \theta$ với một $\theta$ bị chặn. Số 0 ở phía trên chữ $\Sigma$ nói rằng không có lượng từ nào trên các tập hợp. Một công thức không có lượng từ trên các tập hợp được gọi là *công thức số học*.

::: definition def:soar-rca (Lý thuyết RCA₀) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Lý thuyết $\mathsf{RCA}_0$ là lý thuyết trong $\mathcal{L}_2$ với các tiên đề sau:

1. tám tiên đề của $\mathsf{Q}$;
2. quy nạp cho mỗi công thức $\Sigma^0_1$ là $A(n)$: $\; A(0) \wedge \forall n \, ( A(n) \rightarrow A(S(n)) ) \rightarrow \forall n \, A(n)$;
3. **tiên đề nội hàm đệ quy**: với mỗi công thức $\Sigma^0_1$ là $A(n)$ và mỗi công thức $\Pi^0_1$ là $B(n)$ mà trong đó $X$ không tự do,
$$ \forall n \, \bigl( A(n) \leftrightarrow B(n) \bigr) \rightarrow \exists X \, \forall n \, \bigl( n \in X \leftrightarrow A(n) \bigr) . $$ {#eq:soar-delta-comprehension}

Trong 2 và 3, các công thức có thể có thêm các biến tự do khác cho số *và cho tập hợp*, gọi là các *tham số*. Các tiên đề là các bao đóng phổ dụng.
:::

Tên gọi này là viết tắt của “recursive comprehension axiom” (tiên đề nội hàm đệ quy), và số 0 chỉ phép quy nạp bị hạn chế. Ta nói rằng một tập được cho bởi *tiên đề nội hàm $\Delta^0_1$*.

::: example ex:soar-even (Các số chẵn, không có và có tham số)
Cho $E(n)$ là $\exists m \le n \; n = m + m$. Công thức này bị chặn, nên nó vừa là $\Sigma^0_1$ vừa là $\Pi^0_1$. Ta lấy nó làm $A$ và làm $B$. Vậy $\mathsf{RCA}_0$ chứng minh rằng tập các số chẵn tồn tại.

Bây giờ cho trước một tập $Y$ tùy ý. Công thức $n + n \in Y$ bị chặn, và $Y$ là một tham số. Vậy tập $\{ n : 2n \in Y \}$ tồn tại. Nếu $Y$ là tập $K$ của bài toán dừng thì tập mới không tính được. Lý thuyết $\mathsf{RCA}_0$ không nói rằng mỗi tập đều tính được. Nó nói: nếu bạn có một số tập nào đó thì bạn cũng có những tập mà bạn quyết định được nhờ chúng.

Theo cùng cách ấy, từ $X$ và $Y$ ta được tập $X \oplus Y = \{ 2n : n \in X \} \cup \{ 2n + 1 : n \in Y \}$, tập này giữ thông tin của cả hai.
:::

Giả thiết $\forall n \, ( A(n) \leftrightarrow B(n) )$ là một phần của tiên đề, và mỗi khi dùng tiên đề ta phải chứng minh giả thiết ấy. Đằng sau giả thiết này có thể là một chương trình. Nếu $A(n)$ là $\exists y \, \theta$ và $B(n)$ là $\forall y \, \theta'$, hãy xét lần lượt $y = 0, 1, 2, \dots$ để tìm một $y$ với $\theta$ hoặc với $\neg \theta'$. Một trong hai điều ấy phải xảy ra.

Các công thức không có biến tập hợp trong các tiên đề 1 và 2 là các tiên đề của $\mathsf{I}\Sigma_1$. Vậy $\mathsf{RCA}_0$ chứng minh mọi định lý của $\mathsf{I}\Sigma_1$.

## Các công cụ của Chương 8, có thêm tập hợp

Trong @sec:frag-isigma-one, ta đã làm nhiều việc bên trong $\mathsf{I}\Sigma_1$: mã của các dãy hữu hạn, các hàm đệ quy nguyên thủy, nguyên lý số nhỏ nhất. *Tất cả những điều đó đúng trong $\mathsf{RCA}_0$ cho các công thức có tham số là tập hợp.* Các chứng minh ở đó dùng ba thứ: các tiên đề của $\mathsf{Q}$, phép quy nạp cho các công thức $\exists \vec{y} \, \theta$, và các quy tắc di chuyển lượng từ. Không thứ nào trong số này nhìn vào bên trong một công thức nguyên tử. Vậy các chứng minh vẫn đúng từng chữ một nếu ta có thêm công thức nguyên tử $t \in X$. Ta trích dẫn các bổ đề của Mục 8.2 và 8.3 theo nghĩa này.

Một *hàm* $f$ là một tập gồm các mã của các cặp, trong đó với mỗi $n$ có đúng một cặp $(n, m)$. Ta viết $f(n) = m$. Công thức này bị chặn, nếu không kể mã của cặp. Nếu $B(m)$ là $\Delta^0_1$ thì “giá trị $f(n)$ thỏa mãn $B$” cũng là $\Delta^0_1$, như trong @lem:frag-delta-one. Hai bổ đề sau đây giúp ta đỡ việc về sau.

::: lemma lem:soar-recursion (Đệ quy) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Lý thuyết $\mathsf{RCA}_0$ chứng minh: với mỗi số $a$ và mỗi hàm hai đối số $g$, có một hàm $f$ sao cho $f(0) = a$ và $f(n + 1) = g(n, f(n))$ với mọi $n$.
:::

::: proof
Hãy làm việc trong $\mathsf{RCA}_0$. Cho $F(n, m)$ nói rằng có $c$ và $d$ sao cho $\beta(c, d, 0) = a$, $\beta(c, d, n) = m$, và $\beta(c, d, i + 1) = g(i, \beta(c, d, i))$ với mọi $i < n$. Đây là một công thức $\Sigma^0_1$ với các tham số $g$ và $a$. Như trong chứng minh của @lem:frag-recursion, phép quy nạp cho thấy rằng với mỗi $n$ có đúng một $m$ với $F(n, m)$. Vậy $F(n, m)$ tương đương với $\forall k \, ( F(n, k) \rightarrow k = m )$, và công thức này là $\Pi^0_1$. Theo @eq:soar-delta-comprehension, tập các cặp $(n, m)$ với $F(n, m)$ tồn tại.
:::

Bổ đề thứ hai nói về các tập không tính được. Cho $A(n)$ là $\Sigma^0_1$, chẳng hạn “$P_n$ dừng”. Tập *tất cả* các số $n$ như vậy không nhất thiết tồn tại. Nhưng ở dưới một số $k$ cố định chỉ có hữu hạn số, và một tập hữu hạn thì có một mã. Lý thuyết chứng minh được điều này, dù không chương trình nào tìm được mã ấy từ $k$.

::: lemma lem:soar-bounded-sets (Các phần hữu hạn) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Cho $A(n)$ là $\Sigma^0_1$, có thể có tham số. Lý thuyết $\mathsf{RCA}_0$ chứng minh: với mỗi $k$, tập $\{ n < k : A(n) \}$ tồn tại.
:::

::: proof
Hãy làm việc trong $\mathsf{RCA}_0$ và cố định $k$. Các chữ số nhị phân của một số $c < 2^k$ mô tả một tập $D_c$ gồm các số nhỏ hơn $k$: ta có $n \in D_c$ nếu chữ số ứng với $2^n$ là 1. Các hàm mà ta cần đều là đệ quy nguyên thủy, nên @thm:frag-pra-in-isigma cho ta các hàm ấy.

Ta gọi $c < 2^k$ là *an toàn* nếu $\forall n < k \, ( n \in D_c \rightarrow A(n) )$. Đây là một công thức $\Sigma^0_1$, vì một lượng từ bị chặn được phép đứng ở phía trước (@lem:frag-bounded). Số 0 là an toàn. Có một số an toàn lớn nhất: hãy lấy $e$ nhỏ nhất sao cho $2^k - 1 - e$ là an toàn, theo @thm:frag-induction-least. Gọi $c$ là số an toàn lớn nhất ấy. Nếu có một $n < k$ với $A(n)$ và $n \notin D_c$ thì $c + 2^n$ sẽ là an toàn và lớn hơn. Vậy $D_c = \{ n < k : A(n) \}$. Công thức $n \in D_c$ là $\Delta^0_1$ với tham số $c$, và do đó tập này tồn tại.
:::

## Số thực

Một phân số $\pm \frac{a}{b}$ được mã hóa bằng một số, và tổng, tích cùng phép so sánh các phân số là đệ quy nguyên thủy. Một số thực cần vô hạn thông tin. Ta lấy một dãy phân số đến gần số thực ấy với một tốc độ cố định.

::: definition def:soar-real (Số thực) {lean="none: dự kiến làm trong mô đun Lean của chương này, và chưa được làm"}
Một *số thực* là một hàm $q$ từ các số đến các số hữu tỉ với
$$ |q_k - q_i| \le 2^{-k} \quad \text{với mọi } k \le i . $$
Cho $x$ và $y$ là các số thực, được cho bởi $q$ và $r$. Khi đó $x = y$ có nghĩa là $\forall k \; |q_k - r_k| \le 2^{-k + 1}$, và $x < y$ có nghĩa là $\exists k \; r_k - q_k > 2^{-k + 1}$. Ta viết $x \le y$ thay cho $\neg \, (y < x)$. Một số hữu tỉ $a$ cũng là dãy hằng $a, a, a, \dots$.
:::

Hãy xem $q_k$ như một giá trị có sai số nhiều nhất $2^{-k}$. Các giá trị $q_k$ và $r_k$ có thể khác nhau $2^{-k + 1}$ ngay cả khi chúng thuộc về cùng một số. Nếu chúng khác nhau nhiều hơn thế thì ta biết số nào lớn hơn.

Vậy $x < y$ là một công thức $\Sigma^0_1$. Nếu công thức ấy đúng thì một phép tính hữu hạn cho thấy điều đó. Nhưng $x \le y$ và $x = y$ là $\Pi^0_1$. Không phần hữu hạn nào của hai dãy chứng minh được chúng. Sự khác nhau này sẽ quyết định một chứng minh trong $\mathsf{RCA}_0$ làm được những gì.

::: example ex:soar-two-zeros (Hai tập hợp, một số thực)
Dãy $0, 0, 0, \dots$ là một số thực, và dãy $1, \frac{1}{2}, \frac{1}{4}, \dots, 2^{-k}, \dots$ cũng vậy, vì $2^{-k} - 2^{-i} \le 2^{-k}$ với $k \le i$. Chúng là hai tập khác nhau gồm các cặp. Xét như số thực thì chúng bằng nhau, vì $|0 - 2^{-k}| \le 2^{-k + 1}$. Vậy “các số thực bằng nhau” không có nghĩa là “các tập hợp bằng nhau”.
:::

Một dãy $x_0, x_1, \dots$ các số thực là một hàm hai đối số, có giá trị tại $(n, k)$ là phân số thứ $k$ của $x_n$. Dãy có *giới hạn* $x$ nếu với mỗi $k$ có một $n$ sao cho $|x - x_i| \le 2^{-k}$ với mọi $i \ge n$. Dãy $c_0, c_1, \dots$ của @eq:soar-specker tồn tại trong $\mathsf{RCA}_0$. Giới hạn của nó là một chuyện khác, và để thấy điều này ta cần các mô hình.

::: check chk:soar-language

1. Viết “$X$ có một phần tử lớn nhất” thành một công thức. Đó có phải là một công thức số học không? Đó có phải là một công thức $\Sigma^0_1$ không?
2. Một người bạn nói: “$\mathsf{RCA}_0$ chứng minh rằng $\{ n : P_n \text{ dừng trên } n \}$ tồn tại. Công thức là $\Sigma^0_1$, và @lem:soar-bounded-sets cho ta mọi phần của tập này.” Lỗi sai ở đâu?
3. Vì sao một chương trình được phép hỏi từng $q_k$ và từng $r_k$ không quyết định được $x = y$?
:::
