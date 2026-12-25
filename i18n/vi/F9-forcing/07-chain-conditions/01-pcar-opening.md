---
title: "Những bản số nào vẫn là bản số?"
source: content/F9-forcing/07-chain-conditions/01-pcar-opening.md
source_hash: "2cf5c7d1"
translator: agent
reviewed_by: ""
---

Cho $M$ là một mô hình bắc cầu đếm được của ZFC. Nếu một số thứ tự của $M$ là một bản số trong $M$, thì nó có thể mất tính chất này trong một mở rộng $M[G]$, vì $M[G]$ có thể có một ánh xạ mới từ một số thứ tự nhỏ hơn lên nó. Một số thứ tự không bao giờ có thể có thêm tính chất này: một ánh xạ thuộc $M$ cũng là một ánh xạ thuộc $M[G]$. Vậy các bản số của $M[G]$ là một số trong các bản số của $M$. Đó là những bản số nào? Ta xem xét hai poset đều làm việc với $\omega_1^M$.

*Một ánh xạ lên $\omega_1$.* Đặt $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)^M$. Một điều kiện là một hàm bộ phận hữu hạn từ $\omega$ đến $\omega_1^M$. Như mọi khi, $p \le q$ nói rằng $p$ là điều kiện *mạnh hơn*, ở đây nghĩa là $p \supseteq q$. Theo @prop:fpos-generic-function, hợp $g = \bigcup G$ là một hàm từ $\omega$ lên $\omega_1^M$. Vậy $\omega_1^M$ là một số thứ tự đếm được trong $M[G]$. Trong mô hình này nó không là một bản số.

*Một tập con mới của $\omega_1$.* Đặt $\mathbb{Q} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$. Một điều kiện là một hàm bộ phận đếm được từ $\omega_1^M$ đến $2$. Hàm $g = \bigcup G$ cũng là mới, và tập $\{\alpha : g(\alpha) = 1\}$ là một tập con mới của $\omega_1^M$. Nhưng theo @thm:cnch-force-ch, không có hàm mới nào từ $\omega$ vào một tập thuộc $M$. Vậy $M[G]$ không có số thực mới nào, và $\omega_1^M$ vẫn không đếm được.

Hai poset của @fig:pcar-opening khác nhau ở hai đại lượng.

*Lực lượng của các phản xích.* Một phản xích là một tập các điều kiện đôi một không tương thích. Nó là một danh sách các câu trả lời có thể có cho một câu hỏi. Trong $\mathbb{P}$, câu hỏi “$g(0)$ là gì?” có $\aleph_1$ câu trả lời có thể có, và các điều kiện $\{(0, \alpha)\}$ với $\alpha < \omega_1$ tạo thành một phản xích. Nếu mỗi câu hỏi chỉ có đếm được câu trả lời có thể có, thì $M$ có thể đoán một tập đếm được chứa $g(0)$, một tập đếm được chứa $g(1)$, và cứ thế. Khi đó $g$ sẽ không là ánh xạ lên $\omega_1^M$. Điều kiện xích đếm được hoạt động như vậy trong Chương 6.

*Độ dài của các dãy giảm có cận dưới.* Trong $\mathbb{Q}$, mỗi dãy $p_0 \ge p_1 \ge p_2 \ge \dots$ thuộc $M$ có cận dưới $\bigcup_n p_n$. Vậy một điều kiện có thể trả lời đếm được câu hỏi. Trong $\mathbb{P}$ thì khẳng định này sai: hợp của vô hạn điều kiện có thể vô hạn.

Một đại lượng không nói lên tất cả. Poset $\mathbb{Q}$ bảo vệ $\omega_1$ bằng các cận dưới của nó, và nó có các phản xích có lực lượng $2^{\aleph_0}$. Poset này có bảo vệ $\omega_2$ không? Điều đó phụ thuộc vào giá trị của $2^{\aleph_0}$ trong $M$, và Mục 7.4 đưa ra câu trả lời.

| | $\operatorname{Fn}(\omega, \omega_1)$ | $\operatorname{Fn}(\omega_1, 2, \omega_1)$ |
| --- | --- | --- |
| các phản xích lớn | lực lượng $\aleph_1$ | lực lượng $2^{\aleph_0}$ |
| các dãy có cận dưới | các dãy hữu hạn | các dãy đếm được |
| số thực mới | có | không |
| $\omega_1^M$ trong $M[G]$ | một số thứ tự đếm được | bản số không đếm được đầu tiên |

Chương này nghiên cứu cả hai đại lượng cho mọi bản số. Đại lượng thứ nhất bảo vệ các bản số từ một điểm nào đó *trở lên*, đại lượng thứ hai bảo vệ các bản số cho đến một điểm nào đó. Nếu hai phần gặp nhau, mọi bản số vẫn là bản số. Nếu chúng không gặp nhau, các bản số nằm giữa hai phần gặp nguy hiểm, và ta có thể chọn poset sao cho chúng biến mất. Cả hai trường hợp đều có ích. Trong Chương 8, các phần phải gặp nhau ở nhiều chỗ cùng một lúc. Trong Mục 7.7, ta cố ý tạo ra một khoảng trống.

Mọi phát biểu về bản số, lực lượng và phản xích đều phụ thuộc vào mô hình. Ta nói “trong $M$” khi điều đó quan trọng. Ta ký hiệu bằng $\omega_\alpha^M$ số thứ tự đóng vai trò của $\omega_\alpha$ trong $M$. Nếu $M$ và $M[G]$ có cùng $\omega_\alpha$, ta bỏ chữ $M$ đi.

::: check chk:pcar-opening
1. Đưa ra một điều kiện của $\operatorname{Fn}(\omega, \omega_1)^M$ cưỡng bức $\dot{g}(3) > \dot{g}(5)$, trong đó $\dot{g}$ là một tên của $\bigcup G$.
2. Tìm một phản xích có lực lượng $2^{\aleph_0}$ trong $\operatorname{Fn}(\omega_1, 2, \omega_1)$.
3. Vì sao một số thứ tự không là bản số trong $M$ không thể trở thành một bản số trong $M[G]$?
:::
