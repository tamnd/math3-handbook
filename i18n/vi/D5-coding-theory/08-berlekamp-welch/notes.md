---
title: "Ghi chú"
source: content/D5-coding-theory/08-berlekamp-welch/notes.md
source_hash: "81219d54"
translator: agent
reviewed_by: ""
---

## Lịch sử

W. W. Peterson đưa ra bộ giải mã đầu tiên cho mã BCH nhị phân năm 1960, bằng các phương trình tuyến tính theo các hội chứng [@peterson1960]. D. Gorenstein và N. Zierler mở rộng nó cho các bảng chữ cái lớn hơn năm 1961 [@gorensteinzierler1961]. G. D. Forney cải tiến cách tính các giá trị lỗi và thêm các lỗi xóa năm 1965 [@forney1965]. Cuốn sách năm 1968 của E. R. Berlekamp chứa thuật toán lặp của ông [@berlekamp1968]. J. L. Massey chỉ ra năm 1969 rằng thuật toán này tìm được thanh ghi dịch ngắn nhất cho mọi dãy hữu hạn [@massey1969]. Năm 1975, Y. Sugiyama và các đồng tác giả giải phương trình khóa bằng thuật toán Euclid, cho các mã Goppa [@sugiyama1975].

L. R. Welch và Berlekamp nộp đơn xin bằng sáng chế cho một bộ giải mã không dùng hội chứng năm 1983. Bằng được cấp năm 1986 với số hiệu bằng sáng chế Mỹ 4,633,470. Dạng ngắn gọn với hai đa thức $E$ và $N$ theo cách trình bày của P. Gemmell và M. Sudan [@gemmellsudan1992].

## Đi tiếp từ đây

Chương 13 bắt đầu từ các phương trình của Mục 8.2 và giải mã vượt quá một nửa khoảng cách tối thiểu. Độ phức tạp tuyến tính cũng đo mức dễ đoán của một dòng bit, vì chỉ cần $2L$ số hạng là đủ.

## Sách khác

Cuốn [@roth2006] dẫn ra các bộ giải mã cho mã Reed-Solomon tổng quát, và cuốn [@macwilliams1977] dẫn ra chúng cho mã BCH.
