---
title: "Phép nghịch đảo"
source: content/G24-olympiad-geometry/10-circle-inversion/index.md
source_hash: "37d497f9"
translator: agent
reviewed_by: ""
---

Một đường tròn $\omega_2$ nằm bên trong một đường tròn $\omega_1$, và hai đường tròn không có điểm chung. Vẽ một đường tròn $\gamma_1$ tiếp xúc trong với $\omega_1$ và tiếp xúc ngoài với $\omega_2$. Vẽ $\gamma_2$ cũng tiếp xúc như thế với hai đường tròn này, và tiếp xúc ngoài với $\gamma_1$. Sau đó vẽ $\gamma_3$ bên cạnh $\gamma_2$, và cứ thế đi vòng quanh $\omega_2$. Trong @fig:ivc-opening, đường tròn thứ sáu tiếp xúc với đường tròn thứ nhất, và chuỗi khép kín. Bây giờ hãy bắt đầu lại với một đường tròn thứ nhất khác. Sau sáu đường tròn, chuỗi có khép kín nữa không?

::: figure fig:ivc-opening {fig=g24-ivc-opening width=0.5}
Một chuỗi sáu đường tròn nằm giữa $\omega_1$ và $\omega_2$. Mỗi đường tròn tiếp xúc trong với $\omega_1$, tiếp xúc ngoài với $\omega_2$, và tiếp xúc với hai đường tròn bên cạnh nó. Chuỗi bắt đầu từ $\gamma_1$ và khép kín sau sáu đường tròn.
:::

Nếu hai đường tròn đồng tâm thì câu trả lời rất dễ: một phép quay quanh tâm chung biến một chuỗi khép kín thành một chuỗi khép kín. Chương này xây dựng một phép biến hình của mặt phẳng, gọi là phép nghịch đảo, biến hai đường tròn đã cho thành hai đường tròn đồng tâm. Nó biến đường tròn thành đường tròn hoặc đường thẳng, và biến hai đường tiếp xúc nhau thành hai đường tiếp xúc nhau. Vậy hình vẽ khó trở thành hình vẽ dễ, và @thm:ivc-steiner trả lời câu hỏi này trong @sec:ivc-uses.

Một phép nghịch đảo có thể biến đường tròn thành đường thẳng, nên một bài toán có nhiều đường tròn đi qua một điểm trở thành một bài toán về các đường thẳng. Chương 11 của G2 dùng phép nghịch đảo để nghiên cứu hình học của đĩa Poincaré.

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm ảnh của một điểm, và tính xem một khoảng cách và một góc thay đổi thế nào qua một phép nghịch đảo;
2. tìm ảnh của mỗi đường thẳng và mỗi đường tròn, và nói rõ ảnh thiếu điểm nào;
3. dùng tính chất phép nghịch đảo bảo toàn sự tiếp xúc và góc vuông, và biến hai đường tròn thành hai đường tròn đồng tâm;
4. dùng phép nghịch đảo có tâm tại một đỉnh của tam giác và có bán kính $\sqrt{bc}$;
5. chọn tâm nghịch đảo và bán kính nghịch đảo trong một bài toán Olympic, và nhận ra khi nào phép nghịch đảo không giúp được gì.

## Kiến thức cần có

Từ S16, bạn cần đường tròn và tiếp tuyến (@def:cir-tangent, @thm:cir-tangent-radius, @thm:cir-equal-tangents, @cor:cir-semicircle, @lem:cir-inside), tam giác đồng dạng (@thm:smr-aa, @thm:smr-sas, @thm:smr-sss, @thm:smr-angle-bisector, @thm:pyt-similar) và bất đẳng thức tam giác (@thm:iso-triangle-inequality, @prop:iso-apex-line). Từ S19, bạn cần @thm:law-cosines và @thm:dha-double, và từ S23, vectơ vị trí (@def:coord-position-vector). Từ Chương 1, bạn cần góc định hướng và chiều của ba điểm (@prop:dan-laws, @prop:dan-signed, @prop:dan-reflection, @prop:dan-isosceles, @prop:dan-triangle-sum, @lem:dan-orientation). Từ Chương 2, bạn cần các ảnh đối xứng của trực tâm (@thm:cyq-reflect-orthocentre). Từ Chương 3, bạn cần phương tích của một điểm (@prop:rax-power, @thm:rax-radical-axis, @prop:rax-tangent-converse, @ex:rax-orthocentre), hai đường tròn trực giao (@def:rax-orthogonal, @prop:rax-orthogonal) và các họ đường tròn đồng trục (@def:rax-coaxal, @prop:rax-limit-points, @prop:rax-orthogonal-family). Từ Chương 5, bạn cần các đường tròn bàng tiếp (@prop:tcc-tangent-lengths, @prop:tcc-exradius), đường tròn chín điểm (@thm:tcc-nine-point) và @prop:tcc-pedal-sides. Từ Chương 6, bạn cần phép vị tự (@prop:hmt-image) và hai đường tròn tiếp xúc nhau (@prop:hmt-tangent-circles). Chương 7 chỉ được dùng trong một nhận xét về bất đẳng thức Ptolemy.

::: note {for=teachers}
@sec:ivc-map và @sec:ivc-circles vừa một buổi học, còn @sec:ivc-angles cần riêng một buổi. Với @sec:ivc-uses, @sec:ivc-vertex và @sec:ivc-olympiad, mỗi mục vừa một buổi. Hãy yêu cầu học sinh vẽ ảnh của mỗi hình trước khi chứng minh điều gì về ảnh đó. Phần lớn các lỗi khi dùng phép nghịch đảo là do nhầm tâm của đường tròn ảnh và quên điểm bị thiếu.
:::
