---
title: Ghi chú
source: content/D3-graph-theory/01-graph-connectivity/notes.md
source_hash: "c6209de9"
translator: agent
reviewed_by: ""
---

## Lịch sử

K. Menger chứng minh định lý của ông năm 1927, như một bổ đề trong lý thuyết đường cong [@menger1927]. Chứng minh của ông coi trường hợp đồ thị hai phía là hiển nhiên, và D. Kőnig chứng minh trường hợp đó năm 1931 [@konig1931]. H. Whitney chứng minh bất đẳng thức $\kappa \le \kappa' \le \delta$ và dạng của định lý Menger cho các đồ thị $k$-liên thông năm 1932 [@whitney1932]. Trong một bài báo khác cùng năm, ông mô tả các đồ thị 2-liên thông bằng phân tích tai. H. E. Robbins chứng minh năm 1939 rằng các đồ thị có một phép định hướng liên thông mạnh chính là các đồ thị liên thông không có cầu [@robbins1939]. G. A. Dirac chứng minh năm 1960 rằng $k$ đỉnh của một đồ thị $k$-liên thông cùng nằm trên một chu trình [@dirac1960].

W. T. Tutte chứng minh định lý bánh xe năm 1961 [@tutte1961], và R. Halin tìm ra đỉnh bậc $k$ trong một đồ thị $k$-liên thông tối tiểu năm 1969 [@halin1969]. W. Mader chứng minh năm 1972 rằng một bậc trung bình lớn buộc phải có một đồ thị con liên thông cao [@mader1972]. Cùng năm đó R. E. Tarjan tìm các khối trong thời gian tuyến tính nhờ các điểm thấp của một lần tìm kiếm theo chiều sâu [@tarjan1972]. C. Thomassen chứng minh bổ đề về các cạnh co được năm 1980 và dùng nó cho một chứng minh ngắn của định lý Kuratowski [@thomassen1980]. F. Göring đưa ra chứng minh ngắn của định lý Menger năm 2000 [@goring2000].

## Đi tiếp từ đây

Chương 2 dựng các đồ thị tới hạn nhân tử từ các tai lẻ, bằng phương pháp của @sec:kcon-ears. Chương 9 chứng minh lại định lý Robbins. D12 Thuật toán chứng minh định lý luồng cực đại và lát cắt cực tiểu trong Chương 9, và các đường tăng của @sec:kcon-directed là trường hợp khả năng đơn vị của nó. Chương 12 dùng @thm:kcon-contractible-edge cho chứng minh của Thomassen về định lý Kuratowski. D10 đi tiếp với các minor và các phân tích cây.

## Sách khác

[@diestel2017, Chapter 3] trình bày phần lớn chương này sâu hơn, với chứng minh của Göring. [@west2001, Chapter 4] đi chậm hơn, với nhiều bài tập về $\kappa$ và $\kappa'$. [@bondy2008, Chapter 5] trình bày khối và phân tích tai, và [@bondy2008, Chapter 9] trình bày định lý Menger và các dạng của nó.
