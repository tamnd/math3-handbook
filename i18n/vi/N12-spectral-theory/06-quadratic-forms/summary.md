---
title: "Tóm tắt"
source: content/N12-spectral-theory/06-quadratic-forms/summary.md
source_hash: "fe7cea61"
translator: agent
reviewed_by: ""
---

- Trên hình chữ L, các hàm riêng Dirichlet có dáng điệu như $r^{2/3} \sin \frac{2\theta}3$ tại góc lõm: không nằm trong $H^2$, nhưng có năng lượng hữu hạn (@sec:qfrm-opening).
- Một dạng bị chặn dưới là đóng nếu miền xác định của nó đầy đủ theo chuẩn của dạng (@def:qfrm-closed), tức là nếu nó nửa liên tục dưới (@prop:qfrm-lower-semicontinuous). Dạng $|u(0)|^2$ không đóng hóa được trong $L^2(\mathbb{R})$ (@ex:qfrm-point-form).
- Một dạng đóng $q \ge m$ là dạng của đúng một toán tử tự liên hợp $A \ge m$, và $Q(q) = D((A - m)^{1/2})$ (@thm:qfrm-representation).
- Mở rộng Friedrichs $A_F$ của một toán tử đối xứng $S \ge m$ là toán tử của $\bar q_S$. Nó có cùng cận dưới, và là mở rộng tự liên hợp duy nhất có miền xác định chứa trong $Q(\bar q_S)$ (@thm:qfrm-friedrichs).
- Toán tử Laplace Dirichlet $-\Delta_U$ là mở rộng Friedrichs của $-\Delta$ trên $C_c^\infty(U)$ (@def:qfrm-dirichlet-laplacian). Với $U$ bị chặn, nó có giải thức compact (@thm:qfrm-dirichlet-compact), và $\lambda_1$ giảm khi $U$ lớn lên (@prop:qfrm-domain-inclusion).
- Toán tử $e^{-tA}$ bảo toàn các hàm dương khi và chỉ khi $q(|u|) \le q(u)$ (@thm:qfrm-beurling-deny), và $|e^{t\Delta_U} f| \le e^{t\Delta_V} |f| \le K_t * |f|$ với $U \subset V$ (@prop:qfrm-domination).
- Các dạng Dirichlet, Neumann và Robin cho ba toán tử, hai toán tử sau với các điều kiện tự nhiên (@ex:qfrm-interval-forms). Mở rộng Krein là mở rộng không âm nhỏ nhất (@thm:qfrm-krein).
- Phần tử hữu hạn cho các cận trên giảm dần (@alg:qfrm-fem-eigen); trên hình chữ L, góc lõm làm tốc độ giảm còn $\frac43$.
- Trong N11, $Q_U = H_0^1(U)$, và với các biên tốt $D(-\Delta_U) = H^2(U) \cap H_0^1(U)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Q(q)$ | miền xác định của một dạng $q$ | @sec:qfrm-forms |
| $q(u)$ | giá trị $q(u, u)$ | @sec:qfrm-forms |
| $\lVert u \rVert_q$ | chuẩn của dạng | @sec:qfrm-forms |
| $q_S$ | dạng của một toán tử bị chặn một phía $S$ | @sec:qfrm-forms |
| $\bar q$ | bao đóng của một dạng đóng hóa được $q$ | @sec:qfrm-forms |
| $A_F$ | mở rộng Friedrichs | @sec:qfrm-friedrichs |
| $-\Delta_U$ | toán tử Laplace Dirichlet của $U$ | @sec:qfrm-dirichlet |
| $Q_U$ | miền xác định của dạng của toán tử Laplace Dirichlet | @sec:qfrm-dirichlet |
| $q_U$ | dạng của toán tử Laplace Dirichlet | @sec:qfrm-dirichlet |
| $-\Delta_R^N$ | toán tử Laplace Neumann của một hình hộp $R$ | @sec:qfrm-dirichlet |
| $q_D$ | dạng Dirichlet trên (0, 1) | @sec:qfrm-extensions |
| $q_N$ | dạng Neumann trên (0, 1) | @sec:qfrm-extensions |
| $q_h$ | dạng Robin trên (0, 1) | @sec:qfrm-extensions |
| $A_K$ | mở rộng Krein | @sec:qfrm-extensions |
| $V_\ell$ | các hàm tuyến tính từng mảnh trên một lưới có bước $\ell$ | @sec:qfrm-computing |
| $\lambda_\ell$ | trị riêng phần tử hữu hạn trên lưới đó | @sec:qfrm-computing |
