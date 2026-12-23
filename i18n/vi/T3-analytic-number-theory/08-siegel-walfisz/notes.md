---
title: "Ghi chú"
source: content/T3-analytic-number-theory/08-siegel-walfisz/notes.md
source_hash: "b8bb2976"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss phỏng đoán rằng các số lớp tăng không bị chặn [@gauss1801]. Năm 1918, E. Landau so sánh các không điểm thực của hai đặc trưng, và đây là gốc của chứng minh bằng bốn hàm. Trước đó, E. Hecke đã suy ra phỏng đoán này từ giả thuyết Riemann tổng quát [@landau1918b]. Năm 1934, H. Heilbronn chứng minh rằng phỏng đoán cũng được suy ra nếu giả thuyết này sai, nên phỏng đoán là đúng [@heilbronn1934]. Năm 1935, C. L. Siegel tìm ra dạng mạnh đầy đủ [@siegel1935]. Cùng năm đó, A. Page đưa ra một công thức với một ngoại lệ có thể có [@page1935].

Năm 1931, T. Estermann chứng minh rằng mọi số lớn là tổng của một số nguyên tố và một số không có ước chính phương [@estermann1931]. A. Walfisz dùng định lý Siegel để làm cho sai số trong phép đếm này nhỏ hơn [@walfisz1936]. Estermann [@estermann1948] và D. Goldfeld [@goldfeld1974] đưa ra các chứng minh ngắn của định lý Siegel. T. Tatuzawa tìm ra cận với một ngoại lệ [@tatuzawa1951].

## Đi tiếp từ đây

Chương 9 dùng @thm:ansg-siegel-walfisz cho các tổng theo số nguyên tố ở gần một phân số có mẫu số nhỏ. Chương 11 dùng nó cho các môđun nhỏ, và sàng lớn lo phần còn lại tới gần $\sqrt x$. Ở đó các hằng số không hữu hiệu vì cùng lý do như ở đây. Một chứng minh rằng các không điểm ngoại lệ không tồn tại sẽ sửa được tất cả các định lý này cùng một lúc.

## Sách khác

Cuốn [@davenport2000, Các chương 20 đến 22] là khuôn mẫu cho chương này. Cuốn [@montgomeryvaughan2007, Mục 11.3] chứng minh định lý Siegel và các hệ quả của nó theo cách tương tự. Cuốn [@iwanieckowalski2004, Các chương 5 và 22] viết nhiều hơn về các không điểm ngoại lệ và các số lớp.

Mathlib [@mathlib2026] có kết quả $L(1, \chi) \neq 0$ với $\chi \neq \chi_0$, dưới tên `DirichletCharacter.LFunction_apply_one_ne_zero`. Chúng tôi không tìm thấy ở đó định lý Siegel, cũng không tìm thấy định lý Siegel và Walfisz. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch08SiegelWalfisz.lean`.
