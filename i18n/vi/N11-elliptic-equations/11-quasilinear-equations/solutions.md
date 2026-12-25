---
title: "Lời giải"
source: content/N11-elliptic-equations/11-quasilinear-equations/solutions.md
source_hash: "2ede0944"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eql-opening
1. Ta chia mọi độ dài cho $2$ cm. Khi đó các bán kính là $1$ và $3$, và độ cao lớn nhất là $2 \operatorname{arcosh} 3 = 3.525$ cm.
2. Một màng với $c < 0$ võng xuống dưới: đó là $-u$ với một màng $u$ có $c > 0$. Ta đã yêu cầu $h > 0$.
3. Từ $|u'(1)| = \frac{c}{\sqrt{1 - c^2}} = 1$ ta được $c = \frac{1}{\sqrt2}$.
4. Với $u = xy$, vế trái bằng $-2xy$, nên đây không phải là nghiệm. Với $u = \arctan \frac yx$ và $r^2 = x^2 + y^2$, ta có $u_x = - \frac{y}{r^2}$, $u_y = \frac{x}{r^2}$, $u_{xx} = -u_{yy} = \frac{2xy}{r^4}$ và $u_{xy} = \frac{y^2 - x^2}{r^4}$. Vế trái bằng $\frac{2xy}{r^8} \big( x^2 - y^2 + y^2 - x^2 \big) = 0$. Vậy đây là một nghiệm. Đồ thị của nó là một cầu thang xoắn ốc, một phần của một *mặt helicoid*.
:::

::: answer chk:eql-comparison
1. Ta viết phương trình dưới dạng $|\nabla u|^2 \Delta u - \sum \partial_i u \, \partial_j u \, \partial_{ij} u = - \Delta u$. Khi đó, với $tu$, vế trái của phương trình màng nhân với $W^2$ bằng $t \, (1 - t^2) \, \Delta u$. Vậy $t = 0$ và $t = \pm 1$ luôn dùng được, còn các $t$ khác chỉ dùng được nếu $u$ cũng điều hòa. Hàm $\arctan \frac yx$ và các hàm afin là những trường hợp như thế.
2. $L = - \Delta$, vì các đạo hàm của $a_{ij}$ bằng $0$.
3. Các số $b_k$ chứa các đạo hàm cấp hai của $v$, và các đạo hàm này có thể không bị chặn ở gần $\partial U$. Nếu các gradient không bị chặn ở đó, thì $L$ cũng không eliptic đều trong $U$.
4. Không, theo phần 2 của @thm:eql-comparison.
:::

::: answer chk:eql-leray-schauder
1. Điều kiện về cận. Phương trình $x = t(x + 1)$ có nghiệm $\frac{t}{1 - t}$, và nghiệm này không bị chặn khi $t \to 1$. Ánh xạ liên tục, và trên đường thẳng, các tập bị chặn là compact tương đối.
2. Nếu $x = tT(x)$, thì $\lVert x \rVert \le \sup \lVert T \rVert$. Đây là cận cần tìm.
3. Trong trường hợp thứ hai, chứng minh tìm được một nghiệm với $\lVert x \rVert = R$. Với $R = M$, điều này không mâu thuẫn.
4. Trong các định lý cho bài toán tuyến tính, tức là @thm:esc-solvability và @thm:esc-higher, và trong định lý nhúng.
:::

::: answer chk:eql-boundary-gradient
1. $K = |\nabla g|$, với $l^+ = l^- = g$.
2. Không. Tại trung điểm của một cạnh thẳng, một hình cầu chứa tập đó và có điểm này trên biên phải tiếp xúc với cạnh. Nhưng khi đó nó không chứa phần còn lại của cạnh. Với nửa đĩa, điều này xảy ra tại đường kính.
3. Phần thứ nhất là định nghĩa tại một điểm $x_0$ bất kỳ. Gọi $\nu$ là vectơ pháp tuyến hướng ra ngoài tại $x_0$ của hình cầu bán kính $R$. Với $R' > R$, hình cầu tâm $x_0 - R' \nu$ bán kính $R'$ chứa hình cầu này và có $x_0$ trên biên.
4. Không. Tại $x_0 = (0, 1)$ hàm này có một điểm góc, và không có hàm afin nào với cùng giá trị tại $x_0$ nằm phía trên nó trên đường tròn (@exr:eql-slope-circle).
:::

::: answer chk:eql-interior-gradient
1. $x \in V$, vì $x + \tau = y \in U$.
2. Bản tịnh tiến $u_\tau$ là nghiệm của một phương trình với các hệ số $a_{ij}(z + \tau, \nabla u_\tau)$, nên ta không thể so sánh nó với $u$.
3. $\nabla g = x + e_1$ và $D^2 g = I$, nên $K = 2 + 1 = 3$. Trên mặt cầu $g = \frac12 + x_1$. Hàm afin này là nghiệm, và độ dốc của nó là $1$. Các giá trị của $g$ bên trong $U$ có ảnh hưởng đến $K$, và ta được phép chọn chúng.
4. Có. Các bản tịnh tiến của một nghiệm cũng là nghiệm. Với $m \ge 0$, hàm $u + m$ thỏa mãn $Q(u + m) + (u + m) = m \ge 0$, và toán tử tuyến tính trong @eq:eql-linearized có thêm số hạng $w$, nhưng nguyên lý cực đại vẫn đúng với nó. Vậy từ $u_\tau \le u + K |\tau|$ trên $\partial V$ ta lại suy ra điều tương tự trong $V$.
:::

::: answer chk:eql-gradient-holder
1. Các ước lượng này cần chuẩn Hölder của các hệ số $D^2 G(\nabla u)$. Để có chuẩn này, ta cần một cận cho chuẩn Hölder của $\nabla u$, và đó là điều ta đang tìm.
2. Để có các số $a_0$ và $a_1$, để chặn $v$ trong @thm:edg-holder, để chặn $P$, $F_k$ và $z$, và cho các điểm ở cách xa nhau.
3. $\partial_n w$ không bằng $0$ trên phần biên phẳng. Hàm có được nhờ phép phản xạ lẻ sẽ có một bước nhảy ở đó.
4. Đặt $v = \partial_k u$. Hàm này là nghiệm của @eq:eql-derivative trong mỗi hình cầu $B_R$, và $|v| \le K$. Theo @eq:edg-holder, $|v(x) - v(y)| \le CK \big( \frac{|x - y|}{R} \big)^\gamma$ với $C$ và $\gamma$ không phụ thuộc vào $R$. Khi $R \to \infty$, ta được $v(x) = v(y)$. Vậy $\nabla u$ là hằng.
:::

::: answer chk:eql-existence
1. Bước 2, tức là cận của độ dốc tại đường tròn trong.
2. Nói chung là không. Một nghiệm chỉ phụ thuộc vào $x_1$ là một hàm afin, nên điều này chỉ xảy ra nếu $g$ trùng với một hàm afin trên đường tròn.
3. Trường vectơ này có độ dài $1$, và divergence của nó bằng $0$ theo @eq:eql-minimal-surface. Trên đồ thị của $u$, nó là vectơ pháp tuyến đơn vị, nên thông lượng của nó qua đồ thị bằng $\mathcal{A}(u)$. Theo định lý divergence, thông lượng qua một mặt khác trong $U \times \mathbb{R}$ có cùng đường cong biên cũng bằng số này, và nó không vượt quá diện tích của mặt đó. Nếu mặt ra khỏi $U \times \mathbb{R}$, ta chiếu nó lên các điểm gần nhất của tập lồi $\bar U \times \mathbb{R}$. Phép chiếu này không làm tăng diện tích nào.
4. Không. Ở gần cạnh $x = \frac\pi2$ ta có $\tan^2 x \approx (\frac\pi2 - x)^{-2}$, và tích phân của hàm này bằng vô cực.
:::

::: answer chk:eql-nonconvex
1. Không. Sợi dây có điểm ở độ cao $1.8$, và số này lớn hơn $\operatorname{arcosh} 3 = 1.763$.
2. Tại điểm $x_1$ ta cần đạo hàm của $u$. Vậy $x_1$ phải nằm bên trong $U$, và $u$ không nhất thiết có đạo hàm khi $|x| = 1$.
3. $u = \frac{1}{|x|} - \frac1R$.
4. Các độ cong chính tại những điểm này là $\frac1{\varrho_2}$, và $- \frac{1}{\varrho_1 - \varrho_2}$ cho đường tròn quanh trục. Tổng của chúng không âm khi và chỉ khi $\varrho_1 - \varrho_2 \ge \varrho_2$. Tại các điểm khác, độ cong thứ hai lớn hơn.
:::

::: answer chk:eql-computing
1. Hàm afin thuộc $V_g$ và là hàm điều hòa rời rạc. Vậy $u_0$ là nghiệm, thay đổi đầu tiên bằng $0$, và cả hai thuật toán dừng.
2. Thừa số không vượt quá $\frac{100}{101}$, và $\big( \frac{100}{101} \big)^k = \frac1{10}$ khi $k = 231.4$. Vậy có thể cần tới $232$ bước.
3. Theo @eq:eql-area-falls, số này không bao giờ tăng, trên mỗi lưới và với mọi giá trị biên. Một lỗi trong ma trận hoặc trong vế phải thường làm cho tính chất này không còn đúng. Các giá trị biên sai thì không, nên chúng cần một phép thử khác.
4. Với $h \le \operatorname{arcosh} 2 = 1.317$. Khi đó màng tồn tại và liên tục trên $\bar U$, kể cả ở độ cao tới hạn.
:::

## Bài tập

::: solution exr:eql-constants
Đặt $r = |p|$. Ma trận $D^2 G(p)$ có các giá trị riêng $(1 + r^2)^{-3/2}$ và $(1 + r^2)^{-1/2}$ (@ex:edg-area). Với $r \le M$, các hằng số tốt nhất là $a_0 = (1 + M^2)^{-3/2}$ và $a_1 = 1$. Ma trận trong @eq:eql-minimal-surface-open có các giá trị riêng $\frac{1}{1 + r^2}$ và $1$, nên $a_0 = \frac{1}{1 + M^2}$ và $a_1 = 1$. Các tỉ số là $2.83$ và $2$ với $M = 1$, và là $31.6$ và $10$ với $M = 3$.

Ma trận thứ hai là $W \, D^2 G(\nabla u)$. Thừa số $W$ khác nhau tại các điểm khác nhau. Trong một phương trình dạng không divergence, ta được phép nhân với một thừa số như thế, nhưng trong $\operatorname{div}(A \nabla v) = 0$ thì không.
:::

::: solution exr:eql-linear
1. Các đạo hàm cấp hai của một hàm afin bằng $0$.
2. $\sum a_{ij} \, \partial_{ij} u = 0$ đúng với mỗi ma trận xác định dương $(a_{ij})$. Ta lấy $I + s B$ với một ma trận đối xứng $B$ và một số $s$ nhỏ, rồi trừ đi phương trình ứng với $I$. Vậy $\sum b_{ij} \, \partial_{ij} u = 0$ với mỗi ma trận đối xứng $B$, và $D^2 u = 0$. Vì $U$ liên thông, $u$ là một hàm afin.
3. Phương trình là $-a(u') \, u'' = 0$ với $a > 0$. Vậy $u'' = 0$, và $u$ là một hàm afin trên mỗi khoảng.
:::

::: solution exr:eql-height
1. $10 \operatorname{arcosh} 1.5 = 9.62$ cm.
2. $\operatorname{arcosh} R \ge 2$ có nghĩa là $R \ge \cosh 2 = 3.762$. Vòng kia cần có bán kính ít nhất là $37.63$ cm.
3. $h = \frac12 (\operatorname{arcosh} 4 - \operatorname{arcosh} 2) = 0.373$.
:::

::: solution exr:eql-shift
1. Không có cận, vì $x = \frac{t}{1 - t}$ không bị chặn. Không có điểm bất động.
2. Giả sử $x = t (1 - x^3)$. Nếu $x < 0$, thì vế phải không âm, và ta gặp mâu thuẫn. Vậy $x \ge 0$ và $x \le t \le 1$. Có một cận, và điểm bất động là nghiệm $0.682$ của $x + x^3 = 1$.
3. Với $0 < t \le \frac12$, các nghiệm của $tx^2 - x + t = 0$ là $\frac{1 \pm \sqrt{1 - 4t^2}}{2t}$. Một trong hai nghiệm tiến tới vô cực khi $t \to 0$. Không có cận. Cũng không có điểm bất động, vì $x^2 - x + 1 > 0$.
4. Với $t = \frac12$, mỗi $x$ là một nghiệm. Không có cận, nhưng $x = 0$ là một điểm bất động. Vậy cận là điều kiện đủ và không phải là điều kiện cần.
:::

::: solution exr:eql-annulus
Với $0 < h \le \operatorname{arcosh} R$, ta lấy số $c$ với $h(c) = h$ trong @eq:eql-height. Khi đó @eq:eql-catenoid là một màng. Nó trơn trong $U$ và liên tục trên $\bar U$, kể cả khi $c = 1$. Với $h < 0$, ta lấy $-u$, và với $h = 0$, ta lấy $u = 0$.

Giả sử $h > \operatorname{arcosh} R$ và $u$ là một màng. Theo @prop:eql-annulus, $u(x) \le \operatorname{arcosh} R - \operatorname{arcosh} |x|$ trong $U$. Khi $|x| \to 1$, từ đó ta được $h \le \operatorname{arcosh} R$, và điều này vô lý. Với $h < - \operatorname{arcosh} R$, ta dùng $-u$.

Theo @cor:eql-unique chỉ có một màng, nên đó là màng đối xứng tròn. Nếu sợi dây ngoài có độ cao $h$ và sợi dây trong có độ cao $0$, thì $u - h$ là một màng với các độ cao $0$ và $-h$. Điều kiện không thay đổi.
:::

::: solution exr:eql-no-comparison
1. $\Delta u = - \frac n2$ và $|\nabla u|^2 = \frac{|x|^2}{4}$, nên $u + |\nabla u|^2 = \frac n2 = - \Delta u$. Trên biên $|x|^2 = 2n$ và $u = 0$. Một nghiệm khác là $u = 0$.
2. Với hai nghiệm $u$ và $v$, hiệu $w = u - v$ thỏa mãn $-\Delta w - (\nabla u + \nabla v) \cdot \nabla w - w = 0$. Hệ số của $w$ là $-1$, và với một hệ số âm, nguyên lý cực đại có thể không đúng. Toán tử $Q$ trong @def:eql-quasilinear không chứa chính hàm $u$.
3. Bây giờ hệ số của $w$ là $+1$. Giả sử $-\Delta u + u - |\nabla u|^2 \le -\Delta v + v - |\nabla v|^2$ và $u \le v$ trên $\partial U$. Nếu $w$ có một giá trị lớn nhất dương, thì nó đạt được tại một điểm $x_1$ ở bên trong, với $\nabla w(x_1) = 0$ và $\Delta w(x_1) \le 0$. Nhưng tại đó $\Delta w \ge w > 0$.
:::

::: solution exr:eql-slope-circle
1. Lấy $x, y \in \partial U$. Từ hàm $l^+$ ứng với điểm $y$ ta được $g(x) - g(y) \le l^+(x) - l^+(y) \le K |x - y|$. Ta đổi vai trò của $x$ và $y$.
2. $\big| |x_1| - |y_1| \big| \le |x - y|$. Đặt $x_0 = (0, 1)$ và $l^+(x) = \beta_1 x_1 + \beta_2 (x_2 - 1)$. Tại điểm $x = (\sin s, \cos s)$, điều kiện trở thành $|\sin s| \le \beta_1 \sin s - \beta_2 (1 - \cos s)$. Ta chia cho $|s|$ và cho $s \to 0$ từ cả hai phía. Từ đó ta được $1 \le \beta_1$ và $1 \le - \beta_1$, và điều này vô lý.
3. Giả sử $x_0$ là một điểm bên trong đoạn thẳng. Trên đoạn thẳng, $l^+ - l^-$ là một hàm afin, không âm, và bằng $0$ tại $x_0$. Vậy nó bằng $0$ trên đoạn thẳng, và ở đó $g = l^+$. Trên một hình vuông, điều kiện chỉ đúng với các hàm afin trên mỗi cạnh. Vậy @prop:eql-boundary-gradient không giúp được gì cho phần lớn các dữ liệu trơn trên một hình vuông.
:::

::: solution exr:eql-scherk
Ở đây $u_{xy} = 0$, và phương trình là $\frac{f''}{1 + (f')^2} = - \frac{g''}{1 + (g')^2}$. Vế trái chỉ phụ thuộc vào $x$ và vế phải chỉ phụ thuộc vào $y$, nên cả hai bằng một hằng số $a$. Với $a = 0$, hàm $u$ là một hàm afin. Với $a \ne 0$, ta có $(\arctan f')' = a$, nên $f' = \tan(ax + b)$ và $g' = - \tan(ay + b')$. Do đó
$$ u(x, y) = \frac1a \log \frac{\cos(ay + b')}{\cos(ax + b)} + b'' . $$
Hàm này tồn tại trên hình vuông mở cạnh $\frac{\pi}{|a|}$, nơi cả hai cosin đều dương.

Với đĩa tâm $0$ bán kính $\varrho$, ta lấy $b = b' = b'' = 0$ và $a = \frac1\varrho \arctan s$. Khi đó $a \varrho < \frac\pi2$, và đĩa nằm trong hình vuông. Hàm $k(\tau) = \tan^2 (a \sqrt\tau)$ là một chuỗi lũy thừa theo $\tau$ với các hệ số không âm và $k(0) = 0$. Vậy nó lồi, và $|\nabla u|^2 = k(x^2) + k(y^2) \le k(x^2 + y^2) \le k(\varrho^2) = s^2$. Đẳng thức xảy ra tại $(\varrho, 0)$. Với một đĩa khác, ta dời tâm về $0$ nhờ các hằng số $b$ và $b'$.
:::

::: solution exr:eql-first-variation
Đặt $p = \nabla u + s \nabla \varphi$ và $W = \sqrt{1 + |p|^2}$. Hàm dưới dấu tích phân trơn theo $s$, với các đạo hàm bị chặn trên các khoảng bị chặn. Vậy ta được phép lấy đạo hàm dưới dấu tích phân.

1. $a'(s) = \int_U \frac{p \cdot \nabla \varphi}{W} \, dx$, nên $a'(0) = \int_U \frac{\nabla u \cdot \nabla \varphi}{\sqrt{1 + |\nabla u|^2}} \, dx$. Với $u \in C^2(U)$, số này bằng $- \int_U \varphi \, \operatorname{div} \frac{\nabla u}{\sqrt{1 + |\nabla u|^2}} \, dx$. Nếu nó bằng $0$ với mọi $\varphi$, thì @eq:eql-minimal-surface đúng.
2. $a''(s) = \int_U \frac{W^2 |\nabla \varphi|^2 - (p \cdot \nabla \varphi)^2}{W^3} \, dx$. Vì $(p \cdot \nabla \varphi)^2 \le |p|^2 |\nabla \varphi|^2$ và $W^2 - |p|^2 = 1$, tích phân này ít nhất là $\int_U \frac{|\nabla \varphi|^2}{W^3} \, dx$.
3. Theo công thức Taylor, $a(1) - a(0) = a'(0) + \frac12 a''(s)$ với một $s \in (0, 1)$ nào đó, và $a'(0) = 0$. Ở đó $|p| \le M + 1$, nên $W^{-3} \ge (1 + (M + 1)^2)^{-3/2}$.
:::

::: solution exr:eql-bounded-right
Cố định $\gamma \in (0, 1)$ và đặt $X = C^{1,\gamma}(\bar U)$. Với $v \in X$, gọi $Tv = u$ là nghiệm của $-\Delta u = f(\nabla v)$ với $u = 0$ trên $\partial U$. Vì $f$ trơn, $f(\nabla v) \in C^{0,\gamma}(\bar U)$ với một chuẩn có cận trên các tập bị chặn của $X$. Theo @thm:esc-solvability, $u$ tồn tại, và $T$ biến các tập bị chặn của $X$ thành các tập bị chặn của $C^{2,\gamma}(\bar U)$. Như trong chứng minh của @thm:eql-reduction, $T$ liên tục và biến các tập bị chặn thành các tập compact tương đối.

1. Giả sử $u = tTu$ với $t \in [0, 1]$. Khi đó $-\Delta u = t f(\nabla u)$ và $|t f(\nabla u)| \le 1$. Đặt $p = \frac{n}{1 - \gamma}$. Từ @thm:ecz-solvability ta được $\lVert u \rVert_{W^{2,p}(U)} \le C$, và từ @thm:esm-embedding ta được $\lVert u \rVert_X \le M$. Vậy $T$ có một điểm bất động.
2. Giả sử $u$ và $v$ là hai nghiệm và đặt $w = u - v$. Khi đó $-\Delta w = f(\nabla u) - f(\nabla v) = b \cdot \nabla w$ với $b = \int_0^1 \nabla f(\nabla v + s \nabla w) \, ds$. Hàm $b$ bị chặn. Áp dụng @thm:emx-weak cho $w$ và $-w$, ta được $w = 0$.
3. Giả sử $u = tTu$ và đặt $m = \max |\nabla u|$. Khi đó $|t f(\nabla u)| \le C_0 (1 + m)^\beta$. Như trong phần 1, $m \le \lVert u \rVert_X \le C (1 + m)^\beta$. Với $\beta < 1$, điều này chặn $m$, và do đó chặn $\lVert u \rVert_X$.

Với $\beta = 1$, lập luận này cần $C < 1$. Độ tăng $|p|^2$ trong @ex:eql-one-dimension nằm rất xa ngoài phạm vi của nó.
:::

::: solution exr:eql-one-plus
1. $\Delta w = e^u (\Delta u + |\nabla u|^2) = - w$. Vậy $-\Delta w = w$ trong $U$ và $w = 1$ trên $\partial U$, với $w > 0$.
2. Giả sử $u \in C^2(\bar U)$ là một nghiệm, và gọi $\varphi_1 > 0$ là hàm riêng chính. Theo công thức Green,
$$ \int_U w \varphi_1 \, dx = - \int_U \varphi_1 \Delta w \, dx = \lambda_1 \int_U w \varphi_1 \, dx + \int_{\partial U} \partial_\nu \varphi_1 \, dS . $$
Theo @lem:emx-hopf, $\partial_\nu \varphi_1 < 0$, nên $(\lambda_1 - 1) \int w \varphi_1 \, dx > 0$ và $\lambda_1 > 1$. Bây giờ giả sử $\lambda_1 > 1$. Ta tìm $w = 1 + z$, nên $-\Delta z - z = 1$ trong $U$ và $z = 0$ trên $\partial U$. Vì $1$ nhỏ hơn mọi trị riêng, @thm:ewk-fredholm cho một nghiệm $z \in H_0^1(U)$, và nghiệm này trơn trên $\bar U$ theo @cor:edq-smooth. Ta lấy hàm thử $z_- = \max(-z, 0)$ và được $-\int |\nabla z_-|^2 + \int z_-^2 = \int z_- \ge 0$. Nhưng $\int |\nabla z_-|^2 \ge \lambda_1 \int z_-^2$. Vậy $z_- = 0$ và $w \ge 1$. Hàm $u = \log w$ là một nghiệm.
3. $\lambda_1 = \frac{\pi^2}{R^2}$ trong $\mathbb{R}^3$, nên điều kiện là $R < \pi$. Hàm $\frac{\sin r}{r}$ thỏa mãn $-\Delta w = w$. Do đó $u = \log \frac{R \sin r}{r \sin R}$.
4. Với đĩa, $\lambda_1 = \frac{j_{0,1}^2}{R^2}$ với $j_{0,1} = 2.405$, nên $R < 2.405$. Với một khoảng độ dài $\ell$, ta có $\lambda_1 = \frac{\pi^2}{\ell^2}$ và $\ell < \pi$, như trong ví dụ.
:::

::: solution exr:eql-curvature
1. Đặt $\tau(s) = (- \sin s, \cos s)$. Khi đó $x(\theta) - x(0) = \int_0^\theta \varrho(s) \, \tau(s) \, ds$, và $\tau(s) \cdot e(\theta) = \sin(\theta - s)$. Vậy $(x(\theta) - x(0)) \cdot e(\theta) = \int_0^\theta \varrho(s) \sin(\theta - s) \, ds$.
2. Ta quay mặt phẳng sao cho điểm biên đã cho là $x(0)$, với $\nu = e(0)$. Đặt $z = x(0) - R e(0)$. Ta chứng minh $|x - z| \le R$ với $x \in U$. Điều này có nghĩa là $(x - z) \cdot e(\theta) \le R$ với mọi $\theta \in [-\pi, \pi]$. Với $\theta$ cố định, giá trị lớn nhất của $x \cdot e(\theta)$ trên tập lồi $\bar U$ đạt được tại $x(\theta)$. Với $0 \le \theta \le \pi$, ta có $\sin(\theta - s) \ge 0$ và $\varrho \le R$, nên
$$ (x(\theta) - z) \cdot e(\theta) = R \cos \theta + \int_0^\theta \varrho(s) \sin(\theta - s) \, ds \le R \cos \theta + R (1 - \cos \theta) = R . $$
Với $\theta < 0$, phép phản xạ $\theta \to -\theta$ cho cùng kết quả.
3. $K = \sup |\nabla g| + \frac{1}{\kappa_{\min}} \sup |D^2 g|$.
4. Độ cong của hình elip nhỏ nhất tại $(0, \pm b)$, với giá trị $\frac{b}{a^2}$. Vậy $R = \frac{a^2}{b}$. Đây là bán kính nhỏ nhất, vì một hình cầu chứa $U$ và tiếp xúc với nó tại $(0, b)$ không thể có độ cong lớn hơn ở đó. Với $a = 2$ và $b = 1$, ta có $R = 4$, $\sup |\nabla g| = 4$ và $|D^2 g| = 2$. Vậy $K = 12$. Với đĩa đơn vị, cận là $4$.
:::

::: solution exr:eql-interior-bound
Ta viết $u_i$, $u_{ij}$ cho các đạo hàm, và lấy tổng theo mọi chỉ số xuất hiện hai lần.

1. Ta lấy đạo hàm $\partial_k$ của $a_{ij} u_{ij} = 0$, nhân với $u_k$ và lấy tổng: $a_{ij} u_k u_{ijk} = - u_k (\partial_k a_{ij}) u_{ij}$. Từ $W W_i = u_k u_{ki}$ và $a_{ij} = \delta_{ij} - u_i u_j W^{-2}$, ta tính
$$ u_k (\partial_k a_{ij}) u_{ij} = - 2 |\nabla W|^2 + 2 W^{-2} (\nabla u \cdot \nabla W)^2 = - 2 a_{ij} W_i W_j . $$
Đạo hàm của $W W_i = u_k u_{ki}$ là $W W_{ij} + W_i W_j = u_{kj} u_{ki} + u_k u_{kij}$. Vậy
$$ W a_{ij} W_{ij} = a_{ij} u_{ki} u_{kj} - a_{ij} W_i W_j + 2 a_{ij} W_i W_j = a_{ij} u_{ki} u_{kj} + a_{ij} W_i W_j . $$
Đặt $\nu_k = \frac{u_k}{W}$. Khi đó $W_i = \nu_k u_{ki}$ và $|\nu| \le 1$. Áp dụng bất đẳng thức Cauchy-Schwarz cho tích trong $a_{ij} \xi_i \zeta_j$, ta được $a_{ij} W_i W_j \le a_{ij} u_{ki} u_{kj}$. Phần 1 được chứng minh.
2. Tại một điểm mà $\eta W$ có giá trị lớn nhất dương, ta có $\eta W_i = - W \eta_i$, và
$$ 0 \ge a_{ij} (\eta W)_{ij} = W a_{ij} \eta_{ij} + 2 a_{ij} \eta_i W_j + \eta \, a_{ij} W_{ij} \ge W a_{ij} \eta_{ij} - \frac{2 \eta}{W} a_{ij} W_i W_j + \frac{2 \eta}{W} a_{ij} W_i W_j . $$
Vậy $a_{ij} \eta_{ij} \le 0$.
3. Vì $\eta > 0$, ta cũng có $\varphi > 0$ ở gần điểm này, và $\eta_{ij} = \kappa e^{\kappa \varphi} (\varphi_{ij} + \kappa \varphi_i \varphi_j)$. Theo phần 2, $a_{ij} \varphi_{ij} + \kappa \, a_{ij} \varphi_i \varphi_j \le 0$. Vì $a_{ij} u_{ij} = 0$, ta có $a_{ij} \varphi_{ij} = - \frac{2}{R^2} \sum a_{ii} \ge - \frac{2n}{R^2}$. Ngoài ra, $\varphi_i = - \frac{2 x_i}{R^2} - \frac{u_i}{2 u_0}$ và $a_{ij} u_j = \frac{u_i}{W^2}$. Ta bỏ đi bình phương của số hạng thứ nhất và được
$$ a_{ij} \varphi_i \varphi_j \ge \frac{1}{4 u_0^2} \Big( 1 - \frac{1}{W^2} \Big) - \frac{2 |x| \, |\nabla u|}{u_0 R^2 W^2} \ge \frac{1}{4 u_0^2} \Big( 1 - \frac{1}{W^2} \Big) - \frac{2}{u_0 R W} . $$
Giả sử $W > W^*$. Khi đó số hạng thứ nhất ít nhất là $\frac{1}{8 u_0^2}$, và số hạng thứ hai không vượt quá $\frac{1}{16 u_0^2}$. Vậy $\frac{\kappa}{16 u_0^2} \le \frac{2n}{R^2}$, tức là $\kappa \le \frac{32 n u_0^2}{R^2}$. Điều này mâu thuẫn với cách chọn $\kappa$.
4. Trước hết giả sử $u$ thuộc lớp $C^3$ trên $\bar B_R$. Khi đó $\eta W$ liên tục trên $\bar B_R$ và bằng $0$ trên biên, và nó có một giá trị lớn nhất dương, vì $\varphi(0) = \frac12$. Do $u > 0$, ta có $\varphi \le 1$. Vậy
$$ (e^{\kappa/2} - 1) \, W(0) \le \max \eta W \le (e^\kappa - 1) \, W^* , $$
và ta chia cho $e^{\kappa/2} - 1$. Trong trường hợp tổng quát, ta dùng các hình cầu $B_{R'}$ với $R' < R$ và cho $R' \to R$. Với $s = \frac{u_0}{R}$, cận không vượt quá $2 e^{1/2} e^{16 n s^2} (\sqrt2 + 32 s)$, và $32 s \le 32 e^{s^2}$. Đây là @eq:eql-interior-bound với $C_2 = 16n + 1$.
:::

::: solution exr:eql-far-change
1. Lấy $\beta \in C^\infty(\mathbb{R})$ với $\beta(r) = 0$ khi $r \le K + 1$, $\beta'' > 0$ khi $K + 1 < r < K + 2$ và $\beta'' = 1$ khi $r \ge K + 2$. Đặt $H(p) = \beta(|p|)$. Các giá trị riêng của $D^2 H$ là $\beta''(|p|)$ và $\frac{\beta'(|p|)}{|p|}$. Với $|p| \ge K + 2$, chúng nằm giữa hai số dương, và ở mọi nơi chúng không âm. Lấy $\chi \in C_c^\infty(\mathbb{R}^n)$ với $\chi = 1$ khi $|p| \le K + 2$ và $\chi = 0$ khi $|p| \ge K + 3$, và đặt $\tilde G = \chi G + c H$ với $c > 0$. Với $|p| \le K + 2$, ta có $D^2 \tilde G \ge D^2 G$, và ma trận này có một cận dưới dương ở đó. Với $K + 2 \le |p| \le K + 3$, ma trận $D^2(\chi G)$ bị chặn, và với $c$ lớn, số hạng $c D^2 H$ lớn hơn. Với $|p| \ge K + 3$, ta có $\tilde G = cH$. Vậy $\tilde G$ thỏa mãn @eq:edg-convex, và $\tilde G = G$ khi $|p| \le K + 1$.
2. Đặt $I(v) = \int_U \tilde G(\nabla v) \, dx$, và gọi $m$ là cận dưới đúng của nó. Theo @eq:edg-convex và công thức Taylor, $I$ bị chặn dưới, và
$$ I \big( \tfrac{v + w}{2} \big) \le \tfrac12 I(v) + \tfrac12 I(w) - \frac{a_0}{8} \int_U |\nabla (v - w)|^2 \, dx . $$
Vế trái ít nhất là $m$. Vậy với một dãy mà $I(v_j) \to m$, các gradient lập thành một dãy Cauchy trong $L^2(U)$. Theo bất đẳng thức Poincaré, $v_j - g$ hội tụ trong $H_0^1(U)$. Tại giới hạn $u$, tích phân đạt giá trị nhỏ nhất, vì $\tilde G$ tăng không nhanh hơn $|p|^2$ và $I$ liên tục trên $H^1(U)$. Hàm $u$ là một nghiệm yếu của $\operatorname{div} \nabla \tilde G(\nabla u) = 0$. Theo @thm:edg-smooth, $u \in C^\infty(U)$.
3. Giả sử $l^+$ ứng với $x_0$. Ta có $0 \le (u - l^+)_+ \le (u - g)_+ + (g - l^+)_+$. Số hạng thứ nhất ở vế phải thuộc $H_0^1(U)$ theo @prop:esb-zero-rules. Số hạng thứ hai liên tục Lipschitz và bằng $0$ trên $\partial U$, nên nó thuộc $H_0^1(U)$ theo @prop:esb-zero-boundary. Do đó $\varphi = (u - l^+)_+ \in H_0^1(U)$. Cả $u$ và $l^+$ đều là nghiệm yếu. Ta lấy hiệu của hai phương trình với hàm thử $\varphi$:
$$ 0 = \int_U \big( \nabla \tilde G(\nabla u) - \nabla \tilde G(\nabla l^+) \big) \cdot \nabla \varphi \, dx \ge a_0 \int_U |\nabla \varphi|^2 \, dx . $$
Vậy $\varphi = 0$ và $u \le l^+$. Tương tự, $u \ge l^-$. Đây là điều phải chứng minh.
4. Theo phần 3, $u$ liên tục trên $\bar U$ với $u = g$ trên $\partial U$. Lấy $\tau \ne 0$, và đặt $V = \{ z \in U : z + \tau \in U \}$ và $u_\tau(z) = u(z + \tau)$. Như trong chứng minh của @prop:eql-gradient-maximum, $u_\tau \le u + K |\tau|$ trên $\partial V$. Cả hai hàm đều là nghiệm trơn trong $V$ và liên tục trên $\bar V$. Vậy theo @thm:eql-comparison áp dụng cho $\tilde G$, bất đẳng thức này cũng đúng trong $V$, và $u$ liên tục Lipschitz với hằng số $K$. Do đó $|\nabla u| \le K$. Ở đó $\nabla \tilde G = \nabla G$, và $u$ là nghiệm của phương trình ban đầu.
:::

::: solution exr:eql-leray-schauder
1. Lấy $(t_j, x_j) \in \Sigma$. Theo @eq:eql-a-priori, các $x_j$ bị chặn, nên một dãy con của $T(x_j)$ hội tụ. Ta có thể giả sử $t_j \to t$. Khi đó $x_j = t_j T(x_j)$ hội tụ tới một $x$ nào đó, và $x = tT(x)$ vì $T$ liên tục.
2. Trong một không gian mêtric compact, thành phần liên thông của một điểm là giao của mọi tập chứa điểm đó và vừa mở vừa đóng. Đặt $S_0 = \{ (0, 0) \}$, điểm duy nhất với $t = 0$, và gọi $S_1$ là tập các điểm với $t = 1$. Thành phần liên thông của $(0, 0)$ không gặp $S_1$. Do tính compact, có một tập vừa mở vừa đóng $\Sigma_0$ chứa $(0, 0)$ và không gặp $S_1$. Gọi $\Sigma_1$ là phần bù của nó trong $\Sigma$.
3. Nếu $S_1$ rỗng, ta có mâu thuẫn với @thm:eql-leray-schauder. Ánh xạ này biến tập đóng, bị chặn và lồi $[0, 1] \times D$ vào chính nó, trong đó $D$ là hình cầu bán kính $M + 1$. Nó liên tục, và ảnh của nó là compact tương đối. Vậy nó có một điểm bất động: $t = \chi(t, x)$ và $x = \rho(tT(x))$. Nếu $\lVert tT(x) \rVert > M + 1$, thì $x = s \, t \, T(x)$ với $s < 1$ và $\lVert x \rVert = M + 1$, và điều này mâu thuẫn với @eq:eql-a-priori. Vậy $x = tT(x)$ và $(t, x) \in \Sigma$. Nếu $(t, x) \in \Sigma_0$, thì $t = \chi = 1$. Nhưng $\Sigma_0$ không có điểm nào với $t = 1$. Nếu $(t, x) \in \Sigma_1$, thì $t = \chi = 0$ và $x = 0$. Nhưng $(0, 0) \in \Sigma_0$.
4. *Tập $\Sigma$ có một thành phần liên thông chứa $(0, 0)$ và một điểm với $t = 1$.* Trong @fig:eql-homotopy (a), đó là đường cong đi qua $(0, 0)$. Các nghiệm khác tại $t = 1$, nếu có, có thể nằm trên các thành phần khác. Bài báo chứng minh một kết quả mạnh hơn nhờ bậc của một ánh xạ: bậc đếm các nghiệm kèm dấu, và số đếm này không thay đổi theo $t$.
:::

::: solution exr:eql-serrin
1. Với $\kappa_i \ge 0$ và với $\kappa_i < 0$, ta đều có $\frac{\kappa_i}{1 - \kappa_i d} \ge \kappa_i$. Vậy $\Delta d \le - \sum \kappa_i \le 0$, vì tổng này bằng $n - 1$ lần độ cong trung bình.
2. Đặt $q = \psi'(d) \ge 1$. Khi đó $\nabla v = \nabla g + q \nabla d$ và $D^2 v = D^2 g + q D^2 d + \psi'' \, \nabla d \, (\nabla d)^{\mathsf T}$. Từ $|\nabla d| = 1$, ta được $D^2 d \, \nabla d = 0$. Ta xét ba phần của $D^2 v$.
   - Phần có $\psi''$ cho $\psi'' \big( 1 + |\nabla v|^2 - (\nabla v \cdot \nabla d)^2 \big) \le \psi''$, vì $\psi'' \le 0$.
   - Phần $q D^2 d$ cho $q (1 + |\nabla v|^2) \, \Delta d - q \, D^2 d \, \nabla v \cdot \nabla v$. Số hạng thứ nhất không dương theo phần 1. Trong số hạng thứ hai, $D^2 d \, \nabla v \cdot \nabla v = D^2 d \, \nabla g \cdot \nabla g$ bị chặn. Vậy tổng không vượt quá $Cq$.
   - Phần $D^2 g$ cho một số không vượt quá $C (1 + |\nabla v|^2) \le C (1 + q)^2$.

   Vì $q \ge 1$, tổng không vượt quá $\psi'' + C_1 q^2$.
3. Đặt $\psi(d) = \frac{1}{C_1} \log(1 + md)$, trong đó ta có thể giả sử $C_1 \ge 1$. Khi đó $\psi'' = - C_1 (\psi')^2$. Chọn $\mu$ với $\log(1 + \mu) \ge 2 C_1 \max |g|$ và đặt $\delta = \frac \mu m$. Khi đó $\psi(\delta) \ge 2 \max |g|$. Trên $[0, \delta]$, ta có $\psi' \ge \frac{m}{C_1 (1 + \mu)}$. Nếu $m$ lớn, thì số này ít nhất là $1$ và $\delta \le \delta_0$.
4. Giả sử $u \in C^2(\bar U)$ là một nghiệm với $u = tg$ trên $\partial U$, và lấy $tg$ thay cho $g$ ở trên. Cùng một hàm $\psi$ dùng được cho mọi $t \in [0, 1]$. Trên $\{ d < \delta \}$, theo phần 2, $Qv \ge 0 = Qu$. Khi $d = 0$, ta có $v = u$, và khi $d = \delta$, ta có $v \ge tg + 2 \max |g| \ge \max |g| \ge u$. Theo @thm:eql-comparison, $u \le v$ khi $d \le \delta$. Do đó $u(x) - u(x_0) \le K |x - x_0|$ với $x_0 \in \partial U$ và $d(x) \le \delta$, trong đó số $K$ phụ thuộc vào $\frac{m}{C_1}$ và hằng số Lipschitz của $g$. Khi $d(x) > \delta$, vế trái không vượt quá $2 \max |g|$ và $|x - x_0| > \delta$. Ta làm tương tự với $-u$. Chứng minh của @prop:eql-gradient-maximum không dùng giả thiết $U$ lồi. Từ đó ta được $|\nabla u| \le K$ trong $U$. Khi đó @thm:eql-gradient-holder và @thm:eql-reduction cho nghiệm, như trong chứng minh của @thm:eql-minimal-surface.
:::

::: solution exr:eql-critical
Các lưới có $32$ bước quanh tâm. Bảng cho biết các độ dốc trong những tam giác trong cùng tại điểm cao nhất của vòng trong, và độ cao của điểm này là $h_0$. Với vòng nghiêng, $h_0 = \frac32 h$.

| $h_0$ | nằm ngang: $16$, $32$, $64$ | thương | nghiêng: $16$, $32$, $64$ | thương |
|--:|:--|--:|:--|--:|
| $1.2$ | $1.46$, $1.61$, $1.70$ | $1.06$ | $1.70$, $1.96$, $2.14$ | $1.09$ |
| $1.5$ | $2.34$, $2.85$, $3.29$ | $1.15$ | $2.73$, $3.55$, $4.44$ | $1.25$ |
| $1.7$ | $3.24$, $4.45$, $6.00$ | $1.35$ | $3.69$, $5.35$, $7.78$ | $1.45$ |
| $1.8$ | $3.80$, $5.56$, $8.23$ | $1.48$ | $4.25$, $6.48$, $10.07$ | $1.55$ |
| $2.0$ | $5.08$, $8.24$, $13.84$ | $1.68$ | $5.50$, $9.05$, $15.41$ | $1.70$ |
| $2.4$ | $8.01$, $14.32$, $26.30$ | $1.84$ | $8.31$, $14.85$, $27.27$ | $1.84$ |

Thương là độ dốc với $64$ bước chia cho độ dốc với $32$ bước.

1. Ở dưới độ cao tới hạn, độ dốc có một giới hạn, và thương tiến tới $1$. Ở trên độ cao này, một bước nhảy vẫn còn lại, và thương tiến tới $2$. Tại độ cao tới hạn, ở gần vòng, $u$ giảm một lượng cỡ $\sqrt{2(r - 1)}$, nên độ dốc trên một bước có độ dài $\delta$ có cỡ $\delta^{-1/2}$, và thương là $\sqrt2 = 1.414$. Các số trong bảng vượt qua $1.414$ tại $h = 1.75$. Giá trị đúng là $\operatorname{arcosh} 3 = 1.763$.
2. Theo @prop:eql-annulus, không có màng khi $\frac32 h > \operatorname{arcosh} 3$, tức là khi $h > 1.175$. Thương đã vượt qua $1.414$ tại $h_0 = 1.66$, tức là $h = 1.11$. Vậy mệnh đề cho một cận an toàn, nhưng có vẻ cận này không chặt với một vòng nghiêng. Một phép tính trên ba lưới không chứng minh được điều này.
:::

::: solution exr:eql-lean-catenary
Đạo hàm là $r'(s) = \sinh \frac sc$, và $1 + \sinh^2 = \cosh^2$. Vì $\cosh > 0$, căn bậc hai bằng $\cosh \frac sc$.

```lean
import Mathlib

open Real

/-- The derivative of the catenary `s ↦ c * cosh (s / c)` is `sinh (s / c)`. -/
theorem catenary_hasDerivAt {c : ℝ} (hc : 0 < c) (s : ℝ) :
    HasDerivAt (fun s => c * cosh (s / c)) (sinh (s / c)) s := by
  have h := (((hasDerivAt_id' s).div_const c).cosh).const_mul c
  have e : c * (sinh (s / c) * (1 / c)) = sinh (s / c) := by
    have := hc.ne'
    field_simp
  rw [e] at h
  exact h

/-- The first integral of the catenary. -/
theorem catenary_first_integral {c : ℝ} (hc : 0 < c) (s : ℝ) :
    c * cosh (s / c) / √(1 + deriv (fun s => c * cosh (s / c)) s ^ 2) = c := by
  rw [(catenary_hasDerivAt hc s).deriv]
  have h : 1 + sinh (s / c) ^ 2 = cosh (s / c) ^ 2 := by
    rw [cosh_sq]; ring
  rw [h, sqrt_sq (cosh_pos _).le]
  have := (cosh_pos (s / c)).ne'
  field_simp
```
:::
