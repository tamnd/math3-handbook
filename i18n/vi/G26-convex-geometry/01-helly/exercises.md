---
title: "Bài tập"
source: content/G26-convex-geometry/01-helly/exercises.md
source_hash: "ea7cf0c9"
translator: agent
reviewed_by: ""
---

::: exercise exr:cvxh-five-hulls {level=1}
Tìm bao lồi của mỗi tập sau trong mặt phẳng: các điểm $(0, 0)$ và $(2, 1)$; đường tròn đơn vị; các điểm $(0, 0)$, $(1, 0)$ và $(2, 0)$; parabol $y = x^2$; hợp của hai trục tọa độ.
:::

::: exercise exr:cvxh-relint {level=1}
Tìm phần trong tương đối và phần trong của một đoạn thẳng trong $\mathbb{R}^2$, của một hình tròn đóng nằm trong một mặt phẳng của $\mathbb{R}^3$, và của một điểm của $\mathbb{R}^n$.
:::

::: exercise exr:cvxh-radon-four {level=1}
Tìm một hệ thức afin của $(0, 0)$, $(4, 0)$, $(0, 4)$ và $(1, 1)$. Từ hệ thức đó, tìm một phân hoạch Radon và điểm của nó. So sánh với kết quả của chương trình.
:::

::: exercise exr:cvxh-closed-plus-compact {level=1}
Cho $A \subseteq \mathbb{R}^n$ là tập đóng và lồi, và cho $B$ là tập compact và lồi. Chứng minh rằng $A + B = \{a + b : a \in A, b \in B\}$ là tập đóng và lồi. Chứng tỏ rằng tổng của $\{xy \ge 1, x > 0\}$ và trục $x$ không phải là tập đóng.
:::

::: exercise exr:cvxh-intervals {level=1}
Cho $m \ge 2$ khoảng bất kỳ trong $\mathbb{R}$: mở, đóng hoặc nửa mở, bị chặn hoặc không bị chặn. Hai khoảng bất kỳ trong số đó có điểm chung. Chứng minh rằng tất cả các khoảng có một điểm chung. Dùng các khoảng $(0, 1/k]$ để chứng tỏ rằng số khoảng phải hữu hạn.
:::

::: exercise exr:cvxh-ten-points {level=2 compute=true}
Chạy chương trình trên mười điểm $x_1 = (0, 0)$, $x_2 = (9, 1)$, $x_3 = (10, 6)$, $x_4 = (6, 10)$, $x_5 = (1, 8)$, $x_6 = (3, 3)$, $x_7 = (7, 4)$, $x_8 = (4, 7)$, $x_9 = (2, 5)$, $x_{10} = (8, 8)$. Chứng minh bằng tay rằng điểm mà chương trình tìm được có độ sâu ít nhất là $4$.
:::

::: exercise exr:cvxh-translates {level=2}
Cho $K \subseteq \mathbb{R}^n$, và cho $C_1, \dots, C_m$ là các tập lồi với $m \ge n + 1$. Với mỗi $n + 1$ tập trong số các tập $C_i$, có một tịnh tiến $v + K$ nằm trong cả $n + 1$ tập đó. Chứng minh rằng có một tịnh tiến của $K$ nằm trong tất cả các tập $C_i$.
:::

::: exercise exr:cvxh-no-interior {level=2}
Chứng minh rằng một tập lồi trong $\mathbb{R}^2$ không có điểm trong thì nằm trên một đường thẳng.
:::

::: exercise exr:cvxh-prescribed {level=2}
Cho $x \in \operatorname{conv} A$ với $A \subseteq \mathbb{R}^n$, và cho $a \in A$. Chứng minh rằng $x$ là một tổ hợp lồi của $a$ và nhiều nhất $n$ điểm khác của $A$.
:::

::: exercise exr:cvxh-lean-radon {level=2 lean=true}
Cho $a \le b \le c$ là các số thực. Kiểm tra hệ thức afin $(c - b)a - (c - a)b + (b - a)c = 0$, và đọc ra một phân hoạch Radon từ hệ thức đó. Chứng minh cả hai sự kiện trong Lean, với bao lồi `convexHull` của Mathlib.
:::

::: exercise exr:cvxh-unique-coordinates {level=2}
Cho $v_0, \dots, v_n$ độc lập afin. Chứng minh rằng mỗi điểm của đơn hình của chúng là một tổ hợp lồi của chúng theo đúng một cách.
:::

::: exercise exr:cvxh-exposed {level=2}
Một điểm $x$ của một tập lồi $C$ là *điểm lộ* nếu có một siêu phẳng tựa $H$ với $C \cap H = \{x\}$. Chứng minh rằng điểm lộ là điểm cực biên, và mỗi điểm cực biên của bao lồi của một tập hữu hạn là điểm lộ. Tìm một điểm cực biên của bao lồi của hai hình tròn bán kính $1$ có tâm $(\pm 1, 0)$ mà không phải là điểm lộ.
:::

::: exercise exr:cvxh-hexagon {level=3}
Cho $A \subseteq \mathbb{R}^2$ có đường kính $1$. Chứng minh rằng $A$ nằm trong một lục giác đều có các cạnh đối cách nhau một khoảng $1$. So sánh bán kính đường tròn ngoại tiếp của lục giác này với @thm:cvxh-jung.
:::

::: exercise exr:cvxh-arcs {level=3}
Xét hữu hạn cung đóng trên đường tròn đơn vị. Chứng minh rằng nếu mỗi cung ngắn hơn $2\pi/3$ và hai cung bất kỳ có điểm chung, thì tất cả các cung có một điểm chung. Chứng tỏ rằng kết luận có thể sai với ba cung có độ dài $2\pi/3$. Với mỗi $m \ge 3$, tìm $m$ cung sao cho mỗi $m - 1$ cung có điểm chung nhưng cả $m$ cung thì không.
:::

::: exercise exr:cvxh-tverberg-sharp {level=3}
Chứng tỏ rằng số $N$ trong @thm:cvxh-tverberg là tốt nhất: tìm $(r - 1)(n + 1)$ điểm của $\mathbb{R}^n$, có thể lặp lại, không có phân hoạch Tverberg nào thành $r$ phần.
:::

::: exercise exr:cvxh-kirchberger-sharp {level=3}
Tìm $n + 2$ điểm trong $\mathbb{R}^n$, chia thành hai tập $P$ và $Q$, sao cho không tách ngặt được $P$ và $Q$, nhưng với mỗi $n + 1$ điểm trong số đó thì tách ngặt được. Như vậy số $n + 2$ trong @thm:cvxh-kirchberger là tốt nhất.
:::

::: exercise exr:cvxh-steinitz {level=3}
Cho $0 \in \operatorname{int}\operatorname{conv} A$ với một tập $A \subseteq \mathbb{R}^n$. Chứng minh rằng $0 \in \operatorname{int}\operatorname{conv} B$ với một tập $B \subseteq A$ có nhiều nhất $2n$ điểm. Dùng $\pm e_1, \dots, \pm e_n$ để chứng tỏ rằng $2n$ là số tốt nhất.
:::

::: exercise exr:cvxh-fractional-helly {level=4}
Cho $C_1, \dots, C_N$ là các tập lồi compact trong $\mathbb{R}^n$ với $N \ge n + 1$, và cho $0 < \alpha \le 1$. Giả sử có ít nhất $\alpha\binom{N}{n + 1}$ họ gồm $n + 1$ tập có điểm chung. Chứng minh rằng có một điểm nằm trong ít nhất $\alpha N/(n + 1)$ tập. Dùng điểm nhỏ nhất theo thứ tự từ điển của một giao.
:::

## Cùng trao đổi

1. Định lý Helly kiểm tra mỗi lần $n + 1$ tập. Những sự kiện nào trong chứng minh thay đổi nếu các tập không lồi?
2. Định lý Carathéodory đếm số điểm, và định lý Steinitz đếm số điểm cho điểm trong. Tại sao số thứ hai là $2n$ chứ không phải $n + 1$?
3. Chương này có hai chứng minh cho điểm trung tâm. Chứng minh nào cho bạn biết nhiều hơn về điểm đó?

Dự án: viết một chương trình tìm một phân hoạch Tverberg của $(r - 1)(n + 1) + 1$ điểm theo chứng minh của @thm:cvxh-tverberg. Dựng các điểm tensor, chạy một phép tìm kiếm tô màu để tìm một tập cầu vồng có bao lồi chứa $0$, rồi đọc ra các phần. So sánh tốc độ của chương trình này với phép tìm kiếm của chương.
