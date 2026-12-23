---
title: "Tóm tắt"
source: content/G5-algebraic-topology/08-cellular-homology/summary.md
source_hash: "215e81c3"
translator: agent
reviewed_by: ""
---

- Khối hai mươi mặt cần $62$ đơn hình cho $S^2$, còn một cấu trúc CW chỉ cần hai ô. Đồng điều tế bào có một phần tử sinh cho mỗi ô. Với mặt phẳng xạ ảnh và mặt xuyến, biên của ô $2$ chiều đếm số lần vòng dán của nó chạy qua mỗi cạnh (@sec:cell-examples).
- Bậc của một ánh xạ $f \colon S^n \to S^n$ là số nguyên mà $f_*$ nhân với nó trên $H_n(S^n)$. Bậc có tính nhân và là một bất biến đồng luân, nó không đổi qua phép treo, và một phép đối xứng qua siêu phẳng có bậc $-1$ (@def:cell-degree, @thm:cell-degree-properties).
- Ánh xạ xuyên tâm đối của $S^n$ có bậc $(-1)^{n+1}$, và một ánh xạ không có điểm bất động thì đồng luân với nó. Vậy $S^n$ có một trường vectơ tiếp xúc không có không điểm đúng khi $n$ lẻ. Bậc là tổng các bậc địa phương tại các điểm của một nghịch ảnh hữu hạn (@prop:cell-antipodal, @prop:cell-hairy-ball, @def:cell-local-degree, @lem:cell-local-sum).
- Cặp $(X^k, X^{k-1})$ chỉ có đồng điều ở bậc $k$, tự do trên các ô $k$ chiều. Các ánh xạ nối của các cặp này tạo thành phức xích tế bào, và đồng điều của nó là đồng điều kỳ dị của $X$ (@lem:cell-skeleta, @def:cell-cellular-complex, @thm:cell-cellular-singular).
- Hệ số của ô $e_\beta$ trong $d_k(e_\alpha)$ là bậc của ánh xạ dán của $e_\alpha$ hợp với phép co về mặt cầu $X^{k-1} / (X^{k-1} \setminus e_\beta)$ (@thm:cell-boundary-formula).
- Biên tế bào của $\mathbb{R}P^n$ lần lượt là $0$ và $\pm 2$, nên $H_k(\mathbb{R}P^n)$ là $\mathbb{Z}/2$ với $k < n$ lẻ. Mọi biên của $\mathbb{C}P^n$ đều bằng $0$. Một mặt đóng nhận đồng điều của nó từ các chữ cái xoắn trong từ của nó (@prop:cell-rpn, @prop:cell-cpn, @alg:cell-projective, @prop:cell-surfaces).
- Đặc trưng Euler của một phức CW hữu hạn là tổng đan dấu số các ô. Nó bằng tổng đan dấu các số Betti, nên nó không phụ thuộc vào các ô, và nó cho công thức $V - E + F = 2$ của Euler (@def:cell-euler, @thm:cell-euler-invariance, @alg:cell-euler, @cor:cell-euler-polyhedra).
- Một phép phủ $k$ lá của một phức CW hữu hạn nhân đặc trưng Euler với $k$. Điều này hạn chế các phép phủ giữa các mặt và cho hạng của các nhóm con có chỉ số hữu hạn của một nhóm tự do (@prop:cell-covering-euler).
- Mỗi ánh xạ giữa các phức CW đồng luân với một ánh xạ tế bào, tức ánh xạ gửi mỗi khung vào khung có cùng số chiều. Vậy mỗi ánh xạ $S^k \to S^n$ với $k < n$ đồng luân với một ánh xạ hằng (@def:cell-cellular-map, @thm:cell-approximation, @cor:cell-spheres-homotopy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\deg(f)$ | bậc của một ánh xạ $f$ giữa các mặt cầu hoặc giữa các mặt định hướng đóng, số nguyên với $f_*[X] = \deg(f) [Y]$ | @sec:cell-degree |
| $\deg f \vert_x$ | bậc địa phương của một ánh xạ $f$ tại một điểm cô lập $x$ của nghịch ảnh của một điểm | @sec:cell-degree |
| $C^{\mathrm{CW}}_n(X)$ | nhóm các xích tế bào $n$ chiều của một phức CW $X$, $H_n(X^n, X^{n-1})$ | @sec:cell-cellular |
| $H^{\mathrm{CW}}_n(X)$ | nhóm đồng điều tế bào thứ $n$ của một phức CW $X$ | @sec:cell-cellular |
| $\chi(X)$ | đặc trưng Euler của một phức CW hữu hạn, tổng đan dấu số các ô | @sec:cell-euler |
