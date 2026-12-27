---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/04-flows-cuts/notes.md
source_hash: "e13d2325"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ford và Fulkerson chứng minh định lý về luồng lớn nhất và lát cắt nhỏ nhất năm 1956 [@ford1956]. Trong cuốn sách năm 1962, họ trình bày luồng với các ứng dụng và với chi phí [@ford1962]. Gomory và Hu tìm ra cây các lát cắt năm 1961 [@gomoryhu1961], và Hu xét hai loại hàng năm 1963 [@hu1963]. Edmonds và Karp đưa ra các cận đa thức cho phương pháp đường tăng năm 1972 [@edmonds1972]. Phương pháp đẩy và gán nhãn lại là của Goldberg và Tarjan [@goldberg1988], và cách chọn các chu trình có trung bình nhỏ nhất cũng của họ [@goldbergtarjan1989]. Phép co ngẫu nhiên là của Karger [@karger1993]. Thứ tự kề lớn nhất được Stoer và Wagner dùng [@stoerwagner1997].

## Đi tiếp từ đây

Bài toán phân công trở lại trong Chương 5 và được giải ở đó bằng các cặp ghép. Chương 6 cần các lát cắt nhỏ nhất có số lẻ đỉnh ở một phía, và tìm chúng trong một cây Gomory-Hu. Các bất đẳng thức của @lem:fcut-cut-submodular là mẫu cho các hàm dưới môđun trong Chương 9. Trong Chương 12, một chương trình tìm các bất đẳng thức còn thiếu của bài toán người du lịch bằng một lát cắt cực tiểu toàn cục.

Còn một lát cắt nhỏ so với kích thước các phần của nó thì sao? Những *lát cắt thưa nhất* như thế, và những đồ thị không có lát cắt nào như thế, gọi là đồ thị giãn nở, là đề tài của các tập về giả ngẫu nhiên và về lý thuyết phổ của đồ thị.

## Sách khác

[@schrijver2003, Chapters 10 to 12 and 15] trình bày luồng, chi phí và các lát cắt nhỏ nhất cho mọi cặp, với các ghi chú lịch sử dài. [@kortevygen2018, Chapters 8 and 9] ngắn hơn. [@ahuja1993] có nhiều mô hình từ thực tế.

Mathlib có đồ thị và đồ thị có hướng [@mathlib2026]. Chúng tôi không tìm thấy ở đó các luồng, các lát cắt với khả năng thông qua hay các định lý của chương này.
