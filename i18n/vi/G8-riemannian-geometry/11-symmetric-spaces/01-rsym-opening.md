---
title: "Lật ngược một không gian tại một điểm"
source: content/G8-riemannian-geometry/11-symmetric-spaces/01-rsym-opening.md
source_hash: "1b71820e"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^n$, ánh xạ $s_p(x) = 2p - x$ là một phép đẳng cự cố định $p$ và có đạo hàm $-1$ tại đó. Các không gian mô hình khác cũng có những ánh xạ như vậy:
$$ s_p(x) = 2 \langle x, p \rangle p - x \ \text{ trên } S^n , \qquad s_p(x) = -2 \langle x, p \rangle_L \, p - x \ \text{ trên } \mathbb{H}^n . $$ {#eq:rsym-models}
Ở đây $\mathbb{H}^n$ là mặt hyperboloid $\langle x, x \rangle_L = -1$. Cả hai ánh xạ đều tuyến tính, bảo toàn dạng song tuyến tính, cố định điểm $p$ và biến mô hình thành chính nó. Trên các vectơ trực giao với $p$, chúng bằng $-1$. Trong đĩa của @fig:rsym-opening (c), phép đối xứng tại tâm là $z \mapsto -z$.

Không gian tiếp theo dẫn đường qua cả chương.

::: example ex:rsym-inverse (Các ma trận xác định dương)
Gọi $\mathcal{P}_n$ là tập các ma trận đối xứng xác định dương cỡ $n \times n$. Tập này mở trong không gian vectơ $\operatorname{Sym}(n)$ của các ma trận đối xứng. Vậy một vectơ tiếp xúc tại $A \in \mathcal{P}_n$ là một ma trận $V \in \operatorname{Sym}(n)$. Ta đo nó bằng
$$ |V|_A^2 = \operatorname{tr} \big( (A^{-1} V)^2 \big) = \operatorname{tr} \big( (A^{-1/2} V A^{-1/2})^2 \big) , $$
một số dương khi $V \ne 0$. Với $n = 1$, đây là mêtric $\frac{dx^2}{x^2}$ của $(0, \infty)$, và khoảng cách từ $x$ đến $y$ là $|\log \frac{y}{x}|$.

Ánh xạ $S(A) = A^{-1}$ biến $\mathcal{P}_n$ thành chính nó. Nó có đúng một điểm bất động: từ $A^2 = 1$ và $A > 0$ suy ra $A = 1$. Đạo hàm của nó tại $A$ là $dS_A(V) = -A^{-1} V A^{-1}$, và $|dS_A(V)|_{A^{-1}}^2 = \operatorname{tr} \big( (V A^{-1})^2 \big) = |V|_A^2$. Vậy $S$ là một phép đẳng cự, và tại điểm $1$ đạo hàm của nó là $V \mapsto -V$. Phép lấy nghịch đảo ma trận lật ngược không gian này tại $1$, như $x \mapsto \frac{1}{x}$ trên $(0, \infty)$.
:::

Điều kiện này mạnh đến đâu? Giả sử một mặt có, tại mỗi điểm của nó, một phép đẳng cự với đạo hàm $-1$. Nếu $m$ là trung điểm của một đường trắc địa ngắn nhất từ $x$ đến $y$, thì phép đẳng cự tại $m$ hoán đổi $x$ và $y$. Vậy độ cong Gauss tại $x$ và tại $y$ bằng nhau. Một mặt thuộc loại này có độ cong hằng.

Với số chiều lớn hơn, cùng lập luận đó cho thấy mọi điểm đều như nhau, nhưng không phải mọi mặt phẳng đều như nhau. Không gian $\mathcal{P}_n$ có $K = 0$ với một số mặt phẳng và $K < 0$ với các mặt phẳng khác.

Chương này trả lời ba câu hỏi. Tính chất địa phương nào của mêtric ứng với phép đối xứng (Mục 11.3)? Những dữ liệu đại số nào mô tả mọi không gian như vậy (các Mục 11.4 đến 11.6)? Điều này mang lại gì cho việc tính toán với ma trận (các Mục 11.7 đến 11.9)?

::: check chk:rsym-opening
1. Kiểm tra rằng $s_p$ của @eq:rsym-models trên $S^n$ bảo toàn tích trong. Các điểm bất động của nó là những điểm nào?
2. Trên một mặt trụ tròn trong $\mathbb{R}^3$, mỗi điểm có một phép đẳng cự với đạo hàm $-1$ tại điểm đó hay không?
3. Tìm một phép đẳng cự của $\mathcal{P}_n$ có điểm bất động $4 \cdot 1$ và có đạo hàm $-1$ tại đó.
:::
