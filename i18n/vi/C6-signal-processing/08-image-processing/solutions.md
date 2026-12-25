---
title: "Lời giải"
source: content/C6-signal-processing/08-image-processing/solutions.md
source_hash: "2ba33cf4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:imgp-opening
1. Nó có $307200$ điểm ảnh. Góc dưới bên trái là $(479, 0)$.
2. Mặt nạ có $h[0, 1] = 1$ và mọi phần tử khác bằng $0$: khi đó $g[i, j] = f[i, j-1]$.
3. Tính trực tiếp thì $225$, và dùng hai lượt thì $30$.
:::

::: answer chk:imgp-gaussian
1. Nó không là hằng trên các đường tròn: tại $(1, 0)$ nó là $e^{-1}$, và tại $\frac{1}{\sqrt2}(1, 1)$ nó là $e^{-\sqrt2}$.
2. $\sqrt{13^2 - 5^2} = 12$.
3. Hai cận của $f$ là cùng một số, nên $u$ là hằng số này với mọi $t$.
:::

::: answer chk:imgp-edges
1. Dọc theo cạnh, ảnh không thay đổi, nên đạo hàm theo hướng này là $0$.
2. Các hiệu không nhìn thấy hằng số, nên các cạnh giữ nguyên. Nếu nhân ảnh với $2$, các gradient tăng gấp đôi. Các cạnh vẫn như cũ nếu ta nhân đôi cả hai ngưỡng, còn với các ngưỡng cũ thì có thể có nhiều cạnh hơn.
3. Không điểm ảnh nào, vì mỗi chuỗi điểm phải bắt đầu tại một điểm ảnh có độ lớn ít nhất bằng `high`.
:::

::: answer chk:imgp-nonlinear
1. Không thay đổi gì. Hàm $T$ giữ nguyên thứ tự của các giá trị, nên lần thứ hai các tỉ lệ vẫn như cũ.
2. Nó có thể là một giá trị sai, nếu giá trị này nằm giữa hai giá trị đúng. Nó không thể nằm ngoài khoảng của chúng, theo phần 3 của @prop:imgp-median với $r = 4$.
3. $(0, 0, 1, 0, 0)$: một đường sáng rộng một điểm ảnh biến mất.
:::

::: answer chk:imgp-deblurring
1. $\hat v[k, l] = 0$. Ở tần số này dữ liệu chỉ chứa nhiễu.
2. $\hat v[k, l] \to \frac{1}{\hat h[k, l]}$ tại mỗi tần số có $S_f[k, l] > 0$.
3. Nó tăng gấp đôi, vì sai số là $\hat w / \hat h$.
:::

::: answer chk:imgp-total-variation
1. $2 + \sqrt2$. Bản thân điểm ảnh này có các sai phân $(-1, -1)$ với độ dài $\sqrt2$, còn điểm lân cận bên trái và điểm lân cận phía trên của nó mỗi điểm có một sai phân có độ lớn $1$.
2. $u = f$: ở đó cả hai số hạng đều là $0$.
3. Thấp đi $2 (\frac1{10} + \frac1{40}) = 0.25$.
:::

::: answer chk:imgp-jpeg
1. Sau phép trừ, mọi giá trị là $12$, nên $Y[0,0] = 8 \cdot 12 = 96$ và mọi hệ số khác là $0$. Bước là $16$, và tệp chứa số $6$ rồi toàn các số không.
2. Nhiều nhất là $12$, một nửa bước.
3. $\frac{5}{\sqrt9} = 1.67$, hay $2.22$ dB.
:::

::: answer chk:imgp-radon
1. Nó là $\hat f(0) = \int f$, theo định lý lát cắt với $\sigma = 0$. Nó không phụ thuộc vào $\varphi$.
2. Tại $s = \langle (1, 1), \theta \rangle$, tức là $1$, $\sqrt2$ và $0$.
3. Ba kết quả ở bên phải. Không có bộ lọc, mỗi cạnh sẽ bị nhòe ra, và các bức ảnh sẽ mờ.
:::

::: answer chk:imgp-link-d12
1. $\frac12 + \frac14 + \frac18 + \frac1{16} + \frac1{16} = 1$.
2. Các độ dài là $2, 2, 2, 3, 3$, nên nó cần $20 \cdot 12 = 240$ bit.
3. Với các bước lớn hơn, nhiều số hơn được làm tròn thành $0$ và thành các giá trị nhỏ khác. Các giá trị này gặp thường xuyên hơn, nên chúng có các từ ngắn.
:::

## Lời giải

::: solution exr:imgp-mean
Dọc theo một hàng, với điểm ảnh gần nhất ở ngoài ảnh, $(0, 0, 9, 9)$ trở thành $(0, 3, 6, 9)$. Các hàng gồm toàn số không giữ nguyên. Các cửa sổ ba hàng quanh các hàng $0, 1, 2, 3$ chứa $3, 2, 1, 0$ hàng sáng. Vậy lượt thứ hai nhân $(0, 3, 6, 9)$ với $1, \frac23, \frac13, 0$. Kết quả là
$$ \begin{pmatrix} 0 & 3 & 6 & 9 \\ 0 & 2 & 4 & 6 \\ 0 & 1 & 2 & 3 \\ 0 & 0 & 0 & 0 \end{pmatrix} . $$
:::

::: solution exr:imgp-median-rows
Cửa sổ thứ nhất chứa $1, 1, 1, 1, 1, 5, 5, 5, 9$, với trung vị $1$ và trung bình $\frac{29}{9} = 3.22$. Cửa sổ thứ hai chứa $1, 1, 5, 5, 5, 5, 5, 5, 9$, với trung vị $5$ và trung bình $\frac{41}{9} = 4.56$. Vậy các trung vị khôi phục cạnh và loại bỏ số $9$.
:::

::: solution exr:imgp-binomial
Có. Nó là $u u^{\mathsf T}$ với $u = (1, 2, 1)$. Tổng các phần tử là $16$, nên ta chia cho $16$.
:::

::: solution exr:imgp-separable
Một ma trận $u v^{\mathsf T}$ khác không có hạng $1$, vì mọi cột của nó là bội của $u$ và có một cột khác $0$. Đảo lại, cho $h$ có hạng $1$. Mọi cột là bội của một cột $u$. Cho $v[l]$ là thừa số của cột $l$. Khi đó $h = u v^{\mathsf T}$.

Cho $\pi(i)$ là hàng gần $i$ nhất trong $0, \dots, M - 1$, và $\pi'(j)$ được định nghĩa như vậy cho các cột. Điểm ảnh gần $(i, j)$ nhất là $(\pi(i), \pi'(j))$. Lượt thứ nhất cho $q[i, j] = \sum_l v[l] \, f[i, \pi'(j - l)]$ với các hàng $i$ của ảnh. Lượt thứ hai cho
$$ \sum_k u[k] \, q[\pi(i - k), j] = \sum_k \sum_l u[k] v[l] \, f[\pi(i-k), \pi'(j-l)] , $$
và đây là đầu ra của mặt nạ $h$.
:::

::: solution exr:imgp-ramp
Sai phân trung tâm dọc theo hàng là $\alpha$ ở mọi hàng, và các trọng số $\frac14(1, 2, 1)$ giữ nguyên nó. Vậy mặt nạ thứ nhất cho $\alpha$, và tương tự, mặt nạ thứ hai cho $\beta$. Hướng và độ lớn của gradient của một mặt dốc đều là chính xác.

Ở cột đầu tiên, điểm ảnh bên trái được thay bằng chính điểm ảnh đang xét. Sai phân là $\frac12 (f[i, 1] - f[i, 0]) = \frac\alpha2$.
:::

::: solution exr:imgp-equalization
Cho $t \in [0, 1]$, và cho $v$ là mức xám lớn nhất trong ảnh có $T(v) \le t$. Nếu không có mức nào như vậy, tỉ lệ là $0$. Nếu có, thì vì $T$ không giảm, một điểm ảnh có $T(f[i,j]) \le t$ khi và chỉ khi $f[i,j] \le v$. Tỉ lệ các điểm ảnh này là $T(v) \le t$. Nếu $t = T(v')$ với một mức xám $v'$ của ảnh, thì $v \ge v'$, nên $t = T(v') \le T(v) \le t$, và tỉ lệ là $t$.

Với một ảnh hằng, $T = 1$ ở mọi nơi, và tỉ lệ là $0$ với mỗi $t < 1$.
:::

::: solution exr:imgp-median
Sắp thứ tự cửa sổ: $z_0 \le \dots \le z_{2r}$. Trung vị là $z_r$.

1. Với $\varphi$ không giảm, ta cũng có $\varphi(z_0) \le \dots \le \varphi(z_{2r})$, nên giá trị ở giữa là $\varphi(z_r)$.
2. Cho dãy là không giảm. Với giá trị gần nhất ở ngoài, nó vẫn không giảm trên mọi số nguyên. Cửa sổ quanh $n$ đã được sắp thứ tự sẵn, và giá trị ở giữa của nó là giá trị tại $n$. Với một dãy không tăng, cửa sổ được sắp theo thứ tự ngược lại, với cùng giá trị ở giữa.
3. Có ít nhất $r + 1$ giá trị không bị thay đổi. Nếu tất cả chúng đều nhỏ hơn trung vị $z_r$, sẽ có $r + 1$ giá trị nhỏ hơn $z_r$. Nhưng chỉ có $z_0, \dots, z_{r-1}$ có thể nhỏ hơn nó. Vậy $z_r$ không vượt quá giá trị lớn nhất trong các giá trị không bị thay đổi. Tương tự, nó ít nhất bằng giá trị nhỏ nhất trong chúng.

Với cửa sổ $(0, 1)$, giá trị nhỏ hơn trong hai giá trị ở giữa là $0$. Với $\varphi(z) = -z$, cửa sổ là $(0, -1)$ và giá trị nhỏ hơn đó là $-1$, còn $\varphi(0) = 0$.
:::

::: solution exr:imgp-square
Ở $0^\circ$, đường thẳng $x_1 = s$ cắt hình vuông theo một đoạn có độ dài $1$ khi $|s| \le \frac12$. Vậy hình chiếu là $1$ ở đó và $0$ ở ngoài, với tích phân $1$.

Ở $45^\circ$, hình vuông đứng trên một đỉnh, với hai đỉnh tại $s = \pm \frac{1}{\sqrt2}$. Đường thẳng qua $0$ là một đường chéo có độ dài $\sqrt2$, và độ dài giảm tuyến tính xuống $0$ tại các đỉnh. Vậy hình chiếu là $\sqrt2 - 2|s|$ khi $|s| \le \frac{1}{\sqrt2}$. Tích phân là $\frac12 \cdot \sqrt2 \cdot \sqrt2 = 1$, diện tích của hình vuông.
:::

::: solution exr:imgp-two-pixels
Các trị riêng là $1 + \rho$ và $1 - \rho$ với các vectơ $\frac{1}{\sqrt2}(1, 1)$ và $\frac{1}{\sqrt2}(1, -1)$. Vậy biến đổi này cho tổng và hiệu của hai giá trị, chia cho $\sqrt2$. Với $N = 2$, các côsin là $c_0 = \frac{1}{\sqrt2}(1, 1)$ và $c_1 = (\cos\frac\pi4, \cos\frac{3\pi}{4}) = \frac{1}{\sqrt2}(1, -1)$, chính là các vectơ ấy. Độ lợi là $\frac{1}{\sqrt{(1+\rho)(1-\rho)}} = (1 - \rho^2)^{-1/2}$. Với $\rho = 0.95$, số này là $3.20$, hay $5.05$ dB.
:::

::: solution exr:imgp-ramp-kernel
Phần sin của hàm mũ là lẻ theo $\sigma$ và cho $0$. Vậy $K(ld) = 2 \int_0^{1/(2d)} \sigma \cos(2\pi l d \sigma) \, d\sigma$. Với $l = 0$, số này là $\frac{1}{4d^2}$. Với $l \ne 0$, đặt $b = 2\pi l d$. Một nguyên hàm của $\sigma \cos(b\sigma)$ là $\frac{\sigma \sin(b\sigma)}{b} + \frac{\cos(b\sigma)}{b^2}$. Tại $\sigma = \frac{1}{2d}$ ta có $b\sigma = \pi l$, nên sin là $0$ và côsin là $(-1)^l$. Do đó
$$ K(ld) = \frac{2 \big( (-1)^l - 1 \big)}{4\pi^2 l^2 d^2} , $$
bằng $0$ với $l$ chẵn và bằng $-\frac{1}{\pi^2 l^2 d^2}$ với $l$ lẻ.
:::

::: solution exr:imgp-dct
Cho $\beta = \frac{\pi k}{N}$ và $x[n] = \cos(\beta(n + \frac12))$ với mọi số nguyên $n$. Khi đó $x[n-1] + x[n+1] = 2 \cos\beta \, x[n]$, nên $2x[n] - x[n-1] - x[n+1] = (2 - 2\cos\beta) \, x[n]$. Quy tắc ở hai đầu đúng: $x[-1] = \cos(-\frac\beta2) = x[0]$. Ngoài ra $x[N] = \cos(\pi k + \frac\beta2)$ và $x[N-1] = \cos(\pi k - \frac\beta2)$ bằng nhau, vì $\cos(\pi k \pm z) = (-1)^k \cos z$. Vậy $c_k$ là một vectơ riêng. Nó khác $0$, vì $x[0] = \cos\frac\beta2 > 0$ với $0 \le k < N$.

Ma trận $T$ đối xứng: các phần tử cạnh đường chéo của nó là $-1$ ở cả hai phía, và quy tắc ở hai đầu chỉ thay đổi phần tử đầu và phần tử cuối của đường chéo. Các số $\frac{\pi k}{N}$ nằm trong $[0, \pi)$, nơi côsin giảm ngặt. Vậy $N$ trị riêng khác nhau từng đôi và các vectơ trực giao với nhau. Còn lại là tìm độ dài của chúng. Với $k = 0$, tổng các bình phương là $N \alpha_0^2 = 1$. Với $k \ge 1$
$$ \sum_{n=0}^{N-1} \cos^2 \big( \beta (n + \tfrac12) \big) = \frac N2 + \frac12 \sum_{n=0}^{N-1} \cos(\beta(2n + 1)) = \frac N2 . $$
Tổng cuối là $0$, vì $2 \sin\beta \cos(\beta(2n+1)) = \sin(2\beta(n+1)) - \sin(2\beta n)$ có tổng bằng $\sin(2\pi k) - 0 = 0$, và $\sin\beta \ne 0$. Vậy $\alpha_k^2 \cdot \frac N2 = 1$.
:::

::: solution exr:imgp-gradient-norm
1. Với mỗi hiệu, $(a - b)^2 \le 2a^2 + 2b^2$. Một điểm ảnh có mặt trong nhiều nhất bốn hiệu, với các điểm lân cận ở bên phải, bên trái, phía dưới và phía trên. Vậy tổng bình phương của mọi hiệu không vượt quá $4 \cdot 2 \lVert u \rVert^2$.

2. Các hiệu dọc theo một hàng có tổng bình phương $\langle x, Tx \rangle$ với ma trận $T$ của @prop:imgp-dct. Vậy với $u = c_k c_l^{\mathsf T}$, ánh xạ $D^{\mathsf T} D$ áp dụng $T$ dọc theo các cột và dọc theo các hàng rồi cộng hai kết quả. $N^2$ ảnh này là một cơ sở trực chuẩn gồm các vectơ riêng, với các trị riêng $4 - 2\cos\frac{\pi k}{N} - 2\cos\frac{\pi l}{N}$. Trị riêng lớn nhất ứng với $k = l = N - 1$. Nó là
$$ 4 + 4 \cos \frac\pi N = 8 \cos^2 \frac{\pi}{2N} . $$
Đây là hằng số nhỏ nhất. Nó nhỏ hơn $8$ và tiến đến $8$ khi $N \to \infty$.
:::

::: solution exr:imgp-box
Ta đoán rằng mọi bước nhảy đều còn lại. Cho $p$ tăng tuyến tính từ $0$ lên $1$ trên $n_1$ số không ở bên trái. Trên phần hộp cho nó giảm tuyến tính từ $1$ xuống $-1$, và trên $n_2$ số không ở bên phải cho nó tăng về $0$. Vậy $(D^{\mathsf T} p)[j] = p[j-1] - p[j]$ là $-\frac{1}{n_1}$, $\frac2w$ và $-\frac{1}{n_2}$ trên ba phần. Khi đó $u = f - \lambda D^{\mathsf T} p$ có các giá trị
$$ \frac{\lambda}{n_1} , \qquad h - \frac{2\lambda}{w} , \qquad \frac{\lambda}{n_2} . $$
Trường này chấp nhận được, với $p = 1$ tại bước nhảy lên và $p = -1$ tại bước nhảy xuống. Vậy phần 3 của @thm:imgp-chambolle áp dụng được nếu $h - \frac{2\lambda}{w}$ ít nhất bằng $\frac{\lambda}{n_1}$ và ít nhất bằng $\frac{\lambda}{n_2}$. Điều này có nghĩa là $\lambda \big( \frac2w + \frac{1}{\min(n_1, n_2)} \big) \le h$. Hộp càng hẹp thì càng mất nhiều độ cao.

Trong ví dụ, điều kiện là $1.25 \le 3$. Nghiệm bằng $0.25$ ở hai bên và bằng $2$ trong hộp.
:::

::: solution exr:imgp-wiener
Ta viết $x, y, z$ cho các điểm ảnh và $k$ cho các tần số, tất cả đều có hai thành phần, và viết $e_k(x)$ thay cho $\omega_M^{k_1 x_1} \omega_N^{k_2 x_2}$. Vậy $\hat f[k] = \sum_x f[x] e_k(x)$.

1. Với $y = x + z$ ta được
$$ \mathbb{E} \, \overline{\hat f[k]} \, \hat f[k'] = \sum_x \sum_y r_f[y - x] \, \overline{e_k(x)} \, e_{k'}(y) = \sum_z r_f[z] \, e_{k'}(z) \sum_x \overline{e_k(x)} \, e_{k'}(x) . $$
Tổng cuối là $0$ với $k \ne k'$ và là $MN$ với $k = k'$. Vậy kỳ vọng là $MN \, S_f[k]$ với $k = k'$. Điều tương tự đúng với $w$, và mọi tích của một hệ số của $f$ với một hệ số của $w$ có kỳ vọng $0$.

2. Biến đổi của $Vg - f$ là $\hat v \hat g - \hat f$ với $\hat g = \hat h \hat f + \hat w$. Theo phần 1, $\mathbb{E} \, \overline{\hat g[k']} \, (\hat v \hat g - \hat f)[k] = 0$ với $k \ne k'$, và với $k = k'$ nó là
$$ MN \big( \hat v \, (|\hat h|^2 S_f + S_w) - \overline{\hat h} \, S_f \big) = 0 $$
theo cách chọn $\hat v$. Các phần tử của $Vg - f$ và của $g$ là các tổ hợp tuyến tính của các biến đổi này, và $g$ là thực. Vậy $\mathbb{E}\,(Vg - f)[x] \, g[y] = 0$.

3. Mặt nạ $v$ là thực, vì $\hat h[-k] = \overline{\hat h[k]}$, còn $S_f$ và $S_w$ là thực và chẵn. Viết $Bg - f = (B - V)g + (Vg - f)$. Các phần tử của $(B - V) g$ là các tổ hợp tuyến tính của các $g[y]$, nên các số hạng chéo có kỳ vọng $0$. Đây là đẳng thức của phần 3. Vậy $V$ là một ánh xạ tốt nhất.

Cho $B$ là một ánh xạ tốt nhất khác. Khi đó $C = B - V$ có $\mathbb{E} \lVert Cg \rVert^2 = 0$. Với mỗi hàng $c$ của $C$, điều này cho $0 = \mathbb{E} \langle c, g \rangle^2 = \frac{1}{MN} \sum_k |\hat c[k]|^2 (|\hat h[k]|^2 S_f[k] + S_w[k])$, theo phần 1 và đẳng thức Parseval. Mọi thừa số trong ngoặc đều dương, nên $\hat c = 0$ và $c = 0$. Vậy $B = V$.

Để tìm sai số nhỏ nhất, đặt $q = |\hat h|^2 S_f + S_w$. Phần 1 cho $\mathbb{E} |\hat v \hat g - \hat f|^2 = MN (|\hat v|^2 q - 2 \operatorname{Re}(\hat v \hat h) S_f + S_f) = MN \big( S_f - \frac{|\hat h|^2 S_f^2}{q} \big) = MN \frac{S_f S_w}{q}$. Theo đẳng thức Parseval, $\mathbb{E} \lVert Vg - f \rVert^2$ là $\frac{1}{MN}$ lần tổng theo $k$. Chia cho $MN$ điểm ảnh.
:::

::: hint exr:imgp-zero-crossings
Với phần 1, dùng @eq:imgp-heat và phần 1 của @prop:imgp-scale-space với $f$ là hằng. Với phần 2, $\Delta G_s$ là tổng của hai mặt nạ tách biến, như trong @eq:imgp-laplace-mask, và bản thân nó không phải là một tích. Với phần 3, bắt đầu từ @sec:imgp-edges: với $R = 20$ và $s = 2$, hai khoảng cách là $19.90$ và $20.10$. Tính chúng với các giá trị khác và so sánh khoảng chênh với $\frac{s^2}{R}$. Với phần 4, tìm một điểm mà tại đó độ dốc của một đường cong đi lên là nhỏ nhất.
:::

::: hint exr:imgp-scale-axioms
Với phần 1, viết $k = k_{1/n} * \dots * k_{1/n}$ với $n$ thừa số. Vậy $k$ là mật độ của $\frac{1}{\sqrt n}(X_1 + \dots + X_n)$ với các $X_i$ độc lập có mật độ $k$. Sau đó cho $n \to \infty$ trong @thm:clt.
:::

::: solution exr:imgp-compute
Các sai số là $0.393$, $0.216$, $0.112$, $0.074$ và $0.063$. Từ khoảng $64$ góc trở đi, sai số giảm chậm. Phần còn lại có ba nguyên nhân. Dải tần số $|\sigma| \le \frac{1}{2d}$ không thể hiện được các bước nhảy của bức ảnh, các điểm ảnh tạo thành một lưới, và bốn góc của hình vuông nằm ngoài hình tròn $|x| \le 1$ mà các hình chiếu phủ được.

Đoạn mã này tạo bức ảnh `f` và ảnh dựng lại `g` của nó từ `angles` hình chiếu, với $n = 64$. Sai số là `RMS(f, g)`.

```go file=examples/C6/imaging/radon.go region=rebuild
d := 1 / float64(n)
x := func(j int) float64 { return float64(2*j+1-n) * d }
back := BackProject(Sinogram(e, angles, n, d), d)
f = New(n, n, func(i, j int) float64 { return Value(e, x(j), -x(i)) })
g = New(n, n, func(i, j int) float64 { return back(x(j), -x(i)) })
```
:::

::: solution exr:imgp-lean
Bổ đề `Real.exp_add` biến tích thành một hàm mũ duy nhất.

```lean
import Mathlib

example (x y : ℝ) :
    Real.exp (-x ^ 2) * Real.exp (-y ^ 2) = Real.exp (-(x ^ 2 + y ^ 2)) := by
  rw [← Real.exp_add]
  congr 1
  ring
```

Nó thuộc về mệnh đề đảo, và mệnh đề đảo thì dễ: hàm Gauss là một tích, và nó chỉ phụ thuộc vào $x^2 + y^2$. Định lý nói rằng không có gì khác có cả hai tính chất.
:::
