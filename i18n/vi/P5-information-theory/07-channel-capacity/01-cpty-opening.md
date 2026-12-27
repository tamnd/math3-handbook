---
title: "Một chiếc máy chữ tồi"
source: content/P5-information-theory/07-channel-capacity/01-cpty-opening.md
source_hash: "bbc756e5"
translator: agent
reviewed_by: ""
---

Gọi $X$ là phím và $Y$ là chữ cái được in ra. Nếu bên đọc biết phím, thì đầu ra là một trong hai chữ cái với xác suất bằng nhau. Vậy $H(Y \mid X) = 1$ với mỗi phân phối của các phím, và theo @eq:mutu-forms
$$ I(X; Y) = H(Y) - H(Y \mid X) = H(Y) - 1 . $$ {#eq:cpty-typewriter}

Cứ hai phím lấy một phím, mỗi phím được lấy có xác suất $\frac1{13}$. Khi đó mỗi chữ cái trong cả 26 chữ cái được in ra với xác suất $\frac1{26}$. Vậy $H(Y) = \log 26$ và
$$ I(X; Y) = \log 26 - 1 = \log 13 = 3.70 . $$

Bây giờ hãy gõ cả 26 phím với tần suất như nhau. Đầu ra lại có phân phối đều, và @eq:cpty-typewriter cho cùng số $\log 13$. Với số phím gấp đôi, bên gửi đưa $\log 26 = 4.70$ bit vào máy, và một bit bị mất.

Một phân phối khác có thể tốt hơn không? Câu trả lời là “không”. Đầu ra có 26 chữ cái, nên $H(Y) \le \log 26$ theo @thm:entr-bounds, với mỗi phân phối của các phím. Theo @eq:cpty-typewriter, thông tin không vượt quá $\log 13$. Như vậy câu hỏi cho một lần gõ đã được giải quyết. Với nhiều lần gõ, bên gửi có thể chọn cả từ, với các chữ cái phụ thuộc nhau. @sec:cpty-composition chỉ ra rằng cách này cũng không giúp gì: $n$ lần gõ mang không quá $n \log 13$ bit.

## Một bit có nhiễu

Máy chữ là một trường hợp may mắn, vì 13 phím của máy không bao giờ bị nhầm lẫn với nhau. Hầu hết các kênh không có những phím như vậy. Giả sử một bit đến nơi bị sai với xác suất 0.1. Cả hai đầu ra đều có thể xảy ra với cả hai đầu vào, nên không đầu ra nào là bằng chứng chắc chắn về đầu vào.

Một kế hoạch tự nhiên là lặp lại. Gửi mỗi bit ba lần và quyết định theo đa số. Quyết định này sai nếu hai hoặc ba bản sao bị sai, và xác suất của việc này là
$$ 3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028 . $$
Với năm bản sao, xác suất này là 0.00856. Xác suất sai trở nên nhỏ, nhưng ta phải trả bằng thời gian. Ba bản sao dùng kênh ba lần cho một bit, và năm bản sao dùng kênh năm lần. Nếu xác suất sai phải dần tới 0 theo cách này, thì số bit trên mỗi lần dùng kênh cũng dần tới 0.

Công thức kể một câu chuyện khác. Một bit đầu vào cân đối có $I(X; Y) = 1 - h(0.1) = 0.531$ đối với kênh này (@ex:mutu-noisy-bit), và ta sẽ thấy rằng không phân phối đầu vào nào khác cho nhiều hơn. Nếu thông tin cư xử như một chất lỏng, thì khoảng 0.531 bit trên mỗi lần dùng kênh sẽ đến nơi, với xác suất sai nhỏ tùy ý. Số này lớn hơn nhiều so với $\frac13$ hoặc $\frac15$. Chương 9 chứng minh rằng điều đó làm được, và Chương 8 chứng minh rằng không thể đạt được số nào lớn hơn 0.531. Cả hai chương đều cần con số mà ta nghiên cứu ở đây.

::: check chk:cpty-opening
1. Một máy chữ có 26 phím in ra chữ cái của phím, chữ cái tiếp theo, hoặc chữ cái sau đó nữa, mỗi trường hợp với xác suất $\frac13$. Thông tin $I(X; Y)$ có thể lớn đến đâu?
2. Bạn có thể dùng bao nhiêu phím của máy này sao cho bên đọc không bao giờ phải nghi ngờ? So sánh $\log$ của số này với phần 1.
:::
