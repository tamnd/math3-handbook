---
title: Tóm tắt
source: content/N7-functional-analysis/05-baire-at-work/summary.md
source_hash: "494bad25"
translator: agent
reviewed_by: ""
---

- Trên một không gian không đầy đủ, một họ các phiếm hàm bị chặn có thể có các giá trị bị chặn tại mỗi điểm nhưng có các chuẩn không bị chặn, như các tỉ sai phân trên các đa thức cho thấy (@prop:omap-polynomials). Trên một không gian Banach, nguyên lý bị chặn đều ngăn điều này (@sec:omap-examples).
- Các toán tử hội tụ mạnh nếu chúng hội tụ tại mỗi điểm (@def:omap-strong-convergence). Giữa các không gian Banach, điều này xảy ra khi và chỉ khi các chuẩn có một cận chung và các toán tử hội tụ trên một tập trù mật (@thm:omap-banach-steinhaus). Các tổng riêng Fourier có chuẩn $L_n \to \infty$ (@alg:omap-lebesgue). Các công thức cầu phương hội tụ với mỗi hàm liên tục khi và chỉ khi các tổng $\sum_j |w_{n, j}|$ có một cận chung và các công thức hội tụ trên các đa thức (@prop:omap-quadrature), và các công thức Newton-Cotes đóng không qua được phép thử này (@alg:omap-weights). Một tập bị chặn yếu nằm trong một hình cầu (@prop:omap-weakly-bounded), và một ánh xạ song tuyến tính liên tục theo từng biến trên một không gian Banach thì liên tục (@prop:omap-bilinear).
- Một toán tử bị chặn từ một không gian Banach lên một không gian Banach biến các tập mở thành các tập mở (@thm:omap-open-mapping). Chứng minh dùng định lý Baire để tìm một hình cầu trong bao đóng của $T(B_X)$, và dùng phép xấp xỉ liên tiếp để bỏ bao đóng.
- Một song ánh bị chặn giữa các không gian Banach có nghịch đảo bị chặn, và một toán tử đơn ánh $T$ có ảnh đóng thỏa mãn $\lVert T x \rVert \ge c \lVert x \rVert$ với một $c > 0$ nào đó (@thm:omap-bounded-inverse). Nếu một trong hai chuẩn đầy đủ nhỏ hơn hoặc bằng một hằng số nhân với chuẩn kia, thì hai chuẩn tương đương (@prop:omap-equivalent-norms). Ánh xạ Fourier từ $L^1[-\pi, \pi]$ vào $c_0$ là đơn ánh nhưng không là toàn ánh (@prop:omap-fourier-not-onto). Mỗi không gian Banach khả li là một thương của $\ell^1$ (@prop:omap-quotient-ell1).
- Một toán tử đóng là một toán tử trên một miền xác định có đồ thị là một tập đóng (@def:omap-closed-operator). Một toán tử đóng trên toàn bộ một không gian Banach là một toán tử bị chặn (@thm:omap-closed-graph). Đạo hàm trên $C^1[0, 1]$ là một toán tử đóng nhưng không bị chặn (@prop:omap-derivative-closed). Một toán tử đối xứng trên toàn bộ một không gian Hilbert là một toán tử bị chặn (@thm:omap-hellinger-toeplitz).
- Một phép chiếu có ảnh đóng và hạt nhân đóng là một toán tử bị chặn, nên một không gian con đóng có một phần bù đóng khi và chỉ khi nó là ảnh của một phép chiếu bị chặn (@thm:omap-complemented). Mỗi không gian con đóng của một không gian Hilbert có một phần bù đóng, còn $c_0$ không có phần bù đóng nào trong $\ell^\infty$ (@sec:omap-complemented).
- Trong định lý hàm ngược, chỉ cần đạo hàm là song ánh (@cor:omap-inverse-function). Với $u + V(u^2) = g$ trên $C[0, 1]$, mỗi đạo hàm là một song ánh, và phương pháp Newton hội tụ bậc hai (@alg:omap-newton).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B_X$ | hình cầu đơn vị mở của $X$ | @sec:omap-open-mapping |
| $L_n$ | hằng số Lebesgue, chuẩn của tổng riêng Fourier thứ $n$ | @sec:omap-banach-steinhaus |
| $C_{2\pi}$ | các hàm liên tục trên $[-\pi, \pi]$ với $f(-\pi) = f(\pi)$ | @sec:omap-banach-steinhaus |
| $\operatorname{dom} T$ | miền xác định của một toán tử $T$ | @sec:omap-closed-graph |
| $\Gamma_T$ | đồ thị của $T$ trong $X \times Y$ | @sec:omap-closed-graph |
