---
title: "Những số quá dài để viết ra"
source: content/F13-proof-theory/09-bounded-arithmetic/01-barm-opening.md
source_hash: "f15705f6"
translator: agent
reviewed_by: ""
---

Một số có thể trở nên lớn đến đâu nếu bạn bắt đầu từ $x$ và chỉ được cộng và nhân? Độ lớn của số ấy có thể rất lớn, nhưng số chữ số vẫn nhỏ. Sự khác nhau này giữa độ lớn và độ dài là chủ đề của chương.

## Độ dài

Trong mục này ta đếm các chữ số thập phân, như khi viết trên giấy. Cho $x$ có năm chữ số. Khi đó $x \cdot x$ có nhiều nhất mười chữ số. Tích $x \cdot x \cdot x$ có nhiều nhất mười lăm chữ số, và khi cộng hai số, kết quả có thêm nhiều nhất một chữ số so với số dài hơn trong hai số ấy. Vậy một hạng thức được dựng từ $x$ bằng $+$ và $\cdot$ làm cho $x$ dài thêm theo một thừa số hằng, cộng với một hằng số. Các hằng số ấy phụ thuộc vào hạng thức chứ không phụ thuộc vào $x$.

Còn $2^x$ thì sao? Với $x = 99999$, số này có 30103 chữ số. Với một số $x$ có mười chữ số, nó có thể có hơn ba tỷ chữ số. Không thừa số hằng nào giải thích được điều này.

::: example ex:barm-lengths (Bốn số)
Từ mục sau trở đi, ta đếm các chữ số *nhị phân*, vì máy làm như vậy. Sau đây là cả hai cách đếm cho ba giá trị của $x$. Số $x \mathbin{\#} x$ là số mới. Đó là $2^{n \cdot n}$, trong đó $n$ là số chữ số nhị phân của $x$, và @sec:barm-smash giải thích vì sao ta cần nó.

| $x$ | chữ số của | $x$ | $x \cdot x$ | $x \mathbin{\#} x$ | $2^x$ |
| --- | --- | --- | --- | --- | --- |
| 5 | nhị phân | 3 | 5 | 10 | 6 |
| | thập phân | 1 | 2 | 3 | 2 |
| 99 | nhị phân | 7 | 14 | 50 | 100 |
| | thập phân | 2 | 4 | 15 | 30 |
| 99999 | nhị phân | 17 | 34 | 290 | 100000 |
| | thập phân | 5 | 10 | 87 | 30103 |

Với $x = 5$, số $x \mathbin{\#} x$ là số lớn nhất trong bốn số. Với $x = 99$ thì không còn như vậy nữa.
:::

Bạn có thể làm phép chia hoặc phép nhân trên giấy với các số có 290 chữ số trong vài tờ giấy. Với 30103 chữ số thì bạn sẽ bỏ cuộc, và với một số $x$ lớn hơn một chút thì máy tính cũng phải bỏ cuộc.

## Một lý thuyết yếu có thể nói về $2^x$ không?

Bây giờ hãy nghĩ đến một lý thuyết mà các hạng thức của nó chỉ được dựng bằng $+$ và $\cdot$. Lý thuyết ấy có nói được về $2^x$ hay không? Có hai câu hỏi, và câu trả lời của chúng khác nhau.

Câu hỏi thứ nhất là về việc *nói*. Có công thức nào đúng khi và chỉ khi $y = 2^x$ không? Ở đây câu trả lời là “có”, ngay cả khi mỗi lượng từ phải có một cận (@sec:barm-parikh). Nếu ai đó đưa cho bạn cả $x$ và $y$, bạn có thể kiểm tra xem $y$ có phải là lũy thừa đúng hay không, và mọi số mà phép kiểm tra cần đến đều bị chặn bởi một hạng thức theo $x$ và $y$.

Câu hỏi thứ hai là về việc *chứng minh*. Lý thuyết ấy có thể chứng minh rằng với mỗi $x$ có một số $y$ như vậy không? Nếu nó có phép quy nạp cho mọi công thức $\exists y \, \theta$ với $\theta$ bị chặn thì nó chứng minh được, như ta đã thấy trong @ex:frag-witness-power. Bây giờ giả sử mỗi công thức trong một phép quy nạp phải có cận cho từng lượng từ của nó. Để nói về $2^x$ trong một phép quy nạp, ta cần một cận cho số này, và ta không có hạng thức nào đủ lớn. Điều này chưa cho thấy rằng không có chứng minh nào, vì một chứng minh khác có thể đi đến $2^x$ bằng một đường vòng nào đó. Định lý Parikh trong mục sau loại trừ mọi đường vòng cùng một lúc.

## Các lý thuyết của chương này

Một lý thuyết có các phép quy nạp như thế được gọi là một lý thuyết của **số học bị chặn**. Ta sẽ gặp cả một cái thang gồm các lý thuyết ấy. Sau đây là ba lý thuyết đầu tiên. Cột cuối nói một số có thể dài bao nhiêu, nếu lý thuyết chứng minh rằng số ấy tồn tại với mỗi $x$ có $n$ chữ số.

| Lý thuyết | Ký hiệu cho | Quy nạp | Cho những công thức nào | Độ dài của các giá trị |
| --- | --- | --- | --- | --- |
| $\mathsf{I}\Delta_0$ | $0, S, +, \cdot$ | từ $x$ đến $x + 1$ | mọi công thức bị chặn | nhiều nhất $c \cdot n + c$ |
| $\mathsf{S}^1_2$ | các hàm tính được trong thời gian đa thức | từ một nửa của $x$ đến $x$ | $\exists y \le t \; B$ | nhiều nhất một đa thức theo $n$ |
| $\mathsf{T}^1_2$ | các hàm tính được trong thời gian đa thức | từ $x$ đến $x + 1$ | $\exists y \le t \; B$ | nhiều nhất một đa thức theo $n$ |

Trong hai dòng cuối, $B$ là một công thức không có lượng từ. Lý thuyết $\mathsf{I}\Delta_0$ mang ý tưởng cũ hơn: chặn mọi lượng từ, và cho phép mọi phép quy nạp còn lại. Hai lý thuyết kia chặn cả số các lượng từ. Chúng chỉ khác nhau ở một điểm, là cách phép quy nạp leo lên. Số bước xuất hiện chính ở điểm này: lý thuyết $\mathsf{S}^1_2$ cần $n$ bước cho một số có $n$ chữ số, còn $\mathsf{T}^1_2$ có thể cần gần $2^n$ bước.

Ngoài bốn số này, một hàm sẽ đi cùng ta suốt chương. Đó là căn bậc hai nguyên, tức là số $y$ lớn nhất với $y \cdot y \le x$. Giá trị của hàm này ngắn, nên độ dài không phải là vấn đề. Nhưng nếu bạn lần lượt thử $y = 0, 1, 2, \dots$ thì thời gian là một vấn đề. Với một số $x$ có 100 chữ số thập phân, bạn sẽ phải thử khoảng $10^{50}$ số. Ta sẽ tìm một chứng minh trong $\mathsf{S}^1_2$ rằng căn bậc hai nguyên tồn tại, và đọc ra một chương trình nhanh từ chứng minh ấy.

::: check chk:barm-opening

1. Số $x$ có năm chữ số thập phân. Số $(x \cdot x + x) \cdot x$ có thể có nhiều nhất bao nhiêu chữ số?
2. Vì sao dòng đầu tiên của @ex:barm-lengths không mâu thuẫn với khẳng định rằng $2^x$ dài hơn $x \mathbin{\#} x$ khi $x$ lớn?
3. Một thuật toán thử mọi số từ 0 đến $\sqrt{x}$. Số bước của thuật toán có bị chặn bởi một đa thức theo $x$ không? Số bước ấy có bị chặn bởi một đa thức theo số chữ số của $x$ không?
:::
