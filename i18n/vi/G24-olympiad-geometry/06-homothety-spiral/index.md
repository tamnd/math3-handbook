---
title: "Phép vị tự và phép đồng dạng xoắn"
source: content/G24-olympiad-geometry/06-homothety-spiral/index.md
source_hash: "ed0e1469"
translator: agent
reviewed_by: ""
---

Một đường tròn nhỏ $\omega$ nằm bên trong một đường tròn lớn $\Gamma$ và tiếp xúc với nó tại một điểm $T$. Một dây cung $AB$ của $\Gamma$ tiếp xúc với $\omega$ tại một điểm $P$ (@fig:hmt-opening). Hãy vẽ đường thẳng $TP$ và gọi $M$ là giao điểm thứ hai của nó với $\Gamma$. Trong mọi hình vẽ, dường như $M$ là điểm chính giữa của cung $AB$ không chứa $T$. Vì sao đường thẳng $TP$ chia cung này thành hai phần bằng nhau?

::: figure fig:hmt-opening {fig=g24-hmt-opening width=0.55}
Đường tròn $\omega$ tiếp xúc trong với $\Gamma$ tại $T$ và tiếp xúc với dây cung $AB$ tại $P$. Đường thẳng $TP$ cắt lại $\Gamma$ tại $M$, và hai cung $AM$ và $MB$ trông bằng nhau. Tiếp tuyến của $\Gamma$ tại $M$, vẽ nét đứt, song song với $AB$.
:::

Hãy tưởng tượng rằng $\omega$ lớn dần lên từ $T$, như một hình ảnh lớn dần lên từ bóng đèn của máy chiếu. Mọi khoảng cách đến $T$ đều tăng lên $R/r$ lần, với $R/r$ là tỉ số của hai bán kính, và $\omega$ trở thành $\Gamma$. Điểm $P$ đi dọc theo đường thẳng $TP$ đến $M$, còn tiếp tuyến $AB$ tại $P$ trở thành tiếp tuyến tại $M$, song song với $AB$. Vậy $M$ là điểm của $\Gamma$ mà tại đó tiếp tuyến song song với dây cung, và đó là điểm chính giữa của một cung. @prop:hmt-arc-midpoint biến hình ảnh này thành một chứng minh.

Phép biến hình phóng to mặt phẳng từ một điểm như thế là một phép vị tự. S12 dùng phép biến hình này với tỉ số dương; ở đây tỉ số có thể âm. Nó giữ nguyên phương của mọi đường thẳng, nên nó là công cụ cho các đường thẳng song song và cho hai đường tròn. Kết hợp với một phép quay quanh cùng một tâm, nó trở thành một phép đồng dạng xoắn, công cụ cho hai đoạn thẳng không song song.

## Mục tiêu

Sau chương này, bạn có thể:

1. tính toán với các phép vị tự, và tìm phép vị tự nối hai tam giác có các cạnh song song;
2. tìm các tâm vị tự của hai đường tròn, và dùng chúng cho tiếp tuyến, cho các đường tròn tiếp xúc nhau và cho định lý Monge;
3. tìm các phép vị tự của đường tròn chín điểm, và các phép vị tự của đường tròn nội tiếp và một đường tròn bàng tiếp;
4. tìm tâm của phép đồng dạng xoắn biến một đoạn thẳng thành một đoạn thẳng khác;
5. giải các bài toán Olympic có ẩn chứa một phép vị tự hoặc một phép đồng dạng xoắn.

## Kiến thức cần có

Từ S12, bạn cần phép vị tự với tỉ số dương và công thức của nó (@def:simf-enlargement, @prop:simf-any-centre). Từ S23, bạn cần vectơ vị trí (@def:coord-position-vector), cùng với acgumen, thương và phép quay của số phức (@prop:polar-equal, @prop:polar-quotient, @prop:polar-rotate-about). Từ S16, bạn cần tiếp tuyến và dây cung (@thm:cir-tangent-radius, @prop:cir-line-distance, @cor:cir-line-twice, @thm:cir-chord-perp, @cor:cir-semicircle), tam giác đồng dạng (@thm:smr-sss, @thm:smr-sas, @thm:smr-angle-bisector) và tam giác cân (@prop:iso-apex-line). Từ Chương 1, bạn cần góc định hướng (@prop:dan-laws, @lem:dan-direction, @lem:dan-orientation, @cor:dan-collinear, @thm:dan-concyclic, @prop:dan-tangent). Từ Chương 2, bạn cần điểm chính giữa của cung và điểm Miquel (@thm:cyq-arc-midpoint, @thm:cyq-miquel). Từ Chương 3, bạn cần độ dài đại số, phương tích của một điểm và trục đẳng phương (@def:rax-directed-length, @prop:rax-power, @thm:rax-radical-axis). Từ Chương 4, bạn cần cách viết tỉ số bằng diện tích và định lý Menelaus (@lem:cev-area-ratio, @thm:cev-menelaus). Từ Chương 5, bạn cần tam giác trung bình, đường tròn chín điểm, các đường tròn bàng tiếp, điểm Nagel và hệ thức Euler (@def:tcc-medial, @prop:tcc-ah-om, @thm:tcc-nine-point, @def:tcc-excircle, @prop:tcc-tangent-lengths, @prop:tcc-exradius, @prop:tcc-touch-points, @def:tcc-nagel, @thm:tcc-euler-relation).

::: note {for=teachers}
@sec:hmt-homothety và @sec:hmt-two-circles vừa chung một buổi học. @sec:hmt-triangle vừa một buổi, @sec:hmt-spiral cùng với @sec:hmt-same-sense vừa một buổi, và @sec:hmt-olympiad vừa một buổi.
:::
