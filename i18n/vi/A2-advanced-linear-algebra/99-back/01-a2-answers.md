---
title: Đáp án bài kiểm tra
source: content/A2-advanced-linear-algebra/99-back/01-a2-answers.md
source_hash: "40f924c7"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a2-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của A1 hay F1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Lấy phương trình thứ hai trừ đi hai lần phương trình thứ nhất: $x_3 = 2$. Khi đó $x_1 + 2x_2 = -1$. Biến $x_2 = t$ là biến tự do, và các nghiệm là $(x_1, x_2, x_3) = (-1 - 2t, t, 2)$ với mọi số thực $t$. (A1, Mục 2.3 và 2.4.)
2. Định thức bằng $2 \cdot 3 - 1 \cdot 5 = 1$, nên ma trận nghịch đảo là $\begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$. Tích $\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix} \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$ là ma trận đơn vị. (A1, Mục 3.3.)
3. Đa thức không thuộc $W$. Nếu $p(1) = 0$ và $q(1) = 0$ thì $(p + q)(1) = 0$ và $(cp)(1) = c \cdot 0 = 0$, nên $W$ là một không gian con. Các đa thức $x - 1$, $x^2 - 1$ và $x^3 - 1$ thuộc $W$ và độc lập tuyến tính, vì bậc của chúng khác nhau. Ánh xạ $p \mapsto p(1)$ từ $\mathcal{P}_3$ vào $\mathbb{R}$ là toàn ánh và có hạt nhân là $W$, nên $\dim W = 4 - 1 = 3$, và ba đa thức đó là một cơ sở. (A1, Mục 4.3, 5.3 và 6.3.)
4. Không. $(1, 2, 3) - 2(4, 5, 6) + (7, 8, 9) = (0, 0, 0)$. (A1, Mục 5.1.)
5. Không gian cột và không gian hàng có số chiều 3, bằng hạng. Không gian null có số chiều $6 - 3 = 3$, và không gian null của $A^T$ có số chiều $4 - 3 = 1$. (A1, Mục 5.6.)
6. $T(1) = 0$, $T(x) = 1$ và $T(x^2) = 2x$, nên ma trận là $\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$. Hạt nhân gồm các đa thức hằng, và ảnh là $\mathcal{P}_1$, các đa thức có bậc không quá 1. (A1, Mục 6.2 và 6.4.)
7. Với một ánh xạ tuyến tính $T : V \to W$ mà $V$ hữu hạn chiều, $\dim V = \dim \ker T + \dim \operatorname{im} T$. Ở đây ảnh là $\mathbb{R}^3$, nên hạt nhân có số chiều $5 - 3 = 2$. (A1, Mục 6.3.)
8. $B - \lambda I = P^{-1} A P - \lambda P^{-1} P = P^{-1}(A - \lambda I)P$. Theo quy tắc tích, $\det(B - \lambda I) = \det(P^{-1}) \det(A - \lambda I) \det(P) = \det(A - \lambda I)$. (A1, Mục 7.6 và 8.2.)
9. Đa thức đặc trưng là $(2 - \lambda)^2 - 1 = (\lambda - 1)(\lambda - 3)$. Trị riêng 3 có vectơ riêng $(1, 1)$, và trị riêng 1 có vectơ riêng $(1, -1)$. Vậy $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ và $D = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$. (A1, Mục 8.1 đến 8.4.)
10. Trị riêng duy nhất của ma trận thứ nhất là 1, và không gian riêng của nó là không gian null của $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, đường thẳng của $(1, 0)$. Một đường thẳng không cho một cơ sở gồm các vectơ riêng của $\mathbb{R}^2$, nên ma trận không chéo hóa được. Ma trận thứ hai có đa thức đặc trưng $\lambda^2 + 1$, nên các trị riêng của nó là $i$ và $-i$. (A1, Mục 8.5 và 8.6.)
11. Hình chiếu là $\frac{a \cdot b}{a \cdot a} a = \frac{6}{3}(1, 1, 1) = (2, 2, 2)$. Quá trình Gram-Schmidt cho $q_1 = \frac{1}{\sqrt{2}}(1, 1, 0)$. Khi đó $(1, 0, 1) - \frac{1}{2}(1, 1, 0) = \frac{1}{2}(1, -1, 2)$, và $q_2 = \frac{1}{\sqrt{6}}(1, -1, 2)$. (A1, Mục 10.4 và 10.5.)
12. Một ma trận đối xứng thực có các trị riêng thực và một cơ sở trực chuẩn gồm các vectơ riêng, nên $A = Q D Q^T$ với $Q$ trực giao và $D$ là ma trận đường chéo. Ma trận đã cho có vết 1 và định thức $-6$, nên các trị riêng của nó là 3 và $-2$. Một trị riêng âm, nên ma trận không xác định dương. Chẳng hạn, $(1, -2)$ cho giá trị $2 - 8 - 4 = -10 < 0$ của dạng toàn phương. (A1, Mục 12.2 và 12.4.)
13. $84 = 2 \cdot 30 + 24$, $30 = 1 \cdot 24 + 6$ và $24 = 4 \cdot 6$, nên $d = 6$. Đi ngược từ dòng thứ hai, $6 = 30 - 24 = 30 - (84 - 2 \cdot 30) = 3 \cdot 30 - 84$, nên $u = -1$ và $v = 3$. Nghịch đảo của 7 theo modulo 11 là 8, vì $7 \cdot 8 = 56 = 5 \cdot 11 + 1$. (F1, Mục 8.4, 8.5 và 9.5.)
14. 5 chia hết $a - a = 0$, nên $a \sim a$. Nếu 5 chia hết $a - b$ thì nó chia hết $b - a = -(a - b)$. Nếu 5 chia hết $a - b$ và $b - c$ thì nó chia hết tổng $a - c$ của chúng. Năm lớp tương đương là các tập số nguyên có số dư 0, 1, 2, 3 và 4 khi chia cho 5. (F1, Mục 6.3 và 9.4.)
15. Với mỗi $n$, các tập con của $\{0, 1, \dots, n\}$ lập thành một tập hữu hạn. Tập các tập con hữu hạn của $\mathbb{N}$ là hợp của một họ đếm được gồm các tập hữu hạn này, nên nó đếm được. Lập luận đường chéo của Cantor chứng tỏ $\mathbb{R}$ không đếm được. (F1, Mục 10.3, 10.4 và 10.5.)
