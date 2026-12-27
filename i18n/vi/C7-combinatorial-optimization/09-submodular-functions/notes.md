---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/09-submodular-functions/notes.md
source_hash: "263b7db5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Edmonds nghiên cứu các tập đa diện có vế phải dưới môđun vào năm 1970. Bài báo của ông có thuật toán tham lam cho chúng và định lý về hai hàm; chúng tôi trích dẫn bản in lại năm 2003 [@edmonds1970]. Wolfe công bố phương pháp tìm điểm gần nhất trong một đa diện vào năm 1976, cho các đa diện nói chung [@wolfe1976]. Nemhauser, Wolsey và Fisher phân tích cách chọn tham lam cho một hàm đơn điệu vào năm 1978 [@nemhauserwolseyfisher1978].

Năm 1981, Grötschel, Lovász và Schrijver cho thấy phương pháp ellipsoid tìm một tập có giá trị nhỏ nhất trong thời gian đa thức như thế nào [@grotschellovaszschrijver1981]. Lovász viết về các hàm dưới môđun và tính lồi trong một bài tổng quan năm 1983 [@lovasz1983]. Phép mở rộng ngày nay mang tên ông nằm trong bài đó. Định lý tách rời rạc bắt nguồn từ một bài báo năm 1982 của Frank [@frank1982]. Năm 1985, Cunningham công bố một bài báo về cực tiểu hóa hàm dưới môđun [@cunningham1985]. Thuật toán của Schrijver và thuật toán của Iwata, Fleischer và Fujishige xuất hiện vào các năm 2000 và 2001 [@schrijver2000; @iwatafleischerfujishige2001]. Thuật toán của Queyranne cho các hàm đối xứng có từ năm 1998 [@queyranne1998].

## Đi tiếp từ đây

Cần bao nhiêu câu hỏi để tìm giá trị nhỏ nhất? Với các giá trị nguyên có trị tuyệt đối không quá $M$, có một thuật toán dùng khoảng $n M^3 \log n$ câu hỏi [@chakrabarty2017]. Theo chiều ngược lại, mỗi thuật toán tất định cần ít nhất một hằng số nhân với $n \log n$ câu hỏi [@chakrabartygraur2022]. Tính đến ngày 27 tháng 12 năm 2026, chúng tôi không tìm thấy cận dưới nào lớn hơn khi mỗi lần chỉ hỏi một câu.

C34 nghiên cứu các món hàng có giá trị dưới môđun: một người mua trả ít hơn cho một món thêm nếu đã có nhiều món hơn. D13 xem xét chính các matroid. Trong thống kê và học máy, hàm phủ và entropy giúp chọn một vài vị trí đo tốt, và [@bach2013] cho thấy thêm nhiều ứng dụng loại này.

## Sách khác

[@schrijver2003, Chapters 44 to 49] trình bày các hàm dưới môđun, cách cực tiểu hóa chúng và trường hợp hai hàm. Chương 60 của sách đó có các hàm dưới môđun trên đồ thị có hướng. Cuốn sách [@fujishige2005] viết về toàn bộ chủ đề này, với nhiều kết quả về đa diện cơ sở và điểm gần nhất của nó. Về phương pháp ellipsoid, xem [@grotschellovaszschrijver1988, Chapter 10]. [@bach2013] xuất phát từ giải tích lồi và so sánh các thuật toán cực tiểu hóa.

Theo những gì chúng tôi tìm thấy, Mathlib không có định nghĩa tổng quát nào về một hàm dưới môđun trên các tập hợp [@mathlib2026]. Nó có đẳng thức cho kích thước của hai tập dưới tên `Finset.card_union_add_card_inter`, và bất đẳng thức dưới môđun cho hạng của một matroid dưới tên `Matroid.eRk_inter_add_eRk_union_le`.
