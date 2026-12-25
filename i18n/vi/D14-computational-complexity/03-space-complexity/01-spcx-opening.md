---
title: "Một mê cung có một triệu phòng"
source: content/D14-computational-complexity/03-space-complexity/01-spcx-opening.md
source_hash: "55e14c89"
translator: agent
reviewed_by: ""
---

Giả sử mê cung có một triệu phòng, và một số cửa chỉ mở theo một chiều. Có lối đi nào từ phòng $s$ tới phòng $t$ hay không? Bây giờ các dấu chiếm $10^6$ bit. Nếu không có dấu, một phép tìm kiếm luôn rẽ trái ở mỗi ngã rẽ có thể đi vòng tròn mãi mãi. Ta có thể làm việc này với khoảng một nghìn bit hay không?

W. J. Savitch đã tìm ra một phương pháp vào năm 1970 [@savitch1970]. Số hiệu của các phòng có $20$ chữ số nhị phân, vì $2^{20} = 1\,048\,576$. Nếu có lối đi thì cũng có một lối đi không vào phòng nào hai lần, nên lối đi đó có ít hơn $2^{20}$ bước. Một lối đi như vậy có một phòng ở giữa, như trong @fig:spcx-maze. Vậy với mỗi phòng $w$, hãy đặt một câu hỏi nhỏ hơn:

- Có lối đi nào từ $s$ tới $w$ với không quá $2^{19}$ bước hay không?
- Và có lối đi nào từ $w$ tới $t$ với không quá $2^{19}$ bước hay không?

Nếu cả hai câu trả lời đều là “có” với một phòng $w$ nào đó thì có lối đi từ $s$ tới $t$. Nếu không có phòng $w$ nào cho hai câu trả lời “có” thì không có lối đi. Mỗi câu hỏi trong hai câu hỏi này có cùng dạng với câu hỏi đầu tiên, với độ dài bằng một nửa. Sau $20$ lần chia đôi, câu hỏi là hai phòng có trùng nhau hay không, hoặc có cửa nào dẫn từ phòng thứ nhất sang phòng thứ hai hay không, và ta chỉ cần nhìn vào mê cung.

Bộ nhớ phải chứa những gì? Ở mỗi mức trong $20$ mức, đó là câu hỏi đang để ngỏ lúc này: hai đầu và phòng ở giữa mà ta đang thử. Khi một câu hỏi đã có câu trả lời, ta xóa câu hỏi đó và dùng lại chỗ của nó. Vậy bộ nhớ chứa
$$ 20 \cdot (20 + 20 + 20) = 1200 $$
bit, và thêm vài bit để biết ta đang ở nửa nào.

Cái giá phải trả là thời gian. Nếu một câu hỏi có câu trả lời “không” thì với mỗi phòng $w$ trong $10^6$ phòng, ít nhất một trong hai câu hỏi nhỏ hơn có câu trả lời “không”. Vậy nếu không có lối đi từ $s$ tới $t$ thì có ít nhất $(10^6)^{20} = 10^{120}$ câu hỏi ở mức thấp nhất. Một phép tìm kiếm có dấu cần vài triệu bước. Phương pháp Savitch quá chậm đối với một mê cung thật, nhưng phương pháp này cho thấy một bộ nhớ nhỏ là đủ.

Các mục từ @sec:spcx-classes đến @sec:spcx-counting nghiên cứu đường đi trong đồ thị có hướng, vì tính toán của một máy là một đường đi như vậy. Hai mục cuối chứng minh các định lý của những năm 2024 và 2025: thời gian $T$ không bao giờ cần nhiều hơn $\sqrt T$ ô một cách đáng kể.

::: check chk:spcx-opening
1. Phương pháp cần bao nhiêu bit cho một mê cung có $1000$ phòng?
2. Vì sao ta có thể giả sử rằng lối đi có ít hơn $2^{20}$ bước?
3. Phương pháp phát hiện rằng có lối đi. Làm thế nào để phương pháp cũng in ra được các phòng của một lối đi mà không cần thêm nhiều bộ nhớ?
:::
