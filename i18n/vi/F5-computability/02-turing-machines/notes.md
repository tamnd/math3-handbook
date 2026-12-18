---
title: Ghi chú
source: content/F5-computability/02-turing-machines/notes.md
source_hash: "f4e25487"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo của Turing “On computable numbers, with an application to the Entscheidungsproblem” được nhận vào tháng 5 năm 1936 và được công bố vào cuối năm đó, với một bản đính chính năm 1937 [@turing1937]. Nó định nghĩa các máy, lập luận trong Mục 9 rằng chúng nắm bắt mọi phép tính của một người, dựng một máy vạn năng, và chứng minh rằng không máy nào quyết định được một máy cho trước có bao giờ in ký hiệu $0$ hay không. Church đã tới cùng câu trả lời cho bài toán của Hilbert vài tháng trước đó bằng phép tính λ, và Turing chứng minh trong một phụ lục rằng hai khái niệm trùng khớp. “Người thợ” của Post cùng năm đó đi dọc các hộp và đánh dấu chúng, một cái máy trong mọi thứ trừ tên gọi [@post1936]. Gödel, người đã không chấp nhận định nghĩa của Church làm định nghĩa của mọi thuật toán, đã chấp nhận phân tích của Turing.

Các biến thể của @sec:turm-variants được nghiên cứu trong những năm 1950 và 1960, khi các máy với nhiều băng trở thành mô hình chuẩn để đếm số bước. Shannon chỉ ra năm 1956 rằng hai ký hiệu, hoặc hai trạng thái, là đủ cho một máy vạn năng. Minsky chứng minh rằng hai bộ đếm là đủ [@minsky1961], và Hennie chứng minh cận dưới bình phương cho các xâu đối xứng trên một băng [@hennie1965]. Rabin và Scott nghiên cứu các ôtômat hữu hạn [@rabinscott1959], và họ cùng Shepherdson đã chỉ ra một cách độc lập rằng một đầu đọc dịch theo cả hai chiều nhưng không thể viết không có thêm gì [@shepherdson1959].

Radó định nghĩa hải ly bận rộn năm 1962 như một ví dụ đơn giản về một hàm mà không máy nào tính được [@rado1962]. Lin giải quyết trường hợp $n = 3$ trong luận án năm 1963 của ông [@lin1965], và Brady giải quyết trường hợp $n = 4$ [@brady1983]. Marxen và Buntrock tìm ra máy vô địch với năm trạng thái năm 1989, và dự án cộng tác bbchallenge chứng minh năm 2024 rằng không máy nào với năm trạng thái chạy lâu hơn [@bbchallenge2026].

## Đi tiếp từ đây

Chương 4 phát biểu luận đề Church-Turing, với @thm:turm-equivalence là bằng chứng đầu tiên của nó. Chương 6 dựng một máy Turing vạn năng, một máy chạy mọi máy từ bảng của máy đó, chứng minh rằng bài toán dừng là không quyết định được, và chỉ ra rằng $\Sigma$ tăng nhanh hơn mọi hàm tính được. Chương 7 quy dẫn bài toán dừng về các bài toán khác, thường bằng cách mã hóa các cấu hình của @def:turm-configuration. Chương 12 đo lượng thông tin trong một từ bằng độ dài của chương trình ngắn nhất in ra nó. Chương 14 đếm số bước bằng các máy của @def:turm-multitape, và bình phương của @thm:turm-multitape là lý do lớp P không phụ thuộc vào số băng. Định lý Cook-Levin của D12 viết biểu đồ không-thời gian của một lần chạy thành một công thức của logic mệnh đề, một biến cho mỗi ô, bước và ký hiệu.

## Sách khác

[@cutland1980, Chapter 3] trình bày máy Turing và sự tương đương của chúng với máy thanh ghi không giới hạn, ở mức độ của @sec:turm-equivalence. [@minsky1967] trình bày máy Turing, máy vạn năng và các máy với hai thanh ghi với nhiều sơ đồ. Bài báo của Turing [@turing1937] dài nhưng dễ đọc, với vài lỗi trong máy vạn năng đầu tiên mà những người đọc sau này đã sửa.

Mathlib có vài loại máy Turing trong không gian tên `Turing` [@mathlib2026]. `Turing.TM0.Machine` là một máy với một băng gần với @def:turm-machine, với `Turing.TM0.step` cho một bước và `Turing.TM0.eval` cho đầu ra của một lần chạy. Băng là `Turing.Tape`, với các hướng `Turing.Dir` và bổ đề `Turing.Tape.move_left_right` của @exr:turm-lean. Các máy phong phú hơn với nhiều ngăn xếp được dịch thành các máy đơn giản hơn, như trong @sec:turm-variants: `Turing.TM1to0.tr_eval` và `Turing.TM2to1.tr_eval` nói rằng máy được dịch có cùng đầu ra. `Turing.PartrecToTM2.tr_eval` dịch các hàm đệ quy bộ phận của Chương 4 thành các máy như vậy, một dạng của @thm:turm-simulates-regm.
