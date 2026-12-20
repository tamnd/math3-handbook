---
title: Tiền điều kiện
source: content/C3-numerical-linear-algebra/13-preconditioning/index.md
source_hash: "24fce119"
translator: agent
reviewed_by: ""
---

@fig:pcd-opening giải bài toán mẫu của Chương 9 trên lưới $63 \times 63$ năm lần. Phương pháp gradient liên hợp cần 118 bước. Với một nhân tử Cholesky không đầy đủ của $A$ làm bộ tiền điều kiện, nó cần 51 bước, và với hai bộ tiền điều kiện rẻ khác thì khoảng 35 bước. Không có thay đổi nào của phương pháp Krylov cho được mức lợi như vậy.

::: figure fig:pcd-opening {fig=c3-pcd-opening width=0.85}
Phần dư $\lVert r_k \rVert / \lVert b \rVert$ của CG có tiền điều kiện trên hệ 5 điểm của lưới $63 \times 63$ với $b = (1, \dots, 1)^{\mathsf T}$. CG thường và Jacobi cho cùng một đường cong và đạt $10^{-8}$ ở bước 118. IC(0) đạt mức đó ở bước 51, MIC ở bước 36 và SSOR với $\omega$ tối ưu ở bước 34.
:::

C1 đã giới thiệu bộ tiền điều kiện và chứng minh rằng CG có tiền điều kiện là CG trên một ma trận đã biến đổi. Chương này hỏi điều gì làm cho một bộ tiền điều kiện tốt và làm sao xây dựng nó. Ta so sánh ba cách áp dụng $M$ và các chuẩn mà GMRES khi đó cực tiểu hóa. Tương đương phổ biến một chặn trên các dạng toàn phương thành một chặn trên $\kappa$. Sau đó là các họ chính: chia tỉ lệ đường chéo, phân tích không đầy đủ, phép tách, đa thức, và nghịch đảo xấp xỉ thưa. Với các hệ điểm yên ngựa, một bộ tiền điều kiện khối chỉ để lại ba trị riêng. Các chương trình nằm trong `examples/C3/precond/`.

## Mục tiêu

Sau chương này bạn có thể:

- áp dụng một bộ tiền điều kiện ở bên trái, bên phải hoặc dạng tách, và nói mỗi dạng của GMRES cực tiểu hóa phần dư nào;
- chặn $\kappa(M^{-1} A)$ từ các dạng toàn phương, và chứng minh rằng phép chia tỉ lệ Jacobi gần như là phép chia tỉ lệ đường chéo tốt nhất;
- tính IC(0), ILU(0), ILU($k$) và ILUT, và chứng minh rằng IC(0) tồn tại với một ma trận M;
- xây dựng các bộ tiền điều kiện SSOR, đa thức và nghịch đảo xấp xỉ thưa, và so sánh chi phí của chúng;
- tiền điều kiện một hệ điểm yên ngựa sao cho MINRES kết thúc sau ba bước.

## Kiến thức cần có

Từ C1: [[preconditioner|bộ tiền điều kiện]] và CG có tiền điều kiện (@def:itm-preconditioner, @prop:itm-pcg), Cholesky không đầy đủ trên bài toán mẫu (@fig:itm-preconditioning), và GMRES (@def:itm-gmres). Từ Chương 8: [[matrix-graph|đồ thị của ma trận]] và định lý đường đi lấp đầy (@thm:spm-fill-path). Từ Chương 9: [[m-matrix|các ma trận M]] (@def:cit-m-matrix, @thm:cit-m-matrix), các phép tách chính quy (@thm:cit-regular-splitting) và SSOR (@prop:cit-ssor-split). Từ Chương 11: GMRES và MINRES (@alg:gmr-gmres, @alg:gmr-minres). Từ Chương 12: CG và tốc độ của nó (@thm:cgm-lanczos-cg, @cor:cgm-kappa-bound).
