---
title: "Ghi chú"
source: content/G9-differential-topology/06-morse-theory/notes.md
source_hash: "99c176ba"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1925 Marston Morse công bố các bất đẳng thức cho các hàm của $n$ biến [@morse1925]. Cuốn sách năm 1934 của ông áp dụng lý thuyết này cho phép tính biến phân, với các đường trắc địa là các điểm tới hạn [@morse1934]. Trong các công trình này, phát biểu là về các con số: số điểm tới hạn với mỗi chỉ số được so sánh với các số liên thông của không gian.

Reeb tìm ra định lý về hai điểm tới hạn vào năm 1946 [@reeb1946], xem thêm cuốn sách của ông về các phân lá [@reeb1952]. Năm 1949 Thom gán cho mỗi điểm tới hạn một ô: tập các điểm chảy đến điểm tới hạn đó dọc theo một gradient [@thom1949]. Đó là các đĩa đi xuống mở của cuốn này. Phép dán các ô sai khác đồng luân, với một hàm như $F$ trong chứng minh của @thm:mrse-cell, là dạng mà qua đó các bài giảng của Milnor phổ biến lý thuyết này [@milnor1963]. Bott dùng nó trên các không gian các đường để tìm ra tính tuần hoàn của các nhóm đồng luân của các nhóm cổ điển [@bott1959]. Cũng trong năm đó, Andreotti và Frankel chứng minh định lý Lefschetz bằng bình phương khoảng cách [@andreottifrankel1959]. Bott kể rằng các bài giảng của Thom đã gợi ra chứng minh này [@bott1988].

Smale mở rộng các bất đẳng thức cho các dòng không nhất thiết đến từ một hàm [@smale1960]. Việc ông nghiên cứu các đĩa, và các cách mà đĩa đi lên và đĩa đi xuống gặp nhau, dẫn đến định lý của Chương 9. Bott kể câu chuyện này, cho đến công trình của Witten, trong một bài giảng năm 1988 [@bott1988]. Forman chuyển lý thuyết sang các phức tế bào [@forman1998]. Cách xử lý lần lượt từng đỉnh cùng với các ô thuộc về nó trong @alg:mrse-discrete-gradient gần với phương pháp của Robins, Wood và Sheppard cho ảnh số [@robinswoodsheppard2011].

## Đi tiếp từ đây

Chương 7 làm dày các ô. Khi đó một điểm tới hạn chỉ số $\lambda$ dán thêm một quai $D^\lambda \times D^{n-\lambda}$, và kết quả là một phát biểu sai khác vi phôi. Ở đó ma trận của ánh xạ biên được tìm từ các mặt cầu $S_-(p)$ và $S_+(q)$ trong một mức. Chương 9 loại bỏ các cặp điểm tới hạn, và Chương 10 dùng @thm:mrse-reeb cho các đa tạp không vi phôi với $S^7$.

T17 Phân tích dữ liệu tôpô cũng bắt đầu từ các tập mức dưới của một hàm. Cuốn đó theo dõi mỗi lớp đồng điều từ giá trị mà tại đó lớp xuất hiện đến giá trị mà tại đó lớp mất đi, và điều này cho nhiều hơn các con số của chương này. Khi có vô hạn chiều, các hàm mà các điểm tới hạn có chỉ số vô hạn cần một lý thuyết khác. Floer xây dựng lý thuyết đó trên phức @eq:mrse-flow-complex.

Mathlib [@mathlib2026] có luật quán tính cho các dạng toàn phương, công thức Taylor và các phức CW. Nhưng Mathlib không có hàm Morse, không có trường kiểu gradient và không có bất đẳng thức Morse. Lời giải của @exr:mrse-lean chứng minh trường hợp một biến.

## Sách khác

Phần I của cuốn sách của Milnor [@milnor1963] là nguồn cổ điển, và các Mục 6.4, 6.5 và 6.8 theo các chứng minh của cuốn đó ở phần lớn các điểm. Matsumoto [@matsumoto2002] đi chậm, với nhiều hình vẽ, và làm việc với các quai ngay từ đầu. Nicolaescu [@nicolaescu2011] trình bày các dòng, phức gồm các đường dòng và nhiều hàm đến từ hình học. Hirsch [@hirsch1976, Chương 6] và Kosinski [@kosinski1993] trình bày lý thuyết này như một phần của tôpô vi phân.
