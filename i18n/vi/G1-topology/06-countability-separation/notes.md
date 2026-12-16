---
title: Ghi chú
source: content/G1-topology/06-countability-separation/notes.md
source_hash: "e5986b53"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ernst Lindelöf chứng minh năm 1903 rằng mỗi họ tập mở của không gian Euclid có một họ con đếm được có cùng hợp [@lindelof1903]. Đây là tính chất Lindelöf của $\mathbb{R}^n$, mà @thm:sax-second-countable chứng minh từ một cơ sở đếm được. Felix Hausdorff đưa tiên đề đếm được thứ nhất và thứ hai vào cuốn sách năm 1914 của ông [@hausdorff1914]. Các tiên đề của ông cho một không gian cũng chứa sự tách hai điểm, nên các không gian của ông là cái mà @def:tcpt-hausdorff gọi là không gian Hausdorff. Các tiên đề tách yếu hơn và mạnh hơn xuất hiện trong thập niên tiếp theo, khi các nhà tôpô bắt đầu nghiên cứu các không gian không có mêtric.

F. Burton Jones chứng minh bổ đề của ông năm 1937 [@jones1937]. Ông chứng minh rằng dưới giả thiết $2^{\aleph_1} > 2^{\aleph_0}$, một không gian Moore chuẩn tắc khả li là khả mêtric, và như vậy ông mở đầu một nghiên cứu dài về câu hỏi liệu mỗi không gian Moore chuẩn tắc có khả mêtric không. Câu hỏi đó hóa ra vượt quá các tiên đề thông thường của lý thuyết tập hợp. Robert Sorgenfrey đưa ra đường thẳng của ông và bình phương của nó trong một ghi chú năm 1947 [@sorgenfrey1947]. Jean Dieudonné đã hỏi liệu tích của hai không gian paracompact có paracompact không, một tính chất nằm giữa compact và chuẩn tắc, và mặt phẳng Sorgenfrey cho câu trả lời là không.

## Đi tiếp từ đây

Chương 7 biến tính chuẩn tắc thành các hàm liên tục: bổ đề Urysohn cho một hàm liên tục tách hai tập đóng rời nhau, và định lý Tietze mở rộng các hàm liên tục từ các tập đóng. Chương 8 thay dãy bằng lưới, để tiên đề đếm được thứ nhất không còn cần thiết để kiểm tra bao đóng và tính liên tục. Chương 10 chứng minh rằng một không gian chính quy đếm được thứ hai là khả mêtric, tức định lý mêtric hóa Urysohn, và như vậy giải thích vai trò của tính đếm được thứ hai trong @thm:sax-second-countable.

## Sách khác

[@munkres2000, Chapter 4] trình bày các tiên đề đếm được và tiên đề tách, không gian chuẩn tắc và mặt phẳng Sorgenfrey. [@engelking1989, Chapter 1] trình bày các tiên đề tách với nhiều ví dụ, và Chương 3 trình bày không gian Lindelöf. [@steen1978] là nguồn của nhiều ví dụ trong chương này, với một bảng tính chất cho 143 không gian. Trong Mathlib các tiên đề đếm được là `FirstCountableTopology`, `SecondCountableTopology`, `SeparableSpace` và `LindelofSpace`, và `SecondCountableTopology.to_separableSpace` là một phần của @thm:sax-second-countable. Các tiên đề tách là `T0Space`, `T1Space`, `T2Space`, `RegularSpace` và `NormalSpace`. Như @sec:sax-t-axioms đã nói, `RegularSpace` và `NormalSpace` không chứa $T_1$; không gian chính quy và chuẩn tắc của ta là `T3Space` và `T4Space`. Các điểm đóng trong một không gian $T_1$ theo `isClosed_singleton`, dãy kiểm tra bao đóng theo `mem_closure_iff_seq_limit`, và @thm:sax-compact-normal và @thm:sax-lindelof-normal là `NormalSpace.of_compactSpace_r1Space` và `NormalSpace.of_regularSpace_lindelofSpace` [@mathlib2026].
