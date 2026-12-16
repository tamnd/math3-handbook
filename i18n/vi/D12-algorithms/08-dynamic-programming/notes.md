---
title: "Ghi chú"
source: content/D12-algorithms/08-dynamic-programming/notes.md
source_hash: "7ccd6ba9"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. Bellman phát triển quy hoạch động tại RAND Corporation vào đầu những năm 1950. Bài tổng quan năm 1954 của ông trình bày lý thuyết của các quá trình quyết định nhiều giai đoạn và các phương trình hàm của chúng [@bellman1954], và cuốn sách năm 1957 của ông phát biểu nguyên lý tối ưu [@bellman1957]. Năm 1958, ông áp dụng cùng phương trình hàm đó cho các tuyến đường ngắn nhất trong một mạng [@bellman1958]. Năm 1962, ông và, một cách độc lập, M. Held và R. M. Karp đưa ra bảng trên các tập con cho bài toán người du lịch [@bellman1962; @held1962].

V. I. Levenshtein định nghĩa khoảng cách của các phép chèn, phép xóa và phép đảo ký hiệu năm 1965, cho các mã sửa được những lỗi như vậy [@levenshtein1966]. S. B. Needleman và C. D. Wunsch gióng hàng các dãy axit amin của hai protein bằng một bảng trên các tiền tố của chúng năm 1970 [@needleman1970]. R. A. Wagner và M. J. Fischer đưa ra bảng khoảng cách chỉnh sửa và chứng minh của nó bằng các vết năm 1974 [@wagner1974], và D. S. Hirschberg giảm bộ nhớ cho dãy con chung dài nhất xuống tuyến tính năm 1975 [@hirschberg1975]. D. E. Knuth tìm ra bảng cho cây tìm kiếm nhị phân tối ưu và các gốc đơn điệu cắt nó xuống $O(n^2)$ bước năm 1971 [@knuth1971].

## Đi tiếp từ đây

Chương 9 tìm luồng cực đại, trong đó các đường tăng luồng đến từ một phép tìm kiếm chứ không từ một bảng. Chương 10 so khớp chuỗi, và các ôtômat của nó là các bảng trên các tiền tố, như trong @sec:dyp-sequences. Chương 12 chứng minh rằng bài toán tổng tập con, bài toán cái túi và bài toán người du lịch là NP-đầy đủ hoặc NP-khó, nên các bảng giả đa thức và hàm mũ của chương này là dạng được trông đợi. C6 xử lý đường đi ngắn nhất sâu hơn, và D15 Thuật toán ngẫu nhiên, C7 Tối ưu tổ hợp và D25 xử lý các nghiệm xấp xỉ của bài toán cái túi và bài toán người du lịch. N3 nghiên cứu khoảng cách chỉnh sửa như một ví dụ của một mêtric.

## Sách khác

J. Kleinberg và É. Tardos [@kleinberg2006, Chapter 6] xây dựng quy hoạch động từ lập lịch khoảng có trọng số, và trình bày bình phương tối thiểu từng đoạn, bài toán cái túi, phép gióng hàng chuỗi với phương pháp của Hirschberg, và Bellman-Ford. T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapter 14] trình bày bài toán cắt thanh, dãy ma trận, dãy con chung dài nhất và cây tìm kiếm nhị phân tối ưu, cùng một thảo luận tổng quát về cấu trúc con tối ưu.
