---
title: "Mạng điện"
source: content/D15-randomized-algorithms/05-random-walks-electrical/04-rwg-electrical.md
source_hash: "3421cd0b"
translator: agent
reviewed_by: ""
---

Định luật Ohm nói rằng dòng điện trong một dây dẫn bằng độ sụt điện thế chia cho điện trở. Định luật nút của Kirchhoff nói rằng tại mỗi đỉnh, dòng điện đi vào bằng dòng điện đi ra. Ở đây cả hai định luật là các định nghĩa.

::: definition def:rwg-electrical-network (Mạng điện) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Một **mạng điện** là một đồ thị hữu hạn liên thông $G = (V, E)$ không có khuyên, có thể có cạnh bội, cùng một điện trở $r(e) > 0$ trên mỗi cạnh $e$. Độ dẫn của $e$ là $c(e) = 1/r(e)$.

1. Mỗi cạnh $e$ có hai đầu $x$ và $y$ thì có hai hướng, $\vec e = (x, y)$ và $-\vec e = (y, x)$. Một luồng là một hàm $\theta$ trên các cạnh có hướng với $\theta(-\vec e) = -\theta(\vec e)$. Độ phân kỳ của nó tại $x$ là $\operatorname{div}\theta(x) = \sum \theta(\vec e)$, tổng lấy trên các cạnh có hướng bắt đầu ở $x$.
2. Cho $u \ne v$ là hai đỉnh. Một luồng đơn vị từ $u$ tới $v$ là một luồng với $\operatorname{div}\theta(u) = 1$, $\operatorname{div}\theta(v) = -1$ và $\operatorname{div}\theta(x) = 0$ với mọi $x$ khác. Điều kiện cuối cùng là định luật nút.
3. Năng lượng của một luồng là $\mathcal{E}(\theta) = \sum_{e \in E} r(e)\,\theta(\vec e)^2$, với một hướng cho mỗi cạnh.
4. Một dòng điện đơn vị từ $u$ tới $v$ là một luồng đơn vị $i$ sao cho tồn tại một hàm $\varphi : V \to \mathbb{R}$, gọi là điện thế, với $i(\vec e) = c(e)(\varphi(x) - \varphi(y))$ cho mỗi cạnh $e$ được định hướng là $(x, y)$. Đây là định luật Ohm.
:::

Ta viết $c(x, y)$ cho tổng các độ dẫn của các cạnh giữa $x$ và $y$, và $c(x) = \sum_y c(x, y)$. Với một điện thế $\varphi$, định luật nút tại $x$ là
$$ \operatorname{div} i(x) = \sum_y c(x, y)(\varphi(x) - \varphi(y)) = (L\varphi)(x) , $$ {#eq:rwg-node-law}
trong đó $(L\varphi)(x) = c(x)\varphi(x) - \sum_y c(x, y)\varphi(y)$. Với các điện trở đơn vị, $c(x, y)$ là số cạnh giữa $x$ và $y$, và $L$ là [[graph-laplacian|ma trận Laplace]] $D - A$ của A1, Chương 9. Vậy một dòng điện đơn vị từ $u$ tới $v$ cũng chính là một nghiệm của $L\varphi = \mathbf{1}_u - \mathbf{1}_v$. Tại mỗi $x \ne u, v$, ta được $\varphi(x) = \sum_y Q(x, y)\varphi(y)$ với $Q(x, y) = c(x, y)/c(x)$. Vậy điện thế là hàm điều hòa bên ngoài hai cực (@def:drift-harmonic), đối với bước ngẫu nhiên đi qua mỗi cạnh với xác suất tỷ lệ với độ dẫn của nó.

::: lemma lem:rwg-current (Dòng điện đơn vị) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Với $u \ne v$, có đúng một dòng điện đơn vị $i$ từ $u$ tới $v$. Điện thế của nó là duy nhất, sai khác một hằng số cộng thêm.
:::

::: proof
Cho $\varphi$ và $\varphi'$ là các điện thế của hai dòng điện đơn vị từ $u$ tới $v$. Khi đó $L(\varphi - \varphi') = 0$, nên $f = \varphi - \varphi' - (\varphi(v) - \varphi'(v))$ thỏa mãn $f(x) = \sum_y Q(x, y) f(y)$ với mọi $x$, và $f(v) = 0$. Ở đây ta cần $G$ liên thông. Theo @lem:rwg-maximum với $D = V \setminus \{v\}$, $f = 0$. Vậy $\varphi - \varphi'$ là hằng, và hai dòng điện bằng nhau theo định luật Ohm.

Với sự tồn tại, hãy xem $L$ như một ánh xạ tuyến tính từ $\mathbb{R}^V$ vào $\mathbb{R}^V$. Ảnh của nó nằm trong không gian con $W$ gồm các vectơ có tổng $0$. Quả vậy, trong $\sum_x (L\varphi)(x)$, mỗi cặp $x, y$ cho $c(x, y)(\varphi(x) - \varphi(y))$ và $c(y, x)(\varphi(y) - \varphi(x))$, hai số hạng này triệt tiêu nhau. Lập luận của đoạn thứ nhất cho thấy $L\varphi = 0$ chỉ với $\varphi$ hằng. Vậy hạt nhân của $L$ có số chiều $1$. Theo định lý hạng và số khuyết (@thm:rank-nullity-maps), ảnh có số chiều $n - 1$, cũng là số chiều của $W$. Vậy ảnh là $W$, và nó chứa $\mathbf{1}_u - \mathbf{1}_v$.
:::

::: definition def:rwg-effective-resistance (Điện trở hiệu dụng) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $i$ là dòng điện đơn vị từ $u$ tới $v$, với điện thế $\varphi$. **Điện trở hiệu dụng** giữa $u$ và $v$ là $R(u, v) = \varphi(u) - \varphi(v)$. Ta đặt $R(u, u) = 0$.
:::

Đây chính là số mà vật lý ở trường phổ thông gọi là điện trở tương đương. Dòng điện đơn vị từ $v$ tới $u$ là $-i$, nên $R(v, u) = R(u, v)$. Đẳng thức tiếp theo nối điện trở với năng lượng. Với mọi luồng $\theta$ và mọi hàm $\psi$ trên $V$,
$$ \sum_{e \in E} (\psi(x) - \psi(y))\,\theta(\vec e) = \sum_{x \in V} \psi(x)\operatorname{div}\theta(x) , $$ {#eq:rwg-parts}
trong đó mỗi cạnh $e$ được định hướng là $\vec e = (x, y)$; tích ở vế trái không phụ thuộc vào cách chọn này. Để chứng minh @eq:rwg-parts, hãy viết vế phải thành một tổng của $\psi(x)\theta(x, y)$ trên mọi cạnh có hướng $(x, y)$. Hai hướng của $e$ cho $\psi(x)\theta(\vec e) + \psi(y)\theta(-\vec e) = (\psi(x) - \psi(y))\theta(\vec e)$. Với $\theta = i$ và $\psi = \varphi$, định luật Ohm biến vế trái thành năng lượng:
$$ \mathcal{E}(i) = \sum_{e \in E} r(e)\,i(\vec e)^2 = \sum_{x} \varphi(x)\operatorname{div} i(x) = \varphi(u) - \varphi(v) = R(u, v) . $$ {#eq:rwg-energy}
Nói riêng, $R(u, v) > 0$ với $u \ne v$, vì một luồng đơn vị khác $0$.

::: example ex:rwg-network (Một mạng có năm đỉnh)
Xét các điện trở đơn vị trên đồ thị với các đỉnh $0, \dots, 4$ và bảy cạnh $01$, $02$, $12$, $13$, $23$, $24$, $34$. Nối một bộ pin $8$ vôn vào $0$ và $4$, như trong @fig:rwg-network. Các điện thế $8, 5, 4, 3, 0$ thỏa mãn định luật nút tại $1$, $2$ và $3$. Các dòng điện dọc theo các cạnh, từ đỉnh nhỏ hơn tới đỉnh lớn hơn, là $3, 4, 1, 2, 1, 4, 3$. Vậy có $7$ đơn vị rời $0$, và dòng điện này chia cho $7$ là dòng điện đơn vị. Điện thế của nó tại $0$ là $\frac{8}{7}$, nên $R(0, 4) = \frac{8}{7}$.
:::

::: figure fig:rwg-network {fig=d15-rwg-network width=0.75}
Mạng của @ex:rwg-network, với một bộ pin $8$ vôn. Mỗi đỉnh được ghi điện thế của nó, và mỗi cạnh được ghi dòng điện của nó, với một mũi tên từ điện thế cao hơn tới điện thế thấp hơn.
:::

Hai quy tắc làm cho nhiều mạng trở nên đơn giản; @fig:rwg-series cho thấy chúng.

1. Mắc nối tiếp: cho $w \ne u, v$ là một đỉnh có đúng hai cạnh, $e_1$ tới $x$ và $e_2$ tới $y$. Thay $w$, $e_1$ và $e_2$ bằng một cạnh $xy$ có điện trở $r(e_1) + r(e_2)$.
2. Mắc song song: thay hai cạnh giữa $x$ và $y$ bằng một cạnh có độ dẫn $c(e_1) + c(e_2)$.

Cả hai quy tắc đều không làm thay đổi $R(u, v)$. Trong quy tắc thứ nhất, định luật nút tại $w$ cho cùng một dòng điện $a$ trong $e_1$ và $e_2$, và điện thế giảm đi $(r(e_1) + r(e_2))a$. Trong quy tắc thứ hai, các dòng điện ứng với cùng độ sụt $\delta$ cộng lại thành $(c(e_1) + c(e_2))\delta$. Vậy các điện thế cũ, bỏ $w$ trong trường hợp thứ nhất, thỏa mãn định luật Ohm trong mạng mới. Theo @lem:rwg-current, chúng là các điện thế của mạng mới.

::: figure fig:rwg-series {fig=d15-rwg-series width=0.8}
Bên trái: hai điện trở $r_1$ và $r_2$ mắc nối tiếp có tác dụng như một điện trở $r_1 + r_2$. Ở giữa: hai điện trở mắc song song có tác dụng như một điện trở $(1/r_1 + 1/r_2)^{-1}$. Bên phải: chu trình $C_4$ với dây cung, từ $0$ tới $2$, là ba đường mắc song song, có $2$, $2$ và $1$ ôm, nên $R(0, 2) = \frac{1}{2}$.
:::

::: example ex:rwg-complete-resistance (Đồ thị đầy đủ)
Xét $K_n$ với các điện trở đơn vị và $u \ne v$. Do đối xứng, điện thế của dòng điện đơn vị là $a$ tại $u$, là $0$ tại $v$ và là cùng một giá trị $b$ tại $n - 2$ đỉnh còn lại. Định luật nút tại một đỉnh $x$ còn lại như vậy là $(b - a) + (b - 0) = 0$, vì các cạnh từ $x$ tới các đỉnh khác có điện thế $b$ không mang dòng điện. Vậy $b = a/2$. Tại $u$, dòng điện đi ra là $a + (n - 2)(a - b) = na/2$, và nó phải là $1$. Vậy $R(u, v) = a = 2/n$.
:::

Các chương trình tìm điện trở từ ma trận Laplace. Hãy đặt $\varphi(v) = 0$ và bỏ hàng và cột của $v$ khỏi $L$. Ma trận nhỏ hơn $L_v$ là khả nghịch. Quả vậy, nếu $L_v x = 0$, hãy mở rộng $x$ bằng $x(v) = 0$. Khi đó $Lx$ bằng $0$ bên ngoài $v$, và các phần tử của nó có tổng $0$, nên $Lx = 0$. Như trong chứng minh của @lem:rwg-current, $x$ là hằng, nên $x = 0$. Khi đó $R(u, v)$ là phần tử $(u, u)$ của $L_v^{-1}$.

::: proposition prop:rwg-thomson (Nguyên lý Thomson) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $u \ne v$, và cho $i$ là dòng điện đơn vị từ $u$ tới $v$. Với mọi luồng đơn vị $\theta$ từ $u$ tới $v$, $\mathcal{E}(\theta) \ge \mathcal{E}(i) = R(u, v)$, và đẳng thức chỉ xảy ra với $\theta = i$. Vậy $R(u, v)$ là năng lượng nhỏ nhất của một luồng đơn vị từ $u$ tới $v$.
:::

::: proof
Đặt $\eta = \theta - i$. Đây là một luồng với $\operatorname{div}\eta = 0$ tại mọi đỉnh, vì $\theta$ và $i$ có cùng độ phân kỳ. Khai triển các bình phương trong $\mathcal{E}(\theta) = \sum_e r(e)(i(\vec e) + \eta(\vec e))^2$: nó bằng $\mathcal{E}(i) + 2\sum_e r(e)\,i(\vec e)\,\eta(\vec e) + \mathcal{E}(\eta)$. Theo định luật Ohm, $r(e)\,i(\vec e) = \varphi(x) - \varphi(y)$ với $\vec e = (x, y)$. Vậy @eq:rwg-parts biến tổng ở giữa thành $\sum_x \varphi(x)\operatorname{div}\eta(x) = 0$. Do đó $\mathcal{E}(\theta) = \mathcal{E}(i) + \mathcal{E}(\eta) \ge \mathcal{E}(i)$. Đẳng thức chỉ xảy ra nếu $\mathcal{E}(\eta) = 0$, tức là $\eta = 0$, vì mọi điện trở đều dương. Cuối cùng, $\mathcal{E}(i) = R(u, v)$ theo @eq:rwg-energy.
:::

Vậy theo **nguyên lý Thomson**, mỗi luồng đơn vị cho một cận trên của $R(u, v)$; với các cận dưới, ta dùng các lát cắt, như trong @exr:rwg-recurrence. Một hệ quả là **tính đơn điệu Rayleigh**.

::: corollary cor:rwg-rayleigh (Tính đơn điệu Rayleigh) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $r$ và $r'$ là các điện trở trên cùng một đồ thị $G$, với $r'(e) \le r(e)$ cho mỗi cạnh. Gọi $R$ và $R'$ là các điện trở hiệu dụng của chúng. Khi đó $R'(u, v) \le R(u, v)$ với mọi $u$ và $v$. Ngoài ra, thêm một cạnh có điện trở bất kỳ vào một mạng không làm tăng điện trở hiệu dụng nào.
:::

::: proof
Cho $u \ne v$, và cho $i$ là dòng điện đơn vị ứng với $r$. Nó cũng là một luồng đơn vị ứng với $r'$, vì độ phân kỳ không phụ thuộc vào các điện trở. Gọi $\mathcal{E}'$ là năng lượng ứng với $r'$. Theo @prop:rwg-thomson cho $r'$, rồi cho $r$, $R'(u, v) \le \mathcal{E}'(i) = \sum_e r'(e)i(\vec e)^2 \le \sum_e r(e)i(\vec e)^2 = R(u, v)$. Nếu ta thêm một cạnh $f$ vào $G$, hãy mở rộng $i$ bằng $i(\vec f) = 0$. Đây là một luồng đơn vị trong mạng lớn hơn với cùng năng lượng, nên cùng lập luận đó áp dụng được.
:::

Dây cung của @sec:rwg-opening làm giảm $R(0, 2)$ từ $1$ xuống $\frac{1}{2}$. Với các bước ngẫu nhiên, điều này không hiển nhiên: một cạnh thêm vào có thể đưa bước ngẫu nhiên đi xa, và một số thời gian chạm tăng lên (@exr:rwg-asymmetric).

::: check chk:rwg-electrical

1. Trong @ex:rwg-network, hãy kiểm tra định luật nút tại đỉnh $3$.
:::
