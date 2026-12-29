---
title: "Bạn đã sẵn sàng chưa?"
source: content/D15-randomized-algorithms/00-front/02-d15-are-you-ready.md
source_hash: "06febd83"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ P1 Xác suất, P3 Lý thuyết xác suất, D12 Thuật toán, D4 Phương pháp xác suất, D1 Toán rời rạc, A1 Đại số tuyến tính và P4 Quá trình ngẫu nhiên. Bài có 16 câu hỏi. Hãy làm với bút chì, và chỉ dùng máy tính cho một số thập phân ở bước cuối. Phần lớn mọi người cần khoảng 75 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:d15-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Các Câu 1 đến 5 cần từ Chương 1 trở đi, và các Câu 6 và 7 cần cho Chương 1. Các Câu 8 và 9 cần cho Chương 8, Câu 10 cho các Chương 4 và 11, Câu 11 cho Chương 1, và Câu 12 cho các Chương 4 và 12. Các Câu 13 đến 16 chỉ cần cho các Phần III và IV, tức là từ Chương 8 trở đi.

## Xác suất

1. Cho $\sigma$ là một hoán vị ngẫu nhiên đều của $\{1, \dots, 10\}$. Hãy tìm số kỳ vọng các $i$ có $\sigma(i) = i$. Sau đó tìm số kỳ vọng các $i \le 9$ có $\sigma(i + 1) = \sigma(i) + 1$.
2. Một chương trình luôn cho câu trả lời đúng, và thời gian chạy trung bình của nó là 2 giây trên mỗi đầu vào. Hãy chặn xác suất để một lần chạy mất từ 10 giây trở lên. Bạn dừng chương trình sau 10 giây và chạy lại nó với các bit ngẫu nhiên mới. Hãy chặn xác suất để ba lần thử đầu tiên đều bị dừng.
3. Bạn tung một đồng xu cân đối 100 lần. Hãy dùng bất đẳng thức Chebyshev để chặn xác suất số lần ngửa lệch khỏi 50 từ 10 trở lên.
4. Gọi $S_n$ là số lần ngửa trong $n$ lần tung một đồng xu cân đối. Hãy dùng cận Chernoff, $\mathbb{P}(S_n \ge a) \le e^{-ta}\, \mathbb{E}[e^{t S_n}]$ với $t \ge 0$, để chứng minh $\mathbb{P}(S_n \ge 0.6\, n) \le e^{-nD}$ với $D = 0.6 \ln 1.2 + 0.4 \ln 0.8$. Hãy tính cận này với $n = 100$.
5. Một bước ngẫu nhiên trên các số nguyên bắt đầu tại 3. Ở mỗi bước nó đi sang phải hoặc sang trái 1 đơn vị, mỗi hướng với xác suất $\frac12$, một cách độc lập. Nó dừng khi tới 0 hoặc 10. Hãy tìm xác suất để nó dừng tại 10, và số bước trung bình.

## Thời gian chạy

6. Sắp xếp nhanh ngẫu nhiên hóa chọn mỗi phần tử chốt một cách ngẫu nhiên đều. Hãy tìm bằng tay số phép so sánh trung bình trên 3 khóa phân biệt. Kiểm tra câu trả lời của bạn bằng công thức $2(n + 1)H_n - 4n$.
7. Hãy giải hệ thức truy hồi $T(n) = 2T(n/\sqrt 2) + n^2$ sai khác một thừa số hằng.

## Phương pháp xác suất

8. Mỗi mệnh đề tuyển của một công thức có đúng 10 literal với 10 biến khác nhau. Mỗi mệnh đề tuyển có chung biến với nhiều nhất $d$ mệnh đề tuyển khác. Hãy tìm $d$ lớn nhất mà với nó dạng đối xứng của bổ đề địa phương chứng minh rằng công thức thỏa được.
9. Chứng minh rằng có thể tô các cạnh của đồ thị đầy đủ $K_{100}$ bằng màu đỏ và màu xanh sao cho không có 10 đỉnh nào sinh ra một đồ thị đầy đủ cùng màu.

## Đồ thị

10. Một đồ thị hai phía có các đỉnh $a, b, c, d$ ở bên trái và $1, 2, 3, 4$ ở bên phải. Các đỉnh kề là $a: \{1, 2\}$, $b: \{1\}$, $c: \{1, 2\}$ và $d: \{3, 4\}$. Có cặp ghép nào phủ phía bên trái không? Hãy trả lời bằng định lý Hall, và tìm một cặp ghép lớn nhất.
11. Một lát cắt của một đồ thị có tập đỉnh $V$ là tập các cạnh giữa $S$ và $V \setminus S$, với một tập $S$ thỏa mãn $\emptyset \ne S \ne V$. Các tập $S$ và $V \setminus S$ cho cùng một lát cắt. Hãy tìm kích thước nhỏ nhất của một lát cắt của đồ thị đầy đủ $K_4$ và của chu trình $C_6$, và số lát cắt có kích thước này của mỗi đồ thị.

## Định thức

12. Hãy tính định thức của ma trận 3 nhân 3 có các số không trên đường chéo và các số một ngoài đường chéo. Sau đó tính cùng tổng đó trên sáu hoán vị mà không có các dấu. Hãy làm như vậy với ma trận 3 nhân 3 gồm toàn số một.

## Xích Markov

Các Câu 13 đến 16 chỉ cần cho các Phần III và IV.

13. Bước đi lười trên hình sao $K_{1,3}$ đứng yên với xác suất $\frac12$, và nếu không thì đi tới một đỉnh kề được chọn đều. Hãy tìm phân phối dừng của nó.
14. Hãy tìm khoảng cách biến phân toàn phần giữa các phân phối $\mu = (\frac12, \frac12, 0)$ và $\nu = (\frac13, \frac13, \frac13)$ trên ba điểm.
15. Bước đi lười trên hình siêu lập phương $\{0, 1\}^{10}$ chọn đều một tọa độ và đặt tọa độ đó bằng một bit ngẫu nhiên cân đối. Hãy ghép cặp hai bản sao của bước đi này, và dùng phép ghép cặp để chặn thời gian trộn $t_{\mathrm{mix}}(\frac14)$.
16. Một xích có $t_{\mathrm{mix}}(\frac14) = 50$. Hãy chặn $t_{\mathrm{mix}}(0.001)$.
