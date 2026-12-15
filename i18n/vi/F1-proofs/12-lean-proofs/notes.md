---
title: Ghi chú
source: content/F1-proofs/12-lean-proofs/notes.md
source_hash: "69559275"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chứng minh của @ex:lp-euclid gần với chứng minh cổ nhất trong cuốn sách này. Bộ Cơ sở của Euclid, viết vào khoảng năm 300 trước Công nguyên, chứng minh ở Quyển IX, Mệnh đề 20, rằng “các số nguyên tố nhiều hơn mọi số lượng các số nguyên tố cho trước” [@joyce1996b]. Euclid không nói về một tập vô hạn. Ông lấy ba số nguyên tố, lập tích của chúng cộng thêm một, và chỉ ra rằng một ước nguyên tố của số này là một số nguyên tố mới. Dạng với $n! + 1$ xuất hiện muộn hơn.

Lời khuyên về cách tìm và viết chứng minh cũng đã có từ lâu, nhưng những cuốn sách mà người đọc dùng được thì thuộc về thế kỷ hai mươi. Cuốn *How to Solve It* năm 1945 của George Pólya đưa ra một danh sách câu hỏi cho mỗi giai đoạn làm việc với một bài toán: hiểu bài toán, lập kế hoạch, thực hiện kế hoạch, nhìn lại [@polya2014]. Bốn bước của @sec:reading-proofs theo cùng ý tưởng đó, từ phía người đọc. Năm 1995, Leslie Lamport đề xuất viết chứng minh thành các bước được đánh số, mỗi bước có chứng minh ngắn của riêng nó, để người đọc thấy được kế hoạch và kiểm tra được từng bước [@lamport1995]. Các chứng minh có cấu trúc của ông gần với cây mục tiêu của @fig:proof-outline, và với cách một chứng minh Lean được xây dựng.

Ý tưởng rằng một cỗ máy có thể kiểm tra một chứng minh bắt nguồn từ Gottfried Wilhelm Leibniz, người mơ về một ngôn ngữ trong đó một lập luận có thể được phân xử bằng phép tính. Hệ thống thực dụng đầu tiên là Automath, do Nicolaas de Bruijn khởi đầu năm 1967. Năm 1976, Kenneth Appel và Wolfgang Haken chứng minh định lý bốn màu bằng một cuộc tìm kiếm dài trên máy tính, và nhiều nhà toán học không hài lòng vì không ai có thể kiểm tra nó. Georges Gonthier và Benjamin Werner đã kiểm tra một chứng minh đầy đủ trong trợ lý chứng minh Coq năm 2005 [@gonthier2008]. Thomas Hales chứng minh giả thuyết Kepler về cách xếp các quả cầu năm 1998, với những phép tính dài mà các người phản biện không thể kiểm tra hết. Dự án Flyspeck của ông hoàn thành một chứng minh hình thức năm 2014 [@hales2017].

Leonardo de Moura khởi đầu Lean năm 2013, và thiết kế của Lean 4 được công bố năm 2021 [@demoura2021]. Mathlib bắt đầu năm 2017 như một thư viện cho Lean 3, và chuyển sang Lean 4 năm 2023 [@mathlib2020]. Cuối năm 2020, Peter Scholze đề nghị cộng đồng Lean kiểm tra một định lý khó trong công trình của ông với Dustin Clausen, dưới tên “Liquid Tensor Experiment”. Cộng đồng kiểm tra xong phần chính trong khoảng sáu tháng, và toàn bộ chứng minh năm 2022. Từ đó, chứng minh hình thức được dùng để kiểm tra các nghiên cứu mới, và một số nhóm nghiên cứu nay viết chứng minh của họ bằng Lean ngay từ đầu.

## Đi tiếp từ đây

Mỗi tập sau của bộ sổ tay này có các phát biểu Lean cho các định lý của nó, và nhiều định lý trong đó có chứng minh Lean. Phụ lục “Đọc Lean như thế nào” của F1 tập hợp cú pháp mà chúng dùng. Các tactic của @sec:paper-to-lean đủ để đọc hầu hết các chứng minh ngắn. Các chứng minh dài hơn thêm những tactic như `linarith`, `positivity`, `field_simp` và `ext`, và mỗi tập giải thích một tactic mới ở chỗ nó được dùng lần đầu.

Các phương pháp của nửa đầu chương này áp dụng cho mọi chứng minh trong mọi tập. Các lỗi của @sec:common-faults trở lại dưới những dạng mới. Trong N1, chia cho 0 trở thành chia cho một hàm có thể triệt tiêu, và lượng từ sai thứ tự trở thành sự khác nhau giữa liên tục và liên tục đều.

## Sách khác

Cuốn sách của Pólya [@polya2014] vẫn là cẩm nang ngắn tốt nhất cho việc tìm kiếm một chứng minh. Cuốn *How to Prove It* của Velleman [@velleman2019] là một giáo trình dài hơn về cấu trúc của chứng minh, với nhiều bài tập. Cuốn *Book of Proof* của Hammack [@hammack2018] miễn phí và có nhiều chứng minh mẫu để đọc theo phương pháp của @sec:reading-proofs. Bài báo của Lamport [@lamport1995] ngắn và đáng đọc sau chương này.

Về Lean, cuốn *The Mechanics of Proof* của Heather Macbeth [@macbeth2023] là một giáo trình nhập môn về chứng minh, trong đó mỗi chứng minh bằng Lean đặt cạnh chứng minh bằng lời, ở mức của cuốn sách này. Natural Number Game [@buzzard2023] chứng minh các quy tắc của @sec:nat-arithmetic bằng Lean, từng màn một, trong một trình duyệt web. Tài liệu của Mathlib [@mathlib2026] là nguồn tra cứu cho các tên và các phát biểu.
