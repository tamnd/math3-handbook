---
title: "Đa tạp phẳng có số chiều thấp"
source: content/G8-riemannian-geometry/10-space-forms/07-scc-flat.md
source_hash: "e4e9d246"
translator: agent
reviewed_by: ""
---

## Các mặt

::: proposition prop:scc-flat-surfaces (Các mặt compact có mêtric phẳng)
Mỗi mặt compact liên thông có mêtric phẳng đẳng cự với một xuyến phẳng hoặc với một chai Klein
$$ K_{a,b} = \mathbb{R}^2/\langle \alpha, \beta \rangle , \qquad \alpha(x, y) = \big(x + \tfrac{a}{2}, -y\big) , \quad \beta(x, y) = (x, y + b) , $$ {#eq:scc-klein}
với $a, b > 0$ (@fig:scc-klein). Mặt này xác định các số $a$ và $b$.
:::

::: proof
Cho mặt là $\mathbb{R}^2/\Gamma$, và gọi $L$ là dàn gồm các phép tịnh tiến trong $\Gamma$. Một phép đẳng cự của $\mathbb{R}^2$ bảo toàn định hướng là một phép tịnh tiến, hoặc nó có một điểm bất động. Vậy mỗi phần tử của $\Gamma$ bảo toàn định hướng đều nằm trong $L$. Nếu không có phần tử nào khác, thì mặt là một xuyến phẳng.

Nếu không, cho $\gamma \in \Gamma$ đổi định hướng. Ta chọn các tọa độ sao cho $\gamma(x, y) = (x + s, -y)$. Nó không có điểm bất động, nên $s \ne 0$. Nhóm là $L \cup L\gamma$. Bình phương $\gamma^2$ là phép tịnh tiến theo $(2s, 0)$. Vậy các phép tịnh tiến của $L$ dọc theo trục $x$ là các bội của một $(c, 0)$ nào đó với $c > 0$, và $2s \in c\mathbb{Z}$. Với $v = (v_1, v_2) \in L$, vectơ của $\gamma v\gamma^{-1}$ là $(v_1, -v_2)$, nên $(2v_1, 0) \in L$ và $2v_1 \in c\mathbb{Z}$.

Phần tử $v\gamma$ là $(x, y) \mapsto (x + s + v_1, -y + v_2)$. Nó có các điểm bất động nếu $s + v_1 = 0$. Nếu ta cộng thêm các bội của $(c, 0)$, ta thấy rằng $s + v_1 \notin c\mathbb{Z}$ với mỗi $v \in L$. Với $v = 0$, điều này cho $s \in \frac{c}{2} + c\mathbb{Z}$, và khi đó $v_1 \in c\mathbb{Z}$ với mỗi $v \in L$. Vậy $L = \mathbb{Z}(c, 0) \oplus \mathbb{Z}(0, b)$ với $b > 0$. Ta có thể thay đổi $\gamma$ bởi một phép tịnh tiến của $L$ sao cho $s = \frac{c}{2}$. Với $a = c$, ta có $\Gamma = \langle \alpha, \beta \rangle$.

Ngược lại, các phần tử của $\langle\alpha, \beta\rangle$ là các phép tịnh tiến theo $(ma, lb)$ và các ánh xạ $(x, y) \mapsto (x + \frac{a}{2} + ma, -y + lb)$. Không phần tử nào trừ $1$ có điểm bất động. Khoảng cách nhỏ nhất mà một phần tử đổi định hướng dời một điểm là $\frac{a}{2}$, và diện tích là $\frac{ab}{2}$. Cả hai không đổi qua phép liên hợp, nên $a$ và $b$ được xác định.
:::

::: figure fig:scc-klein {fig=g8-scc-klein width=1.0}
(a) Chai Klein $K_{a,b}$ với $a = 3$, $b = 1.1$. Cạnh trái được dán với cạnh phải sau một phép phản xạ, và cạnh dưới được dán với cạnh trên. Các đường $y = 0$ và $y = \frac{b}{2}$ khép kín sau độ dài $\frac{a}{2}$. (b) Phủ hai lá của nó, là xuyến chữ nhật có các cạnh $a$ và $b$. Phép dời theo nửa cạnh cùng với phép phản xạ đổi chỗ hai nửa.
:::

::: example ex:scc-klein (Phủ hai lá của một chai Klein)
Dàn $L$ của $K_{a,b}$ được sinh bởi $(a, 0)$ và $(0, b)$, và $\Gamma/L$ có hai phần tử. Vậy xuyến của hệ quả là xuyến chữ nhật có các cạnh $a$ và $b$. Một xuyến có dàn không có hai vectơ cơ sở trực giao, chẳng hạn xuyến lục giác, không là phủ hai lá của chai Klein phẳng nào. Các đường ngang cho các đường trắc địa đóng có độ dài $a$, trừ hai đường trong số đó có độ dài $\frac{a}{2}$.
:::

## Số chiều 3

Với số chiều $3$ có đúng mười đa tạp phẳng compact, sai khác các ánh xạ afin [@hantzschewendt1935; @conwayrossetti2003]. Sáu đa tạp là định hướng được, với các nhóm holonomy $1$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/4$, $\mathbb{Z}/6$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$. Bốn đa tạp là không định hướng được. Với năm đa tạp đầu trong số các đa tạp định hướng được, hãy lấy một hình lăng trụ trên một ô của dàn. Dán mặt trên với mặt dưới sau một phép quay bảo toàn dàn. Hướng của trục không đổi, nên $b_1 \ge 1$. Đa tạp thứ sáu thì khác.

::: proposition prop:scc-hantzsche-wendt (Đa tạp Hantzsche-Wendt)
Cho $\Gamma$ là nhóm sinh bởi các phép xoắn vít sau đây của $\mathbb{R}^3$:
$$ \begin{aligned} a(x, y, z) &= \big(x + \tfrac12, -y + \tfrac12, -z\big) , \\ b(x, y, z) &= \big({-x}, y + \tfrac12, -z + \tfrac12\big) , \\ c(x, y, z) &= \big({-x} + \tfrac12, -y, z + \tfrac12\big) . \end{aligned} $$ {#eq:scc-hw}
Khi đó $\mathbb{R}^3/\Gamma$ là một đa tạp phẳng compact định hướng được có số Betti thứ nhất $b_1 = 0$.
:::

Đây là **đa tạp Hantzsche-Wendt** (@fig:scc-hantzsche-wendt).

::: proof
Ta tính $a^2(x, y, z) = (x + 1, y, z)$, và theo cùng cách đó, $b^2$ và $c^2$ là các phép tịnh tiến $e_2$ và $e_3$ theo hai vectơ đơn vị còn lại. Vậy $\Gamma$ chứa $L = \mathbb{Z}^3$. Hơn nữa $ab(x, y, z) = (-x + \frac12, -y, z - \frac12)$, nên $ab = e_3^{-1}c$. Do đó mỗi tích của hai trong số $a$, $b$, $c$ là phần tử thứ ba hoặc là $1$, sai khác một phần tử của $L$. Các phần quay là chéo với các phần tử $\pm 1$, nên chúng bảo toàn $L$. Vậy $\Gamma = L \cup La \cup Lb \cup Lc$. Một phần tử của $La$ thay đổi $x$ một lượng $s \in \frac12 + \mathbb{Z}$, nên nó không có điểm bất động. Điều này cũng đúng với $Lb$ và $y$, và với $Lc$ và $z$. Vậy $\Gamma$ tác động tự do. Nó rời rạc, và thương là ảnh của một hình lập phương, nên thương compact. Mọi phần quay có định thức $1$, nên thương định hướng được.

Theo @thm:shom-hurewicz, $H_1$ là abel hóa của $\Gamma$. Trong $\Gamma$ ta có $be_1b^{-1} = e_1^{-1}$, nên $2[e_1] = 0$ trong $H_1$. Theo cùng cách đó, $2[e_2] = 2[e_3] = 0$, bằng phép liên hợp bởi $a$. Vì $a^2 = e_1$, ta được $4[a] = 0$, và điều này cũng đúng với $b$ và $c$. Vậy các phần tử sinh của $H_1$ có cấp hữu hạn, $H_1$ hữu hạn và $b_1 = 0$.
:::

::: figure fig:scc-hantzsche-wendt {fig=g8-scc-hantzsche-wendt width=0.75}
Các trục của các phép xoắn vít $a$, $b$, $c$ trong ô đơn vị $0 \le x, y, z \le 1$ của dàn. Trục của $a$ là đường thẳng $y = \frac14$, $z = 0$. Với $b$, trục là $x = 0$, $z = \frac14$, và với $c$, trục là $x = \frac14$, $y = 0$. Mỗi phép xoay một góc $180°$ và dời đi $\frac12$ dọc theo trục, như mũi tên cho thấy. Không có hai trục nào gặp nhau.
:::

Không vectơ nào của $\mathbb{R}^3$ trừ $0$ được cả ba phần quay cố định. Vậy ngoài trường $0$, không có trường vectơ song song nào trên đa tạp này, và mỗi đường cong đóng của nó có một bội là biên.

## Không gian các xuyến phẳng

Theo @prop:rmet-flat-tori, các xuyến phẳng sai khác phép đẳng cự là các dàn sai khác $O(n)$. Với số chiều $2$, các lớp này tạo thành một bức tranh. Cho $T$ là một xuyến phẳng có định hướng, có diện tích $1$. Ta viết dàn của nó trong $\mathbb{C}$ và chọn một cơ sở $v_1, v_2$ với $v_2$ ở bên trái $v_1$. Số $z = v_2/v_1$ nằm trong nửa mặt phẳng trên $\operatorname{Im} z > 0$.

::: proposition prop:scc-flat-moduli (Các xuyến phẳng là các điểm)
1. Xét hai xuyến phẳng có định hướng, có diện tích $1$. Chúng đẳng cự với nhau bởi một ánh xạ bảo toàn định hướng khi và chỉ khi các số của chúng thỏa mãn $z' = \frac{pz + q}{rz + s}$ với các số nguyên nào đó có $ps - qr = 1$. Mỗi $z$ với $\operatorname{Im} z > 0$ đều xuất hiện.
2. Gọi $D$ là tập các $z$ với $\operatorname{Im} z > 0$, $|\operatorname{Re} z| \le \frac12$ và $|z| \ge 1$. Mỗi lớp có một điểm trong $D$. Hai điểm khác nhau $z, z' \in D$ nằm trong cùng một lớp khi và chỉ khi $z' = z \pm 1$, trên hai cạnh thẳng đứng, hoặc $z' = -\frac{1}{z}$, trên cung $|z| = 1$.
3. Nếu phép đẳng cự được phép đổi định hướng, thì $z$ và $-\bar{z}$ cũng cho cùng một xuyến.
:::

Vậy các lớp là các điểm của thương theo nhóm modula $SL(2, \mathbb{Z})$, và $D$ là một miền cơ bản của nhóm này (@fig:scc-moduli).

::: proof
*1.* Một cơ sở khác có cùng định hướng là $v_2' = pv_2 + qv_1$, $v_1' = rv_2 + sv_1$ với $ps - qr = 1$, và thương của nó là $\frac{pz + q}{rz + s}$. Một phép đẳng cự bảo toàn định hướng đến từ một phép quay biến dàn này thành dàn kia (@prop:rmet-flat-tori). Một phép quay nhân $v_1$ và $v_2$ với cùng một số và không làm thay đổi $z$. Ngược lại, dàn là $v_1(\mathbb{Z} + \mathbb{Z}z)$, và diện tích $1 = |v_1|^2\operatorname{Im} z$ xác định $|v_1|$. Vậy $z$ xác định dàn, sai khác một phép quay.

*2.* Cho $v_1$ là một vectơ ngắn nhất của dàn và khác $0$. Nó thuộc một cơ sở $v_1, v_2$ (@alg:rmet-lattice). Cộng một bội của $v_1$ vào $v_2$ sao cho $|\operatorname{Re} z| \le \frac12$. Khi đó $|z| = |v_2|/|v_1| \ge 1$, nên $z \in D$.

Bây giờ cho $z \in D$ và cho $m$, $l$ là các số nguyên không cùng bằng $0$. Khi đó
$$ |m + lz|^2 = m^2 + 2ml\operatorname{Re} z + l^2|z|^2 \ge m^2 - |ml| + l^2 \ge 1 . $$ {#eq:scc-shortest}
Vậy $1$ là độ dài ngắn nhất trong $\Lambda_z = \mathbb{Z} + \mathbb{Z}z$. Nếu $z, z' \in D$ nằm trong cùng một lớp, thì $\Lambda_{z'} = w\Lambda_z$ với một $w \in \mathbb{C}$. So sánh các độ dài ngắn nhất cho $|w| = 1$, và so sánh các diện tích cho $\operatorname{Im} z' = \operatorname{Im} z$.

Nếu $w = \pm 1$, thì $\Lambda_z$ chứa $z'$, và vì có cùng phần ảo, $z' = z + m$. Cả hai nằm trong $D$, nên $m = 0$, hoặc $m = \pm 1$ và hai điểm nằm trên hai cạnh. Nếu $w \ne \pm 1$, thì $\Lambda_z$ chứa vectơ $w^{-1}$ có độ dài $1$, và $\Lambda_{z'}$ chứa $w$. Vậy cả hai có một vectơ ngắn nhất $m + lz$ với $l \ne 0$. Khi đó @eq:scc-shortest là một đẳng thức, và bước thứ nhất của nó cho $|z| = 1$, và cũng cho $|z'| = 1$. Vì các phần ảo bằng nhau, $z' = z$ hoặc $z' = -\bar{z} = -\frac1z$. Chiều ngược lại là phần 1 cho $z + 1$ và $-\frac{1}{z}$.

*3.* Ảnh qua gương của dàn có cơ sở $\bar{v}_1, -\bar{v}_2$ với định hướng đúng, nên số của nó là $-\bar{z}$.
:::

Cơ sở rút gọn của @eq:rmet-reduced cho điểm trong nửa bên phải $0 \le \operatorname{Re} z \le \frac12$ của $D$. Nửa này chứa đúng một điểm cho mỗi xuyến có diện tích $1$ không kể định hướng.

::: figure fig:scc-moduli {fig=g8-scc-moduli width=0.7}
Miền $D$. Các mũi tên cho thấy các cạnh được dán như thế nào: bởi $z \mapsto z + 1$, và trên cung bởi $z \mapsto -\frac{1}{z}$. Điểm $i$ là xuyến vuông, và $e^{i\pi/3}$ là xuyến lục giác, với điểm đi cặp với nó là $e^{2\pi i/3}$. Điểm $0.4 + 1.8i$ là xuyến của Mục 10.9. Các xuyến ở rất cao trong $D$ có một đường trắc địa đóng ngắn. Các đường đứt nét là các ảnh của các cạnh.
:::

::: check chk:scc-flat
1. Tìm $a$ và $b$ cho chai Klein của @ex:chad-flat-manifolds, và diện tích của nó.
2. Những dàn nào ứng với các điểm của $D$ trên trục ảo?
3. Một xuyến phẳng có diện tích $1$ có một đường trắc địa đóng ngắn nhất với độ dài $\frac12$. Tìm $\operatorname{Im} z$ của điểm của nó trong $D$.
:::
