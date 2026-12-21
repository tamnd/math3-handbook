---
title: Ghi chú
source: content/F6-category-theory/13-mathlib/notes.md
source_hash: "09893b7e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo về Mathlib năm 2020 mô tả thư viện trong Lean 3 [@mathlib2020]. Vào tháng 12 năm 2019, thư mục `category_theory` của nó có $6299$ dòng mã và $1560$ khai báo, với giới hạn và đối giới hạn, phép liên hợp có tính đơn tử và phạm trù monoidal. Bài báo giải thích các lựa chọn của @sec:ctml-bundled: các lớp cấu trúc ở dạng nửa đóng gói `group X`, và các cấu xạ được đóng gói cùng các chứng minh của chúng. Nó cũng nêu tên phần tự động hóa của @sec:ctml-automation. Các tiên đề của nhiều cấu trúc trong thư viện lý thuyết phạm trù có tham số tự động `obviously`, tham số này chạy tactic `tidy`, nhờ đó có thể bỏ qua các chứng minh tính hàm tử và tính tự nhiên. Thuộc tính `reassoc` tạo ra các bổ đề `_assoc` cho `simp`.

Sau đó Mathlib được chuyển sang Lean 4, và sách cố định một phiên bản của thư viện Lean 4 [@mathlib2026]. Ở đó chứng minh mặc định của các tiên đề là `cat_disch`, tactic này chạy `aesop_cat`, một bộ luật của tactic `aesop`. Các cấu xạ của `Type u` và của các phạm trù đóng gói là các cấu trúc, chẳng hạn `TypeCat.Hom` và `GrpCat.Hom`, bọc quanh các hàm và các đồng cấu. Một `TypeCat.Hom` chứa một `TypeCat.Fun`, một cấu trúc một trường chứa hàm.

## Đi tiếp từ đây

F7 Lý thuyết kiểu phát biểu các quy tắc mà Lean kiểm tra, trong đó có các vũ trụ của @sec:ctml-categories, và F24 Hình thức hóa quy mô lớn bàn về việc quản lý một thư viện lớn như Mathlib. Các tệp Lean của `Math3/F6` gắn mỗi chương của sách với các tên của chương này. Để đọc thêm trong Mathlib, hãy bắt đầu từ một tệp của @fig:ctml-map và đi theo các lệnh nhập của nó.

## Mathlib

Mỗi mục của chương nêu tên các định nghĩa của riêng nó. Các định nghĩa được gắn như sau: `CategoryTheory.Category` với @def:ctml-category; `CategoryTheory.Bundled`, `CategoryTheory.ConcreteCategory` và `GrpCat` với @def:ctml-bundled; `CategoryTheory.Limits.HasLimit` với @def:ctml-has-limit. Các kết quả được gắn như sau: `CategoryTheory.Limits.Types.limitCone` với @prop:ctml-types-limits, `GrpCat.adj` với @thm:ctml-free-group-adjunction, và `CategoryTheory.yonedaEquiv` với @thm:ctml-yoneda. Dự án gắn `Monotone.functor` với @prop:ctml-functor-monotone và `GaloisConnection.adjunction` với @thm:ctml-galois-adjunction.

## Sách khác

Bài báo về Mathlib [@mathlib2020] là bản trình bày thiết kế của thư viện do chính các tác giả viết, với các lớp kiểu và các quy ước đặt tên của nó. Tài liệu của Mathlib, sinh ra từ mã nguồn của phiên bản mà sách cố định [@mathlib2026], liệt kê mỗi tên của chương cùng phát biểu và tệp của tên đó.
