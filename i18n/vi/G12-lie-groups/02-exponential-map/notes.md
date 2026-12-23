---
title: "Ghi chú"
source: content/G12-lie-groups/02-exponential-map/notes.md
source_hash: "393355af"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu chuyện của công thức được kể trong [@achillesbonfiglioli2012]. Schur có một chuỗi hội tụ cho tích vào năm 1890, với các số hạng tìm được bằng một hệ thức truy hồi. Campbell [@campbell1897], Baker [@baker1905] và Hausdorff (1906) chứng minh, với các chứng minh ngày càng đầy đủ hơn, rằng $\log(e^x e^y)$ là một tổng các móc. Chuỗi tường minh @eq:gexp-dynkin là của Dynkin vào năm 1947 [@dynkin1947b]. Goldberg tìm ra hệ số của mỗi từ [@goldberg1956]. Kết quả của ông là @exr:gexp-goldberg.

Bài toán thứ năm của Hilbert nằm trong bài giảng của ông năm 1900 [@hilbert1902b]. Năm 1929, von Neumann chứng minh rằng một nhóm ma trận đóng là một nhóm Lie [@vonneumann1929], và năm 1933 ông giải bài toán cho các nhóm compact [@vonneumann1933]. Năm 1952, Gleason [@gleason1952] cùng với Montgomery và Zippin [@montgomeryzippin1952] giải nó cho mọi nhóm Euclid địa phương. Bài báo của Gleason nói về các nhóm không có nhóm con nhỏ. Yamabe hoàn thành định lý cho các nhóm compact địa phương vào năm 1953 [@yamabe1953].

Lập luận hoán tử của @exr:gexp-zassenhaus có nguồn gốc từ một bài báo của Zassenhaus về các nhóm ma trận rời rạc [@zassenhaus1938].

## Đi tiếp từ đây

Chương 3 dùng các tọa độ của chương này để chứng minh rằng một nhóm con đóng là một nhóm Lie. Chương 4 biến một đồng cấu giữa các đại số Lie thành một đồng cấu giữa các nhóm, và ở đó @cor:gexp-local-group là phần địa phương. Chương 6 dùng @thm:gexp-continuous-smooth cho các biểu diễn. Chương 11 dùng @prop:gexp-nilpotent cho các nhóm có ánh xạ mũ là một vi phôi.

## Sách khác

[@hall2015, Chapter 5] chứng minh công thức cho các nhóm ma trận, trước hết dưới dạng tích phân. [@duistermaatkolk2000, Chapter 1] xét đạo hàm của $\exp$ và tích trong các tọa độ lôgarit cho mọi nhóm Lie. [@knapp2023, Appendix B] dùng nó trên đường đi đến định lý thứ ba của Lie. [@tao2014, Chapters 2 to 6] là nguồn của Mục 2.7, với một chứng minh đầy đủ của định lý Gleason và Yamabe. Trong Mathlib [@mathlib2026], hàm mũ của một đại số định chuẩn là `NormedSpace.exp`, và `NormedSpace.exp_add_of_commute` là @lem:gexp-commuting cho các đại số như vậy.
