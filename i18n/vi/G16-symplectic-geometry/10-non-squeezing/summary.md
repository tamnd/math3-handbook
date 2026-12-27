---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/10-non-squeezing/summary.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

- Một phép nhúng symplectic là một ánh xạ trơn đơn ánh với $\varphi^*\omega = \omega_0$ giữa các tập có cùng số chiều (@def:nsqz-embedding).
- Nếu $B^{2n}(r)$ có một phép nhúng symplectic vào $Z(R)$, thì $r \le R$ (@thm:nsqz-gromov). Vậy hình chiếu của một hình cầu đã bị dời không đặt vừa vào đĩa nào nhỏ hơn (@cor:nsqz-shadow), và các hình trụ có bán kính khác nhau không vi phôi symplectic với nhau (@cor:nsqz-cylinders).
- Các ánh xạ chỉ giữ nguyên thể tích có thể nén, và các ánh xạ symplectic cũng vậy khi hình trụ dựng trên một mặt phẳng có $\omega_0 = 0$ (@prop:nsqz-flexible).
- Chứng minh của Gromov cho một mặt cầu chỉnh hình có diện tích $\pi R^2 + \varepsilon$ đi qua tâm của hình cầu (@sec:nsqz-curves).
- Một hàm có giá compact nằm trong $Z(1)$, đạt giá trị lớn nhất $m > \pi$ trên một tập mở, với $0 \le H \le m$, có một quỹ đạo có chu kỳ $1$ không là hằng (@thm:nsqz-periodic). Trên một hình cầu với $\pi r^2 > \pi$ có một hàm không có quỹ đạo như vậy, và điều này cho định lý (@prop:nsqz-periodic-implies).
- Các quỹ đạo có chu kỳ $1$ là các điểm tới hạn của tác dụng. Trên các tổng Fourier, phần bậc hai của nó là $\pi\sum_k k|x_k|^2$ (@lem:nsqz-action), và $\int|x|^4 \le (\sum_k k|x_k|^2)^2$ trên $E_N^+$ (@lem:nsqz-l4).
- Hàm đã mở rộng $K$ là $m - H$ ở bên trong và tăng như $(\pi + \varepsilon)q$ ở bên ngoài. Các quỹ đạo ở bên ngoài có tác dụng nhiều nhất là $0$ (@lem:nsqz-outside). Tác dụng ít nhất là $\beta > 0$ trên $\Gamma_N$ và nhiều nhất là $0$ trên $\partial\Sigma_N$ (@lem:nsqz-linking-values).
- Dòng gradient không thể kéo $\Sigma_N$ ra khỏi $\Gamma_N$ (@lem:nsqz-intersection). Vậy có các điểm tới hạn với giá trị nằm giữa $\beta$ và $\pi\rho^2$, với mỗi $N$ (@prop:nsqz-critical-points).
- Các điểm này có một giới hạn đều, và giới hạn đó là quỹ đạo cần tìm (@prop:nsqz-limit).
- Hai hình cầu rời nhau trong $B^{2n}(R)$ thỏa mãn $r_1^2 + r_2^2 \le R^2$ (@thm:nsqz-two-balls). Trong $B^4$, các phép xếp tốt nhất bởi $k$ hình cầu bằng nhau đã được biết với mỗi $k$ (@thm:nsqz-packing-numbers).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $E_N$ | các vòng $\sum_k x_ke^{-2\pi ikt}$ với $\lvert k\rvert \le N$ | @sec:nsqz-loops |
| $E_N^+$ | phần của $E_N$ với $k > 0$ | @sec:nsqz-loops |
| $E^0$ | các vòng hằng | @sec:nsqz-loops |
| $E_N^-$ | phần của $E_N$ với $k < 0$ | @sec:nsqz-loops |
| $P_N$ | phép chiếu các vòng liên tục lên $E_N$ | @sec:nsqz-loops |
| $\lVert . \rVert_2$ | chuẩn theo tích phân của $\lvert x\rvert^2$ | @sec:nsqz-loops |
| $\lVert . \rVert$ | chuẩn của một vòng với các trọng số $2\pi\lvert k\rvert$ | @sec:nsqz-loops |
| $\Phi$ | tác dụng $\int_x\lambda - \int K(x)$ của một vòng $x$ | @sec:nsqz-loops |
| $\Phi_N$ | hạn chế của $\Phi$ lên $E_N$ | @sec:nsqz-loops |
| $q$ | dạng toàn phương $\lvert z_1\rvert^2 + M^{-2}\sum_{j \ge 2}\lvert z_j\rvert^2$ | @sec:nsqz-extension |
| $K$ | hàm $m - H$ bên trong $\{ q < 1 \}$ và $f(q)$ bên ngoài | @sec:nsqz-extension |
| $\Gamma_N$ | mặt cầu nhỏ trong $E_N^+$ | @sec:nsqz-extension |
| $\Sigma_N$ | nửa hình cầu lớn | @sec:nsqz-extension |
| $\beta$ | cận dưới của $\Phi$ trên $\Gamma_N$ | @sec:nsqz-extension |
| $\rho$ | kích thước của $\Sigma_N$ | @sec:nsqz-extension |
| $\kappa$ | khoảng cách từ các tần số ở vô cực đến cộng hưởng | @sec:nsqz-linking |
