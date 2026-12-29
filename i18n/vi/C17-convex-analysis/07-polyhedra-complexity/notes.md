---
title: "Ghi chú"
source: content/C17-convex-analysis/07-polyhedra-complexity/notes.md
source_hash: "799db65c"
translator: agent
reviewed_by: ""
---

## Lịch sử

W. M. Hirsch thông báo giả thuyết của ông cho G. B. Dantzig vào năm 1957, và Dantzig đưa nó vào cuốn sách năm 1963 của mình [@dantzig1963, p. 160; @santos2012, Section 1]. Klee và Walkup bác bỏ dạng không bị chặn vào năm 1967 bằng một tập đa diện số chiều $4$ có $8$ mặt tối đa và đường kính $5$. Trong cùng bài báo đó, họ chứng minh rằng cận cho mọi $n$ và $d$ suy ra từ trường hợp $n = 2d$, và họ chứng minh trường hợp này với $d \le 5$ [@kleewalkup1967; @santos2012, Section 1]. Trước đó Klee đã chứng minh cận với $d = 3$ [@santos2012, Section 1].

Hoffman chứng minh chặn sai số của mình vào năm 1952 [@hoffman1952]. Định lý về các cặp bù chặt là của Goldman và Tucker [@goldmantucker1957]. Năm 1972, Klee và Minty chứng minh rằng với quy tắc Dantzig, số phép xoay trên [[klee-minty-cube|khối lập phương Klee-Minty]] tăng theo hàm mũ [@klee1972]. Năm 1979, Khachiyan dùng phương pháp ellipsoid để đưa ra thuật toán đa thức đầu tiên cho các quy hoạch tuyến tính [@khachiyan1979]. Karmarkar tìm ra một phương pháp điểm trong đa thức vào năm 1984 [@karmarkar1984], và Renegar tìm ra một phương pháp dựa trên phương pháp Newton [@renegar1988]. Grötschel, Lovász và Schrijver làm cho phương pháp ellipsoid hoạt động với các số đã làm tròn và với một thủ tục tách thay cho một danh sách các hàng [@grotschellovaszschrijver1988].

Tardos tìm ra một thuật toán có số phép toán phụ thuộc vào ma trận chứ không phụ thuộc vào $b$ và $c$ [@tardos1986]. Spielman và Teng đưa ra phân tích trơn hóa để giải thích vì sao phương pháp đơn hình thường chạy trong thời gian đa thức [@spielman2004]. Bài toán 9 trong danh sách các bài toán cho thế kỷ hai mươi mốt của Smale yêu cầu tìm một thuật toán đa thức trên các số thực cho tính chấp nhận được của $A x \ge b$ [@smale1998]. Smale nêu việc tìm một thuật toán đa thức mạnh như một bài toán tương tự.

Kalai và Kleitman chứng minh cận tựa đa thức vào năm 1992 bằng một chứng minh ngắn [@kalaikleitman1992], và Todd cải tiến nó thành $(n - d)^{\log_2 d}$ vào năm 2014 [@todd2014]. Naddef chứng minh cận $n - d$ cho các đa diện lồi $0/1$ vào năm 1989 [@naddef1989]. Santos bác bỏ giả thuyết Hirsch vào năm 2012 bằng định lý $d$ bước mạnh và một đa diện con thoi số chiều $5$ có $48$ mặt tối đa [@santos2012]. Bài tổng quan của ông mô tả các phản ví dụ về sau và các câu hỏi còn mở [@santos2013].

## Đi tiếp từ đây

Chương 8 của cuốn sách này thay góc tọa độ không âm của một quy hoạch tuyến tính bằng một nón. Phương pháp ellipsoid của @sec:lpcx-ellipsoid chỉ cần một nửa không gian chứa tập và không chứa tâm, nên nó mở rộng được cho nhiều tập lồi. Cuốn sách về tối ưu tổ hợp (C7) dùng điều này để chứng minh rằng bài toán tách và bài toán tối ưu trên một tập đa diện khó như nhau. Cuốn đó cũng nghiên cứu các tập đa diện nguyên và các công thức mở rộng. Cuốn sách về hình học lồi (G26) trình bày các tính chất tổ hợp của đa diện lồi, không chỉ riêng đồ thị.

Giả thuyết Hirsch dạng đa thức hỏi xem $\Delta(d, n)$ có bị chặn bởi một đa thức theo $n$ hay không. Từ đa diện con thoi của mình, Santos dựng một họ vô hạn các đa diện lồi có số chiều cố định với đường kính lớn hơn $(1 + \varepsilon) n$, với một $\varepsilon > 0$ cố định [@santos2012, Theorem 1.8]. Các cận dưới như vậy là tuyến tính theo $n$, còn cận trên của @thm:lpcx-diameter là tựa đa thức. @sec:lpcx-strongly-polynomial nói đến hai bản thảo tháng 11 năm 2026 về câu hỏi này và về quy hoạch tuyến tính đa thức mạnh.

## Sách khác

Sách của Schrijver trình bày các tập đa diện, độ lớn của các số và phương pháp Khachiyan trong các Chương 7, 8, 10 và 13 [@schrijver1986]. Sách của Grötschel, Lovász và Schrijver là sách chuẩn về phương pháp ellipsoid có làm tròn [@grotschellovaszschrijver1988]. Sách của Chvátal là một giáo trình nhập môn về phương pháp đơn hình và đối ngẫu [@chvatal1983]. Bài tổng quan của Santos và bài viết ngắn của Todd là những trình bày ngắn và dễ đọc về bài toán đường kính [@santos2013; @todd2014]. Trong Mathlib, `Set.extremePoints` cho các điểm cực biên của một tập, và `Matrix.det_apply` khai triển định thức thành các tích gồm một phần tử từ mỗi hàng, như trong chứng minh của @eq:lpcx-det-bound.
