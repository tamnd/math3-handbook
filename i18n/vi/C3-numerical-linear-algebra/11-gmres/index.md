---
title: GMRES và các phương pháp họ hàng
source: content/C3-numerical-linear-algebra/11-gmres/index.md
source_hash: "e01f8e0e"
translator: agent
reviewed_by: ""
---

@fig:gmr-opening cho thấy GMRES trên ba ma trận có cùng các trị riêng. Nó hội tụ sau 14 bước, sau 33 bước, hoặc không hội tụ chút nào trong 60 bước. Chương này giải thích vì sao.

::: figure fig:gmr-opening {fig=c3-gmr-opening width=0.85}
Phần dư tương đối $\lVert r_k \rVert / \lVert r_0 \rVert$ của GMRES trên $A_\beta x = b$ với $\beta = 0$, $1$ và $2$. Ba ma trận có cùng các trị riêng.
:::

C1 đã định nghĩa GMRES là phương pháp Krylov có phần dư nhỏ nhất. Ở đây ta dựng nó từ hệ thức Arnoldi và các phép quay Givens, để mỗi bước tốn một phép nhân và biết phần dư của nó. Ta đọc GMRES như một bài toán xấp xỉ bằng đa thức và chặn nó bằng các trị riêng, miền giá trị số và các giả phổ. Một định lý của Greenbaum, Pták và Strakoš cho thấy rằng với một ma trận không chuẩn tắc, riêng các trị riêng không nói lên điều gì. Các lần khởi động lại giới hạn chi phí, và định lý Faber-Manteuffel cho thấy vì sao các hệ thức truy hồi ngắn cần những ma trận đặc biệt. MINRES là trường hợp đối xứng, còn BiCG, QMR và BiCGSTAB đổi cực tiểu lấy một hệ thức truy hồi ngắn. Các chương trình nằm trong `examples/C3/gmres/`.

## Mục tiêu

Sau chương này bạn có thể:

- chạy GMRES với các phép quay Givens và đọc phần dư từ các sin ở mỗi bước;
- chặn phần dư GMRES bằng các trị riêng và $\kappa(X)$, bằng miền giá trị số, và bằng các giả phổ;
- giải thích vì sao không có chặn nào chỉ dùng các trị riêng mà đúng với mọi ma trận;
- chọn độ dài khởi động lại, và nêu khi nào tồn tại một phương pháp tối ưu có hệ thức truy hồi ngắn;
- suy ra MINRES và chặn nó trên hai khoảng;
- so sánh BiCG, QMR, BiCGSTAB và GMRES, và chọn giữa chúng.

## Kiến thức cần có

Từ C1: [[gmres-method|GMRES]] (@def:itm-gmres), phương pháp gradient liên hợp và dạng đa thức của nó (@prop:itm-cg-polynomial, @thm:itm-cg-chebyshev), các đa thức Chebyshev (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside), và [[preconditioner|các bộ tiền điều kiện]]. Từ A2: [[krylov-subspace|không gian con Krylov]] (@def:nla-krylov-subspace). Từ Chương 10: quá trình và hệ thức Arnoldi (@alg:arn-arnoldi, @thm:arn-arnoldi-relation) và quá trình Lanczos (@def:arn-lanczos). Từ A1: phân tích QR bằng các phép phản xạ và các phép quay Givens (@alg:householder-qr).
