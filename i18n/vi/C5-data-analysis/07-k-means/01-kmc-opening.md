---
title: "Các nhóm không có nhãn"
source: content/C5-data-analysis/07-k-means/01-kmc-opening.md
source_hash: "b83df9a7"
translator: agent
reviewed_by: ""
---

Các con chim cánh cụt của Chương 1 thuộc ba loài, Adelie, Chinstrap và Gentoo, với 151, 68 và 123 con. Giả sử một nhà sinh học có bốn số đo của mỗi con chim nhưng đã mất thông tin về loài. Các con chim có chia thành nhóm không, và thành bao nhiêu nhóm? Tìm các nhóm trong dữ liệu không có nhãn là nhiệm vụ của phân cụm.

## Phân hoạch và nhãn

Cho dữ liệu là các điểm $x_1, \dots, x_n \in \mathbb{R}^p$, các hàng của một ma trận dữ liệu. Một phép phân cụm thành $k$ cụm là một phân hoạch $\mathcal{C} = \{C_1, \dots, C_k\}$ của tập chỉ số $\{1, \dots, n\}$ thành $k$ tập khác rỗng, gọi là các cụm. Một chương trình lưu nó dưới dạng các nhãn $\ell_1, \dots, \ell_n \in \{1, \dots, k\}$, với $i \in C_{\ell_i}$. Các nhãn chỉ được xác định sai khác một hoán vị của $1, \dots, k$. Các nhãn $(1, 1, 2, 2)$ và $(2, 2, 1, 1)$ cho cùng một phân hoạch.

Số phân hoạch của $n$ điểm thành $k$ cụm khác rỗng là số Stirling $S(n, k)$ của @def:stirling-second. Với $k = 3$ số này là $(3^n - 3 \cdot 2^n + 3)/6$, nên các con chim cánh cụt có khoảng $2.5 \cdot 10^{162}$ phân hoạch thành ba cụm. Không chương trình nào có thể thử hết chúng.

## Không có câu trả lời đúng

Một cụm nên là một nhóm điểm nằm gần nhau và xa các điểm còn lại. Cùng các điểm đó có thể cho thấy hai nhóm ở thang đo thô và sáu nhóm ở thang đo mịn. Đổi đơn vị của một biến làm thay đổi mọi khoảng cách, và cùng với chúng là các nhóm. Một chương trình cần một mục tiêu chính xác, và các mục tiêu khác nhau cho các cụm khác nhau. @sec:kmc-limits làm rõ điều này bằng một định lý của Kleinberg.

Có hai lựa chọn đứng trước mọi phương pháp. Lựa chọn thứ nhất là khoảng cách. Ta dùng khoảng cách Euclid trên dữ liệu chuẩn hóa của @def:dmx-standardized, để mỗi số đo có phương sai 1. Trên dữ liệu thô, khối lượng cơ thể tính bằng gam có phương sai $6.43 \cdot 10^5$, so với 198 hoặc nhỏ hơn ở các cột khác, và nó gần như một mình quyết định các cụm (@exr:kmc-raw-penguins). Lựa chọn thứ hai là số cụm $k$. Phần lớn các phương pháp nhận $k$ như một giá trị cho trước, và @sec:kmc-validity hỏi cách chọn nó.

## Loài như một phép kiểm tra

Khung bên phải của @fig:kmc-opening cho thấy các cụm của k-means với $k = 3$, phương pháp của @sec:kmc-problem đến @sec:kmc-plusplus. Bảng dưới đây đếm số chim của mỗi cụm theo loài.

| cụm | Adelie | Chinstrap | Gentoo | kích thước |
| --- | --- | --- | --- | --- |
| 1 | 127 | 5 | 0 | 132 |
| 2 | 24 | 63 | 0 | 87 |
| 3 | 0 | 0 | 123 | 123 |

Cụm 3 chứa toàn bộ chim Gentoo và không chứa con nào khác. Các cụm 1 và 2 chia các con Adelie và Chinstrap, với 29 con nằm sai phía. Để đếm chúng, ta ghép mỗi cụm với một loài khác nhau sao cho càng nhiều con chim khớp với cụm của mình càng tốt. Những con còn lại bị xếp sai. Ở đây phép ghép tốt nhất ghép cụm 1 với Adelie và cụm 2 với Chinstrap, và $24 + 5 = 29$ con bị xếp sai.

Trung bình của các cụm theo đơn vị gốc cho thấy chương trình đã tìm thấy gì. Cụm 1 có chiều dài mỏ trung bình 38.2 mm, chiều sâu mỏ 18.1 mm, chiều dài vây 188.4 mm và khối lượng cơ thể 3584.7 g. Cụm 2 có 47.5 mm, 18.8 mm, 196.9 mm và 3902.0 g, còn cụm 3 có 47.5 mm, 15.0 mm, 217.2 mm và 5076.0 g. Vậy chim Gentoo lớn, với vây dài và mỏ nông. Chim Chinstrap có mỏ dài như chim Gentoo và chiều sâu mỏ như chim Adelie.

Với $k = 2$, cùng phương pháp đó đặt toàn bộ 151 con Adelie và toàn bộ 68 con Chinstrap vào một cụm và 123 con Gentoo vào cụm còn lại. Câu trả lời này không sai. Chim Adelie và Chinstrap giống nhau hơn so với mức mỗi loài giống chim Gentoo, và một cái nhìn thô thấy hai nhóm.

::: check chk:kmc-opening
1. Tìm số phân hoạch của bốn điểm thành hai cụm khác rỗng, và liệt kê chúng cho các điểm $a, b, c, d$.
2. Các nhãn $(1, 1, 2, 2, 3)$ và $(3, 3, 1, 1, 2)$ có cho cùng một phân hoạch của năm điểm không?
3. Với $k = 2$, các cụm chứa 151 con Adelie và 68 con Chinstrap, và 123 con Gentoo. Có bao nhiêu con chim bị xếp sai so với ba loài?
:::
