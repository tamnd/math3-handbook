---
title: "Lời giải"
source: content/P8-high-dimensional-probability/06-random-matrices/solutions.md
source_hash: "250167a7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rmn-opening
1. Ma trận là $\pm e f^{\mathsf T}$ với $e = (1, \ldots, 1) \in \mathbb{R}^m$ và $f = (1, \ldots, 1) \in \mathbb{R}^n$. Ma trận này có hạng $1$ và có các giá trị kỳ dị $\sqrt{mn}, 0, \ldots, 0$.
2. Bình phương của mỗi phần tử là $1$, nên tổng bằng $mn = 250000$. Trung bình của các bình phương là $m = 1000$, và căn bậc hai của nó là $31.6$.
:::

::: answer chk:rmn-covering
1. Với $\varepsilon \le 1$, một hình cầu bán kính $\varepsilon$ chỉ chứa tâm của nó, và mọi khoảng cách đều ít nhất là $\varepsilon$. Vậy $N = P = k$. Với $\varepsilon > 1$, một hình cầu chứa tất cả các điểm, và một cách xếp không được có hai điểm. Vậy $N = P = 1$.
2. $9^{100} = 10^{100 \log_{10} 9}$, vào khoảng $10^{95.4}$.
3. Không. Với $\varepsilon = 1.01$, hình cầu quanh $0$ phủ $B$, nên $N(B, \varepsilon) = 1$. Hai đầu mút có khoảng cách $2$, và các điểm của một lưới phải thuộc $T$. Vậy $N(T, \varepsilon) = 2$.
:::

::: answer chk:rmn-upper
1. Cận hợp cần đuôi của $\langle Ax, y \rangle$ với các vectơ $x$ và $y$ không phụ thuộc vào $A$. Nếu lưới phụ thuộc vào $A$ thì các điểm của lưới là ngẫu nhiên, và @eq:sgv-hoeffding-weights không nói gì về chúng.
2. Hai lưới có không quá $17^n$ và $17^m$ điểm, và nhân tử của bổ đề là $\frac43$. Từ đó ta được $\frac83 \sqrt{\log 17} = 4.488\ldots$, nên $4.5$ là đủ.
3. Với $2 e^{-t^2} < 1$, tức là $t > \sqrt{\log 2} = 0.83$.
:::

::: answer chk:rmn-two-sided
1. Ma trận là một cột có các phần tử độc lập, $\mathbb{E} a_i^2 = 1$ và $s_1(A) = \lvert A \rvert$. Định lý nói rằng $\big\lvert \lvert A \rvert - \sqrt m \big\rvert \le CK^2(1 + t)$. Không kể các hằng số, đây là @thm:rvd-norm.
2. $K = \sqrt{8/3}$, với mọi $n$ (@thm:rvd-sphere).
3. $A = e X^{\mathsf T}$ với $\lvert e \rvert = \sqrt m$, nên các giá trị kỳ dị là $\sqrt m \, \lvert X \rvert, 0, \ldots, 0$. Các hàng không độc lập, nên không thể áp dụng định lý.
:::

::: answer chk:rmn-chaos
1. Với $B = (b)$, vế trái là $b^2 \, \mathbb{E} X_1^4$ và vế phải là $16 b^2 (\mathbb{E} X_1^2)^2$. Bất đẳng thức sai nếu $\mathbb{E} X_1^4 > 16 (\mathbb{E} X_1^2)^2$ và $b \ne 0$.
2. Dạng bằng $\sum_i a_{ii} X_i^2 = \operatorname{tr} A$ trong mọi trường hợp, nên xác suất bằng $0$ với mọi $t > 0$. Định lý chỉ cho một cận mũ, vì định lý dùng chuẩn $\psi_2$ chứ không dùng việc các bình phương là hằng số.
3. $\mathbb{E} X_i X_j$ bằng $1$ nếu $i = j$ và bằng $0$ nếu không. Vậy kỳ vọng là $\operatorname{tr} A$.
:::

::: answer chk:rmn-communities
1. Trong Bước 2. Với $q = 0$, hai giá trị riêng của $\bar A$ bằng nhau, và vectơ riêng thứ nhất $e/\sqrt n$ có cùng giá trị riêng với $v/\sqrt n$. Khi đó mọi vectơ đơn vị của mặt phẳng sinh bởi $e$ và $v$ đều là vectơ riêng.
2. Phân phối của bảng ứng với $v$ và phân phối ứng với $-v$ là như nhau.
3. Lấy $T = S + \delta y y^{\mathsf T}$ với một số nhỏ $\delta > 0$. Giá trị riêng lớn nhất là $1 + \delta$, với vectơ riêng $y$, và $\lVert T - S \rVert = \delta$.
:::

::: answer chk:rmn-square
1. $G$ là một biến $g_1$ có phân phối $N(0, 1)$, và $s_1(G) = \lvert g_1 \rvert$. Xác suất chính xác $\mathbb{P}(\lvert g_1 \rvert \le \varepsilon)$ không vượt quá $\sqrt{2/\pi} \, \varepsilon$. Cận của định lý lớn gấp bốn lần giá trị này.
2. Nếu $\nu$ phụ thuộc vào $G_1$ thì $\langle G_1, \nu \rangle$ không nhất thiết có phân phối $N(0, 1)$. Chẳng hạn, biến này bằng $0$ nếu $\nu$ trực giao với $G_1$.
3. $\lVert G^{-1} \rVert \ge \lvert G^{-1} e_1 \rvert$, và vế phải có cùng phân phối với $1/\lvert g_1 \rvert$. Trên $[0, 1]$, mật độ của $\lvert g_1 \rvert$ ít nhất là một hằng số $a > 0$, nên kỳ vọng ít nhất là $\int_0^1 \frac as \, ds = \infty$.
:::

::: answer chk:rmn-computing
1. Thuật toán trả về $\lvert x \rvert = 1$, với mọi điểm xuất phát và mọi $k$.
2. Bất đẳng thức $1000^{-1/(4k + 2)} \ge 0.99$ có nghĩa là $4k + 2 \ge \log 1000 / \log(1/0.99) = 687.3$, tức là $k \ge 172$.
3. Danh sách chứa $1$, hoặc $-1$, hoặc cả hai điểm, và khoảng cách giữa hai điểm này là $2 \ge 1$. Chỉ danh sách gồm cả hai điểm là một lưới. Các danh sách kia xuất hiện nếu cả $R$ lần thử đầu tiên sau điểm thứ nhất đều lặp lại điểm này.
:::

## Bài tập

::: solution exr:rmn-interval
Sáu điểm $0, 0.2, \ldots, 1$ đôi một cách nhau ít nhất là $0.2$, còn bảy điểm như vậy cần một đoạn có độ dài $1.2$. Vậy $P(T, 2\varepsilon) = 6$. Tương tự, $P(T, \varepsilon) = 11$. Theo @eq:rmn-packing, $N(T, \varepsilon) \ge 6$, nhưng chính sáu điểm trên không phải là một lưới, vì điểm $0.1$ cách $0$ và cách $0.2$ một khoảng $0.1$. Tuy vậy, sáu điểm từ $0.05$ đến $0.95$ với bước $0.18$ là một lưới. Vậy $N(T, \varepsilon) = 6$. Năm hình cầu đóng, quanh $0.1, 0.3, \ldots, 0.9$, phủ $T$. Bốn hình cầu đóng có tổng độ dài $0.8$ nên không phủ được $T$.
:::

::: solution exr:rmn-row
Ma trận có hạng $1$ (hoặc $0$), nên $s_1(A) = \lvert X \rvert$, và $s_n(A) = 0$ với $n \ge 2$. Cận dưới của định lý không vượt quá $1 - 12K^2 \sqrt n < 0$ và không cho thông tin gì. Cận trên là $\lvert X \rvert \le 1 + CK^2 (\sqrt n + t)$. Nếu các tọa độ độc lập thì @thm:rvd-norm cho nhiều hơn: $\lvert X \rvert$ sai khác $\sqrt n$ một lượng có cỡ $K^2$. Đối với một vectơ đẳng hướng $X$ tổng quát, một cận dưới như vậy không đúng. Vectơ $X$ có thể bằng $0$ với một xác suất dương.
:::

::: solution exr:rmn-diagonal
1. $\lVert D \rVert = \max_i \lvert D_{ii} \rvert = 1$ trong mọi trường hợp. Cận trong @eq:rmn-upper có cỡ $\sqrt n$. Định lý không dùng việc phần lớn các phần tử bằng $0$.
2. $\lVert D \rVert = \max_i \lvert g_i \rvert$ ít nhất là $\max_i g_i$, và $\mathbb{E} \max_i g_i / \sqrt{2 \log n} \to 1$. Theo @prop:sgv-maximum, $\mathbb{E} \max_i \lvert g_i \rvert \le \sqrt{2 \log(2n)}$. Vậy $\mathbb{E} \lVert D \rVert / \sqrt{2 \log n} \to 1$.
:::

::: solution exr:rmn-equality
1. Lấy $T = \{0, 1\}$ và $\varepsilon = \frac12$. Hai điểm cách nhau ít nhất là $2 \varepsilon = 1$, và hình cầu mở bán kính $\frac12$ quanh một điểm không chứa điểm kia.
2. Lấy ba điểm có mọi khoảng cách bằng $1$, và $\varepsilon = 1$. Không có hai điểm nào cách nhau ít nhất là $2$, và một hình cầu mở bán kính $1$ chỉ chứa tâm của nó.
:::

::: solution exr:rmn-packing
*Bất đẳng thức thứ nhất.* Nếu $N(T, d, \varepsilon) = \infty$ thì không có gì phải chứng minh. Nếu không, cho $y_1, \ldots, y_N \in T$ là một lưới có $N = N(T, d, \varepsilon)$ điểm, và cho $x_1, \ldots, x_k \in T$ là các điểm đôi một cách nhau ít nhất là $2 \varepsilon$. Với mỗi $x_i$, chọn một $y_j$ thỏa mãn $d(x_i, y_j) < \varepsilon$. Hai điểm khác nhau $x_i$ và $x_l$ không thể ứng với cùng một $y_j$, vì khi đó $d(x_i, x_l) < 2 \varepsilon$. Vậy $k \le N$.

*Bất đẳng thức thứ hai.* Nếu $P(T, d, \varepsilon) = \infty$ thì không có gì phải chứng minh. Nếu không, cận trên đúng này đạt được, vì các số phần tử là số nguyên. Lấy một tập đạt cận trên đúng, gồm các điểm $x_1, \ldots, x_P \in T$ đôi một cách nhau ít nhất là $\varepsilon$. Nếu một điểm $x \in T$ cách tất cả các điểm này ít nhất là $\varepsilon$ thì ta có thể thêm $x$ vào. Vậy không có điểm $x$ như thế, các điểm $x_i$ tạo thành một lưới, và $N(T, d, \varepsilon) \le P$.
:::

::: solution exr:rmn-net-norm
Bất đẳng thức thứ nhất của mỗi phần là bất đẳng thức Cauchy-Schwarz, $\lvert \langle Ax, y \rangle \rvert \le \lVert A \rVert \lvert x \rvert \lvert y \rvert$.

1. Gọi $M$ là cận trên đúng lấy trên các lưới. Có các vectơ đơn vị $x$ và $y$ thỏa mãn $\langle Ax, y \rangle = \lVert A \rVert$, là cặp vectơ kỳ dị thứ nhất. Chọn $x_0 \in \mathcal N$ và $y_0 \in \mathcal M$ với $\lvert x - x_0 \rvert \le \varepsilon$ và $\lvert y - y_0 \rvert \le \varepsilon$. Khi đó
$$ \langle Ax, y \rangle = \langle Ax_0, y_0 \rangle + \langle A(x - x_0), y \rangle + \langle Ax_0, y - y_0 \rangle \le M + 2 \varepsilon \lVert A \rVert , $$
vì $\lvert y \rvert = \lvert x_0 \rvert = 1$. Vậy $(1 - 2 \varepsilon) \lVert A \rVert \le M$, và $1 - 2 \varepsilon > 0$.
2. Một vectơ riêng đơn vị $x$ ứng với một giá trị riêng có giá trị tuyệt đối lớn nhất thỏa mãn $\lvert \langle Sx, x \rangle \rvert = \lVert S \rVert$. Chọn $x_0 \in \mathcal N$ với $\lvert x - x_0 \rvert \le \varepsilon$. Cùng ba số hạng ấy, với $y = x$ và $y_0 = x_0$, cho $\lVert S \rVert \le M + 2 \varepsilon \lVert S \rVert$.
:::

::: solution exr:rmn-cube
1. Lấy một tập có nhiều điểm nhất trong số các tập gồm những điểm đôi một cách nhau ít nhất là $r + 1$. Mỗi điểm của hình lập phương cách một trong các điểm của tập một khoảng không quá $r$, vì nếu không thì ta có thể thêm điểm đó vào. Vậy các hình cầu bán kính $r$ phủ hình lập phương, và $2^n \le P(T, d_H, r + 1) \, V(n, r)$. Nếu các khoảng cách ít nhất là $2s + 1$ thì theo bất đẳng thức tam giác, các hình cầu bán kính $s$ quanh các điểm rời nhau. Vậy $P(T, d_H, 2s + 1) \, V(n, s) \le 2^n$.
2. Đặt $r = \lfloor n/4 \rfloor$. Số $2^{-n} V(n, r)$ là xác suất để một tổng của $n$ bit cân đối độc lập không vượt quá $\frac n4 = \frac n2 - \frac n4$. Theo @thm:hoeffding, xác suất này không vượt quá $e^{-2 (n/4)^2/n} = e^{-n/8}$. Vậy phần 1 cho ít nhất $e^{n/8}$ điểm đôi một cách nhau ít nhất là $r + 1 > \frac n4$.
:::

::: solution exr:rmn-symmetric
Ta có thể giả sử $K > 0$. Với một vectơ đơn vị $x$, $\langle Sx, x \rangle = \sum_i S_{ii} x_i^2 + \sum_{i<j} S_{ij} \cdot 2 x_i x_j$ là một tổng của các số hạng độc lập. Tổng các bình phương của các trọng số là $\sum_i x_i^4 + 4 \sum_{i<j} x_i^2 x_j^2 \le 2 \lvert x \rvert^4 = 2$. Vậy @eq:sgv-hoeffding-weights cho $\mathbb{P}( \lvert \langle Sx, x \rangle \rvert \ge u) \le 2 e^{-u^2/(8K^2)}$. Cho $\mathcal N$ là một $\frac14$-lưới của $S^{n-1}$ gồm không quá $9^n$ điểm, và đặt $u = K \sqrt{8 (n \log 9 + t^2)}$. Theo cận hợp và @eq:rmn-net-symmetric, $\lVert S \rVert \le 2u$ với xác suất ít nhất là $1 - 2e^{-t^2}$. Ngoài ra $2u \le 2 \sqrt{8 \log 9} \, K (\sqrt n + t) \le 9K (\sqrt n + t)$.
:::

::: solution exr:rmn-decoupling
Các tích $X_i X_j$ và $X_i X_j'$ với $i \ne j$ khả tích. Mỗi hàm lồi trên $\mathbb{R}$ bị chặn dưới bởi một hàm afin, nên mọi kỳ vọng của $F$ dưới đây đều tồn tại, có thể với giá trị $\infty$, và ta có thể đổi thứ tự của hai kỳ vọng.

1. Với $i \ne j$ ta có $\mathbb{E} \, \delta_i (1 - \delta_j) = \frac14$, và $b_{ii} = 0$. Vậy $\langle X, BX \rangle = \mathbb{E}_\delta Y_\delta$ với $Y_\delta = 4 \sum_{i,j} \delta_i (1 - \delta_j) b_{ij} X_i X_j$. Áp dụng bất đẳng thức Jensen cho kỳ vọng theo $\delta$, ta được $F(\langle X, BX \rangle) \le \mathbb{E}_\delta F(Y_\delta)$.
2. Lấy kỳ vọng theo $X$: $\mathbb{E} F(\langle X, BX \rangle) \le \mathbb{E}_\delta \, \mathbb{E}_X F(Y_\delta)$. Trung bình trên $2^n$ giá trị của $\delta$ không vượt quá giá trị lớn nhất. Vậy có một tập $I = \{ i : \delta_i = 1 \}$ thỏa mãn $\mathbb{E} F(\langle X, BX \rangle) \le \mathbb{E} F(Y_\delta)$. Ở đây $Y_\delta = 4 \sum_{i \in I, j \notin I} b_{ij} X_i X_j$ phụ thuộc vào $(X_i)_{i \in I}$ và $(X_j)_{j \notin I}$, và hai họ này độc lập với nhau. Nếu ta thay họ thứ hai bằng $(X_j')_{j \notin I}$ thì phân phối của tổng không đổi. Gọi tổng mới là $Z$.
3. Cho $\mathcal G$ là $\sigma$-đại số sinh bởi các $X_i$ với $i \in I$ và các $X_j'$ với $j \notin I$. Các số hạng còn lại của $4 \langle X, BX' \rangle$ là các bội của $X_i X_j'$ với $i \notin I$ hoặc $j \in I$. Trong trường hợp thứ nhất, $X_i$ độc lập với $\mathcal G$ và $X_j'$, và có kỳ vọng $0$. Trong trường hợp thứ hai, $X_j'$ độc lập với $\mathcal G$ và $X_i$, và có kỳ vọng $0$. Vậy mỗi số hạng này có kỳ vọng có điều kiện bằng $0$, và $\mathbb{E}[ 4 \langle X, BX' \rangle \mid \mathcal G ] = Z$. Theo @thm:cexp-conditional-jensen, $\mathbb{E} F(Z) \le \mathbb{E} F(4 \langle X, BX' \rangle)$. Nếu vế phải bằng $\infty$ thì không có gì phải chứng minh.
:::

::: solution exr:rmn-mean-norm
Đặt $a = 6K (\sqrt m + \sqrt n)$ và đổi biến $u = a + 6Kt$ trong tích phân. Theo @thm:rmn-upper với $C = 6$
$$ \mathbb{E} \lVert A \rVert \le a + 6K \int_0^\infty 2 e^{-t^2} \, dt = a + 6K \sqrt\pi \le 12K (\sqrt m + \sqrt n) , $$
vì $\sqrt\pi < 2 \le \sqrt m + \sqrt n$.
:::

::: solution exr:rmn-lower
1. Theo bất đẳng thức Cauchy-Schwarz, $\lVert G \rVert \ge \lvert G e_1 \rvert \ge \frac{1}{\sqrt m} \sum_{i=1}^m \lvert g_{i1} \rvert$. Vì $\mathbb{E} \lvert g_{i1} \rvert = \sqrt{2/\pi}$, ta có $\mathbb{E} \lVert G \rVert \ge \sqrt{2/\pi} \, \sqrt m$. Ma trận chuyển vị cho $\sqrt{2/\pi} \, \sqrt n$. Trung bình cộng của hai cận là $\frac{1}{\sqrt{2\pi}} (\sqrt m + \sqrt n)$.
2. Tọa độ thứ nhất của $Gx$ là $\lvert G_1 \rvert$. Các hàng $G_2, \ldots, G_m$ độc lập với $x$, nên ứng với mỗi giá trị của $G_1$, các tọa độ còn lại $\langle G_i, x \rangle$ độc lập và có phân phối $N(0, 1)$. Vậy $\lvert Gx \rvert^2$ có cùng phân phối với một tổng gồm $n + (m - 1)$ bình phương của các biến Gauss chuẩn tắc độc lập. Kỳ vọng của nó là $m + n - 1$, và $\lVert G \rVert \ge \lvert Gx \rvert$.
:::

::: solution exr:rmn-distance
Gọi $P$ là phép chiếu trực giao lên phần bù trực giao của $H$. Phần bù này có số chiều $k$. Khi đó $\operatorname{dist}(X, H)^2 = \lvert PX \rvert^2 = \langle X, PX \rangle$, và kỳ vọng của đại lượng này là $\sum_i P_{ii} = \operatorname{tr} P = k$. Ta cũng có $\lVert P \rVert_F^2 = \operatorname{tr} P^{\mathsf T} P = k$ và $\lVert P \rVert = 1$. Theo @prop:sgv-norm, $1 = \mathbb{E} X_i^2 \le K^2$, nên $K \ge 1$.

Đặt $z = \operatorname{dist}(X, H)/\sqrt k$ và $\delta = t/\sqrt k$. Nếu $\lvert z - 1 \rvert \ge \delta$ thì $\lvert z^2 - 1 \rvert = \lvert z - 1 \rvert (z + 1) \ge \max(\delta, \delta^2)$, vì $z + 1 \ge \max(1, \lvert z - 1 \rvert)$. Vậy $\lvert \langle X, PX \rangle - k \rvert \ge u$ với $u = \max(t \sqrt k, t^2)$. Trong @eq:rmn-hanson-wright, ta có
$$ \frac{u^2}{K^4 k} \ge \frac{t^2}{K^4} \qquad \text{và} \qquad \frac{u}{K^2} \ge \frac{t^2}{K^2} \ge \frac{t^2}{K^4} . $$
Đây là @eq:rmn-distance với cùng hằng số $c$.
:::

::: solution exr:rmn-low-rank
Cho $X = \sum_{k \le r} s_k u_k v_k^{\mathsf T}$ là một phân tích giá trị kỳ dị, trong đó một số $s_k$ có thể bằng $0$. Gọi $Y$ là ma trận có các cột $s_k u_k$, và $Z$ là ma trận có các cột trực chuẩn $v_k$. Khi đó $X = Y Z^{\mathsf T}$ và $\lVert Y \rVert_F = \lVert X \rVert_F \le 1$.

Các ma trận $Y$ tạo thành hình cầu đơn vị của $\mathbb{R}^{mr}$ với chuẩn $\lVert \cdot \rVert_F$. Các ma trận $Z$ nằm trong hình cầu đơn vị của $\mathbb{R}^{nr}$ với chuẩn toán tử. Trong chứng minh của @eq:rmn-volume, một hình cầu bán kính $\rho$ trong $\mathbb{R}^d$ có thể tích $\rho^d v$ đối với mọi chuẩn. Vậy với bán kính $\varepsilon/2$, có các lưới nằm trong hai tập này, lần lượt gồm không quá $(1 + \frac4\varepsilon)^{mr} \le (\frac5\varepsilon)^{mr}$ và $(\frac5\varepsilon)^{nr}$ điểm. Với $X = Y Z^{\mathsf T}$, chọn $Y'$ và $Z'$ trong các lưới. Khi đó
$$ \lVert Y Z^{\mathsf T} - Y' Z'^{\mathsf T} \rVert_F \le \lVert Y - Y' \rVert_F \lVert Z \rVert + \lVert Y' \rVert_F \lVert Z - Z' \rVert < \frac\varepsilon2 + \frac\varepsilon2 . $$
Các ma trận $Y' Z'^{\mathsf T}$ thuộc $R_r$, và có nhiều nhất $(5/\varepsilon)^{(m+n)r}$ ma trận như vậy.
:::

::: solution exr:rmn-density
1. Theo @lem:rmn-inverse, $1/R$ có cùng phân phối với $\lvert g_1 \rvert$, với mật độ $\sqrt{2/\pi} \, e^{-s^2/2}$ khi $s > 0$. Vậy $\mathbb{P}(R \le r) = \mathbb{P}(\lvert g_1 \rvert \ge 1/r)$, và $R$ có mật độ $\sqrt{2/\pi} \, r^{-2} e^{-1/(2r^2)}$ khi $r > 0$. Mật độ này chỉ giảm như $r^{-2}$.
2. Với một ma trận trực giao $U$, ta có $(GU)^{-1} e_1 = U^{\mathsf T} G^{-1} e_1$. Vậy phân phối của $z = G^{-1} e_1$ không đổi qua các ánh xạ trực giao. Cho $V$ là một ma trận trực giao ngẫu nhiên có phân phối Haar (@thm:rmk-haar), độc lập với $G$. Khi đó $z$ có cùng phân phối với $Vz$. Với $z$ cho trước, phân phối của $Vz/\lvert Vz \rvert$ không đổi qua các phép quay, nên đó là phân phối đều trên mặt cầu, và $\lvert Vz \rvert = \lvert z \rvert$. Vậy hướng có phân phối đều và độc lập với độ dài.
3. Nếu $s_n(G) \le \varepsilon/\sqrt n$ thì $\lVert G^{-1} \rVert_F \ge \lVert G^{-1} \rVert \ge \sqrt n/\varepsilon$, và một trong $n$ vectơ $G^{-1} e_i$ có độ dài ít nhất là $1/\varepsilon$. Cận hợp và @eq:rmn-inverse cho $\mathbb{P}(s_n(G) \le \varepsilon/\sqrt n) \le \sqrt{2/\pi} \, n \, \varepsilon$. Hướng ngẫu nhiên thay nhân tử $n$ bằng $4$.
:::

::: solution exr:rmn-three-groups
1. $\bar A = q \, e e^{\mathsf T} + (p - q) \sum_a \mathbf{1}_a \mathbf{1}_a^{\mathsf T}$, trong đó $\mathbf{1}_a$ là vectơ có các số $1$ ứng với nhóm $a$. Trên không gian con sinh bởi ba vectơ $\mathbf{1}_a$, phần thứ hai bằng $h$ nhân với ánh xạ đồng nhất. Vậy ta có các giá trị riêng sau. Giá trị $nq + h$ ứng với $e$. Giá trị $h$ có bội $2$, ứng với các vectơ của không gian con này có tổng các tọa độ bằng $0$. Giá trị $0$ ứng với phần còn lại. Giá trị riêng $h$ là kép, nên khe $\gamma$ của định lý bằng $0$.
2. Gọi $\Lambda$ là ma trận đường chéo gồm ba giá trị riêng lớn nhất của $A$. Khi đó $AY = Y \Lambda$. Theo @cor:man-weyl, các giá trị riêng này ít nhất là $h - \lVert E \rVert \ge h/2$. Vì $(I - \Pi) \bar A = 0$, ta có
$$ (I - \Pi) Y \Lambda = (I - \Pi) A Y = (I - \Pi) E Y . $$
Vậy $\lVert Y - \Pi Y \rVert \le \lVert E \rVert \, \lVert \Lambda^{-1} \rVert \le 2 \lVert E \rVert / h$.
3. Ảnh của $\bar A$ là không gian con sinh bởi các vectơ $\mathbf{1}_a$, nên các cột của $\Pi Y$ không đổi trên mỗi nhóm. Viết $\Pi Y = UM$, trong đó $U$ có các cột trực chuẩn $\sqrt{3/n} \, \mathbf{1}_a$ và $M = U^{\mathsf T} Y$ là một ma trận $3 \times 3$. Hàng của $\sqrt n \, \Pi Y$ ứng với nhóm $a$ bằng $\sqrt3$ lần hàng $a$ của $M$. Ta cũng có $M^{\mathsf T} M = Y^{\mathsf T} \Pi Y = I - (Y - \Pi Y)^{\mathsf T} (Y - \Pi Y)$. Nếu $\lVert E \rVert \le h/4$ thì giá trị riêng nhỏ nhất của ma trận này ít nhất là $1 - \frac14$. Vậy hai hàng khác nhau cách nhau ít nhất là $\sqrt3 \cdot \sqrt{3/4} \cdot \sqrt2 = \frac{3}{\sqrt2} > 2$.

    Ma trận $\sqrt n (Y - \Pi Y)$ có hạng không quá $3$, nên bình phương của chuẩn Frobenius của ma trận này không vượt quá $3n (2 \lVert E \rVert/h)^2$. Mỗi hàng có độ dài lớn hơn $\frac12$ đóng góp hơn $\frac14$ vào bình phương đó. Vậy có ít hơn $48 n \lVert E \rVert^2/h^2$ hàng như vậy. Chứng minh của @eq:rmn-noise cũng cho $\lVert E \rVert \le 6 \sqrt n$ trong trường hợp ba nhóm, với xác suất ít nhất là $1 - 2e^{-n}$. Với $h = n(p - q)/3$, số hàng này khi đó nhỏ hơn $15552/(p - q)^2$, một cận không phụ thuộc vào $n$. Mọi hàng khác cách hàng của nhóm tương ứng không quá $\frac12$, nên ở các hàng này, hai người cùng nhóm ở gần nhau hơn hai người khác nhóm.
:::

::: solution exr:rmn-komlos
Gọi $X_1, \ldots, X_n$ là các hàng, gọi $V_k$ là không gian con sinh bởi $X_1, \ldots, X_k$, và đặt $N = n - L$. Ma trận suy biến khi và chỉ khi $X_{k+1} \in V_k$ với một $k \in \{0, \ldots, n - 1\}$ nào đó.

1. Trong một không gian con $d$ chiều, có $d$ tọa độ xác định mỗi vectơ. Vậy không gian con này chứa nhiều nhất $2^d$ vectơ gồm các dấu. Vì $X_{k+1}$ độc lập với $V_k$ và $\dim V_k \le k$, ta có $\mathbb{P}(X_{k+1} \in V_k) \le 2^{k-n}$. Tổng lấy theo $k < N$ nhỏ hơn $2^{-L}$.
2. Chọn $k$ tọa độ có $a_i \ne 0$, chẳng hạn $k$ tọa độ đầu tiên, và cố định các dấu còn lại. Khi đó $\sum_{i \le k} a_i \varepsilon_i$ phải bằng một số cố định $b$. Ta có thể đổi dấu $a_i$ và $\varepsilon_i$ cùng một lúc, nên giả sử $a_i > 0$ với $i \le k$. Gọi $\mathcal S$ là họ các tập $\{ i \le k : \varepsilon_i = 1 \}$ ứng với các nghiệm. Không tập nào trong $\mathcal S$ chứa một tập khác trong $\mathcal S$, vì tập lớn hơn cho tổng lớn hơn. Hãy thêm từng phần tử của $\{1, \ldots, k\}$ theo một thứ tự ngẫu nhiên có phân phối đều. Một tập cố định có $j$ phần tử xuất hiện trong quá trình này với xác suất $1/\binom kj \ge 1/\binom{k}{\lfloor k/2 \rfloor}$. Nhiều nhất một tập của $\mathcal S$ xuất hiện. Vậy $\mathcal S$ có nhiều nhất $\binom{k}{\lfloor k/2 \rfloor}$ tập. Mỗi tập có xác suất $2^{-k}$, nên cận đúng với mọi giá trị của các dấu còn lại.

    Cận này là $\frac12$ với $k = 1, 2$ và không tăng theo $k$. Cận này cũng không vượt quá $1/\sqrt k$. Với $k = 2m$, bình phương của $\binom{2m}{m} 4^{-m}$ là $\prod_{j \le m} \big( \frac{2j-1}{2j} \big)^2 \le \prod_{j \le m} \frac{2j-1}{2j} \cdot \frac{2j}{2j+1} = \frac{1}{2m+1}$, còn với $k = 2m - 1$ thì cận có cùng giá trị như với $2m$.
3. Giả sử có một vectơ như vậy. Lấy một vectơ $a$ có số tọa độ khác $0$ nhỏ nhất, là $k \ge 1$, và gọi $S$ là tập các tọa độ đó. Khi chỉ giữ các tọa độ thuộc $S$, $N$ hàng đầu tiên tạo thành một ma trận $N \times k$. Hạt nhân của ma trận này có số chiều $1$. Nếu không, một tổ hợp của hai vectơ độc lập tuyến tính của hạt nhân sẽ có ít tọa độ khác $0$ hơn. Vậy có $k - 1$ hàng xác định $a$ sai khác một hệ số, còn $N - k + 1$ hàng kia độc lập với các hàng này và trực giao với $a$. Theo phần 2, với $S$ cố định và $k - 1$ hàng cố định, điều này có xác suất không vượt quá $2^{-(N - k + 1)}$. Theo cận hợp, xác suất để có một vectơ như vậy không vượt quá
$$ \sum_{1 \le k < n/20} \binom nk \binom{N}{k-1} 2^{-(N - k + 1)} \le \frac{n}{20} \, (20e)^{n/10} \, 2^{-0.95n + L} \le \frac{n}{20} \, 2^{L - 0.37n} \to 0 . $$
Ở đây ta đã dùng $\binom nk \le (en/k)^k$, một cận tăng theo $k \le n$, và $(20e)^{1/10} < 2^{0.58}$.

*Kết thúc.* Cho $k \ge N$, và giả sử biến cố của phần 3 xảy ra và $V_k \ne \mathbb{R}^n$. Như trong chứng minh của @lem:rmn-inverse, có một vectơ đơn vị $a$ trực giao với $V_k$ và là một hàm đo được của $X_1, \ldots, X_k$. Vectơ $a$ có ít nhất $n/20$ tọa độ khác $0$, nên theo phần 2, xác suất có điều kiện của $X_{k+1} \in V_k$ không vượt quá $\sqrt{20/n}$. Cộng lại, ta được
$$ \mathbb{P}(A \text{ suy biến}) \le 2^{-L} + \frac{n}{20} \, 2^{L - 0.37n} + L \sqrt{\frac{20}{n}} \to 0 \qquad \text{với } L = \lceil \log n \rceil . $$
:::

::: solution exr:rmn-errors
1. Phần kiểm thử của gói chương trình tạo các bảng với các hạt giống $0, \ldots, 19$.

| $p - q$ | $0.20$ | $0.16$ | $0.12$ | $0.08$ | $0.04$ |
| --- | --- | --- | --- | --- | --- |
| trung bình của số lỗi | $0$ | $0$ | $0.65$ | $14.5$ | $147.05$ |
| $n(p - q)/2$ | $40$ | $32$ | $24$ | $16$ | $8$ |

2. Khi không có thông tin, số lỗi gần với $\frac n2 = 200$, nhỏ hơn một chút, vì ta lấy cách đặt tên tốt hơn trong hai cách đặt tên cho hai nhóm. Số lỗi tăng nhanh khi $n(p-q)/2$ đến gần chuẩn $16$ của nhiễu. Với $p - q = 0.08$, hai số này bằng nhau, và tại $0.04$ hơn một phần ba số người bị xếp vào sai nhóm.
:::

::: solution exr:rmn-lean-net
Ta tách dạng tại $x$ thành dạng tại điểm $y$ của lưới và hai số hạng chứa $x - y$. Giá trị tuyệt đối của mỗi số hạng này không vượt quá $\lVert S \rVert \varepsilon$.

```lean
open scoped InnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (S : E →L[ℝ] E) (N : Set E) (ε M : ℝ) (hε : ε < 1 / 2)
    (hS : ∃ x, ‖x‖ = 1 ∧ |⟪S x, x⟫_ℝ| = ‖S‖)
    (hN : ∀ x, ‖x‖ = 1 → ∃ y ∈ N, ‖y‖ = 1 ∧ ‖x - y‖ ≤ ε)
    (hM : ∀ y ∈ N, |⟪S y, y⟫_ℝ| ≤ M) :
    ‖S‖ ≤ M / (1 - 2 * ε) := by
  obtain ⟨x, hx, hSx⟩ := hS
  obtain ⟨y, hyN, hy, hxy⟩ := hN x hx
  have split : ⟪S x, x⟫_ℝ = ⟪S y, y⟫_ℝ + (⟪S (x - y), x⟫_ℝ + ⟪S y, x - y⟫_ℝ) := by
    rw [map_sub, inner_sub_left, inner_sub_right]
    ring
  have small : ‖S‖ * ‖x - y‖ ≤ ‖S‖ * ε := mul_le_mul_of_nonneg_left hxy (norm_nonneg S)
  have first : |⟪S (x - y), x⟫_ℝ| ≤ ‖S‖ * ε := by
    have h1 := abs_real_inner_le_norm (S (x - y)) x
    rw [hx, mul_one] at h1
    exact h1.trans ((S.le_opNorm (x - y)).trans small)
  have second : |⟪S y, x - y⟫_ℝ| ≤ ‖S‖ * ε := by
    have h1 := abs_real_inner_le_norm (S y) (x - y)
    have h2 := S.le_opNorm y
    rw [hy, mul_one] at h2
    exact h1.trans ((mul_le_mul_of_nonneg_right h2 (norm_nonneg _)).trans small)
  have total : ‖S‖ ≤ M + (‖S‖ * ε + ‖S‖ * ε) := by
    have h1 := abs_add_le ⟪S y, y⟫_ℝ (⟪S (x - y), x⟫_ℝ + ⟪S y, x - y⟫_ℝ)
    have h2 := abs_add_le ⟪S (x - y), x⟫_ℝ ⟪S y, x - y⟫_ℝ
    rw [← split, hSx] at h1
    linarith [hM y hyN]
  rw [le_div_iff₀ (by linarith)]
  linarith
```
:::
