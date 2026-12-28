---
title: "Chương trình nằm trong một chứng minh"
source: content/F13-proof-theory/07-dialectica/01-dial-opening.md
source_hash: "ef5de308"
translator: agent
reviewed_by: ""
---

Lấy một hàm $f$ tùy ý từ các số đến các số, và nhìn lần lượt các giá trị $f(0), f(1), f(2), \dots$ của nó. Các giá trị này không thể giảm mãi mãi. Vậy có một chỗ nào đó mà giá trị tiếp theo không nhỏ hơn:
$$ \text{với mỗi } f \colon \mathbb{N} \to \mathbb{N} \text{ có một } i \text{ sao cho } f(i) \le f(i + 1) . $$ {#eq:dial-no-descent}
Sau đây là hai chứng minh của mệnh đề này. Cả hai đều đúng và đều ngắn. Chỉ một trong hai chứng minh cho bạn biết phải tìm ở đâu.

## Hai chứng minh

*Chứng minh thứ nhất.* Tập các giá trị của $f$ khác rỗng, nên nó có một phần tử nhỏ nhất $m$. Lấy một chỗ $i$ có $f(i) = m$. Số $f(i + 1)$ cũng là một giá trị, và do đó $f(i) = m \le f(i + 1)$.

*Chứng minh thứ hai.* Xét lần lượt $i = 0, 1, 2, \dots$, và dừng ở số $i$ đầu tiên có $f(i) \le f(i + 1)$. Chừng nào ta chưa dừng, giá trị giảm ít nhất 1 trong mỗi bước. Sau $j$ bước, giá trị nhiều nhất bằng $f(0) - j$. Một giá trị không bao giờ ở dưới 0, nên ta dừng ở một trong các chỗ $0, 1, \dots, f(0)$.

::: example ex:dial-two-proofs (Các giá trị 5, 3, 2, 2)
Giả sử $f$ bắt đầu bằng các giá trị $5, 3, 2, 2$. Chứng minh thứ hai so sánh $5 \le 3$, rồi $3 \le 2$, rồi $2 \le 2$. Phép so sánh cuối cho kết quả đúng, nên chứng minh dừng với $i = 2$ sau ba phép so sánh. Trước khi bắt đầu, nó đã biết rằng sáu phép so sánh là đủ, vì $f(0) = 5$.

Chứng minh thứ nhất nói gì? Nếu mọi giá trị về sau đều ít nhất bằng 2 thì giá trị nhỏ nhất là 2, và $i = 2$ là một câu trả lời có thể có. Nhưng bốn giá trị không cho thấy điều này. Giả sử $f(1000) = 0$ và $f(n) = 2$ với mọi $n \ge 2$ còn lại. Khi đó giá trị nhỏ nhất là 0, và chỗ duy nhất mà chứng minh thứ nhất cho ta là $i = 1000$ (@fig:dial-opening). Để tìm ra chỗ này, bạn phải xem một nghìn giá trị, và ngay cả khi đó bạn cũng không thể chắc chắn rằng không có giá trị nào về sau nhỏ hơn.
:::

Cái khó của chứng minh thứ nhất không nằm ở chỗ phép tìm kiếm kéo dài. Hoàn toàn không có chương trình nào làm được việc tìm kiếm ấy.

::: proposition prop:dial-no-minimum (Không chương trình nào tìm được giá trị nhỏ nhất) {lean="none: dự kiến làm trong math3-lean trên kiểu các mã của Mathlib"}
Không có chương trình nào nhận một chương trình của một hàm toàn phần $f \colon \mathbb{N} \to \mathbb{N}$ và đưa ra một chỗ mà ở đó $f$ có giá trị nhỏ nhất.
:::

::: proof
Với một chương trình $e$, đặt $f_e(s) = 0$ nếu $e$ đã dừng trên đầu vào $e$ sau nhiều nhất $s$ bước, và $f_e(s) = 1$ nếu $e$ chưa dừng. Từ $e$, ta tính được một chương trình của $f_e$. Nếu $i$ là một chỗ mà ở đó $f_e$ có giá trị nhỏ nhất thì $e$ dừng trên $e$ khi và chỉ khi $f_e(i) = 0$. Vậy một chương trình tìm được $i$ sẽ quyết định bài toán dừng, và @thm:halt-halting nói rằng điều này không thể có.
:::

## Điều gì mất đi và điều gì được giữ lại

Vậy chứng minh thứ nhất dùng một thứ mà không máy nào tìm được. Nhưng hãy xem nó làm gì với thứ ấy. Nó lấy một chỗ $i$ có $f(i) \le f(k)$ với mọi $k$, rồi chỉ dùng điều này cho đúng một số $k$, là số $i + 1$. Để dùng như vậy, một chỗ là đủ tốt nếu nó vượt qua câu hỏi duy nhất sẽ được đặt ra. Nếu câu hỏi là một hàm $K$, hàm này nhìn vào $i$ và trả lời bằng một số $k = K(i)$, thì ta chỉ cần
$$ \text{với mỗi } K \text{ có một } i \text{ sao cho } f(i) \le f(K(i)) . $$ {#eq:dial-weak-minimum}
Ta tìm được một $i$ như vậy. Bắt đầu với $i = 0$. Nếu $f(K(i)) < f(i)$ thì đi từ $i$ đến $K(i)$, và lặp lại. Mỗi lần như vậy giá trị đều giảm, nên sau nhiều nhất $f(0)$ lần di chuyển, ta dừng ở một $i$ vượt qua phép thử. Với $K(i) = i + 1$, đây là chương trình của chứng minh thứ hai.

Đây là khuôn mẫu của cả chương. Một chứng minh cổ điển dùng một đối tượng mà không chương trình nào tìm được. Ta thay “có một $i$ tốt cho mọi $k$” bằng “với mỗi cách hỏi $K$, có một $i$ tốt cho câu hỏi của $K$”. Trong @sec:dial-computing, một cái máy làm việc này từng bước, cho đúng chứng minh thứ nhất như đã viết ở trên. Chương trình mà máy tìm ra là đường đi mà bạn vừa thấy.

Có thể làm như vậy cho mỗi chứng minh trong số học Peano không? Câu trả lời là “có”, và để làm được cần hai ý tưởng.

- *Bằng chứng.* Mục 3.3 của F7 đã giải thích cách đọc của Brouwer, Heyting và Kolmogorov (@sec:cuho-bhk). Bằng chứng cho “với mọi $x$ có một $y$” là một phương pháp biến mỗi $x$ thành một $y$. Bằng chứng cho $A \rightarrow B$ là một phương pháp biến bằng chứng cho $A$ thành bằng chứng cho $B$. Trong chương này, từ “phương pháp” được cho một nghĩa chính xác, đến ba lần. Một phương pháp trước hết là một chương trình (@sec:dial-realizability), sau đó là một hạng thức của Hệ T (@sec:dial-modified), và sau nữa là một hạng thức cùng với một hạng thức thứ hai tạo ra các phản ví dụ (@sec:dial-interpretation).
- *Phép dịch.* Các chứng minh cổ điển, chẳng hạn các chứng minh bằng phản chứng, không cho ta bằng chứng theo nghĩa này. Vì vậy trước hết ta dịch chúng thành các chứng minh trực giác (@sec:dial-heyting). Với các câu “với mọi $x$ có một $y$ sao cho $P(x, y)$”, trong đó một chương trình có thể kiểm tra $P$, không có gì bị mất trên đường đi (@sec:dial-friedman).

::: check chk:dial-opening

1. Cho $f(n)$ là số $(n - 4)^2$ với $n \le 4$ và là $0$ với $n > 4$. Chứng minh thứ hai tìm ra $i$ nào? Chứng minh thứ nhất có thể cho ra những $i$ nào?
2. Chạy đường đi cho @eq:dial-weak-minimum với $K(i) = 2i + 1$ và các giá trị $f = 7, 6, 9, 4, 8, 8, 8, 4, 4, \dots$
3. Vì sao chương trình $f_e$ trong chứng minh của @prop:dial-no-minimum luôn dừng, kể cả khi $e$ không dừng trên $e$?
:::
