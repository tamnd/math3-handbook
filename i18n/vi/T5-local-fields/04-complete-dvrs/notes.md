---
title: "Ghi chú"
source: content/T5-local-fields/04-complete-dvrs/notes.md
source_hash: "42946991"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hensel xây dựng số học của các trường chứa $\mathbb{Q}_p$ dựa trên các chuỗi theo một phần tử đơn trị hóa [@hensel1908]. Năm 1916, ông viết các số của một trường như vậy thành tích các lũy thừa của những phần tử sinh cố định, và đây chính là cấu trúc của $K^\times$ trong @thm:lcdv-units-zero [@hensel1916].

Câu hỏi tiếp theo là cấu trúc của một trường đầy đủ có trường thặng dư cho trước. Năm 1934, Hasse và Schmidt đưa ra cách trình bày tổng quát đầu tiên [@hasseschmidt1934]. Năm 1936, Teichmüller tìm được một con đường ngắn cho trường thặng dư hoàn chỉnh, với các đại diện nhân tính mang tên ông [@teichmuller1936]. Sau đó Witt mô tả các số nhớ bằng những đa thức phổ dụng, và Chương 9 đi theo ông. Năm 1946, Cohen mở rộng lý thuyết này cho các vành địa phương Noether đầy đủ có số chiều bất kỳ [@cohen1946].

## Đi tiếp từ đây

Chương 5 áp dụng @prop:lcdv-larger-ring cho vành các số nguyên của một mở rộng. Chương 6 dùng các đại diện $[a]$ cho các mở rộng không phân nhánh, và dùng các lớp bình phương cho các mở rộng bậc hai. Trong Chương 7, các nhóm phân nhánh có một lọc giống như lọc của nhóm các phần tử khả nghịch, với các thương nằm trong $k^\times$ và trong $k$. Chương 9 xây dựng mọi vành đầy đủ có $e_K = 1$ và có trường thặng dư hoàn chỉnh. Chương 11 dùng @thm:lcdv-power-index cho ký hiệu Hilbert.

Chuẩn của một mở rộng $L/K$ ánh xạ các phần tử khả nghịch thành các phần tử khả nghịch, và tác động của nó lên các mức là bước đầu tiên dẫn tới lý thuyết trường các lớp địa phương. T6 tiếp tục chủ đề này.

## Sách khác

[@serre1979, Các chương II và XIV] có các định lý cấu trúc cho các trường đầy đủ và cho nhóm các phần tử khả nghịch. [@neukirch1999, Chương II, Mục 5] gần với @sec:lcdv-logarithm và @sec:lcdv-units của cuốn sách này. [@gouvea1997, Chương 4] trình bày lôgarit và hàm mũ trên $\mathbb{Q}_p$ với nhiều phép tính. [@robert2000] đi tiếp với giải tích trên các trường lớn hơn.

Mathlib có các đại diện Teichmüller cho các vectơ Witt, và có lớp `IsDiscreteValuationRing` với nhiều định nghĩa tương đương [@mathlib2026]. Các nhóm khả nghịch bậc cao cùng với các thương của chúng, và lôgarit xem như một đẳng cấu trong phần 2 của @thm:lcdv-log-exp, là những việc còn để ngỏ cho phần Lean của bộ sách này.
