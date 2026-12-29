---
title: "Ghi chú"
source: content/D15-randomized-algorithms/03-randomized-hashing/notes.md
source_hash: "3c855fcf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Carter và Wegman định nghĩa các lớp hàm băm phổ quát năm 1979 [@carter1979]. Mục đích của họ là một cận cho chi phí kỳ vọng đúng với mọi đầu vào. Các lớp của họ gồm các hàm $((ax + b) \bmod p) \bmod m$ và các ánh xạ tuyến tính trên trường có hai phần tử. Năm 1981, cũng hai tác giả này định nghĩa các lớp phổ quát mạnh và dùng chúng để xác thực [@wegman1981].

Fredman, Komlós và Szemerédi trả lời một câu hỏi của Yao năm 1984 [@fredmankomlosszemeredi1984]. Họ lưu $n$ khóa trong $O(n)$ ô với phép tra cứu mất thời gian hằng số trong trường hợp xấu nhất. Các hàm của họ là $(kx \bmod p) \bmod s$, và Hệ quả 3 và Hệ quả 4 của họ nói rằng ít nhất một nửa số giá trị của $k$ dùng được ở mỗi tầng. @sec:hash-fks thay vào đó dùng họ afin của @sec:hash-families, để các chứng minh của nó suy ra từ @thm:dst-universal.

Pagh và Rodler trình bày băm chim cu tại ESA năm 2001, và bản đăng tạp chí xuất hiện năm 2004 [@paghrodler2004]. Họ chặn xác suất để một phép chèn chạy lâu hoặc đi vào một vòng khép kín bằng phép đếm các dãy khóa, cho một họ của Siegel.

Bloom đề xuất bộ lọc của ông năm 1970 [@bloom1970]. Theo bài tổng quan của Broder và Mitzenmacher [@brodermitzenmacher2004, Section 3], ví dụ của ông là một chương trình ngắt từ bằng dấu gạch nối. Bộ lọc chứa các từ mà các quy tắc đơn giản không bao quát, và một dương tính giả chỉ tốn một phép tra cứu thừa. Năm 2008, Bose và các đồng tác giả chỉ ra rằng công thức cổ điển cho tỷ lệ không chính xác [@boseetal2008].

## Các bản chúng tôi đã đọc

- Với [@fredmankomlosszemeredi1984], chúng tôi đọc bài báo đăng tạp chí.
- Với [@paghrodler2004], chúng tôi đọc bản đăng tạp chí.
- Với [@brodermitzenmacher2004], chúng tôi đọc bản trên trang web của Mitzenmacher.
- Với [@boseetal2008], chúng tôi đọc bản thảo của các tác giả đề ngày 30 tháng 5 năm 2004, chứ không đọc bản in năm 2008. Chúng tôi đã kiểm tra @eq:hash-bloom-exact bằng phép đếm của chính mình và bằng các phép thử Go.
- Với [@farachcoltonkrapivinkuszmaul2024], chúng tôi đọc bản arXiv 2501.02305v2, trong đó Định lý 2 là cận cho băm phễu.
- Với [@paghpaghruzic2009], chúng tôi đọc bản arXiv cs/0612055v1. Định lý 1 và Định lý 2 của nó là hai điều nêu trong @sec:hash-known.
- Với [@kirschmitzenmacherwieder2010], chúng tôi đọc bản đầy đủ của các tác giả, trong đó Định lý 2.1 là cận cho kho phụ.
- Với [@aumullerdietzfelbingerwoelfel2012], chúng tôi đọc bản arXiv 1204.4431v1. Bổ đề 1 của nó là tiêu chuẩn mà @exr:hash-stash chứng minh.
- Với [@fotakisetal2005], chúng tôi đọc báo cáo kỹ thuật ALCOMFT-TR-03-26.

## Đi tiếp từ đây

Chương 4 ánh xạ cả một đối tượng tới một số ngắn. Chương 6 lấy các dấu ngẫu nhiên từ một họ độc lập 4-bộ, như @prop:hash-polynomial cho ta, và nó dựng bản phác Count-Min với các hàm độc lập từng đôi. Chương 7 dùng phép băm nhạy với vị trí (locality-sensitive hashing), trong đó các điểm gần nhau phải xung đột thường xuyên. C9 có các hàm băm của mật mã học, những hàm phải khó tính ngược.

## Sách khác

[@knuth1998] trình bày phép băm trong Mục 6.4, và phân tích chính xác dò tuyến tính với các hàm ngẫu nhiên hoàn toàn. [@paghrodler2004] và [@brodermitzenmacher2004] là các bài nên đọc tiếp về băm chim cu và về bộ lọc Bloom. Mục 2.2 của bài tổng quan cũng so sánh bộ lọc Bloom với cận dưới của bộ nhớ.

Mathlib có các số nguyên theo môđun $n$ là `ZMod n`, và `ZMod p` là một trường khi $p$ là số nguyên tố (thể hiện trong `Mathlib/Algebra/Field/ZMod.lean`). Một hàm là song ánh đúng khi nó có một ánh xạ ngược hai phía, `Function.bijective_iff_has_inverse`, và $a - b \ne 0$ đúng khi $a \ne b$, `sub_ne_zero` [@mathlib2026]. @exr:hash-lean dùng ba điều này để chứng minh bước chính của @prop:hash-affine.
