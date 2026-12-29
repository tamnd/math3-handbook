---
title: "Cực, đường đối cực và hàng điểm điều hòa"
source: content/G24-olympiad-geometry/11-poles-polars/index.md
source_hash: "24988eb7"
translator: agent
reviewed_by: ""
---

Một đường tròn được vẽ trên một tờ giấy, nhưng tâm của nó không được đánh dấu. Một điểm $P$ nằm bên ngoài đường tròn. Bạn có một cái thước thẳng không chia vạch, và không có compa. Hãy vẽ hai tiếp tuyến kẻ từ $P$ đến đường tròn. Với cái thước, bạn vẽ được đường thẳng đi qua hai điểm đã có, và bạn được dùng mỗi giao điểm của hai đường thẳng đã vẽ. Cách dựng thông thường cần có tâm, nên ở đây bạn không dùng được cách đó.

@fig:plh-opening cho thấy một cách dựng đúng. Vẽ hai đường thẳng đi qua $P$ và cắt đường tròn, một đường tại $A$, $B$ và một đường tại $C$, $D$. Nối $A$ với $D$ và $B$ với $C$, hai đường thẳng này cắt nhau tại $X$. Nối $A$ với $C$ và $B$ với $D$, hai đường thẳng này cắt nhau tại $Y$. Khi đó đường thẳng $XY$ cắt đường tròn tại hai tiếp điểm $U$ và $V$.

::: figure fig:plh-opening {fig=g24-plh-opening width=0.7}
(a) Các tiếp tuyến kẻ từ $P$, vẽ chỉ bằng thước thẳng. Hai đường thẳng đi qua $P$ cắt đường tròn tại $A$, $B$ và tại $C$, $D$. Hai đường thẳng $AD$ và $BC$ cắt nhau tại $X$, và hai đường thẳng $AC$ và $BD$ cắt nhau tại $Y$. Đường thẳng $XY$ (được tô màu) cắt đường tròn tại $U$ và $V$, và $PU$ và $PV$ là hai tiếp tuyến. (b) Đường đối cực của $P$ (được tô màu) đi qua điểm nghịch đảo $P'$ và vuông góc với $OP$. Một điểm $Q$ của đường đối cực này có đường đối cực (màu xám) đi qua $P$.
:::

Vì sao đường thẳng $XY$ đi qua các tiếp điểm, và bạn làm được gì khi hai trong các đường thẳng song song với nhau? Câu trả lời dùng tỉ số kép, một số gắn với bốn điểm trên một đường thẳng và không thay đổi khi ta chiếu các điểm đó từ một điểm. Bốn điểm có tỉ số kép $-1$ tạo thành một hàng điểm điều hòa. @sec:plh-polar chứng minh cách dựng này và biến nó thành một thuật toán.

## Mục tiêu

Sau chương này, bạn có thể:

1. tính tỉ số kép của bốn điểm trên một đường thẳng, của bốn đường thẳng đi qua một điểm và của bốn điểm trên một đường tròn, kèm theo dấu;
2. dùng tính chất phép chiếu từ một điểm giữ nguyên tỉ số kép, kể cả khi có một đường thẳng song song;
3. tìm các hàng điểm điều hòa ở hai đường phân giác của một góc, trong một tứ giác toàn phần và trên một đường tròn Apollonius;
4. dùng tứ giác điều hòa, cùng với các tiếp tuyến và các đường đối trung của nó;
5. tìm đường đối cực của một điểm, dùng định lý La Hire, và vẽ tiếp tuyến chỉ bằng thước thẳng;
6. chứng minh định lý Brocard, và dùng tam giác tạo bởi ba giao điểm của một tứ giác nội tiếp;
7. giải các bài toán Olympic bằng cực, đường đối cực và hàng điểm điều hòa.

## Kiến thức cần có

Từ Chương 1, bạn cần góc định hướng (@def:dan-directed-angle, @lem:dan-direction, @prop:dan-laws, @prop:dan-signed, @prop:dan-triangle-sum), bốn điểm trên một đường tròn (@thm:dan-concyclic) và tiếp tuyến (@prop:dan-tangent). Từ Chương 3, bạn cần độ dài đại số (@def:rax-directed-length, @lem:rax-directed-rules), tỉ số đại số (@prop:rax-signed-ratio), phương tích của một điểm (@prop:rax-power) và hai đường tròn trực giao (@prop:rax-orthogonal). Từ Chương 4, bạn cần định lý Ceva (@thm:cev-ceva) và định lý Menelaus (@thm:cev-menelaus). Từ Chương 6, bạn cần phép vị tự (@def:hmt-homothety, @prop:hmt-image). Từ Chương 7, bạn cần các cặp điểm tách nhau (@sec:lgt-ptolemy), định lý Ptolemy (@thm:lgt-ptolemy) và đường đối trung (@prop:lgt-symmedian-tangents). Từ Chương 10, bạn cần phép nghịch đảo (@def:ivc-inversion, @lem:ivc-similar). Từ S16, bạn cần đường tròn (@prop:cir-three-points, @cor:cir-line-twice, @cor:cir-semicircle), tiếp tuyến (@def:cir-tangent, @thm:cir-tangent-radius, @thm:cir-equal-tangents), định lý đường phân giác (@thm:smr-angle-bisector) và trường hợp đồng dạng cạnh góc cạnh (@thm:smr-sas). Từ S19, bạn cần góc nghiêng (@def:uci-inclination) và định lý sin (@thm:law-sines, @thm:law-sines-circle), và từ S23, vectơ và tích vô hướng (@def:coord-position-vector, @prop:dot-rules, @cor:dot-perpendicular, @thm:dot-cosine).

::: note {for=teachers}
@sec:plh-cross-ratio vừa một buổi học, @sec:plh-harmonic một buổi, @sec:plh-quadrilateral và @sec:plh-polar chung một buổi, và @sec:plh-brocard và @sec:plh-olympiad chung một buổi. Hãy để học sinh tự vẽ cách dựng ở đầu chương bằng thước thẳng trước buổi học đầu tiên. Các em sẽ thấy rằng đường thẳng $XY$ không phụ thuộc vào hai đường thẳng đi qua $P$.
:::
