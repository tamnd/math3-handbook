---
title: "Tóm tắt"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/summary.md
source_hash: "189b9aaf"
translator: agent
reviewed_by: ""
---


- Không gian tiếp xúc $T_pX$ là tập các vectơ bị mọi phần tuyến tính của các phương trình trong $I(X)$ triệt tiêu tại $p$ (@def:tspc-tangent). Các đa thức chỉ có tập không điểm là $X$ thì chưa đủ (@pit:tspc-generators).
- $T_pX$ là không gian đối ngẫu của $\mathfrak{m}_p/\mathfrak{m}_p^2$ và là không gian các phép đạo hàm tại $p$, vậy nó không phụ thuộc vào một phép nhúng (@thm:tspc-cotangent). Luôn có $\dim T_pX \ge \dim_p X$.
- Một cấu xạ có vi phân $d_p\varphi$, cho bởi ma trận Jacobi, với quy tắc dây chuyền (@prop:tspc-chain). Không gian tiếp xúc của một thớ nằm trong hạt nhân của nó và có thể nhỏ hơn (@prop:tspc-fibre).
- Một điểm là trơn nếu $\dim T_pX = \dim_p X$. Khi đó nó nằm trên một thành phần (@prop:tspc-one-component). Các điểm trơn là một tập mở và trù mật, trong mọi đặc số (@thm:tspc-smooth-dense).
- Tại một điểm trơn $r$ tham số địa phương cho một chuỗi Taylor của mỗi hàm (@prop:tspc-power-series). Một giao hoành là trơn và có số chiều như chờ đợi (@prop:tspc-transversal).
- Trong $\mathbb{P}^n$ các đạo hàm của các dạng xác định không gian tiếp xúc xạ ảnh (@def:tspc-projective). Nếu đặc số chia hết bậc thì một không điểm chung của các đạo hàm không nhất thiết nằm trên siêu mặt (@pit:tspc-euler).
- Một thiết diện siêu phẳng tổng quát của một đa tạp xạ ảnh trơn là trơn (@thm:tspc-bertini). Các dạng kỳ dị bậc $d \ge 2$ là một siêu mặt trong không gian của mọi dạng (@prop:tspc-general-hypersurface).
- Đối ngẫu của đường conic có ma trận $A$ có ma trận $A^{-1}$, nếu đặc số khác $2$ (@prop:tspc-dual-conic). Trong đặc số $2$ mọi tiếp tuyến của một đường conic trơn đều đi qua một điểm.
- Trong đặc số $0$ thớ tổng quát của một cấu xạ trội từ một đa tạp đại số trơn là trơn (@thm:tspc-generic-smooth). Trong đặc số $p$ điều này sai (@ex:tspc-cusp-family).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_pX$ | không gian tiếp xúc của $X$ tại $p$ | @sec:tspc-tangent |
| $\dim_p X$ | số chiều lớn nhất của một thành phần của $X$ đi qua $p$ | @sec:tspc-tangent |
| $d_p\varphi$ | vi phân của cấu xạ $\varphi$ tại $p$ | @sec:tspc-differential |
| $\operatorname{Sing} X$ | tập các điểm kỳ dị của $X$ | @sec:tspc-smooth |
| $T(f)$ | chuỗi Taylor của hàm $f$ theo các tham số địa phương | @sec:tspc-parameters |
| $\mathbb{T}_pX$ | không gian tiếp xúc xạ ảnh của $X \subseteq \mathbb{P}^n$ tại $p$ | @sec:tspc-bertini |
| $\check{\mathbb{P}}^n$ | không gian xạ ảnh đối ngẫu, tức là không gian các siêu phẳng của $\mathbb{P}^n$ | @sec:tspc-bertini |
| $X^*$ | đa tạp đối ngẫu của $X$ | @sec:tspc-dual |
