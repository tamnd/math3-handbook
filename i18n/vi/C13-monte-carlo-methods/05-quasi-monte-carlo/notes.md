---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/notes.md
source_hash: "b0527af9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1916, H. Weyl định nghĩa các dãy phân bố đều modulo 1, và ông chứng minh tiêu chuẩn của mình bằng các tổng mũ [@weyl1916]. J. F. Koksma chứng minh cận sai số của @thm:qmcd-koksma trong một biến năm 1942 [@koksma1942], và E. Hlawka chứng minh cận trong $d$ biến với biến phân theo nghĩa Hardy và Krause năm 1961 [@hlawka1961]. Năm 1968, S. K. Zaremba dùng phép lấy tích phân từng phần trong nhiều biến cho những cận như vậy [@zaremba1968], và đồng nhất thức trong chứng minh của @thm:qmcd-koksma-hlawka mang tên Hlawka và Zaremba.

K. F. Roth chứng minh cận dưới của @thm:qmcd-roth năm 1954 bằng một phương pháp hàm trực giao [@roth1954]. Năm 1972, W. M. Schmidt chứng minh cận $\log n/n$ cho độ lệch sao trong hình vuông [@schmidt1972b], và năm 2008, Bilyk, Lacey và Vagharshakyan cải tiến cận Roth trong mọi số chiều $d \ge 3$ [@bilyk2008].

J. H. Halton dựng các dãy của mình với các cơ số nguyên tố cùng nhau năm 1960 [@halton1960]. N. M. Korobov đưa ra các quy tắc với các điểm $\{k z/n\}$ năm 1959 [@korobov1959], và I. M. Sobol' dựng các lưới và các dãy của mình trong cơ số 2 năm 1967 [@sobol1967]. Năm 1972, T. T. Warnock tính độ lệch $L^2$ của các tập điểm bằng công thức của @prop:qmcd-l2-formula [@warnock1972]. A. B. Owen đưa ra phép xáo trộn các lưới năm 1995 [@owen1995], và ông tính phương sai của nó năm 1997 [@owen1997a; @owen1997b]. I. H. Sloan và H. Woźniakowski đưa ra các trọng số $\gamma_j$ năm 1998 [@sloan1998]. Năm 1997, Caflisch, Morokoff và Owen định nghĩa hai loại số chiều hiệu dụng [@caflisch1997].

## Đi tiếp từ đây

Chương 6 rời hình lập phương: nó lấy mẫu những phân phối mà ta chỉ biết sai khác một hằng số, bằng các xích Markov. Cuốn sách dự kiến về định lượng độ bất định cần các quy tắc dàn với phép dịch ngẫu nhiên của @sec:qmcd-randomized cho các phương trình eliptic có hệ số phụ thuộc vào một họ đếm được các tham số có phân phối đều. Kuo, Schwab và Sloan chặn sai số của chúng bằng một hằng số không phụ thuộc vào số tham số [@kuo2012], và một phiên bản đa mức làm giảm chi phí [@kuo2015].

## Sách khác

[@niederreiter1992] là chuyên khảo kinh điển về độ lệch, lưới, dãy và quy tắc dàn; [@kuipers1974] viết về sự phân bố đều modulo 1, [@matousek1999] về độ lệch hình học và [@sloan1994] về các quy tắc dàn. Chương này theo bài tổng quan [@dick2013] cho các không gian có trọng, cho @thm:qmcd-cbc và cho các lưới xáo trộn. [@owen2013] là cuốn sách miễn phí của A. B. Owen về các phương pháp Monte Carlo.

Mathlib có các chữ số của một số tự nhiên dưới tên `Nat.digits`, cùng với `Nat.digits_lt_base`, có tổng cấp số nhân dưới tên `geom_sum_eq`, và có các hàm có biến phân bị chặn trên một tập dưới tên `BoundedVariationOn`, với biến phân `eVariationOn` [@mathlib2026]. Độ lệch, các bất đẳng thức của Koksma và Hlawka, các lưới và các quy tắc dàn không có trong Mathlib.
