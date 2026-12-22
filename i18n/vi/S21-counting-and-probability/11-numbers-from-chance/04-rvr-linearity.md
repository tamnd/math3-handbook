---
title: "Trung bình của một tổng"
source: content/S21-counting-and-probability/11-numbers-from-chance/04-rvr-linearity.md
source_hash: "8da94793"
translator: agent
reviewed_by: ""
---

Để tìm $E(X)$ từ định nghĩa, bạn cần toàn bộ phân phối của $X$. Với số học sinh nhận được thẻ của mình trong câu hỏi mở đầu, phân phối cần đến các hoán vị không điểm bất động của Chương 6. Trong mục này, ta tìm trung bình mà hoàn toàn không cần phân phối. Công cụ là một quy tắc: trung bình của một tổng là tổng các trung bình.

## Tính tuyến tính của kỳ vọng

::: theorem thm:rvr-linearity (Trung bình của một tổng)
Cho $X$ và $Y$ là các biến ngẫu nhiên trên cùng một không gian mẫu. Khi đó
$$ E(X + Y) = E(X) + E(Y). $$
Tổng quát hơn, $E(X_1 + X_2 + \dots + X_n) = E(X_1) + E(X_2) + \dots + E(X_n)$ với các biến ngẫu nhiên $X_1, \dots, X_n$ trên cùng một không gian mẫu.
:::

::: proof
Theo @thm:rvr-outcomes,
$$ E(X + Y) = \sum_{\omega} \big(X(\omega) + Y(\omega)\big)\, p(\omega) = \sum_{\omega} X(\omega)\, p(\omega) + \sum_{\omega} Y(\omega)\, p(\omega) = E(X) + E(Y). $$
Với $n$ biến ngẫu nhiên, dùng quy tắc cho hai biến $n - 1$ lần: $E(X_1 + \dots + X_n) = E(X_1 + \dots + X_{n-1}) + E(X_n)$, và cứ tiếp tục như vậy.
:::

Quy tắc này là **tính tuyến tính của kỳ vọng**. Cùng với @prop:rvr-linear, nó cho $E(aX + bY + c) = aE(X) + bE(Y) + c$. Quy tắc này không có điều kiện nào. Các biến ngẫu nhiên $X$ và $Y$ có thể liên hệ với nhau theo bất kỳ cách nào. Ví dụ, $Y$ có thể là một hàm của $X$.

Với hai con xúc xắc, tổng là $S = R + B$, số đỏ cộng số xanh. Mỗi số có trung bình 3.5, nên $E(S) = 3.5 + 3.5 = 7$, không cần bảng nào. Với mười con xúc xắc, tổng kỳ vọng là $10 \cdot 3.5 = 35$, mặc dù tính phân phối của tổng đó rất dài.

## Biến chỉ thị

::: definition def:rvr-indicator (Biến chỉ thị) {lean="none: the school name for the indicator function of an event, Set.indicator with the value 1 in Mathlib"}
Cho $A$ là một biến cố. **Biến chỉ thị** của $A$ là biến ngẫu nhiên $I_A$ với $I_A(\omega) = 1$ nếu $\omega$ thuộc $A$, và $I_A(\omega) = 0$ nếu $\omega$ không thuộc $A$.
:::

Vậy $I_A = 1$ khi $A$ xảy ra và $I_A = 0$ khi $A$ không xảy ra. Phân phối của nó có hai giá trị: $P(I_A = 1) = P(A)$ và $P(I_A = 0) = 1 - P(A)$. Vậy
$$ E(I_A) = 1 \cdot P(A) + 0 \cdot (1 - P(A)) = P(A). $$

Bây giờ giả sử $X$ đếm số biến cố trong các biến cố $A_1, \dots, A_n$ xảy ra. Tại mỗi kết quả, tổng $I_{A_1} + \dots + I_{A_n}$ cộng 1 cho mỗi biến cố xảy ra và 0 cho mỗi biến cố không xảy ra. Vậy $X = I_{A_1} + \dots + I_{A_n}$, và tính tuyến tính cho
$$ E(X) = P(A_1) + P(A_2) + \dots + P(A_n). $$
Để tìm trung bình của một số đếm, hãy cộng các xác suất của các biến cố mà nó đếm. Ta không cần biết các biến cố liên hệ với nhau ra sao.

::: example ex:rvr-own-cards (Học sinh nhận được thẻ của mình)
Phát $n$ tấm thẻ có tên của $n$ học sinh, mỗi học sinh một tấm, theo một thứ tự ngẫu nhiên. Gọi $A_i$ là biến cố học sinh $i$ nhận được thẻ của chính mình. Các lần phát mà điều này xảy ra là các cách sắp xếp $n - 1$ tấm thẻ còn lại, nên $P(A_i) = \frac{(n - 1)!}{n!} = \frac{1}{n}$. Số học sinh $X$ nhận được thẻ của mình là $I_{A_1} + \dots + I_{A_n}$, nên
$$ E(X) = n \cdot \frac{1}{n} = 1. $$
Đây là câu trả lời cho câu hỏi mở đầu, với mỗi $n$. @fig:rvr-table kiểm tra điều này với $n = 3$. Với $n = 5$, @prop:inx-fixed cho số lần rút có $k = 0, 1, \dots, 5$ tên cố định là 44, 45, 20, 10, 0 và 1, và quả thật $\frac{45 + 2 \cdot 20 + 3 \cdot 10 + 5 \cdot 1}{120} = \frac{120}{120} = 1$.
:::

::: figure fig:rvr-table {fig=s21-rvr-table width=0.75}
6 cách phát 3 tấm thẻ cho 3 học sinh, mỗi hàng một cách phát. Các cột $I_1$, $I_2$ và $I_3$ ghi 1 khi học sinh 1, 2 hoặc 3 nhận được thẻ của mình, và cột cuối cùng là tổng $X$ của chúng. Mỗi cột $I_1$, $I_2$ và $I_3$ có hai số 1, nên cột $X$ có tổng $2 + 2 + 2 = 6$, và $E(X) = \frac{6}{6} = 1$.
:::

::: example ex:rvr-faces (Các mặt trong sáu lần gieo)
Gieo một con xúc xắc 6 lần. Bạn kỳ vọng thấy bao nhiêu mặt khác nhau? Gọi $A_j$ là biến cố mặt $j$ xuất hiện ít nhất một lần. Theo quy tắc của phần bù, $P(A_j) = 1 - \left(\frac{5}{6}\right)^6 = 1 - \frac{15\,625}{46\,656} \approx 0.665$. Số mặt khác nhau là $I_{A_1} + \dots + I_{A_6}$, nên trung bình của nó là $6 \cdot 0.665 \approx 3.99$. Trung bình, sáu lần gieo chỉ cho thấy khoảng 4 trong 6 mặt.
:::

::: example ex:rvr-aces-five (Số lá át trong năm lá bài)
Chia 5 lá bài, và gọi $A$ là số lá át. Gọi $C_i$ là biến cố lá bài thứ $i$ được chia là một lá át. Mỗi lá bài được chia là một lá át với xác suất $\frac{4}{52} = \frac{1}{13}$, như trong @ex:eql-second-card. Vậy $E(A) = \frac{5}{13}$. Với hai lá bài, quy tắc cho $\frac{2}{13}$, đáp số của câu 4 của @chk:rvr-expected.
:::

::: pitfall pit:rvr-product (Trung bình của một tích)
Tính tuyến tính là một quy tắc cho các tổng. Với một tích, $E(XY) = E(X)E(Y)$ nói chung là sai. Tung một đồng xu, và cho $X = Y$ là biến chỉ thị của mặt ngửa. Khi đó $XY = X$, vì $1 \cdot 1 = 1$ và $0 \cdot 0 = 0$. Vậy $E(XY) = \frac{1}{2}$, nhưng $E(X)E(Y) = \frac{1}{4}$. @sec:rvr-spread cho thấy khi nào quy tắc cho tích là đúng.
:::

::: check chk:rvr-linearity
1. Tìm tổng kỳ vọng của các số trên 4 con xúc xắc.
2. Một bài kiểm tra có 20 câu hỏi, mỗi câu có 4 đáp án để chọn. Lan đoán mỗi câu trả lời một cách ngẫu nhiên. Tìm số câu trả lời đúng kỳ vọng.
3. Tung một đồng xu 10 lần. Một “lần đổi” là một vị trí mà lần tung ở đó khác lần tung ngay trước nó. Tìm số lần đổi kỳ vọng.
4. Sáu người bạn chơi Ông già Noel bí mật. Dùng số $D_6 = 265$ của Chương 6 để tìm xác suất không ai nhận được tên của chính mình. Số người bạn kỳ vọng nhận được tên của chính mình là bao nhiêu?
:::
