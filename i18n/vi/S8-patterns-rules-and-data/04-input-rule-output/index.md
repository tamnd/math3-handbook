---
title: "Đầu vào, quy tắc, đầu ra: các bảng"
source: content/S8-patterns-rules-and-data/04-input-rule-output/index.md
source_hash: "988599f8"
translator: agent
reviewed_by: ""
---

Ben làm một cỗ máy từ một hộp các-tông. Lan viết một số lên một tấm thẻ và cho nó vào bên trái. Ben ngồi bên trong, làm gì đó với số ấy, và một tấm thẻ mới đi ra ở bên phải. Lan cho 3 vào, và 7 đi ra. Bạn ấy cho 10 vào, và 21 đi ra. @fig:iro-opening cho thấy cỗ máy đó. “Cỗ máy của cậu làm gì vậy?” Lan hỏi. “Cậu tự tìm ra đi,” Ben nói.

::: figure fig:iro-opening {fig=s8-iro-opening width=1}
Cỗ máy hộp các-tông của Ben. 3 đi vào thì 7 đi ra; 10 đi vào thì 21 đi ra. Quy tắc bên trong là gì?
:::

Ở Chương 3, bạn đã dùng một quy tắc có chữ cái để tìm bước 100. Trong chương này, bạn xem một quy tắc như một cỗ máy: một số đi vào, quy tắc làm việc với số đó, và một số đi ra. Bạn ghi số đi vào và số đi ra vào một bảng. Rồi bạn tìm một quy tắc bị giấu từ bảng của nó, và cho một cỗ máy chạy ngược.

## Mục tiêu

Trong chương này, bạn học cách:

- dùng một cỗ máy số có một bước hoặc hai bước;
- điền một bảng các số đi vào và đi ra;
- tìm quy tắc của một cỗ máy từ bảng của nó, và thử lại quy tắc;
- cho một cỗ máy chạy ngược, để tìm số đã đi vào;
- dùng các quy tắc trong cuộc sống, chẳng hạn giá tiền và giá cước.

## Trước khi bắt đầu

Bạn tính được giá trị của một quy tắc có chữ cái, chẳng hạn $3n + 1$ (@sec:ltr-hundredth). Bạn biết rằng phép chia làm ngược phép nhân (@sec:divide-with-the-tables), và phép cộng làm ngược phép trừ (@sec:undo-to-check). Bạn tìm được bước nhảy của một dãy (@sec:nxt-find-jump).

::: note {for=parents}
Một cỗ máy số là một hình ảnh gần gũi của hàm số: mỗi số đi vào cho đúng một số đi ra. Bảng đầu vào và đầu ra là công cụ chính của chương, vì nó dẫn tới các đồ thị ở Chương 6 và tới các hàm số ở những cuốn sách sau. Các lỗi hay gặp là chỉ thử một quy tắc đoán được trên một cặp số, và làm ngược một cỗ máy hai bước theo sai thứ tự. Cách giúp trẻ: hãy chơi “Đoán quy tắc của tớ” bên bàn ăn hay trên xe, và đề nghị trẻ thử mỗi lần đoán trên mọi cặp số trước khi nói ra.
:::
