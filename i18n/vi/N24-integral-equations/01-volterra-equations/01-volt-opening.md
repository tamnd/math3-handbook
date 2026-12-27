---
title: "Những bóng đèn bị hỏng"
source: content/N24-integral-equations/01-volterra-equations/01-volt-opening.md
source_hash: "56d5c1ee"
translator: agent
reviewed_by: ""
---

Giả sử bóng đèn đầu tiên bắt đầu sáng tại thời điểm 0. Một bóng đèn bắt đầu sáng tại thời điểm $s$ hỏng trước thời điểm $s + x$ với xác suất $\int_0^x f(y) \, dy$, và tuổi thọ của các bóng đèn khác nhau là độc lập. Ở đây
$$ f(t) = t e^{-t} , \qquad \int_0^\infty f(t) \, dt = 1 , \qquad \int_0^\infty t f(t) \, dt = 2 . $$
Người ta phải thay bóng đèn thường xuyên đến mức nào? Gọi $h(t)$ là tốc độ thay thế tại thời điểm $t$. Trong một khoảng thời gian ngắn từ $t$ đến $t + \Delta$ có một lần thay với xác suất xấp xỉ $h(t) \Delta$.

Có hai cách để một lần thay xảy ra ở gần $t$. Cách thứ nhất là bóng đèn đầu tiên hỏng ở gần $t$, với tốc độ $f(t)$. Cách thứ hai là một bóng đèn bắt đầu sáng tại một thời điểm $s$ sớm hơn hỏng ở gần $t$. Các bóng đèn bắt đầu sáng với tốc độ $h(s)$, và một bóng đèn như vậy hỏng với tốc độ $f(t - s)$. Vậy
$$ h(t) = f(t) + \int_0^t f(t - s) h(s) \, ds . $$ {#eq:volt-lamps}

Lập luận này không phải là một chứng minh, và @sec:volt-link-ode-renewal nối nó với quá trình đổi mới của P4. Nhưng bài toán giờ đã rõ: $f$ là hàm cho trước, còn $h$ là hàm ẩn.

Tích phân chỉ cần $h$ trên $[0, t]$. Vậy một chương trình có thể bắt đầu với $h(0) = f(0) = 0$ và tìm mỗi giá trị từ các giá trị trước đó (@alg:volt-trapezoid). Với bước $0.0025$, chương trình cho bảng sau.

| $t$ | 0.5 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $f(t)$ | 0.3033 | 0.3679 | 0.2707 | 0.1494 | 0.0733 |
| $h(t)$ | 0.3161 | 0.4323 | 0.4908 | 0.4988 | 0.4998 |

Với hàm $f$ này còn có một công thức. Hàm $h(t) = \frac12 (1 - e^{-2t})$ là nghiệm của @eq:volt-lamps, như bạn có thể kiểm tra bằng một phép tính tích phân, và hàm này có các giá trị của bảng.

Công thức không cho thấy lý do. Giới hạn là $\frac12$, và kỳ vọng của tuổi thọ là 2. Trong một khoảng thời gian dài $L$ có khoảng $L/2$ bóng đèn hỏng, nên tốc độ *trung bình* phải gần $\frac12$. Điều đó chưa chứng tỏ rằng bản thân tốc độ có giới hạn. Nếu mỗi bóng đèn sáng đúng 2 đơn vị thời gian, thì mọi lần thay mãi mãi rơi vào các thời điểm $2, 4, 6, \dots$, và không có tốc độ nào tồn tại. Nếu tuổi thọ gần như không đổi, ta dự đoán $h$ có các dao động. Các dao động này tắt dần nếu tuổi thọ có mật độ với kỳ vọng hữu hạn, theo một nghĩa mà @thm:volt-renewal nói chính xác. Trước hết ta cần câu trả lời cho ba câu hỏi.

1. Có phải lúc nào cũng có nghiệm, và nghiệm có duy nhất không? (@sec:volt-resolvent và @sec:volt-weak)
2. Nghiệm lớn bao nhiêu, nếu dữ kiện lớn hoặc hơi sai? (@sec:volt-comparison)
3. Khi nào nghiệm bị chặn trên toàn bộ thời gian? (@sec:volt-convolution và @sec:volt-paley-wiener)

::: check chk:volt-opening
1. Cho tuổi thọ có mật độ $f(t) = \frac12 e^{-t/2}$. Đoán $h$ từ giới hạn, và kiểm tra @eq:volt-lamps.
2. Chỉ ra rằng $h \ge f$ nếu $f \ge 0$ và $h \ge 0$. Giải thích bằng lời vì sao phải như vậy.
3. Trong bảng, $f$ và $h$ gần bằng nhau khi $t$ nhỏ. Vì sao?
:::
