---
title: "Gradient tại biên"
source: content/N11-elliptic-equations/11-quasilinear-equations/04-eql-boundary-gradient.md
source_hash: "9945f041"
translator: agent
reviewed_by: ""
---

## Hai mặt phẳng tại mỗi điểm

Giả sử $u$ là một màng trên $U$ với sợi dây $g$, và $x_0 \in \partial U$. Giả sử có một mặt phẳng đi qua điểm $(x_0, g(x_0))$ sao cho cả sợi dây nằm trên mặt phẳng này hoặc phía dưới nó. Mặt phẳng cũng là một màng. Vậy theo nguyên lý so sánh, màng $u$ nằm phía dưới mặt phẳng. Nếu một mặt phẳng thứ hai qua điểm này nằm phía dưới sợi dây, thì $u$ bị kẹp giữa hai mặt phẳng (@fig:eql-slope).

::: figure fig:eql-slope {fig=n11-eql-slope width=0.95}
Hai mặt phẳng tại một điểm biên $x_0$ của đĩa đơn vị, với sợi dây $g = x_1^2$. (a) Mặt cắt qua đĩa từ $x_0 = (1, 0)$ dọc theo trục $x_1$, với nghiệm $u$ của $\Delta u = 0$ nằm giữa các đồ thị của $l^-$ và $l^+$. (b) Sợi dây phía trên đường tròn, được trải phẳng, với $x_0$ tại góc $\theta_0 = \frac\pi3$. Cả hai hàm $l^\pm$ tiếp xúc với $g$ tại $\theta_0$.
:::

::: definition def:eql-bounded-slope (Điều kiện độ dốc bị chặn)
Hàm $g \colon \partial U \to \mathbb{R}$ thỏa mãn **điều kiện độ dốc bị chặn** với hằng số $K$ nếu với mỗi $x_0 \in \partial U$ có các hàm afin $l^-$ và $l^+$ với
$$ l^\pm(x_0) = g(x_0) , \qquad l^- \le g \le l^+ \ \text{ trên } \partial U , \qquad |\nabla l^\pm| \le K . $$ {#eq:eql-bounded-slope}
:::

::: proposition prop:eql-boundary-gradient (Ước lượng gradient tại biên)
Giả sử $g$ thỏa mãn điều kiện độ dốc bị chặn với hằng số $K$. Giả sử $u \in C^2(U) \cap C(\bar U)$ với $Qu = 0$ trong $U$ và $u = g$ trên $\partial U$, với một $Q$ nào đó như trong @def:eql-quasilinear. Khi đó
$$ |u(x) - u(x_0)| \le K \, |x - x_0| \qquad \text{với mọi } x \in \bar U , \ x_0 \in \partial U . $$ {#eq:eql-boundary-gradient}
:::

::: proof
Các hàm afin là nghiệm của phương trình. Theo @thm:eql-comparison, $l^- \le u \le l^+$ trong $\bar U$, và cả ba hàm bằng nhau tại $x_0$. Vậy $|u(x) - u(x_0)| \le K |x - x_0|$.
:::

Một bất đẳng thức loại này là một **ước lượng gradient tại biên**. Đây là bước duy nhất trong đó hình dạng của miền có vai trò. Hằng số $K$ là như nhau với mọi phương trình $Q$, vì các mặt phẳng là nghiệm của tất cả các phương trình này.

## Các miền cong ra ngoài

Khi nào một hàm thỏa mãn điều kiện này? Giả sử $x_0$ và hai điểm biên khác nằm trên một đường thẳng, chẳng hạn trên một cạnh của hình vuông. Trên cạnh này $l^- \le g \le l^+$, với đẳng thức tại điểm trong $x_0$. Nếu hai hàm afin trên một đoạn thẳng có thứ tự và bằng nhau tại một điểm trong, thì chúng trùng nhau. Vậy $g$ phải là hàm afin trên cạnh đó. Do đó biên không được chứa đoạn thẳng nào. Biên cũng không được cong vào trong: nếu $x_0$ là một trung bình $\sum t_i x_i$ của các điểm biên khác với $t_i > 0$, thì $g(x_0) = \sum t_i \, g(x_i)$. Điều kiện sau loại trừ cả hai khả năng, và kèm theo một con số.

::: definition def:eql-uniformly-convex (Miền lồi đều)
Một tập lồi, mở và bị chặn $U \subset \mathbb{R}^n$ là một **miền lồi đều** với bán kính $R$ nếu với mỗi $x_0 \in \partial U$ có một hình cầu bán kính $R$ chứa $U$ và có $x_0$ trên biên của nó.
:::

Nếu $x_0 - R \nu$ là tâm của hình cầu này, với một vectơ đơn vị $\nu$, thì $|x - x_0 + R \nu|^2 \le R^2$ với $x \in \bar U$. Điều này có nghĩa là
$$ |x - x_0|^2 \le 2R \, (x_0 - x) \cdot \nu \qquad \text{với mọi } x \in \bar U . $$ {#eq:eql-ball}
Vậy $U$ nằm ở một phía của mặt phẳng qua $x_0$ trực giao với $\nu$, và nó rời xa mặt phẳng này ít nhất là nhanh như một parabol. Một hình cầu bán kính $R$ là lồi đều với chính số $R$ này. Một hình elip với các bán trục $a \ge b$ có bán kính $\frac{a^2}{b}$, tức là bán kính cong lớn nhất của nó: trong mặt phẳng, một đường cong trơn có độ cong ít nhất là $\frac1R$ bao quanh một miền như thế (@exr:eql-curvature).

::: lemma lem:eql-bounded-slope (Hàm trơn trên các miền lồi đều)
Giả sử $U$ lồi đều với bán kính $R$ và $g \in C^2(\bar U)$. Khi đó $g$ thỏa mãn điều kiện độ dốc bị chặn với
$$ K = \sup_U |\nabla g| + R \, \sup_U |D^2 g| . $$ {#eq:eql-slope-constant}
:::

::: proof
Lấy $x_0 \in \partial U$, lấy $\nu$ như trong @eq:eql-ball, và đặt $k = R \sup |D^2 g|$. Đặt
$$ l^\pm(x) = g(x_0) + \nabla g(x_0) \cdot (x - x_0) \pm k \, (x_0 - x) \cdot \nu . $$
Lấy $x \in \bar U$. Đoạn thẳng từ $x_0$ đến $x$ nằm trong $\bar U$. Theo công thức Taylor và @eq:eql-ball
$$ \big| g(x) - g(x_0) - \nabla g(x_0) \cdot (x - x_0) \big| \le \tfrac12 \sup |D^2 g| \, |x - x_0|^2 \le k \, (x_0 - x) \cdot \nu . $$
Đây chính là $l^- \le g \le l^+$. Độ dốc của $l^\pm$ không vượt quá $|\nabla g(x_0)| + k$.
:::

::: example ex:eql-disc-slope (Sợi dây $x_1^2$ trên đĩa)
Gọi $U$ là đĩa đơn vị và đặt $g(x) = x_1^2$. Trong @eq:eql-slope-constant ta có $R = 1$, $\sup |\nabla g| = 2$ và $\sup |D^2 g| = 2$. Vậy $K = 4$. Bây giờ ta tìm các mặt phẳng tốt nhất. Đặt $x_0 = (\cos \theta_0, \sin \theta_0)$ và gọi $x$ là điểm của đường tròn có góc $\theta_0 + s$. Đạo hàm của $l^\pm$ dọc theo đường tròn tại $x_0$ phải bằng đạo hàm của $g$, tức là bằng $-\sin 2\theta_0$. Vậy
$$ l^+(x) = \cos^2 \theta_0 - \sin 2\theta_0 \, \sin s + k \, (1 - \cos s) $$
với một số $k$, và $1 - \cos s = (x_0 - x) \cdot x_0$. Từ $g(x) - g(x_0) = - \cos 2\theta_0 \sin^2 s - \sin 2\theta_0 \sin s \cos s$ ta thấy $l^+ \ge g$ trên đường tròn khi và chỉ khi $k \ge - \cos 2\theta_0 - \cos (2 \theta_0 + s)$ với mọi $s \ne 0$. Số nhỏ nhất như thế là $k = 1 - \cos 2\theta_0$. Khi đó
$$ |\nabla l^+|^2 = \sin^2 2\theta_0 + (1 - \cos 2\theta_0)^2 = 4 \sin^2 \theta_0 , $$
và tương tự, hàm $l^-$ tốt nhất có độ dốc $2 |\cos \theta_0|$. Vậy điều kiện đúng với $K = 2$, và không số nào nhỏ hơn là đủ. Bổ đề không chặt, nhưng hằng số của nó không cần tính toán gì.
:::

::: pitfall
Ước lượng gradient tại biên chặn $u(x) - u(x_0)$ với các điểm *biên* $x_0$. Nó không nói rằng $|\nabla u| \le K$ ở bên trong. Với các hàm điều hòa, điều này suy ra từ nguyên lý cực đại, vì mỗi $\partial_k u$ là điều hòa. Ở đây $\partial_k u$ cũng là nghiệm của một phương trình tuyến tính, nhưng tính eliptic của phương trình này phụ thuộc vào chính cận mà ta muốn tìm. Mục tiếp theo tìm một cách không cần đến phương trình này.
:::

::: check chk:eql-boundary-gradient
1. Giả sử $g$ là một hàm afin. Điều kiện độ dốc bị chặn cần $K$ nào, trên một miền bất kỳ?
2. Hình vuông có phải là một miền lồi đều không? Còn nửa đĩa thì sao?
3. Giả sử $U$ lồi đều với bán kính $R$. Hãy chứng tỏ rằng $U$ nằm trong một hình cầu bán kính $R$, và $U$ lồi đều với mỗi bán kính lớn hơn.
4. Hàm $g = |x_1|$ trên đường tròn đơn vị có thỏa mãn điều kiện độ dốc bị chặn không?
:::
