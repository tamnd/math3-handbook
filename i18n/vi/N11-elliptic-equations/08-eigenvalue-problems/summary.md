---
title: "Tóm tắt"
source: content/N11-elliptic-equations/08-eigenvalue-problems/summary.md
source_hash: "5916475b"
translator: agent
reviewed_by: ""
---

- Một toán tử đối xứng $-\operatorname{div}(A \nabla u) + cu = \lambda \rho u$ với các hệ số bị chặn và đo được có một hệ hàm riêng đầy đủ, và $\lambda_k \to \infty$ (@thm:eei-spectrum). Công thức min-max so sánh hai bài toán: độ cứng lớn hơn hoặc miền nhỏ hơn cho âm cao hơn, khối lượng lớn hơn cho âm trầm hơn (@cor:eei-monotone).
- Với dữ liệu trơn và biên trơn, các hàm riêng trơn trên $\bar U$ (@prop:eei-regularity).
- Các trị riêng Neumann bắt đầu với $\mu_1 = 0$, và $\mu_2^{-1/2}$ là hằng số tốt nhất trong bất đẳng thức Poincaré-Wirtinger (@prop:eei-neumann). Chúng không đơn điệu theo miền (@ex:eei-rectangles).
- Một toán tử có dòng trôi có một trị riêng thực $\lambda_1$ với một hàm riêng dương. Trị riêng này là đơn, và mọi trị riêng khác có phần thực lớn hơn (@thm:eei-principal). Nguyên lý cực đại đúng khi và chỉ khi $\lambda_1 > 0$ (@thm:eei-maximum). Mỗi hàm dương $w$ cho ta cận dưới $\inf \frac{Lw}{w} \le \lambda_1$ (@cor:eei-min-max).
- Một hàm riêng của $-\Delta$ ứng với $\lambda_k$ có nhiều nhất $k$ miền nút (@thm:eei-courant).
- Khi biên chuyển động với vận tốc $V$, một trị riêng đơn thay đổi với tốc độ $-\int_{\partial U} (\partial_\nu \varphi)^2 \, V \cdot \nu \, dS$ (@prop:eei-hadamard). Trong các miền có diện tích cho trước, đĩa có $\lambda_1$ nhỏ nhất (chỉ phát biểu, không chứng minh, trong @eq:eei-faber-krahn).
- Với $2 < p < 2^*$, phương trình $-\Delta u = |u|^{p-2} u$ có một nghiệm dương có năng lượng nhỏ nhất (@thm:eei-ground-state). Với $p \ge 2^*$, một miền có hình sao không có nghiệm dương nào (@thm:eei-pohozaev).
- Một nghiệm của $-\Delta u = f(u)$ là ổn định nếu năng lượng có đạo hàm cấp hai $\ge 0$ theo mọi hướng (@def:eei-stable). Một nghiệm dương $v$ của $-\Delta v \ge f'(u) v$ chứng minh điều đó (@prop:eei-positive-stable).
- Trong mặt phẳng, mỗi nghiệm bị chặn của $-\Delta u = u - u^3$ với $\partial_y u > 0$ là biên dạng $\tanh \frac{s}{\sqrt2}$ theo một hướng (@thm:eei-de-giorgi-plane).
- Phép lặp nghịch đảo cho ta các cận trên và cận dưới của $\lambda_1$ của một ma trận ở mỗi bước, không cần tính đối xứng (@alg:eei-principal). Các miền nút được đếm bằng một phép duyệt qua lưới (@alg:eei-nodal).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho$ | mật độ của một màng, một hàm nằm giữa hai cận dương | @sec:eei-opening |
| $a(u, v)$ | dạng song tuyến tính của một toán tử eliptic, viết là a(u, v) | @sec:eei-symmetric |
| $\langle u, v \rangle_\rho$ | tích phân của tích hai hàm với mật độ rho | @sec:eei-symmetric |
| $\lambda_k$ | trị riêng thứ k của một toán tử eliptic đối xứng, theo thứ tự tăng, có lặp lại, viết là \lambda_k | @sec:eei-symmetric |
| $\varphi_k$ | một hàm riêng ứng với trị riêng thứ k, viết là \varphi_k | @sec:eei-symmetric |
| $\mu_k$ | trị riêng Neumann thứ k, theo thứ tự tăng, có lặp lại, viết là \mu_k | @sec:eei-neumann |
| $\psi_k$ | một hàm riêng ứng với trị riêng Neumann thứ k, viết là \psi_k | @sec:eei-neumann |
| $\lambda_1(L)$ | trị riêng chính của một toán tử eliptic L, viết là \lambda_1(L) | @sec:eei-principal |
| $\Phi_t$ | ánh xạ đưa mỗi điểm x tới x + tV(x) | @sec:eei-shape |
| $U_t$ | ảnh của miền U qua ánh xạ đưa mỗi điểm x tới x + tV(x) | @sec:eei-shape |
| $2^*$ | số mũ Sobolev 2n/(n - 2) của số mũ 2, bằng vô cực với n không vượt quá 2 | @sec:eei-ground-state |
| $J(w)$ | năng lượng có các điểm tới hạn là các nghiệm của phương trình với lũy thừa p - 1, viết là J(w) | @sec:eei-ground-state |
| $E(u)$ | năng lượng của phương trình Allen-Cahn, viết là E(u) | @sec:eei-stable |
