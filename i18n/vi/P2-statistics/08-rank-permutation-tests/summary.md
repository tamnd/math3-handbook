---
title: Tóm tắt
source: content/P2-statistics/08-rank-permutation-tests/summary.md
source_hash: "17520ef4"
translator: agent
reviewed_by: ""
---

- Các biến là hoán đổi được khi mọi cách sắp xếp lại đều có cùng phân phối (@def:perm-exchangeable). Một mẫu i.i.d. là hoán đổi được, và với một phân phối liên tục, các hạng của nó có phân phối đều trên $n!$ hoán vị (@thm:perm-ranks-uniform). Vì vậy phân phối dưới giả thuyết không của một thống kê hạng là như nhau với mọi phân phối liên tục (@def:perm-rank).
- Kiểm định dấu đếm các giá trị lớn hơn $m_0$, đại lượng này có phân phối $\operatorname{Bin}(n, \frac12)$ dưới $H_0$ (@def:perm-sign-test). Nó chỉ cần một trung vị, và các thống kê thứ tự cho một khoảng tin cậy cho trung vị với độ tin cậy nhị thức chính xác (@prop:perm-sign-interval). Một phân phối rời rạc dưới giả thuyết không chỉ cho phép ít mức (@pit:perm-discrete-level).
- Thống kê hạng có dấu $W^+$ cộng các hạng của các độ lớn $|X_i|$ trên những $X_i$ dương (@def:perm-signed-rank). Với một phân phối đối xứng quanh 0, hàm sinh của nó là $2^{-n} \prod_k (1 + z^k)$ (@thm:perm-signed-rank-null), với trung bình $\frac{n(n+1)}{4}$ và phương sai $\frac{n(n+1)(2n+1)}{24}$ (@prop:perm-signed-rank-moments). Ước lượng Hodges-Lehmann là trung vị của các trung bình Walsh (@def:perm-hodges-lehmann).
- Thống kê tổng hạng $W$ cộng các hạng của một mẫu trong mẫu gộp, và $W = U + \frac{n(n+1)}{2}$ với $U$ là số cặp $X_i < Y_j$ (@def:perm-rank-sum, @prop:perm-u-pairs). Phân phối dưới giả thuyết không của nó đến từ một hệ thức truy hồi (@alg:perm-rank-sum-null), với trung bình $\frac{n(N+1)}{2}$ và phương sai $\frac{mn(N+1)}{12}$ (@prop:perm-rank-sum-moments).
- Một kiểm định hoán vị so sánh thống kê với các giá trị của nó trên mọi cách sắp xếp lại dữ liệu (@def:perm-permutation-test). Nó có mức chính xác khi dữ liệu hoán đổi được dưới $H_0$ (@thm:perm-exact-level). Giá trị p Monte Carlo $\frac{1 + \#\{b : T_b \ge t\}}{B + 1}$ giữ được mức với mọi $B$ (@alg:perm-monte-carlo, @prop:perm-monte-carlo-valid). Độ phân tán khác nhau phá vỡ tính hoán đổi được (@pit:perm-unequal-spread).
- Thống kê Kruskal-Wallis $H$ so sánh các hạng trung bình của $k$ nhóm và gần $\chi^2_{k-1}$ dưới $H_0$ (@def:perm-kruskal-wallis, @prop:perm-kruskal-wallis-limit). Hệ số $\rho_s$ của Spearman và $\tau$ của Kendall đo một quan hệ đơn điệu (@def:perm-spearman, @eq:perm-spearman-d), và hoán vị một tọa độ cho ta một kiểm định tính độc lập.
- Thống kê Kolmogorov-Smirnov $D_n$ là khoảng cách lớn nhất giữa $F_n$ và $F_0$ (@def:perm-ks). Phân phối dưới giả thuyết không của nó không phụ thuộc vào $F_0$ liên tục (@thm:perm-ks-distribution-free), và $\sqrt n \, D_n$ hội tụ về phân phối Kolmogorov (@eq:perm-kolmogorov). Các tham số được ước lượng làm thay đổi phân phối này (@pit:perm-ks-estimated). Thống kê hai mẫu $D_{m,n}$ là một thống kê hạng.
- Hiệu quả tương đối tiệm cận là giới hạn của tỉ số các cỡ mẫu mà hai kiểm định cần để đạt cùng một lực (@def:perm-are). Kiểm định dấu có $\frac{2}{\pi} = 0.637$ với dữ liệu chuẩn (@prop:perm-are-sign), và kiểm định Wilcoxon có $\frac{3}{\pi} = 0.955$ (@eq:perm-are-wilcoxon). Kiểm định Wilcoxon không bao giờ xuống dưới $0.864$ (@thm:perm-hodges-lehmann-bound) và thắng khi phân phối có đuôi nặng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W^{+}$ | thống kê hạng có dấu, tổng các hạng của các độ lớn $\lvert X_i \rvert$ trên những $X_i$ dương | @sec:perm-signed-rank |
| $\rho_{s}$ | hệ số tương quan hạng Spearman, hệ số tương quan của các hạng của hai tọa độ | @sec:perm-kruskal |
| $D_{m,n}$ | thống kê Kolmogorov-Smirnov hai mẫu, khoảng cách lớn nhất giữa hai hàm phân phối thực nghiệm | @sec:perm-ks |
