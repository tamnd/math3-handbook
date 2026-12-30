---
title: "Tập đa diện nguyên"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/06-pldy-integral.md
source_hash: "ac397f6f"
translator: agent
reviewed_by: ""
---

Hãy xét tập đa diện có các hàng $x_1 + x_2 \le 1$, $x_1 - x_2 \le 1$ và $-x_1 \le 0$. Đó là một tam giác. Mỗi cặp hàng cho một góc: $(1, 0)$, $(0, 1)$ và $(0, -1)$. Cả ba là điểm nguyên, nên mỗi bài toán quy hoạch tuyến tính trên tam giác này có một nghiệm tối ưu nguyên. Bây giờ đổi một hàng thành $2x_1 + x_2 \le 1$. Các góc là $(2/3, -1/3)$, $(0, 1)$ và $(0, -1)$, và tính chất này mất đi.

## Định nghĩa

::: definition def:pldy-integral-polyhedron (Tập đa diện nguyên)
Một tập đa diện $P \subseteq \mathbb{R}^n$ là một **tập đa diện nguyên** nếu mỗi mặt cực tiểu của $P$ chứa một điểm của $\mathbb{Z}^n$.
:::

::: lean def:pldy-integral-polyhedron
:::

Với một đa diện lồi, điều này nói rằng mỗi góc là một điểm nguyên. Tập đa diện rỗng không có mặt cực tiểu nào, nên nó là nguyên. Một tập đa diện không có góc cũng có thể là nguyên: dải $0 \le x_1 \le 1$ trong mặt phẳng có các mặt cực tiểu $x_1 = 0$ và $x_1 = 1$, và cả hai đều chứa điểm nguyên. Đường thẳng $2x_1 = 1$ trong mặt phẳng không phải là nguyên.

*Bao nguyên* của một tập đa diện $P$ là $P_I = \operatorname{conv}(P \cap \mathbb{Z}^n)$. Một đa diện lồi là nguyên khi và chỉ khi $P = P_I$. Thật vậy, nếu các góc của nó là điểm nguyên, thì $P$ là bao lồi của một số điểm của $P \cap \mathbb{Z}^n$. Ngược lại, cho $P = P_I$. Khi đó $P$ là bao lồi của một tập hữu hạn các điểm nguyên, và mỗi góc của một bao lồi là một trong các điểm đó.

Đa diện lồi trong @fig:pldy-integer-hull có bốn hàng và không phải là nguyên. Bao nguyên của nó có sáu mặt tối đa. Các mặt tối đa mới là $-x_1 + x_2 \le 1$, $x_2 \le 2$, $x_1 + x_2 \le 4$ và $x_1 \le 3$, còn hai hàng nghiêng cũ không hàng nào là mặt tối đa. Chương 7 cho thấy cách tìm những hàng như thế bằng một phương pháp tổng quát.

::: figure fig:pldy-integer-hull {fig=c7-pldy-integer-hull width=0.8}
Đa diện lồi $x \ge 0$, $-x_1 + 2x_2 \le 3$, $2x_1 + x_2 \le 7$ (màu nhạt, viền nét đứt) và bao nguyên của nó (màu đậm, viền nét liền). Đa diện lồi có các góc $(0, 0)$, $(0, 3/2)$, $(11/5, 13/5)$, $(7/2, 0)$. Nó chứa mười điểm nguyên, và bao lồi của chúng có sáu góc được đánh dấu bằng chấm đặc. Bốn điểm còn lại là chấm rỗng.
:::

Vì sao ta muốn có một tập đa diện nguyên? Theo @cor:pldy-optimal-face, một giá trị lớn nhất hữu hạn của $cx$ đạt được trên cả một mặt cực tiểu, và trong mặt này có một điểm nguyên. Vậy một bài toán quy hoạch tuyến tính trên một tập đa diện nguyên giải được bài toán với các số nguyên.

## Nghiệm nguyên của các phương trình

Một mặt cực tiểu là tập nghiệm của một hệ phương trình. Vì vậy ta cần biết khi nào các phương trình tuyến tính có một nghiệm nguyên. Phương trình $4x_1 + 6x_2 = 9$ không có nghiệm nguyên. Nhân nó với $1/2$: vế trái $2x_1 + 3x_2$ là một số nguyên khi $x$ nguyên, còn vế phải là $9/2$. Bổ đề sau nói rằng luôn có một chứng minh như thế.

::: lemma lem:pldy-integer-farkas (Nghiệm nguyên của các phương trình hữu tỉ) {lean="none: không có trong Mathlib"}
Cho $A$ là một ma trận hữu tỉ và $b$ là một cột hữu tỉ. Hệ $Ax = b$ có một nghiệm nguyên $x$ khi và chỉ khi $yb$ là một số nguyên với mỗi hàng hữu tỉ $y$ mà $yA$ là một vectơ nguyên.
:::

::: proof
Nếu $x$ là một nghiệm nguyên và $yA$ là một vectơ nguyên, thì $yb = (yA)x$ là một số nguyên.

Với chiều ngược lại, giả sử có điều kiện về $y$. Ta dùng quy nạp theo số $m$ các phương trình, cho mọi số ẩn $n \ge 0$. Với $m = 0$, mỗi điểm nguyên là một nghiệm. Cho $m \ge 1$, và viết phương trình đầu tiên là $a_1 x = b_1$. Ta có thể nhân một phương trình với một số hữu tỉ dương: việc này không làm thay đổi các nghiệm, cũng không làm thay đổi điều kiện, vì thành phần tương ứng của $y$ được chia cho cùng số đó. Vậy cho $a_1$ là một vectơ nguyên.

*Đổi ẩn.* Hãy làm các bước sau với hai cột của $A$: đổi chỗ chúng, đổi dấu một cột, hoặc lấy một cột trừ đi một bội nguyên của cột kia. Một bước như thế thay $A$ bằng $AU$, trong đó $U$ và $U^{-1}$ là các ma trận nguyên. Vectơ $x' = U^{-1}x$ là một vectơ nguyên khi và chỉ khi $x$ là vectơ nguyên, và $AUx' = Ax$. Ngoài ra $yAU$ là một vectơ nguyên khi và chỉ khi $yA$ là vectơ nguyên. Vậy một bước không làm thay đổi điều kiện, cũng không làm thay đổi việc có hay không có nghiệm nguyên. Chừng nào hàng đầu tiên còn hai phần tử khác 0, hãy lấy cột có giá trị tuyệt đối lớn hơn trừ đi một bội của cột kia, như trong thuật toán Euclid. Tổng các giá trị tuyệt đối trong hàng đầu tiên nhỏ dần. Vậy việc này dừng lại, và hàng đầu tiên trở thành $(d, 0, \dots, 0)$ với một số nguyên $d \ge 0$. Với $n = 0$, hàng này rỗng, và ta làm tiếp như khi $d = 0$.

*Trường hợp $d = 0$.* Phương trình đầu tiên là $0 = b_1$. Với mỗi số hữu tỉ $t$, vectơ $y = (t, 0, \dots, 0)$ có $yA = 0$, nên $t b_1$ là một số nguyên. Do đó $b_1 = 0$, và phương trình này luôn đúng. Hệ gồm $m - 1$ phương trình còn lại thỏa mãn điều kiện của bổ đề, và nó có một nghiệm nguyên theo quy nạp.

*Trường hợp $d > 0$.* Vectơ $y = (1/d, 0, \dots, 0)$ có $yA = (1, 0, \dots, 0)$. Vậy $q = b_1 / d$ là một số nguyên, và phương trình đầu tiên nói rằng $x_1 = q$. Viết các phương trình còn lại là $a' x_1 + A'' x'' = b''$, trong đó $a'$ là một cột và $x''$ là các ẩn còn lại. Ta còn phải giải $A'' x'' = b'' - q a'$. Để dùng quy nạp, cho $y''$ hữu tỉ sao cho $y'' A''$ là một vectơ nguyên. Đặt $t = -y'' a' / d$ và $y = (t, y'')$. Khi đó $yA = (td + y'' a', \ y'' A'') = (0, y'' A'')$ là một vectơ nguyên. Theo điều kiện, số $yb = t b_1 + y'' b'' = y''(b'' - q a')$ là một số nguyên. Vậy hệ nhỏ hơn thỏa mãn điều kiện, và nó có một nghiệm nguyên $x''$ theo quy nạp. Cùng với $x_1 = q$, nó cho một nghiệm của hệ.
:::

Chứng minh này bao gồm cả trường hợp $Ax = b$ không có nghiệm nào. Khi đó, sau một số bước sẽ có một phương trình $0 = b_1$ với $b_1 \ne 0$, và điều kiện sai với $y = 1/(2b_1)$ ở phương trình này. Chứng minh này cũng là một thuật toán. @exr:pldy-hermite biến nó thành một dạng chuẩn cho các ma trận.

## Định lý Edmonds và Giles

::: theorem thm:pldy-edmonds-giles (Edmonds và Giles) {lean="none: không có trong Mathlib"}
Cho $P = \{x \in \mathbb{R}^n : Ax \le b\}$ với $A$ và $b$ hữu tỉ. Khi đó $P$ là một tập đa diện nguyên khi và chỉ khi với mỗi hàng nguyên $c$ mà $\max \{cx : x \in P\}$ hữu hạn, giá trị lớn nhất này là một số nguyên.
:::

::: proof
Nếu $P$ rỗng, thì nó là nguyên, và không giá trị lớn nhất nào hữu hạn. Vậy cho $P$ khác rỗng.

Cho $P$ là nguyên, và cho $\max \{cx : x \in P\}$ hữu hạn, với một hàng nguyên $c$. Theo @cor:pldy-optimal-face, giá trị lớn nhất đạt được tại mỗi điểm của một mặt cực tiểu nào đó. Mặt này chứa một điểm nguyên $x$, và $cx$ là một số nguyên.

Bây giờ giả sử $P$ không phải là nguyên. Ta tìm một hàng nguyên $c$ có giá trị lớn nhất hữu hạn mà không phải là số nguyên. Nhân các hàng với các số nguyên dương để $A$ và $b$ là nguyên. Cho $F$ là một mặt cực tiểu không có điểm nguyên. Theo @thm:pldy-faces, $F = \{x \in \mathbb{R}^n : A_I x = b_I\}$ với một tập hàng $I$. Theo @lem:pldy-integer-farkas, có một hàng hữu tỉ $y$, với một phần tử cho mỗi hàng trong $I$, sao cho $yA_I$ là một vectơ nguyên và $yb_I$ không phải là số nguyên. Cộng một số nguyên lớn $k$ vào mỗi phần tử của $y$. Việc này làm $yA_I$ thay đổi một vectơ nguyên và $yb_I$ thay đổi một số nguyên, vì $A_I$ và $b_I$ là nguyên. Vậy ta có thể giả sử $y \ge 0$.

Đặt $c = yA_I$. Với $x \in P$ ta có $cx = yA_I x \le yb_I$, và dấu bằng xảy ra với mỗi $x \in F$. Vậy $\max \{cx : x \in P\} = yb_I$, và số này không phải là số nguyên.
:::

Vậy để chứng minh rằng mọi góc đều là điểm nguyên, ta không cần biết các góc. Chỉ cần biết *giá trị* tối ưu cho mỗi hàng nguyên $c$, và thường thì một lập luận đối ngẫu hoặc một thuật toán cho ta giá trị đó.

::: example ex:pldy-star (Nhiều nhất một phần tử)
Cho $E$ là một tập hữu hạn khác rỗng và $P = \{x \in \mathbb{R}^E : x \ge 0, \ x(E) \le 1\}$. Với một hàng nguyên $c$, đặt $\gamma = \max(0, \max_e c_e)$. Với $x \in P$ ta có $cx \le \gamma\, x(E) \le \gamma$. Giá trị $\gamma$ đạt được tại 0 hoặc tại một vectơ đơn vị. Vậy mỗi giá trị lớn nhất là một số nguyên, và $P$ là nguyên. Với ba phần tử, đây là đa diện lồi đã sửa của Mục 2.1, lần này không cần danh sách các góc.
:::

::: example ex:pldy-plane-values (Phép thử trên một đa diện lồi không nguyên)
Với đa diện lồi của @fig:pldy-integer-hull và $c = (1, 0)$, giá trị lớn nhất là $7/2$, tại góc $(7/2, 0)$. Chỉ một giá trị này đã chứng minh rằng đa diện lồi không phải là nguyên. Với $c = (-1, 2)$, giá trị lớn nhất là số nguyên 3. Định lý nói về tất cả các hàng nguyên cùng lúc.
:::

::: pitfall pit:pldy-irrational (Dữ liệu phải hữu tỉ)
Chứng minh nhân các hàng để chúng thành nguyên. Với các hàng thực thì định lý sai. Cho $P \subset \mathbb{R}^2$ là đường thẳng $x_2 = \sqrt{2}\, x_1 + 1/2$, một tập đa diện có hai hàng. Nó là mặt cực tiểu của chính nó. Nó không có điểm nguyên: với $x_1 = 0$ ta được $x_2 = 1/2$, và với một số nguyên $x_1 \ne 0$ thì số $x_2$ là vô tỉ. Vậy $P$ không phải là nguyên. Nhưng trên một đường thẳng, một hàm $cx$ chỉ bị chặn trên nếu nó là hằng ở đó, nên $c$ là một bội của $(-\sqrt{2}, 1)$. Hàng nguyên duy nhất thuộc loại này là $c = 0$, và giá trị lớn nhất của nó là số nguyên 0.
:::

::: check chk:pldy-integral
1. Với những số $b$ nào thì tập đa diện $\{x \in \mathbb{R}^2 : 4x_1 + 6x_2 = b\}$ là nguyên?
2. Cho tam giác có các góc $(0, 0)$, $(2, 0)$ và $(0, 1/2)$. Hãy tìm một hàng nguyên $c$ có giá trị lớn nhất không phải là số nguyên.
3. Nửa mặt phẳng $\{x \in \mathbb{R}^2 : 2x_1 + 2x_2 \le 3\}$ có phải là nguyên không? Bao nguyên của nó là gì?
:::
