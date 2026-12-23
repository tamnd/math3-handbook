---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/12-amenable-groups/notes.md
source_hash: "8cb1af62"
translator: agent
reviewed_by: ""
---

## Lịch sử

Banach và Tarski công bố nghịch lý của họ năm 1924 [@banachtarski1924]. Bài báo năm 1929 của von Neumann nghiên cứu các nhóm có một trung bình bất biến, và tìm ra nhóm tự do ở đằng sau nghịch lý ấy [@vonneumann1929c]. Điều kiện của Følner với các tập hữu hạn có từ năm 1955 [@folner1955]. Bài báo của Day về các trung bình bất biến có từ “amenable” trong nhan đề [@day1957].

Năm 1939, Wiener chứng minh một bất đẳng thức cực đại cho các hình cầu trong không gian nhiều chiều và dùng nó cho nhiều dòng giao hoán [@wiener1939]. Bài viết ngắn năm 1968 của Calderón bàn về bước chuyển từ nhóm sang hệ [@calderon1968], bước mà ta đã dùng trong @prop:flr-maximal. Lindenstrauss chứng minh định lý từng điểm cho các dãy ôn hòa năm 2001 [@lindenstrauss2001].

## Đi tiếp đến đâu

N51 nghiên cứu sâu hơn về các nhóm amenable, kể cả những nhóm không đếm được. N43 nghiên cứu sự quay lại cho các nhóm lớn hơn. Bằng một nghiên cứu về các độ đo bất biến, Einsiedler, Katok và Lindenstrauss chứng minh rằng tập các ngoại lệ của giả thuyết Littlewood có chiều Hausdorff $0$ [@einsiedlerkatoklindenstrauss2006].

## Sách khác

Einsiedler và Ward trình bày các nhóm không nhất thiết đếm được [@einsiedler2011, Chapter 8]. Cuốn sách của Kerr và Li viết về các tác động của các nhóm đếm được, với entropy và các nhóm sofic [@kerrli2016]. Glasner xây dựng lý thuyết cho các nhóm tổng quát dựa trên các phép nối [@glasner2003].

Mathlib có các dãy Følner dưới tên `IsFoelner`, cho một nhóm tác động lên một không gian độ đo, và `IsFoelner.amenable` cho một trung bình bất biến [@mathlib2026]. Ở đó vẫn còn thiếu một định nghĩa của nhóm amenable, như chính tệp mã nguồn đó nói.
