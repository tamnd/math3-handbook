---
title: Bạn đã sẵn sàng chưa?
source: content/D4-probabilistic-method/00-front/02-d4-are-you-ready.md
source_hash: "ca3cad07"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ D1 Toán rời rạc, D3 Lý thuyết đồ thị, P1 Xác suất và P3 Lý thuyết xác suất. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy vi tính; một máy tính bỏ túi để tính $e^x$ và $\ln x$ sẽ giúp ích ở các câu 4, 6 và 14. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:d4-answers, và mỗi đáp án nêu tên mục của D1, D3, P1 hay P3 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Các câu 1, 2, 7, 10, 11 và 13 cần từ Chương 1 trở đi. Các câu 8, 9 và 12 cần cho Chương 2 và 6, còn các câu 3, 14 và 15 cần cho Chương 3, 4, 9 và 11. Câu 4 cần từ Chương 4 trở đi, còn các câu 5 và 6 cần cho Chương 7 đến 11.

## Trung bình và phương sai

1. Mỗi cặp trong 45 cặp giữa 10 người là một cặp bạn với xác suất 1/2, độc lập với các cặp khác. Tìm trung bình của số bộ ba người mà cả ba đều là bạn của nhau. Hãy viết số đếm đó thành một tổng các biến chỉ tiêu.
2. Cho $X$ là một biến nhị thức với $n = 48$ và $p = 1/4$. Tìm trung bình và phương sai của nó. Chặn $\mathbb{P}(X \ge 24)$ bằng bất đẳng thức Markov và bằng bất đẳng thức Chebyshev. Chặn nào tốt hơn?
3. Cho $B_1$ và $B_2$ là các bit cân đối độc lập, và cho $B_3 = B_1 + B_2 \bmod 2$. Chứng minh rằng $B_1$, $B_2$, $B_3$ độc lập từng đôi nhưng không độc lập. Tìm phương sai của $B_1 + B_2 + B_3$ theo hai cách: từ phân phối của tổng, và như một tổng các phương sai.

## Đuôi và martingale

4. Tung 100 đồng xu cân đối, và cho $S$ là số mặt ngửa. Chặn $\mathbb{P}(S \ge 60)$ bằng chặn Chernoff $e^{-n D(a \| p)}$, trong đó $D(a \| p) = a \ln(a/p) + (1 - a) \ln((1 - a)/(1 - p))$. So sánh nó với chặn của bất đẳng thức Chebyshev.
5. Tung ba đồng xu cân đối. Cho $X$ là số mặt ngửa, và cho $X_1$ bằng 1 nếu đồng xu thứ nhất ra mặt ngửa và bằng 0 nếu không. Tìm $\mathbb{E}(X \mid X_1)$ và $\mathbb{E}(X^2 \mid X_1)$ dưới dạng hàm của $X_1$.
6. Một martingale có $M_0 = 0$ và $|M_k - M_{k-1}| \le 1$ với $k = 1, \dots, 100$. Dùng bất đẳng thức Azuma và Hoeffding để chặn $\mathbb{P}(M_{100} \ge 30)$ và $\mathbb{P}(|M_{100}| \ge 30)$.

## Đồ thị và giải đấu

7. Chứng minh rằng mọi cách tô các cạnh của $K_6$ bằng màu đỏ và màu xanh đều có một tam giác với cả ba cạnh cùng một màu. Hãy đưa ra một cách tô các cạnh của $K_5$ không có tam giác như vậy. Điều này nói gì về số Ramsey $R(3, 3)$?
8. Tìm số clique $\omega$, số độc lập $\alpha$ và sắc số $\chi$ của chu trình $C_5$. Kiểm tra rằng $\chi \ge n/\alpha$.
9. Số cạnh lớn nhất của một đồ thị trên 9 đỉnh không chứa $K_4$ là bao nhiêu? Đồ thị nào có số cạnh đó, và chặn Turán $(1 - 1/r) n^2/2$ cho gì ở đây?
10. $(0, 2, 2, 3, 3)$ có phải là dãy điểm của một giải đấu trên 5 đấu thủ không? Còn $(0, 1, 1, 4, 4)$ thì sao? Hãy đưa ra một giải đấu cho mỗi dãy có tính chất đó.
11. Một vua của một giải đấu là một đấu thủ tới được mọi đấu thủ khác theo một đường đi có hướng độ dài nhiều nhất 2. Chứng minh rằng một đấu thủ có điểm lớn nhất là một vua.
12. Đồ thị Petersen có các đỉnh là các tập con 2 phần tử của $\{1, 2, 3, 4, 5\}$, và hai tập con kề nhau khi chúng rời nhau. Chứng minh rằng nó không có chu trình độ dài 3 hay 4, và tìm một chu trình độ dài 5. Chu vi vòng của nó là bao nhiêu?
13. Chứng minh rằng chu trình $C_4 = K_{2,2}$ tô màu được từ các danh sách 2 màu bất kỳ tại các đỉnh của nó, nên số chọn của nó là 2. Rồi hãy đưa ra các danh sách 2 màu trên $K_{3,3}$ mà từ đó không tô màu được nó.

## Giới hạn

14. Cho $X$ là một biến nhị thức với $n = 1000$ và $p = 0.002$. Phân phối Poisson nào xấp xỉ nó? So sánh $\mathbb{P}(X = 0)$ với xấp xỉ Poisson của nó.
15. Các biến cố $A_1, A_2, \dots$ có $\mathbb{P}(A_n) = 1/n^2$. Chứng minh rằng với xác suất 1 chỉ có hữu hạn biến cố trong số đó xảy ra. Bạn có cần các biến cố độc lập không? Bạn có thể nói gì khi $\mathbb{P}(A_n) = 1/n$?
