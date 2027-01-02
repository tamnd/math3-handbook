---
title: Đường chéo của một ma trận
source: content/A17-matrix-analysis/04-schur-horn/01-shor-opening.md
source_hash: "3e75468f"
translator: agent
reviewed_by: ""
---

Cho $A$ là một ma trận Hermite cỡ $n \times n$. Các phần tử chéo $a_{ii} = e_i^*Ae_i$ của nó là số thực, và tổng của chúng là vết của $A$, tức là tổng các trị riêng. Vậy đường chéo và các trị riêng có cùng tổng toàn bộ. Chương này hỏi những danh sách nào có thể là đường chéo khi các trị riêng đã cho.

Bắt đầu với $n = 2$ và các trị riêng $1$ và $-1$. Viết $A = \begin{pmatrix} a & b \\ \bar b & c \end{pmatrix}$ với $a, c$ thực. Vết cho $a + c = 0$, và định thức cho $ac - |b|^2 = -1$. Vậy $c = -a$ và $a^2 + |b|^2 = 1$, và đường chéo là $(t, -t)$ với $|t| \le 1$. Mỗi danh sách như vậy đều xuất hiện. Với $s = \sqrt{1 - t^2}$, ma trận thực
$$ \begin{pmatrix} t & s \\ s & -t \end{pmatrix} $$
có vết $0$ và định thức $-t^2 - s^2 = -1$, nên các trị riêng của nó là $1$ và $-1$. Các đường chéo có thể có tạo thành đoạn thẳng từ $(1, -1)$ tới $(-1, 1)$. Hai đầu mút của đoạn này là hai thứ tự của các trị riêng.

Bây giờ lấy $n = 3$ và các trị riêng $3, 1, 0$. Mỗi phần tử chéo là một giá trị $x^*Ax$ tại một vectơ đơn vị $x$, nên $0 \le a_{ii} \le 3$ theo @lem:wmin-rayleigh. Tổng toàn bộ là $4$. Trong mặt phẳng $x_1 + x_2 + x_3 = 4$, các điều kiện $0 \le x_i \le 3$ cắt ra lục giác của @fig:majz-hexagon. Các đỉnh của nó là sáu thứ tự của $(3, 1, 0)$, và nó là tập các danh sách bị trội bởi $(3, 1, 0)$. Liệu mỗi điểm của lục giác có phải là đường chéo của một ma trận Hermite có các trị riêng này không? @fig:shor-hexagon, ở đầu chương, cho thấy các đường chéo của nhiều ma trận ngẫu nhiên $U \operatorname{diag}(3, 1, 0) U^*$ với $U$ unita. Chúng có vẻ lấp đầy lục giác.

Hình này gợi ý câu trả lời, và hai mục tiếp theo chứng minh nó. Trong @sec:shor-schur, ta chứng minh rằng đường chéo luôn bị trội bởi các trị riêng. Đó là định lý Schur. Trong @sec:shor-horn, ta chứng minh chiều đảo: mỗi danh sách bị trội bởi các trị riêng là đường chéo của một ma trận đối xứng thực có các trị riêng này. Hai kết quả cùng nhau tạo thành định lý Schur-Horn. Với $n = 3$, các cận $\lambda_3 \le a_{ii} \le \lambda_1$ đã cho mọi điều kiện của tính trội. Với $n \ge 4$ thì không, và @sec:shor-schur đưa ra một ví dụ.

Phần còn lại của chương so sánh hai ma trận Hermite. Mục 4.4 và 4.5 dùng định lý Schur cho các trung bình và cho vết của các hàm. Mục 4.6 so sánh các trị riêng của $A$ và $B$ với các trị riêng của $A - B$, và Mục 4.7 hỏi những danh sách nào là các trị riêng của $A + B$.

::: check chk:shor-opening
1. Tìm một ma trận đối xứng thực cỡ $2 \times 2$ có các trị riêng $5$ và $1$ và đường chéo $(4, 2)$. Có ma trận nào như vậy với đường chéo $(6, 0)$ không?
2. Vì sao phần tử chéo $a_{ii}$ của một ma trận Hermite là số thực?
3. Tìm đường chéo của $\begin{pmatrix} t & s \\ s & -t \end{pmatrix}$ sau khi liên hợp bởi ma trận đổi chỗ $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
:::
