---
title: Tóm tắt
source: content/N7-functional-analysis/03-bounded-operators/summary.md
source_hash: "425b65bd"
translator: agent
reviewed_by: ""
---

- Bốn toán tử của cuốn sách là toán tử Volterra $V$, toán tử $K$ của sợi dây, các phép dịch $S$ và $S^*$, và các toán tử nhân $M_g$ (@sec:bop-examples). Một toán tử tích phân $T_k$ lấy tích phân với một nhân $k$ (@def:bop-integral-operator). $K f$ giải $-u'' = f$ với $u(0) = u(1) = 0$.
- $B(X, Y)$ là một không gian Banach đúng khi $Y$ là không gian Banach, nếu $X$ có một phiếm hàm khác $0$ (@thm:bop-complete). $\lVert S \rVert = \lVert S^* \rVert = 1$ và $\lVert M_g \rVert = \lVert g \rVert_\infty$ (@prop:bop-mult-norm). Một nhân trong $L^2$ chặn chuẩn của toán tử bởi chuẩn của chính nó (@prop:bop-kernel-bound), và phép thử Schur chặn chuẩn bằng các trọng số (@prop:bop-schur). Phép thử cho $\lVert V \rVert \le 2/\pi$, và $\cos(\pi x/2)$ cho dấu bằng (@ex:bop-volterra-norm). Phép thử cũng cho bất đẳng thức Hilbert với hằng số $\pi$ (@thm:bop-hilbert-inequality). Phương pháp lũy thừa tính chuẩn của một ma trận (@alg:bop-power).
- Một toán tử gần một toán tử khả nghịch thì khả nghịch. $\lVert V^n \rVert \le 1/n!$ (@prop:bop-volterra-powers), nên $I - \lambda V$ khả nghịch với mọi $\lambda$, và nghịch đảo của nó là $I$ cộng một toán tử tích phân với nhân $\lambda e^{\lambda (x - y)}$ (@thm:bop-volterra-inverse). @alg:bop-neumann tính tổng chuỗi Neumann trên máy tính.
- Đối ngẫu $X^*$ là không gian Banach các phiếm hàm tuyến tính bị chặn, với chuẩn của phiếm hàm (@def:bop-dual, @prop:bop-dual-complete). $c_0^* \cong \ell^1$, $(\ell^1)^* \cong \ell^\infty$ (@thm:bop-dual-ell1) và $(\ell^p)^* \cong \ell^q$ với $1 < p < \infty$ (@thm:bop-dual-ellp). Một phiếm hàm $\varphi_a$ trên $c_0$ đạt chuẩn của nó chỉ khi $a$ có hữu hạn số hạng khác $0$ (@exr:bop-dual-c0-attain).
- Đối ngẫu của $C(K)$ là không gian các độ đo Radon có dấu với chuẩn biến phân toàn phần (@sec:bop-measures). Trên $C[a, b]$ một phiếm hàm là một tích phân Stieltjes, và chuẩn của nó là biến phân của hàm tích phân theo (@ex:bop-variation). Đối ngẫu của $C[0, 1]$ không khả li.
- Hạt nhân của một toán tử bị chặn là đóng, còn ảnh của nó không nhất thiết đóng. Ảnh của $V$ trù mật và không đóng (@prop:bop-volterra-range), nên bài toán $V f = u$ đặt không chỉnh. Một toán tử bị chặn dưới trên một không gian Banach có ảnh đóng (@thm:bop-closed-range).
- Một đẳng cấu đẳng cự là một song ánh tuyến tính bảo toàn chuẩn (@def:bop-isometric-iso), và $\ell^2 \cong L^2[0, 1]$ (@ex:bop-ell2-l2). Trong hữu hạn chiều, một ánh xạ tuyến tính bảo toàn chuẩn là toàn ánh, và phép dịch phải cho thấy điều này sai trong $\ell^2$ (@prop:bop-shift-isometry). Một toán tử unita trên một không gian Hilbert là một đẳng cấu đẳng cự lên chính nó (@ex:bop-unitary).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B(X, Y)$ | không gian các ánh xạ tuyến tính bị chặn từ $X$ vào $Y$, với chuẩn toán tử; $B(X) = B(X, X)$ | @sec:bop-examples |
| $T_k$ | toán tử tích phân với nhân $k$ | @sec:bop-examples |
| $V$ | toán tử Volterra, $V f(x)$ là tích phân của $f$ từ 0 đến $x$ | @sec:bop-examples |
| $K$ | toán tử của sợi dây trên $L^2[0, 1]$, với nhân $\min(x, y) - xy$ | @sec:bop-examples |
| $S$ | phép dịch phải trên một không gian dãy | @sec:bop-examples |
| $S^*$ | phép dịch trái trên một không gian dãy, toán tử liên hợp của phép dịch phải $S$ | @sec:bop-examples |
| $M_g$ | toán tử nhân $f \mapsto gf$ trên $L^2[0, 1]$; $M$ là $M_g$ với $g(x) = x$ | @sec:bop-examples |
| $X^*$ | đối ngẫu của một không gian định chuẩn $X$, không gian các phiếm hàm tuyến tính bị chặn của nó | @sec:bop-dual |
| $\varphi_b$ | phiếm hàm $x \mapsto \sum_k b_k x_k$ trên một không gian dãy | @sec:bop-dual |
| $X \cong Y$ | $X$ và $Y$ đẳng cự đẳng cấu | @sec:bop-isometry |
