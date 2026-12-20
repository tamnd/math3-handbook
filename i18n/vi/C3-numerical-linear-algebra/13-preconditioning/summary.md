---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/13-preconditioning/summary.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

- Một bộ tiền điều kiện $M$ làm cho $M^{-1} A$ gần ma trận đơn vị hơn với cái giá là một lần giải với $M$ mỗi bước. Trên bài toán mẫu $63 \times 63$, IC(0), MIC và SSOR giảm 118 bước CG xuống 51, 36 và 34.
- PCG cực tiểu hóa chuẩn năng lượng của sai số trên $\mathcal{K}_k(M^{-1} A, M^{-1} b)$, các phần dư của nó trực giao theo tích trong $M^{-1}$, và các hệ số của nó cho ma trận Lanczos của $\hat{A}$ (@prop:pcd-pcg).
- GMRES với tiền điều kiện trái, phải và tách tìm kiếm trên cùng một không gian và cực tiểu hóa $\lVert M^{-1} r \rVert$, $\lVert r \rVert$ và $\lVert M_1^{-1} r \rVert$ (@prop:pcd-left-right-norms). GMRES linh hoạt cho phép $M$ thay đổi ở mỗi bước (@def:pcd-flexible-gmres).
- Tương đương phổ với các hằng số $c_1$ và $c_2$ cho $\kappa(M^{-1} A) \le c_2 / c_1$ (@thm:pcd-equivalence). Phép chia tỉ lệ Jacobi kém phép chia tỉ lệ đường chéo tốt nhất không quá $q$ lần (@thm:pcd-van-der-sluis).
- Các phân tích không đầy đủ bỏ phần lấp đầy nằm ngoài một cấu trúc thưa. Chúng tồn tại với các ma trận M và cho một phép tách chính quy (@thm:pcd-meijerink), nhưng có thể đổ vỡ với các ma trận xác định dương khác. ILU($p$) mở rộng cấu trúc thưa theo các mức lấp đầy, còn ILUT theo độ lớn.
- IC(0) giữ $\kappa$ ở bậc $h^{-2}$. MIC và SSOR với một $\omega$ tốt đạt $h^{-1}$ (@thm:pcd-mic, @prop:pcd-ssor-symmetric).
- Các bộ tiền điều kiện đa thức chỉ cần các phép nhân với $A$ (@prop:pcd-neumann). Một nghịch đảo xấp xỉ thưa là một bài toán bình phương tối thiểu nhỏ cho mỗi cột (@prop:pcd-spai-columns).
- Bộ tiền điều kiện khối $\operatorname{diag}(A, S)$ chỉ để lại cho một ma trận điểm yên ngựa ba trị riêng, nên MINRES kết thúc sau ba bước (@thm:pcd-saddle-three).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M$ | bộ tiền điều kiện | @sec:pcd-opening |
| $\hat{A}$ | ma trận đã tiền điều kiện $C^{-1} A C^{-\mathsf T}$ với $M = C C^{\mathsf T}$ | @sec:pcd-forms |
| $M_1, M_2$ | các nhân tử trái và phải của một bộ tiền điều kiện tách | @sec:pcd-forms |
| $Z_k$ | các vectơ đã tiền điều kiện $z_1, \dots, z_k$ của GMRES linh hoạt | @sec:pcd-forms |
| $c_1, c_2$ | các hằng số của tương đương phổ | @sec:pcd-equivalence |
| $\mathcal{S}$ | cấu trúc thưa của một phân tích không đầy đủ | @sec:pcd-incomplete |
| $R$ | phần dư $L U - A$ của một phân tích không đầy đủ | @sec:pcd-incomplete |
| $\operatorname{lev}_{ij}$ | mức lấp đầy của vị trí $(i, j)$ | @sec:pcd-incomplete |
| $\check{L}$ | nhân tử của bộ tiền điều kiện SSOR | @sec:pcd-splitting |
| $K$ | ma trận điểm yên ngựa | @sec:pcd-saddle |
| $S$ | phần bù Schur $B A^{-1} B^{\mathsf T}$ | @sec:pcd-saddle |
| $P$ | bộ tiền điều kiện khối đường chéo $\operatorname{diag}(A, S)$ | @sec:pcd-saddle |
