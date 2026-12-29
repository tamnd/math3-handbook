---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/notes.md
source_hash: "06a306e5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Martin-Löf trình bày lý thuyết kiểu trực giác của ông tại Logic Colloquium năm 1973, và bài báo xuất hiện vào năm 1975 [@martinlof1975]. Lý thuyết đó có một dãy vũ trụ thay cho một kiểu của mọi kiểu. Nó cũng có các kiểu đồng nhất cùng hàm khử của chúng [@hottbook2013, Chapter 2, Notes]. Các bài giảng của ông ở Padua vào tháng 6 năm 1980 trở thành cuốn sách [@martinlof1984], do Sambin ghi chép.

Lý thuyết này có một phiên bản nội hàm và một phiên bản ngoại diên. Trong phiên bản ngoại diên, từ một đường ta được một phán đoán, và mỗi kiểu có tính chất như một tập hợp. Cuốn sách năm 2013 dựa trên phiên bản nội hàm. Nó lấy quy tắc η của các hàm làm phán đoán, và bỏ các quy tắc η của các cặp và của các đường [@hottbook2013, Chapter 1, Notes]. Streicher đặt tên cho tiên đề K theo J, tên cũ của hàm khử của các kiểu đồng nhất [@hottbook2013, Chapter 7, Notes]. Quy tắc với một đầu mút cố định là của Paulin-Mohring. Hofmann đã suy ra nó từ J mà không dùng vũ trụ nào [@hottbook2013, Chapter 1, Notes].

Hofmann và Streicher đọc mỗi kiểu như một grupoit, và đưa ra một kiểu có hai vòng khác nhau tại một điểm. Vậy K không suy ra được từ các quy tắc [@hofmann1998]. Bài báo xuất hiện vào năm 1998. Awodey và Warren đọc kiểu đồng nhất của một kiểu như vật đường của nó trong một phạm trù mô hình [@awodey2009]. Tiên đề đơn trị là của Voevodsky [@hottbook2013, Chapter 2, Notes], và Kapulkin và Lumsdaine đã trình bày chi tiết mô hình của ông trong các tập đơn hình Kan [@kapulkin2021].

## Đi tiếp từ đây

Chương 2 nối các đường, đảo ngược chúng, áp dụng các hàm cho chúng và chuyển các phần tử dọc theo chúng, và chứng minh các luật grupoit bằng quy nạp đường. Chương 3 biến các cặp ánh xạ của @sec:mltt-data thành các tương đương. Chương 4 phát biểu tiên đề đơn trị của @sec:mltt-axioms, chứng minh tính ngoại diên của hàm từ đó, và đếm các phần tử của kiểu $\mathbf{2} = \mathbf{2}$ đã gặp ở mục mở đầu. Chương 5 xếp loại các kiểu theo bậc của các đường của chúng, và một tập hợp là một kiểu trong đó mỗi vòng bằng $\mathrm{refl}$. Các Chương 6 và 7 thêm những dòng cuối trong bảng của @sec:mltt-axioms, tức là các kiểu quy nạp bậc cao và các phép chặt cụt. Chương 8 dùng các số nguyên của @sec:mltt-data làm các vòng của đường tròn.

## Sách khác

[@hottbook2013, Chapter 1] đưa ra cùng các quy tắc theo một thứ tự khác, với các kiểu đồng nhất ở cuối. Ở đó không có kiểu các số nguyên. [@hottbook2013, Appendix A] viết ra các quy tắc của nó hai lần, theo hai phong cách hình thức. [@rijke2025] bắt đầu từ lý thuyết kiểu phụ thuộc của Martin-Löf mà không đòi hỏi kiến thức chuẩn bị nào, và có nhiều bài tập về các kiểu của chương này. [@martinlof1984] là bản trình bày ngắn kinh điển về lý thuyết này, do chính tác giả của nó viết.
