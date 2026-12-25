---
title: "Bạn đã sẵn sàng chưa?"
source: content/P5-information-theory/00-front/02-p5-are-you-ready.md
source_hash: "79784541"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này lấy từ P1 Xác suất, N3 Giải tích thực, N1 Giải tích và D1 Toán rời rạc. Bài có 15 câu hỏi. Hãy làm với bút chì và một máy tính bỏ túi đơn giản. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:p5-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn học tới chương cần đến mục đó trong cuốn sách này. Câu 1, 2, 3, 7, 11 và 12 cần cho Chương 1. Câu 13 và 14 cần cho Chương 2 và 7, và câu 15 cần cho Chương 3. Câu 4, 6, 8 và 10 cần cho Chương 4, câu 5 cần cho Chương 9, và câu 9 cần cho Chương 10.

## Biến ngẫu nhiên và trung bình

1. Cặp $(X, Y)$ có $X \in \{1, 2\}$ và $Y \in \{1, 2, 3\}$. Với $X = 1$, các xác suất đồng thời là 0.3, 0.1 và 0.1, còn với $X = 2$ chúng là 0.05, 0.25 và 0.2. Tìm phân phối của $X$ và phân phối của $Y$. Tìm phân phối có điều kiện của $X$ khi biết $Y = 2$. Hai biến $X$ và $Y$ có độc lập không?
2. Một chữ cái ngẫu nhiên $X$ là a, b hoặc c với các xác suất $p(a) = \frac12$, $p(b) = \frac14$ và $p(c) = \frac14$. Tìm trung bình của $\frac{1}{p(X)}$ và trung bình của $\log_2 \frac{1}{p(X)}$.
3. Biến $X$ bằng 1 hoặc 3, mỗi giá trị với xác suất $\frac12$. Tính $\mathbb{E} \ln X$ và $\ln \mathbb{E} X$. Với mỗi biến ngẫu nhiên dương có trung bình hữu hạn, số nào trong hai số này lớn hơn? Khi biến chỉ có hữu hạn giá trị, lúc nào hai số này bằng nhau?

## Nhiều phép thử

4. Một đồng xu cho ra số một với xác suất 0.1. Nó được tung 1000 lần, và $S$ là số lần cho ra số một. Tìm trung bình và phương sai của $S$. Chặn $\mathbb{P}(\lvert S - 100 \rvert \ge 30)$ bằng bất đẳng thức Chebyshev, rồi bằng bất đẳng thức Hoeffding. Làm lại như vậy với 100 thay cho 30.
5. Có $2^{20}$ biến cố, và mỗi biến cố có xác suất nhiều nhất là $2^{-30}$. Chặn xác suất để ít nhất một biến cố trong số đó xảy ra. Bạn có cần giả thiết rằng các biến cố độc lập không?
6. Cho $X_1, X_2, \ldots$ là các chữ cái độc lập có cùng phân phối trên một tập hữu hạn, và cho $f$ là một hàm thực trên tập này. Các trung bình $\frac1n \sum_{i \le n} f(X_i)$ hội tụ theo hai nghĩa nào, và hội tụ tới đâu? Các biến cố $A_1, A_2, \ldots$ có $\mathbb{P}(A_n) \le \frac{1}{n^2}$. Xác suất để vô hạn biến cố trong số đó xảy ra bằng bao nhiêu?
7. Bạn gieo một con xúc xắc cân đối và thấy số $N$. Sau đó bạn tung $N$ đồng xu cân đối. Tìm số mặt ngửa trung bình, và nêu tên quy tắc mà bạn dùng.
8. Lấy $S$ từ câu 4. Tìm giá trị gần đúng của $\mathbb{P}(S \le 115)$ bằng định lý giới hạn trung tâm. Bạn có thể dùng $\Phi(1.63) \approx 0.948$, trong đó $\Phi$ là hàm phân phối của phân phối chuẩn tắc.
9. Các biến $X$ và $Z$ độc lập và có phân phối chuẩn với trung bình 0, với các phương sai lần lượt là $P$ và $N$. Phân phối của $X + Z$ là gì? Viết mật độ của biến này. Trung bình của $(X + Z)^2$ bằng bao nhiêu?
10. Một xích có hai trạng thái. Từ trạng thái 1, xích đi tới 1 với xác suất 0.9 và tới 2 với xác suất 0.1. Từ trạng thái 2, xích đi tới 1 với xác suất 0.4 và tới 2 với xác suất 0.6. Tìm phân phối dừng của xích. Về lâu dài, tỉ lệ các bước đi từ trạng thái 1 tới trạng thái 2 là bao nhiêu?

## Hàm số, chuỗi và tập compact

11. Đặt $f(t) = t \ln t$ với $t > 0$. Chỉ ra rằng $f$ là hàm lồi. Tìm giới hạn của $f(t)$ khi $t \to 0$. Chỉ ra rằng $\ln t \le t - 1$ với mọi $t > 0$, và dấu bằng chỉ xảy ra tại $t = 1$.
12. Chỉ ra rằng $\sum_{k \ge 1} k \, 2^{-k} = 2$. Hãy viết mỗi số hạng thành tổng của $k$ số bằng nhau, rồi cộng theo một thứ tự khác. Vì sao được phép làm như vậy?
13. Cho $\Delta$ là tập mọi điểm $(p_1, p_2, p_3)$ của $\mathbb{R}^3$ có $p_i \ge 0$ và $p_1 + p_2 + p_3 = 1$. Vì sao mỗi hàm thực liên tục trên $\Delta$ đều có một giá trị lớn nhất? Điều này có còn đúng không nếu bạn đòi hỏi $p_i > 0$?
14. Đặt $g(t) = -t \ln t$ với $0 < t \le 1$, và $g(0) = 0$. Hàm $g$ có liên tục đều trên $[0, 1]$ không? Hàm này có là một ánh xạ Lipschitz không?

## Đồ thị

15. Một tập độc lập là một tập đỉnh mà không có cạnh nào nối hai đỉnh của nó. Tập rỗng cũng là một tập độc lập. Đồ thị chu trình $C_6$ có bao nhiêu tập độc lập? Đồ thị này có bao nhiêu cặp ghép hoàn hảo? Vì sao nó là đồ thị hai phía?
