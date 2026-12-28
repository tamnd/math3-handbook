---
title: "Lời giải"
source: content/P5-information-theory/07-channel-capacity/solutions.md
source_hash: "10eee9e4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpty-opening
1. Ta có $H(Y \mid X) = \log 3$ với mỗi phân phối của các phím, và $H(Y) \le \log 26$ với đẳng thức cho phân phối đều. Vậy giá trị lớn nhất là $\log 26 - \log 3 = \log \frac{26}3 = 3.115$.
2. Hai phím an toàn cần cách nhau ít nhất 3 trên vòng tròn. Vậy $k$ phím an toàn cần $3k \le 26$, và cứ ba phím lấy một phím thì được $k = 8$. Khi đó $\log 8 = 3$, nhỏ hơn 3.115.
:::

::: answer chk:cpty-channels
1. Các hàng sau kênh Z là $(1, 0)$ và $(\frac12, \frac12)$. Kênh thứ hai biến chúng thành $(0.9, 0.1)$ và $(0.5, 0.5)$.
2. Các đầu ra 0, ? và 1 có các xác suất $\frac{1 - \alpha}4$, $\alpha$ và $\frac{3(1 - \alpha)}4$.
3. Đầu ra là $(Z, Z)$, nên $(0, 1)$ có xác suất 0. Với kênh nhị phân đối xứng có nhiễu $\frac12$ thì $W^2((0, 1) \mid (0, 0)) = \frac14$.
:::

::: answer chk:cpty-capacity
1. Không có hai hàng nào cùng dương trong một cột, nên $C = \log 3$ theo @ex:cpty-noiseless.
2. Theo phần 2 của @thm:cpty-exists, $C \le \log 2 = 1$. Nếu $C = 1$ thì một phân phối tốt nhất có $H(Y) = 1$ và $H(Y \mid X) = 0$. Vậy mỗi chữ cái được dùng có một đầu ra chắc chắn, và cả hai đầu ra đều xuất hiện. Điều kiện là một hàng bằng $(1, 0)$ và một hàng khác bằng $(0, 1)$.
3. Mỗi phân phối là giới hạn của các phân phối có các thành phần hữu tỉ. Thông tin là hàm liên tục, nên các số $I(p, W)$ với các phân phối hữu tỉ đến gần $C$ tùy ý. Không số nào trong đó lớn hơn $C$, nên cận trên đúng của chúng là $C$.
:::

::: answer chk:cpty-kkt
1. Phân phối đầu ra là $q = (\frac12, \frac12)$. Các độ phân kỳ là 1, 1 và 0. Hai số đầu bằng nhau và số thứ ba không lớn hơn, nên phân phối này là tốt nhất và $C = 1$.
2. Ta có $D(W_0 \,\Vert\, r) = \log \frac43 = 0.415$ và $D(W_1 \,\Vert\, r) = \frac12 \log \frac23 + \frac12 \log 2 = 0.208$. Vậy $C \le 0.415$. Phân phối đều có phân phối đầu ra $r$, và $I(p, W)$ là trung bình 0.311. Khoảng cách giữa hai cận là 0.104.
3. “Không phải lúc nào cũng vậy”. Một phân phối tốt nhất thứ hai cũng phải có phân phối đầu ra $q^*$. Lấy các hàng $(a, b, c)$ và $(b, a, c)$ và một hàng thứ ba có phần tử cuối $c' \ne c$. Khi đó $q^*$ có phần tử cuối là $c$. Phần tử cuối của $pW$ là $c + p(3) (c' - c)$, nên $p(3) = 0$ với mỗi phân phối tốt nhất, kể cả khi hàng thứ ba có độ phân kỳ $C$ so với $q^*$.
:::

::: answer chk:cpty-examples
1. “Có”, với các lớp $\{1, 3\}$ và $\{2\}$. Phân phối đều cho $q = (\frac38, \frac14, \frac38)$, và $C = \frac12 \log \frac43 + \frac14 \log \frac23 = 0.0613$.
2. “Không phải lúc nào cũng vậy”. Lấy các hàng $(0.5, 0.3, 0.2)$, $(0.5, 0.2, 0.3)$ và $(0.3, 0.5, 0.2)$. Không có hai cột nào là hoán vị của nhau, nên mỗi lớp có một cột. Nhưng khi đó các phần tử của mỗi cột phải bằng nhau.
3. Với $x = 0$ thì đầu ra là 0, và với $x = 1$ thì đầu ra là một bit cân đối. Đây là kênh Z với sai số $\frac12$, nên $C = \log \frac54$.
:::

::: answer chk:cpty-blahut
1. Phân phối đầu ra là $(\frac34, \frac14)$, và hai độ phân kỳ là $\log \frac43$ và $\frac12 \log \frac43$. Vậy các trọng số $\frac12$ được nhân với $\frac43 = 1.3333$ và $\sqrt{4/3} = 1.1547$. Xác suất mới của 1 là $\frac{1.1547}{1.3333 + 1.1547} = 0.4641$, như trong bảng.
2. Không có gì thay đổi. Phân phối đều có các độ phân kỳ bằng nhau, nên mọi trọng số nhận cùng một thừa số. Cả hai cận đều bằng $C$ ngay ở bước đầu tiên.
3. Quy tắc nhân mỗi trọng số với một thừa số. Một trọng số 0 vẫn là 0, kể cả khi cần đến chữ cái đó.
:::

::: answer chk:cpty-composition
1. Mỗi kênh có dung lượng $\frac12$. Khi được dùng cùng nhau, hai kênh có dung lượng 1. Khi là một lựa chọn, chúng có dung lượng $\log(2 \cdot 2^{1/2}) = 1.5$.
2. Dung lượng không sai số bằng 0. Mỗi từ đều có thể đến nơi thành từ chỉ gồm các ký hiệu ?, nên mọi từ đều có thể nhầm lẫn với nhau và $\alpha_n = 1$.
3. “Không”. Thông tin nhỏ hơn tổng đó, vì $Y_1$ và $Y_2$ phụ thuộc vào nhau, và do đó $H(Y^2) < H(Y_1) + H(Y_2)$. Hai đầu ra trùng nhau với xác suất $0.9^2 + 0.1^2 = 0.82$. Vậy $H(Y^2) = 1 + h(0.82)$ và $I(X^2; Y^2) = 1 + h(0.82) - 2h(0.1) = 0.742$.
:::

::: answer chk:cpty-redundancy
1. Các hàng không có cột chung nào, nên $R(\Theta) = \log 3$ với các trọng số bằng nhau, và $q = (\frac13, \frac13, \frac13)$.
2. Không có gì thay đổi. Với cùng phân phối $q$, nguồn mới có độ dư thừa 0, nên phép kiểm tra vẫn đúng với trọng số 0 cho nguồn này.
3. Hỗn hợp $q$ có $q(x) \ge \frac1k p_\theta(x)$ với mọi $\theta$ và $x$. Vậy $\log \frac{p_\theta(x)}{q(x)} \le \log k$ mỗi khi $p_\theta(x) > 0$, và trung bình không vượt quá $\log k$.
:::

## Bài tập

::: solution exr:cpty-random-bit
1. Các hàng là $(\frac12, \frac12, 0, 0)$, $(0, \frac12, \frac12, 0)$ và $(0, 0, \frac12, \frac12)$.
2. Lấy $p = (\frac12, 0, \frac12)$. Phân phối đầu ra là phân phối đều trên bốn đầu ra. Mỗi hàng có độ phân kỳ $2 \cdot \frac12 \log 2 = 1$ so với phân phối đó. Theo @thm:cpty-kkt, phân phối $p$ là tốt nhất và $C = 1$. Theo @cor:cpty-minimax, mỗi phân phối tốt nhất có phân phối đầu ra đều. Đầu ra đầu tiên có xác suất $\frac12 p(0) = \frac14$, và đầu ra cuối cùng có xác suất $\frac12 p(2) = \frac14$. Vậy $p(0) = p(2) = \frac12$, và không có phân phối tốt nhất nào khác.
:::

::: solution exr:cpty-row-distance
Theo @eq:cpty-upper, $C \le \max_x D(W_x \,\Vert\, r)$ với mỗi phân phối $r$. Lấy $r = W_{x'}$ với $x'$ bất kỳ. Từ đó suy ra khẳng định, thậm chí với giá trị nhỏ nhất theo $x'$. Nếu mọi hàng bằng nhau thì vế phải bằng 0 và $C = 0$. Với kênh Z có sai số $\frac12$, ta có $D(W_1 \,\Vert\, W_0) = \infty$, nhưng $C = 0.3219$.
:::

::: solution exr:cpty-erasure
Phân phối đều có $q(y) = \frac{1 - \alpha}m$ với một chữ cái $y$, và $q(?) = \alpha$. Vậy
$$ D(W_x \,\Vert\, q) = (1 - \alpha) \log \frac{1 - \alpha}{(1 - \alpha)/m} + 0 = (1 - \alpha) \log m $$
với mỗi $x$. Điều kiện được thỏa mãn, và $C = (1 - \alpha) \log m$. Một phân phối tốt nhất $p$ có phân phối đầu ra $q$ (@cor:cpty-minimax). Vậy $(1 - \alpha) p(x) = \frac{1 - \alpha}m$, và vì $\alpha < 1$ nên chỉ phân phối đều là tốt nhất.
:::

::: solution exr:cpty-27-keys
1. Như trong @eq:cpty-typewriter, $I(X; Y) = H(Y) - 1$, và phân phối đều làm cho đầu ra có phân phối đều. Vậy $C = \log 27 - 1 = \log 13.5 = 3.755$.
2. Các cặp chữ cái của các phím an toàn không có chữ cái chung nào. Vậy $k$ phím an toàn cần $2k \le 27$, tức là $k \le 13$. Các phím $0, 2, \ldots, 24$ là 13 phím an toàn.
3. “Không”. Một phân phối là tốt nhất khi và chỉ khi đầu ra có phân phối đều, tức là $\frac12 (p(y) + p(y - 1)) = \frac1{27}$ với mỗi $y$. Vậy $p(y + 1) = p(y - 1)$. Vì 27 là số lẻ, các bước dài 2 đi tới tất cả 27 phím của vòng tròn. Vậy phân phối đều là phân phối tốt nhất duy nhất.
:::

::: solution exr:cpty-z-channel
1. Theo phần 3 của @thm:cpty-exists, $C > 0$, nên một phân phối tốt nhất dùng cả hai chữ cái. Gọi $v = s(1 - \alpha)$ là xác suất của đầu ra 1. Khi đó
$$ D(W_0 \,\Vert\, q) = \log \frac1{1 - v} , \qquad D(W_1 \,\Vert\, q) = -h(\alpha) + \alpha \log \frac1{1 - v} + (1 - \alpha) \log \frac1v . $$
Hai số này bằng nhau khi và chỉ khi $(1 - \alpha) \log \frac{1 - v}v = h(\alpha)$. Đặt $g = \frac{h(\alpha)}{1 - \alpha}$. Khi đó $v = \frac1{1 + 2^g}$, và
$$ C = \log \frac1{1 - v} = \log \frac{1 + 2^g}{2^g} = \log(1 + 2^{-g}) . $$
Từ $-g = \frac{\alpha}{1 - \alpha} \log \alpha + \log(1 - \alpha)$ ta được $2^{-g} = (1 - \alpha) \alpha^{\alpha/(1 - \alpha)}$. Xác suất của chữ cái có nhiễu là
$$ s = \frac{v}{1 - \alpha} = \frac1{1 - \alpha + \alpha^{-\alpha/(1 - \alpha)}} . $$
Ở đây $\alpha^{-\alpha/(1 - \alpha)} > 1$, nên $0 < s < 1$, và phép kiểm tra của @thm:cpty-kkt được thỏa mãn. Với $\alpha = \frac12$, ta lại được $2^{-g} = \frac14$ và $s = \frac1{1/2 + 2} = \frac25$.
2. Khi $\alpha \to 1$, thương $\frac{\ln \alpha}{1 - \alpha}$ dần tới $-1$. Vậy $\alpha^{-\alpha/(1 - \alpha)} = \exp\big( {-\alpha} \, \frac{\ln \alpha}{1 - \alpha} \big) \to e$ và $s \to \frac1{e} = 0.368$. Một chữ cái gần như không bao giờ đến nơi vẫn được dùng trong hơn một phần ba số lần.
:::

::: solution exr:cpty-in-a-row
Gọi $\varepsilon_k$ là xác suất để bit bị sai sau $k$ kênh. Bit bị sai sau $k + 1$ kênh nếu đúng một trong hai điều sau xảy ra: bit đã sai từ trước, hoặc kênh cuối cùng đảo bit. Vậy $\varepsilon_{k+1} = \varepsilon_k (1 - \varepsilon) + (1 - \varepsilon_k) \varepsilon$, và
$$ 1 - 2 \varepsilon_{k+1} = (1 - 2 \varepsilon_k)(1 - 2 \varepsilon) . $$
Do đó $1 - 2 \varepsilon_k = (1 - 2 \varepsilon)^k$. Đường truyền là một kênh nhị phân đối xứng với nhiễu $\varepsilon_k = \frac12 (1 - (1 - 2 \varepsilon)^k)$, và dung lượng của nó là $1 - h(\varepsilon_k)$.

Để chứng minh cận, cho $X$ là một bit cân đối và $Y_k$ là bit sau $k$ kênh, với $Y_0 = X$. Dung lượng là $I(X; Y_k)$. Theo @thm:mutu-contraction, $I(X; Y_{k+1}) \le (1 - 2 \varepsilon)^2 I(X; Y_k)$. Sau $k$ bước ta được $I(X; Y_k) \le (1 - 2 \varepsilon)^{2k} I(X; X)$, và $I(X; X) = H(X) = 1$.
:::

::: solution exr:cpty-processing
1. Cho $X$ có một phân phối tốt nhất đối với $WV$, cho $Y$ là đầu ra của $W$ và $Z$ là đầu ra của $V$ với đầu vào $Y$. Khi đó $X \to Y \to Z$ là một bộ ba Markov. Theo @thm:mutu-data-processing, $I(X; Z) \le I(X; Y) \le C(W)$. Cũng định lý đó cho $I(X; Z) \le I(Y; Z)$, vì ta có thể đảo ngược thứ tự của một bộ ba Markov. Và ta có $I(Y; Z) \le C(V)$.
2. Cho $W$ biến 0 thành 0 hoặc 1 với xác suất bằng nhau, và biến 1 thành 2 hoặc 3 với xác suất bằng nhau. Các hàng của kênh này không có cột chung nào, nên $C(W) = 1$. Cho $V$ biến 0 và 2 thành 0, và biến 1 và 3 thành 1. Kênh này đi tới cả hai đầu ra mà không có nhiễu, nên $C(V) = 1$. Nhưng cả hai hàng của $WV$ đều là $(\frac12, \frac12)$, và $C(WV) = 0$.
:::

::: solution exr:cpty-mean-row
1. Hai phân phối có cùng phân phối đầu ra, vì $p'W - pW = p(z) \big( \sum_x a(x) W_x - W_z \big) = 0$. Gọi phân phối đầu ra này là $q$. Theo @eq:cpty-mean,
$$ I(p', W) - I(p, W) = p(z) \Big( \sum_x a(x) D(W_x \,\Vert\, q) - D(W_z \,\Vert\, q) \Big) . $$
Số $D(W_z \,\Vert\, q)$ là hữu hạn, vì $p(z) > 0$. Phân phối $a$ có phân phối đầu ra $aW = W_z$. Vậy @lem:cpty-compensation cho $a$ và $r = q$ nói rằng biểu thức trong ngoặc là $I(a, W)$. Số này không âm. Vậy với mỗi phân phối dùng $z$, có một phân phối không dùng $z$ và ít nhất cũng tốt bằng, và dung lượng không đổi.
2. Theo @eq:cpty-mean, $I(a, W) = \sum_x a(x) D(W_x \,\Vert\, W_z)$. Theo @thm:mutu-nonnegative, tổng này chỉ bằng 0 nếu $W_x = W_z$ với mỗi $x$ có $a(x) > 0$. Có hai trong các hàng này khác nhau, nên $I(a, W) > 0$. Nếu $p(z) > 0$ thì $p'$ tốt hơn $p$, và $p$ không phải là tốt nhất.
3. Mỗi trung bình của hai hàng đầu có phần tử cuối là 0.1, còn hàng mới có phần tử cuối là 0.11. Phân phối của ví dụ có trọng số 0 trên chữ cái thứ ba, nên phân phối đầu ra $q$ của nó và hai độ phân kỳ đầu vẫn như cũ. Độ phân kỳ thứ ba bây giờ là 0.0015, nhỏ hơn $C = 0.32198$. Vậy phân phối này vẫn là tốt nhất theo @thm:cpty-kkt, và $q^* = q$. Theo @cor:cpty-minimax, mỗi phân phối tốt nhất có phân phối đầu ra này. Vậy theo @thm:cpty-kkt, một phân phối tốt nhất chỉ dùng các chữ cái có độ phân kỳ $C$ so với $q^*$, và chữ cái thứ ba không nằm trong số đó. Vậy hàng của một chữ cái không được dùng không nhất thiết là một trung bình của các hàng khác.
:::

::: solution exr:cpty-modulo
1. Phần tử ứng với $x$ và $y$ là $\mathbb{P}(Z = y - x)$, với hiệu tính theo modulo $m$. Mỗi hàng và mỗi cột chứa cùng $m$ số theo một thứ tự nào đó. Vậy kênh là đối xứng với một lớp, và @eq:cpty-one-class cho $C = \log m - H(Z)$.
2. Ở đây $I(p, W) = H(Y) - 1$, nên một phân phối là tốt nhất khi và chỉ khi đầu ra có phân phối đều: $p(y) + p(y - 1) = \frac2m$ với mỗi $y$. Vậy $p(y + 2) = p(y)$ với mỗi $y$. Với $m$ lẻ, các bước dài 2 đi tới mọi chữ cái, và chỉ phân phối đều là tốt nhất. Với $m$ chẵn, các phân phối tốt nhất là các phân phối có $p(y) = a$ với $y$ chẵn và $p(y) = \frac2m - a$ với $y$ lẻ, trong đó $a$ là một số bất kỳ thuộc $[0, \frac2m]$.
:::

::: solution exr:cpty-errors-erasures
Với các đầu ra 0, ?, 1, các hàng là $(1 - \alpha - \varepsilon, \alpha, \varepsilon)$ và $(\varepsilon, \alpha, 1 - \alpha - \varepsilon)$. Kênh là đối xứng với các lớp $\{0, 1\}$ và $\{?\}$. Vậy phân phối đều là tốt nhất, với $q = (\frac{1 - \alpha}2, \alpha, \frac{1 - \alpha}2)$. Đặt $r = \frac{\varepsilon}{1 - \alpha}$. Đây là xác suất sai nếu bit không bị mất. Hàng của 0 là $((1 - \alpha)(1 - r), \alpha, (1 - \alpha) r)$, nên theo @thm:cpty-symmetric
$$ C = D(W_0 \,\Vert\, q) = (1 - \alpha) \big( (1 - r) \log 2(1 - r) + r \log 2r \big) = (1 - \alpha)(1 - h(r)) . $$
:::

::: solution exr:cpty-all-best
1. Theo @cor:cpty-minimax, $D(W_x \,\Vert\, q^*) \le C$ với mỗi $x$. Cho $p$ là một phân phối tốt nhất. Khi đó $pW = q^*$ cũng theo hệ quả này, và theo @thm:cpty-kkt, mỗi chữ cái có $p(x) > 0$ có độ phân kỳ $C$. Vậy $p(x) = 0$ nếu độ phân kỳ nhỏ hơn $C$. Ngược lại, một phân phối có hai tính chất đó thỏa mãn @eq:cpty-kkt với $K = C$, nên nó là tốt nhất.
2. Hai chữ cái đầu có tác dụng như nhau. Phân phối $(\frac14, \frac14, \frac12)$ có phân phối đầu ra $(\frac12, \frac12)$, và mọi hàng có cùng độ phân kỳ $1 - h(0.1)$ so với phân phối đầu ra này. Vậy $q^* = (\frac12, \frac12)$ và $C = 1 - h(0.1)$. Không chữ cái nào có độ phân kỳ nhỏ hơn. Điều kiện $pW = q^*$ nói rằng $0.9(p(1) + p(2)) + 0.1 p(3) = \frac12$, nên $p(1) + p(2) = p(3) = \frac12$. Các phân phối tốt nhất là $(t, \frac12 - t, \frac12)$ với $0 \le t \le \frac12$.
:::

::: solution exr:cpty-cost
1. Cho $p'$ là một phân phối có chi phí trung bình không vượt quá chi phí trung bình của $p$. Theo @lem:cpty-compensation, rồi theo điều kiện, và rồi theo $s \ge 0$,
$$ \begin{aligned} I(p', W) &\le \sum_x p'(x) D(W_x \,\Vert\, q) \le K + s \sum_x p'(x) b(x) \le K + s \sum_x p(x) b(x) \\ &= \sum_x p(x) D(W_x \,\Vert\, q) = I(p, W) . \end{aligned} $$
Trong bước đi tới tổng cuối cùng, điều kiện đúng với đẳng thức cho mỗi chữ cái có $p(x) > 0$.
2. Khi không có nhiễu, $D(W_x \,\Vert\, q) = \log \frac1{q(x)}$. Cho $s$ là nghiệm của $2^{-s} + 2^{-2s} = 1$. Với $u = 2^{-s}$, phương trình này là $u + u^2 = 1$, nên $u = \frac{\sqrt5 - 1}2$ và $2^s = \frac1u = \frac{1 + \sqrt5}2$. Lấy phân phối $q = (u, u^2)$ trên dấu chấm và dấu gạch. Khi đó $\log \frac1{q(x)} = s \, b(x)$ với cả hai dấu. Với mỗi phân phối $p'$, điều này cho $I(p', W) \le s \sum_x p'(x) b(x)$, nên thương không vượt quá $s$. Phân phối $p' = q$ đạt tới cận này. Giá trị lớn nhất là $s = \log \frac{1 + \sqrt5}2 = 0.694$ bit trong mỗi giây.
:::

::: solution exr:cpty-two-typewriters
1. Hai máy chữ có các dung lượng $\log 13$ và $\log 5$. Theo @prop:cpty-sum, $2^C = 13 + 5 = 18$ và $C = \log 18 = 4.170$. Xác suất dùng máy chữ lớn là $\frac{13}{18} = 0.722$.
2. Im lặng là một kênh thứ ba với dung lượng 0. Mệnh đề áp dụng cho tổng của chiếc bàn và im lặng cho $2^C = 18 + 1$, nên $C = \log 19 = 4.248$.
:::

::: solution exr:cpty-fixed-factor
*Một phân phối tốt nhất duy nhất.* Mỗi phân phối tốt nhất $p$ thỏa mãn $pW = q^*$. Các hàng độc lập tuyến tính, nên phương trình này có nhiều nhất một nghiệm. Do đó $p^*$ là phân phối tốt nhất duy nhất, và $p_t \to p^*$ theo @thm:cpty-blahut-arimoto.

*Một cận dưới cho mức giảm.* Với một vectơ $v$, gọi $|v|$ là độ dài Euclid của nó. Hàm $v \mapsto |vW|$ là liên tục, vì $vW$ tuyến tính theo $v$, và hàm này dương trên mặt cầu $|v| = 1$, vì các hàng độc lập tuyến tính. Mặt cầu là đóng và bị chặn, nên hàm có một giá trị nhỏ nhất $a > 0$ trên đó (@thm:cpt-heine-borel, @thm:mcont-extreme-value). Vậy $|vW| \ge a |v|$ với mỗi $v$. Số $d_{TV}(q^*, q_t)$ là một nửa tổng của các số $|q^*(y) - q_t(y)|$, nên không nhỏ hơn $\frac12 |q^* - q_t|$. Theo @thm:mutu-pinsker,
$$ D(q^* \,\Vert\, q_t) \ge \frac2{\ln 2} \cdot \frac14 |q^* - q_t|^2 \ge \kappa |p^* - p_t|^2 , \qquad \kappa = \frac{a^2}{2 \ln 2} . $$

*Một cận trên cho khoảng cách.* Đặt $D_t = D(p^* \,\Vert\, p_t)$. Theo $\ln s \le s - 1$,
$$ D_t \le \frac1{\ln 2} \sum_x p^*(x) \Big( \frac{p^*(x)}{p_t(x)} - 1 \Big) = \frac1{\ln 2} \sum_x \frac{(p^*(x) - p_t(x))^2}{p_t(x)} . $$
Gọi $m > 0$ là trọng số nhỏ nhất của $p^*$. Vì $p_t \to p^*$, có một $t_0$ sao cho mọi trọng số của $p_t$ đều không nhỏ hơn $\frac m2$ với $t \ge t_0$. Khi đó $D_t \le K |p^* - p_t|^2$ với $K = \frac2{m \ln 2}$.

*Thừa số.* Theo @eq:cpty-gain và phần 1 của định lý, $D_t - D_{t+1} \ge D(q^* \,\Vert\, q_t)$. Với $t \ge t_0$, vế phải không nhỏ hơn $\kappa |p^* - p_t|^2 \ge \frac\kappa K D_t$. Vậy $D_{t+1} \le \varrho D_t$ với $\varrho = \max(\frac12, 1 - \frac\kappa K) < 1$. Khoảng cách không bao giờ tăng, và $D_0 \le \log |\mathcal{X}|$. Vậy $D_t \le \varrho^{t - t_0} \log |\mathcal{X}|$ với $t \ge t_0$.

Mức giảm cũng cho $C - \log Z_t \le D_t$. Cùng với $I(p_{t+1}, W) \ge \log Z_t$, ta được $C - I(p_{t+1}, W) \le D_t$. Đặt $c = \varrho^{-t_0 - 1} \log |\mathcal{X}|$. Với $t \ge t_0 + 1$, ta có $C - I(p_t, W) \le D_{t-1} \le c \, \varrho^t$. Với $t \le t_0 + 1$, sai số không vượt quá $C \le \log |\mathcal{X}| \le c \, \varrho^t$.
:::

::: solution exr:cpty-convex
1. Cho $X$ có phân phối $p$, và cho $S$ là lựa chọn của tự nhiên, độc lập với $X$. Bên đọc thấy $(Y, S)$ có một kênh mà hàng của $x$ gồm các số $\lambda W(y \mid x)$ và $(1 - \lambda) V(y \mid x)$. Phân phối đầu ra của kênh này gồm các số $\lambda \, pW(y)$ và $(1 - \lambda) \, pV(y)$. Trong mỗi thương, các thừa số $\lambda$ và $1 - \lambda$ được giản ước. Vậy độ phân kỳ của chữ cái $x$ là $\lambda D(W_x \,\Vert\, pW) + (1 - \lambda) D(V_x \,\Vert\, pV)$, và theo @eq:cpty-mean
$$ I(X; Y, S) = \lambda I(p, W) + (1 - \lambda) I(p, V) \le \lambda C(W) + (1 - \lambda) C(V) . $$
Giá trị lớn nhất theo $p$ là $C_2$, nên bất đẳng thức thứ hai đúng. Bên đọc chỉ thấy $Y$ thì bỏ mất $S$, nên $I(X; Y) \le I(X; Y, S) \le C_2$ theo @thm:mutu-data-processing. Giá trị lớn nhất của vế trái là $C_1$. Đó là dung lượng của kênh $\lambda W + (1 - \lambda) V$, nên $C(\lambda W + (1 - \lambda) V) \le \lambda C(W) + (1 - \lambda) C(V)$.
2. Các hàng của $W$ là $(1, 0)$ và $(\frac12, \frac12)$, còn các hàng của $V$ là $(\frac12, \frac12)$ và $(0, 1)$. Trung bình của hai kênh có các hàng $(\frac34, \frac14)$ và $(\frac14, \frac34)$, nên $C_1 = 1 - h(\frac14) = 0.189$. Để tìm $C_2$, ta cần giá trị lớn nhất của $\frac12 (I(p, W) + I(p, V))$. Hàm này lõm theo $p$, và không đổi nếu hai chữ cái được đổi chỗ cho nhau. Vậy phân phối đều là tốt nhất. Do tính đối xứng, cả hai số hạng có giá trị 0.3113, và $C_2 = 0.311$. Vế phải là $C(W) = C(V) = 0.322$.
:::

::: solution exr:cpty-few-letters
Trong mọi phân phối tốt nhất, chọn $p$ là một phân phối có số chữ cái mang trọng số dương nhỏ nhất. Gọi $S$ là tập các chữ cái này, và giả sử $|S| > |\mathcal{Y}|$. Các hàng $W_x$ với $x \in S$ là nhiều hơn $|\mathcal{Y}|$ vectơ trong một không gian có số chiều $|\mathcal{Y}|$. Vậy có các số $c(x)$, không phải tất cả bằng 0, với $\sum_{x \in S} c(x) W_x = 0$. Đặt $c(x) = 0$ ở ngoài $S$. Cộng các phần tử của vectơ này: mỗi hàng có tổng bằng 1, nên $\sum_x c(x) = 0$. Vậy có một số $c(x)$ âm.

Với $t \ge 0$, các số $p(x) + t \, c(x)$ có tổng bằng 1. Cho $t$ tăng từ 0 đến khi lần đầu tiên có một số trong đó bằng 0. Khi đó $p + tc$ là một phân phối có ít trọng số dương hơn $p$, và tất cả các trọng số đó thuộc về các chữ cái của $S$. Phân phối đầu ra của nó là $pW + t \cdot 0 = q^*$. Mọi chữ cái của $S$ có độ phân kỳ $C$ so với $q^*$. Theo @thm:cpty-kkt, phân phối $p + tc$ là tốt nhất. Điều này mâu thuẫn với cách chọn $p$.
:::

::: solution exr:cpty-most-sources
Cho $W$ là kênh có các hàng $W_\theta = p_\theta$, như trong @thm:cpty-redundancy. Ý tưởng là trộn $r$ với một phân phối tốt cho các nguồn ở ngoài $B$. Đặt $\beta = w(B)$. Với $\beta = 0$ thì không có gì phải chứng minh. Trước hết cho $0 < \beta < 1$. Gọi $w'$ là phân phối $w$ thu hẹp trên các nguồn ở ngoài $B$ và chia cho $1 - \beta$, và gọi $r'$ là phân phối đầu ra của $w'$. Đặt $m = \beta r + (1 - \beta) r'$. Theo @lem:cpty-compensation cho phân phối tốt nhất $w$,
$$ R = I(w, W) \le \sum_\theta w(\theta) \, D(p_\theta \,\Vert\, m) . $$

Với $\theta \in B$, ta dùng $m(x) \ge \beta r(x)$. Vậy $D(p_\theta \,\Vert\, m) \le D(p_\theta \,\Vert\, r) + \log \frac1\beta \le (1 - \varepsilon) R + \log \frac1\beta$. Với $\theta \notin B$, ta dùng $m(x) \ge (1 - \beta) r'(x)$. Vậy $D(p_\theta \,\Vert\, m) \le D(p_\theta \,\Vert\, r') + \log \frac1{1 - \beta}$. Trung bình của $D(p_\theta \,\Vert\, r')$ theo $w'$ là thông tin với phân phối đầu vào $w'$, và thông tin này không vượt quá $R$. Kết hợp lại, ta được
$$ R \le \beta \Big( (1 - \varepsilon) R + \log \frac1\beta \Big) + (1 - \beta) \Big( R + \log \frac1{1 - \beta} \Big) , $$
tức là $\varepsilon \beta R \le \beta \log \frac1\beta + (1 - \beta) \log \frac1{1 - \beta}$. Theo $\ln s \le s - 1$ với $s = \frac1{1 - \beta}$, số hạng cuối không vượt quá $\frac\beta{\ln 2} = \beta \log e$. Chia cho $\beta$. Ta được $\varepsilon R \le \log \frac{e}\beta$, và đây là khẳng định.

Với $\beta = 1$, mọi nguồn có $w(\theta) > 0$ đều nằm trong $B$. Khi đó $R \le \sum_\theta w(\theta) D(p_\theta \,\Vert\, r) \le (1 - \varepsilon) R$, nên $R = 0$, và khẳng định nói rằng $1 \le e$.

Nếu $R$ lớn thì cận này rất nhỏ. Khi đó, với mỗi phân phối $r$, gần như mọi nguồn, đo bằng $w$, có chi phí lớn hơn $(1 - \varepsilon) R$. Vậy cái giá này không phải do một vài nguồn xấu gây ra, và không mã nào có thể tránh được nó đối với một phần lớn của họ.
:::

::: solution exr:cpty-random-channels
Chúng tôi dùng bộ sinh PCG trong gói `math/rand/v2` của Go với hạt giống $(7, 100)$. Các số được kiểm tra trong `examples/P5/capacity/`.

1. Số bước nhỏ nhất là 39, số bước ở giữa là 191, và số bước lớn nhất là 7253.
2. Chỉ 8 trong 100 kênh có một phân phối tốt nhất dùng cả bốn chữ cái. Với các kênh này, số bước nằm giữa 132 và 1370. Năm kênh chậm nhất cần ít nhất 1529 bước. Mỗi kênh trong số đó có một chữ cái không được dùng $x$ mà độ phân kỳ chỉ nhỏ hơn dung lượng một chút, chưa đến 0.005. Trong mỗi bước, trọng số của một chữ cái như vậy được nhân với $2^{D(W_x \Vert q_t)}/Z_t$, và thừa số này dần tới $2^{D(W_x \Vert q^*) - C}$. Nếu số mũ gần 0 thì trọng số giảm chậm. Trong 95 kênh còn lại, không có chữ cái không được dùng nào có độ phân kỳ gần dung lượng đến như vậy.
:::

::: solution exr:cpty-lean-half
Mathlib có các định lý cho biết entropy nhị phân chỉ đạt giá trị $\ln 2$ tại $\frac12$, và hàm này tăng ngặt trên $[0, \frac12]$.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Tactic

theorem bsc_capacity_eq_zero (p : ℝ) :
    1 - Real.binEntropy p / Real.log 2 = 0 ↔ p = 1 / 2 := by
  have h2 : Real.log 2 ≠ 0 := (Real.log_pos one_lt_two).ne'
  rw [sub_eq_zero, eq_comm, div_eq_one_iff_eq h2,
    Real.binEntropy_eq_log_two, one_div]

theorem bsc_capacity_lt {p q : ℝ} (hp : 0 ≤ p) (hpq : p < q)
    (hq : q ≤ 1 / 2) :
    1 - Real.binEntropy q / Real.log 2 <
      1 - Real.binEntropy p / Real.log 2 := by
  have hq' : q ≤ 2⁻¹ := by rwa [one_div] at hq
  have h : Real.binEntropy p < Real.binEntropy q :=
    Real.binEntropy_strictMonoOn ⟨hp, hpq.le.trans hq'⟩
      ⟨hp.trans hpq.le, hq'⟩ hpq
  have h2 : 0 < Real.log 2 := Real.log_pos one_lt_two
  exact sub_lt_sub_left (div_lt_div_of_pos_right h h2) 1
```
:::
