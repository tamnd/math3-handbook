---
title: "Tóm tắt"
source: content/A7-commutative-algebra/11-regular-local-rings/summary.md
source_hash: "bb55aa6d"
translator: agent
reviewed_by: ""
---

- Không gian đối tiếp xúc $\mathfrak{m}/\mathfrak{m}^2$ của một vành địa phương Noether chứa các hạng tử tuyến tính. Số chiều $\operatorname{edim} A$ của nó là số phần tử sinh ít nhất của $\mathfrak{m}$, và $\dim A \le \operatorname{edim} A$ (@prop:rlr-dim-edim).
- Tại gốc tọa độ $\operatorname{edim} A = n - r$, trong đó $r$ là số chiều của không gian sinh bởi các phần tuyến tính của các phương trình (@lem:rlr-linear).
- Một vành địa phương Noether là chính quy khi $\dim A = \operatorname{edim} A$. Các địa phương hóa của $k[x_1, \dots, x_n]$ tại các iđêan tối đại là chính quy với chiều $n$, trên mọi trường (@prop:rlr-polynomial-local). Trong chiều $1$, chính quy có nghĩa là vành định giá rời rạc (@prop:rlr-dimension-one).
- Một vành địa phương chính quy là một miền nguyên (@thm:rlr-domain).
- Vành $A$ chính quy với chiều $d$ đúng khi $\operatorname{gr}_{\mathfrak{m}}(A)$ là một vành đa thức $d$ biến trên $k$ (@thm:rlr-graded).
- Chia một vành địa phương chính quy cho một phần của một hệ tham số chính quy thì được một vành địa phương chính quy, và mọi vành thương chính quy đều có được theo cách này (@prop:rlr-quotient). Vành $A$ chính quy đúng khi $\hat A$ chính quy (@prop:rlr-completion).
- Tại một điểm $a$ có tọa độ trong $k$, $\operatorname{edim} A = n - \operatorname{rank} J(a)$ với mọi iđêan các phương trình (@lem:rlr-rank).
- Một đa tạp bất khả quy $X$ có chiều $d$ trên một trường đóng đại số là chính quy tại $a$ đúng khi $\operatorname{rank} J(a) = n - d$, với các phần tử sinh của $I(X)$ (@thm:rlr-jacobian). Các điểm kỳ dị của nó tạo thành một tập đóng (@cor:rlr-singular-locus).
- Vành đa thức trên một vành chính quy là chính quy (@prop:rlr-polynomial). Định lý Serre về các địa phương hóa và định lý Auslander và Buchsbaum được phát biểu mà không chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{edim} A$ | chiều nhúng $\dim_k \mathfrak{m}/\mathfrak{m}^2$ của một vành địa phương Noether $A$ | @sec:rlr-cotangent |
| $J(a)$ | ma trận Jacobi của $f_1, \dots, f_m$ tại điểm $a$ | @sec:rlr-jacobian |
