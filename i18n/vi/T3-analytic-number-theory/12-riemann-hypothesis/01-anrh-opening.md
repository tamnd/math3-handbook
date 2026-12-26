---
title: "Giả thuyết và những bằng chứng"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/01-anrh-opening.md
source_hash: "bf15b60d"
translator: agent
reviewed_by: ""
---

Các không điểm đầu tiên trong dải tới hạn có độ cao 14.1347, 21.0220 và 25.0109, và cả ba đều có phần thực $\frac12$. [[riemann-hypothesis|Giả thuyết Riemann]] nói rằng mọi không điểm không tầm thường $\rho = \beta_\rho + i\gamma_\rho$ của $\zeta(s)$ đều có $\beta_\rho = \frac12$. [[generalized-riemann-hypothesis|Giả thuyết Riemann tổng quát]] nói điều tương tự về các hàm $L(s, \chi)$ của mọi đặc trưng $\chi$ (@def:anzr-grh). Tính đến tháng 12 năm 2026, cả hai đều chưa có chứng minh hay phản chứng nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố cả hai giả thuyết, cùng với khẳng định tương tự cho hàm zeta của mọi trường số [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

## Bốn điểm hay hai điểm

Các không điểm có hai tính đối xứng (@prop:anzf-zeros). Cùng với $\rho$, các số $\bar\rho$ và $1 - \rho$ cũng là không điểm, và $1 - \bar\rho$ cũng vậy. Trên đường tới hạn ta có $1 - \bar\rho = \rho$, và các không điểm đi thành từng cặp. Một không điểm nằm ngoài đường tới hạn sẽ kéo theo ba không điểm khác, như trong @fig:anrh-opening. Hai trong bốn điểm này có cùng độ cao, và nằm ở hai phía của đường thẳng với cùng một khoảng cách.

Một không điểm đơn trên đường tới hạn không thể rời đường này khi ta thay đổi hàm số một chút mà vẫn giữ tính đối xứng. Vì thế một lần đổi dấu của hàm thực $Z(t)$ trong @eq:gz-hardy-z chứng minh rằng có một không điểm nằm *trên* đường tới hạn, chứ không chỉ ở gần nó.

## Một phép tính có thể cho thấy điều gì

Trong Chương 7, ta đếm được 649 không điểm với $0 < \gamma_\rho \le 1000$, và ta tìm thấy 649 lần đổi dấu của $Z$. Vậy giả thuyết đúng tới độ cao 1000. Cách làm đó dùng được cho mọi độ cao. Năm 2021, Platt và Trudgian công bố kỷ lục hiện nay: giả thuyết đúng với mọi $|\gamma_\rho| \le 3 \cdot 10^{12}$ [@platttrudgian2021]. Một phép tính như vậy là một chứng minh cho các không điểm tới $T$. Nó cũng có thể bác bỏ giả thuyết. Nhưng nó không thể chứng minh giả thuyết, vì có vô hạn không điểm (@cor:anzf-infinitely-many).

Các không điểm đã biết có phải là bằng chứng tốt không? Giả thuyết dễ sai hơn ở những nơi mà hàm $S(T)$ trong @def:anxf-argument lớn. Hàm này tăng chậm, nên ta mới chỉ thấy những giá trị đầu tiên của nó. Giả thuyết Mertens trong mục sau cũng đúng trong mọi bảng số, nhưng nó sai.

## Chương này chứng minh những gì

Bảng sau tách những điều ta chứng minh khỏi những điều ta chỉ phát biểu. Với mỗi kết quả được phát biểu, phần lời đều dẫn nguồn.

| Kết quả | Trạng thái | Mục |
| --- | --- | --- |
| Giả thuyết tương đương với $M(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ | được chứng minh | 12.2 |
| Các dạng cho $\psi$, $\pi$ và bội chung nhỏ nhất | được chứng minh | 12.2 |
| Các tiêu chuẩn của Robin và Lagarias, giả thuyết Mertens sai | được phát biểu | 12.2 |
| Có vô hạn không điểm nằm trên đường tới hạn (Hardy) | được chứng minh | 12.3 |
| Một tỉ lệ dương các không điểm nằm trên đường tới hạn (Selberg, Levinson, Conrey) | được phát biểu | 12.3 |
| $N(\sigma, T) = O(T^{4\sigma(1 - \sigma)} (\log T)^6)$ (Carlson) | được chứng minh | 12.4 |
| Các cận của Ingham, của Huxley, và của Guth và Maynard | được phát biểu | 12.4 |
| Số nguyên tố trong $(x, x + x^\theta]$ với một $\theta < 1$ nào đó (Hoheisel) | được chứng minh | 12.5 |
| Điều tương tự với mỗi $\theta > \frac34$ | được chứng minh từ một miền đã phát biểu | 12.5 |
| Giả thuyết Riemann kéo theo giả thuyết Lindelöf | được chứng minh | 12.6 |
| Giả thuyết Lindelöf diễn đạt qua các không điểm (Backlund) | được phát biểu | 12.6 |
| Phương pháp Turing, với một cận cho tích phân của $S(t)$ | được chứng minh | 12.7 |
| Phi thặng dư nhỏ nhất modulo $p$ là $O(\log^2 p)$ dưới giả thuyết tổng quát (Ankeny) | được chứng minh | 12.8 |
| Các hằng số của Bach, phép thử Miller, tương quan cặp, hằng số de Bruijn-Newman | được phát biểu | 12.8 |

::: check chk:anrh-opening
1. Giả sử $0.6 + 100i$ là một không điểm. Khi đó những số nào khác cũng là không điểm?
2. Một chương trình tìm được 28 lần đổi dấu của $Z(t)$ với $0 < t \le 100$, và $N(100) = 29$. Bạn biết gì về không điểm còn thiếu?
:::
