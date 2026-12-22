---
title: "Ghi chú"
source: content/D5-coding-theory/01-codes-channel/notes.md
source_hash: "a176e6d5"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. E. Shannon đặt nền móng cho môn học năm 1948 với bài "A mathematical theory of communication" [@shannon1948]. Ông định nghĩa dung lượng của một kênh có nhiễu và chứng minh rằng đạt được mọi tốc độ nhỏ hơn dung lượng với xác suất thất bại nhỏ tùy ý, bằng một mã chọn ngẫu nhiên. Cũng bài báo đó đưa ra, làm ví dụ, một mã 7 bit sửa được một lỗi, và ghi công cho R. W. Hamming.

Hamming làm việc tại Bell Telephone Laboratories. Các máy tính rơle được chế tạo ở đó tự kiểm tra mình, và một lần kiểm tra thất bại vào ban đêm hoặc cuối tuần thường làm dừng một phép tính. Ông tìm các mã có thể tìm ra cả bit sai. Bài báo năm 1950 của ông đưa ra mã độ dài 7 với các bit kiểm tra ở các vị trí 1, 2 và 4 [@hamming1950]. Nó cũng đưa ra cách nhìn các mã trong khối lập phương, với khoảng cách ngày nay mang tên ông, và phép đếm các quả cầu rời nhau của @ex:chan-no-six.

M. J. E. Golay công bố một ghi chú dài một trang năm 1949 [@golay1949]. Nó đưa ra mã nhị phân độ dài 23 với $2^{12}$ từ mã sửa được ba lỗi và mã tam phân độ dài 11 với $3^6$ từ mã sửa được hai lỗi. Cả hai đạt dấu bằng trong phép đếm các quả cầu rời nhau, như $2^{12} \cdot V_2(23, 3) = 2^{23}$ cho thấy. Chương 3 xây dựng chúng.

Dạng chứng minh trong @sec:chan-shannon theo dạng trong sách của van Lint [@vanlint1999], cuốn sách cũng chặn số lỗi bằng bất đẳng thức Chebyshev.

## Đi tiếp từ đây

Chương 2 làm cho các mã trở thành tuyến tính, để một ma trận mô tả chúng và hội chứng giải mã chúng. Chương 3 xây dựng các mã Hamming và Golay và chỉ ra rằng các quả cầu của chúng lấp đầy không gian. Chương 4 chứng minh các cận của mặt phẳng tốc độ và khoảng cách tương đối bằng ước lượng entropy của @thm:chan-ball-entropy. Chương 13 gặp lại hàm $h_q$: một bộ giải mã danh sách có thể sửa một tỉ lệ $\rho$ lỗi ở mọi tốc độ nhỏ hơn $1 - h_q(\rho)$, một kết quả song sinh với $1 - h(p)$ của Shannon.

## Sách khác

[@vanlint1999, Chapter 2] chứng minh định lý Shannon cho kênh nhị phân đối xứng với cùng bộ giải mã. [@roth2006, Chapter 1] trình bày các kênh, mã khối và giải mã hợp lý cực đại. [@macwilliams1977] là cuốn sách tham khảo kinh điển của môn học, và chương đầu của nó bắt đầu từ cùng các ví dụ này.
