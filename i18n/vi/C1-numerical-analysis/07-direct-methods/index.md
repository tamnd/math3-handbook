---
title: Phương pháp trực tiếp cho hệ tuyến tính
source: content/C1-numerical-analysis/07-direct-methods/index.md
source_hash: "df73753c"
translator: agent
reviewed_by: ""
---

Giải hệ $10^{-20} x_1 + x_2 = 1$, $x_1 + x_2 = 2$. Nghiệm của nó là $x_1 \approx x_2 \approx 1$, và ma trận còn rất xa mới suy biến: số điều kiện của nó vào khoảng 2.6. Phép khử Gauss theo thứ tự của các phương trình trừ $10^{20}$ lần hàng thứ nhất khỏi hàng thứ hai. Trong độ chính xác kép, hàng thứ hai trở thành $-10^{20} x_2 = -10^{20}$, nên $x_2 = 1$, và phép thế ngược cho $x_1 = (1 - 1)/10^{-20} = 0$. @fig:dls-opening cho thấy hai đường thẳng và hai điểm được tính. Nếu đổi chỗ hai phương trình trước thì ta được $x_1 = x_2 = 1$. Một bài toán tốt đã bị một thuật toán tồi làm hỏng.

::: figure fig:dls-opening {fig=c1-dls-opening width=0.8}
Hai đường thẳng $10^{-20} x_1 + x_2 = 1$ (gần nằm ngang) và $x_1 + x_2 = 2$ cắt nhau gần $(1, 1)$. Phép khử không đổi hàng trả về điểm $(0, 1)$ (chấm rỗng), điểm này nằm trên đường thứ nhất nhưng xa đường thứ hai. Phép khử với chọn trụ một phần trả về $(1, 1)$ (chấm đặc), đúng đến mọi chữ số.
:::

A1 dạy phép khử như một phương pháp trong số học chính xác. Chương này hỏi phép khử làm gì trong dấu phẩy động. Ta viết phép khử thành phép phân tích $PA = LU$, đếm chi phí của nó, và chứng minh định lý của Wilkinson chặn sai số ngược của nó bởi sự tăng trưởng của các phần tử. Sau đó ta dùng cấu trúc của các ma trận đặc biệt: xác định dương, băng, ba đường chéo và thưa. Mục cuối giải các bài toán bình phương tối thiểu và chỉ ra vì sao không nên dùng hệ phương trình chuẩn.

Các chương trình nằm trong `examples/C1/linsys/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C1/` có kiểm tra các con số của hình.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phép khử thành $PA = LU$, giải bằng các nhân tử, và đếm chi phí;
- giải thích chọn trụ một phần và chọn trụ toàn phần, và tính hệ số tăng trưởng;
- chứng minh các cận sai số ngược của phép giải tam giác và của phép khử, và chuyển chúng thành các cận sai số thuận bằng số điều kiện;
- cải thiện một nghiệm được tính bằng tinh chỉnh lặp, và cho biết khi nào nó cải thiện sai số;
- giải các hệ xác định dương, hệ băng và hệ ba đường chéo bằng phương pháp phù hợp, và biết khi nào không cần chọn trụ;
- lưu trữ một ma trận thưa, dự đoán phần tử lấp đầy của nó từ đồ thị của nó, và sắp xếp lại nó;
- giải các bài toán bình phương tối thiểu bằng QR Householder, và giải thích vì sao hệ phương trình chuẩn làm mất độ chính xác.

## Kiến thức cần có

Từ A1, bạn cần [[gaussian-elimination|phép khử Gauss]], [[back-substitution|phép thế ngược]] (@alg:back-substitution), [[lu-factorization|phân tích LU]] (@thm:lu), [[partial-pivoting|chọn trụ một phần]], [[cholesky-factorization|phân tích Cholesky]] (@thm:cholesky), [[positive-definite|ma trận xác định dương]], [[householder-reflection|phép phản xạ Householder]] (@alg:householder-qr), [[normal-equations|hệ phương trình chuẩn]] (@thm:normal-equations) và [[condition-number|số điều kiện]] (@def:condition-number). Từ A2, bạn cần định lý nhiễu cho hệ tuyến tính (@thm:man-perturbation) và hệ số tăng trưởng (@prop:nla-growth). Từ Chương 1, bạn cần mô hình chuẩn (@def:flp-standard-model), [[unit-roundoff|đơn vị làm tròn]] $u$ và hằng số $\gamma_n = nu/(1 - nu)$, và ý tưởng về [[backward-error|sai số ngược]].
