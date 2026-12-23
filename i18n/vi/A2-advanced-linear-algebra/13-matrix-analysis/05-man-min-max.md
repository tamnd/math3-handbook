---
title: Trị riêng của ma trận Hermite
source: content/A2-advanced-linear-algebra/13-matrix-analysis/05-man-min-max.md
source_hash: "df9e1d75"
translator: agent
reviewed_by: ""
---

Với một ma trận Hermite, các câu trả lời của mục trước trở nên chặt. Các trị riêng là thực theo @thm:cip-self-adjoint-real, nên ta có thể sắp thứ tự chúng, và ta viết $\lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_n(A)$. Công cụ là thương Rayleigh của A1, giờ với tích trong phức:
$$ R_A(x) = \frac{\langle x, Ax \rangle}{\langle x, x \rangle}, \qquad x \ne 0 . $$
Theo @thm:spec-complex, $A$ có một cơ sở trực chuẩn gồm các vectơ riêng $u_1, \dots, u_n$ với $A u_i = \lambda_i u_i$. Viết $x = \sum_i c_i u_i$. Khi đó
$$ R_A(x) = \frac{\sum_i \lambda_i |c_i|^2}{\sum_i |c_i|^2} , $$ {#eq:man-rayleigh-average}
một trung bình có trọng số của các trị riêng. Điều này cho $\lambda_n \le R_A(x) \le \lambda_1$, như trong @thm:rayleigh. Định lý tiếp theo tìm mọi $\lambda_k$ theo cùng cách.

::: theorem thm:man-courant-fischer (Courant và Fischer) {lean="none: Mathlib có trị riêng lớn nhất và nhỏ nhất như cực trị của thương Rayleigh, nhưng không có công thức min-max cho mỗi trị riêng"}
Cho $A$ là một ma trận Hermite $n \times n$ và $1 \le k \le n$. Khi đó
$$ \lambda_k(A) = \max_{\dim S = k} \; \min_{x \in S, \, x \ne 0} R_A(x) = \min_{\dim S = n - k + 1} \; \max_{x \in S, \, x \ne 0} R_A(x) , $$ {#eq:man-courant-fischer}
trong đó $S$ chạy trên các không gian con của $\mathbb{C}^n$ có số chiều đã cho.
:::

::: proof
Cho $S$ có số chiều $k$, và cho $T$ là bao tuyến tính của $u_k, \dots, u_n$, có số chiều $n - k + 1$. Vì $k + (n - k + 1) > n$, hai không gian con gặp nhau tại một vectơ $x \ne 0$. Với $x$ này, chỉ $\lambda_k, \dots, \lambda_n$ có trọng số trong @eq:man-rayleigh-average, nên $R_A(x) \le \lambda_k$. Vậy giá trị nhỏ nhất trên mỗi $S$ không quá $\lambda_k$. Với $S$ là bao tuyến tính của $u_1, \dots, u_k$, mọi $x \in S$ thỏa $R_A(x) \ge \lambda_k$, nên giá trị lớn nhất là $\lambda_k$. Dạng thứ hai suy ra theo cùng cách, hoặc từ dạng thứ nhất cho $-A$, vì $\lambda_k(-A) = -\lambda_{n - k + 1}(A)$.
:::

Định lý mô tả $\lambda_k$ mà không cần các vectơ riêng, và nhờ đó nó so sánh được các trị riêng của các ma trận khác nhau. Kết quả thứ nhất là bất đẳng thức năm 1912 của H. Weyl [@weyl1912].

::: corollary cor:man-weyl (Weyl) {lean="none: chứng minh cần công thức Courant-Fischer, mà Mathlib không có"}
Cho $A$ và $E$ là các ma trận Hermite $n \times n$. Với mọi $k$,
$$ \lambda_k(A) + \lambda_n(E) \le \lambda_k(A + E) \le \lambda_k(A) + \lambda_1(E) . $$
Vậy $|\lambda_k(A + E) - \lambda_k(A)| \le \lVert E \rVert_2$.
:::

::: proof
Với mọi $x \ne 0$, $R_{A + E}(x) = R_A(x) + R_E(x)$ và $\lambda_n(E) \le R_E(x) \le \lambda_1(E)$. Đưa các cận này vào dạng thứ nhất của @eq:man-courant-fischer. Với khẳng định cuối, $\lVert E \rVert_2$ là số lớn nhất trong các $|\lambda_i(E)|$, vì $E$ chuẩn tắc.
:::

Vậy các trị riêng của một ma trận Hermite di chuyển không quá cỡ của thay đổi, và trị riêng thứ $k$ di chuyển tới trị riêng thứ $k$. Đây là dạng Hermite của Bauer và Fike, kèm một phép ghép cặp các trị riêng. A1 đã chứng minh một bất đẳng thức tương tự cho giá trị kỳ dị trong @lem:weyl-singular, và @exr:man-weyl-general cho dạng tổng quát với trị riêng.

Kết quả thứ hai so sánh $A$ với một ma trận con chính, tức là phần còn lại sau khi ta xóa một số hàng và các cột cùng chỉ số.

::: corollary cor:man-interlacing (Tính xen kẽ Cauchy) {lean="none: chứng minh cần công thức Courant-Fischer, mà Mathlib không có"}
Cho $A$ là một ma trận Hermite $n \times n$, và cho $B$ là ma trận $(n - 1) \times (n - 1)$ còn lại sau khi ta xóa hàng $i$ và cột $i$. Khi đó
$$ \lambda_1(A) \ge \lambda_1(B) \ge \lambda_2(A) \ge \lambda_2(B) \ge \dots \ge \lambda_{n - 1}(B) \ge \lambda_n(A) . $$
:::

::: proof
Cho $W$ là không gian con gồm các $x \in \mathbb{C}^n$ với $x_i = 0$. Xóa phần tử $i$ của một $x$ như vậy để được $y \in \mathbb{C}^{n - 1}$. Khi đó $R_B(y) = R_A(x)$. Vậy $\lambda_k(B)$ là max-min của @eq:man-courant-fischer trên các không gian con của $W$ có số chiều $k$. Max trên mọi không gian con có số chiều $k$ thì lớn hơn hoặc bằng, nên $\lambda_k(B) \le \lambda_k(A)$. Dạng min-max của $\lambda_k(B)$ lấy các không gian con của $W$ có số chiều $(n - 1) - k + 1 = n - k$. Trên mọi không gian con của $\mathbb{C}^n$ có số chiều $n - k$, min-max là $\lambda_{k + 1}(A)$, nên $\lambda_k(B) \ge \lambda_{k + 1}(A)$.
:::

Áp dụng hệ quả này lặp đi lặp lại. Khi đó các trị riêng của các ma trận con đầu $A_1, A_2, \dots, A_n = A$ lập thành mẫu hình của @fig:man-interlacing, trong đó mỗi hàng lấp các khoảng trống của hàng phía trên. Phương pháp Lanczos của Chương 14 thấy mẫu hình này khi nó chạy.

::: figure fig:man-interlacing {fig=a2-man-interlacing width=0.95}
Các trị riêng của các ma trận con đầu $k \times k$ $A_k$ của một ma trận đối xứng $5 \times 5$ $A$, mỗi hàng ứng với một $k$. Mỗi trị riêng của $A_{k-1}$ nằm giữa hai trị riêng kề nhau của $A_k$ (các đường chấm). Trị riêng lớn nhất tăng từ $a_{11} = 2$ tới $5.79$, và trị riêng nhỏ nhất giảm từ $2$ xuống $-0.69$.
:::

::: check chk:man-min-max
1. Một ma trận Hermite $3 \times 3$ có các trị riêng $5$, $2$ và $-1$. Bạn có thể nói gì về các trị riêng của một ma trận con chính $2 \times 2$?
2. Mỗi phần tử của một ma trận đối xứng thực $E$ có độ lớn không quá $0.01$, và $E$ có cỡ $10 \times 10$. Hãy chặn thay đổi của mỗi trị riêng của một ma trận đối xứng $A$ khi ta cộng thêm $E$.
3. Chứng minh rằng $a_{ii} \le \lambda_1(A)$ với mọi phần tử chéo của một ma trận Hermite $A$.
:::
