---
title: "Tóm tắt"
source: content/N24-integral-equations/10-toeplitz-szego/summary.md
source_hash: "3d30b9b5"
translator: agent
reviewed_by: ""
---

- Ma trận Toeplitz $T_n(a)$ có phần tử $a_{j-k}$ ở hàng $j$ và cột $k$, trong đó $a_k$ là các hệ số Fourier của ký hiệu $a$. Định thức của ma trận này là $D_n(a)$ (@def:tplz-determinant). Các lũy thừa dương của $z$ cho các phần tử ở dưới đường chéo.
- Không gian Hardy $H^2$ gồm các hàm trong $L^2(\mathbb{T})$ không có hệ số Fourier với chỉ số âm. Nếu $f \in H^2$ khác 0, thì $\log |f|$ khả tích, và $\log |f(0)| \le \int \log |f| \, dm$ (@thm:tplz-log-integrable). Với các hàm ngoài, dấu bằng xảy ra. Với mỗi hàm thực $u \in L^1$ có $e^u \in L^2$, có một hàm ngoài với môđun $e^u$ (@prop:tplz-outer).
- Một toán tử bị chặn $A$ trên $H^2$ là một toán tử Toeplitz khi và chỉ khi $S^* A S = A$, và $\lVert T(a) \rVert = \lVert a \rVert_\infty$ (@thm:tplz-brown-halmos).
- Ta có $T(ab) = T(a) T(b) + H(a) H(\tilde b)$. Số hạng thứ hai bằng 0 nếu $b$ không có hệ số với chỉ số âm hoặc $a$ không có hệ số với chỉ số dương (@prop:tplz-product).
- Phổ của $T(a)$ chứa miền giá trị cốt yếu của $a$ và là tập con của bao lồi đóng của miền này (@thm:tplz-hartman-wintner). Với một ký hiệu thực, phổ là cả đoạn giữa hai cận cốt yếu (@cor:tplz-real-symbol).
- Một toán tử Hankel có ký hiệu liên tục là compact. Toán tử ấy là một toán tử Hilbert-Schmidt khi và chỉ khi $\sum_{k \ge 1} k |a_k|^2 < \infty$ (@prop:tplz-hankel-compact). Ma trận Hilbert có một ký hiệu có bước nhảy, và ma trận này không compact (@ex:tplz-hilbert).
- Với $a \ge 0$, thương $D_{n+1}/D_n$ là trung bình nhỏ nhất của $|p|^2 a$ trên các đa thức $p$ bậc $n$ có hệ số cao nhất bằng 1 (@lem:tplz-least). Thương này giảm về trung bình nhân $G(a) = \exp \int \log a \, dm$ (@thm:tplz-first-szego).
- Với một ký hiệu thực bị chặn, các trị riêng của $T_n(a)$ phân bố như các giá trị của $a$ (@thm:tplz-distribution). Với các ký hiệu phức, điều này sai (@pit:tplz-complex).
- Nếu $YX - XY$ là một toán tử lớp vết, thì $\det(e^{-X} e^Y e^X e^{-Y}) = e^{\operatorname{tr}(YX - XY)}$ (@thm:tplz-exponentials).
- Nếu $a = e^b$ với $\sum |b_k| < \infty$ và $\sum |k| |b_k|^2 < \infty$, thì $D_n(a) / e^{n b_0} \to \exp \sum_{k \ge 1} k \, b_k b_{-k}$ (@thm:tplz-strong-szego). Chứng minh viết $D_n / G^n$ thành định thức của một góc của $e^{-X} e^Y e^X e^{-Y}$, trong đó $X$ và $Y$ là các toán tử Toeplitz của hai nửa của $b$.
- Với $|1 - z|^2$, định thức là $n + 1$ (@prop:tplz-singular-example). Với các ký hiệu có không điểm và bước nhảy, nói chung $D_n / G^n$ có dáng điệu như $n^\delta$ với $\delta = \sum_j (\alpha_j^2 - \beta_j^2)$ (@thm:tplz-fisher-hartwig).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{T}$, $dm$ | đường tròn đơn vị và độ đo $\frac{d\theta}{2\pi}$ của nó | @sec:tplz-opening |
| $a_k$ | hệ số Fourier $\int a(z) z^{-k} \, dm$ | @sec:tplz-opening |
| $T_n(a)$, $D_n(a)$ | ma trận $(a_{j-k})$ cỡ $n$ và định thức của nó, $D_0(a) = 1$ | @sec:tplz-opening |
| $G(a)$ | trung bình nhân $\exp \int \log a \, dm$ | @sec:tplz-opening |
| $H^2$, $H^\infty$ | không gian Hardy của đường tròn và các hàm bị chặn trong không gian đó | @sec:tplz-hardy |
| $P$ | phép chiếu trực giao của $L^2(\mathbb{T})$ lên $H^2$ | @sec:tplz-hardy |
| $f_r$ | hàm $f(rz)$ trên đường tròn | @sec:tplz-hardy |
| $T(a)$ | toán tử Toeplitz $f \mapsto P(af)$ trên $H^2$ | @sec:tplz-toeplitz |
| $S$ | toán tử dịch $T(z)$ | @sec:tplz-toeplitz |
| $J$ | phép phản xạ $(Jf)(z) = z^{-1} f(z^{-1})$ | @sec:tplz-toeplitz |
| $H(a)$, $\tilde a$ | toán tử Hankel có ma trận $(a_{j+k+1})$, và hàm $\tilde a(z) = a(z^{-1})$ | @sec:tplz-toeplitz |
| $\lambda_j^{(n)}$ | các trị riêng của $T_n(a)$ xếp theo thứ tự tăng dần | @sec:tplz-eigenvalues |
| $\Pi_n$, $Q_n$ | phép chiếu lên không gian các đa thức bậc nhỏ hơn $n$, và $Q_n = I - \Pi_n$ | @sec:tplz-eigenvalues, @sec:tplz-strong-szego |
| $\mathcal{W}$ | các hàm với $\sum_k \lvert b_k \rvert < \infty$ và $\sum_k \lvert k \rvert \lvert b_k \rvert^2 < \infty$ | @sec:tplz-strong-szego |
| $b_\pm$, $a_\pm$, $G$ | hai nửa của $b = \log a$, các hàm mũ của chúng, và $G = e^{b_0}$ | @sec:tplz-strong-szego |
| $\omega_{\alpha, \beta}$ | ký hiệu $\lvert 1 - z \rvert^{2\alpha} e^{i\beta(\theta - \pi)}$ | @sec:tplz-singular |
