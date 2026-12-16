---
title: Đáp án bài kiểm tra
source: content/C1-numerical-analysis/99-back/01-c1-answers.md
source_hash: "a7868e2e"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:c1-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Đa thức Taylor là $T_3(x) = 1 + x + x^2/2 + x^3/6$, và phần dư là $e^{\xi} x^4/24$ với một $\xi$ nằm giữa $0$ và $x$. Với $0 \le x \le 1/2$, $e^{\xi} \le e^{1/2} < 1.65$ và $x^4 \le 1/16$, nên sai số không quá $1.65/384 < 0.0043$. (N1, Mục 9.1 và 9.2.)
2. Nếu $a = b$ thì không có gì để chứng minh. Ngược lại, định lý giá trị trung bình cho một $\xi$ nằm giữa $a$ và $b$ với $\sin a - \sin b = \cos \xi \, (a - b)$, và $\lvert \cos \xi \rvert \le 1$. (N1, Mục 8.3.)
3. Trên $[0, 1]$, hàm côsin giảm từ $1$ xuống $\cos 1 \approx 0.540$, nên $g$ ánh xạ $[0, 1]$ vào $[0.540, 1]$, khoảng này nằm trong $[0, 1]$. Ngoài ra $\lvert g'(x) \rvert = \sin x \le \sin 1 \approx 0.841$. Theo định lý ánh xạ co, $g$ có đúng một điểm bất động $r$ trong $[0, 1]$, và $x_n \to r$ với mọi điểm xuất phát trong $[0, 1]$, với $\lvert x_n - r \rvert \le (\sin 1)^n \lvert x_0 - r \rvert$. Điểm bất động là $r \approx 0.739085$. (N1, Mục 13.3.)
4. Bước Newton là $x_{n+1} = x_n - (x_n^2 - 2)/(2x_n)$. Vậy $x_1 = 1 + 1/2 = 3/2$ và $x_2 = 3/2 - (1/4)/3 = 17/12 \approx 1.416667$. Sai số của $x_2$ khoảng $0.00245$, và thêm một bước nữa cho $577/408$, với sai số khoảng $2 \cdot 10^{-6}$. (N1, Mục 13.4.)
5. Với $h = 1/2$, công thức cho $h(f(0)/2 + f(1/2) + f(1)/2) = \frac12(0 + \frac14 + \frac12) = 3/8$. Tích phân bằng $1/3$, nên sai số là $3/8 - 1/3 = 1/24$. Ở đây $f'' = 2$, và cận là $1 \cdot \frac14 \cdot 2/12 = 1/24$. Cận đạt được, vì $f''$ là hằng số. (N1, Mục 13.5.)
6. Hàm $x - x^2$ bằng $0$ ở hai đầu và có giá trị lớn nhất $1/4$ tại $x = 1/2$, nên giá trị lớn nhất là $1/4$. Trên $[0, 1/2]$, $\sup \lvert x^n \rvert = 2^{-n} \to 0$, nên sự hội tụ là đều. Trên $[0, 1)$, $\sup x^n = 1$ với mọi $n$, nên sự hội tụ không đều. (N1, Mục 14.2.)
7. $y_1(t) = 1 + \int_0^t 1 \, ds = 1 + t$, và $y_2(t) = 1 + \int_0^t (1 + s) \, ds = 1 + t + t^2/2$. Theo định lý giá trị trung bình, $\lvert \sin y - \sin z \rvert \le \lvert y - z \rvert$, như trong câu 2. (N1, Mục 17.6.)
8. $y_1 = 1 + 0.25 \cdot (-2) = 0.5$ và $y_2 = 0.5 + 0.25 \cdot (-1) = 0.25$. Giá trị đúng là $e^{-1} \approx 0.3679$, nên sai số khoảng $0.118$. (N1, Mục 17.7.)
9. Tổng theo cột của các giá trị tuyệt đối là $4$ và $6$, nên $\lVert A \rVert_1 = 6$. Tổng theo hàng là $3$ và $7$, nên $\lVert A \rVert_\infty = 7$. (A2, Mục 13.1; N2, Mục 1.4.)
10. Ma trận Jacobi có các hàng $(2x, 2y)$ và $(y, x)$. Tại $(2, 1)$, các hàng của nó là $(4, 2)$ và $(1, 2)$, và định thức của nó là $8 - 2 = 6$. (N2, Mục 4.4.)
11. Lấy hàng 2 trừ đi 2 lần hàng 1 và lấy hàng 3 trừ đi 4 lần hàng 1. Ta được các hàng $(2, 1, 1)$, $(0, 1, 1)$ và $(0, 3, 5)$. Sau đó lấy hàng 3 trừ đi 3 lần hàng 2, ta được $(0, 0, 2)$. Vậy $L$ có các hàng $(1, 0, 0)$, $(2, 1, 0)$ và $(4, 3, 1)$, và $U$ có các hàng $(2, 1, 1)$, $(0, 1, 1)$ và $(0, 0, 2)$. (A1, Mục 3.7.)
12. $l_{11} = \sqrt{4} = 2$, $l_{21} = 2/2 = 1$ và $l_{22} = \sqrt{5 - 1} = 2$. Vậy $L$ có các hàng $(2, 0)$ và $(1, 2)$. (A1, Mục 12.5.)
13. Với một ma trận đối xứng xác định dương, các giá trị kỳ dị chính là các trị riêng. Các trị riêng của $B$ là $3$ và $1$, nên $\kappa_2(B) = 3$. Các trị riêng của $C$ là $1.999$ và $0.001$, nên $\kappa_2(C) = 1999$. Một thay đổi tương đối $\varepsilon$ trong $\mathbf{b}$ làm nghiệm thay đổi tương đối không quá $\kappa_2 \varepsilon$, và cận này có thể đạt được. Vậy $C$ có thể biến một thay đổi nhỏ thành một thay đổi lớn hơn khoảng 2000 lần, còn $B$ thì không. (A1, Mục 13.4.)
14. Các đĩa có tâm $4$ và bán kính $1$, $2$ và $1$. Ma trận đối xứng, nên các trị riêng của nó là số thực, và chúng nằm trong $[4 - 2, 4 + 2] = [2, 6]$. Không có trị riêng nào bằng $0$, nên ma trận khả nghịch, và mọi trị riêng đều dương, nên ma trận đối xứng này xác định dương. Ma trận thứ hai có các trị riêng $1/2$ và $-1/2$, nên bán kính phổ của nó là $1/2$, và các lũy thừa của nó tiến về ma trận không. (A2, Mục 13.2 và 13.4.)
15. Với $\omega = e^{-2\pi i/4} = -i$, $X_k = \frac12 \sum_{j=0}^{3} (-i)^{jk} x_j$. Ta được $X_0 = 2$, $X_1 = \frac12(1 - 2i - 1) = -i$, $X_2 = \frac12(1 - 2 + 1) = 0$ và $X_3 = \frac12(1 + 2i - 1) = i$. Khi đó $\lVert X \rVert^2 = 4 + 1 + 0 + 1 = 6 = 1 + 4 + 1 + 0 = \lVert x \rVert^2$. (A2, Mục 8.7.)
