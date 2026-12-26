---
title: "Ghi chú"
source: content/D14-computational-complexity/03-space-complexity/notes.md
source_hash: "fa30c061"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. E. Stearns, J. Hartmanis và P. M. Lewis đã định nghĩa các lớp bộ nhớ vào năm 1965 và chứng minh một định lý phân cấp cho các lớp này [@stearnshartmanislewis1965]. S.-Y. Kuroda đã nghiên cứu các máy không tất định có bộ nhớ dài bằng đầu vào [@kuroda1964]. Ông hỏi các máy này có mạnh hơn các máy tất định hay không, và các tập của chúng có đóng với phép lấy phần bù hay không. Câu hỏi thứ hai để ngỏ trong hơn hai mươi năm. N. Immerman [@immerman1988] và R. Szelepcsényi [@szelepcsenyi1988], khi đó là sinh viên ở Bratislava, đã trả lời câu hỏi này vào năm 1987 bằng cùng một phương pháp. Câu hỏi thứ nhất chính là câu hỏi $\mathrm{SPACE}(n) = \mathrm{NSPACE}(n)$ có đúng hay không, và vào ngày 24 tháng 12 năm 2026 câu hỏi này vẫn để ngỏ.

A. R. Meyer và L. J. Stockmeyer đã chỉ ra vào năm 1972 rằng các biểu thức có phép bình phương cần không gian hàm mũ [@meyerstockmeyer1972]. Năm 1973, họ chứng minh rằng TQBF là đầy đủ cho không gian đa thức [@stockmeyermeyer1973]. T. J. Schaefer đã dùng các trò chơi để tìm thêm những bài toán PSPACE-đầy đủ [@schaefer1978], và trò chơi địa danh là một trong số đó.

Ý tưởng về một bộ nhớ đã đầy nhưng vẫn hữu ích được H. Buhrman và các đồng tác giả phát biểu chính xác vào năm 2014 [@buhrman2014]. Ý tưởng này bắt nguồn từ các chương trình có ba thanh ghi của M. Ben-Or và R. Cleve [@benorcleve1992]. J. Cook và I. Mertz đã dùng ý tưởng này cho các cây vào năm 2024 [@cookmertz2024], và R. Williams đã dùng định lý của họ một năm sau đó [@williams2025].

## Đi tiếp từ đây

Chương 4 nghiên cứu các trò chơi có số nước đi cố định. Chương 9 hỏi những chứng minh nào vẫn đúng khi có một lời sấm. Chương 10 đưa ra một chứng minh thuộc loại mới cho tính đúng của một công thức có lượng từ: một cuộc đối thoại với một bộ kiểm chứng có thời gian đa thức.

## Sách khác

[@arora2009, Chương 4] và [@sipser2013, Chương 8] trình bày nội dung của các mục từ @sec:spcx-classes đến @sec:spcx-games. Về @sec:spcx-tree và @sec:spcx-williams, hãy đọc bài báo ngắn [@goldreich2025] rồi đọc [@williams2025].
