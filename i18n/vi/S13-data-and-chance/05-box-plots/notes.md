---
title: Ghi chú
source: content/S13-data-and-chance/05-box-plots/notes.md
source_hash: "c0bba9cd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Với một phần của toán học nhà trường, biểu đồ hộp còn khá trẻ. Nhà thống kê người Mỹ John Tukey đã vẽ nó trong cuốn sách *Exploratory Data Analysis* năm 1977 của ông, dưới tên gọi “box-and-whisker plot”, tức biểu đồ hộp và râu [@tukey1977]. Tukey muốn có những hình vẽ mà một người có thể vẽ nhanh bằng bút chì, để nhìn dữ liệu trước khi làm bất kỳ phép tính dài nào. Hộp của ông được vẽ giữa hai “bản lề”, những số gần với các tứ phân vị của chúng ta. Ông cũng dùng các ngưỡng cách các bản lề một lần rưỡi chiều dài hộp, và đánh dấu các giá trị nằm ngoài chúng là những giá trị cần xem lại [@tukey1977]. Ngày nay máy tính cầm tay và máy tính vẽ biểu đồ hộp trong chớp mắt, và hình vẽ này đã lan đến báo chí và sách giáo khoa khắp thế giới.

::: note {for=history}
Bạn có biết? Tukey cũng đặt ra từ “bit”, viết tắt của “binary digit” (chữ số nhị phân), để chỉ số 0 hoặc 1 mà máy tính lưu trữ. Từ này được in lần đầu năm 1948, trong một bài báo nổi tiếng về truyền thông của Claude Shannon [@miller2026b].
:::

## Kiến thức này dẫn tới đâu

Chương 6 lấy các mẫu từ một nhóm lớn và hỏi các số trung vị và các tứ phân vị của chúng dao động đến đâu; các biểu đồ hộp song song của nhiều mẫu cho thấy điều này ngay lập tức. Trong các tập sau về thống kê, biểu đồ hộp so sánh nhiều nhóm cùng lúc, và câu hỏi trở thành liệu sự khác biệt giữa hai nhóm có lớn hơn mức mà sự ngẫu nhiên tạo ra hay không. Quy tắc 1.5 × IQR là một trong nhiều quy tắc cho giá trị ngoại lai. Các tập sau sẽ gặp một quy tắc dùng số trung bình cộng và độ lệch chuẩn thay vào đó.

## Sách tham khảo

Tukey [@tukey1977] vẽ biểu đồ hộp bằng tay bên cạnh các biểu đồ thân và lá, và các ví dụ của ông lấy từ khoa học và đời sống hằng ngày. Freedman, Pisani và Purves [@freedman2007] mô tả dữ liệu bằng số trung vị và các phân vị, và cảnh báo việc suy diễn quá nhiều từ một bản tóm tắt. Rusczyk, Patrick và Boppana [@rusczyk2011] hỏi số trung vị và khoảng biến thiên của một danh sách thay đổi thế nào khi thêm hoặc bớt giá trị. Kodaira [@kodaira1992] so sánh hai nhóm dữ liệu qua bảng tần số và biểu đồ tần số ghép nhóm của chúng.
