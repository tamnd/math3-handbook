---
title: "Dấu giữa các nghiệm"
source: content/S17-functions-and-graphs/10-polynomial-graphs/03-pgr-signs.md
source_hash: "6a44ef5f"
translator: agent
reviewed_by: ""
---

Các nghiệm chia trục $x$ thành các khoảng. Trong mục này ta chứng minh rằng một đa thức đã phân tích thành nhân tử giữ nguyên dấu trên mỗi khoảng đó. Khi đó một bảng xét dấu cho ta biết ở đâu đồ thị nằm trên trục và ở đâu nó nằm dưới trục. Ta cũng gặp sự kiện nằm sau tất cả những điều này: một đa thức không thể đổi dấu mà không có nghiệm.

## Nhân tử bậc hai vô nghiệm

Một số đa thức có những nhân tử bậc 2 không có nghiệm thực, như $x^2 + 1$ hay $x^2 - 2x + 5$. Những nhân tử này không bao giờ đổi dấu.

::: proposition prop:pgr-quadratic-positive (Một tam thức bậc hai vô nghiệm)
Cho $b^2 - 4c < 0$. Khi đó $x^2 + bx + c > 0$ với mọi số thực $x$.
:::

::: proof
Hoàn thành bình phương, như trong @prop:cs-general-form:
$$ x^2 + bx + c = \left(x + \frac b2\right)^2 + \frac{4c - b^2}{4}. $$
Bình phương không nhỏ hơn 0, và phân số cuối dương. Vậy tổng dương.
:::

Do đó một tam thức bậc hai $ax^2 + bx + c$ có biệt thức âm thì cùng dấu với $a$ với mọi $x$: nó bằng $a$ nhân với một tam thức bậc hai có dạng như trong mệnh đề.

## Dấu trên mỗi khoảng

::: theorem thm:pgr-sign-between (Dấu giữa hai nghiệm liền nhau)
Cho
$$ p(x) = c\,(x - r_1)^{k_1} (x - r_2)^{k_2} \cdots (x - r_m)^{k_m} \, Q(x) $$
với $c \ne 0$, các nghiệm thực $r_1 < r_2 < \dots < r_m$, và $Q$ là một tích của các tam thức bậc hai $x^2 + bx + d$ với $b^2 - 4d < 0$, hoặc $Q = 1$. Khi đó $p$ có dấu không đổi trên mỗi khoảng
$$ (-\infty, r_1), \; (r_1, r_2), \; \dots, \; (r_{m - 1}, r_m), \; (r_m, \infty). $$
Trên $(r_m, \infty)$ dấu là dấu của $c$. Khi ta đi sang trái qua $r_i$, dấu đổi nếu $k_i$ lẻ và giữ nguyên nếu $k_i$ chẵn.
:::

::: proof
Nhân tử $Q(x)$ dương với mọi $x$, theo @prop:pgr-quadratic-positive. Cố định một trong các khoảng, gọi là $I$. Mỗi nghiệm $r_i$ nằm ngoài $I$, nên mỗi nhân tử $x - r_i$ hoặc dương trên toàn bộ $I$, hoặc âm trên toàn bộ $I$. Một tích các số có dấu cố định thì có dấu cố định. Vậy $p$ có dấu không đổi trên $I$.

Với $x > r_m$ mọi nhân tử $x - r_i$ đều dương, nên $p(x)$ cùng dấu với $c$. Bây giờ xét một nghiệm $r_i$ và hai khoảng kề với nó. Mọi nhân tử trừ $(x - r_i)^{k_i}$ đều có cùng một dấu trên cả hai khoảng, vì nghiệm của nó không nằm giữa hai khoảng này. Nhân tử $(x - r_i)^{k_i}$ dương ở bên phải $r_i$. Ở bên trái nó âm khi $k_i$ lẻ và dương khi $k_i$ chẵn. Điều này chứng minh khẳng định cuối.
:::

Định lí cho một phương pháp nhanh. Bắt đầu ở đầu phải với dấu của hệ số cao nhất. Đi sang trái, và đổi dấu tại mỗi nghiệm có bội lẻ. Ta ghi kết quả thành một bảng xét dấu: trục $x$ với các nghiệm được đánh dấu, và một dấu phía trên mỗi khoảng.

::: example ex:pgr-chart (Một bảng xét dấu)
Lập bảng xét dấu của $p(x) = (x + 2)(x - 1)^2 (x - 3)$, và vẽ phác đồ thị của nó.

Các nghiệm là $-2$, 1 và 3, với các bội 1, 2 và 1. Hệ số cao nhất là 1. Trên $(3, \infty)$ dấu là $+$. Qua 3 (bội lẻ) dấu đổi: $-$ trên $(1, 3)$. Qua 1 (bội chẵn) dấu giữ nguyên: $-$ trên $(-2, 1)$. Qua $-2$ (bội lẻ) dấu đổi: $+$ trên $(-\infty, -2)$.

| $x$ | $x < -2$ | $-2 < x < 1$ | $1 < x < 3$ | $x > 3$ |
|---|---|---|---|---|
| dấu của $p(x)$ | $+$ | $-$ | $-$ | $+$ |

Tung độ giao điểm với trục $y$ là $p(0) = 2 \cdot 1 \cdot (-3) = -6$. @fig:pgr-signs cho thấy đồ thị phía trên bảng xét dấu. Nó cắt trục tại $-2$ và 3, và tiếp xúc với trục từ phía dưới tại 1.
:::

::: figure fig:pgr-signs {fig=s17-pgr-signs width=0.8}
Đồ thị của $y = (x + 2)(x - 1)^2 (x - 3)$ và bảng xét dấu của nó. Đồ thị nằm trên trục $x$ trên các khoảng được đánh dấu $+$ và nằm dưới trục trên các khoảng được đánh dấu $-$. Tại nghiệm kép 1 dấu không đổi.
:::

Thay vì đi từ phải sang trái, ta cũng có thể thử một số trong mỗi khoảng. Với $(x + 2)(x - 1)^2 (x - 3)$, số 2 trong $(1, 3)$ cho $4 \cdot 1 \cdot (-1) = -4$. Theo định lí, một số thử quyết định dấu trên cả khoảng.

::: example ex:pgr-chart-quadratic (Một nhân tử vô nghiệm)
Hãy tìm xem $p(x) = (x^2 + x + 1)(x - 2)(4 - x)$ dương ở những chỗ nào.

Biệt thức của $x^2 + x + 1$ là $1 - 4 = -3 < 0$, nên nhân tử này luôn dương. Viết $4 - x = -(x - 4)$. Khi đó $p(x) = -(x^2 + x + 1)(x - 2)(x - 4)$, với $c = -1$ và các nghiệm đơn 2 và 4. Các dấu từ phải sang: $-$ trên $(4, \infty)$, $+$ trên $(2, 4)$, $-$ trên $(-\infty, 2)$. Vậy $p(x) > 0$ khi và chỉ khi $2 < x < 4$.
:::

## Không có nghiệm thì không đổi dấu

@thm:pgr-sign-between cần một đa thức đã phân tích thành nhân tử. Nếu ta không phân tích được thì sao? Sự kiện sau đúng với mọi đa thức. Nó là một trường hợp của định lí giá trị trung gian của N1 (@thm:intermediate-value), và chứng minh của nó cần những ý tưởng về số thực từ cuốn sách đó.

::: theorem thm:pgr-ivt (Đổi dấu thì có nghiệm)
Cho $p$ là một đa thức và $a < b$. Nếu $p(a)$ và $p(b)$ trái dấu nhau, thì $p$ có một nghiệm nằm giữa $a$ và $b$.
:::

Ta dùng định lí này mà không chứng minh. Với một đa thức phân tích được như trong @thm:pgr-sign-between, nó suy ra từ định lí đó. Nếu không có nghiệm nào giữa $a$ và $b$, thì $a$ và $b$ sẽ nằm trong cùng một khoảng hoặc ở hai đầu của khoảng đó, và hai dấu sẽ giống nhau. S23 chứng minh rằng mọi đa thức thực đều phân tích được theo cách này, thành các nhân tử bậc nhất và các tam thức bậc hai không có nghiệm thực, từ định lí cơ bản của đại số (@thm:fta-fundamental).

::: example ex:pgr-ivt (Khoanh vùng một nghiệm)
Chứng minh rằng $p(x) = x^3 - 2x - 5$ có một nghiệm nằm giữa 2 và 3, và tìm nghiệm đó chính xác đến một chữ số thập phân.

Theo định lí về nghiệm hữu tỉ (@thm:rrt-rational-root), các nghiệm khả dĩ duy nhất là $\pm 1$ và $\pm 5$, và không số nào trong đó là nghiệm. Vậy ta không thể phân tích $p$ thành nhân tử nhờ các nghiệm hữu tỉ. Nhưng $p(2) = 8 - 4 - 5 = -1 < 0$ và $p(3) = 27 - 6 - 5 = 16 > 0$. Theo @thm:pgr-ivt có một nghiệm nằm giữa 2 và 3. Bây giờ chia đôi khoảng: $p(2.1) = 9.261 - 4.2 - 5 = 0.061 > 0$. Vậy nghiệm nằm giữa 2 và 2.1, và $p(2.09) \approx -0.051 < 0$ đặt nó vào giữa 2.09 và 2.1. Chính xác đến một chữ số thập phân, nghiệm là 2.1. @fig:pgr-ivt cho thấy đồ thị.
:::

::: figure fig:pgr-ivt {fig=s17-pgr-ivt width=0.6}
Đồ thị của $y = x^3 - 2x - 5$ nằm dưới trục $x$ tại $x = 2$ và nằm trên trục tại $x = 3$, nên nó cắt trục ở giữa, gần $x = 2.09$.
:::

Chia đôi một khoảng lặp đi lặp lại là phương pháp chia đôi. Mỗi bước chia đôi khoảng chứa nghiệm, nên mười bước làm khoảng nhỏ đi khoảng một nghìn lần.

::: pitfall pit:pgr-no-change (Không đổi dấu không có nghĩa là không có nghiệm)
Nếu $p(a)$ và $p(b)$ cùng dấu, vẫn có thể có nghiệm nằm giữa chúng. Với $p(x) = (x - 1)(x - 2)$ ta có $p(0) = 2$ và $p(3) = 2$, cả hai đều dương, nhưng các nghiệm 1 và 2 nằm giữa 0 và 3. Một nghiệm kép, như 1 đối với $(x - 1)^2$, không bao giờ thể hiện ra thành một lần đổi dấu.
:::

::: check chk:pgr-signs
1. Lập bảng xét dấu của $x(x + 1)^2 (2 - x)$.
2. Tìm tất cả các $x$ mà $(x^2 + 4)(x - 1)(x + 5) < 0$.
3. Chứng minh rằng $x^5 + x - 1$ có một nghiệm nằm giữa 0 và 1. Vì sao nó không có nghiệm thực nào khác? Gợi ý: hãy so sánh với @ex:finv-sum-increasing.
:::
