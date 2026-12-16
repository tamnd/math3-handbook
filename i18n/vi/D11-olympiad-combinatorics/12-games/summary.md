---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/12-games/summary.md
source_hash: "662ce2da"
translator: agent
reviewed_by: ""
---

- Một trò chơi vô tư hữu hạn theo luật chơi thông thường có một người thắng với một chiến lược. Các thế P là các thế mà từ đó người vừa đi thắng. Chúng tạo thành tập mà từ đó không nước đi nào ở lại trong tập, và mọi thế khác đều có một nước đi vào tập (@thm:cgt-zermelo). Một trò chơi trừ được giải bằng cách gán nhãn các đống theo thứ tự, và trò chơi đống sỏi của Putnam 2006 có vô hạn thế P nhờ một dãy hợp số liên tiếp (@prop:cgt-prime-heap).
- Một chiến lược ghép cặp đáp lại mỗi nước đi bằng nước đi cặp với nó, và nhờ vậy giữ được một lớp các thế tốt. Nó thắng trò chơi đồng xu trên bàn tròn (@prop:cgt-round-table) và trò chơi chốt của Putnam 2020 (@prop:cgt-pegs). Một nước đi tạo ra hai mối đe dọa cùng lúc thắng trò chơi khối đa diện của Putnam 2002 (@prop:cgt-polyhedron).
- Đánh cắp chiến lược cho thấy người đi sau không thể có chiến lược thắng khi một nước đi thêm không bao giờ gây hại. Người đi trước thắng Chomp (@thm:cgt-chomp) và Hex (@prop:cgt-hex-first), và người đi trước không thua tic-tac-toe trên bất kỳ bàn nào (@prop:cgt-tic-tac-toe), tất cả đều không cần một chiến lược đã biết.
- Trò chơi Nim ở thế P đúng khi tổng Nim của các đống bằng 0, và nước đi thắng giảm một đống $a_i$ xuống $a_i \oplus s$ (@thm:cgt-bouton).
- Giá trị Grundy của một thế là mex của các giá trị của các lựa chọn của nó, và nó bằng 0 đúng tại các thế P (@lem:cgt-grundy-zero). Giá trị của một tổng các trò chơi là tổng Nim của các giá trị của các phần (@thm:cgt-sprague-grundy). Vậy mọi thế của một trò chơi vô tư hữu hạn hoạt động trong các tổng như một đống Nim.
- Các giá trị của một trò chơi trừ cuối cùng tuần hoàn (@lem:cgt-subtraction-period). Các giá trị của Kayles có chu kỳ 12 từ 71 trở đi. Các thế P của trò chơi Wythoff là các cặp $(\lfloor k \phi \rfloor, \lfloor k \phi^2 \rfloor)$ và các ảnh đối xứng của chúng (@prop:cgt-wythoff).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \oplus b$ | tổng Nim của $a$ và $b$: các chữ số nhị phân của chúng cộng không nhớ | @sec:cgt-nim |
| $\operatorname{mex} S$ | số tự nhiên nhỏ nhất không thuộc tập hữu hạn $S$ | @sec:cgt-sprague-grundy |
| $\mathcal{G}(x)$ | giá trị Grundy của thế $x$ | @sec:cgt-sprague-grundy |
| $\phi$ | tỉ số vàng $(1 + \sqrt{5})/2$ | @sec:cgt-computing |
