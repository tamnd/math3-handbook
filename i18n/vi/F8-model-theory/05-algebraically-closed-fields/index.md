---
title: "Trường đóng đại số, nguyên lý Lefschetz và định lý Ax-Grothendieck"
source: content/F8-model-theory/05-algebraically-closed-fields/index.md
source_hash: "0783bea7"
translator: agent
reviewed_by: ""
---

Hai đa thức $x^2 - 3x + 2$ và $x^2 - x - 2$ có nghiệm chung không? Trên các số thực, ta có thể nhìn vào đồ thị của chúng, như trong @fig:acfm-opening. Cả hai parabol cắt trục hoành tại $x = 2$. Trên các số phức, ta không vẽ được đồ thị, nhưng một đa thức theo các hệ số vẫn cho ta câu trả lời.

::: figure fig:acfm-opening {fig=f8-acfm-opening width=0.95}
Đồ thị của $y = x^2 - 3x + 2$ và $y = x^2 - x - 2$ trên đường thẳng thực, giữa $x = -2$ và $x = 4$. Hai đồ thị cùng gặp trục hoành tại $x = 2$, và giá trị $R = 0$ của Mục 5.1 cho biết điều này chỉ từ các hệ số. Các nghiệm phức, mà hình vẽ không thể hiện được, cũng cho cùng câu trả lời.
:::

Với hai đa thức bậc hai monic $x^2 + ax + b$ và $x^2 + cx + d$, Mục 5.1 chỉ ra rằng trong một trường đóng đại số có một nghiệm chung khi và chỉ khi
$$ a^2 d - abc - acd + b^2 + bc^2 - 2bd + d^2 = 0 . $$
Lượng từ “có một nghiệm” không còn nữa, và cùng một đa thức dùng được ở mọi đặc số. Chương này chứng minh rằng mỗi câu hỏi bậc nhất về các trường đóng đại số đều có một câu trả lời thuộc loại này, và rút ra các hệ quả trong đại số và trong hình học.

Mục 5.2 khử các lượng từ bằng tiêu chuẩn của Chương 4, và Mục 5.3 biến chứng minh thành một chương trình. Các Mục 5.4 đến 5.7 rút ra các hệ quả: định lý không điểm, các bao đóng, các hàm định nghĩa được và các mã. Mục 5.8 chuyển các câu từ đặc số dương sang $\mathbb{C}$, và Mục 5.9 chứng minh định lý của Ax và Grothendieck.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng lý thuyết các trường đóng đại số có tính chất khử lượng từ, và tính dạng không có lượng từ của một công thức có một lượng từ;
- quyết định những tập con nào của $K^n$ định nghĩa được trong một trường đóng đại số $K$, và chỉ ra rằng một tập như $\mathbb{R}$ thì không định nghĩa được;
- chứng minh định lý không điểm từ phép khử lượng từ, ở dạng yếu và ở dạng mạnh;
- tính bao đóng định nghĩa được và bao đóng đại số của một tập trong một trường đóng đại số;
- viết một hàm định nghĩa được bằng các hàm hữu tỉ trên từng mảnh, và tìm mã của một tập hữu hạn;
- chuyển một câu giữa $\mathbb{C}$ và các trường đóng đại số có đặc số lớn, và biết những phát biểu nào không chuyển được;
- chứng minh định lý của Ax và Grothendieck, và dạng của định lý này cho các ánh xạ định nghĩa được.

## Kiến thức cần có

Từ F2, bạn cần các lý thuyết $\operatorname{ACF}$ và $\operatorname{ACF}_p$ (@prop:dfn-acf-complete) và bốn dạng của nguyên lý Lefschetz (@lem:dfn-lefschetz), cùng với trường hợp đa thức của định lý Ax-Grothendieck (@prop:dfn-ax-grothendieck). Từ các chương trước, bạn cần các bao đóng và các phần tử ảo của Chương 1 (@def:mstr-closure, @def:mstr-eq), các siêu tích của Chương 3, và tiêu chuẩn [[quantifier-elimination|khử lượng từ]] của Chương 4 (@thm:qelm-test). Từ A4 và A5, bạn cần [[unique-factorization-domain|sự phân tích duy nhất]] của các đa thức (@cor:pring-z-ufd), định lý cơ sở Hilbert (@thm:noeth-hilbert-basis), [[algebraic-closure|bao đóng đại số]] của một trường (@thm:aclo-uniqueness) và các [[perfect-field|trường hoàn chỉnh]] (@def:sepn-perfect).
