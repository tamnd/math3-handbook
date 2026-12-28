---
title: "Bạn đã sẵn sàng chưa?"
source: content/P7-mathematical-statistics/00-front/02-p7-are-you-ready.md
source_hash: "613b626b"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này lấy từ P2 Thống kê, P3 Lý thuyết xác suất, P8 Xác suất nhiều chiều, N2 Giải tích nhiều biến và A1 Đại số tuyến tính. Bài có 15 câu hỏi. Hãy làm với bút chì và một bảng của phân phối chuẩn. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:p7-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn học tới chương cần đến mục đó trong cuốn sách này. Câu 2, 7 và 15 cần cho Chương 1, và câu 5 cần cho Chương 2. Câu 1, 3 và 14 cần cho Chương 3, và câu 4 và 13 cần cho Chương 4. Câu 8 và 10 cần từ Chương 5 trở đi, câu 6 cần cho Chương 6, và câu 12 cần cho Chương 7. Câu 9 và 11 cần cho Chương 10.

## Ước lượng và kiểm định

1. Cho $X_1, \ldots, X_{16}$ độc lập và có phân phối chuẩn với kỳ vọng $\mu$ và phương sai $\sigma^2$. Nêu phân phối đồng thời của trung bình $\bar X$ và phương sai mẫu $S^2$. Đại lượng $\frac{4(\bar X - \mu)}{S}$ có phân phối nào? Những khẳng định nào trong số này cần đến giả thiết dữ liệu có phân phối chuẩn?
2. Một đồng xu ra mặt ngửa với xác suất $p$ chưa biết. Bạn tung nó $n = 10$ lần và được $T$ mặt ngửa. Cho $X_i = 1$ nếu lần tung thứ $i$ ra mặt ngửa, và $X_i = 0$ nếu không. Chỉ ra rằng $T$ là đủ. Tích $X_1 X_2$ của hai lần tung đầu có kỳ vọng $p^2$. Tính $E(X_1 X_2 \mid T)$, và nêu giá trị của nó khi $T = 7$. Vì sao không thể có ước lượng không chệch nào của $p^2$ với phương sai nhỏ hơn?
3. Thời gian sống $X_1, \ldots, X_n$ của các bóng đèn là độc lập và có mật độ $\lambda e^{-\lambda x}$ với $x > 0$. Tìm ước lượng hợp lý cực đại của $\lambda$ và thông tin Fisher của một thời gian sống. Phân phối giới hạn của $\sqrt{n}\,(\hat\lambda - \lambda)$ là gì? Với $n = 100$ và $\hat\lambda = 2$, hãy nêu một khoảng cho $\lambda$ có mức tin cậy khoảng 95 phần trăm.
4. Bạn có 9 giá trị độc lập, có phân phối chuẩn với kỳ vọng $\mu$ và phương sai 1. Tìm kiểm định mạnh nhất của $\mu = 0$ đối với $\mu = 1$ ở mức $0.05$, và lực của nó. Vì sao cùng một kiểm định ấy là tốt nhất đối với mỗi $\mu > 0$? Vì sao không có kiểm định nào như vậy đối với mọi $\mu \ne 0$?
5. Xác suất $p$ của một đồng xu có phân phối tiên nghiệm $\operatorname{Beta}(2, 2)$, và bạn thấy 7 mặt ngửa trong 10 lần tung. Nêu phân phối hậu nghiệm. Ước lượng $a$ nào của $p$ làm cho trung bình hậu nghiệm của $(a - p)^2$ nhỏ nhất? Ước lượng nào làm cho trung bình hậu nghiệm của $\lvert a - p \rvert$ nhỏ nhất?
6. Vectơ $Z$ có 12 tọa độ chuẩn tắc độc lập, và $M$ là ma trận của phép chiếu trực giao lên một không gian con có số chiều 2. Nêu phân phối đồng thời của $\lVert M Z \rVert^2$ và $\lVert Z - M Z \rVert^2$. Lấy đại lượng thứ nhất chia cho đại lượng thứ hai. Phải nhân thương này với số nào để được một đại lượng có phân phối $F$?

## Phân phối và giới hạn

7. Cặp $(X, Y)$ có phân phối chuẩn đồng thời. Cả hai kỳ vọng bằng 0, cả hai phương sai bằng 1, và hiệp phương sai là $\rho$. Tìm phân phối có điều kiện của $Y$ khi biết $X = x$. Hàm $g$ nào làm cho $E(Y - g(X))^2$ nhỏ nhất có thể, và giá trị nhỏ nhất đó là bao nhiêu?
8. Cho $X_n \Rightarrow X$, và cho $Y_n$ tiến tới một hằng số $c$ theo xác suất. Các giới hạn theo phân phối của $X_n + Y_n$ và của $X_n Y_n$ là gì? Bây giờ lấy các biến hằng $X_n = \frac1n$. Xác suất $P(X_n \le 0)$ có tiến tới $P(X \le 0)$ không? Với những tập $B$ nào thì từ $X_n \Rightarrow X$ ta có $P(X_n \in B) \to P(X \in B)$?
9. Cho $X_n = n$ với xác suất $\frac1n$ và $X_n = 0$ trong trường hợp còn lại. Biến $X_n$ có tiến tới 0 theo xác suất không? Các kỳ vọng có tiến tới 0 không? Nêu tên tính chất còn thiếu ở đây. Chỉ ra rằng một dãy có $E X_n^2 \le 5$ với mỗi $n$ thì có tính chất này.
10. Trong $n$ phép thử độc lập, các kết quả 1, 2, 3 có các xác suất $p_1$, $p_2$, $p_3$ và các số đếm $N_1$, $N_2$, $N_3$. Phân phối giới hạn của vectơ có các tọa độ $\frac{N_i - n p_i}{\sqrt n}$ là gì? Ma trận hiệp phương sai của phân phối đó có khả nghịch không?
11. Dưới phân phối $P$, biến $Z$ có phân phối chuẩn tắc. Cho $h$ là một số thực, và đặt $dQ = e^{hZ - h^2/2} \, dP$. Chỉ ra rằng $Q$ là một xác suất. Dưới $Q$, biến $Z$ có phân phối nào?

## Lớp hàm, entropy và khoảng cách

12. Xét lớp gồm mọi nửa đường thẳng $(-\infty, t]$. Số chiều VC của lớp này là bao nhiêu? Lớp này có thể cắt ra bao nhiêu tập con khác nhau từ $n$ điểm của đường thẳng? Cho $F$ là một hàm phân phối liên tục. Chỉ ra rằng khoảng $\frac{1}{\varepsilon^2}$ nửa đường thẳng là đủ để hàm chỉ báo của mỗi nửa đường thẳng cách hàm chỉ báo của ít nhất một trong các nửa đường thẳng đó không quá $\varepsilon$ trong $L_2(F)$. Tích phân $\int_0^1 \sqrt{\ln \frac{1}{\varepsilon^2}} \, d\varepsilon$ có hữu hạn không?
13. Tính entropy tương đối của phân phối chuẩn có kỳ vọng $h$ và phương sai 1 đối với phân phối chuẩn tắc. Với các mẫu cỡ $n$ thì đại lượng này là bao nhiêu? Dùng bất đẳng thức Pinsker để chặn khoảng cách biến phân toàn phần giữa hai phân phối của mẫu khi $h = \frac{1}{\sqrt n}$. So sánh cận này với khoảng cách chính xác.

## Ma trận và đạo hàm

14. Cho $\Sigma = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Tìm các trị riêng và ma trận nghịch đảo của nó. Ma trận này có xác định dương không? So sánh phần tử $\Sigma_{11}$ với $\frac{1}{(\Sigma^{-1})_{11}}$. Cho $X$ là một vectơ chuẩn với kỳ vọng 0 và ma trận hiệp phương sai $\Sigma$. Đại lượng $X^{\mathsf T} \Sigma^{-1} X$ có phân phối nào?
15. Đặt $f(x, y) = \ln(1 + e^x + e^y)$. Tìm gradient và ma trận các đạo hàm bậc hai của $f$ tại $(0, 0)$. Dùng công thức Taylor bậc hai để tính gần đúng $f(0.1, 0.1)$.
