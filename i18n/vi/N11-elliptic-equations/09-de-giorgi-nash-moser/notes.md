---
title: "Ghi chú"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/notes.md
source_hash: "56e6c35b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài toán thứ mười chín của Hilbert có từ năm 1900 [@hilbert1902b]. Năm 1904, Bernstein chứng minh rằng trong mặt phẳng, các nghiệm có đạo hàm liên tục đến cấp ba là giải tích [@bernstein1904]. Trong năm mươi năm tiếp theo, giả thiết ngày càng yếu đi. Năm 1938, Morrey chỉ cần năng lượng hữu hạn, nhưng chỉ trong mặt phẳng [@morrey1938].

De Giorgi lấp khoảng trống trong mọi số chiều. Bài báo của ông xuất hiện năm 1957 trong các công trình của viện hàn lâm Torino [@degiorgi1957], và ít người ở ngoài nước Ý thấy nó ngay. Nash làm việc ở New York về cùng câu hỏi đó và cũng giải được nó, trước hết cho phương trình truyền nhiệt [@nash1958]. Ông chỉ biết đến chứng minh của De Giorgi sau khi đã có chứng minh của mình.

Moser đưa ra chứng minh bằng các lũy thừa năm 1960 [@moser1960]. Một năm sau, ông chứng minh bất đẳng thức Harnack [@moser1961]. Bổ đề của John và Nirenberg, được chứa trong @lem:ecz-exponential, ra đời cùng thời và cùng nơi, và nó cho ông cầu nối giữa các số mũ âm và dương. Stampacchia xây dựng lý thuyết cho các giá trị biên và cho dữ liệu trong các không gian Lebesgue [@stampacchia1965]. Cùng với Littman và Weinberger, ông tìm ra các cận cho hàm Green và các điểm biên chính quy [@littman1963]. Năm 1982, Grüter và Widman mở rộng các cận này [@gruterwidman1982]. Các cận của Aronson cho nhân nhiệt có từ năm 1967 [@aronson1967]. Piccinini và Spagnolo tìm ra các số mũ tốt nhất trong mặt phẳng [@piccininispagnolo1972].

Keller chứng minh một hệ thức giữa hai độ dẫn nhiệt trung bình trong mặt phẳng, của một hỗn hợp và của hỗn hợp với hai vật liệu đổi chỗ [@keller1964]. Giá trị $\sqrt{ab}$ của bàn cờ là một trường hợp riêng. Thuần nhất hóa bằng các hàm thử dao động là công của Tartar trong những năm 1970.

## Đi tiếp từ đây

Chương 10 chứng minh ước lượng Hölder cho các phương trình không có dạng divergence. Ở đó không hàm thử nào giúp được, và chứng minh dùng các parabol tiếp xúc và các hình lập phương. Chương 11 dùng @thm:edg-holder và @lem:edg-caccioppoli cho các phương trình tựa tuyến tính: khi đó một cận của $\nabla u$ là đủ để nghiệm trơn. Chương 12 cho thấy việc chỉ có một phương trình là cốt yếu.

N17 tiếp tục với các hàm cực tiểu. N22 nghiên cứu cùng các ước lượng này cho phương trình truyền nhiệt, như Nash đã làm.

## Sách khác

[@gilbargtrudinger2001, Chương 8] có các cận, bất đẳng thức Harnack yếu và ước lượng tại biên, với mọi số hạng cấp thấp. [@hanlin2011, Chương 4] có cả hai chứng minh đặt cạnh nhau. [@giaquinta1983] xét các hàm cực tiểu và các hệ. [@evans2010, Mục 8.3] có bước đầu tiên của @thm:edg-smooth, các đạo hàm cấp hai của một hàm cực tiểu.

Mathlib không có định lý này [@mathlib2026]. Một bản thảo ngày 7 tháng 4 năm 2026 của Armstrong và Kempe mô tả một chứng minh trong Lean cho cận địa phương, cả hai bất đẳng thức Harnack và ước lượng Hölder bên trong miền, với $n \ge 3$ [@armstrongkempe2026]. Vào lúc viết, bản thảo này chưa được phản biện, và mã của nó không phải là một phần của Mathlib. @exr:edg-lean-sequence chỉ yêu cầu bổ đề về các dãy số.
