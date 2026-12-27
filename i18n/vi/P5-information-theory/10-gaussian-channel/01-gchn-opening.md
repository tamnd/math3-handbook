---
title: "Một đường dây điện thoại"
source: content/P5-information-theory/10-gaussian-channel/01-gchn-opening.md
source_hash: "4a4f85a2"
translator: agent
reviewed_by: ""
---

Một đường dây điện thoại cho qua các tần số của một dải tần rộng 3100 Hz, và không cho qua gì khác. Trên đường đi, tín hiệu bị cộng thêm nhiễu. Công suất của tín hiệu gấp 1000 lần công suất của nhiễu. Đường dây mang được bao nhiêu bit trong một giây?

Trong @sec:gchn-parallel ta sẽ thấy rằng một dải tần 3100 Hz cho phép bên gửi tự do chọn 6200 số thực trong mỗi giây. Vậy câu hỏi tách thành hai. Một số thực mang được bao nhiêu bit qua nhiễu? Và vì sao lại là 6200 số?

Sau đây là một câu trả lời thô cho câu hỏi thứ nhất. Đo mọi số theo đơn vị là độ lớn điển hình của nhiễu. Nhiễu có công suất 1, nên trung bình bình phương của nhiễu là 1. Tín hiệu có công suất 1000, nên các số của tín hiệu có độ lớn điển hình $\sqrt{1000} = 31.6$. Bên nhận không thể phân biệt hai giá trị có khoảng cách nhỏ hơn 1 nhiều. Vậy một số mang được sự lựa chọn giữa khoảng 32 giá trị, tức là khoảng $\log 31.6 = 4.98$ bit.

Lập luận này trông quá thô để có thể đúng, nhưng kết quả gần như chính xác. Chương này chứng minh rằng tốc độ lớn nhất là
$$ C = \frac12 \log \Big( 1 + \frac PN \Big) $$
bit cho mỗi số, trong đó $P$ là công suất của tín hiệu và $N$ là công suất của nhiễu. Với $\frac PN = 1000$, tốc độ này là 4.984 bit. Đường dây mang được $6200 \cdot \frac12 \log 1001 = 30898$ bit trong một giây, và không có mã nào, dù dài đến đâu, làm tốt hơn.

Nhiễu của đường dây này yếu. Trong @fig:gchn-channel, nhiễu mạnh hơn nhiều: ở hình đó, công suất của tín hiệu chỉ gấp bốn lần công suất của nhiễu.

Kế hoạch gồm bốn phần.

1. *Entropy của một số thực là gì?* @sec:gchn-entropy thay tổng bằng tích phân. Kết quả $h(X)$ không đếm số bit, nhưng hiệu của hai giá trị như vậy thì có.
2. *Phân phối nào bất định nhất?* Với một công suất cho trước, đó là phân phối chuẩn (@sec:gchn-maximum). Kết quả này cho công thức của $C$ (@sec:gchn-channel).
3. *$C$ có thật sự là ranh giới không?* @sec:gchn-coding chứng minh rằng mỗi tốc độ nhỏ hơn $C$ đều đạt được, và @sec:gchn-converse chứng minh rằng không có tốc độ nào lớn hơn $C$ đạt được.
4. *Còn các tín hiệu theo thời gian thì sao?* @sec:gchn-parallel chia một công suất cho nhiều kênh và biến dải tần thành 6200 số trong một giây.

::: check chk:gchn-opening
1. Công suất của tín hiệu gấp 15 lần công suất của nhiễu. Công thức cho bao nhiêu bit với mỗi số?
2. Khi không có nhiễu, một số thực có thể mang một lượng dữ liệu tùy ý. Bạn sẽ đóng gói một triệu bit vào một số của khoảng $[0, 1]$ như thế nào?
3. Có người nói: “Với công suất gấp đôi, đường dây mang được số bit gấp đôi.” Hãy tính mức tăng thật sự cho đường dây điện thoại.
:::
