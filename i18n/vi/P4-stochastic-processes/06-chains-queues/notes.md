---
title: Ghi chú
source: content/P4-stochastic-processes/06-chains-queues/notes.md
source_hash: "fd482535"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. K. Erlang viết về các cuộc gọi tại một tổng đài điện thoại vào năm 1909 [@erlang1909]. Andrey Kolmogorov xây dựng các quá trình Markov thời gian liên tục vào năm 1931 và dẫn ra phương trình tiến và phương trình lùi cho chúng [@kolmogorov1931b]. Willy Feller, về sau là William Feller, nghiên cứu các quá trình chỉ di chuyển bằng các bước nhảy vào năm 1940 [@feller1940]. Nghiệm tối tiểu thường được đặt theo tên ông.

David Kendall nghiên cứu hàng đợi thông qua các xích Markov nhúng vào năm 1953 [@kendall1953]. Các tên như M/M/c được gọi là ký hiệu Kendall. Năm 1956, Paul Burke chứng minh rằng một hàng đợi ở trạng thái cân bằng với các thời gian phục vụ mũ phát ra cùng loại dòng mà nó nhận vào. Điều này đúng với mọi số người phục vụ [@burke1956]. Bài báo của James Jackson về các mạng hàng chờ tiếp nối vào năm 1957 [@jackson1957].

## Đi tiếp từ đây

Chương tiếp theo, về lý thuyết đổi mới, cho phép các khoảng cách giữa các sự kiện không có phân phối mũ. Nó cho một con đường thứ hai đến sự hội tụ của $P_t(x, y)$, thông qua các thời điểm quay lại một trạng thái. Chương về các quá trình phân nhánh chứng minh một giới hạn giống như của @prop:ctq-yule cho các quần thể tăng trưởng theo thế hệ, với số con tổng quát.

## Sách khác

James Norris (1997) trình bày các xích thời gian liên tục trong Chương 2 và 3, với hàng đợi và mạng nằm trong số các ứng dụng [@norris1997].

## Lean

Mathlib có hàm mũ của một ma trận dưới tên `NormedSpace.exp`, và `Matrix.exp_add_of_commute` cho các ma trận giao hoán, mà @exr:ctq-lean-semigroup sử dụng. Theo chúng tôi biết, Mathlib chưa có ma trận Q, xích tối tiểu hay hàng đợi [@mathlib2026].
