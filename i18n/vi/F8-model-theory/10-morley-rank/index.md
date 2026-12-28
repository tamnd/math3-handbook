---
title: "Hạng Morley và lý thuyết siêu việt hoàn toàn"
source: content/F8-model-theory/10-morley-rank/index.md
source_hash: "973db28e"
translator: agent
reviewed_by: ""
---

Xét mặt phẳng $\mathbb{C}^2$ và ba tập con định nghĩa được của nó: một điểm, đường cong $y = x^2$, và chính mặt phẳng. Điểm có số chiều $0$, đường cong có số chiều $1$ và mặt phẳng có số chiều $2$. Lý do thường gặp đến từ đại số hoặc từ hình học. Cũng có một lý do chỉ dùng phép đếm. Trong mặt phẳng có vô hạn đường cong rời nhau, và trên đường cong có vô hạn điểm rời nhau. @fig:morr-opening cho thấy cả hai điều này.

::: figure fig:morr-opening {fig=f8-morr-opening width=0.95}
Một điểm, một đường cong cùng với một số điểm của nó, và một mặt phẳng cùng với một số trong các đường cong rời nhau $y = x^2 + c$. Hình vẽ chỉ cho thấy các điểm thực. Các tập trong bài nằm trong $\mathbb{C}^2$, và mỗi họ kéo dài vô tận.
:::

Morley biến phép đếm này thành một định nghĩa không cần đến đại số. Một tập định nghĩa được khác rỗng có hạng ít nhất là $0$. Tập ấy có hạng ít nhất là $\alpha + 1$ nếu nó chứa vô hạn tập định nghĩa được rời nhau có hạng ít nhất là $\alpha$. Số thu được là một số thứ tự, hoặc không có cận nào cả.

Một tập định nghĩa được có hạng thì tách thành hữu hạn phần không thể tách tiếp được nữa, và số các phần này là bậc. Trong một ngôn ngữ đếm được, mọi công thức đều có hạng khi và chỉ khi trên mỗi tập đếm được chỉ có đếm được kiểu. Những tập vô hạn đơn giản nhất, tức là các tập có hạng $1$ và bậc $1$, mang một khái niệm số chiều cùng với các cơ sở, giống như các không gian vectơ. Một trường vô hạn có hạng thì đóng đại số.

Các Mục từ 10.1 đến 10.3 định nghĩa hạng và bậc. Mục 10.4 so sánh hạng với số các kiểu. Các Mục từ 10.5 đến 10.7 nghiên cứu các tập cực tiểu mạnh, các cơ sở và số chiều của chúng. Mục 10.8 và 10.9 chuyển sang các nhóm và các trường.

## Mục tiêu

Sau chương này bạn có thể:

1. tính hạng Morley và bậc Morley của một tập định nghĩa được trong các ví dụ;
2. tìm công thức xác định một kiểu trong số các kiểu có cùng hạng với nó;
3. quyết định xem một lý thuyết có ω-ổn định hay không, và dùng một cây các công thức để chứng minh rằng một lý thuyết không ω-ổn định;
4. chỉ ra rằng một tập là cực tiểu mạnh, và tìm các cơ sở và số chiều trong tập ấy;
5. dùng hạng như một số chiều, và tính hạng trong các họ;
6. dùng các dãy giảm, thành phần liên thông và bậc cho các nhóm và các trường có hạng.

## Kiến thức cần có

Từ Chương 1, bạn cần [[partial-elementary-map|các ánh xạ sơ cấp bộ phận]] (@def:mstr-partial-elementary), [[model-theoretic-algebraic-closure|bao đóng đại số trong một cấu trúc]] (@def:mstr-closure) và các quy tắc cho bao đóng ấy (@prop:mstr-closure-rules). Từ Chương 5, bạn cần các tập con định nghĩa được của một trường đóng đại số (@cor:acfm-line). Từ Chương 7, bạn cần các kiểu và cách thực hiện chúng (@prop:mtyp-realize), và các mô hình $\aleph_0$-bão hòa (@def:mtyp-saturated, @lem:mtyp-extend-one). Từ F2, bạn cần bổ đề König (@thm:psc-konig). Từ F3, bạn cần [[ordinal|số thứ tự]] và bổ đề Zorn (@thm:cho-zorn). Mục 10.9 dùng định lý cơ bản của lý thuyết Galois (@thm:ftgt-fundamental) và Định lý 90 của Hilbert (@thm:kumm-hilbert90) từ A5.
