---
title: Bài tập
source: content/G2-classical-geometry/08-projective-plane/exercises.md
source_hash: "9604ca57"
translator: agent
reviewed_by: ""
---

::: exercise exr:rpp-join-example {level=1}
Tìm đường thẳng qua các điểm $[1 : 2 : 1]$ và $[0 : 1 : 3]$ của $\mathbf{P}^2(\mathbb{R})$. Nó gặp đường thẳng ở vô cực $z = 0$ tại đâu?
:::

::: exercise exr:rpp-infinity-example {level=1}
Tìm điểm ở vô cực của đường thẳng $y = 2x + 1$ của $\mathbb{R}^2$. Những đường thẳng nào khác của $\mathbb{R}^2$ đi qua nó?
:::

::: exercise exr:rpp-f5-count {level=1}
$\mathbf{P}^2(\mathbb{F}_5)$ có bao nhiêu điểm và bao nhiêu đường thẳng? Mỗi đường thẳng có bao nhiêu điểm, và có bao nhiêu điểm nằm trên đường thẳng $z = 0$?
:::

::: exercise exr:rpp-dual-pappus {level=2}
Phát biểu đối ngẫu của @thm:rpp-pappus. Vẽ hình của cấu hình đối ngẫu trong $\mathbb{R}^2$.
:::

::: exercise exr:rpp-order-two {level=2}
Chứng minh rằng mọi mặt phẳng xạ ảnh cấp $2$ đều đẳng cấu với mặt phẳng Fano. Bỏ đi một đường thẳng và dùng @thm:rpp-affine-completion cùng các mặt phẳng afin cấp $2$ của Chương 1.
:::

::: exercise exr:rpp-affine-minus-line {level=2}
Chứng minh phần 2 của @thm:rpp-affine-completion. Trước hết, chứng tỏ rằng hai đường thẳng $m, m' \ne \ell$ song song trong cấu trúc còn lại khi và chỉ khi chúng gặp nhau trên $\ell$.
:::

::: exercise exr:rpp-desargues-special {level=2}
Trong bản đồ $z = 1$ của $\mathbf{P}^2(\mathbb{R})$, cho $O = (0, 0)$, $A = (1, 0)$, $B = (0, 1)$, $C = (1, 1)$, và $A' = (2, 0)$, $B' = (0, 3)$, $C' = (2, 2)$. Kiểm tra rằng hai tam giác phối cảnh từ $O$. Tìm các điểm $P$, $Q$, $R$ của @thm:rpp-desargues và đường thẳng qua chúng.
:::

::: exercise exr:rpp-f7-pappus {level=2 compute=true}
Dùng gói examples/G2/projective để liệt kê $57$ đường thẳng của $\mathbf{P}^2(\mathbb{F}_7)$ cùng các điểm của chúng. Chọn hai đường thẳng và ba điểm trên mỗi đường, tính ba điểm $C_{ij}$ của @thm:rpp-pappus, và kiểm tra rằng chúng thẳng hàng. Sau đó đếm các cấu hình trên mọi cặp đường thẳng.
:::

::: exercise exr:rpp-desargues-lift {level=3}
Chứng minh @thm:rpp-desargues từ @prop:rpp-desargues-space. Xem $\mathbf{P}^2(F)$ là mặt phẳng $w = 0$ của $\mathbf{P}^3(F)$. Chọn một điểm $S$ ngoài mặt phẳng này, và một điểm $B''$ trên đường thẳng $SB$ khác $S$ và $B$. Chứng tỏ rằng đường thẳng $OB''$ gặp đường thẳng $SB'$ tại một điểm $B'''$. Áp dụng mệnh đề cho các tam giác $AB''C$ và $A'B'''C'$, rồi chiếu từ $S$ trở lại mặt phẳng.
:::

::: exercise exr:rpp-moulton-fails {level=3}
Trong mặt phẳng Moulton của @ex:rpp-moulton-plane, cho $O = (-2, 1)$, $A = (-2, 2)$, $B = (0, 5)$, $C = (1, 3)$ và $A' = (-2, 4)$, $B' = (2, 9)$, $C' = (\frac{5}{2}, 4)$. Chứng tỏ rằng hai tam giác phối cảnh từ $O$ trong mặt phẳng Moulton. Tìm $P$, $Q$ và $R$, và chứng tỏ rằng chúng không nằm trên một đường thẳng Moulton.
:::

::: exercise exr:rpp-counting-axioms {level=3}
Cho $n \ge 2$. Một cấu trúc liên thuộc hữu hạn có $n^2 + n + 1$ điểm, mỗi đường thẳng có $n + 1$ điểm, mỗi điểm nằm trên $n + 1$ đường thẳng, và hai điểm phân biệt bất kỳ nằm trên đúng một đường thẳng. Chứng minh rằng hai đường thẳng phân biệt bất kỳ gặp nhau tại đúng một điểm.
:::

::: exercise exr:rpp-fano-axiom {level=3}
Một tứ đỉnh toàn phần có bốn đỉnh và sáu cạnh. Ba điểm chéo của nó là các điểm chung của các cạnh đối nhau: $AB \cap CD$, $AC \cap BD$, $AD \cap BC$. Với tứ đỉnh có các đỉnh $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 1 : 1]$ trong $\mathbf{P}^2(F)$, chứng minh rằng các điểm chéo thẳng hàng khi và chỉ khi $1 + 1 = 0$ trong $F$. Kiểm tra trường hợp $F = \mathbb{F}_2$ trong @fig:rpp-fano.
:::

::: exercise exr:rpp-desargues-space-converse {level=4 source=field1987}
Desargues làm việc trong không gian trước. Cho $ABC$ và $A'B'C'$ là hai tam giác trong hai mặt phẳng phân biệt của $\mathbf{P}^3(F)$, với $A \ne A'$, $B \ne B'$, $C \ne C'$. Giả sử $AB$ và $A'B'$ gặp nhau, $AC$ và $A'C'$ gặp nhau, và $BC$ và $B'C'$ gặp nhau. Chứng minh rằng các đường thẳng $AA'$, $BB'$, $CC'$ đi qua một điểm.
:::

::: exercise exr:rpp-moulton-affine {level=4 source=moulton1902}
Chứng minh rằng mặt phẳng Moulton là một mặt phẳng afin. Chứng tỏ rằng hai điểm nằm trên đúng một đường thẳng Moulton, và qua một điểm ngoài một đường thẳng có đúng một đường song song. Lấy hệ số góc của một đường thẳng bị bẻ gãy là hệ số góc của nó phía trên trục $x$.
:::

::: exercise exr:rpp-bruck-ryser {level=4 source=bruck1949}
Liệt kê các số $n \le 30$ không phải là lũy thừa của số nguyên tố. Định lý của Bruck và Ryser loại trừ những số nào trong số đó khỏi các cấp của mặt phẳng xạ ảnh? Với những số nào câu hỏi vẫn còn mở, biết rằng cấp $10$ đã bị loại trừ [@lam1991]?
:::

::: exercise exr:rpp-incidence-matrix {level=4 source=lam1991}
Đánh số các điểm và các đường thẳng của một mặt phẳng xạ ảnh cấp $n$ từ $1$ đến $N = n^2 + n + 1$. Ma trận liên thuộc $M$ có phần tử $1$ ở hàng $i$ và cột $j$ nếu điểm $i$ nằm trên đường thẳng $j$, và $0$ nếu không. Chứng minh rằng $M M^{T} = nI + J$, trong đó $J$ là ma trận toàn số một. Suy ra $M$ khả nghịch trên $\mathbb{R}$. Cuộc tìm kiếm của Lam nghiên cứu mã trên $\mathbb{F}_2$ sinh bởi các hàng của $M$ với $n = 10$.
:::

## Cùng trao đổi

- Mặt phẳng xạ ảnh thêm vào những điểm mà không ai có thể đến được. Đường thẳng ở vô cực là một sự thật về không gian hay một sự thật về các hình vẽ không gian? Mô hình các đường thẳng qua gốc tọa độ cho câu trả lời nào?
- Định lý Pappus là một mệnh đề chỉ về điểm và đường thẳng, vậy mà nó quyết định phép nhân có giao hoán hay không. Một mệnh đề về điểm và đường thẳng còn có thể phát hiện những sự thật nào khác về các con số?
