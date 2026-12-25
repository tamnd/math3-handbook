---
title: "Lời giải"
source: content/C6-signal-processing/10-compressed-sensing/solutions.md
source_hash: "b4197446"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpsr-opening
1. Số chiều là $256 - 64 = 192$.
2. Mọi vectơ có giá trong $\{65, \dots, 256\}$ có dữ liệu $0$.
3. Công thức $w = A^* (AA^*)^{-1} y$ cho thấy $w = A^* v$ với một $v$ nào đó. Nếu $Ah = 0$, thì $\langle w, h \rangle = \langle v, Ah \rangle = 0$.
:::

::: answer chk:cpsr-null-space
1. Với ma trận $(a \ \ b) \ne 0$, không gian null chứa $(b, -a)$. Một trong hai thành phần của nó chiếm ít nhất một nửa chuẩn 1. Với ma trận $0$, không gian null chứa $e_1$.
2. Giả sử $Ah = 0$ với $h \ne 0$ có nhiều nhất $2k$ thành phần khác không. Khi đó $k$ thành phần lớn nhất chiếm ít nhất một nửa chuẩn 1, và điều này mâu thuẫn với tính chất. Vậy $2k$ cột bất kỳ độc lập tuyến tính.
3. Tổng của $k$ thành phần lớn nhất là $k$, và một nửa chuẩn 1 là $\frac52$. Vậy tính chất đúng với $k = 1$ và $k = 2$.
:::

::: answer chk:cpsr-isometry
1. Bình phương các chuẩn là $1$, $1$ và $\frac14$, nên $\delta_1 = \frac34$.
2. Chúng được nhân với $c^2$. Không gian null không đổi, và tính chất không gian null cũng vậy.
3. Hiệu là $2k$-thưa, nên $\lVert x - z \rVert \le \frac{0.01}{\sqrt{0.9}} = 0.0105$.
:::

::: answer chk:cpsr-exact
1. Ở hai chỗ. Không có tập $k$ chỉ số nào khác có chuẩn 1 lớn hơn, và các thành phần trong $S_1$ không vượt quá trung bình của các thành phần trong $S_0$.
2. Ở đây $k = 1$. Theo đuổi cơ sở khôi phục mọi vectơ có một thành phần khác không.
3. Cận là $\lVert h_{S_0} \rVert_1 \le \lVert h \rVert_1$. Điều này đúng với mọi vectơ.
:::

::: answer chk:cpsr-stable
1. Bước 2 dùng việc $z$ có chuẩn 1 nhỏ nhất. Bước 3 chỉ dùng việc $z$ thỏa mãn ràng buộc. Các bước 1 và 4 đúng với mọi $z$, khi đã có kết quả của các bước trước.
2. Số hạng thứ hai lớn lên mười lần. Nếu $\varepsilon$ quá nhỏ, thì $x$ có thể vi phạm ràng buộc, và định lý không nói gì.
3. Ta có $\sigma_{25}(x)_1 = 75$, nên số hạng là $4.1877 \cdot \frac{75}{5} = 62.8$. Số này lớn hơn $\lVert x \rVert = 10$, nên ở đây cận không cho điều gì có ích.
:::

::: answer chk:cpsr-random
1. Các phần tử của $A$ độc lập với kỳ vọng $0$ và phương sai $\frac1m$. Vậy mỗi thành phần của $Ax$ có kỳ vọng $0$ và phương sai $\frac1m \lVert x \rVert^2$, và có $m$ thành phần như vậy.
2. Nó tăng $24 \cdot 9 \cdot \log 10^4 = 1989.4$.
3. Dữ liệu là $x_1, \dots, x_m$. Mọi vectơ có giá trong $\{m + 1, \dots, N\}$ cho dữ liệu $0$ và bị mất.
:::

::: answer chk:cpsr-lower
1. Giả thiết được dùng cho các hiệu $x_i - x_j$. Chúng có thể có đến $2k$ thành phần khác không.
2. Dữ liệu là $4, 12, 36$. Vậy $H_1 = (4)$, và $H_2 = \begin{pmatrix} 4 & 12 \\ 12 & 36 \end{pmatrix}$ có định thức $0$.
3. Hai hệ số là đủ. Hệ số thứ nhất là $x_i$, và thương $\frac{y_1}{y_0} = t_i$ cho vị trí.
:::

::: answer chk:cpsr-algorithms
1. Bước đầu tiên cho $H_k(A^{\mathsf T} y) = H_k(x) = x$ với $y = Ax$.
2. Mỗi bước nhân sai số với nhiều nhất $0.2$, và $0.2^9 = 5.1 \cdot 10^{-7}$. Vậy $9$ bước là đủ.
3. Nếu không có tần số này, ta có thể cộng một hằng số vào $g$. Các dữ liệu khác và biến phân toàn phần không đổi.
:::

::: answer chk:cpsr-link-c5
1. Có $\frac{n(n-1)}{2}$ cặp điểm và bấy nhiêu hiệu.
2. Số này là $5 \cdot 1995 = 9975$, tức khoảng $1$ phần trăm của $10^6$ phần tử.
3. Một sóng $x_n = e^{2\pi i jn/N}$. Mọi hệ số Fourier của nó trừ một hệ số đều bằng $0$, nên ta không biết gì về nó cho đến khi ta đo hệ số ấy. Sóng này không thưa.
:::

## Lời giải

::: solution exr:cpsr-line
Ta có $|x_1| + |x_2| \ge \frac12 |x_1 + 2x_2| = 1$, với dấu bằng chỉ khi $x_1 = 0$. Vậy nghiệm là $(0, 1)$. Tương tự, $(0, a)$ là nghiệm duy nhất đối với dữ liệu $2a$ của nó. Vectơ $(a, 0)$ với $a \ne 0$ không được khôi phục, vì $(0, \frac a2)$ có cùng dữ liệu và có chuẩn 1 nhỏ hơn.
:::

::: solution exr:cpsr-delta-one
Bình phương các chuẩn là $1$ và $1.21$, nên $\delta_1 = 0.21$. Sau khi chia cho $d$, chúng là $\frac{1}{d^2}$ và $\frac{1.21}{d^2}$. Khoảng cách lớn hơn đến $1$ nhỏ nhất khi $1 - \frac{1}{d^2} = \frac{1.21}{d^2} - 1$. Từ đó $d^2 = 1.105$ và $d = 1.0512$. Khi đó $\delta_1 = \frac{0.21}{2.21} = 0.095$.
:::

::: solution exr:cpsr-supports
Số các giá là $\binom{256}{8} = 409\,663\,695\,276\,000$. Với một triệu phép thử mỗi giây, ta cần $4.1 \cdot 10^8$ giây, tức $13$ năm.
:::

::: solution exr:cpsr-net-count
Cận là $9^2 = 81$. Với $n$ điểm cách đều, điểm xấu nhất của đường tròn nằm chính giữa hai điểm kề nhau. Góc từ nó đến mỗi điểm này là $\frac\pi n$, và khoảng cách là $2 \sin \frac{\pi}{2n}$. Với $n = 12$ khoảng cách là $0.261$, và với $n = 13$ nó là $0.241 < \frac14$. Vậy $13$ điểm là đủ.
:::

::: solution exr:cpsr-coherence
Cho $x$ là $k$-thưa. Vì $\lVert a_i \rVert = 1$,
$$ \big| \lVert Ax \rVert^2 - \lVert x \rVert^2 \big| = \Big| \sum_{i \ne j} \overline{x_i} x_j \langle a_i, a_j \rangle \Big| \le \mu \sum_{i \ne j} |x_i| |x_j| = \mu \Big( \Big( \sum_i |x_i| \Big)^2 - \sum_i |x_i|^2 \Big) . $$
Theo bất đẳng thức Cauchy-Schwarz, $\big( \sum_i |x_i| \big)^2 \le k \lVert x \rVert^2$, vì có nhiều nhất $k$ số hạng khác không. Vậy vế phải không vượt quá $(k - 1) \mu \lVert x \rVert^2$.

Với $S = \{i, j\}$, ma trận $A_S^* A_S$ có các phần tử trên đường chéo là $1$, và các phần tử còn lại là $\langle a_i, a_j \rangle$ và liên hợp của nó. Các trị riêng của nó là $1 \pm |\langle a_i, a_j \rangle|$. Khoảng cách lớn nhất đến $1$ trên mọi cặp là $\mu$, nên $\delta_2 = \mu$.
:::

::: solution exr:cpsr-disjoint
Với $u = 0$ hoặc $v = 0$, cả hai vế đều là $0$. Khi ta nhân $u$ hoặc $v$ với một số, hai vế thay đổi theo cùng một cách, nên có thể cho $\lVert u \rVert = \lVert v \rVert = 1$. Các vectơ $u + v$ và $u - v$ có giá nằm trong cùng một tập có nhiều nhất $t$ phần tử. Với $\mathbb{K} = \mathbb{R}$, @eq:cpsr-isometry cho
$$ 4 \langle Au, Av \rangle = \lVert A(u+v) \rVert^2 - \lVert A(u-v) \rVert^2 \le (1 + \delta_t) \lVert u + v \rVert^2 - (1 - \delta_t) \lVert u - v \rVert^2 . $$
Vế phải là $4 \langle u, v \rangle + \delta_t (\lVert u + v \rVert^2 + \lVert u - v \rVert^2) = 4 \langle u, v \rangle + 4 \delta_t$. Cận dưới $4 \langle u, v \rangle - 4\delta_t$ suy ra theo cùng cách đó.

Với $\mathbb{K} = \mathbb{C}$, cùng phép tính ấy đúng cho phần thực của các tích. Chọn $c \in \mathbb{C}$ với $|c| = 1$ sao cho $c \big( \langle Au, Av \rangle - \langle u, v \rangle \big)$ là số thực và không nhỏ hơn $0$. Ta có thể đưa $c$ vào một trong hai vectơ, và việc này không làm đổi chuẩn hay giá của nó. Khi đó số này bằng phần thực của nó, và vì vậy nó không vượt quá $\delta_t$.

Nếu các giá rời nhau, thì $\langle u, v \rangle = 0$.
:::

::: solution exr:cpsr-net
Cho $q_1, \dots, q_n$ là các điểm của mặt cầu đơn vị cách nhau ít nhất $\rho$. Các quả cầu mở bán kính $\frac\rho2$ quanh chúng rời nhau, và chúng nằm trong quả cầu bán kính $1 + \frac\rho2$ quanh $0$. Thể tích trong $\mathbb{R}^s$ tăng theo lũy thừa bậc $s$ của bán kính, nên $n \big( \frac\rho2 \big)^s \le \big( 1 + \frac\rho2 \big)^s$. Do đó $n \le \big( 1 + \frac2\rho \big)^s$.

Vậy các số $n$ có thể có bị chặn, và ta có thể lấy $Q$ với $n$ lớn nhất có thể. Nếu một điểm của mặt cầu cách mọi điểm của $Q$ ít nhất $\rho$, ta có thể thêm nó vào $Q$. Điều này mâu thuẫn với cách chọn $n$, và ta chỉ dùng cách chọn ấy ở đây.
:::

::: solution exr:cpsr-injective
Cho $x$ và $z$ là $k$-thưa với $Ax = Az$. Khi đó $x - z$ là $2k$-thưa, và $(1 - \delta_{2k}) \lVert x - z \rVert^2 \le \lVert A(x - z) \rVert^2 = 0$. Vậy $x = z$.

Giả sử có $2k$ cột phụ thuộc tuyến tính. Khi đó có $h \ne 0$ với $Ah = 0$ và có nhiều nhất $2k$ thành phần khác không. Ta viết $h = x - z$, trong đó $x$ nhận nhiều nhất $k$ thành phần trong số này và $-z$ nhận các thành phần còn lại. Vậy $x \ne z$ là $k$-thưa và có cùng dữ liệu. Ngược lại, nếu $x \ne z$ là $k$-thưa với $Ax = Az$, thì $x - z$ cho thấy có $2k$ cột phụ thuộc tuyến tính. Trong $\mathbb{K}^m$ có nhiều nhất $m$ vectơ độc lập tuyến tính, nên $2k \le m$.
:::

::: solution exr:cpsr-prony-hand
Hệ phương trình là $3c_0 + 5c_1 = -9$ và $5c_0 + 9c_1 = -17$, với nghiệm $c_0 = 2$, $c_1 = -3$. Đa thức $z^2 - 3z + 2$ có các không điểm $1$ và $2$. Từ $w_1 + w_2 = 3$ và $w_1 + 2w_2 = 5$ ta được $w_1 = 1$ và $w_2 = 2$. Vậy $y_j = 1 + 2 \cdot 2^j$, và số tiếp theo là $y_4 = 33$. Hệ thức truy hồi cho cùng kết quả: $y_4 = 3 \cdot 17 - 2 \cdot 9 = 33$.
:::

::: solution exr:cpsr-large-constant
Lấy ma trận của @ex:cpsr-tetrahedron chia cho $4$. Không gian null của nó sinh bởi $(1, 1, 1, 1)$, nên nó có tính chất không gian null cấp $1$. Các trị riêng cho hai cột là $\frac{1}{16} \cdot \frac23 = \frac{1}{24}$ và $\frac{1}{16} \cdot \frac43 = \frac{1}{12}$. Vậy $\delta_2 = \frac{23}{24}$.

Định lý nói rằng một hằng số nhỏ là đủ để khôi phục. Nó không nói rằng điều đó là cần. Tính chất không gian null không đổi khi ta nhân $A$ với một số khác không, còn $\delta_2$ thì thay đổi.
:::

::: solution exr:cpsr-quotient
Tập $\{z : Az = w\}$ đóng và khác rỗng, và ta chỉ cần xét phần của nó trong một quả cầu. Vậy giá trị nhỏ nhất tồn tại. Nó bằng $0$ chỉ khi $z = 0$ được phép, tức là $w = 0$.

Với $c \ne 0$, các vectơ có ảnh $cw$ là các vectơ $cz$ với $Az = w$, nên $\lVert cw \rVert_A = |c| \lVert w \rVert_A$. Cho $z$ và $z'$ là các vectơ có chuẩn 1 nhỏ nhất ứng với $w$ và $w'$. Khi đó $A(z + z') = w + w'$, nên $\lVert w + w' \rVert_A \le \lVert z + z' \rVert_1 \le \lVert w \rVert_A + \lVert w' \rVert_A$.
:::

::: solution exr:cpsr-concentration
1. Với $\lambda < \frac12$ ta đổi biến $u = \sqrt{1 - 2\lambda} \, g$:
$$ \mathbb{E} e^{\lambda g^2} = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{-(1 - 2\lambda) g^2/2} \, dg = (1 - 2\lambda)^{-1/2} . $$

2. Ta có $\lVert Ax \rVert^2 = \frac1m \sum_{i=1}^m g_i^2$ với các biến chuẩn tắc độc lập $g_i$. Theo @thm:chernoff-bound, với $0 < \lambda < \frac12$,
$$ \mathbb{P}( \lVert Ax \rVert^2 \ge 1 + t ) \le \big( e^{-\lambda (1 + t)} (1 - 2\lambda)^{-1/2} \big)^m . $$
Với $\lambda = \frac{t}{2(1+t)}$ ta có $1 - 2\lambda = \frac{1}{1+t}$, và vế phải là $\exp\big( -\frac m2 (t - \log(1 + t)) \big)$. Vì $\log(1 + t) \le t - \frac{t^2}{2} + \frac{t^3}{3}$ khi $0 < t < 1$, nó không vượt quá $\exp\big( -m \big( \frac{t^2}{4} - \frac{t^3}{6} \big) \big)$.

3. Ta áp dụng cùng cận ấy cho các biến $-g_i^2$. Với $\lambda > 0$,
$$ \mathbb{P}( \lVert Ax \rVert^2 \le 1 - t ) \le \big( e^{\lambda (1 - t)} (1 + 2\lambda)^{-1/2} \big)^m . $$
Với $\lambda = \frac{t}{2(1 - t)}$ ta có $1 + 2\lambda = \frac{1}{1 - t}$, và vế phải là $\exp\big( \frac m2 (t + \log(1 - t)) \big)$. Vì $\log(1 - t) \le -t - \frac{t^2}{2}$, nó không vượt quá $e^{-m t^2/4}$.

Tổng của hai cận không vượt quá vế phải của @eq:cpsr-concentration.
:::

::: solution exr:cpsr-prony
Cho $s_1, \dots, s_r$ là các số $t_i$ có $x_i \ne 0$, và cho $w_1, \dots, w_r$ là các giá trị $x_i$ tương ứng. Cho $V_n$ là ma trận $n \times r$ có các phần tử $s_l^{\,i}$ với $0 \le i < n$, và cho $D$ có đường chéo $w_1, \dots, w_r$. Phần tử của $V_n D V_n^{\mathsf T}$ tại $(i, j)$ là $\sum_l w_l s_l^{\,i+j} = y_{i+j}$, nên $H_n = V_n D V_n^{\mathsf T}$.

1. Ma trận $V_r$ là một ma trận Vandermonde vuông của các số khác nhau từng đôi, nên nó khả nghịch (@prop:itp-vandermonde-det). Do đó $H_r$ là tích của ba ma trận khả nghịch. Với $n > r$, hạng của $H_n$ không vượt quá $r < n$.

2. Vì $H_r$ khả nghịch, hệ có đúng một nghiệm. Theo @eq:cpsr-recurrence, các hệ số của $\prod_l (z - s_l)$ thỏa mãn hệ. Vậy $p$ là đa thức này, và các không điểm của nó là $s_1, \dots, s_r$.

Dãy $2k$ số đã cho xác định $r$: đó là số $n \le k$ lớn nhất mà $H_n$ khả nghịch. Nếu không có số nào như vậy, thì $x = 0$. Chúng xác định $s_1, \dots, s_r$ là các không điểm của $p$, và do đó xác định giá. Dãy $r$ số đầu tiên cho hệ $V_r w = (y_0, \dots, y_{r-1})$, và hệ này có đúng một nghiệm.
:::

::: solution exr:cpsr-signs
1. Ta khai triển các lũy thừa. Kỳ vọng của một tích $\varepsilon_1^{a_1} \cdots \varepsilon_N^{a_N}$ là $0$ nếu có một $a_j$ lẻ, và là $1$ trong trường hợp còn lại. Với các biến chuẩn độc lập $g_j$, kỳ vọng cũng là $0$ nếu có một $a_j$ lẻ. Trong trường hợp còn lại nó là một tích các mômen bậc chẵn, và mỗi mômen ít nhất là $1$, vì $\mathbb{E} g_j^{2a} \ge (\mathbb{E} g_j^2)^a = 1$. Các tích xuất hiện với cùng các hệ số $\frac{(2q)!}{a_1! \cdots a_N!} x_1^{a_1} \cdots x_N^{a_N}$ trong cả hai lũy thừa, và các hệ số này không nhỏ hơn $0$ khi mọi $a_j$ đều chẵn. Vậy $\mathbb{E} Z^{2q} \le \mathbb{E} g^{2q}$.

   Ta nhân với $\frac{\lambda^q}{q!}$ và cộng theo $q$. Với $0 \le \lambda < \frac12$ điều này cho $\mathbb{E} e^{\lambda Z^2} \le (1 - 2\lambda)^{-1/2}$. Bây giờ $\lVert Ax \rVert^2$ là trung bình của $m$ bản sao độc lập của $Z^2$, và phần 2 của @exr:cpsr-concentration cho đuôi trên $\exp\big( -m \big( \frac{t^2}{4} - \frac{t^3}{6} \big) \big)$. Với $t \le \frac12$ ta có $\frac{t^3}{6} \le \frac{t^2}{12}$, nên số mũ không vượt quá $-\frac{m t^2}{6}$.

2. Ta có $\mathbb{E} Z^2 = 1$ và $\mathbb{E} Z^4 \le \mathbb{E} g^4 = 3$. Vậy với $\lambda \ge 0$
$$ \mathbb{E} e^{-\lambda Z^2} \le 1 - \lambda + \tfrac32 \lambda^2 \le e^{-\lambda + 3\lambda^2/2} . $$
   Theo @thm:chernoff-bound cho $-Z^2$, xác suất để $\lVert Ax \rVert^2 \le 1 - t$ không vượt quá $\exp\big( m (\lambda (1 - t) - \lambda + \frac32 \lambda^2) \big)$. Với $\lambda = \frac t3$ số mũ là $m \big( -\frac{t^2}{3} + \frac{t^2}{6} \big) = -\frac{m t^2}{6}$.
:::

::: solution exr:cpsr-stable-exact
Cho $x$ là $k$-thưa và cho $z$ là một nghiệm của theo đuổi cơ sở đối với $y = Ax$. Nó là nghiệm của @eq:cpsr-noisy với $\varepsilon = 0$, và $\sigma_k(x)_1 = 0$. Vậy $\lVert z - x \rVert \le 0$ theo @eq:cpsr-stable. Theo @thm:cpsr-null-space, ma trận có tính chất không gian null cấp $k$.

Bây giờ cho $A$ có tính chất này. Nếu không gian null là $\{0\}$, thì $z = x$. Nếu không, thương không đổi khi ta nhân $h$ với một số khác không, và nó liên tục trên các vectơ đơn vị của không gian null. Vậy nó có một giá trị lớn nhất, và $\gamma < 1$. Cho $S$ gồm các chỉ số của $k$ thành phần lớn nhất của $x$, và cho $h = z - x$. Bước 2 trong chứng minh của @thm:cpsr-stable-recovery đúng ở đây và cho
$$ \lVert h_{S^c} \rVert_1 \le \lVert h_S \rVert_1 + 2 \sigma_k(x)_1 \le \gamma \lVert h_{S^c} \rVert_1 + 2 \sigma_k(x)_1 . $$
Vậy $\lVert h_{S^c} \rVert_1 \le \frac{2}{1 - \gamma} \sigma_k(x)_1$, và $\lVert h \rVert_1 \le (1 + \gamma) \lVert h_{S^c} \rVert_1$ cho điều cần chứng minh.
:::

::: solution exr:cpsr-double
Cho $x$ là $2k$-thưa. Ta cắt nó thành $x = x_1 + x_2 + x_3 + x_4$, trong đó các phần có giá rời nhau với nhiều nhất $\frac k2$ phần tử. Với mọi $i, j$, các giá của $x_i$ và $x_j$ hợp lại có nhiều nhất $k$ phần tử. Theo @lem:cpsr-disjoint,
$$ \big| \lVert Ax \rVert^2 - \lVert x \rVert^2 \big| \le \sum_{i,j=1}^{4} |\langle Ax_i, Ax_j \rangle - \langle x_i, x_j \rangle| \le \delta_k \Big( \sum_{i=1}^{4} \lVert x_i \rVert \Big)^2 \le 4 \delta_k \sum_{i=1}^{4} \lVert x_i \rVert^2 . $$
Tổng cuối cùng là $\lVert x \rVert^2$.
:::

::: solution exr:cpsr-fourier
1. Phần tử của $A^* A$ tại $(n, p)$ là $\frac1m \sum_{l=1}^{m} e^{2\pi i j_l (n - p)/N}$. Mỗi số hạng có kỳ vọng $\frac1N \sum_{j=0}^{N-1} e^{2\pi i j(n-p)/N}$, bằng $1$ khi $n = p$ và bằng $0$ trong trường hợp còn lại. Với $n = p$ mọi số hạng là $1$, nên bình phương chuẩn của mỗi cột là $1$.

2. Với $n \ne p$, tích $\langle a_n, a_p \rangle$ là trung bình của $m$ số độc lập trên đường tròn đơn vị, và kỳ vọng của nó là $0$. Các phần thực nằm trong $[-1, 1]$. Vậy theo bất đẳng thức Hoeffding, xác suất để phần thực có độ lớn ít nhất $s$ không vượt quá $2 e^{-m s^2/2}$, và với phần ảo cũng vậy. Nếu $|\langle a_n, a_p \rangle| \ge \tau$, thì một trong hai phần có độ lớn ít nhất $\frac{\tau}{\sqrt2}$. Xác suất của điều này không vượt quá $4 e^{-m \tau^2/4}$.

   Có ít hơn $\frac{N^2}{2}$ cặp. Theo cận hợp, $\mu < \tau$ sai với xác suất không vượt quá $2 N^2 e^{-m\tau^2/4}$. Với $\tau = \frac\delta k$ và $m \ge 4 k^2 \delta^{-2} \log \frac{2N^2}{\eta}$, xác suất này không vượt quá $\eta$. Nếu $\mu < \frac\delta k$, thì $\delta_k \le (k - 1) \mu < \delta$ theo @prop:cpsr-coherence.

3. Một báo cáo tốt giải thích ba điểm. Thứ nhất, $\delta_k$ là độ lớn của một tổng gồm $m$ ma trận ngẫu nhiên độc lập, đo bằng tập $k$ cột xấu nhất. Thứ hai, các tác giả so sánh tổng này với một tổng có thêm các dấu ngẫu nhiên, và chặn nó bằng các lưới có nhiều độ mịn chứ không chỉ một. Thứ ba, độ lớn của các lưới này dựa vào việc mọi phần tử của ma trận Fourier có cùng độ lớn.
:::

::: solution exr:cpsr-polytopes
1. Theo ký hiệu của @exr:cpsr-quotient, $AC$ là quả cầu đơn vị của chuẩn $\lVert \cdot \rVert_A$ trên tập giá trị của $A$. Một điểm $w$ của nó là điểm biên khi và chỉ khi $\lVert w \rVert_A = 1$. Với $w = Ax$ và $\lVert x \rVert_1 = 1$, điều này nói rằng không có nghiệm nào của $Az = Ax$ có chuẩn 1 nhỏ hơn $x$.

2. Một mặt của $C$ có $k$ đỉnh được cho bởi các đỉnh $\sigma_i e_i$, $i \in S$, của nó, với $|S| = k$ và các dấu $\sigma_i$. Vậy có $2^k \binom Nk$ mặt như thế, mỗi mặt ứng với một cặp gồm một giá và một bộ dấu.

   Cho $F$ là một mặt như vậy, và cho $x$ là một điểm của $F$ không nằm trên mặt nào nhỏ hơn. Trước hết giả sử $x$ được khôi phục. Theo phần 1, $Ax$ là một điểm biên của $AC$. Cho $G$ là mặt nhỏ nhất của $AC$ chứa nó. Các điểm của $C$ có ảnh trong $G$ tạo thành một mặt $F'$ của $C$, và $F \subseteq F'$. Nếu $F' \ne F$, thì $Ax$ cũng là ảnh của một điểm của $F'$ không nằm trên mặt nào nhỏ hơn của $F'$, và điểm này không phải là $x$. Nó có chuẩn 1 bằng $1$, nên $x$ không phải là nghiệm duy nhất. Do đó $F' = F$ và $AF = G$.

   Ngược lại, cho $AF$ là một mặt của $AC$, và cho $F$ chứa mọi điểm của $C$ có ảnh trong $AF$. Khi đó mọi nghiệm $z$ của theo đuổi cơ sở đối với $Ax$ nằm trong $F$, nên giá của nó nằm trong $S$. Một mặt thực sự của $AC$ nằm trên một siêu phẳng không đi qua $0$. Vậy $k \le m$ theo giả thiết, các cột của $A_S$ độc lập tuyến tính, và $z = x$.

   Mọi mặt thực sự $G$ của $AC$ có $k$ đỉnh đều có được theo cách này. Các điểm của $C$ có ảnh trong $G$ tạo thành một mặt, và theo giả thiết các đỉnh của mặt này có ảnh độc lập tuyến tính. Vậy nó cũng có $k$ đỉnh. Do đó các cặp được khôi phục tương ứng với các mặt thực sự của $AC$ có $k$ đỉnh, và tỉ lệ là số các mặt này chia cho $2^k \binom Nk$.

3. Một báo cáo tốt giải thích cách đếm các mặt của một phép chiếu ngẫu nhiên của $C$. Kỳ vọng của số các mặt bị mất là một tổng các tích của các góc. Khi $k$, $m$ và $N$ theo các tỉ lệ cố định, mỗi số hạng tăng hoặc giảm theo hàm mũ của $N$. Đường biên là đường cong mà tại đó số mũ lớn nhất bằng $0$.
:::

::: solution exr:cpsr-sharp
1. Vì $\lVert h \rVert = 1$, $P$ là phép chiếu lên các vectơ trực giao với $h$. Vậy không gian null của $A$ sinh bởi $h$, và cũng sinh bởi $h' = (2, 1, 1)$. Vectơ $e_1 - \frac12 h' = (0, -\frac12, -\frac12)$ có cùng dữ liệu với $e_1$ và có cùng chuẩn 1.

2. Từ $P^2 = P$ ta được $P_S^{\mathsf T} P_S = I - h_S h_S^{\mathsf T}$, trong đó $h_S$ gồm các thành phần của $h$ trong $S$. Các trị riêng là $1$ và $1 - \lVert h_S \rVert^2$. Nếu $S$ chứa chỉ số thứ nhất, thì $\lVert h_S \rVert^2 = \frac56$, còn nếu không thì nó là $\frac13$. Vậy trị riêng nhỏ nhất là $\frac16$ và trị riêng lớn nhất là $1$. Với $A = cP$ chúng là $\frac{c^2}{6}$ và $c^2$. Khoảng cách lớn hơn đến $1$ nhỏ nhất khi $c^2 - 1 = 1 - \frac{c^2}{6}$, nên $c^2 = \frac{12}{7}$ và $\delta_2 = \frac57 = 0.714$.

3. Một báo cáo tốt giải thích rằng cách dựng ấy cũng dùng được với một vectơ $h$ trong số chiều cao hơn. Vectơ này có $k$ thành phần lớn bằng nhau và nhiều thành phần nhỏ bằng nhau, với cùng chuẩn 1 ở cả hai phần. Tỉ số của hai độ lớn được chọn sao cho hằng số $\delta_{2k}$ gần $\frac{1}{\sqrt2}$ tùy ý.
:::

::: solution exr:cpsr-compute
Phép thử `TestHalf` trong `examples/C6/sensing/sensing_test.go` chạy thí nghiệm này. Bảng cho số vectơ được khôi phục, trong $200$ vectơ, tại số chẵn $m$ nhỏ nhất có ít nhất $100$ vectơ, và tại số chẵn đứng trước nó.

| $k$ | $m$ | tìm được | $m - 2$ | tìm được | $k \log \frac{eN}{k}$ |
| --- | --- | --- | --- | --- | --- |
| $4$ | $22$ | $101$ | $20$ | $76$ | $20.6$ |
| $8$ | $38$ | $124$ | $36$ | $92$ | $35.7$ |
| $16$ | $60$ | $106$ | $58$ | $72$ | $60.4$ |

Trong cả ba trường hợp, công thức cách kết quả thí nghiệm không quá $3$. Khi $k$ tăng gấp đôi, $m$ tăng chưa đến $2$ lần, vì lôgarit giảm.
:::

::: solution exr:cpsr-lean
Mathlib biết khi nào định thức của một ma trận Vandermonde khác $0$.

```lean
import Mathlib

example (t : Fin 4 → ℝ) (ht : Function.Injective t) :
    (Matrix.of fun i j : Fin 4 => t i ^ (j : ℕ)).det ≠ 0 :=
  Matrix.det_vandermonde_ne_zero_iff.mpr ht
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.

Vậy $4$ cột bất kỳ trong các cột $(1, t_i, t_i^2, t_i^3)$ độc lập tuyến tính. Theo @exr:cpsr-injective, các vectơ $2$-thưa khác nhau có dữ liệu khác nhau, và theo @prop:cpsr-prony, phương pháp Prony tìm được chúng từ $4$ số này.
:::
