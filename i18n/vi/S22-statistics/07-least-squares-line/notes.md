---
title: Ghi chú
source: content/S22-statistics/07-least-squares-line/notes.md
source_hash: "2058c07d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phương pháp bình phương tối thiểu ra đời từ thiên văn học. Các nhà thiên văn có nhiều quan sát về một sao chổi hay một hành tinh hơn số ẩn, và các quan sát không khớp nhau hoàn toàn. Năm 1805, Adrien-Marie Legendre thêm một phụ lục vào một cuốn sách về quỹ đạo của các sao chổi [@legendre1805]. Trong đó, ông đề xuất chọn các ẩn sao cho tổng bình phương các sai số là nhỏ nhất, và ông đặt tên cho phương pháp. Ông dùng nó cho số liệu từ phép đo kinh tuyến đi qua Paris.

Năm 1809, Carl Friedrich Gauss công bố phương pháp này trong cuốn sách của ông về chuyển động của các hành tinh [@gauss1809]. Ông viết rằng ông đã dùng nó từ năm 1795. Legendre tức giận, và hai người tranh cãi về quyền ưu tiên trong nhiều năm. Stigler đã nghiên cứu các bức thư và sổ tay của Gauss. Ông tìm thấy những lý do để tin rằng Gauss đã dùng phương pháp này trước năm 1805. Nhưng Gauss đã không công bố nó, và công bố đầu tiên là của Legendre [@stigler1981]. Gauss cũng nối phương pháp này với đường cong chuẩn của Chương 4, và mối liên hệ này đã cho bình phương tối thiểu chỗ đứng của nó trong thống kê.

Từ hồi quy đến từ Francis Galton. Năm 1886, ông so sánh chiều cao của những người con đã trưởng thành với chiều cao trung bình của cha mẹ họ [@galton1886]. Ông thấy rằng cha mẹ cao có con cao, nhưng tính trung bình thì các con không cao bằng cha mẹ. Ông gọi điều này là “hồi quy về sự tầm thường” và vẽ đường thẳng của các trung bình nhóm. Stigler kể lại đường thẳng này đã trở thành đường thẳng bình phương tối thiểu của Legendre và Gauss như thế nào, qua công trình của Edgeworth, Pearson và Yule [@stigler1986]. Tên gọi đường hồi quy vẫn được giữ lại, dù đường thẳng không liên quan gì đến việc quay trở lại.

Năm 1973, Frank Anscombe dùng bốn bộ số liệu của mình để cho thấy cùng một đường thẳng có thể khớp với những số liệu có hình dạng khác nhau [@anscombe1973]. Lời khuyên của ông về việc vẽ biểu đồ các phần dư nay đã thành cách làm chuẩn.

## Đi tiếp đến đâu

Trong A1, đường thẳng bình phương tối thiểu là một phép chiếu: vectơ các giá trị $y$ được chiếu lên mặt phẳng sinh bởi vectơ gồm toàn số một và vectơ các giá trị $x$. Các phương trình chuẩn của chương đó là hai điều kiện của @thm:lsl-residuals. Cùng phương pháp đó khớp được một parabol, hay một mặt phẳng theo nhiều biến. Trong P1, các cặp đến từ các biến ngẫu nhiên, và đường thẳng trở thành dự đoán tuyến tính tốt nhất của một biến từ một biến khác. Các phép kiểm định của Chương 10 hỏi xem một hình mẫu trong một mẫu cho thấy một tác động thật hay chỉ là ngẫu nhiên.

## Các sách khác

Freedman, Pisani và Purves [@freedman2007] dành ba chương cho hồi quy. Các tác giả vẽ đồ thị của các trung bình, bàn về ngụy biện hồi quy với nhiều ví dụ thật, và gọi độ lệch chuẩn của các phần dư là sai số r.m.s. Diez, Çetinkaya-Rundel và Barr [@diez2019] trình bày đường thẳng, biểu đồ phần dư và $r^2$ trong Chương 8 của họ, với số liệu thật và phần mềm. Stigler [@stigler1986] kể trọn câu chuyện về bình phương tối thiểu và hồi quy.
