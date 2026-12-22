---
title: "Ghi chú"
source: content/A10-homological-algebra/13-total-derived-functors/notes.md
source_hash: "e6c83ecb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các hàm tử dẫn xuất toàn phần và tính chất phổ dụng thuộc về định nghĩa đầu tiên của các phạm trù dẫn xuất do Grothendieck và Verdier đưa ra [@verdier1996]. Brenner và Butler đưa ra các hàm tử nghiêng cho các đại số hữu hạn chiều vào năm 1980 [@brennerbutler1980]. Happel chuyển chủ đề này sang phạm trù dẫn xuất vào năm 1987 [@happel1987]. Định lý năm 1989 của Rickard [@rickard1989] là định lý Morita cho các phạm trù dẫn xuất. Lunts và Orlov chứng minh tính duy nhất của các nâng cấp vào năm 2010 [@luntsorlov2010].

## Đi tiếp từ đây

Chương này khép lại cuốn sách. Trong hình học đại số, các hàm tử $\mathbf{R}f_\ast$ và $\mathbf{L}f^\ast$ thỏa công thức chiếu và phép đổi cơ sở của Mục 13.5 trên các lược đồ. Các định lý đối ngẫu ở đó nói rằng $\mathbf{R}f_\ast$ có một liên hợp phải. Trong lý thuyết biểu diễn, giả thuyết Broué so sánh các khối của hai nhóm hữu hạn bằng một tương đương dẫn xuất (@exr:tdrf-broue).

Mathlib [@mathlib2026] có tính chất phổ dụng dưới tên `CategoryTheory.Functor.IsRightDerivedFunctor`, cho một hàm tử và một lớp các cấu xạ trở thành khả nghịch. Nó là chủ đề của @exr:tdrf-lean.

## Sách khác {#sec:tdrf-other-books}

Weibel [@weibel1994, Chapter 10] định nghĩa $\mathbf{R}F$ bằng cùng tính chất phổ dụng đó, và có định lý về hợp thành và $\mathbf{R}\operatorname{Hom}$. Gelfand và Manin [@gelfandmanin2003, Chapter III] làm việc với các lớp tương thích, như chúng tôi. Kashiwara và Schapira [@kashiwaraschapira2006] trình bày chi tiết các phức không bị chặn và các bó. Bài tổng quan của Keller [@keller2006] là một tài liệu tiếp theo tốt về các phạm trù dg.
