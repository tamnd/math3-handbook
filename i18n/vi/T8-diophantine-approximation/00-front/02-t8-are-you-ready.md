---
title: "Bạn đã sẵn sàng chưa?"
source: content/T8-diophantine-approximation/00-front/02-t8-are-you-ready.md
source_hash: "22ccd966"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ T1 Lý thuyết số sơ cấp, T2 Lý thuyết số đại số, N5 Giải tích phức, A5 Lý thuyết Galois và N6 Độ đo. Bài có 15 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:t8-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi bạn đến chương của cuốn sách này cần nó. Các câu 5, 7 và 8 cần cho Chương 1, và các câu 1 và 2 cho Chương 2. Các câu 4, 12 và 15 cần cho Chương 3. Các câu 6 và 11 cần cho Chương 5, và các câu 3 và 10 cho Chương 6. Câu 9 cần cho Chương 10, và các câu 13 và 14 cho Chương 11.

## Phân số và số nguyên tố

1. Tìm liên phân số của $\sqrt{7}$ và năm phân số hội tụ đầu tiên của nó. Chứng minh rằng $\lvert q\sqrt{7} - p \rvert \ge \lvert 3\sqrt{7} - 8 \rvert$ với mọi số nguyên $p$ và $q$ thỏa mãn $1 \le q < 14$.
2. Cho $x$ và $y$ là các số nguyên dương với $x^2 - 7y^2 = 2$ hoặc $x^2 - 7y^2 = -2$. Chứng minh rằng $x/y$ là một phân số hội tụ của $\sqrt{7}$. Phương trình nào trong hai phương trình có nghiệm?
3. Tìm nghiệm nhỏ nhất của $x^2 - 7y^2 = 1$ trong các số nguyên dương, rồi tìm nghiệm tiếp theo. Mọi nghiệm khác có được từ nghiệm nhỏ nhất như thế nào? Vì sao $\left| \sqrt{7} - \frac{x}{y} \right| < \frac{1}{2\sqrt{7}\,y^2}$ với mỗi nghiệm?
4. Cho $d_n$ là bội chung nhỏ nhất của $1, 2, \ldots, n$. Lũy thừa nào của một số nguyên tố $p$ là lũy thừa cao nhất của $p$ chia hết $d_n$? Tìm $d_{10}$. Chứng minh rằng $\binom{2n}{n}$ chia hết $d_{2n}$.

## Trường số và dàn

5. Tìm chuẩn của $p - q\sqrt[3]{2}$ từ $\mathbb{Q}(\sqrt[3]{2})$ xuống $\mathbb{Q}$. Dùng nó để chứng minh rằng $\left| \sqrt[3]{2} - \frac{p}{q} \right| \ge \frac{1}{6q^3}$ với mọi số nguyên $p$ và $q \ge 1$.
6. Tìm mọi số nguyên đại số trong $\mathbb{Q}(\sqrt{5})$ mà cả hai liên hợp đều có giá trị tuyệt đối không quá 2. Những số nào trong đó có cả hai giá trị tuyệt đối không quá 1? Định lý Kronecker nói gì về một số nguyên đại số khác không mà mọi liên hợp đều có giá trị tuyệt đối không quá 1?
7. Cho $\Lambda$ là tập mọi $(x, y) \in \mathbb{Z}^2$ với $x \equiv 3y \pmod 7$. Đối thể tích của $\Lambda$ là bao nhiêu? Dùng định lý Minkowski để chứng minh rằng $\Lambda$ có một điểm khác 0 với $\lvert x \rvert \le 2$ và $\lvert y \rvert \le 2$. Hãy tìm một điểm như vậy.
8. Cho $x_1$ và $x_2$ là các số thực và $N \ge 1$ là một số nguyên. Định lý Dirichlet nói gì về một mẫu số $q$ chung cho cả hai số? Tìm số $q \ge 1$ nhỏ nhất sao cho $q\sqrt{2}$ và $q\sqrt{3}$ đều cách số nguyên gần nhất một khoảng nhỏ hơn $\frac15$.
9. Hạng của nhóm các phần tử khả nghịch của $\mathbb{Z}[\sqrt{2}]$ là bao nhiêu? Hạng của nhóm các phần tử S-khả nghịch là bao nhiêu nếu $S$ gồm các nguyên tố của $\mathbb{Z}[\sqrt{2}]$ nằm trên 2 và trên 7? Tìm mọi nghiệm của $x + y = 1$ trong các số hữu tỉ có dạng $\pm 2^a$ với $a \in \mathbb{Z}$.
10. Viết ra $\lvert x \rvert_v$ với $x = -\frac{12}{5}$ và mọi chỗ $v$ của $\mathbb{Q}$ mà tại đó nó khác 1. Tích của chúng là bao nhiêu? Giá trị tuyệt đối chuẩn hóa của $2 + i$ khác 1 tại bao nhiêu chỗ của $\mathbb{Q}(i)$?

## Hàm và số đại số

11. Cho $f$ chỉnh hình trên một lân cận của hình tròn $\lvert z \rvert \le R$, với $\lvert f(z) \rvert \le M$ ở đó, và có một không điểm cấp ít nhất $n$ tại 0. Chứng minh rằng $\lvert f(z) \rvert \le M\left(\frac{\lvert z \rvert}{R}\right)^n$ trên hình tròn đó. Điều này cho gì với $\lvert z \rvert = 1$, $R = 10$ và $n = 20$?
12. Chương 3 chứng minh rằng $e$ siêu việt. Dùng điều này để chứng minh rằng $\sqrt{e}$ và $e + \sqrt{2}$ cũng siêu việt. Tổng của hai số siêu việt có luôn siêu việt không? Định lý Liouville nói gì về một số thực đại số bậc $n \ge 2$?

## Độ đo và số chiều

13. Với một số nguyên $q \ge 1$, cho $E_q$ là tập mọi $\xi \in [0, 1)$ thỏa mãn $\left| \xi - \frac{p}{q} \right| < \frac{1}{q^{2.1}}$ với một số nguyên $p$ nào đó. Chứng minh rằng độ đo của $E_q$ không quá $\frac{2}{q^{1.1}}$. Hầu mọi số $\xi$ nằm trong bao nhiêu tập $E_q$?
14. Một tập số thực đo được $A$ chiếm nhiều nhất một nửa của mỗi khoảng: độ đo của $A \cap I$ không quá một nửa độ dài của $I$. Độ đo của $A$ là bao nhiêu? Hãy nêu tên định lý mà bạn dùng.
15. Độ đo Lebesgue và số chiều Hausdorff của tập Cantor bỏ một phần ba ở giữa là bao nhiêu? Số chiều Hausdorff của $\mathbb{Q}$ là bao nhiêu? Một tập $E$ mang một độ đo $\mu$ với $\mu(E) = 1$ và $\mu(B) \le 5r^{1/2}$ với mỗi hình cầu $B$ có bán kính $r \le 1$. Từ đó suy ra điều gì về số chiều của $E$?
