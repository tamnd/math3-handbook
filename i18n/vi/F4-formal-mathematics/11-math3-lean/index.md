---
title: math3-lean được dựng, liên kết với sách và kiểm tra như thế nào
source: content/F4-formal-mathematics/11-math3-lean/index.md
source_hash: "708a7b00"
translator: agent
reviewed_by: ""
---

Các tập của bộ sách này phát biểu các định nghĩa và định lý của chúng bằng Markdown, và một dự án Lean riêng chứng minh chúng. Dự án đó là math3-lean. Chương 10 nhìn các dự án lớn từ bên ngoài. Chương này nhìn một dự án từ bên trong. Nó cho thấy cách sắp xếp các tệp, liên kết của mỗi khai báo Lean với một nhãn của sách, các chương trình kiểm tra các liên kết, và việc ghim vào một phiên bản của Lean và Mathlib. @fig:m3l-opening cho thấy ý tưởng.

::: figure fig:m3l-opening {fig=f4-m3l-opening width=1.0}
Ba liên kết giữa sổ tay và math3-lean. Bên trái là các nhãn của A1 Đại số tuyến tính như chúng xuất hiện trong Markdown. Bên phải là các khai báo Lean mang cùng các nhãn đó. Chương trình `bookexport` gom các liên kết vào `book.json`, và tệp `EDITION` của sổ tay ghim commit của math3-lean mà sách dùng. Mọi tên đều lấy từ commit đó.
:::

Mục 11.1 cho thấy cách sắp xếp các thư viện. Mục 11.2 định nghĩa một liên kết và thuộc tính `book` tạo ra nó. Mục 11.3 trình bày các bước kiểm tra chạy trên mỗi thay đổi. Mục 11.4 giải thích việc ghim bộ công cụ và những gì một phiên bản mới của Mathlib làm hỏng. Mục 11.5 theo một phát biểu và một bài tập từ sách sang Lean và quay lại.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm khai báo Lean của một phát biểu của sách, cùng với tệp, các dòng và trạng thái của nó;
- đọc `lakefile.toml`, `volumes.json` và một mục của `book.json`;
- liên kết một khai báo với một nhãn, và nói `checkaxioms` và `checkimports` từ chối những gì;
- giải thích một lần ghim bộ công cụ, và sửa một tệp sau khi Mathlib đổi tên một bổ đề;
- viết một khung bài tập và lời giải của nó theo dạng của math3-lean.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 5 của cuốn sách này: `sorry` và `#print axioms` (@def:ide-sorry), các tiên đề chuẩn (@def:tac-standard-axioms), không gian tên và đồ thị import của Mathlib (@def:mlib-import-graph). Chương 10 có ích, nhưng chương này không dùng nó. Để chạy các bài tập trong Lean, bạn cần một bản checkout của math3-lean và khoảng 5 GB đĩa cho bộ đệm Mathlib.
