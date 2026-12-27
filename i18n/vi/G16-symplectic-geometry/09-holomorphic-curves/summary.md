---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/09-holomorphic-curves/summary.md
source_hash: "96fbcf4c"
translator: agent
reviewed_by: ""
---

- Trên mỗi đa tạp symplectic, các cấu trúc hầu phức tương thích tạo thành một tập co rút được và khác rỗng. Một cấu trúc tương thích ở gần một tập đóng mở rộng được (@thm:jhol-compatible).
- Số $c_1(u)$ của một mặt cầu là chỉ số của một vòng trong $\operatorname{Sp}(2n)$. Nó chỉ phụ thuộc vào lớp đồng luân (@prop:jhol-chern-number). Nó là $2$ với $S^2$ và $n + 1$ với một đường thẳng trong $\mathbb{C}P^n$.
- Nếu $J$ đến từ các bản đồ phức thì $N_J = 0$ (@prop:jhol-nijenhuis). Chiều ngược lại là định lý được phát biểu của Newlander và Nirenberg. Không phải mỗi đa tạp symplectic đều là một đa tạp Kähler (@def:jhol-kahler).
- Một đường cong $J$-chỉnh hình thỏa mãn $du \circ j = J \circ du$, tức là $u_t = J(u)u_s$. Năng lượng của nó là $\int u^*\omega$ (@prop:jhol-energy). Một đường cong đóng liên thông có $\int u^*\omega = 0$ là hằng (@cor:jhol-constant).
- Bất đẳng thức Wirtinger $|\omega(v, w)| \le |v \wedge w|$ (@lem:jhol-wirtinger) cho thấy một đường cong chỉnh hình có diện tích nhỏ nhất trong số các ánh xạ so sánh của nó (@thm:jhol-minimal).
- Một đường cong chỉnh hình khác hằng, là ánh xạ riêng vào một hình cầu bán kính $r$ trong $\mathbb{C}^n$ và đi qua tâm của hình cầu đó, có diện tích ít nhất là $\pi r^2$ (@thm:jhol-monotonicity).
- Đúng một đường thẳng đi qua hai điểm của $\mathbb{C}P^n$ (@prop:jhol-lines). Với một cấu trúc tích trên $S^2 \times T$, các mặt cầu thuộc lớp của thớ là các thớ (@prop:jhol-product-spheres).
- Một dãy mặt cầu có thể mất năng lượng tại một điểm, và một thang đo mới cho thấy một bong bóng ở đó (@prop:jhol-conics). Theo định lý được phát biểu của Gromov, không có gì khác bị hỏng (@thm:jhol-gromov-compactness). Trong một lớp có diện tích dương nhỏ nhất, không có bong bóng nào hình thành (@cor:jhol-no-bubble).
- Với mỗi $J$ tương thích trên $S^2 \times T$, có một $J$-mặt cầu thuộc lớp của thớ đi qua mỗi điểm, được phát biểu (@thm:jhol-spheres-exist).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $J$ | một cấu trúc hầu phức, một trường các ánh xạ có $J_x^2 = -1$ | @sec:jhol-compatible |
| $g_J$ | mêtric $\omega(v, Jw)$ của một cấu trúc tương thích $J$ | @sec:jhol-compatible |
| $\mathcal{J}(M, \omega)$ | tập các cấu trúc hầu phức trên $M$ tương thích với $\omega$ | @sec:jhol-compatible |
| $\mathcal{J}_\tau(M, \omega)$ | tập các cấu trúc hầu phức trên $M$ mà $\omega$ thuần hóa | @sec:jhol-compatible |
| $c_1(u)$, $c_1(A)$ | số Chern thứ nhất của một mặt cầu $u$ hoặc của lớp $A$ của nó | @sec:jhol-compatible |
| $N_J$ | tensor Nijenhuis của $J$ | @sec:jhol-integrable |
| $j$ | cấu trúc hầu phức của một mặt Riemann | @sec:jhol-equation |
| $E(u)$ | năng lượng của một ánh xạ $u$, một nửa tích phân của $\lvert du\rvert^2$ | @sec:jhol-equation |
| $\lvert v \wedge w\rvert$ | diện tích của hình bình hành dựng trên hai vectơ | @sec:jhol-minimal |
| $\mathcal{M}(A, J)$ | các $J$-mặt cầu thuộc lớp $A$ với một điểm đánh dấu, sai khác cách tham số hóa | @sec:jhol-moduli |
| $\operatorname{ev}$ | ánh xạ đưa một mặt cầu với một điểm đánh dấu đến ảnh của điểm này | @sec:jhol-moduli |
