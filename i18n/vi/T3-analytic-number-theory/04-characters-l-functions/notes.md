---
title: "Ghi chú"
source: content/T3-analytic-number-theory/04-characters-l-functions/notes.md
source_hash: "db77a3eb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Dirichlet đưa ra các đặc trưng modulo $q$ và các hàm $L(s, \chi)$ trong công trình năm 1837 về các số nguyên tố trong cấp số cộng [@dirichlet1837]. Ông dùng chúng với $s > 1$ thực. Các tổng $g(\chi_{p^*})$ có từ trước đó: Gauss đã có bình phương của tổng này trong Disquisitiones [@gauss1801], và ông công bố chứng minh về dấu vào năm 1811 [@gauss1811]. Chứng minh của @thm:anch-quadratic-gauss dựa theo một phương pháp của Dirichlet, với một chuỗi Fourier thay cho các đa thức của Gauss [@davenport2000, Chương 2].

Năm 1882, Hurwitz thác triển $L(s, \chi)$ với các đặc trưng thực và chứng minh phương trình hàm, bằng những hàm mà ngày nay mang tên ông [@hurwitz1882]. Pólya chứng minh bất đẳng thức cho các đặc trưng nguyên thủy và $q$ lớn vào năm 1918 [@polya1918]. Vinogradov tìm ra nó một cách độc lập trong cùng năm đó. Chứng minh sơ cấp của Schur, in ngay sau bài báo của Pólya, cho hằng số $1$ với mọi đặc trưng nguyên thủy [@schur1918] (@exr:anch-schur). Năm 1936, Davenport và Heilbronn chứng tỏ rằng một phương trình hàm mà không có tích Euler thì không ngăn được các không điểm xuất hiện trong miền $\sigma > 1$ [@davenportheilbronn1936]. @exr:anch-off-line có một hàm loại này.

## Đi tiếp từ đây

Chương 5 chứng minh $L(1, \chi) \neq 0$ và định lý Dirichlet. Chương 6 dùng @prop:anch-near-one và @cor:anch-log-derivative để tìm một miền không chứa không điểm, với nhiều nhất một ngoại lệ ứng với các đặc trưng thực. Chương 7 đếm các không điểm của $L(s, \chi)$ và viết $\psi(x, \chi)$ dưới dạng một tổng theo chúng. Chương 8 tìm cận dưới của $L(1, \chi_D)$ với mọi $D$. Chương 10 dùng cùng một lúc các tổng Gauss của mọi đặc trưng nguyên thủy, trong sàng lớn.

## Sách khác

Cuốn sách của Davenport có toàn bộ nội dung chương này, chia thành các mục ngắn [@davenport2000, Các chương 1, 2, 4, 5, 9, 12 và 23]. Montgomery và Vaughan trình bày chi tiết hơn và có nhiều bài tập [@montgomeryvaughan2007, Các chương 4, 9 và 10]. Iwaniec và Kowalski xét các đặc trưng và các tổng Gauss như một phần của một lý thuyết lớn hơn [@iwanieckowalski2004, Các chương 3 đến 5].

Mathlib có phần lớn chương này [@mathlib2026]. Các hệ thức trực giao là `DirichletCharacter.sum_characters_eq_zero` và `DirichletCharacter.sum_char_inv_mul_char_eq`. Đặc trưng nguyên thủy của @thm:anch-primitive là `DirichletCharacter.primitiveCharacter`. Quy tắc @eq:anch-gauss-shift là `gaussSum_mulShift_of_isPrimitive`. Phương trình hàm là `DirichletCharacter.IsPrimitive.completedLFunction_one_sub`, và `DirichletCharacter.LFunction_apply_one_ne_zero` là định lý của Chương 5. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch04Characters.lean`.
