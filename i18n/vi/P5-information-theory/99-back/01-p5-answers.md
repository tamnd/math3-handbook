---
title: "Đáp án bài kiểm tra"
source: content/P5-information-theory/99-back/01-p5-answers.md
source_hash: "45873e2f"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:p5-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Cộng theo các hàng và theo các cột. Biến $X$ có phân phối $(0.5, 0.5)$, và biến $Y$ có phân phối $(0.35, 0.35, 0.3)$. Khi biết $Y = 2$, phân phối của $X$ là $\left(\frac{0.1}{0.35}, \frac{0.25}{0.35}\right) = \left(\frac27, \frac57\right)$. Hai biến không độc lập, vì $0.3 \ne 0.5 \cdot 0.35 = 0.175$. (P1, Mục 7.2, 7.3 và 8.1.)
2. Trung bình thứ nhất là $\frac12 \cdot 2 + \frac14 \cdot 4 + \frac14 \cdot 4 = 3$, tức là số chữ cái. Trung bình thứ hai là $\frac12 \cdot 1 + \frac14 \cdot 2 + \frac14 \cdot 2 = 1.5$. Bạn chỉ cần phân phối của $X$ và hàm số, không cần phân phối của biến mới. (P1, Mục 4.4.)
3. Ta có $\mathbb{E} \ln X = \frac12 \ln 3 \approx 0.549$ và $\ln \mathbb{E} X = \ln 2 \approx 0.693$. Theo bất đẳng thức Jensen, $\ln \mathbb{E} X$ không bao giờ là số nhỏ hơn, vì $\ln$ là hàm lõm. Hai số bằng nhau khi và chỉ khi $X$ chỉ nhận một giá trị duy nhất với xác suất 1, vì $\ln$ lõm ngặt. (P1, Mục 4.7.)
4. Trung bình là 100 và phương sai là $1000 \cdot 0.1 \cdot 0.9 = 90$. Bất đẳng thức Chebyshev cho $\frac{90}{900} = 0.1$, và bất đẳng thức Hoeffding cho $2 e^{-2 \cdot 900 / 1000} = 2 e^{-1.8} \approx 0.331$. Với 100 thay cho 30, bất đẳng thức Chebyshev cho $0.009$ và bất đẳng thức Hoeffding cho $2 e^{-20} \approx 4 \cdot 10^{-9}$. Vậy cận thứ hai chỉ tốt hơn với các độ lệch lớn. (P1, Mục 4.6, 5.1 và 10.3.)
5. Xác suất của một hợp nhiều nhất là tổng của các xác suất, nên xác suất cần chặn nhiều nhất là $2^{20} \cdot 2^{-30} = 2^{-10} < 0.001$. Các biến cố có thể phụ thuộc vào nhau theo bất kỳ cách nào. (P1, Mục 1.4.)
6. Các trung bình này hội tụ tới $\mathbb{E} f(X_1)$, theo xác suất nhờ luật yếu và với xác suất một nhờ luật mạnh. Tổng của các xác suất $\mathbb{P}(A_n)$ là hữu hạn, nên theo bổ đề Borel-Cantelli thứ nhất, xác suất cần tìm là 0. (P1, Mục 2.5, 10.2 và 10.4.)
7. Khi biết $N = k$, số mặt ngửa trung bình là $\frac{k}{2}$. Theo quy tắc tháp, trung bình cần tìm là $\mathbb{E} \frac{N}{2} = \frac{3.5}{2} = 1.75$. (P1, Mục 8.3.)
8. Với hiệu chỉnh liên tục, ta có $\frac{115.5 - 100}{\sqrt{90}} \approx 1.63$. Vậy xác suất vào khoảng 0.948. Giá trị đúng là 0.947. (P1, Mục 11.7.)
9. Biến $X + Z$ có phân phối chuẩn với trung bình 0 và phương sai $P + N$. Mật độ của biến này là $\frac{1}{\sqrt{2 \pi (P + N)}} e^{-x^2 / (2(P + N))}$. Trung bình của bình phương chính là phương sai $P + N$, vì trung bình của biến bằng 0. (P1, Mục 6.3 và 7.4.)
10. Một phân phối dừng $(a, 1 - a)$ có $0.1 a = 0.4 (1 - a)$, nên nó là $(0.8, 0.2)$. Theo định lý ergodic, xích ở trạng thái 1 trong 0.8 tổng thời gian, và từ đó nó đi tới trạng thái 2 với xác suất 0.1. Vậy tỉ lệ cần tìm là 0.08. (P1, Mục 12.6 và 12.8.)
11. Vì $f''(t) = \frac1t > 0$ nên $f$ là hàm lồi. Theo quy tắc L'Hôpital cho $\frac{\ln t}{1/t}$, giới hạn là 0. Hàm $t - 1 - \ln t$ có đạo hàm $1 - \frac1t$, đạo hàm này âm với $t < 1$ và dương với $t > 1$. Vậy hàm này có duy nhất một điểm cực tiểu là $t = 1$, và giá trị tại đó là 0. (N1, Mục 8.4, 8.6 và 8.7.)
12. Viết $k \, 2^{-k}$ thành $2^{-k} + \dots + 2^{-k}$ với $k$ số hạng, và đánh số các số hạng này bằng $j \le k$. Dừng chuỗi ở $k = K$ để tổng là hữu hạn và mọi thứ tự cộng đều được phép. Với một $j$ cố định, tổng theo $k$ từ $j$ đến $K$ là $2^{-(j - 1)} - 2^{-K}$. Tổng của các số này theo $j \le K$ là $2 - 2 \cdot 2^{-K} - K \, 2^{-K}$, và biểu thức này dần tới 2. (N1, Mục 2.6 và 4.1.)
13. Tập $\Delta$ đóng và bị chặn trong $\mathbb{R}^3$ nên compact, và một hàm liên tục trên một tập compact đạt giá trị lớn nhất. Với $p_i > 0$ thì điều này không còn đúng. Hàm $p_1$ có những giá trị gần 1 tùy ý, và không bao giờ bằng 1. (N3, Mục 4.5 và 5.4.)
14. Hàm $g$ liên tục trên $[0, 1]$, kể cả tại 0 theo câu 11. Đoạn này compact, nên $g$ liên tục đều. Hàm $g$ không phải là một ánh xạ Lipschitz, vì $\frac{g(t) - g(0)}{t} = -\ln t$ không có cận trên ở gần 0. (N3, Mục 5.5.)
15. Có 18 tập. Trong đó có một tập rỗng, 6 tập có một đỉnh, 9 tập có hai đỉnh và 2 tập có ba đỉnh. Có 2 cặp ghép hoàn hảo, mỗi cặp ghép gồm các cạnh lấy cách một cạnh dọc theo chu trình. Đồ thị là hai phía, vì khi đi vòng quanh chu trình, các đỉnh lần lượt mang hai màu xen kẽ nhau. (D1, Mục 9.4, 12.1 và 13.1.)
