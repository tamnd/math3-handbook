---
title: "1 - 1 + 1 - 1 + ... bằng bao nhiêu?"
source: content/N23-special-functions-asymptotics-approximation/03-summability/01-smby-opening.md
source_hash: "103a4386"
translator: agent
reviewed_by: ""
---

## Ba con đường đến một phần hai

Đặt $a_n = (-1)^n$ với $n \ge 0$ và $s_n = a_0 + a_1 + \dots + a_n$. Trong cả chương này, một chuỗi bắt đầu từ số hạng $a_0$, và $s_n$ là tổng của $n + 1$ số hạng đầu tiên. Nếu một chuỗi bắt đầu từ $n = 1$ thì ta đặt $a_0 = 0$.

Giả sử một quy tắc gán cho chuỗi $1 - 1 + 1 - 1 + \cdots$ tổng $S$. Nếu ta được phép tách riêng số hạng đầu tiên và đưa thừa số $-1$ ra ngoài thì
$$ S = 1 - (1 - 1 + 1 - \cdots) = 1 - S , \qquad \text{nên } S = \frac12 . $$
Phép tính này không chứng minh rằng có một tổng. Nó chỉ nói rằng một quy tắc có hai tính chất này không có lựa chọn nào khác.

Các [[cesaro-mean|trung bình Cesàro]] $\sigma_n = \frac{s_0 + \dots + s_n}{n + 1}$ quả thật cho con số này. Trong các số $s_0, \dots, s_n$ có $\lfloor \frac n2 \rfloor + 1$ số bằng 1, nên
$$ \sigma_n = \frac{n + 2}{2(n + 1)} \text{ với số chẵn } n , \qquad \sigma_n = \frac12 \text{ với số lẻ } n . $$
Các [[abel-mean|trung bình Abel]] cũng cho con số này, vì $\sum_{n \ge 0} (-1)^n x^n = \frac{1}{1 + x} \to \frac12$ khi $x \to 1-$. @fig:smby-grandi cho thấy cả hai.

::: example ex:smby-alternating (Chuỗi 1 - 2 + 3 - 4 + ...)
Ở đây $a_n = (-1)^n (n + 1)$, và các tổng riêng là $1, -1, 2, -2, 3, -3, \dots$ Hai tổng riêng kề nhau cộng lại bằng 0 nếu chỉ số của tổng đứng trước là chẵn. Vậy
$$ \sigma_n = \frac{n/2 + 1}{n + 1} \text{ với số chẵn } n , \qquad \sigma_n = 0 \text{ với số lẻ } n . $$
Các trung bình có hai điểm giới hạn là $\frac12$ và $0$, và không hội tụ. Các trung bình Abel là $\sum_{n \ge 0} (-1)^n (n + 1) x^n = \frac{1}{(1 + x)^2}$, nhờ lấy đạo hàm chuỗi hình học, và giới hạn của chúng là $\frac14$.

Một phép tính theo các quy tắc cũng cho $\frac14$. Gọi $S$ là tổng. Bỏ số hạng đầu tiên, ta được chuỗi $-2 + 3 - 4 + \cdots$, có tổng $S - 1$. Ta cộng hai chuỗi theo từng số hạng:
$$ (1 - 2) + (-2 + 3) + (3 - 4) + \cdots = -1 + 1 - 1 + \cdots . $$
Vậy $S + (S - 1) = -\frac12$, và $S = \frac14$.
:::

## Một quy tắc phải thỏa mãn những gì

Hai phép tính trên đã dùng ba yêu cầu đối với một quy tắc.

- *Chính quy.* Mỗi chuỗi hội tụ giữ nguyên tổng của nó.
- *Tuyến tính.* Nếu $\sum a_n$ có tổng $s$ và $\sum b_n$ có tổng $t$ thì $\sum (\alpha a_n + \beta b_n)$ có tổng $\alpha s + \beta t$, với mọi $\alpha, \beta \in \mathbb{C}$.
- *Ổn định.* Chuỗi $a_0 + a_1 + a_2 + \cdots$ có tổng $s$ khi và chỉ khi $a_1 + a_2 + \cdots$ có tổng $s - a_0$.

Các yêu cầu này xác định tổng của nhiều chuỗi. Nhưng chúng không cho phép mọi thay đổi trông có vẻ vô hại.

::: pitfall pit:smby-zeros (Các số không trong một chuỗi phân kỳ có ảnh hưởng)
Chèn các số không vào $1 - 1 + 1 - 1 + \cdots$, và viết
$$ 1 + 0 - 1 + 1 + 0 - 1 + 1 + 0 - 1 + \cdots . $$
Đối với một chuỗi hội tụ, việc này không làm thay đổi gì. Ở đây nó làm thay đổi tổng. Các tổng riêng bây giờ là $1, 1, 0, 1, 1, 0, \dots$, và trung bình của chúng tiến tới $\frac23$. Các yêu cầu ở trên cho cùng con số đó. Gọi $S$ là tổng. Chuỗi bỏ đi số hạng đầu tiên có tổng $S - 1$, và chuỗi bỏ đi hai số hạng đầu tiên cũng có tổng $S - 1$. Cộng ba chuỗi này theo từng số hạng, ta được $0 + 0 + 0 + \cdots$, nên $S + (S - 1) + (S - 1) = 0$.

Như vậy “tổng của $1 - 1 + 1 - 1 + \cdots$” phụ thuộc vào vị trí của các số hạng, chứ không chỉ phụ thuộc vào các số hạng khác 0. Một chuỗi lũy thừa cho biết ta muốn nói đến những vị trí nào, và $1 - x^2 + x^3 - x^5 + \cdots$ không phải là $1 - x + x^2 - \cdots$.
:::

Ba câu hỏi dẫn dắt cả chương. Những quy tắc nào là chính quy? @sec:smby-matrix trả lời câu hỏi này cho mọi quy tắc dùng một ma trận. Quy tắc nào lấy được tổng của nhiều chuỗi hơn một quy tắc khác? Các mục từ @sec:smby-cesaro-order đến @sec:smby-kernel so sánh các quy tắc cổ điển. Hai quy tắc chính quy có thể gán hai tổng khác nhau cho cùng một chuỗi không? Ta trả lời câu hỏi này trong @sec:smby-norlund, và câu trả lời gồm hai phần.

Vì sao ta lại phải quan tâm đến những tổng như vậy? Một phương pháp hội tụ có thể sinh ra một chuỗi phân kỳ ở giữa chừng, chẳng hạn khi ta thay $x = 1$ vào một chuỗi lũy thừa, hoặc đổi thứ tự hai giới hạn. Chuỗi Fourier của một hàm liên tục không nhất thiết hội tụ, nhưng các trung bình của nó thì hội tụ (@thm:fejr-fejer). Trong những trường hợp như vậy, tổng theo một phương pháp chính quy là con số mà phép tính cần đến. Câu hỏi ngược lại, khi nào một chuỗi khả tổng thì hội tụ, là chủ đề của Chương 4.

::: check chk:smby-opening
1. Tìm tổng của $1 - 2 + 4 - 8 + \cdots$ từ các yêu cầu “tuyến tính” và “ổn định”.
2. Chỉ ra rằng không quy tắc tuyến tính và ổn định nào gán được một tổng cho $1 + 1 + 1 + \cdots$.
3. Tính giới hạn của các trung bình Cesàro của $1 - 1 + 0 + 1 - 1 + 0 + \cdots$, và so sánh giới hạn đó với $\frac12$ và với $\frac23$.
:::
