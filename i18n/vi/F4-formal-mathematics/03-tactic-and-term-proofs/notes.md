---
title: Ghi chú
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/notes.md
source_hash: "2bf68cdc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tactic bắt nguồn từ hệ LCF của Milner và các đồng nghiệp ở Edinburgh, vào những năm 1970 [@gordon1979]. Trong LCF, một định lý là một giá trị của một kiểu trừu tượng, và chỉ các quy tắc suy luận mới tạo được giá trị của kiểu đó. Một tactic là một chương trình làm việc ngược từ một mục tiêu: nó quy mục tiêu về các mục tiêu con, và trả về một hàm biến các chứng minh của các mục tiêu con thành một chứng minh của mục tiêu. Các *tactical* kết hợp các tactic, như `<;>` và `all_goals` làm trong Lean. Ngôn ngữ ML được tạo ra để viết tactic trong LCF, và hệ thống kiểu của nó bảo vệ kiểu trừu tượng của các định lý. HOL, Isabelle và HOL Light theo thiết kế này, và Rocq cùng Lean lấy tactic từ đó.

Dòng kia bắt đầu với de Bruijn. Trong Automath, từ cuối những năm 1960, một chứng minh là một hạng thức, và một chương trình nhỏ kiểm tra rằng hạng thức có kiểu là mệnh đề của nó [@debruijn1970]. Không có tactic nào, và các hạng thức chứng minh được viết tay. Lean nối hai dòng lại: các chứng minh của nó là hạng thức theo phong cách Automath, và các tactic của nó dựng chúng theo phong cách LCF. Barendregt và Wiedijk đặt tên "tiêu chuẩn de Bruijn" cho tính chất một chương trình nhỏ độc lập kiểm tra được các chứng minh. Bài tổng quan năm 2005 của họ so sánh các trợ lý chứng minh thời đó theo tiêu chuẩn này [@barendregt2005].

Kết quả phép chọn cho luật bài trung đã được tìm ra nhiều lần. Bishop nêu một dạng của nó như một bài toán trong cuốn sách về giải tích kiến thiết năm 1967 của ông. Diaconescu chứng minh nó năm 1975 cho các topos: trong một topos mà tiên đề chọn đúng, logic là cổ điển [@diaconescu1975]. Goodman và Myhill đưa ra một chứng minh ngắn cho lý thuyết tập hợp kiến thiết năm 1978 [@goodman1978]. Chứng minh của `Classical.em` trong thư viện lõi của Lean theo cùng lập luận đó, với `propext` và `funext` ở chỗ tính ngoại diên của tập hợp.

Khung tactic của Lean 4 được viết bằng chính Lean, nên người dùng có thể viết tactic mới bằng ngôn ngữ của các chứng minh của họ [@demoura2021]. Một số tactic của chương này, như `use`, `push`, `gcongr` và `positivity`, thuộc Mathlib chứ không thuộc thư viện lõi [@mathlib2020].

## Đi tiếp từ đây

Chương 4 thêm các cấu trúc và lớp kiểu, và cùng với chúng là việc tìm thể hiện mà bộ tinh chế làm trong @fig:tac-pipeline. Chương 6 nói về việc tìm bổ đề, với `exact?` là một công cụ trong số nhiều công cụ. Chương 7 mở các tactic tìm kiếm, như `simp`, `omega`, `linarith` và `positivity`, và cho thấy hạng thức của chúng trông như thế nào. Ngoài cuốn sách này, F2 Logic chứng minh tính đúng đắn của một hệ chứng minh, đó là định lý đứng sau niềm tin vào một nhân kiểm tra. F7 Lý thuyết kiểu đưa ra các quy tắc mà nhân kiểm tra kiểm tra, chứng minh định lý Diaconescu, và tính phi mâu thuẫn của ba tiên đề với lý thuyết.

## Sách khác

*Theorem Proving in Lean 4* [@avigad2024tpil] có một chương về tactic với nhiều tùy chọn hơn, và một chương về tiên đề và tính toán bàn sâu hơn về `propext`, `Quot.sound` và `Classical.choice`. *The Mechanics of Proof* [@macbeth2023] dạy các chứng minh của một khóa học nhập môn với một bộ tactic nhỏ, và là nơi tốt để luyện các tactic của @sec:tac-basic. Natural Number Game [@buzzard2023] luyện `rw`, `induction` và `intro` trên các số tự nhiên, từng cấp một. Về lịch sử và thiết kế của các trợ lý chứng minh, bài tổng quan của Barendregt và Wiedijk [@barendregt2005] ngắn và rõ ràng.
