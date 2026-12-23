---
title: "Lời giải"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/solutions.md
source_hash: "aef623be"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hcov-opening
1. Mỗi hình tròn có đường kính $2h$, và có một hình tròn cho mỗi hình lục giác có diện tích $\frac{3\sqrt3}{2} h^2$. Vậy giới hạn là $4h^2 / \big( \frac{3\sqrt3}{2} h^2 \big) = \frac{8}{3\sqrt3} = 1.540$, giống như với các hình lục giác.
2. Bình phương đường kính là $(1 + k^2) h^2$ và diện tích là $k h^2$, nên giới hạn là $k + \frac1k$. Nó ít nhất là $2$, với đẳng thức cho hình vuông, và nó tiến tới vô cực cùng với $k$. Các mảnh dài và mỏng thì đắt.
3. Gọi $d$ là đường kính chung của các viên gạch, hoặc đường kính lớn nhất trong trường hợp các hình tròn. Khi đó $\sum_j d_j \ge \frac1d \sum_j d_j^2$. Tổng ở vế phải luôn gần $d^2/a > 0$, và $d \to 0$.
:::

::: answer chk:hcov-normalized
1. Ta có $\omega_2 2^{-2} = \frac\pi4 = 0.785$ và $\omega_3 2^{-3} = \frac{4\pi}{3 \cdot 8} = \frac\pi6 = 0.524$. Cả hai độ đo của một điểm đều là $0$, vì điểm đó tự phủ chính nó với đường kính $0$.
2. Ta có $\mathcal{H}^0(A) = 2$, tức là số điểm. Với $\delta < 1$, một tập của phép phủ chứa không quá một trong hai điểm, nên $\mathcal{H}^0_\delta(A) = 2$. Với $\delta = \infty$, một tập phủ cả hai điểm, nên $\mathcal{H}^0_\infty(A) = 1$.
3. Chỉ có $\mathcal{H}^s(A) \le 1$. Các phát biểu khác không đổi giá trị chân lý khi nhân với một nhân tử dương.
:::

::: answer chk:hcov-isodiametric
1. Tập $A_x$ chỉ gồm một điểm $x$ với $0 \le x \le 1$, nên độ dài của nó là $0$. Kết quả là đoạn thẳng từ $(0, 0)$ đến $(1, 0)$. Diện tích trước và sau đều là $0$. Đường kính giảm từ $\sqrt2$ xuống $1$, và độ dài của đoạn thẳng cũng vậy. Phép đối xứng hóa bảo toàn diện tích nhưng không bảo toàn độ dài.
2. Phép đối xứng hóa cần các tập $A_x$ có độ dài, và bổ đề của nó dành cho các tập compact. Bao đóng có cùng đường kính với $A$, và $|A| \le |K|$. Vậy chỉ cần chứng minh bất đẳng thức cho $K$.
3. Từ $1 \le \frac\pi4 d^2$ ta được $d \ge \frac{2}{\sqrt\pi} = 1.128$. Hình tròn có diện tích $1$ có đường kính này.
4. Số lớn hơn trong hai số ít nhất bằng trung bình của chúng, và trung bình $\frac12 \big( (b - a) + (d - c) \big)$ ít nhất là $0$.
:::

::: answer chk:hcov-lebesgue
1. Mặt ngoài gồm sáu hình vuông có diện tích $1$, gặp nhau theo các đoạn thẳng. Vậy $\mathcal{H}^2 = 6$. Mặt ngoài là một tập có độ đo không đối với thể tích, nên $\mathcal{H}^3 = 0$.
2. Ta có $\theta = \frac14 \cdot \frac19 \cdot \frac12 = \frac{1}{72}$. Số $k$ nhỏ nhất có $(\frac{71}{72})^k < \frac12$ là $50$.
3. Bất đẳng thức đẳng kính cho cận dưới $|A| \le \mathcal{H}^n_\delta(A)$. Bổ đề Vitali đứng sau @lem:hcov-fill, và bổ đề này cho cận trên.
:::

::: answer chk:hcov-besicovitch
1. Gọi $x$ và $y$ là các tâm và $r$ là bán kính. Khi đó $|x - y| > r$, và $|x|, |y| \le r$ vì cả hai hình cầu đều chứa $0$. Cả $|x|$ và $|y|$ đều dương, vì nếu không thì $|x - y| \le r$. Vậy trong tam giác $0, x, y$, cạnh đối diện với $0$ dài hơn cả hai cạnh kia. Góc đối diện với cạnh dài nhất là góc lớn nhất, và ở đây nó lớn hơn ngặt so với cả hai góc kia. Ba góc có tổng là $180$ độ, nên góc tại $0$ lớn hơn $60$ độ.
2. Bán kính lớn nhất là $2$, nên bán kính được lấy phải lớn hơn $1.6$. Điều này đúng với các tâm $4$ và $6$, có bán kính $2$ và $1.9$. Tâm $9$ có bán kính đúng bằng $1.6$, nên nó không thể đứng đầu.
3. Trong bước 2. Hợp hữu hạn $F$ là đóng, nên $U \setminus F$ là mở, và mỗi điểm của $A \setminus F$ là tâm của các hình cầu nhỏ của $\mathcal{F}$ nằm bên trong $U \setminus F$.
:::

::: answer chk:hcov-differentiation
1. Ta có $\operatorname{supp} \mu = \{ 0 \}$. Tại $0$, thương là $\frac{2r}{1}$, nên $D_\mu \nu(0) = 0$. Mọi điểm khác nằm ngoài giá, nên $S = \mathbb{R} \setminus \{ 0 \}$ và $\nu = \nu \llcorner S$.
2. Với $x \notin L$, thương là $0$ khi $r$ nhỏ, nên $D_\mu \nu(x) = 0$. Với $x \in L$, thương là $\frac{2r}{\pi r^2} \to \infty$. Vậy $S = L$, và $\nu$ là kỳ dị.
3. Bất đẳng thức thứ nhất, $\nu(A) \le \sum_j \nu(\overline{B}_j)$. Nếu các hình cầu chỉ lấp đầy $A$ sai khác một tập có độ đo không đối với $\mu$ thì phần còn lại của $A$ có thể có độ đo dương đối với $\nu$.
:::

::: answer chk:hcov-densities
1. Một hình cầu nhỏ quanh $0$ chứa $m$ mảnh có độ dài $r$, nên mật độ là $\frac{mr}{2r} = \frac m2$. Với $m \ge 3$, số này lớn hơn $1$. Các cận đúng tại hầu hết mọi điểm, và một điểm có độ đo $\mathcal{H}^1$ bằng $0$.
2. Thương là $\frac{\omega_n}{\omega_s} r^{n - s}$. Vậy mật độ là $0$ với $s < n$, là $1$ với $s = n$, và là $\infty$ với $s > n$.
3. Ta có $\omega_0 = 1$ và độ đo của $\overline{B}(x, r)$ tiến tới $\mu(\{ x \})$, nên $\Theta^0(\mu, x) = \mu(\{ x \})$. Độ đo $\mathcal{H}^0$ đếm các điểm. Nếu mỗi điểm của $A$ có khối lượng ít nhất là $t$ thì $\mu(A)$ ít nhất là $t$ lần số điểm. Nếu mỗi điểm có khối lượng không quá $t$ thì $\mu(A)$ không quá $t$ lần số này. Với một tập không đếm được, cận thứ hai là $\infty$.
:::

::: answer chk:hcov-vector-measures
1. Ta có $|\nu| = 3 \delta_0 + 2 \delta_1$, $\sigma(0) = 1$ và $\sigma(1) = -1$. Các giá trị tại những điểm khác không quan trọng.
2. Ta có $\int \varphi \, d\mu_j = \varphi(\frac1j) \to \varphi(0)$, nên $\mu = \delta_0$. Với $[0, 1]$, các giá trị là $1 \to 1$, và đó là $\mu([0, 1])$, mặc dù biên chứa $0$. Điều kiện trong @prop:hcov-weak-limits là đủ nhưng không cần. Với $(0, 1]$, ta có $\mu_j(B) = 1$ và $\mu(B) = 0$, nên giới hạn là sai. Với $[-1, 1]$, nó đúng.
3. Có, với $\nu = 0$: $\varphi(\frac1j) - \varphi(0) \to 0$. Các biến phân $|\nu_j| = \delta_{1/j} + \delta_0$ hội tụ tới $2 \delta_0$, nhưng $|\nu| = 0$.
:::

::: answer chk:hcov-computing
1. Một hình cầu bị bỏ qua chỉ khi tâm của nó nằm trong một hình cầu đã chọn. Trong trường hợp khác, chính hình cầu đó được chọn, và nó chứa tâm của nó.
2. Bất đẳng thức thứ hai. Bây giờ $r_j \ge r_i$ với $i < j$, và không có cận trên cho $r_j / r_i$. Bất đẳng thức thứ nhất vẫn đúng, vì không tâm nào đã chọn nằm trong một hình cầu trước nó. Bước 3 của chứng minh dùng bất đẳng thức thứ hai. Nếu không có nó, một hình cầu mới có thể giao với một số lượng tùy ý các hình cầu trước, như trong @exr:hcov-greedy-random.
:::

## Bài tập

::: solution exr:hcov-omega
Ta có $\Gamma(\frac32) = \frac{\sqrt\pi}{2}$, $\Gamma(2) = 1$, $\Gamma(\frac52) = \frac{3 \sqrt\pi}{4}$, $\Gamma(3) = 2$ và $\Gamma(\frac72) = \frac{15 \sqrt\pi}{8}$. Vậy
$$ \omega_1 = 2 , \quad \omega_2 = \pi , \quad \omega_3 = \frac{4\pi}{3} = 4.189 , \quad \omega_4 = \frac{\pi^2}{2} = 4.935 , \quad \omega_5 = \frac{8 \pi^2}{15} = 5.264 . $$
Với công thức truy hồi, hãy dùng $\Gamma(\frac{n+2}{2} + 1) = \frac{n+2}{2} \, \Gamma(\frac n2 + 1)$. Khi đó
$$ \omega_{n+2} = \frac{\pi \cdot \pi^{n/2}}{\frac{n+2}{2} \, \Gamma(\frac n2 + 1)} = \frac{2\pi}{n+2} \, \omega_n . $$
:::

::: solution exr:hcov-polygon
Trên một đường thẳng, và do đó trên mỗi cạnh, $\mathcal{H}^1$ là độ dài. Hai cạnh có không quá một điểm chung, và các điểm có độ đo $\mathcal{H}^1$ bằng $0$. Vậy $\mathcal{H}^1(\partial P) = \ell$. Một tập có độ đo $\mathcal{H}^1$ hữu hạn thì có độ đo $\mathcal{H}^2$ bằng $0$, nên $\mathcal{H}^2(\partial P) = 0$.

Theo @thm:hcov-lebesgue, $\mathcal{H}^2(P) = |P| = a$. Phần trong của $P$ chứa một hình vuông có cạnh $h > 0$ nào đó. Hình vuông này chứa $m$ đoạn thẳng song song rời nhau có độ dài $h$ với mọi $m$. Vậy $\mathcal{H}^1(P) \ge mh$ với mọi $m$, và $\mathcal{H}^1(P) = \infty$.
:::

::: solution exr:hcov-reuleaux-ratio
1. Với đường kính $1$, các diện tích là $\frac{\pi - \sqrt3}{2}$ và $\frac\pi4$. Thương là $\frac{2 (\pi - \sqrt3)}{\pi} = 2 - \frac{2\sqrt3}{\pi} = 0.8973$, nên đó là $89.7$ phần trăm. Thương này như nhau với mọi đường kính.
2. Tam giác Reuleaux có ba cung với bán kính $1$ và góc $\frac\pi3$. Tổng độ dài của chúng là $\pi$. Đường tròn có đường kính $1$ cũng có độ dài $\pi$. Vậy hai độ dài bằng nhau, và chỉ có các diện tích khác nhau.
:::

::: solution exr:hcov-half-disc
*Hướng $(1, 0)$.* Dây cung ở độ cao $y \in [0, 1]$ là đoạn thẳng từ $-\sqrt{1 - y^2}$ đến $\sqrt{1 - y^2}$. Trung điểm của nó đã nằm trên trục $x = 0$, nên kết quả là chính $H$.

*Hướng $(0, 1)$.* Dây cung trên $x \in [-1, 1]$ đi từ $0$ đến $\sqrt{1 - x^2}$. Vậy kết quả là $\{ |y| \le \frac12 \sqrt{1 - x^2} \}$. Đây là hình elip $x^2 + 4y^2 \le 1$ với các bán trục $1$ và $\frac12$.

Cả ba diện tích đều là $\frac\pi2$. Đường kính lần nào cũng là $2$: ba tập nằm trong hình tròn đơn vị đóng, và chúng chứa $(\pm 1, 0)$.
:::

::: solution exr:hcov-besicovitch-line
1. Chọn một họ con phủ $A$ với số đoạn ít nhất. Giả sử điểm $p$ nằm trong ba đoạn của họ con đó. Gọi $I = [a, b]$ là đoạn có đầu mút trái nhỏ nhất, và gọi $J = [c, d]$ là đoạn có đầu mút phải lớn nhất. Khi đó $I \cup J \supset [a, p] \cup [p, d] = [a, d]$, và tập này chứa cả ba đoạn. Vậy ta có thể bỏ đi một đoạn thứ ba, hoặc hai đoạn nếu $I = J$. Điều này mâu thuẫn với cách chọn.
2. Không đoạn nào của họ con chứa một đoạn khác, cũng do cách chọn. Vậy nếu ta sắp xếp chúng theo đầu mút trái, $a_1 < a_2 < \dots < a_m$, thì cũng có $b_1 < b_2 < \dots < b_m$. Giả sử $I_j$ và $I_k$ giao nhau với $k \ge j + 2$. Khi đó $a_k \le b_j$, và
$$ a_j < a_{j+1} < a_k \le b_j < b_{j+1} . $$
Vậy $a_k$ nằm trong $I_j$, $I_{j+1}$ và $I_k$, trái với phần 1. Do đó các đoạn có số thứ tự lẻ rời nhau, và các đoạn có số thứ tự chẵn cũng vậy.
3. Cho $A = \{ 0, 2 \}$ với các đoạn $[-1, 1]$ và $[1, 3]$. Mỗi tâm chỉ nằm trong đoạn của chính nó, nên ta cần cả hai đoạn, và chúng có điểm chung $1$.
:::

::: solution exr:hcov-unbounded
1. Mọi đoạn $[0, 2k]$ đều chứa $0$. Vậy một họ gồm các đoạn rời nhau của $\mathcal{F}$ có không quá một phần tử. Hữu hạn họ gộp lại chỉ có hữu hạn đoạn, và hợp của chúng bị chặn. Nhưng $A$ không bị chặn. Đoạn $[0, 2k]$ có tâm $k$ và bán kính $k$, nên mọi giả thiết của @thm:hcov-besicovitch đều đúng, trừ cận cho các bán kính.
2. Định lý vẫn đúng. Giả sử một hình cầu nào đó của $\mathcal{F}$ có tâm trong $A$ có bán kính $r \ge \operatorname{diam} A$. Hình cầu này chứa $A$, và một họ gồm một hình cầu là đủ. Trong trường hợp khác, mọi bán kính đều nhỏ hơn $\operatorname{diam} A < \infty$. Khi đó định lý áp dụng được đúng như đã phát biểu.
:::

::: solution exr:hcov-jung
1. Hàm $f(x) = \max_{y \in K} |x - y|$ liên tục, vì $|f(x) - f(x')| \le |x - x'|$. Nó tiến tới vô cực khi $|x| \to \infty$. Vậy nó có giá trị nhỏ nhất $\varrho$. Một điểm mà tại đó $f$ nhận giá trị này là tâm. Ở đây $\varrho > 0$, vì $K$ có đường kính $1$. Ta tịnh tiến tâm về $0$.

2. Đặt $T = \{ y \in K : |y| = \varrho \}$. Nó compact và khác rỗng. Ta chứng minh rằng $0$ nằm trong bao lồi của nó. Bao lồi của một tập compact trong $\mathbb{R}^n$ là compact. Nếu nó không chứa $0$, gọi $p$ là điểm của nó gần $0$ nhất, và đặt $c = |p| > 0$ và $e = p / c$. Khi đó $e \cdot y \ge c$ với mọi $y \in T$. Hãy dời tâm đến $\varepsilon e$ với $0 < \varepsilon < c$. Các điểm $y \in K$ có $e \cdot y > \frac c2$ thỏa mãn
$$ |y - \varepsilon e|^2 = |y|^2 - 2 \varepsilon \, e \cdot y + \varepsilon^2 \le \varrho^2 - \varepsilon c + \varepsilon^2 < \varrho^2 . $$
Các điểm $y \in K$ có $e \cdot y \le \frac c2$ tạo thành một tập compact không chứa điểm nào của $T$. Vậy trên tập này $|y| \le \varrho'$ với một $\varrho' < \varrho$ nào đó, và $|y - \varepsilon e| \le \varrho' + \varepsilon < \varrho$ nếu $\varepsilon$ nhỏ. Với $\varepsilon$ như vậy, ta có $f(\varepsilon e) < \varrho$, và điều này không thể xảy ra.

Vậy $0 = \sum_{i=1}^m \lambda_i x_i$ với $x_i \in T$, $\lambda_i > 0$ và $\sum_i \lambda_i = 1$. Lấy một tổng như vậy với $m$ nhỏ nhất. Nếu $m > n + 1$ thì có các số $\beta_i$, không phải tất cả bằng $0$, với $\sum_i \beta_i = 0$ và $\sum_i \beta_i x_i = 0$, vì đây là $n + 1$ phương trình tuyến tính cho $m$ ẩn. Gọi $t$ là số lớn nhất có $\lambda_i - t \beta_i \ge 0$ với mọi $i$. Nó tồn tại, vì có $\beta_i$ dương. Khi đó một trong các số $\lambda_i - t \beta_i$ là $0$, và $0$ là một tổ hợp lồi của ít điểm hơn. Điều này mâu thuẫn với cách chọn $m$.

3. Vì $\sum_i \lambda_i x_i = 0$, ta có
$$ \sum_i \lambda_i |x_i - x_k|^2 = \sum_i \lambda_i \big( 2 \varrho^2 - 2 x_i \cdot x_k \big) = 2 \varrho^2 . $$
Số hạng với $i = k$ là $0$, và các số hạng khác không quá $\lambda_i$. Vậy $2 \varrho^2 \le 1 - \lambda_k$. Lấy tổng theo $k = 1, \dots, m$, ta được $2 m \varrho^2 \le m - 1$. Do đó
$$ \varrho^2 \le \frac{m - 1}{2m} = \frac12 - \frac{1}{2m} \le \frac12 - \frac{1}{2(n + 1)} = \frac{n}{2n + 2} . $$

4. Cho $x_1, \dots, x_{n+1}$ là các đỉnh của một đơn hình đều cạnh $1$, chẳng hạn các điểm $\frac{1}{\sqrt2} e_i$ trong siêu phẳng $\sum_i y_i = \frac{1}{\sqrt2}$ của $\mathbb{R}^{n+1}$. Cho tâm của nó là $0$, nên $\sum_i x_i = 0$ và $|x_i| = \varrho$ với mọi $i$. Tổng ở phần 3 với $\lambda_i = \frac{1}{n+1}$ bây giờ là $\frac{n}{n+1} = 2 \varrho^2$, nên $\varrho^2 = \frac{n}{2n+2}$. Với mọi $z \in \mathbb{R}^n$, ta có
$$ \sum_i |x_i - z|^2 = (n + 1) ( \varrho^2 + |z|^2 ) , $$
nên một đỉnh nào đó cách $z$ một khoảng ít nhất là $\varrho$. Không hình cầu nào có bán kính nhỏ hơn chứa đơn hình này.
:::

::: solution exr:hcov-isodiametric-equality
Với $n = 1$, tập $K$ là một đoạn có độ dài $2$. Đó là một hình cầu. Cho $n \ge 2$.

1. Tập $K$ compact và lồi, và $K^s$ là hình cầu đơn vị. Vậy với $|x| \le 1$, tập $K_x$ là một đoạn có độ dài $2H(x)$, và nó gồm các số từ $c(x) - H(x)$ đến $c(x) + H(x)$. Các điểm $x + (c(x) + H(x)) e$ và $-x + (c(-x) - H(x)) e$ thuộc $K$. Với $D = c(x) - c(-x)$, khoảng cách của chúng cho
$$ 4 |x|^2 + (D + 2H(x))^2 \le 4 , \quad \text{nên} \quad (D + 2H(x))^2 \le 4H(x)^2 \quad \text{và} \quad D \le 0 . $$
Làm tương tự với $-x$ thay cho $x$, ta được $-D \le 0$. Vậy $D = 0$.

2. Đặt $H = H(x)$, $H' = H(z)$ và $D = c(x) - c(z)$. Ta có thể giả sử $D \ge 0$. Các điểm $x + (c(x) + H) e$ và $-z + (c(-z) - H') e$ thuộc $K$, và $c(-z) = c(z)$. Vậy $|x + z|^2 + (D + H + H')^2 \le 4$. Vì $|x + z|^2 = 2|x|^2 + 2|z|^2 - |x - z|^2$, ta có $4 - |x + z|^2 = 2H^2 + 2H'^2 + |x - z|^2$. Do đó
$$ 2D (H + H') \le D^2 + 2D (H + H') \le 2H^2 + 2H'^2 - (H + H')^2 + |x - z|^2 = (H - H')^2 + |x - z|^2 . $$
Trên một hình cầu $\{ |x| \le \rho \}$ với $\rho < 1$, hàm $H$ là Lipschitz, và nó ít nhất là $\sqrt{1 - \rho^2} > 0$. Vậy có một số $M$ với $|c(x) - c(z)| \le M |x - z|^2$ trên hình cầu này. Chia đoạn thẳng từ $x$ đến $z$ thành $k$ phần bằng nhau. Khi đó $|c(x) - c(z)| \le k M (|x - z| / k)^2 \to 0$ khi $k \to \infty$. Vậy $c$ là một hằng số $c_0$ với $|x| < 1$.

Như vậy $K$ chứa các điểm $x + te$ có $|x| < 1$ và $|t - c_0| \le H(x)$. Vì $K$ đóng, nó chứa hình cầu đơn vị đóng quanh $c_0 e$. Giả sử $K$ có một điểm $y$ nằm ngoài hình cầu này. Điểm của hình cầu đối diện với $y$ cách $y$ một khoảng lớn hơn $2$, trái với $\operatorname{diam} K = 2$. Vậy $K$ là hình cầu này.

3. Đặt $K_0 = K$, và gọi $K_i$ là kết quả của phép đối xứng hóa $K_{i-1}$ theo hướng $e_i$. Mọi $K_i$ đều compact, với $|K_i| = \omega_n$ và $\operatorname{diam} K_i \le 2$. Chúng cũng lồi: nếu $A$ lồi thì $A_{(1 - t) x + t z}$ chứa $(1 - t) A_x + t A_z$, nên độ dài $|A_x|$ là một hàm lõm của $x$. Theo @thm:hcov-isodiametric, các đường kính đúng bằng $2$.

Theo chứng minh của định lý, $K_n$ nằm trong hình cầu đơn vị đóng quanh $0$. Nó đóng và có toàn bộ thể tích, nên nó là hình cầu này. Nếu thiếu một điểm của hình cầu thì một hình cầu nhỏ quanh điểm đó cũng thiếu, và hình cầu nhỏ này có một phần với thể tích dương nằm trong hình cầu đơn vị.

Bây giờ hãy đi ngược lại. Giả sử $K_i$ là một hình cầu đơn vị đóng có tâm $w$. Vì $K_i$ đối xứng qua $e_i^\perp$, ta có $w \in e_i^\perp$. Phép tịnh tiến theo $-w$ giao hoán với phép đối xứng hóa theo hướng $e_i$. Vậy kết quả của phép đối xứng hóa $K_{i-1} - w$ là hình cầu đơn vị đóng quanh $0$, và theo phần 2, tập $K_{i-1}$ là một hình cầu. Sau $n$ bước, ta thấy rằng $K_0 = K$ là một hình cầu.
:::

::: solution exr:hcov-line-density
1. Với $x \in L$, ta có $\mu(\overline{B}(x, r)) = 2r$, nên thương là $\frac{2}{\omega_s} r^{1 - s}$. Mật độ là $0$ với $s < 1$, là $1$ với $s = 1$, và là $\infty$ với $s > 1$. Với $x \notin L$, các hình cầu nhỏ không giao với $L$, và mật độ là $0$ với mọi $s$.
2. Với $r \ge a$, hình cầu cắt ra một đoạn thẳng có độ dài $2 \sqrt{r^2 - a^2}$. Độ dài này lớn hơn $r$ khi và chỉ khi $4 (r^2 - a^2) > r^2$, tức là $r > \frac{2a}{\sqrt3} = 1.155 \, a$. Với $r < a$, độ đo là $0$.
:::

::: solution exr:hcov-different-densities
Đặt $\nu = \mu / \mu(C)$. Do phép co giãn, mỗi đoạn ở mức $k$ có độ đo $\nu$ là $2^{-k}$, và $(3^{-k})^s = 2^{-k}$. Ta chứng minh rằng $q(r) = \nu(\overline{B}(x, r)) / r^s$ có giới hạn trên và giới hạn dưới khác nhau khi $r \to 0$. Các mật độ của $\mu$ là cùng các giới hạn này nhân với hằng số $\mu(C) / \omega_s$.

*Các đầu mút.* Cho $x$ là một đầu mút của một đoạn ở mức $j$. Do tính đối xứng, cho nó là đầu mút trái. Bên trái $x$ có một khe hở có độ dài ít nhất là $3^{-j}$. Với $k \ge j$, hình cầu bán kính $3^{-k}$ chứa đoạn ở mức $k$ bắt đầu tại $x$, nên $q(3^{-k}) \ge 1$. Với $k > j$, đặt $r = 2 \cdot 3^{-k-1}$. Hình cầu chứa phần ba bên trái của đoạn ở mức $k$ này và chỉ một điểm của phần ba bên phải. Độ đo của nó là $2^{-k-1}$, nên
$$ q(r) = \frac{2^{-k-1}}{2^s \cdot 2^{-k-1}} = 2^{-s} = 0.6458 . $$
Vậy giới hạn dưới không quá $0.6458$, và giới hạn trên ít nhất là $1$.

*Các điểm khác.* Viết $x$ trong cơ số $3$ với các chữ số $0$ và $2$. Vì $x$ không phải là một đầu mút, các chữ số không trở thành hằng số từ một chỗ nào đó. Vậy với vô hạn $k$, các chữ số thứ $k + 1$ và $k + 2$ là $02$ hoặc $20$. Gọi $I$ là đoạn ở mức $k$ chứa $x$. Khi đó $x$ chia $I$ sao cho cả hai phần có độ dài không quá $\frac79 \cdot 3^{-k}$. Hình cầu bán kính $r = \frac79 \cdot 3^{-k}$ chứa $I$, nên $q(r) \ge (\frac97)^s = 1.172$.

Mặt khác, các khe hở cạnh $I$ có độ dài ít nhất là $3^{-k}$. Vậy với $r < 3^{-k}$, hình cầu không giao với đoạn nào khác ở mức $k$, và $q(r) \le 2^{-k} / r^s$. Số này tiến tới $1$ khi $r \to 3^{-k}$. Vậy giới hạn dưới không quá $1$, và giới hạn trên ít nhất là $1.172$.
:::

::: solution exr:hcov-spherical-segment
1. Gọi $\ell$ là độ dài của $E$. Chia $E$ thành $m$ phần bằng nhau, và lấy các hình cầu đóng quanh trung điểm của chúng với bán kính $\frac{\ell}{2m}$. Chúng phủ $E$, và $\omega_1 \cdot m \cdot \frac{\ell}{2m} = \ell$. Khi $m \to \infty$, các đường kính tiến tới $0$, nên $\mathcal{S}^1(E) \le \ell$.

Với chiều ngược lại, cho các tập $U_j$ phủ $E$. Mỗi $E \cap U_j$ nằm trong một đoạn thẳng đóng có độ dài không quá $\operatorname{diam} U_j$. Tổng độ dài của các đoạn thẳng phủ $E$ ít nhất là $\ell$. Do đó $\ell \le \mathcal{H}^1(E) \le \mathcal{S}^1(E) \le \ell$.

2. Cho $T \colon V \to \mathbb{R}^m$ là một phép đẳng cự. Cho các hình cầu của $\mathbb{R}^m$ có tâm $y_j$ và bán kính $r_j$ phủ $T(A)$. Khi đó các hình cầu của $\mathbb{R}^n$ có tâm $T^{-1} y_j$ và cùng các bán kính đó phủ $A$. Vậy $\mathcal{S}^m(A) \le \mathcal{S}^m(T(A))$. Theo @thm:hcov-lebesgue trong $\mathbb{R}^m$, vế phải bằng $\mathcal{H}^m(T(A))$, và số này là $\mathcal{H}^m(A)$, vì $T$ là một phép đẳng cự. Cùng với $\mathcal{H}^m(A) \le \mathcal{S}^m(A)$ từ @prop:hcov-spherical, ta được đẳng thức.
:::

::: solution exr:hcov-lost-mass
1. Cho $\varphi \in C_c((0, 1))$. Giá của nó bắt đầu tại một $a > 0$ nào đó, nên $\int \varphi \, d\mu_j = 0$ với $\frac1j < a$. Giới hạn trong $\Omega$ là $0$. Với $\varphi \in C_c(\mathbb{R})$, số $j \int_0^{1/j} \varphi \, dx$ là một trung bình của $\varphi$ gần $0$, và nó tiến tới $\varphi(0)$. Giới hạn trong $\mathbb{R}$ là $\delta_0$. Khối lượng $1$ đi đến biên của $\Omega$.
2. Phần 1 của @prop:hcov-weak-limits với $V = \Omega$ cho $\mu(\Omega) \le \liminf_j \mu_j(\Omega)$. Cho $\varepsilon > 0$ và lấy tập compact $K$. Khi đó $\mu_j(\Omega) \le \mu_j(K) + \varepsilon$, và theo phần 2 của mệnh đề, ta có
$$ \limsup_{j \to \infty} \mu_j(\Omega) \le \limsup_{j \to \infty} \mu_j(K) + \varepsilon \le \mu(K) + \varepsilon \le \mu(\Omega) + \varepsilon . $$
Số $\mu(K)$ hữu hạn, nên mọi giới hạn này đều hữu hạn. Cho $\varepsilon \to 0$.
:::

::: solution exr:hcov-greedy-random
1. Gói `examples/N20/covering` có một bộ sinh các hình tròn ngẫu nhiên. Với giá trị khởi đầu $1$, chương trình tìm được các số sau.

| $m$ | $100$ | $1000$ | $10000$ |
| --- | --- | --- | --- |
| hình tròn đã chọn | $49$ | $76$ | $74$ |
| họ | $3$ | $6$ | $6$ |

Các giá trị khởi đầu khác cho $3$ hoặc $4$ họ với $m = 100$, và $5$ hoặc $6$ họ với hai số lớn hơn. Cận của chứng minh là $81$. Một hình tròn có bán kính gần $0$ chỉ được chọn nếu không hình tròn lớn hơn nào phủ tâm của nó, nên có ít hình tròn nhỏ trong số các hình tròn đã chọn.

2. Cả $m$ hình tròn đều chứa điểm $0$, nên hai hình tròn bất kỳ giao nhau. Hình tròn thứ $i$ cắt trục hoành theo đoạn $[0, 2 \cdot 3^{-i}]$.

*Lớn nhất đứng trước.* Hình tròn thứ nhất có tâm $\frac13$ và bán kính $\frac13$. Nó chứa mọi điểm $3^{-j}$. Chương trình chọn một hình tròn, và một họ là đủ.

*Nhỏ nhất đứng trước.* Tâm $3^{-j}$ không nằm trong hình tròn nào có số thứ tự $i > j$, vì $3^{-j} \ge 3 \cdot 3^{-i} > 2 \cdot 3^{-i}$. Vậy chương trình chọn cả $m$ hình tròn, và mỗi hình tròn cần một họ riêng. Chính thứ tự theo độ lớn làm cho số họ bị chặn.
:::

::: solution exr:hcov-counting
1. Ta có $\kappa(B) = 0$ chỉ với $B = \varnothing$, và $\lambda(\varnothing) = 0$.
2. Giả sử có một $f$ như vậy. Với $B = \{ x \}$, ta được $f(x) = \int_{\{ x \}} f \, d\kappa = \lambda(\{ x \}) = 0$ với mọi $x$. Vậy $f = 0$ và $\lambda = 0$, và điều này sai.
3. Định lý Radon-Nikodym cần các độ đo $\sigma$-hữu hạn. Một hợp đếm được các tập có độ đo đếm hữu hạn là đếm được, nên $\kappa$ không $\sigma$-hữu hạn trên $\mathbb{R}$. Còn @thm:hcov-differentiation cần một độ đo Radon. Nhưng $\kappa([0, 1]) = \infty$, và $[0, 1]$ compact.
:::

::: solution exr:hcov-cantor-densities
Đặt $\nu = \mu / \mu(C)$ và $F(t) = \nu([0, t])$. Khi đó
$$ \frac{\mu(\overline{B}(x, r))}{\omega_s r^s} = \frac{\nu(\overline{B}(x, r))}{(2r)^s} . $$
Một đoạn ở mức $k$ có độ dài $3^{-k}$ và độ đo $\nu$ là $2^{-k} = (3^{-k})^s$. Ta dùng $F(t) \le t^s$ với $0 \le t \le 1$, một phần của @exr:haus-hausdorff.

1. Hình cầu bán kính $3^{-k}$ quanh $x$ chứa đoạn ở mức $k$ của $x$. Vậy thương với $r = 3^{-k}$ ít nhất là $2^{-k} / (2^s \cdot 2^{-k}) = 2^{-s}$. Tại $x = 0$, thương là $F(r) / (2r)^s \le 2^{-s}$ với mọi $r \le 1$. Vậy mật độ trên tại $0$ là $2^{-s}$.

2. Cho $x \in C$ và $0 < r < \frac13$. Gọi $I$ là đoạn ở mức $k$ lớn nhất chứa $\overline{B}(x, r) \cap C$. Nó tồn tại, vì tập này có nhiều hơn một điểm. Hãy co giãn $I$ thành $[0, 1]$. Khi đó $\nu$ được nhân với $2^k$ và $r^s$ được nhân với cùng nhân tử $3^{ks} = 2^k$, nên thương không thay đổi. Bây giờ hình cầu đã co giãn giao với cả $[0, \frac13]$ và $[\frac23, 1]$ tại các điểm của $C$. Do tính đối xứng, cho $x \le \frac13$, và viết $r$ cho bán kính đã co giãn. Khi đó $x + r \ge \frac23$, nên $r \ge \frac13$. Trong phần ba bên phải, hình cầu vươn tới một độ dài không quá $x + r - \frac23 \le r - \frac13$. Với $v = \min(3r - 1, 1)$, điều này cho
$$ \nu(\overline{B}(x, r)) \le \tfrac12 + \tfrac12 F(v) \le \tfrac12 (1 + v^s) \le \Big( \frac{1 + v}{2} \Big)^s \le \Big( \frac{3r}{2} \Big)^s , $$
vì $t^s$ là một hàm lõm. Vậy thương không quá $(\frac34)^s = 0.8340$ với mọi $r < \frac13$.

3. Cho $m \ge 1$. Giả sử các chữ số của $x$ trong cơ số $3$ sau vị trí $k$ là $0$ rồi đến $m$ lần $2$. Hãy co giãn đoạn $I$ ở mức $k$ của $x$ thành $[0, 1]$. Khi đó $\frac13 - 3^{-m-1} \le x \le \frac13$. Hình cầu có bán kính đã co giãn $\frac23$ chứa $[0, \frac13]$, và nó chứa $[\frac23, 1 - 3^{-m-1}]$. Nó bỏ sót không quá một đoạn có độ đo $2^{-m-1}$. Vậy thương ít nhất là
$$ \frac{1 - 2^{-m-1}}{(4/3)^s} = \big( \tfrac34 \big)^s \big( 1 - 2^{-m-1} \big) . $$
Các chữ số của $x$ độc lập đối với $\nu$, và mỗi chữ số là $0$ hoặc $2$ với xác suất $\frac12$. Chia các vị trí thành các khối có độ dài $m + 1$. Một khối là $0$ rồi đến $m$ lần $2$ với xác suất $2^{-m-1}$. Xác suất để không khối nào sau một vị trí cho trước có dạng này là $\prod (1 - 2^{-m-1}) = 0$. Vậy với $\nu$-hầu hết mọi $x$ có vô hạn $k$ như vậy, và điều này đúng cùng lúc cho mọi $m$. Các bán kính $\frac23 \cdot 3^{-k}$ tiến tới $0$. Do đó $\Theta^{*s}(\mu, x) \ge (\frac34)^s (1 - 2^{-m-1})$ với mọi $m$, và $m \to \infty$ cho đẳng thức ở phần 2.

4. Theo phần 3, mật độ trên là $t = (\frac34)^s$ tại hầu hết mọi điểm của $C$. Các điểm khác tạo thành một tập có độ đo không đối với $\mu$ và đối với $\mathcal{H}^s$. Vậy định lý cho
$$ 0.8340 \cdot \mathcal{H}^s(C) \le \mu(C) \le 2^s \big( \tfrac34 \big)^s \, \mathcal{H}^s(C) = \big( \tfrac32 \big)^s \, \mathcal{H}^s(C) = 1.2915 \cdot \mathcal{H}^s(C) . $$
Thật ra $\mu(C) = \mathcal{H}^s(C)$. Vậy không hằng số nào là $1$, và có thể có mất mát theo cả hai chiều.
:::

::: solution exr:hcov-cubes
1. Tập $Q(x, r)$ là hình cầu đóng đối với chuẩn $|x|_\infty = \max_i |x_i|$. Chứng minh của @thm:hcov-besicovitch chỉ dùng các sự kiện sau.

- Các bước 1, 2, 3 và 5 dùng bất đẳng thức tam giác và $|tx| = |t| \, |x|$. Trong bước 3, các điểm $y_i = 2 x_i / |x_i|$ và $z = \rho x_j / |x_j|$ được định nghĩa với mọi chuẩn, và $|x_j - z| = |x_j| - \rho$ đúng với mọi chuẩn.
- Các bước 2 và 3 dùng việc một hình cầu bán kính $r$ có thể tích bằng $r^n$ lần thể tích của hình cầu đơn vị. Hình lập phương có thể tích $(2r)^n$.

Vậy chứng minh đúng từng chữ một với $|\cdot|_\infty$ thay cho $|\cdot|$, và nó lại cho $9^n$.

2. Chứng minh của @thm:hcov-fill-radon dùng định lý phủ, và dùng việc các hình cầu đóng nhỏ quanh một điểm của một tập mở nằm trong tập này. Vậy nó đúng cho các hình lập phương. Các chứng minh của @lem:hcov-derivative-bounds và @thm:hcov-differentiation chỉ dùng định lý lấp đầy và lý thuyết độ đo tổng quát. Giá của $\mu$ là cùng một tập cho các hình lập phương và cho các hình cầu, vì mỗi hình lập phương chứa một hình cầu có cùng tâm và ngược lại. Giới hạn trong phần về các hàm Borel cũng đúng: với $x_k \to x$, ta có $\limsup_k 1_{Q(x_k, r)} \le 1_{Q(x, r)}$.

Vậy giới hạn $D'(x) = \lim_{r \to 0} \nu(Q(x, r)) / \mu(Q(x, r))$ tồn tại với $\mu$-hầu hết mọi $x$. Theo @eq:hcov-decomposition cho các hình lập phương, $D'$ là một mật độ của phần liên tục tuyệt đối $\nu_a$ đối với $\mu$, và điều tương tự đúng với $D_\mu \nu$. Theo @thm:radn-radon-nikodym, một mật độ như vậy là duy nhất, sai khác một tập có độ đo không đối với $\mu$.
:::

::: solution exr:hcov-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.BohrMollerup
import Mathlib.MeasureTheory.Measure.Hausdorff

open MeasureTheory Measure

theorem square : (μH[2] : Measure (Fin 2 → ℝ)) = volume := by
  have h := hausdorffMeasure_pi_real (ι := Fin 2)
  simpa using h

theorem factor : Real.pi ^ ((2 : ℝ) / 2) / Real.Gamma ((2 : ℝ) / 2 + 1) / 2 ^ (2 : ℝ)
    = Real.pi / 4 := by
  norm_num [Real.Gamma_two]
```

1. Định lý `hausdorffMeasure_pi_real` của Mathlib dành cho `ι → ℝ` với một kiểu chỉ số hữu hạn bất kỳ, và ở đây kiểu chỉ số có hai phần tử. Khoảng cách là số lớn hơn trong hai số $|x_1 - y_1|$ và $|x_2 - y_2|$, và các hình cầu của nó là các hình vuông. Một tập có đường kính $d$ đối với khoảng cách này nằm trong một hình vuông cạnh $d$, nên diện tích của nó không quá $d^2$. Hình vuông có đường kính này, và các hình vuông lát kín mặt phẳng. Vậy không có nhân tử nào xuất hiện.
2. Vế trái là $\pi^{s/2} / \Gamma(\frac s2 + 1) / 2^s$ với $s = 2$, và $\Gamma(2) = 1$.
:::

::: solution exr:hcov-many-balls
Số $\kappa$ hữu hạn, vì các hình cầu bán kính $\frac12$ quanh các điểm của $P$ rời nhau và nằm trong một tập bị chặn.

1. Lấy $A = P$ và cho $\mathcal{F}$ gồm các hình cầu đơn vị đóng có tâm trong $P$. Điểm $p$ không nằm trong hình cầu nào ngoài hình cầu của chính nó, vì các khoảng cách lớn hơn $1$. Vậy cần cả $\kappa$ hình cầu để phủ $A$. Tất cả chúng đều chứa $0$, nên một họ gồm các hình cầu rời nhau có không quá một phần tử. Điều này cho $N(n) \ge \kappa$.
2. Cho $|y| = 1$. Nếu $|y - p| > 1$ với mọi $p \in P$ thì $P \cup \{ y \}$ sẽ là một tập lớn hơn cùng loại. Vậy có một $p \in P$ với $|y - p| \le 1$. Nếu $\gamma$ là góc giữa $y$ và $p$ thì $1 \ge |y - p|^2 = 2 - 2 \cos \gamma$. Vậy $\cos \gamma \ge \frac12$ và $\gamma \le 60$ độ.
3. Cho $x$ thuộc hình nón, tức là $x \cdot p \ge \frac12 |x|$, và cho $|x| = t \le 1$. Khi đó
$$ \big| x - \tfrac12 p \big|^2 = t^2 - x \cdot p + \tfrac14 \le t^2 - \tfrac t2 + \tfrac14 \le \tfrac34 . $$
Bước cuối đúng vì hàm lồi $t^2 - \frac t2$ không quá số lớn hơn trong hai giá trị $0$ và $\frac12$ của nó tại hai đầu của $[0, 1]$. Vậy phần này của hình cầu đơn vị nằm trong hình cầu có tâm $\frac12 p$ và bán kính $\frac{\sqrt3}{2}$. Theo phần 2, $\kappa$ hình nón phủ toàn bộ không gian. Vậy $\kappa$ hình cầu bán kính $\frac{\sqrt3}{2}$ phủ hình cầu đơn vị. So sánh thể tích cho $\kappa \, (\frac{\sqrt3}{2})^n \ge 1$, và do đó $N(n) \ge \kappa \ge (\frac{2}{\sqrt3})^n$.
:::
