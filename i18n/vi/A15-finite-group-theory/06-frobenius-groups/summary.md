---
title: "Tóm tắt"
source: content/A15-finite-group-theory/06-frobenius-groups/summary.md
source_hash: "fbfd7049"
translator: agent
reviewed_by: ""
---

- Một nhóm Frobenius có ba cách mô tả (@prop:frbg-descriptions). Nó có một nhóm con giao tầm thường $H = N_G(H)$. Nó là một nhóm bắc cầu mà trong đó chỉ 1 giữ cố định hai điểm. Nó là một tích nửa trực tiếp với một tác động không có điểm bất động.
- Nếu các liên hợp của $H$ chỉ giao với $H$ bên trong một nhóm con chuẩn tắc $M$ của $H$, thì $G$ có một nhóm con chuẩn tắc $N$ với $G = NH$ và $N \cap H = M$ (@thm:frbg-frobenius-wielandt).
- Các nhóm con Sylow của một phần bù là các nhóm cyclic hoặc quaternion suy rộng. Nếu $|H|$ chẵn, phép liên hợp bởi phần tử cấp 2 biến mỗi phần tử của $N$ thành nghịch đảo của nó, và $N$ là abel (@thm:frbg-complement-sylow, @prop:frbg-even).
- Nếu $\alpha$ là một tự đẳng cấu không có điểm bất động của một nhóm hữu hạn, thì $x \mapsto x^{-1}\alpha(x)$ là song ánh, và $\alpha$ biến đúng một $p$-nhóm con Sylow thành chính nó (@prop:frbg-automorphism).
- Một nhóm hữu hạn có một tự đẳng cấu không có điểm bất động có cấp nguyên tố thì lũy linh. Vậy các hạt nhân Frobenius là lũy linh (@thm:frbg-thompson, @cor:frbg-kernel).
- Một nhóm hữu hạn 2-bắc cầu chính xác gồm các ánh xạ $x \mapsto x \circ a + b$ của một gần trường (@thm:frbg-sharply).
- Phép cảm sinh từ chuẩn hóa tử của một nhóm con TI $A$ giữ nguyên tích trong của các hàm lớp bằng 0 ở ngoài $A^\#$. Điều này cho các đặc trưng ngoại lệ (@thm:frbg-isometry, @prop:frbg-exceptional).
- Để tìm hạt nhân của một nhóm hoán vị, ta chỉ cần một lớp kề cho mỗi phần tử sinh mới (@alg:frbg-kernel).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N$, $H$ | hạt nhân và một phần bù của một nhóm Frobenius | @sec:frbg-descriptions |
| $a \circ b$ | tích trong một gần trường | @sec:frbg-near-fields |
| $A^\#$ | tập các phần tử khác 1 của một nhóm con $A$ | @sec:frbg-exceptional |
| $\Theta_i$ | các đặc trưng ngoại lệ của $G$ | @sec:frbg-exceptional |
