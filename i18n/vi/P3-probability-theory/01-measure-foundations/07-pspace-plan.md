---
title: Điều gì thay đổi và điều gì không
source: content/P3-probability-theory/01-measure-foundations/07-pspace-plan.md
source_hash: "0ebddb68"
translator: agent
reviewed_by: ""
---

Cho $X_1, X_2, \ldots$ độc lập, mỗi biến có hàm mật độ $2 x^{-3}$ trên $[1, \infty)$. Khi đó $\mathbb{E}[X_1] = \int_1^\infty 2 x^{-2} \, dx = 2$, nhưng $\mathbb{E}[X_1^2] = \int_1^\infty 2 x^{-1} \, dx = \infty$. Các trung bình lũy tiến $(X_1 + \cdots + X_n)/n$ có hội tụ về $2$ không? Luật mạnh số lớn của P1 (@thm:strong-law-fourth-moment) cần mômen bậc bốn hữu hạn, và luật yếu số lớn của P1 cần phương sai hữu hạn. Vậy P1 không cho câu trả lời, dù mỗi $X_k$ đều có trung bình hữu hạn. Chương 4 chứng minh rằng câu trả lời là có, với xác suất $1$. Chứng minh đó cần các công cụ của chương này: một dãy vô hạn các biến độc lập trên một không gian xác suất, và các biến cố mà toàn bộ dãy quyết định.

Đây là khuôn mẫu của cả cuốn sách. P1 đã chứng minh nhiều định lý giới hạn dưới các điều kiện phụ, như mômen bậc bốn hữu hạn hoặc hàm sinh mômen, hoặc đã phát biểu chúng và để phần chứng minh lại về sau. P3 bỏ các điều kiện phụ đó và đưa ra các chứng minh còn thiếu. Các phép tính của P1 vẫn giữ nguyên. Trung bình là một tổng hoặc một tích phân, phương sai của một tổng các biến độc lập là tổng các phương sai, và một phân phối được xác định bởi hàm phân phối của nó. Điều thay đổi là nền móng bên dưới chúng. Biến cố là các tập của một σ-đại số, kỳ vọng là các tích phân của N6, và giới hạn của các biến ngẫu nhiên là các biến ngẫu nhiên.

## Con đường

@fig:pspace-road và bảng dưới đây nối các phát biểu của P1 với các chương của P3 chứng minh chúng trong trường hợp tổng quát.

::: figure fig:pspace-road {fig=p3-pspace-road width=1.0}
Con đường của cuốn sách. Mỗi hàng nối một phát biểu của P1, trong một trường hợp riêng hoặc chưa có chứng minh, với chương của P3 chứng minh nó trong trường hợp tổng quát.
:::

| Phát biểu của P1 | Điều P1 đã giả thiết | Nơi P3 chứng minh nó trong trường hợp tổng quát |
| --- | --- | --- |
| Xác suất trên một σ-đại số (@def:probability-space) | các phân phối cho bởi bảng và hàm mật độ | Chương 1: phần tử ngẫu nhiên, σ(X), mọi phân phối trên $\mathbb{R}$ |
| Bổ đề thứ hai của Borel và Cantelli (@thm:borel-cantelli-second) | các biến cố độc lập | Chương 3: luật 0-1 của Kolmogorov, luật Hewitt-Savage |
| Luật mạnh số lớn (@thm:strong-law-fourth-moment) | mômen bậc bốn hữu hạn | Chương 4: trung bình hữu hạn là đủ |
| Định lý liên tục (@thm:mgf-continuity) | hàm sinh mômen, chỉ phát biểu | Chương 5: tính chặt, định lý chọn Helly |
| Tính duy nhất của hàm sinh mômen (@thm:mgf-uniqueness) | phát biểu không chứng minh | Chương 6: hàm đặc trưng và công thức ngược |
| Định lý giới hạn trung tâm (@thm:clt) và cận Berry-Esseen (@prop:berry-esseen) | các phân phối như nhau, cận chỉ được phát biểu | Chương 7: điều kiện Lindeberg, chứng minh của tốc độ |
| Cận Chernoff (@thm:chernoff-bound) | chỉ có cận trên | Chương 8: định lý Cramér, tốc độ mũ chính xác |
| Kỳ vọng có điều kiện (@thm:conditional-expectation-exists) | theo một biến, qua N6 | Chương 9: theo một σ-đại số, phân phối có điều kiện chính quy |
| Đẳng thức Wald (@thm:wald-identity) | một số đếm $N$ độc lập với các số hạng | Chương 10 và 11: định lý dừng tùy chọn, sự hội tụ martingale |
| Sự hội tụ của xích (@thm:markov-convergence) | thời gian rời rạc | Chương 12: nhân Markov, quá trình Poisson, xích trong thời gian liên tục |
| Mô phỏng chuyển động Brown (P1, Chương 13) | bước ngẫu nhiên với các bước nhỏ | Chương 13: cách dựng của Lévy và các tính chất đầu tiên |

Các Chương 1 đến 4 đặt nền móng và chứng minh luật mạnh số lớn. Các Chương 5 đến 8 nghiên cứu các giới hạn theo phân phối: hội tụ yếu, hàm đặc trưng, định lý giới hạn trung tâm và độ lệch lớn. Các Chương 9 đến 11 nghiên cứu phép lấy điều kiện và martingale. Các Chương 12 và 13 là cái nhìn đầu tiên về các quá trình trong thời gian liên tục.

## Chương này đã cho gì

Chương này đã biến bốn điều của P1 thành các công cụ mà phần còn lại của cuốn sách dùng không cần giải thích thêm.

1. Một mô hình của một thí nghiệm ngẫu nhiên là một không gian xác suất, và nhiều không gian mô hình hóa cùng một thí nghiệm (@prop:pspace-three-models). Các câu hỏi là về phân phối, và một phân phối trên $\mathbb{R}$ được xác định bởi giá trị của nó trên các nửa đường thẳng (@thm:pspace-law-unique).
2. Một phần tử ngẫu nhiên nhận giá trị trong một không gian đo được bất kỳ đều có một phân phối, là độ đo ảnh của nó (@def:pspace-law). Vectơ ngẫu nhiên, dãy ngẫu nhiên và hàm ngẫu nhiên đều là các phần tử ngẫu nhiên.
3. σ-đại số $\sigma(X)$ chứa các biến cố mà $X$ quyết định, và một biến $\sigma(X)$-đo được là một hàm của $X$ (@thm:pspace-doob-dynkin).
4. Mỗi phân phối trên $\mathbb{R}$ là tổng của một phần rời rạc, một phần liên tục tuyệt đối và một phần liên tục kỳ dị (@thm:pspace-lebesgue-decomposition-law). Mỗi phân phối, và mỗi dãy phân phối độc lập, đều có thể được tạo ra từ một biến đều (@prop:pspace-quantile-sample).

::: pitfall pit:pspace-which-space (Đừng phụ thuộc vào không gian)
Một khẳng định phụ thuộc vào việc chọn không gian thường không phải là một khẳng định của xác suất. “Biến $X$ là ánh xạ đồng nhất trên $[0, 1)$” phụ thuộc vào không gian. “Biến $X$ có phân phối đều trên $[0, 1)$” thì không. Hai biến có cùng phân phối trên hai không gian khác nhau có cùng trung bình, cùng các phân vị và cùng các xác suất đuôi. Khi một chứng minh dựng một không gian thuận tiện, như trong chứng minh của @prop:pspace-quantile-sample, kết quả phải được phát biểu theo các phân phối.
:::

::: check chk:pspace-plan
1. Với các biến trong ví dụ mở đầu, luật yếu số lớn của P1 có áp dụng được không? Vì sao?
2. Chương nào của P3 chứng minh định lý giới hạn trung tâm cho tổng các biến độc lập có các phân phối khác nhau?
3. Cho $X$ là ánh xạ đồng nhất trên $[0, 1)$ và $Y(\omega) = 1 - \omega$ trên cùng không gian. Hỏi $X$ và $Y$ có bằng nhau không? Chúng có cùng phân phối không?
:::
