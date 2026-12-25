---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/notes.md
source_hash: "be6f7861"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dirichlet chứng minh định lý của ông về các số nguyên tố trong cấp số cộng vào năm 1837 bằng các hàm L [@dirichlet1837]. Trong hai năm tiếp theo, ông tìm ra công thức số lớp cho các dạng toàn phương hai biến [@dirichlet1839]. Trong ngôn ngữ của chúng ta, đó là các công thức của @sec:dzet-quadratic. Dedekind biên tập các bài giảng của Dirichlet [@dedekind1871]. Năm 1871, trong Phụ lục X của ấn bản thứ hai (Mục 167), ông đưa ra hàm zeta của một trường số và giới hạn của nó tại $1$. Ông giải thích các iđêan của mình cho một công chúng rộng hơn trong [@dedekind1877].

Năm 1903, Landau chứng minh rằng số các iđêan nguyên tố có chuẩn nhiều nhất là $x$ tăng như $x/\log x$ trong mọi trường số [@landau1903]. Hecke thác triển $\zeta_K$ ra cả mặt phẳng vào năm 1917 [@hecke1917]. Một năm trước đó, Bauer đã so sánh hai trường qua các số nguyên tố phân rã trong chúng [@bauer1916]. Perlis nghiên cứu các trường có cùng hàm zeta vào năm 1977 [@perlis1977].

## Đi tiếp từ đây

Tiêu chuẩn Kummer trong Chương 9 dựa trên công thức số lớp của $\mathbb{Q}(\zeta_p)$ và @thm:dzet-factorization. T3 nghiên cứu $\zeta(s)$ và $L(s, \chi)$ trên cả mặt phẳng, và T4 nghiên cứu các hàm L của các đường cong eliptic.

Trong Mathlib [@mathlib2026], hàm zeta của @def:dzet-zeta là `NumberField.dedekindZeta`. Thặng dư là `NumberField.dedekindZeta_residue`, và @thm:dzet-class-number-formula là `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT`, với $s > 1$ thực. Giới hạn của $I_K(X)/X$ là `NumberField.Ideal.tendsto_norm_le_div_atTop`, không có cận của chúng tôi cho sai số. @thm:dzet-dirichlet nằm trong `Mathlib.NumberTheory.LSeries.PrimesInAP`. Chúng tôi không tìm thấy công thức hữu hạn nào cho số lớp ở đó.

## Sách khác

[@marcus2018] chứng minh phép đếm các iđêan và công thức số lớp ở mức của tập này, với nhiều bài tập. [@neukirch1999] chứng minh phương trình hàm, và định lý Chebotarev, trong Chương VII của cuốn đó. [@washington1997] dùng công thức số lớp cho các trường chia đường tròn.
