---
title: "Ghi chú"
source: content/G9-differential-topology/09-h-cobordism-theorem/notes.md
source_hash: "07e7ae27"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1904, Poincaré hỏi liệu một 3-đa tạp đóng đơn liên có phải là mặt cầu hay không [@poincare1904]. Trong cùng bài báo đó, ông dựng mặt cầu đồng điều của @ex:hcob-homology-sphere, và mặt cầu này cho thấy đồng điều là chưa đủ. Trong hơn năm mươi năm, không ai trả lời được câu hỏi trong bất kỳ số chiều nào lớn hơn $2$.

Thủ thuật với đĩa có từ năm 1944. Whitney dùng nó để nhúng mỗi $n$-đa tạp vào $\mathbb{R}^{2n}$: ông bỏ đi các cặp điểm kép của một đa tạp được dìm [@whitney1944]. Năm 1960, Smale tìm ra chứng minh cho các số chiều cao. Bài báo thứ nhất xếp thứ tự các điểm tới hạn của một hàm theo chỉ số và chứng minh rằng một mặt cầu đồng luân có số chiều ít nhất là $5$ đồng phôi với mặt cầu [@smale1961]. Bài báo thứ hai có định lý h-cobordism và các hệ quả của nó về các đĩa và về cấu trúc của các đa tạp [@smale1962]. Vào khoảng cùng thời gian đó, Stallings đưa ra một chứng minh khác cho các đa tạp được tam giác hóa có số chiều ít nhất là $7$ [@stallings1960], và Zeeman mở rộng nó đến các số chiều $5$ và $6$ [@zeeman1961]. Trong các chứng minh của họ, một mặt cầu là hợp của hai tập có thể được các quả cầu nuốt trọn.

Hai số chiều còn thiếu cần nhiều thời gian hơn. Năm 1982, Freedman chứng minh giả thuyết Poincaré cho các đa tạp tôpô có số chiều $4$ [@freedman1982]. Vài năm sau, Donaldson chứng tỏ rằng định lý h-cobordism sai với các 4-đa tạp trơn [@donaldson1987]. Perelman chứng minh giả thuyết trong số chiều $3$ bằng dòng Ricci [@perelman2002]. Câu hỏi liệu mỗi mặt cầu đồng luân có số chiều $4$ có vi phôi với $S^4$ hay không vẫn còn mở. Một bản thảo tháng 12 năm 2026, chưa qua bình duyệt, khẳng định rằng có những mặt cầu đồng luân không vi phôi với $S^4$ [@openai2026k].

Trường hợp nhóm cơ bản không tầm thường bắt đầu với ví dụ năm 1961 của Milnor [@milnor1961b]. Barden, Mazur và Stallings tìm ra định lý s-cobordism một cách độc lập với nhau, và bài báo của Kervaire có tên của họ trong nhan đề [@kervaire1965].

## Đi tiếp từ đây

Chương 10 dựng các mặt cầu đồng luân có số chiều $7$ không vi phôi với $S^7$. Theo @thm:hcob-poincare, mỗi mặt cầu như thế là hai đĩa với một ánh xạ dán, và theo @cor:hcob-diffeomorphic, chúng tạo thành một nhóm với quan hệ tương đương là h-cobordism. Trong chương đó bạn cũng gặp các tích $\Sigma \times \mathbb{R}$.

Mathlib [@mathlib2026] phát biểu giả thuyết Poincaré tổng quát như một kết quả đang được mong đợi: cho các đa tạp tôpô trong mọi số chiều, và cho các đa tạp trơn trong số chiều $3$. Các chứng minh còn thiếu. Mathlib không có quai và không có cobordism, nên ta không thể phát biểu định lý của chương này trong Mathlib mà chỉ tốn ít công sức. Lời giải của @exr:hcob-lean-matrices chứng minh phần đại số cho các ma trận cỡ $2$.

## Sách khác

Các bài giảng của Milnor [@milnor1965b] là nguồn kinh điển. Ông làm việc với các hàm và các trường kiểu gradient. Các Mục 5 và 6 của ông có hai định lý khử, và Mục 7 có phép đổi cơ sở. Mục 8 xét các chỉ số $0$ và $1$, và Mục 9 có định lý cùng với các hệ quả. Kosinski [@kosinski1993, Chương 6 đến 8] dùng các quai như ta và đồng thời xét các đa tạp có biên. Về độ xoắn và định lý s-cobordism, hãy đọc bài tổng quan của Milnor [@milnor1966].
