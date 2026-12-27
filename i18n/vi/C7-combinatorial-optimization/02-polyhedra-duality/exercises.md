---
title: "Bài tập"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/exercises.md
source_hash: "352da57c"
translator: agent
reviewed_by: ""
---

::: exercise exr:pldy-path {level=1}
Một đường đi có ba đỉnh, xem như một đồ thị, có các cạnh 12 và 23. Hãy liệt kê các tập độc lập của nó. Sau đó cho một hệ bất đẳng thức của đa diện lồi của các tập này, và kiểm tra hệ đó bằng cách tính mọi góc.
:::

::: exercise exr:pldy-route-dual {level=1}
Bản đồ của Mục 1.1 có các con đường AB 5, AC 6, AH 5, BC 5, BE 4, BH 4, CD 5, CF 5, DE 4, DG 4, EH 4, FG 6. Bài toán đối ngẫu của bài toán tìm đường đi ngắn nhất từ A đến G có một số tự do $\pi_v$ cho mỗi thị trấn. Nó là cực đại hóa $\pi_G - \pi_A$ với ràng buộc $\lvert \pi_u - \pi_v \rvert \le \ell_{uv}$ cho mỗi con đường $uv$ có độ dài $\ell_{uv}$. Hãy chứng minh trực tiếp đối ngẫu yếu cho cặp bài toán này. Sau đó tìm các số $\pi$ và một đường đi chứng minh tính tối ưu của nhau.
:::

::: exercise exr:pldy-prism {level=1}
Tìm mọi mặt của hình lăng trụ $\{x \in \mathbb{R}^3 : x_1 \ge 0, \ x_2 \ge 0, \ x_1 + x_2 \le 1, \ 0 \le x_3 \le 1\}$, và đếm chúng theo số chiều.
:::

::: exercise exr:pldy-triangle-facet {level=1}
Cho $P = \{x \in \mathbb{R}^3 : x \ge 0, \ x_1 + x_2 + x_3 \le 1\}$. Với mỗi bất đẳng thức hợp lệ $x_1 + x_2 + x_3 \le 1$, $x_1 + x_2 \le 1$, $x_1 \le 1$, $-x_3 \le 0$ và $x_1 + 2x_2 \le 3$, hãy tìm mặt mà nó xác định và số chiều của mặt này. Những mặt nào là mặt tối đa?
:::

::: exercise exr:pldy-intersection {level=2}
Chứng minh rằng giao của hai mặt của một tập đa diện $P$ là một mặt của $P$. Hãy cho một bất đẳng thức xác định nó.
:::

::: exercise exr:pldy-integral-faces {level=2}
Chứng minh rằng mỗi mặt của một tập đa diện nguyên là một tập đa diện nguyên. Nếu một tập đa diện không phải là nguyên, thì có phải mỗi mặt tối đa của nó cũng không phải là nguyên?
:::

::: exercise exr:pldy-no-corner {level=2}
1. Cho $P$ là tập các $x \in \mathbb{R}^3$ với $x_1 - x_2 \le 1$, $x_2 - x_3 \le 1$ và $x_3 - x_1 \le 1$. Hãy chứng tỏ rằng $P$ không có góc, và tìm các mặt cực tiểu của nó. $P$ có phải là nguyên không?
2. Chứng minh rằng một tập đa diện khác rỗng không có góc khi và chỉ khi nó chứa một đường thẳng.
:::

::: exercise exr:pldy-sum {level=2}
Cho $P$ và $Q$ là các đa diện lồi khác rỗng trong $\mathbb{R}^n$ và $P + Q = \{p + q : p \in P, \ q \in Q\}$.

1. Chứng minh rằng $P + Q$ là một đa diện lồi, và mỗi góc của $P + Q$ chỉ có một cách viết duy nhất thành $p + q$, trong đó $p$ và $q$ là các góc.
2. Tìm các góc của $P + Q$ với hình vuông $P = [0, 1]^2$ và tam giác $Q$ có các góc $(0, 0)$, $(1, 0)$, $(0, 1)$.
:::

::: exercise exr:pldy-tdi-equation {level=2}
Cho $Ax \le b$ là nguyên đối ngẫu hoàn toàn. Chứng minh rằng hệ vẫn là nguyên đối ngẫu hoàn toàn nếu hàng đầu tiên $a_1 x \le b_1$ của nó được thay bằng phương trình $a_1 x = b_1$. Gợi ý: với một $c$ cho trước, hãy xét $c + N a_1$ với một số nguyên lớn $N$.
:::

::: exercise exr:pldy-not-tdi {level=2}
Chứng tỏ rằng hệ $-x_1 \le 0$, $-x_2 \le 0$, $x_1 + 3x_2 \le 3$ mô tả một tập đa diện nguyên và không phải là nguyên đối ngẫu hoàn toàn. Hãy thêm một hàng sao cho tập đa diện vẫn như cũ và hệ trở thành nguyên đối ngẫu hoàn toàn.
:::

::: exercise exr:pldy-hilbert {level=2}
Cho $d_1, \dots, d_k$ là các vectơ nguyên trong $\mathbb{R}^n$, và cho $H$ là tập các điểm nguyên của $\{\sum_i \lambda_i d_i : 0 \le \lambda_i \le 1\}$.

1. Chứng minh rằng $H$ hữu hạn và mỗi điểm nguyên của $\operatorname{cone}\{d_1, \dots, d_k\}$ là một tổng của các phần tử của $H$ với các hệ số nhân nguyên không âm.
2. Tìm $H$ cho $(1, 0)$ và $(1, 3)$. Cần những phần tử nào của $H$?
:::

::: exercise exr:pldy-ellipsoid-volume {level=2}
Với $0 \le t < 1/2$, gọi $E_t$ là ellipsoid có tâm $t e_1$, bán trục $1 - t$ theo hướng $e_1$ và các bán trục $s = (1 - t)/\sqrt{1 - 2t}$ theo các hướng còn lại của $\mathbb{R}^n$, $n \ge 2$. Chứng tỏ rằng $E_t$ chứa nửa quả cầu $|u| \le 1$, $u_1 \ge 0$. Với $t$ nào thì thể tích của nó nhỏ nhất?
:::

::: exercise exr:pldy-hermite {level=3}
Cho $A$ là một ma trận nguyên có $m$ hàng độc lập và $n$ cột. Chứng minh rằng có một ma trận nguyên $U$ với nghịch đảo nguyên sao cho $AU = (B \mid 0)$, trong đó $B$ là một ma trận tam giác dưới cỡ $m \times m$ với $B_{ii} > 0$ và $0 \le B_{ij} < B_{ii}$ khi $j < i$. Hãy cho một thuật toán. Áp dụng nó cho ma trận có các hàng $(4, 6, 10)$ và $(3, 5, 9)$, và tìm mọi nghiệm nguyên của $4x_1 + 6x_2 + 10x_3 = 2$, $3x_1 + 5x_2 + 9x_3 = 4$.
:::

::: exercise exr:pldy-tdi-system {level=3}
Chứng minh rằng mỗi tập đa diện hữu tỉ $P$ là tập nghiệm của một hệ nguyên đối ngẫu hoàn toàn $Ax \le \beta$ với một ma trận nguyên $A$. Chứng tỏ rằng với một $P$ khác rỗng, $\beta$ của bạn là nguyên khi và chỉ khi $P$ là nguyên. Hãy dùng @exr:pldy-hilbert và @prop:pldy-tdi-cones.
:::

::: exercise exr:pldy-feasibility {level=3}
Một thuật toán cho biết mỗi hệ bất đẳng thức tuyến tính hữu tỉ có nghiệm hay không, và không cho biết gì thêm. Hãy dùng nó để tìm một nghiệm tối ưu của $\max \{cx : Ax \le b\}$ với dữ liệu hữu tỉ, hoặc để trả lời rằng bài toán không có nghiệm chấp nhận được, hoặc nó không bị chặn. Với $m$ hàng và $n$ ẩn, bạn cần bao nhiêu lần gọi?
:::

::: exercise exr:pldy-polar {level=4 source=grotschellovaszschrijver1988}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi với $B(0, r) \subseteq P \subseteq B(0, R)$, trong đó $B(0, r)$ là quả cầu tâm 0 bán kính $r > 0$. Giả sử có một thủ tục mà với mỗi hàng $c$ tìm được một điểm của $P$ có giá trị $cx$ lớn nhất. Ta xây dựng một thủ tục tách xấp xỉ cho $P$, với phép tính chính xác.

1. Gọi $P^\circ$ là tập các hàng $c$ với $cx \le 1$ cho mọi $x \in P$. Chứng tỏ rằng nó lồi và $B(0, 1/R) \subseteq P^\circ \subseteq B(0, 1/r)$.
2. Hãy cho một thủ tục tách của $P^\circ$ chỉ gọi một lần.
3. Cho $0 < |y| \le R$, $0 < \varepsilon < 1$ và $(1 - \varepsilon) y \notin P$. Chứng tỏ rằng $K = \{c \in P^\circ : cy \ge 1\}$ chứa một quả cầu bán kính $\varepsilon/(2R)$.
4. Áp dụng phương pháp ellipsoid cho $K$. Chứng tỏ rằng sau nhiều nhất $2n(n+1) \ln \frac{2R}{r\varepsilon}$ bước, ta có một hàng $c$ với $cx \le 1 \le cy$ cho mọi $x \in P$, hoặc ta biết rằng $(1 - \varepsilon) y \in P$.
:::

::: exercise exr:pldy-c5 {level=2 compute=true}
Cho $P$ là đa diện lồi của các tập độc lập của chu trình có 5 đỉnh. Hãy dùng gói Go để tìm các góc và các mặt tối đa của $P$. Mặt tối đa nào không đến từ một cạnh hay từ $x \ge 0$? Nếu không có nó thì giá trị lớn nhất của $x_1 + \dots + x_5$ là bao nhiêu?
:::

::: exercise exr:pldy-lean-hull-min {level=2 lean=true}
Cho $S$ là một tập hữu hạn khác rỗng các điểm trong một không gian vectơ thực, và cho $f$ là một hàm tuyến tính. Hãy phát biểu và chứng minh trong Lean: có một điểm $s \in S$ với $f(s) \le f(x)$ cho mỗi $x$ trong bao lồi của $S$.
:::

## Cùng trao đổi

- *Dạy lại.* Dùng tam giác của Mục 2.1 để giải thích cho một người bạn vì sao một bài toán quy hoạch tuyến tính có thể trả lời $3/2$ cho một câu hỏi về những đỉnh nguyên vẹn. Sau đó giải thích bất đẳng thức $x_1 + x_2 + x_3 \le 1$ làm thay đổi điều gì.
- Hai người mô tả cùng một đa diện lồi bằng hai hệ khác nhau. Làm sao cả hai có thể cùng đúng? Hai hệ của họ phải có chung những hàng nào?
- Một đa diện lồi có một triệu mặt tối đa, và một chương trình tìm được góc tốt nhất trong một giây. Hãy giải thích cho một người bạn vì sao làm được như vậy.
- Dự án: lấy một bài toán nhỏ của riêng bạn với nhiều nhất 5 quyết định có hay không. Liệt kê các tập chấp nhận được, tính các mặt tối đa của đa diện lồi của chúng bằng gói Go, và giải thích hai trong các mặt tối đa đó bằng lời.
