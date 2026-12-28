---
title: "Một dãy không có giới hạn tính được"
source: content/F13-proof-theory/10-second-order-arithmetic/01-soar-opening.md
source_hash: "d81a948a"
translator: agent
reviewed_by: ""
---

Một giáo trình giải tích nhập môn chứng minh rằng một dãy không giảm các số thực có giới hạn nếu dãy luôn ở dưới một cận nào đó. Chứng minh lấy tập tất cả các số bị một phần tử nào đó của dãy vượt qua, rồi tìm điểm cuối của tập này. Một chương trình có làm việc này thay ta được không? Ta đưa cho chương trình dãy ấy, và nó đưa lại cho ta giới hạn, với độ chính xác tùy ý.

Mục này có một dãy phân số mà không chương trình nào làm được việc đó.

## Cộng thêm khi một chương trình dừng

Trong F5, các chương trình thanh ghi được đánh số là $P_0, P_1, P_2, \dots$, và $K$ là tập các số $e$ sao cho $P_e$ dừng trên đầu vào $e$. Không chương trình nào quyết định được những số nào thuộc $K$ (@thm:halt-halting). Nhưng ta có thể chờ. Hãy cho $P_0, P_1, P_2, \dots$ chạy song song, mỗi chương trình trên số của chính nó. Ngay khi $P_e$ dừng, hãy cộng $2^{-e - 1}$ vào một tổng. Tổng sau giai đoạn $s$ là

$$ c_s = \sum \{ 2^{-e - 1} : e \le s \text{ và } P_e \text{ dừng trên } e \text{ trong vòng } s \text{ bước} \} . $$ {#eq:soar-specker}

::: example ex:soar-eight-programs (Tám chương trình)
Đây là một bảng cho tám chương trình. Ta tự nghĩ ra bảng này, để các thời gian đều khác nhau và nhỏ. (Với cách đánh số của F5, phần lớn các chương trình đầu tiên dừng trong vòng hai bước, xem @sec:soar-computing.)

| chương trình $e$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dừng trên $e$ sau | 3 bước | không bao giờ | 2 bước | 7 bước | không bao giờ | 5 bước | không bao giờ | không bao giờ |
| đầu ra của nó | 1 | | 0 | 0 | | 4 | | |

Giả sử không chương trình nào có số lớn hơn 7 dừng. Khi đó các tổng là

| giai đoạn $s$ | 0, 1 | 2 | 3, 4 | 5, 6 | 7, 8, ... |
| --- | --- | --- | --- | --- | --- |
| chương trình mới | không có | 2 | 0 | 5 | 3 |
| $c_s$ | $0$ | $\frac{1}{8}$ | $\frac{5}{8}$ | $\frac{41}{64}$ | $\frac{45}{64}$ |

Chương trình 2 dừng đầu tiên, và nó mang lại $2^{-3}$. Chương trình 0 mang lại bước tăng lớn nhất. Ta sẽ trở lại bảng này trong mỗi phần của chương, và khi đó các đầu ra cũng sẽ quan trọng.
:::

Các tổng không bao giờ giảm. Chúng luôn ở dưới 1, vì $\frac{1}{2} + \frac{1}{4} + \dots + 2^{-s - 1} < 1$. Vậy có một giới hạn $c$. Nhưng $c_s$ gần $c$ đến mức nào? Ở giai đoạn 4 của ví dụ, không có gì cho bạn biết rằng chương trình 3 rồi sẽ dừng.

## Giới hạn biết quá nhiều

Bây giờ giả sử có người đưa cho ta giới hạn, ở đây là $c = \frac{45}{64}$. Khi đó ta có thể biết được về chương trình 1. Ở giai đoạn 3, tổng là $\frac{5}{8} = \frac{40}{64}$, nên chỉ còn thiếu $\frac{5}{64}$. Nếu chương trình 1 dừng muộn hơn, nó sẽ mang lại $\frac{1}{4}$, và tổng sẽ nhảy qua giới hạn. Vậy chương trình 1, đến giai đoạn 3 vẫn chưa dừng, không bao giờ dừng.

Cách này dùng được cho mỗi chương trình. Nhắc lại rằng một số thực $c$ là *tính được* nếu có một chương trình tính từ $k$ một số hữu tỉ $q_k$ với $|c - q_k| \le 2^{-k}$ (F5, @sec:kolm-prefix).

::: proposition prop:soar-specker (Dãy Specker) {lean="none: mệnh đề này cần một cách đánh số các chương trình cùng với thời gian dừng, mà thư viện này chưa phát biểu"}
Có một chương trình tính từ $s$ số hữu tỉ $c_s$ của @eq:soar-specker. Dãy này không bao giờ giảm, và $c_s < 1$ với mọi $s$. Giới hạn $c$ của dãy không tính được.
:::

::: proof
Để tính $c_s$, hãy cho $s + 1$ chương trình chạy, mỗi chương trình nhiều nhất $s$ bước. Ta đã thấy rằng dãy không giảm và luôn ở dưới 1.

Giả sử có một chương trình tính các số $q_k$ với $|c - q_k| \le 2^{-k}$. Ta chỉ ra cách quyết định xem $P_e$ có dừng trên $e$ hay không.

1. Tính $q = q_{e + 3}$. Với $\varepsilon = 2^{-e - 3}$, ta có $q - \varepsilon \le c \le q + \varepsilon$.
2. Tính $c_e, c_{e + 1}, c_{e + 2}, \dots$ cho đến khi gặp một giai đoạn $s \ge e$ có $c_s \ge q - 2 \varepsilon$. Điều này sẽ xảy ra, vì các tổng đến gần $c$ tùy ý, và $c > q - 2 \varepsilon$.
3. Xem $P_e$ đã dừng trên $e$ trong vòng $s$ bước hay chưa. Nếu đã dừng thì $e \in K$. Nếu chưa dừng thì $e \notin K$.

Chỉ câu trả lời cuối cùng cần một lý do. Ở giai đoạn của bước 2, ta có
$$ c - c_s \le (q + \varepsilon) - (q - 2 \varepsilon) = 3 \varepsilon < 4 \varepsilon = 2^{-e - 1} . $$
Giả sử $P_e$ dừng trên $e$ sau nhiều hơn $s$ bước. Khi đó một tổng nào đó về sau chứa số hạng $2^{-e - 1}$, mà $c_s$ không có, dù $e \le s$. Vậy $c \ge c_s + 2^{-e - 1}$, mâu thuẫn.

Như vậy có một chương trình quyết định $K$, và điều này mâu thuẫn với @thm:halt-halting.
:::

E. Specker tìm ra một dãy tính được thuộc loại này năm 1949 [@specker1949].

## Định lý của giải tích cần những gì

Quy tắc cho dãy là một chương trình. Giới hạn thì không. Ai nói “mỗi dãy không giảm bị chặn trên có giới hạn” là khẳng định rằng có một số tồn tại, và số này chứa câu trả lời cho mọi câu hỏi $e \in K$. Vậy định lý cần một tập mà không chương trình nào quyết định được.

Đây là chủ đề của chương. Ta viết ra những lý thuyết nói về các số và về các *tập hợp* số. Chúng khác nhau ở những tập mà chúng khẳng định là tồn tại. Rồi với một định lý của giải tích, ta hỏi: chứng minh của định lý ấy cần khẳng định nào về các tập hợp, và một khẳng định yếu hơn có đủ không?

Có năm lý thuyết xuất hiện hết lần này đến lần khác. Bảng sau nói mỗi lý thuyết cho ta những tập nào, bằng những từ mà các mục sau sẽ làm cho chính xác. Mỗi lý thuyết chứng minh tất cả những gì mà các lý thuyết ở phía trên nó chứng minh.

| Lý thuyết | Từ các tập cho trước, nó tạo ra | Mục |
| --- | --- | --- |
| $\mathsf{RCA}_0$ | những tập mà một chương trình quyết định được, nếu nó được phép hỏi về các tập cho trước | 10.2, 10.3 |
| $\mathsf{WKL}_0$ | thêm một đường đi trong mỗi cây 0-1 vô hạn | 10.5, 10.6 |
| $\mathsf{ACA}_0$ | thêm bài toán dừng của mỗi tập, và mỗi tập được định nghĩa bằng các lượng từ trên các số | 10.4 |
| $\mathsf{ATR}_0$ | thêm kết quả của các bước như vậy lặp lại dọc theo một thứ tự tốt | 10.8 |
| $\Pi^1_1\text{-}\mathsf{CA}_0$ | thêm những tập được định nghĩa bằng một lượng từ “với mọi tập hợp” | 10.8 |

Ta sẽ thấy rằng định lý về các dãy không giảm bị chặn trên cần đúng $\mathsf{ACA}_0$.

::: check chk:soar-opening

1. Trong @ex:soar-eight-programs, giả sử chương trình 6 dừng sau 9 bước. Khi đó $c_9$ bằng bao nhiêu?
2. Có người khẳng định rằng giới hạn là $\frac{45}{64}$, và ở giai đoạn 5 tổng là $\frac{41}{64}$. Những chương trình nào từ 0 đến 5 vẫn còn có thể dừng?
3. Chứng minh của @prop:soar-specker dùng điều kiện $s \ge e$ ở chỗ nào?
:::
