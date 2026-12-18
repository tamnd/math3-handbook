---
title: Phân tích LU, chọn trụ và Cholesky
source: content/C3-numerical-linear-algebra/03-lu-cholesky/index.md
source_hash: "b008cf34"
translator: agent
reviewed_by: ""
---

Phép khử Gauss với chọn trụ một phần là phương pháp của mọi thư viện cho một hệ tuyến tính dày đặc. Sai số ngược của nó bị chặn bởi hệ số tăng trưởng, và hệ số tăng trưởng có thể lớn tới $2^{n - 1}$. Trên một ma trận cấp 60 mà C1 đã gặp, cận này đạt được, và trong độ chính xác kép sáu phần tử của nghiệm tính được bằng 0 trong khi đáp số là 1. Thế nhưng trên các ma trận của thực tế, sự tăng trưởng vẫn nhỏ, và LAPACK chọn trụ theo hàng trừ khi người dùng yêu cầu nhiều hơn.

::: figure fig:luc-growth-wilkinson {fig=c3-luc-growth-wilkinson width=0.9}
Hệ số tăng trưởng của ma trận Wilkinson $W_n$ theo $n$, trên thang lũy thừa của mười. Chọn trụ một phần (các chấm màu nhấn) đi theo đường $2^{n - 1}$ và đạt $1/u = 2^{53}$ tại $n = 54$. Chọn trụ kiểu quân xe và chọn trụ toàn phần (màu xám) có sự tăng trưởng 2 với mọi $n$.
:::

@fig:luc-growth-wilkinson cho thấy khoảng cách giữa cận này và các chiến lược khác. Chương này sắp xếp các vòng lặp thành khối và BLAS, so sánh ba chiến lược chọn trụ, và nghiên cứu phần bù Schur. Chương xét các ma trận đối xứng không xác định, ước lượng số điều kiện trong $O(n^{2})$ phép toán, và tinh chỉnh một nghiệm với các nhân tử trong độ chính xác đơn. Các chương trình nằm trong `examples/C3/lu/`.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao ma trận Wilkinson đánh bại chọn trụ một phần, và chứng minh rằng hệ số tăng trưởng của nó là $2^{n - 1}$ trong khi số điều kiện của nó là $n$;
- viết LU ở dạng tích ngoài và dưới dạng một thuật toán khối, và giải thích bằng tỉ số giữa phép toán và dữ liệu vì sao BLAS cấp 3 nhanh;
- so sánh chọn trụ một phần, kiểu quân xe và toàn phần theo chi phí và theo sự tăng trưởng;
- dùng phần bù Schur để tính một định thức, và chứng minh rằng nó giữ tính xác định dương và tính chéo trội;
- tính một phân tích LDLᵀ, và nói vì sao một ma trận đối xứng không xác định cần các phần tử trụ cấp 2;
- ước lượng $\lVert A^{-1} \rVert_1$ bằng phương pháp của Hager và chứng minh rằng nó không bao giờ ước lượng quá;
- chứng minh rằng tinh chỉnh lặp với các nhân tử trong một độ chính xác thấp hội tụ khi $u_f \kappa(A)$ nhỏ, và đo nó.

## Kiến thức cần có

Từ A1 bạn cần [[lu-factorization|phân tích LU]] (@def:lu-factorization, @thm:lu, @alg:lu), chi phí của phép khử (@prop:elimination-count), [[determinant|định thức]] của một ma trận tam giác, các ma trận [[positive-definite|xác định dương]] và [[cholesky-factorization|phân tích Cholesky]] (@thm:cholesky, @alg:cholesky). Từ C1 bạn cần [[partial-pivoting|chọn trụ một phần]], [[pivot-growth-factor|hệ số tăng trưởng]] (@def:dls-growth-factor, @prop:dls-growth-bound), [[complete-pivoting|chọn trụ toàn phần]], sai số ngược của phép khử (@thm:dls-wilkinson) và của Cholesky (@thm:dls-cholesky-stable), [[strictly-diagonally-dominant|tính chéo trội]] (@thm:dls-diagonal-dominance) và [[iterative-refinement|tinh chỉnh lặp]] (@thm:dls-refinement). Từ Chương 1 bạn cần [[condition-number|số điều kiện]] và chuẩn 1 của một ma trận như tổng cột lớn nhất (@sec:cond-matrix-norms). Từ Chương 2 bạn cần $\gamma_n$, độ chính xác đơn và nửa, và [[mixed-precision|độ chính xác hỗn hợp]] (@sec:bks-precision).
