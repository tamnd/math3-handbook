---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/notes.md
source_hash: "c18b6c0b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Killing tìm ra danh sách hữu hạn trong một loạt bài báo bắt đầu từ năm 1888 [@killing1888], và Cartan hoàn tất các chứng minh trong luận án năm 1894 của ông [@cartan1894]. Coxeter vẽ các đồ thị cho các nhóm sinh bởi các phép phản xạ vào năm 1934 [@coxeter1934].

Năm 1968 Kac định nghĩa một đại số Lie cho mỗi ma trận không phân tích được của @def:gcmx-generalized-cartan và tìm ra các đại số có độ tăng trưởng hữu hạn [@kac1968]. Cùng năm đó Moody công bố “A new class of Lie algebras”, bài báo dựng các đại số như thế một cách độc lập [@moody1968]. Năm 1971 Vinberg chia các ma trận thành ba kiểu, cho một ma trận cùng với chuyển vị của nó, trong công trình của ông về các nhóm rời rạc sinh bởi các phép phản xạ [@vinberg1971, Theorem 3]. Thay vào đó, chứng minh @thm:gcmx-trichotomy của chúng ta dùng định lý Perron và Frobenius. Năm 2010 Carbone và sáu đồng tác giả liệt kê mọi sơ đồ hyperbolic có hạng ít nhất $3$ [@carbone2010].

## Đi tiếp từ đây

Chương tiếp theo dựng đại số Lie $\mathfrak{g}(A)$ của mỗi ma trận. Các sơ đồ afin và các nhãn của chúng trở lại trong phần về các đại số afin, nơi $\delta$ là nghiệm ảo, và $h^\vee$ trở lại trong cách dựng Sugawara. Các ma trận hyperbolic cho các đại số kiểu bất định đầu tiên.

Trong Mathlib [@mathlib2026], `Matrix.IsFiniteCartan` đòi hỏi ba điều kiện của @def:gcmx-generalized-cartan và các số nguyên dương $d_i$ sao cho $\operatorname{diag}(d) A$ xác định dương. Theo @thm:gcmx-form, đây là kiểu hữu hạn của chúng ta. `CartanMatrix.E n` là $E_n$ với mọi $n$, và `CartanMatrix.E_det` nói rằng $\det E_n = 9 - n$ với mọi $n \ge 3$. Bổ đề này chứa phần 1 của @prop:gcmx-e10, và @exr:gcmx-lean dùng nó. Trong phiên bản mà chúng ta dùng, Mathlib không có vị từ nào cho các ma trận Cartan suy rộng thuộc mọi kiểu.

## Sách khác

[@kac1990, Chapter 4] chứng minh ba kiểu và các danh sách, và phát biểu các sự kiện về các ma trận hyperbolic. [@carter2005] xét các đại số kiểu hữu hạn và các đại số afin, đúng như tên sách nói. [@carbone2010] vẽ mọi sơ đồ hyperbolic.
