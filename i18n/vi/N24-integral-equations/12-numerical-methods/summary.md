---
title: "Tóm tắt"
source: content/N24-integral-equations/12-numerical-methods/summary.md
source_hash: "e396033d"
translator: agent
reviewed_by: ""
---

- Phương pháp Nyström thay tích phân trong $u = g + Ku$ bằng một công thức cầu phương với các nút $x_j$ và các trọng số $w_j$. Phương trình $u_n = g + K_n u_n$ đối với một hàm tương đương với một hệ tuyến tính đối với các giá trị tại các nút, và chính phương trình này cho $u_n$ tại mọi điểm khác (@prop:nyst-system).
- Các toán tử $K_n$ không hội tụ đến $K$ theo chuẩn (@prop:nyst-no-norm). Nhưng chúng là compact chung, và $K_n u \to Ku$ với mỗi $u$ (@prop:nyst-collective). Vậy $\lVert (K_n - K) K_n \rVert \to 0$ (@lem:nyst-product).
- Nếu $I - K$ là đơn ánh, thì với $n$ đủ lớn, $I - K_n$ có toán tử ngược bị chặn, với một cận không phụ thuộc vào $n$. Sai số của nghiệm không vượt quá $C \lVert K_n u - Ku \rVert$, tức là sai số của công thức cầu phương trên một hàm duy nhất (@thm:nyst-anselone).
- Công thức hình thang cho sai số cỡ $h^2$, với một khai triển theo các lũy thừa của $h$, công thức Simpson cho $h^4$, và công thức Gauss cho $\rho^{-2n}$ khi các dữ kiện giải tích (@thm:nyst-rates). Các định thức của các ma trận tiến đến $D(\lambda)$ với tốc độ của công thức cầu phương (@thm:nyst-determinant).
- Trên một đường cong kín, các bước bằng nhau là công thức đơn giản tốt nhất. Với một hàm chỉnh hình trong dải $|\operatorname{Im} t| < a$, sai số không vượt quá $\frac{4\pi M}{e^{aN} - 1}$ (@thm:nyst-periodic). Vậy trong chương trình cho bài toán Dirichlet, số chữ số đúng tăng tỉ lệ với $N$ (@cor:nyst-closed-curve).
- Một nhân có lôgarit trên đường chéo được tách thành một lôgarit với các trọng số đặc biệt và một phần còn lại trơn (@prop:nyst-log-weights). Với các dữ kiện trơn, các sai số giảm nhanh hơn mọi lũy thừa của $\frac1n$, kể cả với phương trình Symm (@thm:nyst-log-convergence).
- Cầu phương theo tích xử lý nhân $(t - s)^{-\alpha}$ (@prop:nyst-product-integration). Các lưới mịn dần về phía $t = 0$ hoặc về phía một điểm gãy khôi phục toàn bộ tốc độ (@ex:nyst-graded, @ex:nyst-square).
- Ở khoảng cách $d$ đến đường tròn đơn vị, tổng thường có sai số vào khoảng $e^{-dN}$ (@prop:nyst-close-example). Với các đường cong khác, sai số vào khoảng $e^{-a'N}$ với độ rộng $a'$ của @eq:nyst-inner-width. Để khắc phục, ta trừ đi một hằng số, lấy thêm nút, hoặc dùng một khai triển địa phương quanh một tâm ở khoảng cách an toàn (@prop:nyst-local-expansion).
- Ở ngoài một hình tròn, thế vị của nhiều điện tích là một lôgarit ứng với toàn bộ điện tích cộng với một tổng ngắn các lũy thừa, với sai số không vượt quá $A c^{-p}$ khi $c \ge 2$ (@thm:nyst-multipole). Các phép dời tâm của những tổng này (@lem:nyst-translations) và một cây các hình vuông cho cả $N$ tổng trong $O \big( N (1 + \log \frac1\varepsilon) \big)$ phép toán nếu các điểm được rải đều (@thm:nyst-cost).
- Với các phép chiếu thỏa mãn $P_n v \to v$ và với $K$ compact, các chuẩn $\lVert (I - P_n) K \rVert$ tiến đến 0, và sai số của phương pháp có cỡ của $\lVert u - P_n u \rVert$ (@thm:nyst-projection).
- Với một phương trình loại hai, các phần dư của một phương pháp Krylov giảm nhanh hơn mọi cấp số nhân (@thm:nyst-krylov). Số bước trong các ví dụ của ta không tăng theo $N$ (@ex:nyst-steps).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K_n$ | toán tử $u \mapsto \sum_j w_j k(\cdot, x_j) u(x_j)$ của một công thức cầu phương | @sec:nyst-method |
| $L$ | toán tử ngược $(I - K)^{-1}$ trong các Mục 3 và 4, và tầng cuối cùng của cây trong Mục 8 | @sec:nyst-convergence |
| $\delta_n$ | số $\lVert L \rVert \, \lVert (K_n - K) K_n \rVert$ | @sec:nyst-convergence |
| $h$ | bước của công thức hình thang | @sec:nyst-rates |
| $D_n(\lambda)$ | định thức của ma trận $I - \lambda (w_j k(x_i, x_j))$ | @sec:nyst-rates |
| $T_N$ | công thức với $N$ bước bằng nhau trên $[0, 2\pi]$, viết là $T_N f$ | @sec:nyst-periodic |
| $a$, $a'$ | nửa độ rộng của một dải, đối với nhân và đối với thế vị tại một điểm | @sec:nyst-periodic |
| $\mathcal{T}_n$ | các đa thức lượng giác bậc $n$ không có $\sin nt$ | @sec:nyst-logarithm |
| $R_j(t)$ | các trọng số cho lôgarit | @sec:nyst-logarithm |
| $\Lambda$ | toán tử với nhân $-\frac{1}{4\pi} \log(4 \sin^2 \frac{t - s}{2})$ | @sec:nyst-logarithm |
| $\Pi_m$ | phép nội suy tuyến tính trên mỗi đoạn của một lưới | @sec:nyst-logarithm |
| $S_N(z)$ | tổng với $N$ bước bằng nhau cho một tích phân Cauchy | @sec:nyst-close |
| $a_l$ | các hệ số của một khai triển địa phương | @sec:nyst-close |
| $Q$, $a_k$ | tổng điện tích và các hệ số của một khai triển đa cực | @sec:nyst-multipole |
| $A$ | tổng $\sum_j \lvert q_j \rvert$ của các điện tích | @sec:nyst-multipole |
| $c$ | tỉ số giữa khoảng cách và bán kính, bằng $2\sqrt2 - 1$ đối với các hình vuông xa nhau | @sec:nyst-multipole |
| $P_n$ | một phép chiếu lên một không gian hữu hạn chiều | @sec:nyst-projection |
| $\mathcal{K}_m$ | không gian con Krylov, sinh bởi $g, Kg, \dots, K^{m-1} g$ | @sec:nyst-projection |
