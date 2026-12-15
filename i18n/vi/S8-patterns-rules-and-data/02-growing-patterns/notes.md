---
title: "Ghi chú"
source: content/S8-patterns-rules-and-data/02-growing-patterns/notes.md
source_hash: "01a15614"
translator: agent
reviewed_by: ""
---

::: note {for=history}
Bạn có biết? Khoảng 2500 năm trước, các nhà toán học Hy Lạp tạo nên các số bằng những viên sỏi xếp thành hình. Họ gọi 1, 3, 6, 10 là các số tam giác và 1, 4, 9, 16 là các số hình vuông, theo hình dạng của những viên sỏi. Họ cũng biết rằng cộng các số lẻ thì được các số chính phương: họ đặt một chữ L bằng sỏi quanh một hình vuông để tạo hình vuông tiếp theo, như trong @fig:grw-squares.
:::

## Kiến thức này dẫn tới đâu

Ở Chương 3, bạn viết cách bạn nhìn một mẫu bằng một chữ cái: các que diêm của Ben trở thành $1 + 3 \times n$. Ở Chương 6, bạn vẽ bảng của một mẫu thành các điểm trên một lưới ô vuông. Các cuốn sách sau sẽ quay lại với các số chính phương, như diện tích của các hình vuông và như các số có căn bậc hai.

## Dành cho người lớn đọc sách cùng trẻ

Một mẫu tăng dần có thể được mô tả theo hai cách. Cách truy hồi nói cách tìm bước tiếp theo từ bước trước nó: “thêm 3 que”. Cách tường minh nói cách tìm một bước bất kỳ từ số thứ tự của nó: “một que và 3 que cho mỗi hình vuông”. Trẻ tìm ra cách truy hồi trước, và nó dùng được cho bước tiếp theo. Nó không dùng được cho bước 50, và nó dẫn tới lỗi nhân đôi ở @pit:grw-double. Chương này đưa trẻ sang cách tường minh thông qua cấu trúc của bức tranh: phần nào giữ nguyên, và phần nào lớn thêm theo số thứ tự của bước [@vandewalle2019]. Hãy đề nghị trẻ tô màu các phần, và nói bước 10 sẽ trông như thế nào, trước khi đếm. Hai trẻ nhìn cùng một mẫu theo hai cách, và có cùng một kết quả đếm, đã học được nhiều hơn một trẻ chỉ có một cách.
