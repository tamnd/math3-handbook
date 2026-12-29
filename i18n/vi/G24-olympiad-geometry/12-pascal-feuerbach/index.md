---
title: "Pascal, Brianchon và Feuerbach"
source: content/G24-olympiad-geometry/12-pascal-feuerbach/index.md
source_hash: "debb9e46"
translator: agent
reviewed_by: ""
---

Đánh dấu sáu điểm trên một đường tròn, và đặt tên cho chúng là $A$, $B$, $C$, $D$, $E$, $F$ theo thứ tự tùy ý. Nối chúng theo thứ tự này thành một đường gấp khúc khép kín có sáu cạnh; đường gấp khúc này có thể tự cắt. Hai cạnh $AB$ và $DE$ đối nhau, $BC$ và $EF$ cũng vậy, và $CD$ và $FA$ cũng vậy. Trong @fig:pbf-opening, ba cặp cạnh đối nhau cắt nhau tại ba điểm của một đường thẳng, với hai thứ tự của cùng sáu điểm. Có phải lần nào điều này cũng đúng? Trong một lục giác đều, các cạnh đối nhau song song, và khi đó ta phải phát biểu khác đi.

::: figure fig:pbf-opening {fig=g24-pbf-opening width=0.95}
Cùng sáu điểm của một đường tròn, được nối theo hai thứ tự. Trong mỗi hình, ba cặp cạnh đối nhau cắt nhau tại ba điểm $X$, $Y$, $Z$, và ba điểm này nằm trên một đường thẳng.
:::

Trong Chương 5, ta đã vẽ đường tròn nội tiếp, ba đường tròn bàng tiếp và đường tròn chín điểm của một tam giác. Trong mọi hình vẽ, đường tròn chín điểm có vẻ tiếp xúc với bốn đường tròn kia, nhưng không hình vẽ nào loại trừ được một khe hở nhỏ. Chương này chứng minh cả hai sự kiện. Sự kiện thứ nhất là định lý Pascal, mà ta chứng minh bằng tỉ số kép của Chương 11. Nhờ cực và đường đối cực, từ định lý này ta suy ra định lý Brianchon về sáu tiếp tuyến. Sự kiện thứ hai là định lý Feuerbach, cột mốc của tập này. Ta chứng minh định lý ấy hai lần, bằng một phép nghịch đảo và bằng tọa độ trọng tâm. Mục cuối giải các bài toán Olympic cần đến nhiều công cụ của tập này.

## Mục tiêu

Sau chương này, bạn có thể:

1. chỉ ra rằng ba điểm nằm trên một đường thẳng bằng định lý Pascal, kể cả khi hai điểm trùng nhau hoặc khi đường tròn được thay bằng hai đường thẳng;
2. chỉ ra rằng ba đường thẳng cùng đi qua một điểm bằng định lý Brianchon, và tìm tâm đường tròn nội tiếp của một tứ giác;
3. chứng minh định lý Feuerbach bằng một phép nghịch đảo, và nói rõ mỗi đường tròn tiếp xúc từ phía nào;
4. tìm điểm Feuerbach trong tọa độ trọng tâm;
5. giải một bài toán bằng nhiều công cụ, và chọn cách ngắn nhất.

## Kiến thức cần có

Từ S16, bạn cần định lý đường phân giác và định lý về tiếp tuyến (@thm:smr-angle-bisector, @thm:cir-equal-tangents). Từ Chương 1, bạn cần góc định hướng (@prop:dan-laws, @prop:dan-isosceles, @thm:dan-concyclic, @prop:dan-tangent, @prop:dan-reflection), và từ Chương 2, điểm chính giữa của cung (@thm:cyq-arc-midpoint). Từ Chương 3, bạn cần phương tích của một điểm (@prop:rax-power) và trục đẳng phương (@thm:rax-radical-axis, @thm:rax-radical-centre). Từ Chương 4, bạn cần diện tích đại số (@lem:cev-signed-rules) và đường thẳng Newton (@thm:cev-newton-line). Từ Chương 5, bạn cần đường tròn chín điểm (@thm:tcc-nine-point), các tiếp điểm (@prop:tcc-tangent-lengths, @prop:tcc-touch-points), tâm các đường tròn bàng tiếp (@prop:tcc-excentres, @cor:tcc-incentre-excentre) và hệ thức Euler (@thm:tcc-euler-relation). Từ Chương 6, bạn cần các đường tròn tiếp xúc nhau (@prop:hmt-tangent-circles) và hai tam giác có các cạnh song song (@thm:hmt-parallel-triangles). Từ Chương 9, bạn cần các đường tròn trong tọa độ (@thm:bry-circle, @cor:bry-circles-named, @prop:bry-incircle-nine-point). Từ Chương 10, bạn cần ảnh của các đường cong (@thm:ivc-line-circle, @prop:ivc-tangent, @prop:ivc-power-circle). Từ Chương 11, bạn cần tỉ số kép (@def:plh-cross-ratio, @thm:plh-perspectivity, @prop:plh-circle, @lem:plh-fourth-point) và định lý La Hire (@prop:plh-la-hire).

::: note {for=teachers}
Có thể dạy @sec:pbf-pascal và @sec:pbf-brianchon trong cùng một buổi học. @sec:pbf-feuerbach là cột mốc và cần riêng một buổi; hãy yêu cầu học sinh tự vẽ phép nghịch đảo của @fig:pbf-inversion trước khi các em đọc chứng minh. @sec:pbf-coordinates dành cho học sinh đã học Chương 9. Trong @sec:pbf-olympiad, hãy đưa đề bài trước, và chỉ so sánh ba lời giải sau khi học sinh đã thử làm.
:::
