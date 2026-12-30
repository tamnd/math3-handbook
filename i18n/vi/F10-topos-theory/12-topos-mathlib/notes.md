---
title: "Ghi chú"
source: content/F10-topos-theory/12-topos-mathlib/notes.md
source_hash: "31fd2fe9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các ngày dưới đây lấy từ các dòng bản quyền ở đầu mỗi tệp, và các tên là các tác giả mà các dòng này nêu. Sàng, tôpô Grothendieck, cơ sở và điều kiện bó cho các kiểu xuất hiện năm 2020, do Bhavik Mehta và Edward Ayers viết. Tệp `Sites/Sheaf.lean` là của Kevin Buzzard và Bhavik Mehta. Đó là thư viện Lean 3 mà bài báo năm 2020 mô tả [@mathlib2020]. Năm 2021, Adam Topaz viết phép dựng cộng và tính khớp trái của nó. Cùng năm đó, Andrew Yang viết các hàm tử bảo toàn phủ, các hàm tử phẳng và tệp đầu tiên về các site con trù mật. Dagur Asgeirsson viết tệp hiện nay về phép bó hóa năm 2023, và Adam Topaz viết các vật cô đặc cùng năm đó. Joël Riou viết các hàm tử liên tục giữa các site năm 2024 và các điểm của site năm 2025, và năm 2026 viết các điểm của các không gian. Bộ phân loại vật con xuất hiện năm 2024, do Charlie Conneen, Pablo Donato và Klaus Gy viết, và Pablo Donato viết tiền bó các vật con năm 2025. Edward van de Meent viết các bộ phân loại của các tiền bó và các bó năm 2026. Benoît Guillemet và Christian Merten viết các quan hệ tương đương hữu hiệu cùng năm đó. Trong khoảng thời gian này, thư viện chuyển sang Lean 4, và sách này cố định một phiên bản của nó [@mathlib2026].

## Đi tiếp từ đây

Về thư viện, các thư mục `CategoryTheory/Sites` và `CategoryTheory/Topos` là nơi để bắt đầu, với @fig:tmlb-import-graph làm bản đồ. Các chỗ còn thiếu của Mục 12.7 là các việc dành cho người đóng góp, và cấu trúc cho các cấu xạ hình học là bước đầu tiên tự nhiên.

## Sách khác

Mười tệp của Mathlib về site trích dẫn *Elephant* [@johnstone2002], trong đó có tệp của bổ đề so sánh. Mac Lane và Moerdijk [@maclanemoerdijk1992] trình bày các bó trên các site nhỏ, như Chương 3. SGA 4 [@artingrothendieckverdier1972] là nguồn của các từ “liên tục” và “đối liên tục” theo nghĩa của Mục 12.6.
