---
title: "Lời giải"
source: content/G26-convex-geometry/09-john-ellipsoid/solutions.md
source_hash: "8ab73763"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jhne-opening

1. Tam giác này là một ảnh afin của $\Delta$, nên theo Mục 9.1, hình elip lớn nhất của nó là elip nội tiếp Steiner của nó. Tâm là trọng tâm $(2/3, 2/3)$. Diện tích là phần $\pi/(3\sqrt{3})$ của diện tích $2$ của tam giác, tức là $2\pi/(3\sqrt{3}) \approx 1.2092$.
2. Phép quay $R$ một góc $\pi/2$ biến hình vuông thành chính nó, nên nó biến hình elip lớn nhất $\mathcal{E}$ thành một hình elip trong hình vuông có cùng diện tích. Theo tính duy nhất, $R\mathcal{E} = \mathcal{E}$. Một hình elip được giữ nguyên bởi một phép quay góc $\pi/2$ có hai trục bằng nhau, nên nó là một hình tròn.
3. Các tọa độ thứ nhất của các $u_i$ là $0$, $-\sqrt{3}/2$ và $\sqrt{3}/2$. Vậy tổng là $0 + \frac{3}{4} + \frac{3}{4} = \frac{3}{2}$.
:::

::: answer chk:jhne-ellipsoid

1. Hình elip là $\{ x : x^T M x \le 1 \}$ với $M = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, nên nó là $AB$ với $A = M^{-1/2}$. Ma trận $M$ có trị riêng $3/2$ trên $(1, 1)$ và trị riêng $1/2$ trên $(1, -1)$. Vậy $A$ có các trị riêng $a = \sqrt{2/3}$ và $b = \sqrt{2}$ trên các vectơ này, và $A = \frac{1}{2} \begin{pmatrix} a + b & a - b \\ a - b & a + b \end{pmatrix}$. Diện tích là $\pi \det A = \pi a b = 2\pi/\sqrt{3}$.
2. Ở đây $n = 2$. Vế trái là $\det(\operatorname{diag}(5, 5))^{1/2} = 5$, và vế phải là $\sqrt{4} + \sqrt{4} = 4$. Bất đẳng thức là ngặt, vì $C$ không phải là một bội của $A$.
3. Ánh xạ $T = -I$ biến hình vuông thành chính nó. Theo @eq:jhne-affine, $-\mathcal{E}_K = \mathcal{E}_K$, nên tâm $b$ thỏa $-b = b$.
:::

::: answer chk:jhne-john

1. Hình vuông chứa $B$. Một vectơ đơn vị $u$ chỉ nằm trên biên của hình vuông khi $\max(|u_1|, |u_2|) = 1$, nên các điểm tiếp xúc là $\pm e_1$ và $\pm e_2$.
2. Các trọng số là $n/2^n = 1/2$. Với $u = (\varepsilon_1, \varepsilon_2)/\sqrt{2}$, ta có $u u^T = \frac{1}{2} \begin{pmatrix} 1 & \varepsilon_1 \varepsilon_2 \\ \varepsilon_1 \varepsilon_2 & 1 \end{pmatrix}$. Hai trong bốn điểm có $\varepsilon_1 \varepsilon_2 = 1$ và hai điểm có $\varepsilon_1 \varepsilon_2 = -1$. Vậy tổng của bốn ma trận là $2I$, và các trọng số $1/2$ cho $I$. Tổng của bốn điểm bằng $0$.
3. Không. Vật thể chứa $B$, và các điểm tiếp xúc của nó chỉ là $\pm e_1$: một vectơ đơn vị $u$ trên biên của $K$ có $|u_1| = 1$ hoặc $|u_2| = 2$, và chỉ $\pm e_1$ thỏa điều này. Mỗi tổng $\sum_i c_i u_i u_i^T$ của các điểm này là một bội của $e_1 e_1^T$, có hạng $1$. Vậy theo @thm:jhne-john, $\mathcal{E}_K \ne B$. Theo @eq:jhne-affine với $T = \operatorname{diag}(1, 2)$, hình elip John là $x^2 + y^2/4 \le 1$.
:::

::: answer chk:jhne-distance

1. Với $T = \operatorname{diag}(1, 2)$, ta có $K = T[-1, 1]^2$, nên $\mathcal{E}_K = TB$ là hình elip $x^2 + y^2/4 \le 1$. Khi đó $K \subseteq \lambda TB$ khi và chỉ khi $[-1, 1]^2 \subseteq \lambda B$, tức là $\lambda \ge \sqrt{2}$.
2. Lục giác gồm sáu tam giác đều có chiều cao $1$, nên các đỉnh của nó cách $0$ một khoảng $2/\sqrt{3} \approx 1.1547$. Số này nhỏ hơn cận $\sqrt{2} \approx 1.4142$ của @thm:jhne-bounds cho các vật thể đối xứng.
3. Với $L = TK$, chính ánh xạ $T$ cho $L \subseteq TK \subseteq 1 \cdot L$. Vậy $d(K, TK) = 1$.
:::

::: answer chk:jhne-brascamp-lieb

1. Với $n = 1$, các $a_i$ là các số, và các tập $I$ là các chỉ số đơn lẻ. Cả hai vế bằng $\sum_i s_i a_i^2$.
2. Đánh số các vectơ $e_1, -e_1, e_2, -e_2$. Các tập $I$ có $2$ phần tử chứa $1$ là $\{1, 2\}$, $\{1, 3\}$ và $\{1, 4\}$, với $c_I = 1/4$. Định thức của $(e_1, -e_1)$ bằng $0$, và hai tập kia có $\det(u_I)^2 = 1$. Vậy tổng là $0 + \frac{1}{4} + \frac{1}{4} = \frac{1}{2} = c_1$, như @eq:jhne-exponent nói.
3. Ở đây $\langle x, u_i \rangle = x_i$, nên vế trái là $\int \prod_i f_i(x_i) \, dx$. Theo @thm:fub-tonelli, tích phân này bằng $\prod_i \int f_i$. Vậy ta còn có dấu bằng với mọi $f_i$.
:::

::: answer chk:jhne-ratio

1. Hình tròn $B$ có $\mathcal{E}_B = B$, nên tỉ số của nó là $1$. Hình chữ nhật là một ảnh tịnh tiến của $\operatorname{diag}(1, \frac{1}{2}) [-1, 1]^2$, nên hình elip lớn nhất của nó có các bán trục $1$ và $\frac{1}{2}$, với diện tích $\pi/2$ (@exr:jhne-rectangle). Tỉ số là $2/(\pi/2) = 4/\pi \approx 1.2732$.
2. Với $n = 1$, vế phải là $1 \cdot 2/1 = 2$. Một vật thể lồi trong $\mathbb{R}$ với $\mathcal{E}_K = B = [-1, 1]$ chính là $[-1, 1]$, có độ dài $2$.
3. Lấy vết của $\sum_i c_i u_i u_i^T = I$, ta được $\sum_i c_i = n$. Vậy $\sum_i d_i = \frac{n+1}{n} \cdot n = n + 1$. Đây cũng là vết của $\sum_i d_i v_i v_i^T = I$ trong $\mathbb{R}^{n+1}$.
:::

::: answer chk:jhne-algorithm

1. Với $q_1 = (0, 0, 1)$, $q_2 = (1, 0, 1)$, $q_3 = (0, 1, 1)$ và $\alpha_i = 1/3$,
$$ X = \frac{1}{3} \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 3 \end{pmatrix} , \qquad c = \Big( \frac{1}{3}, \frac{1}{3} \Big) , \qquad S = \frac{1}{9} \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix} . $$
Cả hai định thức bằng $1/27$. Vì $S^{-1} = 3 \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, @eq:jhne-lifted cho $\rho_i = 1 + 2 = 3$ với mỗi đỉnh. Vậy $\rho = 3 = n + 1$.

2. Với các đỉnh $(\pm 1, \pm 1)$ và các trọng số bằng nhau, ta có $c = 0$ và $S = \frac{1}{4} \sum_i p_i p_i^T = I$. Vậy $\rho_i = 1 + |p_i|^2 = 3 = n + 1$ với mọi $i$, và phép thử $\rho \le (1 + \varepsilon)(n + 1)$ đúng ngay lập tức. Mỗi hình vuông là một ảnh afin của hình vuông này, và một ánh xạ afin không làm thay đổi $\rho_i$ nào.
3. $n + 1$ vectơ $q_i$ sinh ra $\mathbb{R}^{n+1}$, nên ma trận $Q$ có các cột $q_i$ khả nghịch. Khi đó $X = Q \operatorname{diag}(\alpha) Q^T$ và $X^{-1} = Q^{-T} \operatorname{diag}(1/\alpha) Q^{-1}$. Vì $Q^{-1} q_i = e_i$, ta được $\rho_i = 1/\alpha_i$. Lúc bắt đầu $\alpha_i = 1/(n + 1)$, nên mọi $\rho_i = n + 1$, và phương pháp dừng ngay lập tức.
:::

## Bài tập

::: solution exr:jhne-rectangle
Đặt $T = \operatorname{diag}(a, b)$. Khi đó hình chữ nhật là $T[-1, 1]^2$. Theo ví dụ về hình lập phương trong Mục 9.3, $\mathcal{E}_{[-1, 1]^2} = B$. Vậy @eq:jhne-affine cho $\mathcal{E}_K = TB$, và đây là hình elip $x^2/a^2 + y^2/b^2 \le 1$.
:::

::: solution exr:jhne-polygon
Đa giác là $P = \{ x : \langle x, u_k \rangle \le 1 \text{ với mọi } k \}$. Nó chứa $B$, và mỗi $u_k$ nằm trên biên của nó, nên các $u_k$ là các điểm tiếp xúc. Đặt $\omega = e^{2\pi i/m}$. Vì $\omega \ne 1$ và $\omega^m = 1$, ta có $\sum_k \omega^k = 0$, và do đó $\sum_k u_k = 0$.

Với $\theta_k = 2\pi k/m$, ta có
$$ u_k u_k^T = \frac{1}{2} \begin{pmatrix} 1 + \cos 2\theta_k & \sin 2\theta_k \\ \sin 2\theta_k & 1 - \cos 2\theta_k \end{pmatrix} . $$
Với $m \ge 3$, ta cũng có $\omega^2 \ne 1$, nên $\sum_k \omega^{2k} = 0$, và các tổng của $\cos 2\theta_k$ và của $\sin 2\theta_k$ bằng $0$. Do đó $\sum_k u_k u_k^T = \frac{m}{2} I$, và các trọng số $c_k = 2/m$ cho một phân tích John. Theo @thm:jhne-john, $\mathcal{E}_P = B$, là hình tròn đơn vị.
:::

::: solution exr:jhne-trace

1. Ảnh của $\sum_i c_i u_i u_i^T = I$ nằm trong không gian sinh bởi các $u_i$, nên các $u_i$ sinh ra $\mathbb{R}^n$ và $m \ge n$. Nếu $m = n$, các $u_i$ là một cơ sở, và $\sum_i c_i u_i = 0$ với mọi $c_i > 0$ là không thể. Vậy $m \ge n + 1$.
2. Mục 9.3 chứng tỏ $\sum_i c_i = n$ và $c_j \le 1$ chỉ từ đẳng thức thứ hai. Với $m = n$, điều này buộc mọi $c_i = 1$. Khi đó $1 = \sum_i \langle u_j, u_i \rangle^2 = 1 + \sum_{i \ne j} \langle u_j, u_i \rangle^2$, nên $\langle u_j, u_i \rangle = 0$ khi $i \ne j$, và các $u_i$ trực chuẩn.
3. Đặt $w_i = \sqrt{c_i} (u_i, 1/\sqrt{n}) \in \mathbb{R}^{n+1}$, và gọi $W$ là ma trận có các cột $w_1, \dots, w_{n+1}$. Khi đó
$$ W W^T = \sum_i w_i w_i^T = \begin{pmatrix} \sum_i c_i u_i u_i^T & \sum_i c_i u_i / \sqrt{n} \\ \sum_i c_i u_i^T / \sqrt{n} & \sum_i c_i / n \end{pmatrix} = I . $$
Vậy ma trận vuông $W$ là ma trận trực giao, và ta cũng có $W^T W = I$, tức là $\langle w_i, w_j \rangle = \delta_{ij}$. Với $i = j$, điều này cho $c_i (1 + 1/n) = 1$, nên $c_i = n/(n + 1)$. Với $i \ne j$, nó cho $\sqrt{c_i c_j} (\langle u_i, u_j \rangle + 1/n) = 0$, nên $\langle u_i, u_j \rangle = -1/n$.
:::

::: solution exr:jhne-hexagon
Hình tròn có $\mathcal{E}_B = B$, nên tỉ số của nó là $1$. Theo @exr:jhne-polygon với $m = 6$, lục giác đều $P$ bao quanh $B$ có $\mathcal{E}_P = B$, và các trọng số $2/6 = 1/3$ trên sáu điểm $u_k$ cho một phân tích John. Lục giác gồm sáu tam giác có đáy $2/\sqrt{3}$ và chiều cao $1$, nên diện tích của nó là $6/\sqrt{3} = 2\sqrt{3}$. Tỉ số là $2\sqrt{3}/\pi \approx 1.1027$. Mỗi lục giác đều là ảnh của $P$ qua một phép đồng dạng, nên nó có cùng tỉ số.
:::

::: solution exr:jhne-half-disc
Phép đối xứng $(x, y) \mapsto (-x, y)$ biến $K$ thành chính nó. Theo @exr:jhne-symmetry, nó biến $\mathcal{E}_K$ thành chính nó. Vậy $\mathcal{E}_K$ có tâm nằm trên trục $y$ và có các trục song song với các trục tọa độ. Đây là lý do ta tìm một hình elip $E$ có dạng đã cho.

Gọi $E$ là hình elip $x^2/a^2 + (y - b)^2/b^2 \le 1$ với $a^2 = 2/3$ và $b^2 = 2/9$, và lấy một điểm biên $(x, y)$ của $E$. Khi đó $0 \le y \le 2b$ và $x^2 = a^2 - 3(y - b)^2$, vì $a^2/b^2 = 3$. Với $3b^2 = 2/3 = a^2$, điều này cho
$$ x^2 + y^2 = 6by - 2y^2 = 1 - 2 \Big( y - \frac{3b}{2} \Big)^2 \le 1 , $$
vì $\frac{9}{2} b^2 = 1$. Vậy biên của $E$ nằm trong $K$, và bao lồi $E$ của biên đó cũng nằm trong $K$. Biên của $E$ gặp đáy $y = 0$ chỉ tại $(0, 0)$, và nó gặp cung tròn chỉ tại nơi $y = 3b/2 = 1/\sqrt{2}$, tức là tại $x = \pm 1/\sqrt{2}$.

Đặt $T(x, y) = (x/a, (y - b)/b)$. Khi đó $TE = B$, và $B \subseteq TK$. Ba điểm ở trên đi đến $(0, -1)$ và $(\pm \frac{1}{\sqrt{2} a}, \frac{1}{2}) = (\pm \frac{\sqrt{3}}{2}, \frac{1}{2})$. Chúng nằm trên biên của $TK$, nên chúng là các điểm tiếp xúc của $TK$. Chúng là các vectơ đơn vị cách nhau các góc $2\pi/3$, nên theo Mục 9.1, các trọng số $2/3$ cho một phân tích John. Theo @thm:jhne-john, $\mathcal{E}_{TK} = B$, và theo @eq:jhne-affine, $\mathcal{E}_K = T^{-1} B = E$.

Diện tích của $E$ là $\pi a b = \pi \sqrt{2/3} \sqrt{2}/3 = 2\pi/(3\sqrt{3})$, và diện tích của $K$ là $\pi/2$. Vậy hình elip chiếm phần $4/(3\sqrt{3}) \approx 0.7698$ của $K$.
:::

::: solution exr:jhne-compute-khachiyan
Hàm `Khachiyan` của Mục 9.7 cho các kết quả sau. Cận là $8 \cdot 3 \log 5 + 64 \cdot 3/\varepsilon$, lấy từ @thm:jhne-khachiyan.

| $\varepsilon$ | số bước | tâm | diện tích | cận |
| --- | --- | --- | --- | --- |
| $0.1$ | $2$ | $(2.0409, 1.6651)$ | $22.4379$ | $1959$ |
| $0.01$ | $118$ | $(2.2835, 1.6317)$ | $20.7815$ | $19239$ |
| $0.001$ | $1548$ | $(2.3150, 1.6241)$ | $20.6447$ | $192039$ |

Phép thử `TestFive` trong `examples/G26/john` in ra các số này. Số bước nằm rất xa dưới cận. Với $n = 2$, định lý nói rằng diện tích không quá $(1 + 3\varepsilon/2)$ lần diện tích nhỏ nhất. Hình elip của phương pháp chứa các điểm, nên diện tích của nó ít nhất bằng diện tích nhỏ nhất. Với $\varepsilon = 0.001$, diện tích nhỏ nhất nằm trong $[20.6447/1.0015, 20.6447] = [20.6138, 20.6447]$.

Tại $\varepsilon = 0.001$, các trọng số là $0.3083$, $0.1890$, $0.1881$, $0.3093$ và $0.0053$, nên điểm $(0, 2)$ nhận trọng số gần $0$. Giá trị $\rho_5 \approx 2.6797$ của nó vẫn nhỏ hơn $n + 1 = 3$, trong khi bốn giá trị kia gần $3$. Một bước chỉ thêm trọng số cho một điểm có $\rho_j = \rho > n + 1$, và nó nhân các trọng số khác với $1 - \beta$. Vậy trọng số của $(0, 2)$ chỉ giảm. Theo @eq:jhne-lifted, $\rho_5 < 3$ có nghĩa là $(0, 2)$ nằm bên trong hình elip cuối cùng. Thực ra hình elip nhỏ nhất bao quanh bốn điểm kia có diện tích $20.6310$ và chứa $(0, 2)$ trong phần trong của nó. Một lần chạy với $\varepsilon = 10^{-6}$ cần $1{,}773{,}818$ bước và cho diện tích này, với trọng số $0.0000$ trên $(0, 2)$.
:::

::: solution exr:jhne-symmetry
Theo @eq:jhne-affine, $T \mathcal{E}_K = \mathcal{E}_{TK} = \mathcal{E}_K$.

Nếu $K = -K$, lấy $T = -I$. Khi đó $-\mathcal{E}_K = \mathcal{E}_K$, nên tâm $b$ của $\mathcal{E}_K$ thỏa $b = -b = 0$.

Cho $K$ là một $m$-giác đều có tâm $0$, và gọi $R$ là phép quay một góc $\theta = 2\pi/m$, khi đó $0 < \theta < \pi$ và $RK = K$. Viết $\mathcal{E}_K = AB + b$. Phép quay biến hình elip thành chính nó, nên nó giữ cố định tâm của hình elip: $Rb = b$. Vì $R$ không giữ cố định vectơ nào ngoài $0$, ta có $b = 0$. Ta có $AB = \{ x : x^T M x \le 1 \}$ với $M = A^{-2}$, và $RAB = AB$ cho $R M R^T = M$, vì một dạng toàn phương xác định dương được xác định bởi tập nơi nó không quá $1$. Nếu $Mv = \mu v$, thì $M Rv = R M v = \mu Rv$. Nếu $M$ có hai trị riêng khác nhau, mỗi không gian riêng sẽ là một đường thẳng mà $R$ biến thành chính nó. Khi đó $R$ sẽ có một vectơ riêng thực, và điều này sai khi $0 < \theta < \pi$. Vậy $M = \mu I$, và $\mathcal{E}_K$ là một hình tròn.
:::

::: solution exr:jhne-square-disc
Với $T = I$, ta có $B \subseteq [-1, 1]^2 \subseteq \sqrt{2} B$, nên $d \le \sqrt{2}$.

Bây giờ cho $B \subseteq TK \subseteq \lambda B$ với $K = [-1, 1]^2$ và một ánh xạ tuyến tính khả nghịch $T$. Tập $TK$ là một hình bình hành có tâm $0$, nên $TK = \{ x : |\langle x, a_1 \rangle| \le 1, \ |\langle x, a_2 \rangle| \le 1 \}$, với $a_1, a_2$ là các hàng của $T^{-1}$. Vì $a_j/|a_j| \in B \subseteq TK$, ta được $|a_j| \le 1$. Ánh xạ có các hàng $a_1, a_2$ biến $TK$ lên $[-1, 1]^2$, nên theo @thm:det-volume,
$$ \operatorname{vol}(TK) = \frac{4}{|\det(a_1, a_2)|} \ge \frac{4}{|a_1| |a_2|} \ge 4 . $$
Mặt khác, các đỉnh $\pm p$ và $\pm q$ của $TK$ nằm trong $\lambda B$. Hình bình hành có các đường chéo $2p$ và $2q$, nên diện tích của nó là $2 |\det(p, q)| \le 2 |p| |q| \le 2\lambda^2$. Do đó $4 \le 2\lambda^2$, và $\lambda \ge \sqrt{2}$. Vậy $d = \sqrt{2}$.
:::

::: solution exr:jhne-lean-cube
Trên giấy, đây là ví dụ về hình lập phương trong Mục 9.3. Trong Lean, vectơ $e_i$ là `Pi.single i 1`, và $u u^T$ là `Matrix.vecMulVec u u`. Mã dưới đây chạy được trên máy thử của chúng tôi với Mathlib.

```lean
import Mathlib

open Matrix

theorem cube_decomposition (n : ℕ) :
    (∑ i : Fin n, (1 / 2 : ℝ) • (vecMulVec (Pi.single i 1) (Pi.single i 1) +
      vecMulVec (-(Pi.single i 1 : Fin n → ℝ)) (-(Pi.single i 1)))
        : Matrix (Fin n) (Fin n) ℝ) = 1 ∧
    (∑ i : Fin n, (1 / 2 : ℝ) • ((Pi.single i 1 : Fin n → ℝ) + -(Pi.single i 1))) = 0 := by
  constructor
  · ext j k
    simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.add_apply, vecMulVec_apply,
      Pi.neg_apply, neg_mul_neg, smul_eq_mul]
    rw [Finset.sum_eq_single j]
    · by_cases h : j = k
      · subst h; norm_num
      · simp [h, Matrix.one_apply_ne h]
    · intro b _ hb
      simp [Pi.single_apply, Ne.symm hb]
    · simp
  · simp
```
:::

::: solution exr:jhne-holder
Trong $\mathbb{R}$, các vectơ đơn vị là $\pm 1$. Lấy mọi $u_i = 1$. Khi đó $\sum_i c_i u_i u_i^T = \sum_i c_i = 1$, nên @thm:jhne-brascamp-lieb với $n = 1$ cho $\int \prod_i f_i^{c_i} \le \prod_i (\int f_i)^{c_i}$ với các hàm khả tích $f_i \ge 0$.

Để chứng minh bất đẳng thức Hölder, trước hết xét trường hợp một trong hai số $\|g\|_p$ và $\|h\|_q$ bằng $0$. Khi đó $gh = 0$ hầu khắp nơi và cả hai vế bằng $0$. Trong trường hợp còn lại, ta có thể giả thiết rằng cả hai số đều hữu hạn. Đặt $f_1 = |g|^p$, $f_2 = |h|^q$, $c_1 = 1/p$ và $c_2 = 1/q$. Khi đó $f_1^{c_1} f_2^{c_2} = |gh|$, và bất đẳng thức cho $\int |gh| \le (\int |g|^p)^{1/p} (\int |h|^q)^{1/q} = \|g\|_p \|h\|_q$.
:::

::: solution exr:jhne-three-directions
Cho $u_1, u_2, u_3$ là các vectơ đơn vị trong $\mathbb{R}^2$ cách nhau các góc $2\pi/3$, với $c_i = 2/3$. Theo Mục 9.1, $\sum_i c_i u_i u_i^T = I$ và $u_1 + u_2 + u_3 = 0$. Vậy $\langle x, u_3 \rangle = -\langle x, u_1 \rangle - \langle x, u_2 \rangle$.

Ta có thể giả thiết rằng ba chuẩn đều hữu hạn. Đặt $f_1 = F^{3/2}$, $f_2 = G^{3/2}$ và $f_3(r) = H(-r)^{3/2}$, khi đó $f_i^{c_i} = f_i^{2/3}$ cho lại $F$, $G$ và $H(-\,\cdot)$. Theo @thm:jhne-brascamp-lieb,
$$ \int_{\mathbb{R}^2} F(\langle x, u_1 \rangle) G(\langle x, u_2 \rangle) H(\langle x, u_1 \rangle + \langle x, u_2 \rangle) \, dx \le \|F\|_{3/2} \|G\|_{3/2} \|H\|_{3/2} . $$
Ánh xạ tuyến tính $x \mapsto (\langle x, u_1 \rangle, \langle x, u_2 \rangle)$ có định thức $\pm \sin(2\pi/3) = \pm \sqrt{3}/2$. Theo @thm:cvar-linear, vế trái bằng $\frac{2}{\sqrt{3}} \int \int F(s) G(t) H(s + t) \, ds \, dt$. Điều này cho bất đẳng thức cần chứng minh.

Với $f_i(t) = e^{-\pi t^2}$, định lý cho dấu bằng. Khi đó $F = G = H = e^{-(2\pi/3) t^2}$, và các hàm Gauss này cho dấu bằng.
:::

::: solution exr:jhne-cross-lowner
Mọi điểm của $C$ thỏa $|x| \le \sum_i |x_i| \le 1$, nên $C \subseteq B$. $2n$ vectơ đơn vị $\pm e_i$ nằm trong $C$, và với các trọng số $1/2$, chúng lập thành một phân tích John, như với hình lập phương trong Mục 9.3. Theo @prop:jhne-lowner-test, $B$ là ellipsoid Löwner của $C$.

Đa diện chữ thập $P$ của Mục 9.3 là $\sqrt{n} C$ và có $\mathcal{E}_P = B$. Theo @eq:jhne-affine với $T = n^{-1/2} I$, ta có $\mathcal{E}_C = n^{-1/2} B$.
:::

::: solution exr:jhne-few-points

1. Theo @thm:jhne-john, có các trọng số $a_j, b_j \ge 0$ trên các điểm tiếp xúc $u_j$ và $-u_j$ với $\sum_j (a_j + b_j) u_j u_j^T = I$. Đặt $c_j = a_j + b_j$. Nếu có một $c_j = 0$, tổng có ít hơn $n$ số hạng và có hạng nhỏ hơn $n$, điều này sai. Vậy $\sum_{j=1}^n c_j u_j u_j^T = I$ với mọi $c_j > 0$, và phần 2 của @exr:jhne-trace chứng tỏ các $u_j$ trực chuẩn. Theo @lem:jhne-contact, $|\langle x, u_j \rangle| \le 1$ với $x \in K$ và mọi $j$, tức là $U^T x \in [-1, 1]^n$. Vậy $K \subseteq U[-1, 1]^n$.
2. Theo @exr:jhne-polygon, lục giác có sáu điểm tiếp xúc $u_k$ tại các góc $k\pi/3$, nên nó có ba cặp $\pm u_0$, $\pm u_1$, $\pm u_2$. Một phân tích với hai cặp dùng không quá hai phương. Như trong phần 1, các trọng số của mỗi cặp có tổng $c_j > 0$, nên $c_j u_j u_j^T + c_l u_l u_l^T = I$, và cùng lập luận đó chứng tỏ $\langle u_j, u_l \rangle = 0$. Nhưng hai vectơ bất kỳ trong $u_0, u_1, u_2$ tạo với nhau góc $\pi/3$ hoặc $2\pi/3$. Vậy hai cặp là không đủ, và một phân tích cần cả ba cặp.
:::

::: solution exr:jhne-polar-ellipsoids
Với $|z| \le 1$ và một ma trận đối xứng $A$, ta có $\langle Az, y \rangle = \langle z, Ay \rangle$, và giá trị lớn nhất của đại lượng này là $|Ay|$. Vậy $y \in (AB)^\circ$ khi và chỉ khi $|Ay| \le 1$, tức là $y \in A^{-1} B$.

Tiếp theo ta chứng minh rằng với một ellipsoid $E$ có tâm $0$, $E \subseteq K$ khi và chỉ khi $K^\circ \subseteq E^\circ$. Nếu $E \subseteq K$ và $y \in K^\circ$, thì $\langle x, y \rangle \le 1$ với $x \in E$, nên $y \in E^\circ$. Ngược lại, cho $K^\circ \subseteq E^\circ$ và giả sử $x \in E \setminus K$. Theo @thm:cvxh-separation, có $y$ với $\langle x, y \rangle > h_K(y)$. Vì $0$ là một điểm trong của $K$, ta có $h_K(y) > 0$. Khi đó $y' = y/h_K(y)$ nằm trong $K^\circ$, và $\langle x, y' \rangle > 1$, nên $y' \notin E^\circ$. Điều này sai, nên $E \subseteq K$.

Cho $K = -K$. Nếu $rB \subseteq K \subseteq RB$, thì $R^{-1} B \subseteq K^\circ \subseteq r^{-1} B$, và $K^\circ$ đóng và lồi, nên nó là một vật thể lồi có $0$ nằm trong phần trong. Ngoài ra $K^\circ = -K^\circ$. Theo @cor:jhne-lowner và tính duy nhất, ellipsoid Löwner của $K^\circ$ có tâm $0$, và $\mathcal{E}_K$ cũng có tâm $0$. Mỗi ellipsoid có tâm $0$ là $AB$ với $A$ xác định dương. Theo hai bước ở trên, $AB \subseteq K$ khi và chỉ khi $K^\circ \subseteq A^{-1} B$. Thể tích của $AB$ là $\kappa_n \det A$, và thể tích của $A^{-1} B$ là $\kappa_n / \det A$. Vậy $AB$ là ellipsoid lớn nhất có tâm $0$ trong $K$ khi và chỉ khi $A^{-1} B$ là ellipsoid nhỏ nhất có tâm $0$ bao quanh $K^\circ$. Do đó ellipsoid Löwner của $K^\circ$ là $(\mathcal{E}_K)^\circ$.
:::

::: solution exr:jhne-gaussian-equality

1. Lấy vết của $\sum_i c_i u_i u_i^T = I$, ta được $\sum_i c_i = n$. Theo @thm:cvar-linear và @prop:cvar-gaussian, $\int_{\mathbb{R}} e^{-\lambda t^2} \, dt = \sqrt{\pi/\lambda}$, nên vế phải là $(\pi/\lambda)^{n/2}$. Vì $\sum_i c_i \langle x, u_i \rangle^2 = |x|^2$, vế trái cũng là $\int e^{-\lambda |x|^2} \, dx = (\pi/\lambda)^{n/2}$.
2. Mỗi $f_i$ có tích phân bằng $1$, nên vế phải bằng $1$. Đặt $z_0 = \sum_i c_i a_i u_i$. Vì $\sum_i c_i \langle x, u_i \rangle u_i = x$,
$$ \sum_i c_i (\langle x, u_i \rangle - a_i)^2 = |x|^2 - 2 \langle x, z_0 \rangle + \sum_i c_i a_i^2 = |x - z_0|^2 + D , $$
với $D = \sum_i c_i a_i^2 - |z_0|^2$. Một phép tịnh tiến không làm thay đổi tích phân, nên vế trái là $e^{-\pi D}$. Cùng đẳng thức đó tại $x = z_0$ cho $D = \sum_i c_i (a_i - \langle z_0, u_i \rangle)^2 \ge 0$. Vậy dấu bằng xảy ra khi và chỉ khi $D = 0$, tức là $a_i = \langle z_0, u_i \rangle$ với mọi $i$. Ngược lại, nếu $a_i = \langle z, u_i \rangle$ với mọi $i$, thì $z_0 = \sum_i c_i \langle z, u_i \rangle u_i = z$, và $D = 0$.
:::

::: solution exr:jhne-cube-section
Đặt $Q = [-1/2, 1/2]^n$, $y_i = \langle y, e_i \rangle$ và $J = \{ i : Pe_i \ne 0 \}$. Với $x \in H$, ta có $\langle x, e_i \rangle = \langle Px, e_i \rangle = \langle x, Pe_i \rangle$. Nếu $i \notin J$, điều kiện $|\langle x + y, e_i \rangle| \le 1/2$ trở thành $|y_i| \le 1/2$ và không phụ thuộc vào $x$. Với $i \in J$, nó trở thành $\langle x, u_i \rangle \in I_i$, với một khoảng $I_i$ có độ dài $1/|Pe_i| = c_i^{-1/2}$.

Chọn một cơ sở trực chuẩn của $H$, để $H$ trở thành $\mathbb{R}^k$. Trên $H$,
$$ \sum_{i \in J} c_i u_i u_i^T = \sum_i Pe_i (Pe_i)^T = P \Big( \sum_i e_i e_i^T \Big) P = P , $$
và đây là ánh xạ đồng nhất của $H$. Một phép tịnh tiến không làm thay đổi thể tích $k$ chiều, nên theo @thm:jhne-brascamp-lieb trong $H$ với các hàm chỉ thị $f_i$ của $I_i$,
$$ \operatorname{vol}_k\big( (H + y) \cap Q \big) \le \int_H \prod_{i \in J} f_i(\langle x, u_i \rangle)^{c_i} \, dx \le \prod_{i \in J} c_i^{-c_i/2} . $$
Lấy vết, ta được $\sum_{i \in J} c_i = \operatorname{tr} P = k$. Bất đẳng thức có trọng số giữa trung bình cộng và trung bình nhân trong chứng minh của @lem:jhne-determinant, với các trọng số $c_i/k$ và các số $1/c_i$, cho
$$ \prod_{i \in J} \Big( \frac{1}{c_i} \Big)^{c_i/k} \le \sum_{i \in J} \frac{c_i}{k} \cdot \frac{1}{c_i} = \frac{|J|}{k} \le \frac{n}{k} . $$
Nâng bất đẳng thức này lên lũy thừa $k/2$, ta được $\prod_{i \in J} c_i^{-c_i/2} \le (n/k)^{k/2}$.
:::

::: solution exr:jhne-near-simplex
Cho $u_i$ và $c_i$ là một phân tích John với các điểm tiếp xúc của $K$, có được từ @thm:jhne-john. Khi đó $\sum_i c_i = 2$.

1. Giả sử có một cung mở có độ dài $2a > 2\pi/3$ không chứa $u_i$ nào. Sau một phép quay, trung điểm của cung là $-e_1$. Khi đó mỗi $u_i = (\cos \theta_i, \sin \theta_i)$ có $|\theta_i - \pi| \ge a$, nên $x_i = \cos \theta_i \ge -\cos a$. Đặt $q(x) = (x + \cos a)(1 - x)$, một hàm $\ge 0$ trên $[-\cos a, 1]$. Các đẳng thức cho $\sum_i c_i x_i = 0$ và $\sum_i c_i x_i^2 = \langle e_1, e_1 \rangle = 1$. Do đó
$$ 0 \le \sum_i c_i q(x_i) = (1 - \cos a) \sum_i c_i x_i - \sum_i c_i x_i^2 + \cos a \sum_i c_i = 2 \cos a - 1 . $$
Nhưng $a > \pi/3$ cho $\cos a < 1/2$, mâu thuẫn.

2. Sắp các điểm phân biệt $u_1, \dots, u_m$ theo góc của chúng, và gọi $\varphi_1, \dots, \varphi_m > 0$ là các góc giữa hai điểm liên tiếp, có tổng bằng $2\pi$. Theo phần 1, mỗi $\varphi_j \le 2\pi/3$. Theo @lem:jhne-contact, $K \subseteq Q = \{ x : \langle x, u_i \rangle \le 1 \text{ với mọi } i \}$. Vì mọi góc này đều nhỏ hơn $\pi$, $Q$ là đa giác có các cạnh chạm $B$ tại các $u_j$. Các đoạn thẳng từ $0$ đến các $u_j$ và đến các đỉnh cắt $Q$ thành $m$ hình diều. Hình diều ứng với một góc $\varphi$ gồm hai tam giác vuông có các cạnh góc vuông $1$ và $\tan(\varphi/2)$, nên diện tích của nó là $\tan(\varphi/2)$. Hàm $\tan(\varphi/2)$ lồi ngặt trên $[0, \pi)$, nên trên $[0, 2\pi/3]$ nó nằm dưới dây cung của nó: $\tan(\varphi/2) \le \frac{3\sqrt{3}}{2\pi} \varphi$, và dấu bằng chỉ xảy ra tại hai đầu mút. Do đó
$$ \operatorname{vol}(K) \le \operatorname{vol}(Q) = \sum_j \tan \frac{\varphi_j}{2} \le \frac{3\sqrt{3}}{2\pi} \sum_j \varphi_j = 3\sqrt{3} . $$
Nếu $\operatorname{vol}(K) = 3\sqrt{3}$, thì mọi góc đều bằng $2\pi/3$, nên $m = 3$, và $Q$ là một tam giác đều bao quanh $B$, tức là một ảnh quay $RP$. Ngoài ra $\operatorname{vol}(Q \setminus K) = 0$. Nếu một điểm $x \in Q$ không nằm trong $K$, thì một hình tròn quanh $x$ không gặp tập đóng $K$ và gặp phần trong của $Q$ theo một tập mở có diện tích dương. Vậy $K = Q = RP$. Ngược lại, $\operatorname{vol}(P) = 3\sqrt{3}$ theo @eq:jhne-simplex-volume.

3. Giả sử khẳng định sai với một $\varepsilon > 0$ nào đó. Khi đó có các vật thể $K_j$ với $\mathcal{E}_{K_j} = B$, $\operatorname{vol}(K_j) \to 3\sqrt{3}$, và $d_H(K_j, RP) > \varepsilon$ với mọi phép quay $R$. Theo @thm:jhne-bounds, $K_j \subseteq 2B$. Theo @thm:cbod-blaschke, có một dãy con hội tụ đến một vật thể lồi $K$, và theo @prop:cbod-volume, $\operatorname{vol}(K) = 3\sqrt{3}$. Mỗi điểm của $B$ nằm trong mọi $K_j$, nên $B \subseteq K$.

Ta chứng minh rằng $\mathcal{E}_K = B$. Giả sử có một ellipsoid $E' \subseteq K$ với $\operatorname{vol}(E') > \pi$. Co nó lại một chút về phía tâm của nó, thành một ellipsoid $E''$ với $\operatorname{vol}(E'') > \pi$ và $E'' + rB \subseteq E'$ với một $r > 0$ nào đó. Lấy $j$ với $d_H(K_j, K) < r$. Nếu một điểm $x \in E''$ không nằm trong $K_j$, thì @thm:cvxh-separation cho một vectơ đơn vị $u$ với $\langle x, u \rangle > h_{K_j}(u)$. Khi đó $x + ru \in K$ cho $h_K(u) \ge \langle x, u \rangle + r > h_{K_j}(u) + r$. Điều này mâu thuẫn với @prop:cbod-metric. Vậy $E'' \subseteq K_j$, và điều này mâu thuẫn với $\mathcal{E}_{K_j} = B$. Do đó không có ellipsoid nào trong $K$ lớn hơn $B$, và theo tính duy nhất, $\mathcal{E}_K = B$.

Khi đó phần 2 cho $K = RP$ với một phép quay $R$. Nhưng $d_H(K_j, RP) > \varepsilon$ với mọi $j$ của dãy con, trong khi $K_j \to K$. Đây là mâu thuẫn.
:::

::: solution exr:jhne-barthe-reverse
Cho $f_i$ dương và liên tục trên một khoảng mở $J_i$, bằng $0$ ngoài $J_i$, và có $\int f_i = 1$. Khi đó vế phải bằng $1$. Cho $G$ và $F_i$ như ở bước 1 của chứng minh của @thm:jhne-brascamp-lieb, và đặt $S_i = F_i^{-1} \circ G$. Đây là một song ánh lớp $C^1$ từ $\mathbb{R}$ lên $J_i$ với $S_i' > 0$. Lấy đạo hàm hai vế của $F_i(S_i(s)) = G(s)$, ta được
$$ f_i(S_i(s)) \, S_i'(s) = e^{-\pi s^2} . $$
Đặt $\Psi(y) = \sum_i c_i S_i(\langle y, u_i \rangle) u_i$ với $y \in \mathbb{R}^n$. Khi đó $D\Psi(y) = \sum_i c_i S_i'(\langle y, u_i \rangle) u_i u_i^T$. Như với $\Phi$ ở bước 1, $D\Psi(y)$ xác định dương, $\Psi$ là đơn ánh, và $\Psi$ là một song ánh lớp $C^1$ từ $\mathbb{R}^n$ lên một tập mở, với ánh xạ ngược lớp $C^1$. Phần 1 của @lem:jhne-determinant cho $\det D\Psi(y) \ge \prod_i S_i'(\langle y, u_i \rangle)^{c_i}$.

Gọi $h$ là hàm dưới dấu tích phân ở vế trái. Điểm $\Psi(y)$ có dạng $\sum_i c_i \theta_i u_i$ với $\theta_i = S_i(\langle y, u_i \rangle)$, nên
$$ h(\Psi(y)) \det D\Psi(y) \ge \prod_i \big( f_i(S_i(\langle y, u_i \rangle)) \, S_i'(\langle y, u_i \rangle) \big)^{c_i} = e^{-\pi \sum_i c_i \langle y, u_i \rangle^2} = e^{-\pi |y|^2} . $$
Bây giờ cho $g \ge h$ là một hàm đo được. Theo phần 2 của @thm:cvar-change-of-variables,
$$ \int_{\mathbb{R}^n} g \ge \int_{\Psi(\mathbb{R}^n)} g = \int_{\mathbb{R}^n} g(\Psi(y)) \det D\Psi(y) \, dy \ge \int_{\mathbb{R}^n} e^{-\pi |y|^2} \, dy = 1 . $$
Cận dưới đúng trên mọi hàm $g$ như vậy là tích phân ngoài, nên vế trái ít nhất là $1$.
:::
