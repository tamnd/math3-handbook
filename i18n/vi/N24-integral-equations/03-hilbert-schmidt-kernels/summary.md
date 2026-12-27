---
title: "Tóm tắt"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/summary.md
source_hash: "0ee0e257"
translator: agent
reviewed_by: ""
---

- Một nhân $k \in L^2(J \times I)$ có khai triển $k(x, y) = \sum_n s_n \, \tilde e_n(x) \, \overline{e_n(y)}$ trong $L^2$, và $\lVert k \rVert^2 = \sum_n s_n^2$. Các số $s_n$ là các giá trị kỳ dị của toán tử với nhân $k$, và mọi khai triển khác có dạng này đều có cùng các số ấy (@prop:hske-kernel-expansion). Một công thức cầu phương biến chúng thành các giá trị kỳ dị của một ma trận (@alg:hske-singular).
- Với một hàm $q$ thực và liên tục, các trị riêng của $-u'' + qu = \lambda u$, $u(0) = u(1) = 0$, thỏa mãn $n^2\pi^2 + \min q \le \lambda_n \le n^2\pi^2 + \max q$ (@prop:hske-potential).
- Tổng của $N$ số hạng đầu của khai triển là một xấp xỉ tốt nhất bằng một nhân có hạng không vượt quá $N$. Sai số là $\big( \sum_{n > N} s_n^2 \big)^{1/2}$ (@thm:hske-schmidt).
- Theo chuẩn toán tử, khoảng cách từ $T$ đến các toán tử có hạng không vượt quá $N$ là $s_{N+1}(T)$. Từ đó suy ra $s_{m+n+1}(A + B) \le s_{m+1}(A) + s_{n+1}(B)$ và $s_{m+n+1}(AB) \le s_{m+1}(A) \, s_{n+1}(B)$ (@lem:hske-approximation-numbers).
- Nếu đạo hàm cấp $r$ của $k$ theo $x$ thuộc $L^2$, thì $n^{r + 1/2} s_n \to 0$ (@thm:hske-smooth).
- Nếu $x \mapsto k(x, y)$ chỉnh hình và bị chặn trong elip $E_\rho$, thì $s_n \le C \rho^{-n}$ (@thm:hske-analytic).
- Ta có $|\mu_1 \cdots \mu_n| \le s_1 \cdots s_n$ với các trị riêng $\mu_j$ và các giá trị kỳ dị $s_j$ của một toán tử compact (@thm:hske-weyl). Vậy $\sum_j |\mu_j|^p \le \sum_j s_j^p$ với mỗi $p > 0$ (@cor:hske-weyl-sums).
- Phương trình $K f = g$ có nghiệm khi và chỉ khi $g \perp N(K^*)$ và $\sum_n |\langle \tilde e_n, g \rangle|^2 / s_n^2 < \infty$ (@thm:hske-picard). Một sai số cỡ $\delta$ theo hướng $\tilde e_n$ trở thành một sai số cỡ $\delta / s_n$. Một phần dư nhỏ không chứng tỏ rằng $f$ gần với nghiệm (@pit:hske-residual).
- Hàm $f_\alpha = (\alpha I + K^* K)^{-1} K^* g$ là điểm cực tiểu của $\lVert K f - g \rVert^2 + \alpha \lVert f \rVert^2$. Với dữ kiện có sai số không vượt quá $\delta$, điểm cực tiểu này tiến tới nghiệm có chuẩn nhỏ nhất nếu $\alpha \to 0$ và $\delta^2 / \alpha \to 0$ (@thm:hske-tikhonov).
- Nếu $f^\dagger = K^* w$, thì $\alpha = \delta$ cho một sai số không vượt quá $C \delta^{1/2}$. Nếu $f^\dagger = K^* K w$, thì $\alpha = \delta^{2/3}$ cho sai số không vượt quá $C \delta^{2/3}$ (@prop:hske-rates).
- Một nhân liên tục $k > 0$ có một trị riêng $\rho > 0$ với một hàm riêng dương. Trị riêng này là đơn theo nghĩa đại số, và mọi trị riêng khác có môđun nhỏ hơn (@thm:hske-jentzsch). Phép lặp $f_n = K^n f$ tìm ra trị riêng ấy, với các cận từ cả hai phía (@prop:hske-iteration).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_n$, $s_n(K)$ | các giá trị kỳ dị của toán tử $K$, với $s_1 \ge s_2 \ge \cdots$ | @sec:hske-expansion |
| $e_n$, $\tilde e_n$ | các hàm kỳ dị, với $K e_n = s_n \tilde e_n$ | @sec:hske-expansion |
| $k_N$ | tổng của $N$ số hạng đầu trong khai triển của $k$ | @sec:hske-schmidt |
| $a_n(T)$ | số xấp xỉ, khoảng cách từ $T$ đến các toán tử có hạng nhỏ hơn $n$ | @sec:hske-schmidt |
| $E_\rho$ | phần bên trong elip có các tiêu điểm $\pm 1$ và có tổng hai bán trục bằng $\rho$ | @sec:hske-analytic |
| $\mu_j$ | các trị riêng khác 0, mỗi trị riêng lặp lại theo bội đại số của nó, với $\lvert \mu_1 \rvert \ge \lvert \mu_2 \rvert \ge \cdots$ | @sec:hske-weyl |
| $N(K)$ | hạt nhân của $K$ | @sec:hske-picard |
| $f^\dagger$ | nghiệm của $K f = g$ có chuẩn nhỏ nhất | @sec:hske-picard |
| $g^\delta$ | dữ kiện có sai số không vượt quá $\delta$ | @sec:hske-tikhonov |
| $\Phi_\alpha$ | phiếm hàm $\lVert K f - g \rVert^2 + \alpha \lVert f \rVert^2$ | @sec:hske-tikhonov |
| $f_\alpha$, $f_\alpha^\delta$ | điểm cực tiểu của phiếm hàm này với dữ kiện $g$ và với dữ kiện $g^\delta$ | @sec:hske-tikhonov |
| $K^{\mathsf T}$ | toán tử với nhân chuyển vị $k(y, x)$ | @sec:hske-jentzsch |
| $\rho$ | trị riêng lớn nhất của một toán tử $K$ với nhân dương | @sec:hske-jentzsch |
| $u$, $v$ | các hàm riêng dương của $K$ và của $K^{\mathsf T}$ | @sec:hske-jentzsch |
