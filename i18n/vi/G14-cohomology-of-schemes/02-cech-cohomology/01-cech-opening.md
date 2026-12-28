---
title: "Hai tập mở là đủ"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/01-cech-opening.md
source_hash: "cfb10c3d"
translator: agent
reviewed_by: ""
---

## Đường thẳng

Cho $k$ là một trường và $X = \mathbb{P}^1_k$ với các tọa độ $x$ và $y$. Đặt $t = y/x$. Đường thẳng này là hợp của $U_0 = \{x \neq 0\} = \operatorname{Spec} k[t]$ và $U_1 = \{y \neq 0\} = \operatorname{Spec} k[t^{-1}]$, và phần giao là $\operatorname{Spec} k[t, t^{-1}]$. Theo @thm:drvf-mayer-vietoris, dãy
$$ \Gamma(U_0, \mathcal{F}) \oplus \Gamma(U_1, \mathcal{F}) \xrightarrow{\ (g_0, g_1) \mapsto g_0 - g_1\ } \Gamma(U_0 \cap U_1, \mathcal{F}) \xrightarrow{\ \delta\ } H^1(X, \mathcal{F}) \to H^1(U_0, \mathcal{F}) \oplus H^1(U_1, \mathcal{F}) $$ {#eq:cech-two-sets}
là khớp với mỗi bó $\mathcal{F}$. Với $\mathcal{F} = \mathcal{O}_X$, ánh xạ thứ nhất là toàn ánh, vì các lũy thừa $t^e$ với $e \geq 0$ và với $e \leq 0$ gộp lại là mọi lũy thừa.

Bây giờ lấy $\mathcal{F} = \mathcal{O}(m)$ với một số nguyên $m$. Một lát cắt trên $U_0$ là $x^m g(t)$ với $g \in k[t]$, và một lát cắt trên $U_1$ là $y^m h(t^{-1})$. Vì $y^m = x^m t^m$, mọi lát cắt đều là $x^m$ nhân với một tổ hợp của các lũy thừa $t^e$. Trên $U_0$ ta có $e \geq 0$, trên $U_1$ ta có $e \leq m$, và trên phần giao thì $e$ là một số nguyên bất kỳ (@fig:cech-line).

::: figure fig:cech-line {fig=g14-cech-line width=0.95}
Các lũy thừa $t^e$ xuất hiện trong các lát cắt của $\mathcal{O}(m)$ trên $U_0$ và trên $U_1$. Với $m = 2$, có ba lũy thừa thuộc cả hai tập, và chúng cho ta $\Gamma(X, \mathcal{O}(2))$. Với $m = -1$, mỗi lũy thừa thuộc đúng một tập. Với $m = -4$, các lũy thừa $t^{-3}$, $t^{-2}$ và $t^{-1}$ không thuộc tập nào.
:::

Các lũy thừa thuộc cả hai tập là các $t^e$ với $0 \leq e \leq m$. Chúng cho ta các lát cắt toàn cục, và có $m + 1$ lũy thừa như vậy khi $m \geq -1$. Các lũy thừa không thuộc tập nào có $m < e < 0$. Có $-m - 1$ lũy thừa như vậy khi $m \leq -1$. Với $m = -4$, đó là $x^{-4}t^e$ với $e = -1, -2, -3$, tức là các đơn thức
$$ \frac{1}{x^3y} , \qquad \frac{1}{x^2y^2} , \qquad \frac{1}{xy^3} . $$

Theo @eq:cech-two-sets, các đơn thức còn thiếu sinh ra một không gian con của $H^1(X, \mathcal{O}(m))$. Đó là toàn bộ nhóm nếu bản thân hai mảnh không có $H^1$.

## Mặt phẳng bỏ đi gốc tọa độ

Gọi $U = \mathbb{A}^2_k \setminus \{o\}$ là mặt phẳng bỏ đi gốc tọa độ (@prop:aff-punctured). Đây là hợp của $D(x) = \operatorname{Spec} k[x, y, x^{-1}]$ và $D(y) = \operatorname{Spec} k[x, y, y^{-1}]$, và phần giao là $D(xy) = \operatorname{Spec} k[x, y, x^{-1}, y^{-1}]$. Các hàm trên mỗi tập là các tổ hợp của một số đơn thức:

| Tập mở | Các đơn thức $x^ay^b$ |
| --- | --- |
| $D(x)$ | $b \geq 0$ |
| $D(y)$ | $a \geq 0$ |
| $D(xy)$ | mọi $(a, b) \in \mathbb{Z}^2$ |

Vậy đối hạt nhân của $\Gamma(D(x), \mathcal{O}) \oplus \Gamma(D(y), \mathcal{O}) \to \Gamma(D(xy), \mathcal{O})$ có cơ sở
$$ x^{-a}y^{-b} \qquad (a \geq 1, \ b \geq 1) . $$ {#eq:cech-missing}
Đây là góc phần tư còn thiếu của @fig:cech-punctured. Một đơn thức $x^{-a}y^{-b}$ có bậc $-(a + b)$. Ở bậc $-d$ có $d - 1$ đơn thức, với $a = 1, \dots, d - 1$:

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- |
| số đơn thức còn thiếu | 1 | 2 | 3 | 4 | 5 | 6 |

Mọi bậc gộp lại cho ta một không gian có số chiều vô hạn. Theo @eq:cech-two-sets, đó là một không gian con của $H^1(U, \mathcal{O}_U)$, và là toàn bộ nhóm nếu $D(x)$ và $D(y)$ không có $H^1$.

## Hai câu hỏi

Cả hai ví dụ đều kết thúc với cùng một điều kiện. Có phải $H^1(\operatorname{Spec} A, \widetilde{M}) = 0$ với mọi vành $A$ và mọi $A$-môđun $M$ hay không? Theo @cor:qcoh-sections-exact, hàm tử $\Gamma$ là khớp trên các bó tựa mạch lạc của một lược đồ afin. Đây là một dấu hiệu tốt nhưng chưa phải là một chứng minh, vì $H^1$ được định nghĩa bằng các bó không tựa mạch lạc. Mục 2.3 trình bày chứng minh, cho mọi bậc $i > 0$.

Câu hỏi thứ hai là phải làm gì khi có ba mảnh trở lên. Không gian $\mathbb{A}^3_k \setminus \{0\}$ cần ba tập $D(x)$, $D(y)$ và $D(z)$. Khi đó ta phải so sánh các lát cắt trên các mảnh, trên các phần giao của hai mảnh và trên phần giao của cả ba mảnh. [[cech-complex-cover|Phức Čech]] của mục tiếp theo đặt chúng vào một dãy.

::: check chk:cech-opening

1. Với những $m$ nào thì không thiếu lũy thừa $t^e$ nào? Với những $m$ nào thì không có lũy thừa nào thuộc cả hai tập?
2. Những hàm nào trên phần giao $D(xy)$ đồng thời thuộc $D(x)$ và $D(y)$? So sánh với @prop:aff-punctured.
3. Viết $\dfrac{(x + y)^2}{x^2y}$ thành hiệu của một hàm trên $D(x)$ và một hàm trên $D(y)$.
:::
