---
title: "Đáp án bài kiểm tra"
source: content/C6-signal-processing/99-back/01-c6-answers.md
source_hash: "abb26ddf"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là các đáp án cho @sec:c6-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó, và nhãn của kết quả chính của nó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Với $\xi \ne 0$ ta được $\hat f(\xi) = \int_{-1/2}^{1/2} e^{-2\pi i x \xi}\, dx = \dfrac{e^{\pi i \xi} - e^{-\pi i \xi}}{2\pi i \xi} = \dfrac{\sin \pi\xi}{\pi\xi}$, và $\hat f(0) = 1$. Đó là $\operatorname{sinc}(\xi)$. (N8, Mục 5.1, @ex:ftr-four.)
2. Có. Định lý lấy mẫu nói điều đó, với $W = 2$, vì $[-1, 1] = [-\frac W2, \frac W2]$ và các điểm là $n/W$. Nó cũng cho $f(x) = \sum_n f(\frac n2) \operatorname{sinc}(2x - n)$. (N8, Mục 7.6, @thm:psum-sampling.)
3. Chỉ số hạng $n = 0$ khác $0$, và nó bằng $1$ với mọi $k$. Vậy $(A_0, A_1, A_2, A_3) = (1, 1, 1, 1)$. Một xung chứa mọi tần số với phần bằng nhau. (N8, Mục 9.6, @thm:fagr-fft.)
4. Phép biến đổi giữ nguyên tích vô hướng trong $L^2(\mathbb{R})$. Vậy tích phân bằng $\int \overline{f(x)}\, g(x)\, dx$, tức độ dài của $[0, \frac12]$, bằng $\frac12$. (N8, Mục 6.3, @thm:plch-plancherel.)
5. Các giá trị kỳ dị là $4$, $1$ và $\frac12$. Số điều kiện là giá trị lớn nhất chia cho giá trị nhỏ nhất, $4 / \frac12 = 8$. (A1, Mục 13.4, @def:condition-number, và C3, Mục 1.4, @thm:cond-perturbation.)
6. Hệ phương trình chuẩn là $3a + 3b = 7$ và $3a + 5b = 10$. Vậy $b = \frac32$ và $a = \frac56$, và đường thẳng là $y = \frac56 + \frac32 t$. Các phần dư là $\frac16$, $-\frac13$ và $\frac16$, và tổng của chúng bằng $0$. (A1, Mục 11.2, @def:normal-equations, và C3, Mục 4.6, @alg:qrl-lsq.)
7. Sau nhiều nhất $3$ bước, mỗi giá trị riêng khác nhau một bước. Trong số học dấu phẩy động, phương pháp có thể cần thêm vài bước. (C1, Mục 8.6, @cor:itm-cg-distinct, và C3, Mục 12.3.)
8. Phương sai của tổng là $100 \cdot 4 = 400$. Trung bình là tổng chia cho $100$, nên phương sai của nó là $400/100^2 = 0.04$, và độ lệch chuẩn của nó là $0.2$. (P1, Mục 7.5, @thm:variance-of-sum.)
9. Độ lệch chuẩn là $3$, và $(X - 10)/3$ có phân phối chuẩn tắc. Vậy $\mathbb{P}(X > 16) = 1 - \Phi(2) = 0.0228$. (P1, Mục 6.3, @thm:normal-affine.)
10. Xác suất đó không quá $20 \cdot 0.002 = 0.04$, theo cận hợp. Các biến cố không cần độc lập. (P1, Mục 1.4, @thm:union-bound.)
11. Các dưới gradient của $|x|$ tại $0$ là các số trong $[-1, 1]$. Các dưới gradient của $|x| + \frac x2$ tại $0$ là các số trong $[-\frac12, \frac32]$. Khoảng này chứa $0$, nên $x = 0$ là một điểm cực tiểu. (C4, Mục 2.5, @def:cvxf-subgradient, @prop:cvxf-optimality-subgradient.)
12. Với một biến bù $s \ge 0$, ràng buộc trở thành $x_1 + x_2 - s = 3$. Vậy bài toán đối ngẫu là: làm cho $3u$ lớn nhất với các ràng buộc $u \le 1$, $u \le 2$ và $-u \le 0$. Giá trị tối ưu của nó là $3$ tại $u = 1$. Bài toán ban đầu có giá trị $3$ tại $(3, 0)$, nên hai giá trị bằng nhau. (C4, Mục 5.6, @def:lpsx-dual, @thm:lpsx-duality.)
13. Đây là phép lấy ngưỡng mềm tại $1$. Vậy đáp án là $3 - 1 = 2$, và khi thay $3$ bằng $0.5$ thì đáp án là $0$, vì $0.5 \le 1$. (C4, Mục 10.2, @def:prox-soft-thresholding, @prop:prox-soft-thresholding.)
14. Vì $\dfrac{1}{z^2 - 1} = \dfrac{1}{(z - 1)(z + 1)}$, thặng dư tại $1$ là $\frac{1}{1 + 1} = \frac12$. Cực điểm tại $-1$ nằm ngoài đường tròn. Vậy tích phân bằng $2\pi i \cdot \frac12 = \pi i$. (N5, các Mục 6.1 và 6.2, @prop:res-simple-pole, @thm:res-residue-theorem.)
15. Hàng thứ hai cho $x_2 = -x_3$, và hàng thứ nhất cho $x_1 = -2x_2 = 2x_3$. Vậy không gian null là đường thẳng sinh bởi $(2, -1, 1)$. (A1, Mục 4.5, @def:null-space.)
