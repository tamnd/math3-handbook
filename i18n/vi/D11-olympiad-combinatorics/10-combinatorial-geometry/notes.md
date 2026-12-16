---
title: Ghi chú
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/notes.md
source_hash: "e4677f65"
translator: agent
reviewed_by: ""
---

## Lịch sử

Đầu thập niên 1930, E. Klein hỏi liệu nhiều điểm ở vị trí tổng quát có nhất thiết chứa các đỉnh của một đa giác lồi có $n$ đỉnh hay không. Bà chứng minh rằng năm điểm chứa một tứ giác lồi. P. Erdős và G. Szekeres trả lời câu hỏi của bà năm 1935, và bài báo của họ cho biết E. Makai đã chứng minh rằng chín điểm chứa một ngũ giác lồi [@erdos1935]. Chứng minh đầu tiên được công bố cho trường hợp chín điểm là của J. D. Kalbfleisch, J. G. Kalbfleisch và R. G. Stanton [@kalbfleisch1970], và đó là @exr:cgeo-pentagon-nine.

Chuỗi đơn điệu của @alg:cgeo-hull là của A. M. Andrew, người công bố nó năm 1979 như một biến thể của một phương pháp trước đó sắp xếp các điểm theo góc [@andrew1979]. Nó chỉ cần dấu của @eq:cgeo-cross, nên với tọa độ nguyên nó không có sai số làm tròn.

Năm 1973, V. Klee hỏi một phòng tranh có $n$ đỉnh cần bao nhiêu người canh. Hai năm sau, V. Chvátal chứng minh rằng $\lfloor n/3 \rfloor$ người canh luôn là đủ [@chvatal1975]. Chứng minh của ông cắt đa giác một cách cẩn thận. S. Fisk tìm ra chứng minh bằng ba màu năm 1978, và nó chiếm một trang tạp chí [@fisk1978].

G. Pick công bố công thức của ông cho diện tích của một đa giác lưới tại Praha năm 1899 [@pick1899]. J. E. Reeve chỉ ra năm 1957 rằng không có công thức nào như vậy cho các khối đa diện lưới trong không gian, với các tứ diện của @exr:cgeo-reeve, và ông tìm ra một công thức cũng đếm các điểm của một lưới mịn hơn [@reeve1957].

Ba bài toán có tên đến từ kỳ thi Olympic Toán học Quốc tế. Đa giác 2006 cạnh của @prop:cgeo-isosceles là Bài 2 của kỳ thi Olympic lần thứ 47, tổ chức tại Ljubljana năm 2006 [@imo2006]. Cối xay gió của @prop:cgeo-windmill là Bài 2 của kỳ thi Olympic lần thứ 52, tổ chức tại Amsterdam năm 2011 [@imo2011]. Các điểm đỏ và xanh của @prop:cgeo-colombian là Bài 2 của kỳ thi Olympic lần thứ 54, tổ chức tại Santa Marta năm 2013 [@imo2013].

## Đi tiếp từ đây

G26, Hình học lồi, nghiên cứu các tập lồi trong mọi số chiều: các định lý của Helly, Radon và Carathéodory, các đa diện lồi, và thể tích của tổng các vật thể lồi. D13 đếm các miền của các cách sắp xếp đường thẳng và siêu phẳng bằng đa thức đặc trưng, cho ra @prop:cgeo-bounded và dạng của nó trong số chiều cao hơn. D23 chặn số liên thuộc giữa điểm và đường thẳng bằng định lý Szemerédi-Trotter và bổ đề giao cắt, những công cụ cũng chặn trên số đường thẳng chia đôi của @exr:cgeo-halving-count. D12 chứng minh rằng việc sắp xếp cần khoảng $n \log_2 n$ phép so sánh, và bao lồi cũng cần chừng ấy, vì một thuật toán tính bao lồi có thể sắp xếp các số được đặt trên một parabol.

Câu hỏi của Klein vẫn còn mở. Erdős và Szekeres phỏng đoán rằng $2^{n-2} + 1$ điểm ở vị trí tổng quát luôn chứa một đa giác lồi có $n$ đỉnh. A. Suk chứng minh năm 2017 rằng $2^{n + o(n)}$ điểm là đủ, và D23 kể phần này của câu chuyện.

## Sách khác

[@engel1998] có các chương về nguyên lý cực hạn và về bất biến với nhiều bài toán về điểm, đường thẳng và đa giác. [@zeitz2017] xem bao lồi và đường thẳng quay là công cụ giải toán, với một số bài toán Olympic hình học không cần đến hình học nào ngoài hai phía của một đường thẳng.
