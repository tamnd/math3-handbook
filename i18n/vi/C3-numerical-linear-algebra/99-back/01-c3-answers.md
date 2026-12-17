---
title: Đáp án bài kiểm tra
source: content/C3-numerical-linear-algebra/99-back/01-c3-answers.md
source_hash: "c148cded"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:c3-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $\lVert x \rVert_1 = 3 + 4 = 7$, $\lVert x \rVert_2 = \sqrt{9 + 16} = 5$ và $\lVert x \rVert_\infty = 4$. Quả cầu đơn vị của chuẩn 1 là hình vuông có các đỉnh $(\pm 1, 0)$ và $(0, \pm 1)$. Quả cầu đơn vị của chuẩn 2 là đĩa, và quả cầu đơn vị của chuẩn max là hình vuông có các đỉnh $(\pm 1, \pm 1)$. Mỗi quả cầu nằm bên trong quả cầu kế tiếp, nên một vectơ có chuẩn 1 theo một chuẩn có chuẩn không quá 1 theo chuẩn kế tiếp. Quả cầu của chuẩn 1 nằm trong đĩa, nên $\lVert x \rVert_2 \le \lVert x \rVert_1$. Đĩa nằm trong hình vuông lớn, nên $\lVert x \rVert_\infty \le \lVert x \rVert_2$. (N2, Mục 1.2 và 1.3.)
2. Tổng các giá trị tuyệt đối của các cột là $6$ và $4$, nên $\lVert A \rVert_1 = 6$. Tổng của các hàng là $3$ và $7$, nên $\lVert A \rVert_\infty = 7$. (N2, Mục 1.4; A2, Mục 13.1.)
3. Trừ 2 lần hàng 1 khỏi hàng 2 và 1 lần hàng 1 khỏi hàng 3. Điều này cho các hàng $(1, 2, 1)$, $(0, 1, 1)$ và $(0, 2, 5)$. Sau đó trừ 2 lần hàng 2 khỏi hàng 3, được $(0, 0, 3)$. Vậy $L$ có các hàng $(1, 0, 0)$, $(2, 1, 0)$ và $(1, 2, 1)$, và $U$ có các hàng $(1, 2, 1)$, $(0, 1, 1)$ và $(0, 0, 3)$. Định thức là tích các phần tử trên đường chéo của $U$, bằng $3$. (A1, Mục 3.7; C1, Mục 7.1.)
4. Với $n = 1000$, số phép toán khoảng $2 \cdot 10^9/3 \approx 6.7 \cdot 10^8$. Tăng gấp đôi $n$ làm $n^3$ tăng $8$ lần, nên thời gian dài hơn khoảng 8 lần. (A1, Mục 2.7.)
5. $v = (3, 4) - (5, 0) = (-2, 4)$, $v^{\mathsf{T}} v = 20$ và $vv^{\mathsf{T}}$ có các hàng $(4, -8)$ và $(-8, 16)$. Vậy $H = I - vv^{\mathsf{T}}/10$ có các hàng $(0.6, 0.8)$ và $(0.8, -0.6)$. Khi đó $Hx = (1.8 + 3.2,\ 2.4 - 2.4) = (5, 0)$. $H$ là đối xứng, và $H^{\mathsf{T}} H = H^2$ có các phần tử đường chéo $0.36 + 0.64 = 1$ và các phần tử khác $0.48 - 0.48 = 0$, nên $H$ là trực giao. (A1, Mục 10.7.)
6. $A^{\mathsf{T}} A$ có các hàng $(3, 3)$ và $(3, 5)$, và $A^{\mathsf{T}} b = (5, 6)$. Các phương trình chuẩn $3x_1 + 3x_2 = 5$ và $3x_1 + 5x_2 = 6$ cho $x_2 = 1/2$ và $x_1 = 7/6$. Các giá trị của đường thẳng tại $0$, $1$ và $2$ là $7/6$, $5/3$ và $13/6$, nên phần dư là $(-1/6, 1/3, -1/6)$. Tích vô hướng của nó với cột thứ nhất $(1, 1, 1)$ là $0$, và với cột thứ hai $(0, 1, 2)$ là $1/3 - 1/3 = 0$. (A1, Mục 11.2 và 11.3.)
7. $l_{11} = \sqrt{9} = 3$, $l_{21} = 3/3 = 1$ và $l_{22} = \sqrt{5 - 1} = 2$. Vậy $L$ có các hàng $(3, 0)$ và $(1, 2)$. (A1, Mục 12.5.)
8. $A^{\mathsf{T}} A$ có các hàng $(5, 3)$ và $(3, 5)$, với các trị riêng $8$ và $2$. Các giá trị kỳ dị là căn bậc hai của chúng, $2\sqrt{2}$ và $\sqrt{2}$, và $\kappa_2(A) = \sigma_1/\sigma_2 = 2$. (A1, Mục 13.2 và 13.4.)
9. Các trị riêng là $3$ và $1$, với các vectơ riêng đơn vị $(1, 1)/\sqrt{2}$ và $(1, -1)/\sqrt{2}$. Vậy $Q$ có các vectơ này làm các cột và $\Lambda = \operatorname{diag}(3, 1)$. Thương Rayleigh của $(1, 0)$ là $a_{11} = 2$. Với một ma trận đối xứng, mọi thương Rayleigh nằm giữa trị riêng nhỏ nhất và trị riêng lớn nhất, ở đây là giữa $1$ và $3$. (A1, Mục 12.2 và 12.6.)
10. Các đĩa có tâm $4$, $-2$ và $7$ và bán kính $1$, $1$ và $1$. Chúng rời nhau, vì các khoảng $[3, 5]$, $[-3, -1]$ và $[6, 8]$ trên trục thực rời nhau. Theo phần thứ hai của định lý Gershgorin, mỗi đĩa chứa đúng một trị riêng. Ma trận là thực, nên liên hợp của một trị riêng cũng là một trị riêng, và nó nằm trong cùng đĩa đó, vì mỗi đĩa đối xứng qua trục thực. Khi đó một đĩa chỉ chứa một trị riêng phải chứa một trị riêng thực. (A2, Mục 13.4.)
11. Ma trận lặp Jacobi là $-D^{-1}(L + U)$, với các hàng $(0, -1/4)$ và $(-1/4, 0)$. Các trị riêng của nó là $\pm 1/4$, nên bán kính phổ của nó là $1/4$, và sai số giảm khoảng 4 lần ở mỗi bước. (C1, Mục 8.2 và 8.3.)
12. $u = 2^{-53} \approx 1.11 \cdot 10^{-16}$. Các số dấu phẩy động cạnh $1$ là $1$ và $1 + 2^{-52}$. Số $1 + 2^{-54}$ nằm ở một phần tư quãng đường từ số thứ nhất tới số thứ hai, nên nó được làm tròn thành $1$, và giá trị tính được của $1 + 2^{-54}$ là $1$. (C1, Mục 1.1 và 1.2.)
13. Giá trị tính được là $\bigl((a + b)(1 + \delta_1) + c\bigr)(1 + \delta_2) = a(1 + \delta_1)(1 + \delta_2) + b(1 + \delta_1)(1 + \delta_2) + c(1 + \delta_2)$ với $\lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le u$. Một tích của hai thừa số $1 + \delta_i$ là $1 + \theta$ với $\lvert \theta \rvert \le \gamma_2$, và $\lvert \delta_2 \rvert \le u \le \gamma_2$. (A2, Mục 14.1; C1, Mục 1.3.)
14. $x_1 = Ax_0 = (2, 1)$, hoặc $(2, 1)/\sqrt{5}$ sau khi chuẩn hóa. $Ax_1 = (5, 4)$, nên thương Rayleigh là $(2 \cdot 5 + 1 \cdot 4)/5 = 14/5 = 2.8$. Phương pháp hội tụ tới trị riêng $3$ có độ lớn lớn nhất, vì $x_0$ có một thành phần theo vectơ riêng $(1, 1)$ của nó. Sai số của hướng giảm theo hệ số $\lvert \lambda_2/\lambda_1 \rvert = 1/3$ ở mỗi bước. (C1, Mục 9.2.)
15. $T_2(x) = 2x \cdot x - 1 = 2x^2 - 1$ và $T_3(x) = 2x(2x^2 - 1) - x = 4x^3 - 3x$. Các giá trị của nó tại $1$, $1/2$, $-1/2$ và $-1$ là $1$, $-1$, $1$ và $-1$: trên $[-1, 1]$, đa thức đạt độ lớn lớn nhất bốn lần, với dấu luân phiên. Ngoài khoảng đó nó tăng nhanh: $T_3(2) = 32 - 6 = 26$. (C1, Mục 4.3.)
