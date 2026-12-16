---
title: "Bài tập"
source: content/S21-counting-and-probability/11-numbers-from-chance/exercises.md
source_hash: "1d96b78f"
translator: agent
reviewed_by: ""
---

::: exercise exr:rvr-diff {level=1}
Gieo hai con xúc xắc, và $D$ là số lớn hơn trừ số nhỏ hơn, với $D = 0$ khi hai số giống nhau. Lập bảng phân phối của $D$, và tìm $E(D)$.
:::

::: exercise exr:rvr-missing {level=1}
Một biến ngẫu nhiên $X$ nhận các giá trị 0, 1, 2 và 3 với các xác suất 0.1, 0.3, $p$ và 0.2. Tìm $p$, $P(X \ge 2)$, $E(X)$, $\operatorname{Var}(X)$ và độ lệch chuẩn của $X$.
:::

::: exercise exr:rvr-spinner {level=1}
Một vòng quay có ba phần. Nó dừng ở phần 1 với xác suất $\frac{1}{2}$ và trả 1, ở phần 2 với xác suất $\frac{1}{3}$ và trả 3, và ở phần 3 với xác suất $\frac{1}{6}$ và trả 12. Tìm số tiền thắng kỳ vọng. Một ván chơi giá 4. Tìm tiền lãi kỳ vọng của một người chơi mỗi ván.
:::

::: exercise exr:rvr-scale {level=1}
Một biến ngẫu nhiên $X$ có $E(X) = 4$ và $\operatorname{Var}(X) = 9$. Tìm $E(3X - 2)$, $\operatorname{Var}(3X - 2)$, độ lệch chuẩn của $3X - 2$, và $E(X^2)$.
:::

::: exercise exr:rvr-four-faces {level=1}
Một con xúc xắc bốn mặt ra 1, 2, 3 hoặc 4, mỗi số với xác suất $\frac{1}{4}$. Tìm trung bình, phương sai và độ lệch chuẩn của số mà nó ra.
:::

::: exercise exr:rvr-red {level=1}
Một túi có 3 quả bóng đỏ và 2 quả bóng xanh. Lấy ra hai quả bóng mà không trả lại quả thứ nhất, và $X$ là số quả bóng đỏ được lấy ra. Lập bảng phân phối của $X$ và tìm $E(X)$. Sau đó tìm lại $E(X)$ bằng hai biến chỉ thị.
:::

::: exercise exr:rvr-max-var {level=2}
Tìm phương sai và độ lệch chuẩn của số lớn hơn $M$ của hai con xúc xắc. Dùng @ex:rvr-max và @ex:rvr-max-mean.
:::

::: exercise exr:rvr-insurance {level=2}
Một công ty bán một hợp đồng bảo hiểm với giá 50. Với xác suất 0.02, công ty trả 2000 cho người mua, và trong các trường hợp còn lại, công ty không trả gì. Tìm trung bình và độ lệch chuẩn của lợi nhuận của công ty trên một hợp đồng. Công ty bán 1000 hợp đồng như vậy, và các khoản chi trả là độc lập. Tìm trung bình và độ lệch chuẩn của tổng lợi nhuận.
:::

::: exercise exr:rvr-same-mean {level=2}
Trò chơi A trả 10 với xác suất $\frac{1}{2}$. Trò chơi B trả 100 với xác suất $\frac{1}{20}$. Trong các trường hợp còn lại, mỗi trò chơi không trả gì. Chứng minh rằng hai trò chơi có cùng số tiền thắng kỳ vọng, và so sánh các độ lệch chuẩn của chúng.
:::

::: exercise exr:rvr-heads-pairs {level=2}
Tung một đồng xu 10 lần. Tìm số vị trí kỳ vọng mà ở đó một mặt ngửa đi sau một mặt ngửa. Ví dụ, HHHTH có hai vị trí như vậy.
:::

::: exercise exr:rvr-birthday {level=2}
Một lớp có 23 học sinh, và mỗi ngày sinh là một trong 365 ngày đồng khả năng, độc lập với các ngày sinh khác. Tìm số cặp học sinh kỳ vọng có cùng ngày sinh. So sánh đáp số với @thm:eql-birthday.
:::

::: exercise exr:rvr-bridge {level=2}
Chia một bộ 13 lá bài từ một cỗ bài 52 lá. Tìm số lá át, số lá cơ, và số lá hình (bồi, đầm và già) kỳ vọng trong bộ bài đó.
:::

::: exercise exr:rvr-boxes {level=2}
Ném năm quả bóng vào 5 cái hộp, mỗi quả bóng vào một hộp ngẫu nhiên, độc lập với các quả bóng khác. Tìm số hộp trống kỳ vọng.
:::

::: exercise exr:rvr-own-var {level=3}
Trong @ex:rvr-own-cards, chứng minh rằng $\operatorname{Var}(X) = 1$ với mỗi $n \ge 2$. Kiểm tra đáp số với $n = 5$ bằng các số 44, 45, 20, 10, 0 và 1.
:::

::: exercise exr:rvr-best-guess {level=3}
Cho $X$ là một biến ngẫu nhiên và $c$ là một số. Chứng minh rằng
$$ E\big((X - c)^2\big) = \operatorname{Var}(X) + \big(E(X) - c\big)^2. $$
Số $c$ nào làm cho trung bình của bình phương khoảng cách từ $X$ đến $c$ nhỏ nhất?
:::

::: exercise exr:rvr-two-indicators {level=3}
Cho $A$ và $B$ là các biến cố với $P(A) = p$ và $P(B) = q$. Chứng minh rằng
$$ \operatorname{Var}(I_A + I_B) = p(1 - p) + q(1 - q) + 2\big(P(A \cap B) - pq\big). $$
Kiểm tra quy tắc này với một đồng xu, với $A$ là biến cố “mặt ngửa” và $B$ là biến cố “mặt sấp”.
:::

::: exercise exr:rvr-records {level=4}
Các số $1, 2, \dots, n$ được xếp thành một hàng theo một thứ tự ngẫu nhiên. Một số là một kỷ lục nếu nó lớn hơn tất cả các số đứng trước nó trong hàng. Số đầu tiên luôn là một kỷ lục. Chứng minh rằng số kỷ lục kỳ vọng là $1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$. Kiểm tra quy tắc này với $n = 3$ bằng một danh sách 6 thứ tự.
:::

::: exercise exr:rvr-chebyshev {level=4}
(a) Cho $X$ là một biến ngẫu nhiên không có giá trị âm, và cho $a > 0$. Chứng minh rằng $P(X \ge a) \le \frac{E(X)}{a}$.

(b) Cho $X$ có độ lệch chuẩn $\sigma > 0$, và cho $k > 0$. Dùng (a) cho biến ngẫu nhiên $\big(X - E(X)\big)^2$ để chứng minh rằng
$$ P\big(|X - E(X)| \ge k\sigma\big) \le \frac{1}{k^2}. $$

(c) Với tổng $S$ của hai con xúc xắc, so sánh hai vế của (b) với $k = 2$.
:::

## Cùng trao đổi

1. Tại sao cái tên “biến ngẫu nhiên” là một cái tên lạ? Hãy tìm một cái tên tốt hơn, và giải thích lựa chọn của bạn.
2. Số học sinh kỳ vọng nhận được thẻ của mình là 1 với mọi sĩ số lớp. Xác suất để đúng một học sinh nhận được thẻ của mình nhỏ hơn $\frac{1}{2}$. Làm sao cả hai phát biểu đều đúng?
3. Hai khoản đầu tư có cùng tiền lãi kỳ vọng, nhưng một khoản có độ lệch chuẩn lớn hơn nhiều. Bạn sẽ chọn khoản nào cho số tiền mà bạn cần vào năm sau? Cho số tiền mà bạn cần sau 40 năm?
4. Dự án. Đánh số 10 lá bài từ 1 đến 10. Xáo chúng, chia chúng thành một hàng, và đếm số lá bài nằm đúng vị trí của mình. Làm điều này 50 lần, hoặc chia việc trong cả lớp. Tìm trung bình và độ lệch chuẩn của 50 số đếm của bạn, và so sánh chúng với các giá trị 1 và 1 của @ex:rvr-own-cards và @exr:rvr-own-var.
