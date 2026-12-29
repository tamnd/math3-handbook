---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/notes.md
source_hash: "d4ec2b67"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tiên đề đơn trị là của Voevodsky, và mô hình trong các tập đơn hình là động lực của nó [@hottbook2013, Chapter 2, Notes]. Hofmann và Streicher trước đó đã đề xuất “tính ngoại diên của vũ trụ” từ mô hình grupoit của họ [@hofmann1998]. Các tương đương của họ là các nghịch đảo kèm hai đồng luân. Với các kiểu mà các đường của chúng không có cấu trúc bậc cao hơn, điều này không tạo ra khác biệt nào, còn với các kiểu khác, tiên đề ở dạng này sai [@hottbook2013, Chapter 2, Notes]. Voevodsky đã chứng minh rằng tính đơn trị kéo theo tính ngoại diên của hàm, và cuốn sách năm 2013 đưa ra một chứng minh đơn giản hơn, mà @sec:uafe-funext đi theo [@hottbook2013, Chapter 4, Notes]. Định nghĩa của một tương đương qua các thớ co rút được là của ông, và Joyal đề xuất các ánh xạ khả nghịch hai phía [@hottbook2013, Chapter 4, Notes]. Năm 2015, Voevodsky mô tả thư viện toán học của ông trong Coq, xây dựng trên nền tảng đơn trị [@voevodsky2015]. Kapulkin và Lumsdaine công bố mô hình đơn hình vào năm 2021 [@kapulkin2021]. Cohen, Coquand, Huber và Mörtberg đưa ra một lý thuyết kiểu lập phương trong đó tính đơn trị là một định lý [@cohen2018]. Shulman đăng các mô hình trong mọi $(\infty,1)$-topos dưới dạng một bản thảo vào năm 2019 [@shulman2019]. Năm 2026, Cavallo và Höfer chỉ ra rằng tính đơn trị phạm trù không cho tính ngoại diên của hàm [@cavallohofer2026].

## Đi tiếp từ đây

Chương 5 dùng tính ngoại diên của hàm để chứng minh rằng các bậc của các kiểu, từ các kiểu co rút được trở lên, đóng dưới các tích. Chương đó đọc @prop:uafe-universe-not-set theo ngôn ngữ của các bậc này. Các kiểu quy nạp bậc cao của Chương 6 có các tính chất phổ dụng ở dạng của @prop:uafe-universal. Các Chương 7 đến 10 định nghĩa các họ mã trên một kiểu qua các giá trị trong một vũ trụ. Tính đơn trị biến các tương đương thành các đường mà một họ như thế cần. Đó là cách Chương 8 tính các vòng của đường tròn. Trong F7, tiên đề đã được phát biểu và được chỉ ra là sai trong Lean (@thm:idty-not-lean). F10 có một bộ phân loại vật con, và @rem:uafe-object-classifier là khái niệm tương ứng cho các họ kiểu.

## Sách khác

Cuốn sách năm 2013 trình bày tiên đề trong các Mục 2.10, 4.8 và 4.9 của nó [@hottbook2013]. Thứ tự ở đó khác: cuốn sách giả thiết tính ngoại diên của hàm trước tính đơn trị, và chứng minh phép kéo theo ở cuối Chương 4 của nó. Sách của Rijke [@rijke2025] là một giáo trình nhập môn về toán học đơn trị với hơn 200 bài tập.
