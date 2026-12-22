---
title: Đáp án bài kiểm tra
source: content/D2-combinatorics/99-back/01-d2-answers.md
source_hash: "30146fd3"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d2-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của D1 hay A1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Gửi một tập con $S$ tới $S \cup \{1\}$ nếu $1 \notin S$, và tới $S \setminus \{1\}$ nếu $1 \in S$. Ánh xạ này thay đổi kích thước đi một, nên nó gửi các tập con chẵn tới các tập con lẻ, và làm nó hai lần thì được lại $S$. Vậy nó là một song ánh. Có tất cả $2^n$ tập con, nên mỗi loại có $2^{n-1}$ tập. (D1, Mục 1.4 và 1.5.)
2. Chọn $x$ trước, có $n$ cách. Khi đó $S$ là $\{x\}$ cùng với một tập con bất kỳ của $n - 1$ phần tử còn lại, nên có $n \, 2^{n-1}$ cặp. Chọn $S$ trước: một tập $S$ có $k$ phần tử cho $k$ cặp, và có $\binom{n}{k}$ tập như vậy. Vậy số cặp cũng bằng $\sum_k k \binom{n}{k}$. (D1, Mục 1.5.)
3. Một đường đi có 7 bước, và 3 bước trong đó là N, nên có $\binom{7}{3} = 35$ đường đi. Một đường đi qua $(2, 2)$ là một đường đi từ $(0, 0)$ đến $(2, 2)$ nối tiếp một đường đi từ $(2, 2)$ đến $(4, 3)$, nên có $\binom{4}{2} \binom{3}{1} = 6 \cdot 3 = 18$ đường như vậy. (D1, Mục 3.5.)
4. Gọi $A_d$ là tập các bội của $d$ từ 1 đến 100. Khi đó $|A_2| = 50$, $|A_3| = 33$, $|A_5| = 20$, $|A_2 \cap A_3| = |A_6| = 16$, $|A_{10}| = 10$, $|A_{15}| = 6$ và $|A_{30}| = 3$. Theo nguyên lý bao hàm và loại trừ, đáp số là $100 - (50 + 33 + 20) + (16 + 10 + 6) - 3 = 26$. (D1, Mục 5.2.)
5. $D_n = n! \sum_{k=0}^{n} (-1)^k / k!$. Vậy $D_4 = 24 - 24 + 12 - 4 + 1 = 9$ và $D_5 = 120 - 120 + 60 - 20 + 5 - 1 = 44$. (D1, Mục 5.3.)
6. Nhân hệ thức truy hồi với $x^n$ rồi cộng theo $n \ge 2$. Ta được $(1 - 5x + 6x^2) A(x) = a_0 + (a_1 - 5a_0) x = x$, nên $A(x) = \frac{x}{(1 - 2x)(1 - 3x)} = \frac{1}{1 - 3x} - \frac{1}{1 - 2x}$. Vậy $a_n = 3^n - 2^n$. Kiểm tra: $a_2 = 5$ và $a_3 = 19 = 5 \cdot 5 - 6 \cdot 1$. (D1, Mục 7.3.)
7. Các từ này là các đường Dyck độ dài 8, và có $C_4 = 14$ từ như vậy. Công thức là $C_n = \frac{1}{n + 1} \binom{2n}{n}$, và hàm sinh thỏa mãn $C(x) = 1 + x \, C(x)^2$. (D1, Mục 7.4.)
8. Thành các phần lẻ: $5 + 1$, $3 + 3$, $3 + 1 + 1 + 1$ và $1 + 1 + 1 + 1 + 1 + 1$. Thành các phần phân biệt: $6$, $5 + 1$, $4 + 2$ và $3 + 2 + 1$. Mỗi loại có 4 phân hoạch, đúng như định lý của Euler nói. Hàm sinh là $\sum_{n \ge 0} p(n) x^n = \prod_{k \ge 1} \frac{1}{1 - x^k}$. (D1, Mục 7.5.)
9. Chọn tập $k$ điểm bất động theo $\binom{n}{k}$ cách, rồi một hoán vị không điểm bất động của $n - k$ phần tử còn lại theo $D_{n-k}$ cách. Mỗi hoán vị xuất hiện đúng một lần, nên $n! = \sum_k \binom{n}{k} D_{n-k}$. Tổng này là một tích chập nhị thức của các dãy $1, 1, 1, \dots$ và $D_0, D_1, D_2, \dots$, nên $\frac{1}{1 - x} = E(x) \hat{D}(x)$. Nhân với $E(-x)$, nghịch đảo của $E(x)$. (D1, Mục 7.6.)
10. $S(4, 1) = 1$, $S(4, 2) = 7$, $S(4, 3) = 6$ và $S(4, 4) = 1$, nên $B_4 = 15$. Hệ thức truy hồi là $S(n, k) = k \, S(n - 1, k) + S(n - 1, k - 1)$ với $n, k \ge 1$: phần tử $n$ nằm trong một khối riêng của nó, hoặc nó gia nhập một trong $k$ khối của một phân hoạch của các phần tử còn lại. (D1, Mục 8.1 và 8.2.)
11. Theo công thức Cayley có $4^{4-2} = 16$ cây. Các lá của cây là 1, 3 và 5. Bỏ 1 và viết 2; bỏ 3 và viết 2; giờ 2 là một lá, nên bỏ 2 và viết 4. Còn lại cạnh $45$, và mã là $(2, 2, 4)$. (D1, Mục 11.6.)
12. $\det A = \sum_\sigma \operatorname{sgn}(\sigma) \, a_{1\sigma(1)} a_{2\sigma(2)} a_{3\sigma(3)} = a_{11}a_{22}a_{33} - a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{13}a_{22}a_{31}$. Với ma trận có 0 trên đường chéo, một số hạng khác không chỉ khi $\sigma$ không có điểm bất động. Hai hoán vị như vậy là $231$ và $312$ khi viết theo một dòng, và cả hai đều chẵn. Vậy định thức là $1 + 1 = 2$. (A1, Mục 7.4.)
13. Các nghịch thế là các cặp vị trí $(1, 3)$, $(2, 3)$ và $(2, 4)$, ở đó một phần tử lớn hơn đứng trước một phần tử nhỏ hơn. Có 3 nghịch thế, nên dấu là $(-1)^3 = -1$. Theo cách viết chu trình $w = (1\,2\,4\,3)$, một chu trình độ dài 4, là hoán vị lẻ. (A1, Mục 7.4; D1, Mục 8.3.)
14. $A = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$, $A^2 = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{bmatrix}$ và $A^3 = \begin{bmatrix} 0 & 2 & 0 \\ 2 & 0 & 2 \\ 0 & 2 & 0 \end{bmatrix}$. Phần tử $(A^3)_{12} = 2$ đếm các hành trình $1, 2, 1, 2$ và $1, 2, 3, 2$. (A1, Mục 3.8.)
15. Đa thức đặc trưng là $(1 - \lambda)(-\lambda) - 1 = \lambda^2 - \lambda - 1$, nên các trị riêng là $(1 + \sqrt{5})/2$ và $(1 - \sqrt{5})/2$. Với $n = 1$ công thức nói $M = \begin{bmatrix} F_2 & F_1 \\ F_1 & F_0 \end{bmatrix}$, điều này đúng. Nếu nó đúng với $n$, thì $M^{n+1} = M^n M = \begin{bmatrix} F_{n+1} + F_n & F_{n+1} \\ F_n + F_{n-1} & F_n \end{bmatrix} = \begin{bmatrix} F_{n+2} & F_{n+1} \\ F_{n+1} & F_n \end{bmatrix}$. (A1, Mục 8.2 và 8.7; F1, Mục 7.2.)
