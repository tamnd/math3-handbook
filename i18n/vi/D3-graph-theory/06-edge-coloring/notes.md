---
title: Ghi chú
source: content/D3-graph-theory/06-edge-coloring/notes.md
source_hash: "0f60ec22"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1880, P. G. Tait liên hệ các cách tô màu cạnh của đồ thị bậc ba với bài toán bốn màu [@tait1880]. Năm 1898, J. Petersen đưa ra đồ thị của ông như một đồ thị bậc ba không có cầu và không có phân tích 1-nhân tử [@petersen1898]. Năm 1916, D. Kőnig chứng minh định lý tô màu cạnh cho các đồ thị hai phía [@konig1916], thông qua các đồ thị hai phía chính quy. Năm 1949, C. E. Shannon chứng minh cận của ông cho các đa đồ thị [@shannon1949], cho việc tô màu các dây dẫn.

Năm 1964, V. G. Vizing chứng minh cả hai cận của ông [@vizing1964]. Chứng minh bằng quạt dưới dạng một thuật toán có thời gian chạy $O(mn)$ là của J. Misra và D. Gries năm 1992 [@misra1992]. Năm 1981, I. Holyer chứng minh rằng việc quyết định giữa hai lớp là NP-đầy đủ, ngay cả với các đồ thị bậc ba [@holyer1981]. Năm 1975, R. Isaacs dựng các họ snark vô hạn đầu tiên [@isaacs1975]. K. Appel và W. Haken chứng minh định lý bốn màu năm 1977 [@appel1977], và N. Robertson, D. Sanders, P. Seymour và R. Thomas đưa ra một chứng minh ngắn hơn năm 1997 [@robertson1997]. Cả hai chứng minh đều dùng máy tính.

## Đi tiếp từ đây

Chương 7 cho mỗi cạnh một danh sách màu riêng và chứng minh định lý Galvin, định lý mở rộng định lý Kőnig sang danh sách. Chương 12 trở lại với định lý bốn màu và các tô màu Tait của đồ thị phẳng đã vẽ. D19 Thiết kế và Phân tích nghiên cứu các phân tích 1-nhân tử của đồ thị đầy đủ, chính là các cách tô màu cạnh của $K_{2n}$ bằng $2n - 1$ màu.

## Sách khác

[@west2001, Section 7.1] trình bày đồ thị đường, định lý Kőnig, định lý Vizing và cận Shannon với nhiều bài tập. [@diestel2017, Section 5.3] chứng minh định lý Kőnig và định lý Vizing ở dạng ngắn gọn. [@bondy2008, Chapter 17] trình bày tô màu cạnh và chứng minh định lý Vizing bằng quạt.
