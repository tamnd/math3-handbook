---
title: "Các mẫu lớn dần bằng chấm và gạch vuông"
source: content/S8-patterns-rules-and-data/02-growing-patterns/index.md
source_hash: "ad87dff1"
translator: agent
reviewed_by: ""
---

Lan xếp các hình chữ thập bằng gạch vuông. Mỗi hình chữ thập có một viên gạch ở giữa và bốn nhánh. @fig:grw-opening cho thấy ba hình chữ thập đầu tiên của bạn ấy. “Mỗi hình chữ thập lớn hơn hình trước nó,” Lan nói. “Hình chữ thập số 10 cần bao nhiêu viên gạch? Tớ chỉ có 30 viên.”

::: figure fig:grw-opening {fig=s8-grw-opening width=1}
Các hình chữ thập bằng gạch của Lan: bước 1, bước 2 và bước 3. Bước 10 trông như thế nào?
:::

Ở Chương 1, các mẫu lặp lại. Các mẫu này lớn dần: mỗi bước có nhiều gạch hơn bước trước nó. Trong chương này, bạn xếp các mẫu lớn dần, và học cách nhìn ra mỗi bước được tạo nên như thế nào. Khi đó bạn có thể tìm bước thứ 10, hay bước thứ 50, mà không cần xếp nó.

## Mục tiêu

Trong chương này, bạn học cách:

- xếp bước tiếp theo của một mẫu tăng dần;
- nhìn ra phần giữ nguyên và phần lớn thêm của mỗi bước;
- đếm một bước theo nhiều hơn một cách, và kiểm tra rằng các kết quả đếm khớp nhau;
- xếp các số chính phương và các số tam giác bằng chấm;
- tìm bước thứ 10 của một mẫu mà không cần vẽ nó.

## Trước khi bắt đầu

Bạn biết tìm bước nhảy của một dãy và dùng một quy tắc bước (@sec:nxt-step-rule, @sec:nxt-find-jump). Bạn thuộc bảng cửu chương (@sec:table-of-nine). Bạn biết tìm diện tích của một hình chữ nhật bằng số hàng nhân số ô (@sec:rows-times-squares).

::: note {for=parents}
Mục tiêu của chương này là nhìn ra cấu trúc trong một mẫu tăng dần: phần nào giữ nguyên, và phần nào lớn thêm theo số thứ tự của bước. Một trẻ nhìn hình chữ thập là “một viên gạch ở giữa và bốn nhánh, mỗi nhánh 3 viên” có thể xếp bước 10 trong đầu: một viên gạch và bốn nhánh, mỗi nhánh 10 viên. Cách nhìn này là cây cầu dẫn tới quy tắc viết bằng chữ cái ở Chương 3. Những lỗi thường gặp là đếm từng bước một mà không tìm cấu trúc, và nhân đôi số đếm của bước 5 để có số đếm của bước 10. Cách giúp trẻ: xếp các mẫu bằng gạch vuông, đồng xu hoặc que diêm, và hỏi “Con nhìn nó như thế nào? Bước 3 nằm ở đâu trong bước 4?”
:::
