---
title: "Ghi chú"
source: content/N9-partial-differential-equations/10-conservation-laws/notes.md
source_hash: "a84cc27f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1848, Stokes phát hiện rằng các nghiệm trơn cho một sóng âm kết thúc sau một thời gian hữu hạn, và ông đã xét một bước nhảy [@stokes1848]. Riemann nghiên cứu hai chất khí được ngăn cách bởi một bước nhảy, và theo dõi các sóng xuất phát từ đó [@riemann1860]. Các điều kiện tại một bước nhảy mang tên Rankine và Hugoniot, những người làm việc với nhiệt động lực học của chất khí [@rankine1870; @hugoniot1887].

Burgers nghiên cứu phương trình có độ nhớt như một mô hình của sự rối loạn [@burgers1948]. Hopf [@hopf1950] và Cole [@cole1951] đã giải nó, và Hopf cho độ nhớt dần tới $0$. Lax [@lax1957] và Oleinik [@oleinik1957] xử lý các thông lượng lồi tổng quát. Trong cùng những năm đó, mô hình giao thông xuất hiện [@lighthillwhitham1955; @richards1956], và Godunov công bố lược đồ của mình [@godunov1959]. Kruzkov tìm ra các bất đẳng thức đúng cho mọi thông lượng, với số biến không gian bất kỳ [@kruzkov1970].

## Đi tiếp từ đây

N22 xét các hệ luật bảo toàn, chẳng hạn các phương trình của chất khí. N17 trình bày lý thuyết nghiệm nhớt của các phương trình Hamilton-Jacobi. N11 định nghĩa nghiệm yếu của các phương trình eliptic. Chương 11 quay lại với các phương trình tuyến tính.

## Sách khác

[@evans2010, Sections 3.4 and 4.4] có công thức Lax-Oleinik, bài toán Riemann, thời gian dài và phép biến đổi Cole-Hopf. [@dafermos2016] là công trình lớn về lý thuyết này, cho một phương trình và cho các hệ. [@leveque1992] là một cuốn sách ngắn về lý thuyết và các phương pháp số, và [@leveque2002] tiếp nối nó.

Mathlib chưa có lý thuyết về luật bảo toàn [@mathlib2026]. Các công cụ dùng trong các chứng minh của ta thì đã có ở đó.
