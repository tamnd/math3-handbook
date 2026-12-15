---
title: "Đáp án của bài kiểm tra cột mốc"
source: content/S17-functions-and-graphs/99-back/02-s17-answers.md
source_hash: "ceb99c7f"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:s17-milestone-check. Đáp án của @sec:s17-are-you-ready nằm cùng trang với các câu hỏi của nó. Sau mỗi đáp án, phần trong ngoặc nêu tên các mục của cuốn sách này cần đọc lại.

1. Căn thức cần $x \ge 1$, và mẫu số cần $x \ne 3$. Vậy tập xác định gồm mọi $x \ge 1$ với $x \ne 3$. Tiếp theo, $g(x) = (x - 2)^2 - 3 \ge -3$, và mọi $y \ge -3$ đều là một giá trị, tại $x = 2 + \sqrt{y + 3}$. Tập giá trị là $[-3, \infty)$. (@sec:dom-domain và @sec:dom-range.)
2. $y = 2(x - 3)^2 - 1$. Dịch đồ thị của $\sqrt x$ sang trái 2 đơn vị, lấy đối xứng qua trục $x$, rồi dịch lên trên 1 đơn vị. (@sec:tr-left-right, @sec:tr-stretch, @sec:tr-reflect và @sec:tr-combine.)
3. (a) Chẵn. (b) Lẻ. (c) Không chẵn không lẻ, vì $(x + 1)^2$ bằng 4 tại 1 và bằng 0 tại $-1$. Phần chẵn của nó là $x^2 + 1$ và phần lẻ là $2x$. (@sec:eo-even, @sec:eo-odd và @sec:eo-split.)
4. $2x - 3 = x + 3$ cho $x = 6$, và $2x - 3 = -(x + 3)$ cho $x = 0$. Cả hai đều thỏa mãn $x + 3 \ge 0$, nên các nghiệm là 0 và 6. Với $-2 \le x \le 1$ tổng bằng $(1 - x) + (x + 2) = 3$. Ngoài đoạn đó tổng lớn hơn: $-2x - 1$ ở bên trái và $2x + 1$ ở bên phải. Giá trị nhỏ nhất là 3, đạt trên cả đoạn $[-2, 1]$. (@sec:abs-equations và @sec:abs-pieces.)
5. $f(g(x)) = (x - 1) + 1 = x$ với $x \ge 1$. $g(f(x)) = \sqrt{x^2} = |x|$ với mọi số thực $x$. Chúng không phải là hàm số ngược của nhau: $g(f(-2)) = 2$. Nhưng $g$ là hàm số ngược của $f$ thu hẹp trên $x \ge 0$. (@sec:fcomp-row, @sec:fcomp-domain và @sec:finv-restrict.)
6. $f(x) = 2 + \frac{7}{x - 3}$. Nếu $f(a) = f(b)$ thì $\frac{7}{a - 3} = \frac{7}{b - 3}$, nên $a = b$. Giải $y = \frac{2x + 1}{x - 3}$ theo $x$ cho $x(y - 2) = 3y + 1$, nên $f^{-1}(x) = \frac{3x + 1}{x - 2}$. Tập xác định của $f$ là $x \ne 3$ và tập giá trị của nó là $y \ne 2$. Với hàm số ngược thì chúng đổi chỗ cho nhau: tập xác định là $x \ne 2$ và tập giá trị là $y \ne 3$. (@sec:finv-one-to-one, @sec:finv-inverse và @sec:rfn-reciprocal.)
7. $2x^3 - 3x^2 + 4x - 5 = (x^2 + 1)(2x - 3) + 2x - 2$, nên kết quả là $2x - 3 + \frac{2x - 2}{x^2 + 1}$. Sơ đồ Horner với 2 cho dòng 1, 2, 0 và số dư 2: $x^3 - 4x + 2 = (x - 2)(x^2 + 2x) + 2$. (@sec:pdiv-long, @sec:pdiv-synthetic và @sec:pdiv-fractions.)
8. Theo định lí về nghiệm và nhân tử, $p(2) = 8 + 4k - 2 + 6 = 0$, nên $k = -3$. Khi đó $x^3 - 3x^2 - x + 6 = (x - 2)(x^2 - x - 3)$, và các nghiệm là 2 và $\frac{1 \pm \sqrt{13}}{2}$. (@sec:rft-remainder và @sec:rft-factor.)
9. Các nghiệm khả dĩ là $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$, $\pm \frac12$ và $\pm \frac32$. Giá trị tại 1 bằng 0, và $2x^3 - x^2 - 7x + 6 = (x - 1)(2x^2 + x - 6) = (x - 1)(2x - 3)(x + 2)$. Các nghiệm hữu tỉ là 1, $\frac32$ và $-2$. Với $x^3 - 3x - 1$ các nghiệm khả dĩ chỉ là $\pm 1$, và các giá trị tại đó là $-3$ và 1. (@sec:rrt-theorem và @sec:rrt-search.)
10. Hạng tử cao nhất là $-x^3$, nên đầu trái của đồ thị hướng lên và đầu phải hướng xuống. Tung độ giao điểm với trục $y$ là 2. Đồ thị tiếp xúc với trục $x$ tại $-1$, nghiệm kép, và cắt trục tại 2. Đồ thị nằm phía trên trục với $x < 2$, trừ tại $-1$, và nằm phía dưới trục với $x > 2$. (@sec:pgr-ends, @sec:pgr-multiplicity và @sec:pgr-sketch.)
11. $f(x) = \frac{(x - 2)(x + 1)}{(x - 1)(x + 1)}$, với tập xác định $x \ne \pm 1$. Trên tập xác định, $f(x) = \frac{x - 2}{x - 1} = 1 - \frac{1}{x - 1}$. Điểm bị khuyết là $\left(-1, \frac32\right)$. Các tiệm cận là $x = 1$ và $y = 1$. Các giao điểm với các trục ứng với $x = 2$ và $y = 2$. Đồ thị là một đường hypebol có tâm $(1, 1)$, với hai nhánh ở phía trên bên trái và phía dưới bên phải của tâm. (@sec:rfn-vertical, @sec:rfn-horizontal và @sec:rfn-sketch.)
12. $x^2 + 3x = (x - 1)(x + 4) + 4$, nên tiệm cận xiên là $y = x + 4$. Khoảng cách $\frac{4}{x - 1}$ dương với $x > 1$, nên đồ thị nằm phía trên đường thẳng đó. (@sec:rfn-slant.)
13. Các mốc của bảng xét dấu là $-2$ (nghiệm kép), 1 và 4. Các dấu là $+$ trên $(-\infty, -2)$ và trên $(-2, 1)$, $-$ trên $(1, 4)$, và $+$ trên $(4, \infty)$. Các nghiệm là $x = -2$ và $1 \le x \le 4$. (@sec:sgn-chart và @sec:sgn-polynomial.)
14. $\frac{x + 3}{x - 1} - 2 = \frac{5 - x}{x - 1} \ge 0$. Một bảng xét dấu với các mốc 1 và 5 cho $1 < x \le 5$. Lỗi sai: với $x < 1$, nhân tử $x - 1$ âm, và phép nhân làm đổi chiều bất đẳng thức. Ví dụ, $x = 0$ thỏa mãn $x \le 5$, nhưng $\frac{3}{-1} = -3 < 2$. (@sec:sgn-rational.)
15. Tập xác định là $x \ge -2$. Với $-2 \le x < 0$ vế trái không âm còn vế phải âm, nên mọi $x$ như vậy đều là nghiệm. Với $x \ge 0$ cả hai vế đều không âm, nên ta được phép bình phương: $x + 2 > x^2$, tức là $(x - 2)(x + 1) < 0$, cho $0 \le x < 2$. Các nghiệm là $-2 \le x < 2$. (@sec:sgn-abs-roots.)
