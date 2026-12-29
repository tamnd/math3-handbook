---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/notes.md
source_hash: "8accd6d5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Voevodsky bắt đầu một thư viện toán học hình thức hóa trong Coq vào tháng 2 năm 2010. Trong thư viện đó, một ánh xạ là một tương đương yếu khi mọi thớ đồng luân của nó đều co rút được [@voevodsky2015]. Đó là định nghĩa đầu tiên của tương đương trong lý thuyết kiểu đồng luân, và khi có tính ngoại diên của hàm, dữ liệu của một ánh xạ có thớ co rút được tạo thành một mệnh đề. Thư viện này cũng chứng minh rằng một tương đương cho các tương đương giữa các kiểu đường, như trong @thm:eqvt-ap-equivalence.

Các định nghĩa khác ra đời sau, và Joyal đã đề xuất lấy ánh xạ khả nghịch hai phía làm định nghĩa. Dạng nửa liên hợp và @thm:eqvt-adjointify phỏng theo các sự kiện quen thuộc về tương đương liên hợp trong lý thuyết phạm trù bậc cao và trong lý thuyết đồng luân. Phần ghi chú của Chương 4 trong cuốn sách năm 2013 kể lại lịch sử này [@hottbook2013].

## Đi tiếp từ đây

Chương 4 thêm tiên đề đơn trị và từ đó chứng minh tính ngoại diên của hàm. Khi có tính ngoại diên của hàm, ba kiểu dữ liệu của @sec:eqvt-adjoint trở thành các mệnh đề, nên chúng là các kiểu tương đương với nhau. Phần 3 của @prop:eqvt-type-formers trở thành một tương đương giữa các kiểu $\Pi$. Chương 4 cũng chứng minh rằng các họ trên $A$ và các ánh xạ đi vào $A$ là một, nhờ các thớ và các không gian toàn phần của @sec:eqvt-fibres và @sec:eqvt-families. Chương 5 tính các kiểu đường trong các kiểu con, và chứng minh rằng các kiểu có đẳng thức quyết định được là các tập hợp.

## Sách khác

Cuốn sách năm 2013 [@hottbook2013, Sections 4.2, 4.4 and 4.7] trình bày các tương đương nửa liên hợp, các thớ co rút được và các quy tắc cho tương đương, với một phép nối được định nghĩa bằng quy nạp theo cả hai đường. Định lý 4.7.7 của cuốn sách đó là @thm:eqvt-total của chúng ta. Rijke [@rijke2025] dành riêng một chương cho định lý cơ bản về kiểu đồng nhất, đặt sau các ánh xạ có thớ co rút được và trước các mệnh đề và các tập hợp. Ông dùng định lý đó để tính đẳng thức trên $\mathbb{N}$, như trong @ex:eqvt-nat-codes.
