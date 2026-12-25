---
title: Tóm tắt
source: content/P4-stochastic-processes/08-branching-processes/summary.md
source_hash: "96162740"
translator: agent
reviewed_by: ""
---

- Nếu $p_1 < 1$ thì một dòng hoặc tuyệt chủng hoặc tiến ra vô cùng. Nó chắc chắn tuyệt chủng đúng khi $m \le 1$ (@thm:brp-criticality).
- Phép lặp $s \mapsto f(s)$ xuất phát từ $0$ tìm ra xác suất tuyệt chủng $q$. Một bước nhỏ không có nghĩa là sai số nhỏ, nhưng hệ số góc của $f$ tại $q$ cho một cận (@alg:brp-extinction, @eq:brp-stop).
- Một dòng tới hạn với $0 < \sigma^2 < \infty$ còn sống tại thời điểm $n$ với xác suất khoảng $\frac{2}{\sigma^2 n}$. Khi đó kích thước của nó vào khoảng $n$ nhân với một biến mũ có trung bình $\frac{\sigma^2}{2}$ (@thm:brp-kolmogorov-critical, @prop:brp-yaglom).
- Với $1 < m < \infty$, tỉ số $Z_n/m^n$ hội tụ tới một giới hạn $W$. Nếu $\mathbb{E}[\xi \log^+ \xi] < \infty$ thì $W > 0$ trên biến cố sống sót, còn ngược lại thì $W = 0$ (@thm:brp-kesten-stigum). Chứng minh dùng một cây có xương sống, mà các thành viên của nó có con theo phân phối thiên lệch theo kích thước (@lem:brp-spine).
- Tổng số con cháu $N$ là thời điểm đầu tiên mà bước ngẫu nhiên $S_j - j$ ở tại $-1$, và $\mathbb{P}(N = n) = \frac1n \mathbb{P}(S_n = n - 1)$ (@prop:brp-dwass). Với số con có phân phối Poisson, đây là phân phối Borel (@cor:brp-borel).
- Với nhiều loại, giả sử ma trận trung bình là nguyên thủy và quá trình không suy biến. Khi đó trị riêng lớn nhất $\rho$ đóng vai trò của $m$ (@prop:brp-multitype).
- Giai đoạn đầu của một dịch bệnh Reed-Frost gần với một quá trình phân nhánh có trung bình $R_0$, với sai số nhiều nhất $(R_0 + R_0^2) k^2/n$ cho $k$ ca đầu tiên (@thm:brp-epidemic). Vậy một đợt bùng phát lớn cần $R_0 > 1$, và ngay cả khi đó nó vẫn thất bại với xác suất khoảng $q$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\xi$, $p_k$ | số con của một cá thể, và phân phối của nó | @sec:brp-criticality |
| $Z_n$ | kích thước của thế hệ $n$ | @sec:brp-opening |
| $f$, $f_n$ | hàm sinh của $\xi$, và phép lặp thứ $n$ của nó | @sec:brp-criticality |
| $m$ | số con trung bình | @sec:brp-criticality |
| $q$ | xác suất tuyệt chủng | @sec:brp-criticality |
| $W_n$, $W$ | tỉ số $Z_n/m^n$ và giới hạn của nó | @sec:brp-martingale |
| $\hat p_k$ | phân phối thiên lệch theo kích thước | @sec:brp-martingale |
| $\mathbb{Q}$ | phân phối của cây có xương sống | @sec:brp-martingale |
| $S_j$ | số con của $j$ cá thể đầu tiên | @sec:brp-progeny |
| $L_j$ | độ dài của danh sách sau $j$ bước | @sec:brp-progeny |
| $N$ | tổng số con cháu | @sec:brp-progeny |
| $M$, $\rho$, $u$ | ma trận trung bình, trị riêng lớn nhất của nó và một vectơ riêng | @sec:brp-multitype |
| $T$ | quy mô cuối cùng của một dịch bệnh | @sec:brp-epidemics |
| $R_0$ | số sinh sản cơ bản | @sec:brp-epidemics |
