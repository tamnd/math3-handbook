---
title: "Đáp án của bài kiểm tra cột mốc"
source: content/S20-sequences-and-series/99-back/02-s20-answers.md
source_hash: "9c5f17fa"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:s20-milestone-check. Đáp án của @sec:s20-are-you-ready nằm cùng trang với các câu hỏi của nó. Sau mỗi đáp án, phần trong ngoặc nêu tên chương và mục của cuốn sách này cần đọc lại.

1. Các hiệu là 4, 6, 8, 10, và các hiệu bậc hai đều bằng 2. Số hạng thứ $n$ là $n(n + 1)$, và số hạng thứ 20 là $20 \cdot 21 = 420$. (Chương 1, @sec:npt-differences.)
2. Công sai là $\frac{39 - 11}{10 - 3} = 4$, và $a_1 = 11 - 2 \cdot 4 = 3$, nên $a_n = 3 + 4(n - 1) = 4n - 1$. Khi đó $4n - 1 = 2026$ cho $n = 506.75$, không phải là một số tự nhiên, nên 2026 không phải là một số hạng. Các số hạng từ 100 đến 1000 là từ $a_{26} = 103$ đến $a_{250} = 999$, và có $250 - 26 + 1 = 225$ số hạng như vậy. (Chương 2, @sec:ari-nth-term.)
3. $\frac{200 \cdot 201}{2} = 20\,100$. Tổng thứ hai có các số hạng $4k + 3$ với $k = 1$ đến $99$, nên nó có 99 số hạng, và giá trị của nó là $\frac{99 \cdot (7 + 399)}{2} = 20\,097$. (Chương 3, @sec:gau-arith-series.)
4. Tổng của $n$ số hạng đầu tiên là $\frac{n(n + 1)}{2}$. Với $n = 44$, tổng là 990, và với $n = 45$, tổng là 1035. Vậy bạn cần 45 số hạng. (Chương 3, @sec:gau-backwards.)
5. Công bội là $-2$, nên $a_n = 3 \cdot (-2)^{n - 1}$ và $a_{10} = 3 \cdot (-2)^9 = -1536$. Với $4, b, 25$, ta cần $b^2 = 4 \cdot 25 = 100$, nên $b = 10$. (Chương 4, @sec:gsq-nth-term và @sec:gsq-middle.)
6. $\frac{3^{11} - 1}{3 - 1} = \frac{177\,147 - 1}{2} = 88\,573$. (Chương 5, @sec:gsm-formula.)
7. $\displaystyle\sum_{k=1}^{20} (3k - 1) = 3 \cdot \frac{20 \cdot 21}{2} - 20 = 610$. Tiếp theo, $\frac{1}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}$, nên tổng thu gọn thành $1 - \frac{1}{100} = \frac{99}{100}$. (Chương 6, @sec:sig-rules và @sec:sig-telescoping.)
8. Các số hạng là 1, 3, 7, 15, 31, 63, và dự đoán là $a_n = 2^n - 1$. Các số Fibonacci là 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144. (Chương 7, @sec:rcs-rules và @sec:rcs-rabbits.)
9. Bước cơ sở: $a_1 = 1 = 2^1 - 1$. Bước quy nạp: giả sử $a_n = 2^n - 1$ với một $n \ge 1$. Khi đó $a_{n+1} = 2(2^n - 1) + 1 = 2^{n+1} - 1$. (Chương 8, @sec:dmn-principle.)
10. Với $n = 1$, cả hai vế đều bằng 2. Nếu công thức đúng với $n$, thì cộng thêm $(n + 1)(n + 2)$ cho $\frac{n(n + 1)(n + 2)}{3} + (n + 1)(n + 2) = \frac{(n + 1)(n + 2)(n + 3)}{3}$. Với mệnh đề thứ hai, $5 - 1 = 4$, và $5^{n+1} - 1 = 5(5^n - 1) + 4$, số này chia hết cho 4 khi $5^n - 1$ chia hết cho 4. (Chương 8, @sec:dmn-sums và @sec:dmn-divisibility.)
11. $\frac{20 \cdot 21 \cdot 41}{6} = 2870$ và $\left(\frac{10 \cdot 11}{2}\right)^2 = 55^2 = 3025$. (Chương 9, @sec:sqc-squares-proof và @sec:sqc-cubes.)
12. Nhóm các số hạng: $\frac13 + \frac14 > \frac12$, rồi $\frac15 + \dots + \frac18 > \frac12$, và cứ thế. Mỗi nhóm cộng thêm nhiều hơn $\frac12$, nên các tổng riêng vượt qua mọi số. Các tổng riêng của $1 - 1 + 1 - 1 + \dots$ là $1, 0, 1, 0, \dots$, và chúng không ổn định tại một số, nên chuỗi không có tổng. (Chương 10, @sec:inf-without-bound và @sec:inf-no-sum.)
13. $200 \cdot \frac{1.005^{60} - 1}{0.005} \approx 13\,954.01$. (Chương 5, @sec:gsm-savings.)
14. Khoản trả $P$ thỏa mãn $10\,000 = P \cdot \frac{1 - 1.01^{-12}}{0.01}$, nên $P \approx 888.49$. Tổng tiền lãi là $12 \cdot 888.49 - 10\,000 = 661.88$. (Chương 5, @sec:gsm-loans.)
15. $\frac{8}{1 - \frac12} = 16$, và $0.\overline{45} = \frac{45}{99} = \frac{5}{11}$. Quả bóng rơi 2 m, rồi đi lên và đi xuống $2 \cdot \left(1.5 + 1.5 \cdot \frac34 + \dots\right) = 2 \cdot \frac{1.5}{1 - \frac34} = 12$ m, nên tổng cộng nó đi được 14 m. (Chương 11, @sec:igs-formula, @sec:igs-decimals và @sec:igs-bounce.)
