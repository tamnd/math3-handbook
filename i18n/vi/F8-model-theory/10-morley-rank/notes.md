---
title: "Ghi chú"
source: content/F8-model-theory/10-morley-rank/notes.md
source_hash: "59e0a7bb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Morley đưa ra hạng trong công trình của ông về tính phạm trù, trong luận án năm 1962 và trong bài báo năm 1965 [@morley1965]. Các bài giảng của Kruckman kể lại câu chuyện này [@kruckman2022]. Morley gọi hạng này là “hạng siêu việt” (transcendental rank), còn tên ông đặt cho một lý thuyết mà trong đó mỗi công thức có hạng, “siêu việt hoàn toàn”, vẫn được dùng đến nay. Các tập cực tiểu mạnh và số chiều của chúng đến từ luận án của Marsh năm 1966. Năm 1971, Baldwin và Lachlan phát triển tiếp từ luận án ấy và gán một số chiều cho mỗi mô hình của một lý thuyết phạm trù ở các cỡ không đếm được [@baldwinlachlan1971].

Macintyre chứng minh định lý của ông về các trường vào năm 1971 [@macintyre1971]. Năm 1980, Cherlin và Shelah mở rộng định lý này cho các trường siêu ổn định, một lớp lớn hơn [@cherlinshelah1980]. Năm 1975, Reineke chứng minh rằng một nhóm có hạng $1$ có một nhóm con abel có chỉ số hữu hạn [@reineke1975]. Cherlin chỉ ra rằng một nhóm có hạng $2$ có một nhóm con giải được có chỉ số hữu hạn [@cherlin1979]. Một bài tổng quan của Tent liệt kê các kết quả này và các kết quả về hạng $3$ [@tent2026].

Một tiền hình học hữu hạn là một *matroid*, một đối tượng của tổ hợp. Thư viện Mathlib có bao đóng của một matroid dưới tên `Matroid.closure`, tính hữu hạn cho các matroid vô hạn dưới tên `Matroid.Finitary`, và matroid của sự độc lập đại số dưới tên `AlgebraicIndependent.matroid` [@mathlib2026].

## Câu hỏi mở

Giả thuyết của Cherlin và Zilber còn mở. Định lý chính trong cuốn sách của Altınel, Borovik và Cherlin là trường hợp có một $2$-nhóm con abel sơ cấp vô hạn [@altinelborovikcherlin2008]. Bài tổng quan của Tent gọi trường hợp tổng quát là “vẫn còn hoàn toàn mở” [@tent2026].

*Giả thuyết về các trường ổn định* nói rằng mỗi trường ổn định vô hạn đều đóng tách được. Trong một bản thảo ngày 23 tháng 11 năm 2026, Conant, Freitag và Terry tuyên bố có một chứng minh cho đặc số dương. Ye là một tác giả của phiên bản thứ hai của bản thảo này, ngày 3 tháng 12 [@conantfreitagterry2026]. Các tác giả nói rằng họ tìm ra chứng minh với ChatGPT và đã tự viết lại nó. Bản thảo này chưa được bình duyệt. Ta đã đọc phần mở đầu của nó vào ngày 27 tháng 12 năm 2026.

## Đi tiếp từ đây

Chương 11 chứng minh định lý Morley về tính phạm trù, với các tập cực tiểu mạnh và số chiều của chúng. Chương 12 nghiên cứu các lý thuyết ổn định, trong đó một kiểu vẫn định nghĩa được nhưng có thể không có một hạng nhận giá trị là các số thứ tự.

## Sách khác

- Hai chương “ω-Stable Theories” và “ω-Stable Groups” [@marker2002, Chương 6 và 7].
- Chương “Morley rank” [@tentziegler2012, Chương 6].
- Các bài giảng của Chernikov đi tiếp tới lý thuyết ổn định hình học [@chernikov2017].
- Cuốn sách của Poizat xét các nhóm có hạng và các nhóm ổn định [@poizat2001].
- Các bài giảng của Marker là một phần nhập môn ngắn với các ví dụ đại số [@marker2000].
