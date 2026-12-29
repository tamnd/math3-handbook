---
title: "Tọa độ trọng tâm"
source: content/G24-olympiad-geometry/09-barycentric/index.md
source_hash: "84cf0e97"
translator: agent
reviewed_by: ""
---

Một cái khung nhẹ có dạng tam giác $ABC$ với các cạnh $a$, $b$, $c$. Ta treo tại các đỉnh $A$, $B$, $C$ ba vật nặng có khối lượng lần lượt là $a$, $b$ và $c$ gam (@fig:bry-opening). Phải đặt mũi kim đỡ khung tại điểm nào để khung thăng bằng? Hai vật nặng tại $B$ và $C$ thăng bằng tại điểm $D$ của $BC$ thỏa mãn $b \lvert BD \rvert = c \lvert DC \rvert$. Vậy $D$ là chân đường phân giác kẻ từ $A$, và điểm thăng bằng nằm trên đường phân giác $AD$. Điều tương tự đúng với $B$ và $C$, nên khung thăng bằng tại tâm đường tròn nội tiếp $I$.

::: figure fig:bry-opening {fig=g24-bry-opening width=0.55}
Các khối lượng $a$, $b$, $c$ đặt tại các đỉnh. Hai vật nặng tại $B$ và $C$ thăng bằng tại chân $D$ của đường phân giác, còn cả khung thăng bằng tại tâm đường tròn nội tiếp $I$.
:::

Điểm thăng bằng của các khối lượng $x$, $y$, $z$ là điểm $(xA + yB + zC)/(x + y + z)$. Trong chương này, ba khối lượng ấy là tọa độ của một điểm, và ta gọi chúng là tọa độ trọng tâm của điểm đó. Ta tính được các tọa độ này từ ba diện tích đại số, nên định lý Ceva và định lý Menelaus trở thành các định thức. Nhờ tích vô hướng, ta có các công thức về khoảng cách, góc vuông và đường tròn. Ở cuối chương, ta dùng loại tọa độ này để giải hai bài toán Olympic, và nói rõ khi nào một phương pháp khác tốt hơn.

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm tọa độ trọng tâm của một điểm từ ba diện tích, và tọa độ trọng tâm của các tâm của một tam giác;
2. viết phương trình của một đường thẳng, kiểm tra ba điểm có thẳng hàng không và ba đường thẳng có đồng quy không, và tính một diện tích;
3. tính một khoảng cách và kiểm tra một góc vuông;
4. viết phương trình của một đường tròn từ phương tích của các đỉnh;
5. tìm điểm liên hợp đẳng giác của một điểm, và tìm trục đẳng phương của đường tròn nội tiếp và đường tròn chín điểm;
6. xác định khi nào tọa độ là công cụ phù hợp với một bài toán Olympic.

## Kiến thức cần có

Từ S23, bạn cần vectơ và tích vô hướng (@thm:two-directions, @prop:dot-rules, @prop:dot-self, @cor:dot-perpendicular, @prop:line-normal-equation). Từ S16, bạn cần trọng tâm và tâm đường tròn nội tiếp (@thm:ctr-centroid, @thm:ctr-incentre), tam giác đồng dạng và đường phân giác (@thm:smr-aa, @thm:smr-angle-bisector), đường tròn (@prop:cir-three-points, @def:cir-tangent, @thm:cir-tangent-radius, @cor:cir-semicircle) và phương tích của một điểm (@def:cir-power). Từ S12, bạn cần @thm:pyth-theorem, từ S19, @prop:law-area và @thm:law-sines-circle, và từ S24, @thm:ieq-mean-three. Từ Chương 3, bạn cần phương tích và trục đẳng phương (@prop:rax-power, @def:rax-radical-axis, @thm:rax-radical-axis). Từ Chương 4, bạn cần diện tích đại số và điểm Gergonne (@def:cev-signed-area, @lem:cev-signed-rules, @prop:cev-centres). Từ Chương 5, bạn cần đường tròn nội tiếp, các đường tròn bàng tiếp và đường tròn chín điểm (@prop:tcc-tangent-lengths, @prop:tcc-touch-points, @prop:tcc-excentres, @prop:tcc-exradius, @def:tcc-nagel, @thm:tcc-nine-point, @prop:tcc-ah-om). Từ Chương 7, bạn cần điểm liên hợp đẳng giác (@def:lgt-isogonal, @thm:lgt-isogonal, @prop:lgt-symmedian-ratio).

::: note {for=teachers}
@sec:bry-areas và @sec:bry-lines vừa chung một buổi học, @sec:bry-distance và @sec:bry-circles chung một buổi, @sec:bry-conjugates và @sec:bry-choice chung một buổi. Hãy yêu cầu học sinh tính thử mỗi công thức với tam giác có các cạnh $13$, $14$, $15$ trước khi chứng minh. Khi đó học sinh thấy được các số trong một lời giải bằng tọa độ lớn đến mức nào.
:::
