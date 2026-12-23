---
title: "Lời giải"
source: content/P8-high-dimensional-probability/04-convex-distance/solutions.md
source_hash: "7894313f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tcd-opening
1. Đó là điểm có $n$ tọa độ bằng $1$. Khoảng cách từ điểm này đến $A$ là $\sqrt{5000} = 70.7$. Khoảng cách đến $K$ là $\frac{5000}{\sqrt{10000}} = 50$, theo @eq:tcd-hull-distance với $k = 5000$.
2. Cho $w \in K$, và gọi $I$ là tập gồm $m$ chỉ số mà tại đó $x$ có tọa độ bằng $1$. Mỗi điểm của $A$ có không quá $\frac n2$ tọa độ bằng $1$, nên $\sum_{i \in I} (1 - w_i) \ge m - \frac n2 = k$. Theo bất đẳng thức Cauchy-Schwarz, $k \le \sqrt m \, \lvert x - w \rvert$. Vậy $\lvert x - w \rvert \ge k/\sqrt m = \lvert x - z \rvert$.
:::

::: answer chk:tcd-distance
1. Các vectơ sai khác lần lượt là $(1, 0)$, rồi $(1, 1)$, rồi cả hai vectơ $(1, 0)$ và $(0, 1)$. Các khoảng cách là $1$, $\sqrt2$ và $\frac1{\sqrt2}$.
2. Mỗi $y \in A$ khác $x$ ở tọa độ thứ nhất, và có một $y$ chỉ khác $x$ ở tọa độ đó. Vậy $d_H(x, A) = 1$, và khoảng cách không vượt quá $1$. Với các giá $\alpha = (1, 0, \ldots, 0)$, ta đạt được $1$.
:::

::: answer chk:tcd-inequality
1. Hai lần. Kỳ vọng theo $X'$ với $\omega$ cố định dùng giả thiết quy nạp cho phân phối $\mathbb{P}'$, và phân phối này không phụ thuộc vào $\omega$. Sau đó kỳ vọng theo $X_{n+1}$ là kỳ vọng của $I(X_{n+1})$.
2. Với $\lambda = 1$, cận là $1/p(\omega)$, và kỳ vọng của cận này theo $\omega$ có thể vô hạn. Với $\lambda = 0$, cận là $e^{1/4}/q$, và thừa số $e^{1/4} > 1$ lại xuất hiện trong mỗi bước của phép quy nạp.
:::

::: answer chk:tcd-convex
1. Có. Hàm $-f$ lồi và $1$-Lipschitz, có trung vị $-Mf$, và $\lvert -f + Mf \rvert = \lvert f - Mf \rvert$.
2. Hàm này không lồi trên $[0, 1]^n$: nó bằng $0$ tại hai đỉnh của $A$ và có thể dương tại trung điểm của chúng. Với bao lồi $K$ của $A$, hàm $d(x, K)$ lồi và $1$-Lipschitz, nên ta áp dụng được định lý.
:::

::: answer chk:tcd-certificate
1. Cho $j$ là một chỉ số có $x_j = \max_i x_i$. Đặt $\alpha_j(x) = 1$ và $\alpha_i(x) = 0$ với các chỉ số khác. Nếu $x_j = y_j$ thì $f(y) \ge x_j = f(x)$. Nếu không, tổng bằng $1$, và $f(x) \le 1 \le f(y) + 1$.
2. Khi đó tổng là $d_H(x, y)$, và mỗi lần đổi một tọa độ làm $L$ giảm không quá $1$. Ở đây $\sigma^2 = n$, nên cửa sổ có cỡ $\sqrt n$, như với hiệu bị chặn.
:::

::: answer chk:tcd-tour
Lộ trình đi theo các cạnh có độ dài $4$, và đây là lộ trình ngắn nhất: mỗi lộ trình khác dùng cả hai đường chéo và có độ dài $2 + 2\sqrt2$. Tổng bình phương các bước là $4$. Vậy hằng số của @lem:tcd-squares cũng đạt được ở đây.
:::

::: answer chk:tcd-limits
1. Martingale của phương pháp hiệu bị chặn bắt đầu tại kỳ vọng và kết thúc tại $f(X)$. Khoảng cách lồi so sánh $\{f \le a\}$ với $\{f \ge a + t\}$, và ta cần biết xác suất của một trong hai tập này. Với trung vị, xác suất đó ít nhất là $\frac12$.
2. Bất đẳng thức $n^{1/4} > 2n^{1/6}$ có nghĩa là $n^{1/12} > 2$, tức là $n > 2^{12} = 4096$.
:::

::: answer chk:tcd-computing
1. Khi đó $0$ là một trong các vectơ sai khác, và nó là vectơ ngắn nhất. Bước 2 trả về hai cận $0$ và $0$.
2. Tích trong nhỏ nhất là tích trong của $v$ và $(0, 0, 1)$. Nó bằng $0$, nên hai cận là $0$ và $\frac1{\sqrt2} = 0.707$. Giá trị đúng là $\frac1{\sqrt3} = 0.577$.
:::

## Bài tập

::: solution exr:tcd-by-hand
1. Các vectơ sai khác là $(1, 0, 0)$ và $(0, 1, 0)$, nên $d_H(x, A) = 1$. Điểm của bao lồi gần $0$ nhất là $(\frac12, \frac12, 0)$, và $d_T(x, A) = \frac1{\sqrt2} = 0.707$.
2. Theo @prop:tcd-hull, $\alpha = \frac1{\sqrt2} (1, 1, 0)$. Mỗi điểm của $A$ có giá $\frac1{\sqrt2}$. Tọa độ thứ ba có giá $0$, vì cả hai điểm của $A$ đều trùng với $x$ ở đó.
3. Bây giờ các vectơ sai khác là ba vectơ đơn vị của các trục. Điểm gần nhất là $\frac13(1, 1, 1)$, và khoảng cách là $\frac1{\sqrt3} = 0.577$.
:::

::: solution exr:tcd-one-point-set
Theo @ex:tcd-one-point, $d_T(X, A)^2 = d_H(X, y)$ là một tổng của $n$ bit độc lập, mỗi bit bằng $1$ với xác suất $1 - \frac1m$. Vậy tích cần tính là $m^{-n} \big( \frac1m + ( 1 - \frac1m ) e^{1/4} \big)^n \le \big( \frac1m e^{1/4} \big)^n < 1$, vì $e^{1/4} < 1.29 < 2 \le m$.
:::

::: solution exr:tcd-maximum
1. Có, cho cả hai câu hỏi. Giá trị lớn nhất của các hàm tuyến tính là một hàm lồi. Nếu $x_j = \max_i x_i$ thì $f(x) - f(y) \le x_j - y_j \le \lvert x - y \rvert$, và điều này cũng đúng khi đổi chỗ $x$ và $y$.
2. Cận là $4e^{-t^2/4}$. Cận này nhỏ hơn $1$ chỉ khi $t > 2\sqrt{\log4} = 2.355$. Nhưng $f$ nhận giá trị trong $[0, 1]$, nên $\lvert f(X) - Mf \rvert \le 1$. Với hàm này, định lý không cho thông tin gì.
:::

::: solution exr:tcd-hamming
1. Ta có $d_H(0, A) = 1$. Các vectơ sai khác là $n$ vectơ đơn vị của các trục, và điểm gần nhất của bao lồi là $\frac1n(1, \ldots, 1)$. Vậy $d_T(0, A) = \frac1{\sqrt n}$. Đây là cận dưới trong @eq:tcd-compare. Cận trên là $1$.
2. Nếu $d_H(x, A) \ge s$ thì $d_T(x, A) \ge s/\sqrt n$ theo @eq:tcd-compare. Vậy định lý và bất đẳng thức Markov cho cận $e^{-s^2/(4n)}$.
:::

::: solution exr:tcd-hull
1. Đặt $U = \{u_1, \ldots, u_k\}$. Tập các trọng số $\lambda$ với $\lambda_j \ge 0$ và $\sum \lambda_j = 1$ đóng và bị chặn trong $\mathbb{R}^k$, nên nó compact. Ảnh $V$ của tập này qua ánh xạ liên tục $\lambda \mapsto \sum \lambda_j u_j$ là compact. Trung bình của hai điểm của $V$ lại là một điểm của $V$, nên $V$ lồi. Hàm liên tục $\lvert \cdot \rvert$ có giá trị nhỏ nhất trên $V$.
2. Cho $v = \sum \lambda_j u_j$. Số nhỏ nhất không vượt quá mỗi trung bình, nên $\min_{u \in U} \langle \alpha, u \rangle \le \sum \lambda_j \langle \alpha, u_j \rangle = \langle \alpha, v \rangle \le \lvert \alpha \rvert \lvert v \rvert = \lvert v \rvert$. Lấy cận trên đúng theo $\alpha$, ta được $d_T(x, A) \le \lvert v \rvert$ với mọi $v \in V$.
3. Theo @thm:lsp-projection, điểm $v$ của tập lồi đóng $V$ gần $0$ nhất thỏa mãn $\langle 0 - v, u - v \rangle \le 0$ với mọi $u \in V$. Vậy $\langle v, u \rangle \ge \lvert v \rvert^2$. Các tọa độ của $v$ không âm, vì các tọa độ của mọi vectơ sai khác đều không âm. Vậy $\alpha = v/\lvert v \rvert$ là một cách chọn được phép, và $\min_{u \in U} \langle \alpha, u \rangle \ge \lvert v \rvert$. Cùng với phần 2, ta được $d_T(x, A) = \lvert v \rvert$, và cận trên đúng đạt được tại $\alpha$. Khi $v = 0$, phần 2 cho $d_T(x, A) \le 0$, và ta luôn có $d_T \ge 0$. Vậy cả hai vế bằng $0$.
:::

::: solution exr:tcd-exponent
1. Đạo hàm theo $\lambda$ là $-\log r - \frac12(1 - \lambda)$, và đạo hàm cấp hai là $\frac12 > 0$. Đạo hàm bằng $0$ khi $\lambda = 1 + 2\log r$. Số này thuộc $[0, 1]$ khi và chỉ khi $r \ge e^{-1/2}$. Khi $r < e^{-1/2}$, đạo hàm dương trên $[0, 1]$, nên $\lambda = 0$ là cách chọn tốt nhất.
2. Với $\lambda = 0$, vế trái của @eq:tcd-exponent là $e^{1/4} < 1.285$. Vế phải ít nhất là $2 - e^{-1/2} > 1.39$.
3. Với $\lambda = 1 - 2y$, lôgarit của vế trái là $\lambda y + \frac14 (2y)^2 = y - 2y^2 + y^2 = y - y^2$. Vậy khẳng định là $y - y^2 \le \log(2 - e^{-y})$, tức là $g(y) \ge 0$. Đặt $w = e^{-y} \in (0, 1]$. Khi đó
$$ g'(y) = \frac w{2 - w} - 1 + 2y , \qquad g''(y) = 2 - \frac{2w}{(2 - w)^2} . $$
Vậy $g(0) = 0$ và $g'(0) = 0$. Vì $w \le 1 \le (2 - w)^2$, ta có $g'' \ge 0$. Vậy $g' \ge 0$ và $g \ge 0$ với $y \ge 0$.
:::

::: solution exr:tcd-mean
1. Một hàm Lipschitz trên $[0, 1]^n$ thì bị chặn, nên $Y$ khả tích. Theo @thm:fub-tonelli, $\lvert \mathbb{E}Y - Mf \rvert \le \mathbb{E}\lvert Y - Mf \rvert = \int_0^\infty \mathbb{P}(\lvert Y - Mf \rvert \ge t) \, dt$, và xác suất này không vượt quá $\min(1, 4e^{-t^2/4})$. Đặt $a = 2\sqrt{\log4}$, nên $4e^{-a^2/4} = 1$. Tích phân từ $0$ đến $a$ bằng $a$. Với phần còn lại,
$$ \int_a^\infty 4e^{-t^2/4} \, dt \le \int_a^\infty \frac ta \, 4e^{-t^2/4} \, dt = \frac2a \cdot 4e^{-a^2/4} = \frac2a . $$
Tổng là $a + \frac2a = 2.355 + 0.849 < 3.21$.
2. Nếu $e^{-u/2} \ge \frac12$ thì $2e^{-u/2} \ge 1$. Nếu $e^{-u/2} < \frac12$ thì $4e^{-u} = 4e^{-u/2}e^{-u/2} < 2e^{-u/2}$. Với $u = \frac{t^2}4$, ta được $\mathbb{P}(\lvert Y - Mf \rvert \ge t) \le 2e^{-t^2/8}$. Phần 1 của @lem:cms-median-mean với $K^2 = 8$ cho cận $2e^{-t^2/96}$ đối với khoảng cách đến kỳ vọng.
:::

::: solution exr:tcd-eigenvalue
1. Theo định lý phổ (@thm:spectral-real), $\lambda_1 = \max_{\lvert v \rvert = 1} \langle Rv, v \rangle$. Với $v$ cố định, đây là một hàm tuyến tính của các phần tử, nên giá trị lớn nhất là một hàm lồi. Với hai ma trận, $\langle Rv, v \rangle \le \langle R'v, v \rangle + \lVert R - R' \rVert$. Vậy $\lvert \lambda_1(R) - \lambda_1(R') \rvert \le \lVert R - R' \rVert$. Theo @thm:norm-sigma, bình phương của số này không vượt quá $\sum_{i,j} (r_{ij} - r'_{ij})^2 \le 2\sum_{i \le j} (r_{ij} - r'_{ij})^2$, vì mỗi phần tử nằm ngoài đường chéo xuất hiện hai lần.
2. Trong dạng đổi thang của @thm:tcd-convex, khoảng có độ dài $\ell = 2K$, còn hằng số Lipschitz là $L = \sqrt2$. Vậy $4\ell^2L^2 = 32K^2$.
:::

::: solution exr:tcd-measurable
1. Tập $U(x^{(k)}, A)$ là một trong hữu hạn tập con của $\{0, 1\}^n$. Một trong các tập con đó xuất hiện với vô số $k$. Ta lấy các $k$ này.
2. Chọn $y^{(k)} \in A$ sao cho $h(x^{(k)}, y^{(k)}) = u$. Vì $A$ compact, ta có thể lấy một dãy con sao cho $y^{(k)} \to y \in A$. Nếu $u_i = 0$ thì $x^{(k)}_i = y^{(k)}_i$ với mọi $k$, nên $x_i = y_i$ và $h(x, y)_i = 0$. Nếu $u_i = 1$ thì không có gì phải chứng minh.
3. Theo @prop:tcd-hull, có một điểm $v = \sum_j \lambda_ju_j$ trong bao lồi của $U$ sao cho $\lvert v \rvert = d_T(x^{(k)}, A) \le a$, và điểm này là như nhau với mọi $k$. Với mỗi $u_j$, lấy điểm $y_j$ của phần 2. Khi đó $\sum_j \lambda_j h(x, y_j)$ thuộc $V(x, A)$. Mỗi tọa độ của điểm này nằm giữa $0$ và tọa độ tương ứng của $v$, nên $d_T(x, A) \le \lvert v \rvert \le a$. Vậy tập $\{ d_T(\cdot, A) \le a \}$ đóng. Khi $a < 0$, tập này rỗng, nên $d_T(\cdot, A)$ là một hàm Borel.
:::

::: solution exr:tcd-squares
1. Khi $p = P$ hoặc $p = Q$, ta có đẳng thức. Với các điểm $p$ khác, góc tại $p$ của tam giác có các đỉnh $P$, $p$ và $Q$ ít nhất là $90$ độ, vì $D$ nằm trong hình tròn có đường kính nối $P$ với $Q$. Vậy $\langle P - p, Q - p \rangle \le 0$, và
$$ \lvert P - Q \rvert^2 = \lvert P - p \rvert^2 + \lvert p - Q \rvert^2 - 2 \langle P - p, Q - p \rangle \ge \lvert P - p \rvert^2 + \lvert p - Q \rvert^2 . $$
2. Nếu không có điểm đã cho nào trong $D$, ta lấy bước từ $P$ đến $Q$. Nếu mọi điểm đã cho nằm ở cùng một vị trí $p$, ta dùng phần 1. Trong mọi trường hợp khác, cắt $D$ bằng đường cao hạ từ $R$. Hai phần lại là các tam giác vuông cân. Các cạnh huyền của chúng, từ $P$ đến $R$ và từ $R$ đến $Q$, có độ dài $c/\sqrt2$. Xếp các điểm nằm trên đường cắt vào phần thứ nhất. Sau hữu hạn lần cắt, mỗi tam giác nhỏ đến mức mọi điểm đã cho nằm trong nó đều ở cùng một vị trí, nên ta có thể dùng khẳng định cho hai phần. Hai đường đi gộp lại có tổng bình phương các bước không vượt quá $\frac{c^2}2 + \frac{c^2}2 = c^2$.

   Bây giờ bỏ điểm dừng tại $R$. Gọi $p$ là điểm dừng ngay trước $R$ và $q$ là điểm dừng ngay sau $R$. Hai điểm này thuộc $D$, nên $\langle p - R, q - R \rangle \ge 0$, vì góc của $D$ tại $R$ là $90$ độ. Vậy $\lvert p - q \rvert^2 \le \lvert p - R \rvert^2 + \lvert R - q \rvert^2$, và tổng không tăng.
3. Cắt hình vuông theo đường chéo từ $P = (0, 0)$ đến $Q = (1, 1)$. Cả hai tam giác có cạnh huyền $\sqrt2$. Phần 2 cho một đường đi từ $P$ đến $Q$ qua các điểm của tam giác thứ nhất và một đường đi từ $Q$ đến $P$ qua các điểm còn lại. Gộp lại, chúng có tổng không vượt quá $2 + 2 = 4$. Bỏ các điểm dừng $P$ và $Q$ như trong phần 2, vì các góc của hình vuông là $90$ độ. Khi $N \ge 2$, đây là một lộ trình của các điểm. Khi $N = 1$, bước duy nhất có độ dài $0$.
:::

::: solution exr:tcd-bins
1. Lần lượt xếp từng đồ vật vào thùng hiện tại, và mở một thùng mới khi một đồ vật không còn vừa. Gọi $m$ là số thùng. Hai thùng liên tiếp có tổng trọng lượng lớn hơn $1$, nên $w \ge \lfloor \frac m2 \rfloor \ge \frac{m - 1}2$, tức là $m \le 2w + 1$.
2. Lấy một cách xếp tốt nhất cho $y$. Cách xếp này có chỗ cho mỗi đồ vật $i$ có $x_i = y_i$. Xếp các đồ vật còn lại như trong phần 1. Tổng trọng lượng của chúng là $w = \sum_i x_i \mathbf{1}_{x_i \ne y_i}$, nên chúng cần không quá $2w + 1$ thùng mới.
3. Hàm $B$ là hàm Borel, vì $\{ B \le k \}$ là một hợp hữu hạn các tập đóng, mỗi tập ứng với một cách phân chia các đồ vật. Giả sử $A = \{ B \le a \}$ khác rỗng, $B(x) \ge a + 1 + t$ và $y \in A$. Theo phần 2, ta có $2\sum_i x_i \mathbf{1}_{x_i \ne y_i} \ge t$. Vectơ $2x$ có độ dài không vượt quá $2b\sqrt n$, và khác $0$. Vậy $d_T(x, A) \ge \frac t{2b\sqrt n}$, và @cor:tcd-borel cho
$$ \mathbb{P}(B(X) \le a) \, \mathbb{P}(B(X) \ge a + 1 + t) \le e^{-t^2/(16b^2n)} . $$
Lấy $a = M$ và $a = M - 1 - t$, rồi cộng hai đuôi.
:::

::: solution exr:tcd-tour-mean
1. Gọi $s_1, \ldots, s_N$ là các bước của lộ trình trong @lem:tcd-squares. Khi đó $T(x) \le \sum s_i \le \sqrt N \, \big( \sum s_i^2 \big)^{1/2} \le 2\sqrt N$.
2. Cố định $X_i = x$. Hình tròn bán kính $r$ quanh $x$ phủ một phần của hình vuông có diện tích không vượt quá $\pi r^2 \le 1$. Vậy mỗi điểm khác nằm ngoài hình tròn này với xác suất ít nhất là $1 - \pi r^2$, và $N - 1$ điểm khác đó độc lập. Trong một lộ trình, mỗi điểm $X_i$ có một bước rời khỏi nó. Khi $N \ge 2$, bước này đi đến một điểm có chỉ số khác, nên độ dài của bước ít nhất là $D_i$. Lấy tổng theo $i$, ta được $T(X) \ge \sum_i D_i$.
3. Theo @thm:fub-tonelli và phần 2, với $\sqrt\pi \, r = \sin\varphi$,
$$ \mathbb{E}D_i \ge \int_0^{1/\sqrt\pi} (1 - \pi r^2)^{N-1} \, dr = \frac1{\sqrt\pi} \int_0^{\pi/2} \cos^{2N-1}\varphi \, d\varphi = \frac{J_{2N-1}}{\sqrt\pi} . $$
Các số $J_k$ giảm theo $k$, nên $J_{2N-1}^2 \ge J_{2N-1}J_{2N} = \frac\pi{4N}$. Từ đó $\mathbb{E}D_i \ge \frac1{2\sqrt N}$, và $\mathbb{E} \, T(X) \ge N \cdot \frac1{2\sqrt N} = \frac12 \sqrt N$.

Gợi ý suy ra từ $kJ_k = (k-1)J_{k-2}$ (tích phân từng phần): tích $kJ_{k-1}J_k$ không phụ thuộc vào $k$, và với $k = 1$ nó bằng $J_0J_1 = \frac\pi2$.
:::

::: solution exr:tcd-lower-tail
1. Đó là tập $A = \{ f \le Mf - t \}$, tập mà ta đo khoảng cách đến nó. Trong @eq:tcd-two-levels, tính lồi của $f$ chỉ được dùng để suy ra tính lồi của $\{ f \le a \}$. Phần còn lại chỉ dùng tính $1$-Lipschitz của $f$. Vậy định lý đúng nếu mọi tập $\{ f \le a \}$ đều lồi.
2. Hàm $f \le 0$ bằng $0$ trên $A$, và $\mathbb{P}(A) > \frac12$, nên $Mf = 0$. Theo @sec:tcd-opening, $f(X) \le -n^{1/4}$ nếu $X$ có ít nhất $\frac n2 + \sqrt n$ tọa độ bằng $1$, và xác suất này tiến tới $0.023$. Chứng minh cần tính lồi của $\{ f \le -n^{1/4} \}$. Khi $n$ lớn, tập này không lồi, vì nếu không thì cận $2e^{-\sqrt n/4}$ sẽ đúng, mà cận này tiến tới $0$. Vậy không thể dùng @lem:tcd-convex-set.
:::

::: solution exr:tcd-banach
1. Khi $\lVert \varphi \rVert \le 1$, ta có $\varphi(v_i)^2 \le \lVert v_i \rVert^2$, nên $\sigma^2 \le \sum \lVert v_i \rVert^2$. Với $x$ và $y$ cho trước, có một phiếm hàm $\varphi$ sao cho $\lVert \varphi \rVert \le 1$ và $\varphi\big( \sum (x_i - y_i)v_i \big) = \lVert \sum (x_i - y_i)v_i \rVert$ (@thm:hahn-norming). Vậy
$$ g(x) - g(y) \le \Big\lVert \sum (x_i - y_i)v_i \Big\rVert = \sum (x_i - y_i)\varphi(v_i) \le \sigma \lvert x - y \rvert . $$
   Hàm $g$ lồi theo bất đẳng thức tam giác. Dạng đổi thang của @thm:tcd-convex với $\ell = 2$ và $L = \sigma$ cho ta @cor:tcd-banach.
2. Cho $\lVert \varphi \rVert \le 1$ và $w = (\varphi(v_1), \ldots, \varphi(v_n)) \ne 0$. Với $c > 0$ nhỏ, điểm $x = cw$ thuộc $[-1, 1]^n$, và $g(x) - g(0) \ge \varphi\big( \sum x_iv_i \big) = c \lvert w \rvert^2 = \lvert w \rvert \lvert x \rvert$. Vậy không có hằng số Lipschitz nào nhỏ hơn $\lvert w \rvert$, và cận trên đúng của $\lvert w \rvert$ là $\sigma$.
3. Kỳ vọng là hằng số tốt nhất theo nghĩa bình phương trung bình, nên
$$ \mathbb{E}Z^2 - (\mathbb{E}Z)^2 \le \mathbb{E}(Z - M)^2 = \int_0^\infty 2t \, \mathbb{P}(\lvert Z - M \rvert \ge t) \, dt \le \int_0^\infty 8t \, e^{-t^2/(16\sigma^2)} \, dt = 64\sigma^2 . $$
:::

::: solution exr:tcd-constant
1. Cho $x$ có $j \ge np + bs_n$ tọa độ bằng $1$, và gọi $m$ là số nguyên lớn nhất thỏa mãn $m \le np - as_n$. Khi $n$ đủ lớn, ta có $m \ge 0$. Theo @eq:tcd-levels, $d_T(x, A) = \frac{j-m}{\sqrt j} = \sqrt j - \frac m{\sqrt j}$. Biểu thức này tăng theo $j$ và giảm theo $m$. Vậy nó không nhỏ hơn giá trị tại $j = np + bs_n$ và $m = np - as_n$, tức là $\frac{(a+b)s_n}{\sqrt{np + bs_n}}$.
2. Theo @thm:clt, $\mathbb{P}(A) \to \Phi(-a)$, và xác suất có ít nhất $np + bs_n$ tọa độ bằng $1$ tiến tới $\Phi(-b)$. Hơn nữa $\frac{s_n^2}{np + bs_n} \to 1 - p$. Kỳ vọng không nhỏ hơn phần đóng góp của các điểm trong phần 1. Khi qua giới hạn, phần đóng góp này ít nhất là $\Phi(-b) \, e^{\kappa(1-p)(a+b)^2}$.
3. Với $a \ge 0$ ta có $\Phi(-a) \ge \int_a^{a+1} \frac1{\sqrt{2\pi}} e^{-u^2/2} \, du \ge \frac1{\sqrt{2\pi}} e^{-(a+1)^2/2}$, và tương tự với $b$. Vậy lôgarit của cận dưới ở phần 2 ít nhất là $\kappa'(a + b)^2 - \frac{a^2 + b^2}2 - (a + b) - 1 - \log(2\pi)$. Với $b = \frac{2\kappa'a}{1 - 2\kappa'}$ ta có $a + b = \frac a{1 - 2\kappa'}$. Phần chứa các bình phương là
$$ a^2 \Big( \frac{\kappa' - 2\kappa'^2}{(1 - 2\kappa')^2} - \frac12 \Big) = a^2 \Big( \frac{\kappa'}{1 - 2\kappa'} - \frac12 \Big) = \frac{(4\kappa' - 1) \, a^2}{2(1 - 2\kappa')} . $$
Phần này dương khi $\frac14 < \kappa' < \frac12$ và tăng như $a^2$, nên cận dưới tiến tới vô cực khi $a \to \infty$. Lấy $a$ đủ lớn, rồi lấy $n$ đủ lớn, ta được $\mathbb{P}(A) \, \mathbb{E} \, e^{\kappa d_T(X, A)^2} > 1$.
:::

::: solution exr:tcd-passage
1. Đường đi thẳng có $n$ cạnh, nên $T_n \le n$. Một đường đi có nhiều hơn $n/\delta$ cạnh thì có thời gian lớn hơn $n$. Vậy chỉ cần xét các đường đi có không quá $n/\delta$ cạnh. Có hữu hạn đường đi như vậy, và một trong số đó có thời gian nhỏ nhất. Mọi cạnh của chúng nằm trong một hộp hữu hạn.
2. Lấy $S$ là tích của các khoảng $[\delta, 1]$ theo các cạnh của hộp này. Hàm $T_n$ liên tục trên $S$, vì nó là giá trị nhỏ nhất của hữu hạn tổng. Cho $x, y \in S$. Ứng với các giá trị $y$, thời gian của đường đi $\pi(x)$ không vượt quá $T_n(x) + \sum_{k \in \pi(x)} \mathbf{1}_{x_k \ne y_k}$, vì mỗi thời gian không vượt quá $1$. Vậy $T_n(y) \le T_n(x) + \sum_k \alpha_k(x) \mathbf{1}_{x_k \ne y_k}$, và đây là @eq:tcd-weights cho $f = -T_n$. Đường đi $\pi(x)$ không dùng cạnh nào hai lần, vì nếu bỏ một vòng thì ta bớt được ít nhất $\delta$. Vậy $\lvert \alpha(x) \rvert^2$ là số cạnh của $\pi(x)$, nên ta lấy được $\sigma^2 = \frac n\delta$. Bây giờ dùng @thm:tcd-weights và cộng hai đuôi.

Nếu không có giả thiết $X_k \ge \delta$, ta cần một cận cho số cạnh của đường đi tốt nhất. Harry Kesten có các cận như vậy, và ông chặn các dao động của $T_n$ bằng một martingale [@kesten1993].
:::

::: solution exr:tcd-random-set
1. Với các tập của `TestRandomSets`, kết quả là

| Số điểm của $A$ | $\mathbb{P}(A)$ | tích | $d_T$ lớn nhất | $d_H$ lớn nhất | tích với $\frac1{10}$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | $0.010$ | $0.014$ | $1.66$ | $5$ | $0.051$ |
| $50$ | $0.049$ | $0.057$ | $1.16$ | $3$ | $0.003$ |
| $100$ | $0.098$ | $0.108$ | $0.95$ | $3$ | $0.384$ |
| $300$ | $0.293$ | $0.305$ | $0.69$ | $2$ | $0.141$ |

2. Các tích nằm ở cột thứ ba và cột cuối. Với các bit có xác suất $\frac1{10}$, điểm $0$ có xác suất $0.349$. Chỉ tập có $100$ điểm chứa điểm này.
3. Mọi tích đều nhỏ hơn $1$, đúng như định lý nói. Với phân phối đều, tích gần với $\mathbb{P}(A)$ nếu $A$ không nhỏ. Vậy với các tập này, bất đẳng thức còn xa mới chặt.
:::

::: solution exr:tcd-lean-patterns
Bình phương của một bit bằng chính bit đó, nên tổng đếm số tọa độ mà tại đó $x$ và $y$ khác nhau. Phát biểu thứ hai là bất đẳng thức Cauchy-Schwarz.

```lean
theorem pattern_sq {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) :
    ∑ i, (if x i ≠ y i then (1 : ℝ) else 0) ^ 2 = hammingDist x y := by
  simp [hammingDist, Finset.card_filter, ite_pow]

example {n : ℕ} {β : Type*} [DecidableEq β] (x y : Fin n → β) (α : Fin n → ℝ)
    (h : ∑ i, α i ^ 2 = 1) :
    (∑ i, α i * if x i ≠ y i then (1 : ℝ) else 0) ^ 2 ≤ hammingDist x y := by
  have hc := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ α
    (fun i => if x i ≠ y i then (1 : ℝ) else 0)
  rw [h, one_mul, pattern_sq] at hc
  exact hc
```
:::
