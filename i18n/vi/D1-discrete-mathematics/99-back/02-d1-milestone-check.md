---
title: "Bài kiểm tra cột mốc"
source: content/D1-discrete-mathematics/99-back/02-d1-milestone-check.md
source_hash: "de769651"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách. Ở cột mốc, bạn đếm được các đối tượng hữu hạn và chứng minh được các định lý đầu tiên về đồ thị. Bạn cũng đo được chi phí của một thuật toán bằng định lý thợ, và chứng minh được rằng thuật toán Dijkstra đúng. Bài có 17 câu hỏi, một câu cho mỗi chương và hai câu cho chương cuối, trong bốn phần của cuốn sách. Hãy làm bằng bút chì, và chỉ dùng các chương trình của sách để kiểm tra đáp án. Phần lớn mọi người cần khoảng 90 phút. Đáp án nằm trong @sec:d1-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Phép đếm

1. Một mật khẩu có 6 ký tự, mỗi ký tự là một chữ cái trong 26 chữ cái hay một chữ số trong 10 chữ số. Có bao nhiêu mật khẩu chứa ít nhất một chữ số? Hãy nêu tên các quy tắc mà bạn dùng.
2. Có thể tạo bao nhiêu từ bằng cả chín chữ cái của COMMITTEE? Phương trình $x_1 + x_2 + x_3 = 15$ có bao nhiêu nghiệm nguyên với $x_1 \ge 2$, $x_2 \ge 3$ và $x_3 \ge 0$?
3. Chứng minh bằng phép đếm rằng $\sum_{k=0}^{n} k^2 \binom{n}{k} = n(n + 1) \, 2^{n-2}$ với $n \ge 2$. Sau đó đếm các đường đi trên lưới từ $(0, 0)$ đến $(5, 3)$ bằng các bước đơn vị sang phải và lên trên, và đếm các đường trong số đó không đi qua $(2, 2)$.
4. Chứng minh rằng mọi dãy gồm 17 số thực phân biệt có một dãy con tăng hay một dãy con giảm có độ dài 5. Hãy cho một dãy gồm 16 số phân biệt không có dãy con nào như vậy.
5. Tính số $D_5$ các hoán vị không điểm bất động của $[5]$. Có bao nhiêu số nguyên trong $\{1, \dots, 105\}$ không chia hết cho số nào trong các số 3, 5 và 7?

## Hệ thức truy hồi và hàm sinh

6. Giải hệ thức truy hồi $a_n = 5a_{n-1} - 6a_{n-2}$ với $a_0 = 1$ và $a_1 = 4$. Sau đó giải $b_n = 4b_{n-1} - 4b_{n-2}$ với $b_0 = 1$ và $b_1 = 4$. Kiểm tra mỗi công thức tại $n = 2$.
7. Có bao nhiêu cách cắt một đa giác lồi có 7 đỉnh thành các tam giác bằng các đường chéo không cắt nhau? Sau đó liệt kê các phân hoạch của 7 thành các phần phân biệt và các phân hoạch của 7 thành các phần lẻ, và nêu tên định lý nói rằng hai số đếm này bằng nhau.
8. Tính $S(6, 4)$ bằng hệ thức truy hồi của các số Stirling loại hai. Đếm các toàn ánh từ $[6]$ đến $[4]$ bằng bao hàm và loại trừ, và giải thích vì sao đáp án là $4! \, S(6, 4)$. Số Bell $B_5$ bằng bao nhiêu?

## Đồ thị

9. Dùng phép thử Havel-Hakimi để quyết định xem các danh sách $(6, 6, 5, 4, 3, 2, 2)$ và $(4, 3, 3, 2, 2)$ có là danh sách bậc của các đồ thị đơn không. Với mỗi danh sách là danh sách bậc, hãy vẽ một đồ thị.
10. $K_{2,3}$ có chu trình Euler, đường đi Euler, chu trình Hamilton hay đường đi Hamilton không? Chứng minh mỗi câu trả lời.
11. Tìm mã Prüfer của cây trên $[6]$ có các cạnh $12$, $13$, $34$, $35$ và $56$. Cây nào trên $[6]$ có mã $(4, 4, 4, 4)$? Có bao nhiêu cây trên tập đỉnh $[5]$?
12. Đồ thị hai phía $G$ có hai phần $\{x_1, x_2, x_3, x_4\}$ và $\{y_1, y_2, y_3, y_4\}$, và các cạnh $x_1 y_1$, $x_1 y_2$, $x_2 y_1$, $x_3 y_1$, $x_4 y_2$, $x_4 y_3$ và $x_4 y_4$. Tìm một tập vi phạm điều kiện Hall. Tìm một cặp ghép lớn nhất và một phủ đỉnh nhỏ nhất, và kiểm tra định lý Kőnig trên chúng.
13. Một đồ thị phẳng liên thông có 8 đỉnh, và mỗi mặt của nó được bao bởi một tam giác. Đồ thị có bao nhiêu cạnh và bao nhiêu mặt? Chứng minh rằng nếu $G$ là một đồ thị đơn có 11 đỉnh, thì $G$ hay đồ thị bù của nó không phẳng. Bánh xe $W_n$ là chu trình $C_n$ cùng một đỉnh nữa nối với cả $n$ đỉnh của chu trình. Tìm sắc số của $W_5$ và $W_6$.
14. Chứng minh rằng $R(3, 3) = 6$. Sau đó dùng phép tách tại một đỉnh để chứng minh rằng $R(3, 4) \le 10$.

## Xác suất và chi phí

15. Tung một đồng xu cân đối 10 lần. Tìm kỳ vọng của số các $i \in \{1, \dots, 9\}$ sao cho lần tung $i$ và lần tung $i + 1$ đều ra mặt ngửa. Sau đó gọi $X$ là số lần ra mặt ngửa trong 100 lần tung, và dùng bất đẳng thức Chebyshev để chặn $\mathbb{P}(\lvert X - 50 \rvert \ge 10)$.
16. Dùng định lý thợ để tìm tốc độ tăng của $T(n)$ với $T(n) = 4T(n/2) + n^2$, $T(n) = 3T(n/2) + n$, $T(n) = 2T(n/2) + n^2$ và $T(n) = T(n/2) + 1$. Hệ thức nào trong số này là chi phí của tìm kiếm nhị phân?
17. Đồ thị có các đỉnh $s, a, b, c, t$ và các cạnh $sa$, $sb$, $ab$, $ac$, $bc$, $at$ và $ct$, với các trọng số $w(sa) = 4$, $w(sb) = 1$, $w(ab) = 2$, $w(ac) = 1$, $w(bc) = 5$, $w(at) = 6$ và $w(ct) = 3$. Chạy thuật toán Dijkstra từ $s$. Hãy cho thứ tự mà thuật toán hoàn tất các đỉnh, các khoảng cách, và một đường đi ngắn nhất từ $s$ đến $t$. Bước nào của chứng minh tính đúng dùng điều kiện các trọng số không âm?

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 14 câu trở lên, bạn đã đạt cột mốc. Khi đó hãy đi tiếp tới các cuốn sách trong @sec:d1-where-next. Nếu bạn làm sai các câu trong một phần, hãy đọc lại các mục mà đáp án của chúng nêu tên, và làm lại các câu hỏi của phần đó sau một tuần.
