---
title: "Lời giải"
source: content/T8-diophantine-approximation/01-dirichlet/solutions.md
source_hash: "f9d95de3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dgeo-opening
1. Ta có $12\sqrt2 = 16.970\ldots$ và $12\sqrt3 = 20.784\ldots$, nên $E(12) = 0.215\ldots$. Số này lớn hơn $E(7) = 0.124\ldots$.
2. Các sai số với $q = 1, \dots, 6$ là $\frac12, \frac13, \frac12, \frac13, \frac12, 0$. Vậy các mẫu số tốt nhất là $1$, $2$ và $6$.
3. Cho $a$ và $b$ là các số nguyên gần $x$ và $y$ nhất. Khi đó $\lVert x + y \rVert \leq |x + y - a - b| \leq \lVert x \rVert + \lVert y \rVert$. Ta cũng có $\lVert kx \rVert \leq |kx - ka| = |k| \, \lVert x \rVert$.
:::

::: answer chk:dgeo-systems
1. Có $q \in \mathbb{Z}^3$, $q \neq 0$, và $p \in \mathbb{Z}^2$ với $|q|_\infty \leq 8$ và $|Aq - p|_\infty < 8^{-3/2} = 0.044\ldots$.
2. Số mũ này là $\infty$, vì $3 \cdot \sqrt2 - 1 \cdot 3\sqrt2 = 0$ là một hệ thức.
3. Đó là $q = 12$, với $\lVert 12\sqrt2 \rVert = 0.029\ldots$. Với $q < 12$, giá trị nhỏ nhất là $\lVert 5\sqrt2 \rVert = 0.071\ldots$. Định lý với $Q = 20$ cho $q \leq 20$.
:::

::: answer chk:dgeo-bad
1. Nếu mọi tọa độ là hữu tỉ với mẫu số chung $d$ thì $\max_i\lVert d\alpha_i \rVert = 0$. Số này không đạt cận dưới $cd^{-1/n}$.
2. Liên hợp kia của $\sqrt2$ là $-\sqrt2$, nên $C = 1 + 2\sqrt2$. Với $d = 1$ và $n = 1$, ta được $c = \frac1{1 + 2\sqrt2} = 0.261\ldots$.
3. Không. Với $q = (1, 1)$, dạng này có giá trị $1$, nên khoảng cách từ giá trị đó đến số nguyên gần nhất là $0$.
:::

::: answer chk:dgeo-minima
1. Dàn này là tập mọi $(x, y) \in \mathbb{Z}^2$ có $x - y$ chia hết cho $3$. Các điểm của dàn có $|(x, y)|_\infty = 1$ là $\pm(1, 1)$. Điểm $(2, -1)$ cho ta một hướng thứ hai. Vậy $\lambda_1 = 1$ và $\lambda_2 = 2$.
2. Có. Trong dàn $\mathbb{Z}(1, 0) + \mathbb{Z}(\frac12, \frac{\sqrt3}2)$ của các tam giác đều, cả hai cực tiểu bằng $1$.
3. Các vectơ $(\pm\frac12, \pm\frac12, \pm\frac12)$ thuộc dàn và có độ dài $\frac{\sqrt3}2 < 1$. Có ba vectơ độc lập trong số đó, chẳng hạn các vectơ có không quá một dấu trừ, ở vị trí thứ nhất hoặc thứ hai. Mọi vectơ khác không còn lại đều dài hơn. Vậy cả ba cực tiểu bằng $\frac{\sqrt3}2$.
:::

::: answer chk:dgeo-second
1. Ở đây $\lambda_1 = \frac1s$ và $\lambda_2 = s$, nên $\lambda_1\lambda_2\operatorname{vol} K = \pi$. Các cận là $2$ và $4$.
2. Từ $\delta^{n-1}\lambda_n2^n \leq \lambda_1 \cdots \lambda_n\operatorname{vol} K \leq C_n$, ta được $\lambda_n \leq C_n/(2^n\delta^{n-1})$.
3. Với $i = n$, phép tính cho $|Sx|_2 \geq |x|_2/\lambda_n$. Cận dưới này chỉ ít nhất là $1$ nếu $|x|_2 \geq \lambda_n$, và các vectơ ngắn hơn như $v_1$ không thỏa mãn điều đó.
:::

::: answer chk:dgeo-transference
1. Hình elip này là $SB$ với đĩa đơn vị $B$ và ma trận đường chéo $S$ có các phần tử $2$ và $1$. Vậy $K^* = S^{-1}B$ là hình elip $4x^2 + y^2 \leq 1$.
2. Các điểm $(y_1, y_2)$ của $\Lambda^*$ có $2y_1 \in \mathbb{Z}$ và $y_1 + y_2 \in \mathbb{Z}$. Một cơ sở là $(\frac12, -\frac12), (0, 1)$, và đối thể tích là $\frac12$.
3. Ta được $\frac35 \leq \lambda(\alpha) \leq 1$.
:::

::: answer chk:dgeo-kronecker
1. Một số nguyên $a$ có $\frac34a \in \mathbb{Z}$ khi và chỉ khi $a$ chia hết cho $4$. Vậy theo @cor:dgeo-kronecker-relations, đó là các $\beta$ có $4\beta \in \mathbb{Z}$.
2. Điều kiện $a_1\sqrt2 + 2a_2\sqrt2 \in \mathbb{Z}$ có nghĩa là $a_1 = -2a_2$. Vậy đó là các điểm có $2\beta_1 - \beta_2 \in \mathbb{Z}$.
3. Ở bước 1. Số $\lVert a \cdot \alpha \rVert$ chỉ dương nếu $a \cdot \alpha$ không phải là số nguyên. Tính độc lập của $\alpha_1, \dots, \alpha_n$ chỉ loại trừ được số nguyên $0$.
:::

::: answer chk:dgeo-lll
1. Không. Ở đây $\mu_{21} = \frac12$ và $\hat b_2 = (0, 1)$. Điều kiện 2 đòi hỏi $1 \geq (\frac34 - \frac14) \cdot 4 = 2$, và điều này sai.
2. Thừa số là $\sqrt2$.
3. Chúng là các hệ số $a_1, \dots, a_n$ của hệ thức. Nếu vectơ ngắn thì chúng nhỏ.
:::

::: answer chk:dgeo-link-lattices
1. Ở đây $\Lambda_A = \mathbb{Z}^2$, và $g_t(1, 0) = (e^{-t}, 0)$ dần tới $0$. Điều này phù hợp với @thm:dgeo-dani, vì $0$ không xấp xỉ kém.
2. Đó là @cor:dgeo-bad-transpose, cùng với @thm:dgeo-dani cho $A$ và cho $A^{\mathsf T}$.
:::

## Bài tập

::: solution exr:dgeo-sqrt2-sqrt5
Các sai số với $q = 1, 3, 5, 12, 17$ là $0.4142\ldots$, $0.2917\ldots$, $0.1803\ldots$, $0.1671\ldots$ và $0.0416\ldots$. Với mỗi $q \leq 50$ khác, đã có một sai số trước đó không lớn hơn sai số của nó. Vậy năm số này là các mẫu số tốt nhất. Với $q = 17$, ta có $17\sqrt2 = 24.041\ldots$ và $17\sqrt5 = 38.013\ldots$, và hai phân số là $\frac{24}{17}$ và $\frac{38}{17}$.
:::

::: solution exr:dgeo-ellipse
Ở đây $|(x, y)|_K^2 = \frac{x^2}9 + 4y^2$. Giá trị nhỏ nhất tại một điểm khác không của $\mathbb{Z}^2$ là $\frac19$, tại $\pm(1, 0)$, nên $\lambda_1 = \frac13$. Một điểm nằm ngoài trục thứ nhất có $y \neq 0$ và có giá trị ít nhất là $4$, và $(0, 1)$ có giá trị $4$. Vậy $\lambda_2 = 2$. Các bán trục của $K$ là $3$ và $\frac12$, nên $\operatorname{vol} K = \frac{3\pi}2$ và $\lambda_1\lambda_2\operatorname{vol} K = \pi$. Các cận là $\frac{2^2}{2!} = 2$ và $2^2 = 4$.
:::

::: solution exr:dgeo-square-polar
Giá trị lớn nhất của $x_1y_1 + x_2y_2$ với $|x|_\infty \leq 1$ là $|y_1| + |y_2|$, đạt được với $x_i = \pm1$. Vậy vật đối cực là hình vuông $|y_1| + |y_2| \leq 1$.

Xét $x_1y_1 + x_2y_2$ như một hàm của $y$. Trên hình vuông này, giá trị của nó không quá $\max(|x_1|, |x_2|)$, và nó đạt giá trị này tại một trong các đỉnh $\pm e_1, \pm e_2$. Vậy vật đối cực của kết quả là hình vuông ban đầu $|x|_\infty \leq 1$.
:::

::: solution exr:dgeo-independent
Cho $a + b\sqrt2 + c\sqrt3 = 0$ với $a, b, c$ hữu tỉ. Khi đó $(a + b\sqrt2)^2 = 3c^2$, nên $a^2 + 2b^2 + 2ab\sqrt2$ là số hữu tỉ. Vì $\sqrt2$ vô tỉ, ta có $ab = 0$. Nếu $b = 0$ thì $a = -c\sqrt3$, nên $c = 0$ và $a = 0$. Nếu $a = 0$ thì $2b = -c\sqrt6$. Số $\sqrt6$ vô tỉ, nên $c = 0$ và $b = 0$.
:::

::: solution exr:dgeo-pigeonhole
Có $(M + 1)^m$ điểm $q' \in \mathbb{Z}^m$ với các tọa độ từ $0$ đến $M$. Với mỗi điểm đó, đưa các tọa độ của $Aq'$ theo môđun $1$ về $[0, 1)$. Cắt hình lập phương $[0, 1)^n$ thành $k^n$ hình lập phương với các cạnh nửa mở có độ dài $\frac1k$. Vì $(M + 1)^m > k^n$, có hai điểm khác nhau $q'$ và $q''$ cho cùng một hình lập phương nhỏ. Đặt $q = q' - q''$, và cho $p$ là hiệu của các phần nguyên của $Aq'$ và $Aq''$. Khi đó $q \neq 0$, $|q|_\infty \leq M$ và $|Aq - p|_\infty < \frac1k$.
:::

::: solution exr:dgeo-plane-basis
Theo quy tắc 2 của @prop:dgeo-minima-rules, ta có thể giả sử $K$ là đĩa đơn vị. Cho $x \in \Lambda$, và viết $x = sv_1 + tv_2$ với các số thực $s, t$. Sau khi trừ khỏi $x$ các bội nguyên của $v_1$ và $v_2$, ta có $|s| \leq \frac12$ và $|t| \leq \frac12$. Ta chứng tỏ rằng $x = 0$.

Giả sử $t \neq 0$. Nếu $s = 0$ thì $|x|_2 = |t|\lambda_2 < \lambda_2$. Nếu $s \neq 0$ thì $sv_1$ và $tv_2$ không song song, nên $|x|_2 < |s|\lambda_1 + |t|\lambda_2 \leq \lambda_2$. Nhưng $v_1$ và $x$ độc lập, nên $\max(\lambda_1, |x|_2) \geq \lambda_2$. Với $\lambda_1 < \lambda_2$, điều này cho $|x|_2 \geq \lambda_2$. Với $\lambda_1 = \lambda_2$, ta cũng có bất đẳng thức đó, vì $x \neq 0$. Đây là một mâu thuẫn. Vậy $t = 0$ và $|x|_2 = |s|\lambda_1 \leq \frac12\lambda_1$. Do đó $x = 0$, và $\Lambda = \mathbb{Z}v_1 + \mathbb{Z}v_2$.

Cho $K$ là hình vuông $|x| + |y| \leq 1$ và $h = (\frac12, \frac12)$. Chuẩn $|x| + |y|$ ít nhất là $1$ tại mọi điểm khác không của $\mathbb{Z}^2$. Điều này cũng đúng trên $\mathbb{Z}^2 + h$, vì ở đó cả hai tọa độ có giá trị tuyệt đối ít nhất là $\frac12$. Vậy $\lambda_1 = \lambda_2 = 1$. Các vectơ $e_1, e_2$ đạt các cực tiểu, và chúng sinh ra $\mathbb{Z}^2$, một dàn không chứa $h$. Chứng minh cho đĩa không còn dùng được, vì với chuẩn này, bất đẳng thức tam giác có thể là một đẳng thức cho các vectơ không song song.
:::

::: solution exr:dgeo-four
Đặt $h = (\frac12, \frac12, \frac12, \frac12)$. Một vectơ khác không của $\mathbb{Z}^4$ có độ dài ít nhất là $1$. Một vectơ của $\mathbb{Z}^4 + h$ có độ dài ít nhất là $(4 \cdot \frac14)^{1/2} = 1$. Vậy mọi cực tiểu bằng $1$. Các vectơ $e_1, e_2, e_3, e_4$ đạt chúng, nhưng các vectơ này sinh ra $\mathbb{Z}^4$, một dàn con có chỉ số $2$ trong $\Lambda$. Các vectơ $h, e_1, e_2, e_3$ cũng có độ dài $1$. Chúng sinh ra $e_4 = 2h - e_1 - e_2 - e_3$, nên chúng là một cơ sở của $\Lambda$.
:::

::: solution exr:dgeo-double-dual
Cho $\Lambda = B\mathbb{Z}^n$. Theo @eq:dgeo-dual-lattice, $\Lambda^*$ có ma trận $(B^{\mathsf T})^{-1}$. Cũng bước này áp dụng cho ma trận đó cho lại ma trận $B$, nên $(\Lambda^*)^* = \Lambda$.

Nếu $x \cdot y$ là một số nguyên với mọi $x \in \Lambda$ thì nó cũng là một số nguyên với mọi $x \in \Lambda'$. Vậy $\Lambda^* \subseteq \Lambda'^*$. Chỉ số của một dàn con là thương của các đối thể tích (T2, @prop:geon-index). Vậy $\operatorname{covol}(\Lambda') = k\operatorname{covol}(\Lambda)$, và chỉ số của $\Lambda^*$ trong $\Lambda'^*$ là
$$ \frac{\operatorname{covol}(\Lambda^*)}{\operatorname{covol}(\Lambda'^*)} = \frac{\operatorname{covol}(\Lambda')}{\operatorname{covol}(\Lambda)} = k . $$
:::

::: solution exr:dgeo-box
Các vectơ $e_1, \dots, e_i$ thuộc $\frac1{c_i}K$, vì $\frac{c_j}{c_i} \geq 1$ với $j \leq i$. Vậy $\lambda_i \leq \frac1{c_i}$. Cho $t < \frac1{c_i}$. Một điểm nguyên $x$ trong $tK$ có $|x_j| \leq tc_j \leq tc_i < 1$ với $j \geq i$, nên các tọa độ này bằng $0$. Vậy $tK$ có không quá $i - 1$ điểm nguyên độc lập, và $\lambda_i = \frac1{c_i}$. Tích là $\frac{1}{c_1 \cdots c_n} \cdot 2^nc_1 \cdots c_n = 2^n$.
:::

::: solution exr:dgeo-digits
Đặt $\alpha = (\log_{10}2, \log_{10}3)$. Giả sử $a\log_{10}2 + b\log_{10}3 = c$ với các số nguyên $a, b, c$. Khi đó $2^a3^b = 10^c = 2^c5^c$. Do phân tích duy nhất, $c = 0$, rồi $a = 0$ và $b = 0$. Vậy $1, \log_{10}2, \log_{10}3$ độc lập.

Hai điều kiện nói rằng $k\log_{10}2$ theo môđun $1$ thuộc $[\log_{10}3.1, \log_{10}3.2)$ và $k\log_{10}3$ theo môđun $1$ thuộc $[\log_{10}2.7, \log_{10}2.8)$. Cho $\beta$ là cặp các trung điểm và $\varepsilon$ là nửa độ dài của khoảng ngắn hơn. Theo @thm:dgeo-kronecker, có những $k$ như vậy vượt quá mọi cận cho trước. Phép tìm với các số nguyên chính xác cho số đầu tiên là $k = 3390$, với $2^{3390} = 3102\ldots$ và $3^{3390} = 2760\ldots$.
:::

::: solution exr:dgeo-line
Ta có $a \cdot \alpha = (a_1 - a_2)\sqrt2 + a_2$. Đây là một số nguyên khi và chỉ khi $a_1 = a_2$. Theo @cor:dgeo-kronecker-relations, các điểm mà các bội đến gần là các điểm có $k(\beta_1 + \beta_2) \in \mathbb{Z}$ với mọi $k \in \mathbb{Z}$, tức là các điểm có $\beta_1 + \beta_2 \in \mathbb{Z}$.
:::

::: solution exr:dgeo-equality
Cho $K$ là khối tám mặt $|x_1| + \dots + |x_n| \leq 1$, với thể tích $\frac{2^n}{n!}$. Với một $x \in \mathbb{Z}^n$ khác không, ta có $|x|_K = |x_1| + \dots + |x_n| \geq 1$, và $|e_i|_K = 1$ với mọi $i$. Vậy mọi cực tiểu bằng $1$, và tích là $\frac{2^n}{n!}$.
:::

::: solution exr:dgeo-lambda-one
*Tính độc lập.* Cho $a + b\sqrt2 + c\beta = 0$ với $a, b, c$ hữu tỉ. Số $\beta$ là siêu việt (A5, @cor:aclo-liouville-transcendental), nên $c = 0$. Khi đó $a = b = 0$, vì $\sqrt2$ vô tỉ.

*Số mũ $\omega$.* Cho $w \geq 1$. Với mỗi số nguyên $k \geq w + 1$, có $p$ và $q \geq 2$ với $|\beta - \frac pq| < q^{-k}$, nên $\lVert q\beta \rVert < q^{1-k} \leq q^{-w}$. Với một $q$ cố định, số $\lVert q\beta \rVert$ dương, còn $q^{1-k} \to 0$ khi $k \to \infty$. Vậy có vô hạn $q$ khác nhau xuất hiện. Các vectơ $(0, q)$ cho thấy $\omega(\alpha) \geq w$ với mọi $w$.

*Số mũ $\lambda$.* Theo @thm:dgeo-khinchin-transference với $n = 2$ và $\omega = \infty$, ta được $\lambda(\alpha) \geq 1$. Nếu $\max(\lVert q\sqrt2 \rVert, \lVert q\beta \rVert) \leq q^{-l}$ với vô hạn $q$ thì $\lVert q\sqrt2 \rVert \leq q^{-l}$ với vô hạn $q$. Vậy $\lambda(\alpha) \leq \lambda(\sqrt2) = 1$.
:::

::: solution exr:dgeo-plane-second
Nếu ta thay $K$ bằng $\lambda_1K$ thì tích không đổi, và cực tiểu thứ nhất trở thành $1$. Một ánh xạ tuyến tính đưa $v_1$ đến $e_1 = (1, 0)$. Vậy cho $\lambda_1 = 1 = |e_1|_K$, và đặt $s = \lambda_2 \geq 1$.

*Vật mới.* Giả sử $K$ có các độ cao $y$ với $|y| \leq H$. Ở độ cao $y$, vật này là một đoạn thẳng có tâm $c(y)$ và nửa độ dài $m(y)$. Cả hai hàm liên tục, vì hai đầu mút là một hàm lồi và một hàm lõm của $y$, và $K$ compact. Do tính đối xứng, $c(-y) = -c(y)$ và $m(-y) = m(y)$. Do tính lồi, $m(0) \geq \frac12(m(y) + m(-y)) = m(y)$. Vì $|e_1|_K = 1$, ta có $m(0) = 1$, nên $m(y) \leq 1$ với mọi $y$. Đặt
$$ M = \{ (x, sy) : |y| \leq H, \ |x - s\,c(y)| \leq m(y) \} . $$
Đây là một tập compact nằm giữa hai đồ thị, nên nó có thể tích. Nó đối xứng, và diện tích của nó là $s\operatorname{vol} K$. Nó nằm trong $sK$. Thật vậy, với một điểm $(x, sy)$ của $M$, khoảng cách từ $\frac xs$ đến $c(y)$ không quá $\frac1sm(y) \leq m(y)$, nên $(\frac xs, y) \in K$.

*Mâu thuẫn.* Giả sử $s\operatorname{vol} K > 4\operatorname{covol}(\Lambda)$. Chọn $t < 1$ sao cho $\frac{t^2}4s\operatorname{vol} K > \operatorname{covol}(\Lambda)$. Theo bổ đề Blichfeldt cho tập $\frac t2M$, có hai điểm khác nhau $z, z'$ của $\frac t2M$ với $z - z' \in \Lambda$. Cả hai nằm trong vật lồi đối xứng $\frac{ts}2K$, nên $|z - z'|_K \leq ts < \lambda_2$. Theo @prop:dgeo-minima-attained, $z - z'$ là một bội của $e_1$. Vậy $z$ và $z'$ có cùng tọa độ thứ hai $\frac t2sy$. Cả hai nằm trên đoạn thẳng của $\frac t2M$ ở độ cao này, và độ dài của đoạn thẳng đó là $t\,m(y) \leq t$. Vậy $|z - z'|_K \leq t < 1 = \lambda_1$. Điều này không thể xảy ra với một vectơ khác không của $\Lambda$.
:::

::: solution exr:dgeo-quantitative
Đặt $N = n + 1$, và cho $\Lambda$ là dàn của @eq:dgeo-two-lattices. Với $T \geq 1$, cho $K_T$ là hộp $|x_0| \leq T^n$, $|x_i| \leq \frac1T$ với $i = 1, \dots, n$, có thể tích $2^N$. Theo @lem:dgeo-bad-box cho cột $\alpha$, có $\delta > 0$ sao cho $\lambda_1(K_T, \Lambda) \geq \delta$ với mọi $T \geq 1$. Theo @cor:dgeo-second-general, ta có
$$ \lambda_N(K_T, \Lambda) \leq M , \qquad M = \frac{C_N}{2^N\delta^n} . $$
Đặt $\kappa = \max(1, \frac N2M)$. Theo @lem:dgeo-round cho điểm $(2\kappa T^n, \beta)$, có $q$ và $p$ với
$$ |2\kappa T^n - q| \leq \kappa T^n , \qquad |\beta - q\alpha + p|_\infty \leq \frac\kappa T . $$
Vậy $\kappa T^n \leq q \leq 3\kappa T^n$. Lấy $T = \frac\kappa\varepsilon$, số này ít nhất là $1$. Khi đó $q \geq 1$, các sai số không quá $\varepsilon$, và $q \leq C\varepsilon^{-n}$ với $C = 3\kappa^{n+1}$. Hằng số này chỉ phụ thuộc vào $n$ và $\delta$.
:::

::: solution exr:dgeo-khinchin-ends
*Phần 1.* Với $\alpha = (\sqrt[3]2, \sqrt[3]4)$, ta có $\omega = 2$ theo @thm:dgeo-perron và $\lambda = \frac12$ theo @cor:dgeo-bad-transpose. Cả hai đầu bằng $\frac12$.

Với $\omega = \infty$, đầu bên trái là $1$. Điểm $(\sqrt2, \beta)$ với một số Liouville $\beta$ có $\lambda = 1$ (@exr:dgeo-lambda-one).

Đầu bên phải là $\infty$. Một điểm hữu tỉ đạt đầu này, nhưng cũng có những điểm mà $1, \alpha_1, \alpha_2$ độc lập. Cho $\alpha_1$ là tổng của $10^{-k!}$ với mọi $k \geq 1$, và cho $\alpha_2$ là tổng với mọi $k$ chẵn. Với $q = 10^{K!}$, các phần của $q\alpha_1$ và $q\alpha_2$ sau các số hạng có $k \leq K$ không quá $2 \cdot 10^{K!-(K+1)!} = 2q^{-K}$, và các số hạng khác là số nguyên. Vậy $\lambda = \infty$, và khi đó $\omega = \infty$ theo bất đẳng thức bên phải.

Bây giờ cho $a + b\alpha_1 + c\alpha_2 = 0$ với các số nguyên $a, b, c$. Nhân với $10^{K!}$, và cho $\eta_K$ và $\eta'_K$ là hai phần nói trên. Khi đó $b\eta_K + c\eta'_K$ là một số nguyên, và nó dần tới $0$. Vậy nó bằng $0$ với mọi $K$ đủ lớn. Cho $K$ chẵn. Khi đó $\eta_K \geq 10^{K!-(K+1)!}$ và $\eta'_K \leq 2 \cdot 10^{K!-(K+2)!}$, nên $\eta'_K/\eta_K \to 0$. Điều này cho $b = 0$. Vì $\eta'_K > 0$, ta cũng có $c = 0$, rồi $a = 0$.

*Phần 2, số $\alpha_1$.* Đặt $a_1 = 2$ và $a_{k+1} = \lceil q_k^{w-1} \rceil$, trong đó $q_k$ là các mẫu số của các phân số hội tụ. Khi đó $q_k^w \leq q_{k+1} \leq (q_k^{w-1} + 1)q_k + q_{k-1} \leq 3q_k^w$. Theo công thức sai số (T1, @thm:cfr-error), ta có
$$ \frac{1}{6q_k^w} \leq \frac{1}{2q_{k+1}} \leq \lVert q_k\alpha_1 \rVert \leq \frac{1}{q_{k+1}} \leq \frac{1}{q_k^w} . $$
Cho $q_k \leq q < q_{k+1}$ với $k \geq 1$. Vì các phân số hội tụ là các xấp xỉ tốt nhất (T1, @thm:cfr-best-approximation), ta có $\lVert q\alpha_1 \rVert \geq \lVert q_k\alpha_1 \rVert$. Vậy
$$ \lVert q\alpha_1 \rVert \geq \tfrac16q^{-w} \quad \text{với mọi } q \geq 1 . $$
Với $q = 1$, điều này đúng vì $\alpha_1$ nằm giữa $\frac13$ và $\frac12$.

*Số mũ $\omega$.* Các vectơ $(q_k, 0)$ cho thấy $\omega(\alpha) \geq w$ với mọi $\alpha_2$. Cho $w' > w$. Theo cận cuối cùng ở trên, chỉ có hữu hạn $a = (a_1, 0)$ có $\lVert a \cdot \alpha \rVert \leq |a|_\infty^{-w'}$. Cho $a_2 \neq 0$ và $h = |a|_\infty$. Tập mọi $\alpha_2 \in [0, 1]$ có $\lVert a_1\alpha_1 + a_2\alpha_2 \rVert \leq h^{-w'}$ có độ đo không quá $2h^{-w'}$. Có không quá $8h$ vectơ $a$ với $|a|_\infty = h$, và tổng của $16h^{1-w'}$ theo $h$ hội tụ, vì $w' > 2$. Theo bổ đề Borel-Cantelli (N6, @prop:mct-borel-cantelli), hầu mọi $\alpha_2$ chỉ thỏa mãn hữu hạn bất đẳng thức trong số đó. Lấy $w' = w + \frac1j$ với $j = 1, 2, \dots$. Vậy $\omega(\alpha) = w$ với hầu mọi $\alpha_2$.

*Số mũ $\lambda$.* Cho $\frac w{w+2} < l < 1$. Với $H = 2^j$ và $j \geq 1$, cho $N(H)$ là số các $q$ có $H \leq q < 2H$ và $\lVert q\alpha_1 \rVert \leq H^{-l}$. Nếu $\max_i\lVert q\alpha_i \rVert \leq q^{-l}$ với một $q$ trong khoảng này thì $q$ được đếm, và $\lVert q\alpha_2 \rVert \leq H^{-l}$. Tập mọi $\alpha_2 \in [0, 1]$ mà điều này xảy ra có độ đo không quá $2N(H)H^{-l}$. Ta chứng tỏ rằng tổng của $N(H)H^{-l}$ theo mọi $H$ hội tụ. Khi đó bổ đề Borel-Cantelli cho $\lambda(\alpha) \leq l$ với hầu mọi $\alpha_2$.

Cho $\Lambda$ là dàn gồm mọi $(q, q\alpha_1 - p)$ trong mặt phẳng, và cho $K$ là hộp $|x| \leq 2H$, $|y| \leq H^{-l}$ có diện tích $8H^{1-l}$. Khi đó $N(H)$ không quá số điểm của $\Lambda$ trong $K$. Vì diện tích lớn hơn $4$, ta có $\lambda_1 \leq 1$. Cho $v_1, v_2$ đạt các cực tiểu.

- Nếu $\lambda_2 > 1$ thì mọi điểm của $\Lambda$ trong $K$ là bội nguyên của $v_1$. Số các điểm này không quá $1 + 2/\lambda_1$.
- Nếu $\lambda_2 \leq 1$, cho $r$ là chỉ số của $\Lambda' = \mathbb{Z}v_1 + \mathbb{Z}v_2$ trong $\Lambda$. Hình bình hành gồm mọi $sv_1 + tv_2$ với $0 \leq s, t < 1$ có diện tích $r$ và nằm trong $2K$. Lấy các điểm của một lớp kề của $\Lambda'$ nằm trong $K$. Các bản tịnh tiến của hình bình hành theo các điểm đó rời nhau, và chúng nằm trong $3K$. Vậy một lớp kề có không quá $\frac9r\operatorname{vol} K$ điểm trong $K$, và cả $r$ lớp kề có tổng cộng không quá $72H^{1-l}$ điểm.

Còn phải tìm một cận dưới của $\lambda_1$. Cho $v_1 = (q, y)$. Nếu $q = 0$ thì $|y| \geq 1 > H^{-l}$, mâu thuẫn với $\lambda_1 \leq 1$. Vậy $q \neq 0$ và $|y| \geq \frac16|q|^{-w}$. Khi đó $\lambda_1 \geq \frac{|q|}{2H}$ và $\lambda_1 \geq \frac16H^l|q|^{-w}$. Nhân lũy thừa $w$ của cận thứ nhất với cận thứ hai. Ta được $\lambda_1^{w+1} \geq cH^{l-w}$, trong đó $c > 0$ chỉ phụ thuộc vào $w$. Vậy có một số $C$ chỉ phụ thuộc vào $w$ sao cho
$$ N(H)H^{-l} \leq C\bigl(H^{-l} + H^{(w-l)/(w+1) - l} + H^{1-2l}\bigr) . $$
Số mũ thứ hai là $\frac{w - l(w+2)}{w+1} < 0$. Số mũ thứ ba âm, vì $l > \frac w{w+2} > \frac12$. Vậy tổng theo mọi $H = 2^j$ hội tụ.

Lấy một dãy các $l$ như vậy có giới hạn $\frac w{w+2}$. Với hầu mọi $\alpha_2$, ta được $\omega(\alpha) = w$ và $\lambda(\alpha) \leq \frac w{w+2}$. Theo @thm:dgeo-khinchin-transference, đẳng thức xảy ra. Về đầu bên phải với một $\omega > 2$ hữu hạn, bạn có thể xem bài báo của Jarník.
:::

::: solution exr:dgeo-cube-roots
Chương trình trong `examples/T8/lattices` cho danh sách sau.

| $q$ | $1$ | $3$ | $7$ | $12$ | $46$ | $177$ | $681$ | $858$ | $2620$ | $5921$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sai số | $0.4126$ | $0.2378$ | $0.1806$ | $0.1191$ | $0.0436$ | $0.0300$ | $0.0201$ | $0.0123$ | $0.0092$ | $0.0075$ |
| $\sqrt q \cdot \text{sai số}$ | $0.413$ | $0.412$ | $0.478$ | $0.412$ | $0.296$ | $0.399$ | $0.525$ | $0.359$ | $0.473$ | $0.574$ |

Tích nhỏ nhất là $0.2959\ldots$ tại $q = 46$. Theo @cor:dgeo-bad-transpose, các tích của mọi $q$ đều lớn hơn cùng một cận dương.
:::

::: solution exr:dgeo-lean
Ta viết `Int.fract t` cho phần của $t$ sau dấu thập phân. Số hiệu của hình vuông là cặp các phần nguyên của $N$ nhân với phần này. Bổ đề `box_lt` nói rằng một số như vậy nhỏ hơn $N$. Bổ đề `close` nói rằng hai số có cùng hộp thì khác nhau một số nguyên, với sai số nhỏ hơn $\frac1N$. Có $N^2 + 1$ giá trị của $k$ rơi vào $N^2$ hình vuông, nên hai giá trị trong số đó có chung một hình vuông. Hiệu của chúng là $q$.

```lean
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

theorem box_lt {N : ℕ} (hN : 0 < N) (t : ℝ) :
    ⌊(N : ℝ) * Int.fract t⌋₊ < N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have h0 := Int.fract_nonneg t
  rw [Nat.floor_lt (by positivity)]
  nlinarith [Int.fract_lt_one t]

theorem close {N : ℕ} (hN : 0 < N) (s t : ℝ)
    (h : ⌊(N : ℝ) * Int.fract s⌋₊ = ⌊(N : ℝ) * Int.fract t⌋₊) :
    |t - s - ((⌊t⌋ - ⌊s⌋ : ℤ) : ℝ)| < 1 / N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have a := Nat.floor_le (mul_nonneg hN'.le (Int.fract_nonneg s))
  have b := Nat.lt_floor_add_one ((N : ℝ) * Int.fract s)
  have c := Nat.floor_le (mul_nonneg hN'.le (Int.fract_nonneg t))
  have d := Nat.lt_floor_add_one ((N : ℝ) * Int.fract t)
  rw [h] at a b
  have e : t - s - ((⌊t⌋ - ⌊s⌋ : ℤ) : ℝ) = Int.fract t - Int.fract s := by
    push_cast [Int.fract]; ring
  rw [e, abs_lt, neg_lt, lt_div_iff₀ hN', lt_div_iff₀ hN']
  constructor <;> linarith

theorem dirichlet_two (x y : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ q : ℕ, ∃ a b : ℤ, 0 < q ∧ q ≤ N ^ 2 ∧
      |q * x - a| < 1 / N ∧ |q * y - b| < 1 / N := by
  let f : ℕ → ℕ × ℕ := fun k =>
    (⌊(N : ℝ) * Int.fract (k * x)⌋₊, ⌊(N : ℝ) * Int.fract (k * y)⌋₊)
  have hc : (Finset.range N ×ˢ Finset.range N).card
      < (Finset.range (N ^ 2 + 1)).card := by
    simp [Finset.card_product, sq]
  have hm : ∀ k ∈ Finset.range (N ^ 2 + 1),
      f k ∈ Finset.range N ×ˢ Finset.range N := fun k _ => by
    simp only [f, Finset.mem_product, Finset.mem_range]
    exact ⟨box_lt hN _, box_lt hN _⟩
  obtain ⟨k, hk, l, hl, hne, he⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to hc hm
  wlog hkl : k < l generalizing k l
  · exact this l hl k hk hne.symm he.symm (by omega)
  have h1 := close hN _ _ (congrArg Prod.fst he)
  have h2 := close hN _ _ (congrArg Prod.snd he)
  have hq : ((l - k : ℕ) : ℝ) = l - k := by
    rw [Nat.cast_sub hkl.le]
  have hl' := Finset.mem_range.mp hl
  refine ⟨l - k, ⌊(l : ℝ) * x⌋ - ⌊(k : ℝ) * x⌋,
    ⌊(l : ℝ) * y⌋ - ⌊(k : ℝ) * y⌋, by omega, by omega, ?_, ?_⟩
  · rw [hq, sub_mul]; exact h1
  · rw [hq, sub_mul]; exact h2
```
:::
