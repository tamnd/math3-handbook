---
title: Đạo hàm hiệp biến
source: content/G3-curves-and-surfaces/08-geodesics/01-geo-covariant.md
source_hash: "f7cc2eab"
translator: agent
reviewed_by: ""
---

Một trường vectơ dọc theo một đường cong trong mặt phẳng là song song khi nó không đổi, tức là khi đạo hàm của nó bằng không. Trên một mặt, một trường tiếp xúc không thể không đổi trong không gian, trừ khi các mặt phẳng tiếp xúc dọc theo đường cong trùng nhau. Đạo hàm của một trường tiếp xúc có một phần theo pháp tuyến, sinh ra từ sự uốn cong của mặt trong không gian, và một phần tiếp xúc. Một con bọ trên mặt chỉ thấy phần tiếp xúc. Ta chứng minh rằng phần này là nội tại, và ta dùng nó để nói khi nào một trường tiếp xúc không quay.

Trong chương này $S$ là một mặt chính quy, và mọi đường cong và mọi trường đều trơn, trừ khi ta nói rằng chúng trơn từng khúc. Với một đường cong $\boldsymbol{\alpha} \colon I \to S$, một trường tiếp xúc dọc theo $\boldsymbol{\alpha}$ là một ánh xạ trơn $\mathbf{w} \colon I \to \mathbb{R}^3$ với $\mathbf{w}(t) \in T_{\boldsymbol{\alpha}(t)}S$ với mọi $t$. Vận tốc $\boldsymbol{\alpha}'$ là một ví dụ.

## Phần tiếp xúc của đạo hàm

::: definition def:geo-covariant-derivative (Đạo hàm hiệp biến)
Cho $\mathbf{w}$ là một trường tiếp xúc dọc theo một đường cong $\boldsymbol{\alpha} \colon I \to S$, và cho $\mathbf{N}$ là một pháp tuyến đơn vị của $S$ tại các điểm của $\boldsymbol{\alpha}$. **Đạo hàm hiệp biến** của $\mathbf{w}$ là hình chiếu vuông góc của $\mathbf{w}'(t)$ lên $T_{\boldsymbol{\alpha}(t)}S$,
$$ \frac{D\mathbf{w}}{dt} = \mathbf{w}' - \langle \mathbf{w}', \mathbf{N} \rangle \, \mathbf{N} . $$ {#eq:geo-covariant}
:::

::: lean def:geo-covariant-derivative
:::

Hình chiếu không phụ thuộc vào dấu của $\mathbf{N}$, nên ta không cần một hướng của $S$. Trên một mặt phẳng, pháp tuyến không đổi và $\langle \mathbf{w}, \mathbf{N} \rangle = 0$, nên $\langle \mathbf{w}', \mathbf{N} \rangle = 0$ và $D\mathbf{w}/dt = \mathbf{w}'$. Trên một mặt cong hai đại lượng này khác nhau. Dọc theo xích đạo $\boldsymbol{\alpha}(t) = (\cos t, \sin t, 0)$ của mặt cầu đơn vị, vận tốc có đạo hàm $\boldsymbol{\alpha}'' = -\boldsymbol{\alpha}$, là một vectơ pháp tuyến, nên $D\boldsymbol{\alpha}'/dt = \mathbf{0}$. Nhìn từ mặt cầu, xích đạo không rẽ, dù nó rẽ trong không gian.

Định nghĩa dùng pháp tuyến, một đối tượng ngoại tại. Định lý tiếp theo cho thấy kết quả chỉ phụ thuộc vào $E$, $F$, $G$.

::: theorem thm:geo-covariant-intrinsic (Đạo hàm hiệp biến trong một bản đồ)
Cho $\mathbf{x}$ là một bản đồ, cho $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$, và cho $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ là một trường tiếp xúc dọc theo $\boldsymbol{\alpha}$, với $a$, $b$ là các hàm trơn của $t$. Khi đó
$$ \begin{aligned} \frac{D\mathbf{w}}{dt} &= \big( a' + \Gamma^1_{11}\,a u' + \Gamma^1_{12}\,(a v' + b u') + \Gamma^1_{22}\,b v' \big)\,\mathbf{x}_u \\ &\quad + \big( b' + \Gamma^2_{11}\,a u' + \Gamma^2_{12}\,(a v' + b u') + \Gamma^2_{22}\,b v' \big)\,\mathbf{x}_v , \end{aligned} $$ {#eq:geo-covariant-chart}
với các ký hiệu Christoffel tại $(u(t), v(t))$. Vậy $D\mathbf{w}/dt$ chỉ phụ thuộc vào đường cong, vào $a$, $b$, và vào $E$, $F$, $G$ cùng các đạo hàm cấp một của chúng.
:::

::: proof
Theo quy tắc dây chuyền, $(\mathbf{x}_u)' = u'\,\mathbf{x}_{uu} + v'\,\mathbf{x}_{uv}$ và $(\mathbf{x}_v)' = u'\,\mathbf{x}_{uv} + v'\,\mathbf{x}_{vv}$. Vậy
$$ \mathbf{w}' = a'\,\mathbf{x}_u + b'\,\mathbf{x}_v + a u'\,\mathbf{x}_{uu} + (a v' + b u')\,\mathbf{x}_{uv} + b v'\,\mathbf{x}_{vv} . $$
Thay các đạo hàm cấp hai bằng @eq:egr-frame. Các số hạng chứa $\mathbf{N}$ là phần pháp tuyến của $\mathbf{w}'$, và phép chiếu bỏ chúng đi. Các số hạng còn lại là @eq:geo-covariant-chart. Các ký hiệu chỉ phụ thuộc vào $E$, $F$, $G$ và các đạo hàm cấp một của chúng, theo @prop:egr-christoffel-formulas.
:::

::: lean thm:geo-covariant-intrinsic
:::

Với ký hiệu chỉ số của Chương 7, viết $x^1 = u$, $x^2 = v$ và $\mathbf{w} = w^1\mathbf{x}_u + w^2\mathbf{x}_v$. Khi đó @eq:geo-covariant-chart có dạng
$$ \Big( \frac{D\mathbf{w}}{dt} \Big)^k = (w^k)' + \sum_{i, j = 1}^{2} \Gamma^k_{ij}\,(x^i)'\,w^j , \qquad k = 1, 2 . $$ {#eq:geo-covariant-index}
Với một mặt trừu tượng (@def:egr-abstract-metric) không có pháp tuyến, và ta lấy @eq:geo-covariant-index làm định nghĩa của đạo hàm hiệp biến của một trường $(w^1, w^2)$ dọc theo một đường cong $(u(t), v(t))$ trong $U$.

Cho $\boldsymbol{\varphi}$ là một phép đẳng cự địa phương và cho $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$. Hai bản đồ có cùng các ký hiệu Christoffel. Một trường $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ dọc theo $\boldsymbol{\alpha}$ được chuyển thành trường $d\boldsymbol{\varphi}(\mathbf{w}) = a\,\bar{\mathbf{x}}_u + b\,\bar{\mathbf{x}}_v$ dọc theo $\boldsymbol{\varphi} \circ \boldsymbol{\alpha}$, với cùng $a$ và $b$. Vậy @eq:geo-covariant-chart cho
$$ \frac{D}{dt}\, d\boldsymbol{\varphi}(\mathbf{w}) = d\boldsymbol{\varphi}\Big( \frac{D\mathbf{w}}{dt} \Big) . $$ {#eq:geo-covariant-isometry}
Một phép đẳng cự địa phương giữ nguyên đạo hàm hiệp biến, như mọi đại lượng nội tại.

Đạo hàm hiệp biến tuân theo các quy tắc của đạo hàm thông thường.

::: proposition prop:geo-covariant-rules (Các quy tắc của đạo hàm hiệp biến)
Cho $\mathbf{v}$ và $\mathbf{w}$ là các trường tiếp xúc dọc theo $\boldsymbol{\alpha}$, và cho $f$ là một hàm trơn trên $I$. Khi đó
$$ \frac{D(\mathbf{v} + \mathbf{w})}{dt} = \frac{D\mathbf{v}}{dt} + \frac{D\mathbf{w}}{dt} , \qquad \frac{D(f\mathbf{w})}{dt} = f'\,\mathbf{w} + f\,\frac{D\mathbf{w}}{dt} , \qquad \frac{d}{dt} \langle \mathbf{v}, \mathbf{w} \rangle = \Big\langle \frac{D\mathbf{v}}{dt}, \mathbf{w} \Big\rangle + \Big\langle \mathbf{v}, \frac{D\mathbf{w}}{dt} \Big\rangle . $$ {#eq:geo-covariant-rules}
:::

::: proof
Phép chiếu lên $T_{\boldsymbol{\alpha}(t)}S$ là tuyến tính, nên quy tắc thứ nhất suy ra từ $(\mathbf{v} + \mathbf{w})' = \mathbf{v}' + \mathbf{w}'$. Quy tắc thứ hai suy ra từ $(f\mathbf{w})' = f'\mathbf{w} + f\mathbf{w}'$, vì $f'\mathbf{w}$ là tiếp xúc. Với quy tắc thứ ba, $\langle \mathbf{v}, \mathbf{w} \rangle' = \langle \mathbf{v}', \mathbf{w} \rangle + \langle \mathbf{v}, \mathbf{w}' \rangle$. Vectơ $\mathbf{w}$ là tiếp xúc, nên $\langle \mathbf{v}', \mathbf{w} \rangle = \langle D\mathbf{v}/dt, \mathbf{w} \rangle$, và tương tự $\langle \mathbf{v}, \mathbf{w}' \rangle = \langle \mathbf{v}, D\mathbf{w}/dt \rangle$.
:::

::: lean prop:geo-covariant-rules
:::

## Trường song song và vận chuyển song song

::: definition def:geo-parallel-field (Trường song song)
Một trường tiếp xúc $\mathbf{w}$ dọc theo $\boldsymbol{\alpha}$ là một **trường song song**, hay là song song, nếu $D\mathbf{w}/dt = \mathbf{0}$ tại mọi $t$.
:::

::: lean def:geo-parallel-field
:::

Một trường song song chỉ thay đổi theo phương pháp tuyến, nên một con bọ trên mặt thấy nó không đổi. Trên một mặt phẳng, các trường song song là các trường không đổi. Vận tốc của xích đạo của mặt cầu là song song dọc theo xích đạo. Theo @eq:geo-covariant-chart, một trường $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$ là song song khi và chỉ khi
$$ \begin{aligned} a' &= -\Gamma^1_{11}\,a u' - \Gamma^1_{12}\,(a v' + b u') - \Gamma^1_{22}\,b v' , \\ b' &= -\Gamma^2_{11}\,a u' - \Gamma^2_{12}\,(a v' + b u') - \Gamma^2_{22}\,b v' . \end{aligned} $$ {#eq:geo-transport-system}
Với một đường cong cho trước, đây là một hệ tuyến tính cho $(a, b)$, với các hệ số là hàm trơn của $t$.

::: proposition prop:geo-transport-exists (Trường song song tồn tại)
Cho $\boldsymbol{\alpha} \colon [t_0, t_1] \to S$ là một đường cong và $\mathbf{w}_0 \in T_{\boldsymbol{\alpha}(t_0)}S$. Có đúng một trường song song $\mathbf{w}$ dọc theo $\boldsymbol{\alpha}$ với $\mathbf{w}(t_0) = \mathbf{w}_0$.
:::

::: proof
Trước hết giả sử $\boldsymbol{\alpha}$ nằm trong ảnh của một bản đồ. Khi đó @eq:geo-transport-system là một hệ tuyến tính trên $[t_0, t_1]$, và @thm:scv-linear-ode cho đúng một nghiệm có giá trị đã cho tại $t_0$. Trong trường hợp tổng quát, $[t_0, t_1]$ là compact, nên có các điểm $t_0 = s_0 < s_1 < \dots < s_m = t_1$ sao cho mỗi $\boldsymbol{\alpha}([s_{i-1}, s_i])$ nằm trong ảnh của một bản đồ. Giải trên $[s_0, s_1]$, rồi trên $[s_1, s_2]$ từ giá trị tại $s_1$, và cứ thế. Điều kiện $D\mathbf{w}/dt = \mathbf{0}$ không phụ thuộc vào bản đồ, nên các nghiệm trùng nhau ở nơi hai bản đồ chồng lên nhau, và trường nhận được là trơn và duy nhất.
:::

::: definition def:geo-parallel-transport (Vận chuyển song song)
Cho $\boldsymbol{\alpha} \colon [t_0, t_1] \to S$ là một đường cong từ $\mathbf{p} = \boldsymbol{\alpha}(t_0)$ đến $\mathbf{q} = \boldsymbol{\alpha}(t_1)$. Ánh xạ $P_{\boldsymbol{\alpha}} \colon T_{\mathbf{p}}S \to T_{\mathbf{q}}S$ biến $\mathbf{w}_0$ thành $\mathbf{w}(t_1)$, trong đó $\mathbf{w}$ là trường song song với $\mathbf{w}(t_0) = \mathbf{w}_0$, được gọi là **vận chuyển song song** dọc theo $\boldsymbol{\alpha}$. Với một đường cong trơn từng khúc, ta vận chuyển lần lượt dọc theo từng khúc trơn.
:::

::: lean def:geo-parallel-transport
:::

::: theorem thm:geo-transport-isometry (Phép vận chuyển giữ nguyên tích vô hướng)
Phép vận chuyển song song $P_{\boldsymbol{\alpha}}$ là một phép đẳng cự tuyến tính từ $T_{\mathbf{p}}S$ lên $T_{\mathbf{q}}S$.
:::

::: proof
Nếu $\mathbf{v}$ và $\mathbf{w}$ song song thì $c\mathbf{v} + \mathbf{w}$ cũng song song với mỗi số $c$, theo @eq:geo-covariant-rules. Theo tính duy nhất, nó là trường song song có giá trị ban đầu $c\mathbf{v}_0 + \mathbf{w}_0$, nên $P_{\boldsymbol{\alpha}}$ là tuyến tính. Theo quy tắc thứ ba của @eq:geo-covariant-rules, $\langle \mathbf{v}, \mathbf{w} \rangle' = 0$, nên $\langle \mathbf{v}(t_1), \mathbf{w}(t_1) \rangle = \langle \mathbf{v}_0, \mathbf{w}_0 \rangle$. Một ánh xạ tuyến tính giữ nguyên tích vô hướng là đơn ánh, và $T_{\mathbf{p}}S$ và $T_{\mathbf{q}}S$ có cùng số chiều, nên $P_{\boldsymbol{\alpha}}$ là toàn ánh.
:::

::: lean thm:geo-transport-isometry
:::

Vậy một trường song song giữ nguyên độ dài của nó, và hai trường song song giữ nguyên góc giữa chúng. Trên một mặt phẳng, phép vận chuyển dọc theo mọi đường cong từ $\mathbf{p}$ đến $\mathbf{q}$ là ánh xạ đồng nhất. Trên một mặt cong, phép vận chuyển phụ thuộc vào đường cong, và phép vận chuyển quanh một đường cong đóng có thể làm quay một vectơ.

## Vận chuyển quanh một vĩ tuyến

::: example ex:geo-transport-latitude (Quanh một vĩ tuyến)
Lấy bản đồ $\mathbf{x}(u, v) = (\cos v\cos u, \cos v\sin u, \sin v)$ của mặt cầu đơn vị, với kinh độ $u$ và vĩ độ $v$. Đây là bản đồ của một mặt tròn xoay với $\varphi = \cos v$, nên theo @ex:egr-revolution các ký hiệu khác không là $\Gamma^1_{12} = -\tan v$ và $\Gamma^2_{11} = \sin v\cos v$. Cho $0 < v_0 < \pi/2$, và cho $\boldsymbol{\alpha}(t) = \mathbf{x}(t, v_0)$ với $0 \le t \le 2\pi$. Khi đó $u' = 1$ và $v' = 0$, và @eq:geo-transport-system trở thành
$$ a' = \tan v_0 \, b , \qquad b' = -\sin v_0\cos v_0 \, a . $$
Các vectơ $\mathbf{e}_1 = \mathbf{x}_u/\cos v_0$ và $\mathbf{e}_2 = \mathbf{x}_v$ là một cơ sở trực chuẩn của mặt phẳng tiếp xúc dọc theo $\boldsymbol{\alpha}$, và $\mathbf{w} = A\,\mathbf{e}_1 + B\,\mathbf{e}_2$ với $A = a\cos v_0$ và $B = b$. Với $s = \sin v_0$ hệ trở thành $A' = sB$, $B' = -sA$, nên
$$ \begin{pmatrix} A(t) \\ B(t) \end{pmatrix} = \begin{pmatrix} \cos st & \sin st \\ -\sin st & \cos st \end{pmatrix} \begin{pmatrix} A(0) \\ B(0) \end{pmatrix} . $$ {#eq:geo-latitude-rotation}
Trường quay với tốc độ không đổi $s$ so với cơ sở $\mathbf{e}_1$, $\mathbf{e}_2$, và chính cơ sở này trở về vị trí ban đầu sau một vòng. Sau một vòng, vectơ đã quay một góc $-2\pi\sin v_0$. Trên xích đạo nó không quay, và gần cực nó quay gần trọn một vòng.
:::

Một mặt nón giải thích góc này. Cho $C$ là mặt nón tiếp xúc với mặt cầu dọc theo đường tròn, có đỉnh nằm trên trục ở độ cao $1/\sin v_0$. Dọc theo đường tròn, mặt nón và mặt cầu có cùng các mặt phẳng tiếp xúc. Đạo hàm hiệp biến của một trường dọc theo đường tròn chỉ dùng trường đó và các mặt phẳng tiếp xúc này. Vậy một trường dọc theo đường tròn là song song trên mặt cầu khi và chỉ khi nó song song trên mặt nón. Khoảng cách từ đỉnh đến đường tròn dọc theo mặt nón là $\cos v_0/\sin v_0$, và đường tròn có độ dài $2\pi\cos v_0$. Vậy mặt nón, khi cắt dọc theo một đường từ đỉnh và trải phẳng ra, là một hình quạt của mặt phẳng với bán kính $\cot v_0$ và góc $2\pi\cos v_0/\cot v_0 = 2\pi\sin v_0$ (@exr:ffm-cone). Việc trải phẳng là một phép đẳng cự địa phương, nên theo @eq:geo-covariant-isometry nó biến các trường song song trên mặt nón thành các trường song song trong mặt phẳng, tức là các trường không đổi. @fig:geo-transport-latitude cho thấy trường không đổi trên hình quạt. Khi ta cuộn hình quạt lại, hai cạnh của nó gặp nhau, và hướng về phía đỉnh ở cuối khác hướng ở đầu đúng bằng góc của hình quạt.

::: figure fig:geo-transport-latitude {fig=g3-geo-transport-latitude width=1.0}
Trái: một vectơ của mặt cầu đơn vị được vận chuyển song song quanh vĩ tuyến $v_0 = 0.6$, vẽ tại mười hai điểm, và mặt nón tiếp xúc với mặt cầu dọc theo đường tròn. Vectơ ở cuối khác vectơ ở đầu một góc $2\pi\sin v_0$. Phải: mặt nón trải phẳng thành một hình quạt bán kính $\cot v_0$ và góc $2\pi\sin v_0$, trên đó trường song song là không đổi. Máy tính giải @eq:geo-transport-system bằng phương pháp Runge-Kutta của @alg:geo-transport và kiểm tra @eq:geo-latitude-rotation đến sai số $10^{-9}$.
:::

Diện tích của chỏm cầu phía trên đường tròn là $2\pi(1 - \sin v_0)$. Sai khác một bội của $2\pi$, góc $-2\pi\sin v_0$ của phép vận chuyển bằng diện tích này, tức là tích phân của $K = 1$ trên chỏm cầu. Đây không phải là sự trùng hợp. Chương 9 chứng minh rằng góc mà phép vận chuyển quanh biên của một miền nhỏ làm quay một vectơ bằng tích phân của $K$ trên miền đó.

::: check chk:geo-covariant
1. Cho $\mathbf{w}$ là một trường tiếp xúc dọc theo một đường cong trong mặt phẳng $xy$. Chứng minh rằng $D\mathbf{w}/dt = \mathbf{w}'$.
2. Trường $\mathbf{x}_v$ có song song dọc theo xích đạo $v = 0$ của bản đồ mặt cầu trong @ex:geo-transport-latitude không? Nó có song song dọc theo đường tròn $v = \pi/4$ không?
3. Ở vĩ độ nào thì phép vận chuyển một vòng quanh đường tròn biến mỗi vectơ thành vectơ đối của nó?
:::
