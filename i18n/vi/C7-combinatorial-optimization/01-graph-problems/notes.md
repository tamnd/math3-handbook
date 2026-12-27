---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/01-graph-problems/notes.md
source_hash: "ef65c0ef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các câu hỏi có hữu hạn ứng viên đã có từ lâu. Bài lịch sử của Schrijver [@schrijver2005] trích một cuốn cẩm nang năm 1832 cho người đi bán hàng, trong đó mô tả những lộ trình tốt qua nước Đức và Thụy Sĩ. Bài này cũng trích một bài nói năm 1949 của nhà tâm lý học Robert L. Thorndike về việc chọn người cho công việc. Một nhà toán học đã bảo ông rằng số hoán vị là hữu hạn, nên chỉ cần thử tất cả rồi chọn cái tốt nhất. Thorndike đếm được hơn ba triệu rưỡi hoán vị cho mười người và mười công việc.

Jack Edmonds đòi hỏi nhiều hơn một số bước hữu hạn. Trong bài báo về cặp ghép năm 1965 [@edmonds1965], ông khẳng định “có một thuật toán *tốt* để tìm một cặp ghép có số cạnh lớn nhất trong một đồ thị”. Ông giải thích rằng trong thực tế, khác biệt giữa bậc đại số và bậc hàm mũ có thể quan trọng hơn khác biệt giữa hữu hạn và không hữu hạn. Alan Cobham mô tả lớp các hàm có thuật toán đa thức trong một bài báo cùng năm đó [@cobham1965]. Trong một bài báo thứ hai năm 1965 [@edmonds1965b], Edmonds đòi hỏi một đặc trưng tốt. Ông hình dung một người giám sát muốn kiểm tra một kết quả mà tốn ít công, và ông nhận xét rằng một đặc trưng tốt không nhất thiết cho một thuật toán tốt. Ví dụ của ông là phân hoạch một matroid, một chủ đề của Chương 8.

Bổ đề Farkas có từ năm 1902 [@farkas1902]. Bareiss công bố phép khử với số nguyên của mình năm 1968 [@bareiss1968]. Bảng theo các tập con của tập thị trấn là của Bellman [@bellman1962] và của Held và Karp [@held1962]. Karp đưa lát cắt lớn nhất và bài toán cái túi vào danh sách năm 1972 của ông [@karp1972]. Ibarra và Kim đưa ra các thuật toán xấp xỉ nhanh cho bài toán cái túi năm 1975 [@ibarrakim1975].

## Đi tiếp từ đây

Chương 2 viết các tập chấp nhận được dưới dạng vectơ và dùng @prop:gopt-lp-certificate cho các bài toán quy hoạch tuyến tính. Đường đi và mạng đường trở lại trong Chương 3, còn cách ghép cặp trong Chương 5 và Chương 6. Lộ trình là chủ đề của Chương 12. Cách chia nhóm trở lại trong Chương 11, ở đó một bài toán nới lỏng với ma trận cho một tỉ số tốt. Chương 10 dùng các bài toán nới lỏng cho các phủ có chi phí. Chứng minh rằng có những tỉ số không thể đạt tới thuộc về D14.

## Sách khác

[@kortevygen2018, Chapter 1] bắt đầu với tìm kiếm vét cạn và thời gian chạy. [@grotschellovaszschrijver1988, Chapter 1] trình bày kích thước của các số và nghĩa của “đa thức mạnh” kỹ hơn. [@schrijver2003, Chapters 1 to 5] tập hợp các kết quả về đồ thị, độ phức tạp và tập đa diện mà ngành này dùng.

Mathlib có cặp ghép dưới tên `SimpleGraph.Subgraph.IsMatching` và kích thước của một phủ đỉnh nhỏ nhất dưới tên `SimpleGraph.vertexCoverNum` [@mathlib2026].
