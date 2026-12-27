---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/summary.md
source_hash: "9658fa3f"
translator: agent
reviewed_by: ""
---

- Một tập $F \subseteq E$ trở thành điểm $\chi^F$, và chi phí của nó trở thành một hàm tuyến tính (@def:pldy-incidence-vector). Tập chấp nhận được tốt nhất là góc tốt nhất của đa diện lồi của bài toán (@prop:pldy-linear-over-hull).
- Một hệ bất đẳng thức là đúng với một bài toán nếu đa diện lồi của nó có các góc là đúng các tập chấp nhận được (@cor:pldy-right-system).
- Tính đối ngẫu có các quy tắc cho mọi dấu (@prop:pldy-duality). Hai điểm chấp nhận được cùng tối ưu khi và chỉ khi điều kiện bù được thỏa mãn (@prop:pldy-slackness). Một hệ không có nghiệm thì có một chứng minh ngắn cho điều đó (@thm:pldy-farkas).
- Các mặt khác rỗng của một tập đa diện đến từ các tập hàng chặt. Các mặt cực tiểu là các không gian con afin có số chiều $n - \operatorname{rank} A$ (@thm:pldy-faces).
- Nếu $P$ có số chiều đầy đủ, thì các mặt tối đa là các hàng của hệ duy nhất không có hàng thừa (@thm:pldy-facets).
- Một hệ phương trình hữu tỉ có một nghiệm nguyên, hoặc một tổ hợp hữu tỉ của các phương trình chứng minh rằng nó không có (@lem:pldy-integer-farkas).
- Một tập đa diện hữu tỉ là nguyên khi và chỉ khi mỗi giá trị lớn nhất hữu hạn với $c$ nguyên là một số nguyên (@thm:pldy-edmonds-giles).
- Một hệ nguyên đối ngẫu hoàn toàn có vế phải nguyên mô tả một tập đa diện nguyên (@thm:pldy-tdi). Tính chất này thuộc về hệ, không thuộc về tập đa diện.
- Phương pháp ellipsoid cần một thủ tục tách và nhiều nhất $2n(n+1) \ln(R/r)$ bước (@thm:pldy-ellipsoid). Với các tập đa diện hữu tỉ, bài toán tách và bài toán tối ưu hóa khó như nhau (@thm:pldy-gls, chỉ phát biểu).
- Trong thực tế, một vòng lặp thêm các bất đẳng thức bị vi phạm, và phương pháp đơn hình đối ngẫu làm tiếp từ cơ sở cũ (@alg:pldy-cutting-loop).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi^F$ | vectơ liên thuộc của tập $F$ | @sec:pldy-polytope |
| $x(F)$ | tổng các tọa độ $x_e$ với $e \in F$ | @sec:pldy-polytope |
| $P_{\mathcal{F}}$ | đa diện lồi của bài toán với họ $\mathcal{F}$ các tập chấp nhận được | @sec:pldy-polytope |
| $\delta(v)$ | tập các cạnh tại đỉnh $v$ | @sec:pldy-polytope |
| $a_i$ | hàng $i$ của ma trận $A$ | @sec:pldy-duality |
| $A_j$ | cột $j$ của ma trận $A$ | @sec:pldy-duality |
| $A_I x \le b_I$ | các hàng của hệ $Ax \le b$ có số thứ tự trong $I$ | @sec:pldy-faces |
| $P_I$ | bao nguyên của tập đa diện $P$ | @sec:pldy-integral |
| $E(z, M)$ | ellipsoid có tâm $z$ và ma trận $M$ | @sec:pldy-separation |
