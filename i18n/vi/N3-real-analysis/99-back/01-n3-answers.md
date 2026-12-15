---
title: Đáp án bài kiểm tra
source: content/N3-real-analysis/99-back/01-n3-answers.md
source_hash: "c064db74"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n3-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của N1 hay F1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Mỗi phần tử $1 - 1/n$ nhỏ hơn 1, nên 1 là một cận trên của $A$. Cho $b < 1$. Theo tính chất Archimedes có một $n$ với $1/n < 1 - b$, và khi đó $1 - 1/n > b$. Vậy $b$ không phải là một cận trên, và $\sup A = 1$. Số 1 không thuộc $A$, nên $A$ không có phần tử lớn nhất. Phần tử nhỏ nhất là $0$, ứng với $n = 1$, nên $\inf A = 0$. (N1, Mục 1.3 và 1.4.)
2. Khoảng cách tới giới hạn là $\left|\frac{2n + 1}{n + 3} - 2\right| = \frac{5}{n + 3} < \frac{5}{n}$. Cho $\varepsilon > 0$, và lấy một số nguyên $N > 5/\varepsilon$. Với $n \ge N$, khoảng cách này nhỏ hơn $5/N < \varepsilon$. (N1, Mục 2.2.)
3. Lấy $\varepsilon = 1$. Có một $N$ với $|x_n - x_N| < 1$ với mọi $n \ge N$, nên $|x_n| < |x_N| + 1$ với các $n$ này. Số lớn nhất trong các số $|x_1|, \dots, |x_{N-1}|$ và $|x_N| + 1$ là một cận cho cả dãy. Dãy $s_n$ không phải là một dãy Cauchy. Hiệu $s_{2n} - s_n = \frac{1}{n + 1} + \dots + \frac{1}{2n}$ có $n$ số hạng, mỗi số hạng ít nhất bằng $\frac{1}{2n}$, nên hiệu này ít nhất bằng $\frac{1}{2}$ với mọi $n$. (N1, Mục 3.4.)
4. Mọi dãy số thực bị chặn đều có một dãy con hội tụ. Các số hạng có chỉ số chẵn là $x_{2k} = 1 + \frac{1}{2k}$, và chúng hội tụ về 1. Các số hạng có chỉ số lẻ hội tụ về $-1$. (N1, Mục 3.3.)
5. Hàm $f(x) = x^3 + x - 1$ liên tục, với $f(0) = -1 < 0$ và $f(1) = 1 > 0$. Định lý giá trị trung gian cho một nghiệm trong $(0, 1)$. Nếu $x < y$ thì $x^3 < y^3$, nên $f(x) < f(y)$. Do đó $f$ tăng ngặt và có nhiều nhất một nghiệm. (N1, Mục 6.1.)
6. Trên $[0, 1]$ hàm này liên tục đều: $|x^2 - y^2| = |x + y| \, |x - y| \le 2|x - y|$, nên $\delta = \varepsilon/2$ thỏa mãn. Trên $\mathbb{R}$ thì không. Lấy $\varepsilon = 1$, $x = n + \frac{1}{n}$ và $y = n$. Khi đó $|x - y| = \frac{1}{n}$ nhỏ tùy ý, nhưng $x^2 - y^2 = 2 + \frac{1}{n^2} > 1$. (N1, Mục 6.4.)
7. Với $x = y$ thì không có gì phải chứng minh. Với $x \ne y$, định lý giá trị trung bình cho một $c$ nằm giữa $x$ và $y$ với $\sin x - \sin y = \cos c \, (x - y)$. Vì $|\cos c| \le 1$, bất đẳng thức được suy ra. (N1, Mục 8.3.)
8. Trên khoảng $[\frac{k-1}{n}, \frac{k}{n}]$, giá trị nhỏ nhất của $f$ là $\frac{k-1}{n}$ và giá trị lớn nhất là $\frac{k}{n}$. Tổng dưới là $L_n = \sum_{k=1}^n \frac{k - 1}{n^2} = \frac{n - 1}{2n}$, và tổng trên là $U_n = \sum_{k=1}^n \frac{k}{n^2} = \frac{n + 1}{2n}$. Hiệu $U_n - L_n = \frac{1}{n}$ dần tới 0, nên $f$ khả tích theo tiêu chuẩn Riemann. Tích phân nằm giữa $L_n$ và $U_n$ với mọi $n$, nên nó bằng $\frac{1}{2}$. (N1, Mục 10.2 và 10.3.)
9. Với $0 \le x < 1$, các lũy thừa $x^n$ dần tới 0, và tại $x = 1$ chúng đều bằng 1. Giới hạn không liên tục tại 1, nhưng mỗi $x^n$ đều liên tục. Một giới hạn đều của các hàm liên tục là liên tục, nên sự hội tụ không đều. Với chuỗi, $\left|\frac{\sin nx}{n^2}\right| \le \frac{1}{n^2}$ với mọi $x$, và $\sum \frac{1}{n^2}$ hội tụ. Tiêu chuẩn M Weierstrass cho sự hội tụ đều trên $\mathbb{R}$. (N1, Mục 14.1, 14.3 và 14.5.)
10. Với chuỗi thứ nhất, tỉ số của hai số hạng là $\frac{|x|}{2}$, nên bán kính bằng 2. Với chuỗi thứ hai, tỉ số là $(n + 1)|x|$, dần tới vô cùng với mỗi $x \ne 0$. Vậy bán kính bằng 0, và chuỗi chỉ hội tụ tại $x = 0$. (N1, Mục 15.1.)
11. Có một $\varepsilon > 0$ sao cho với mọi $\delta > 0$ có một $x$ với $|x - a| < \delta$ và $|f(x) - f(a)| \ge \varepsilon$. (F1, Mục 2.3 và 2.4.)
12. Ảnh là $f([-1, 2]) = [0, 4]$. Các nghịch ảnh là $f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$ và $f^{-1}((-\infty, 0)) = \emptyset$. Tổng quát, $f(f^{-1}(B)) = B \cap [0, \infty)$. Tập này khác $B$ khi $B$ chứa một số âm, ví dụ khi $B = (-\infty, 0)$. (F1, Mục 5.2.)
13. Với mỗi dãy, $a_n - a_n = 0 \to 0$, nên $\sim$ có tính phản xạ. Nếu $a_n - b_n \to 0$ thì $b_n - a_n = -(a_n - b_n) \to 0$, nên $\sim$ có tính đối xứng. Nếu $a_n - b_n \to 0$ và $b_n - c_n \to 0$ thì tổng $a_n - c_n$ của hai hiệu này dần tới 0, nên $\sim$ có tính bắc cầu. (F1, Mục 6.3, và N1, Mục 2.4.)
14. Viết mỗi số hữu tỉ ở dạng tối giản $p/q$ với $q \ge 1$. Ánh xạ $p/q \mapsto (p, q)$ từ $\mathbb{Q}$ vào $\mathbb{Z} \times \mathbb{N}$ là đơn ánh. Tích của hai tập đếm được là đếm được, và một tập con của một tập đếm được là đếm được. Vậy $\mathbb{Q}$ đếm được. (F1, Mục 10.3 và 10.4.)
15. Giả sử các dãy $s_1, s_2, s_3, \dots$ là tất cả các dãy nhận giá trị trong $\{0, 1\}$. Định nghĩa một dãy mới $t$ bởi $t(n) = 1 - s_n(n)$. Với mỗi $n$, dãy $t$ khác $s_n$ ở vị trí $n$, nên $t$ không có trong danh sách. Mâu thuẫn này chứng tỏ tập đó không đếm được. (F1, Mục 10.5.)
