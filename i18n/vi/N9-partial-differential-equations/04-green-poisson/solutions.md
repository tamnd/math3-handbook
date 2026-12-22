---
title: "Lời giải"
source: content/N9-partial-differential-equations/04-green-poisson/solutions.md
source_hash: "496ef2ad"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pgn-opening
1. Ta có $n(n - 2)\omega_n = 4 \cdot 2 \cdot \frac{\pi^2}{2} = 4\pi^2$, nên $\Phi(x) = \frac{1}{4\pi^2 |x|^2}$.
2. Diện tích của mặt cầu nhỏ có cỡ $\varepsilon^{n-1}$. Ở bước 2, hàm dưới dấu tích phân có cỡ của $\Phi$, tức là $\varepsilon^{2-n}$ (hoặc $|\log\varepsilon|$), và tích dần tới $0$. Ở bước 4, nó có cỡ của $\nabla\Phi$, tức là $\varepsilon^{1-n}$, và tích không dần tới $0$.
3. Mỗi điện tích đóng góp đúng độ lớn của nó, dù nó nằm ở đâu trong hình cầu. Thông lượng bằng $2 - 1 = 1$.
:::

::: answer chk:pgn-representation
1. Với $v = 1$ ta được $\int_U \Delta u \, dx = \int_{\partial U} \partial_\nu u \, dS$. Vậy $-\int_U f \, dx = \int_{\partial U} h \, dS$: nhiệt sinh ra trong $U$ thoát ra qua biên.
2. Trên mặt cầu, $\Phi(y - x)$ là một hằng số $c$, và $\int \partial_\nu u \, dS = \int_{B(x, r)} \Delta u \, dy = 0$. Ngoài ra $-\partial_\nu\Phi = \frac{1}{n\omega_n r^{n-1}}$. Vậy @eq:pgn-representation nói rằng $u(x)$ là trung bình của $u$ trên mặt cầu.
3. Ta có $G_2 \ge G_1$. Xem như một hàm của $y$, hiệu $G_2 - G_1$ là hiệu của hai hàm $h_x$. Vậy nó điều hòa trên $U_1$ và liên tục trên $\bar U_1$. Trên $\partial U_1$ nó bằng $G_2 \ge 0$. Nguyên lý cực đại cho $G_2 - G_1 \ge 0$ trên $U_1$.
:::

::: answer chk:pgn-half-space
1. Mật độ là $-P(x, y) = -\frac{2a}{4\pi|x - y|^3}$. Độ lớn của nó lớn nhất tại điểm của mặt phẳng nằm ngay dưới điện tích, nơi $|x - y| = a$. Ở đó nó bằng $-\frac{1}{2\pi a^2}$.
2. Ta có $\frac1\pi \int_{-x_2}^{x_2} \frac{x_2}{y^2 + x_2^2} \, dy = \frac2\pi \arctan 1 = \frac12$.
3. Cho $\varepsilon > 0$ và chọn $A$ với $|g(y)| \le \varepsilon$ khi $|y| \ge A$. Phần tích phân trên $|y| \ge A$ không vượt quá $\varepsilon$, vì khối lượng bằng $1$. Với $x = (0, x_n)$ ta có $P(x, y) \le \frac{2}{n\omega_n x_n^{n-1}}$. Vậy phần tích phân trên $|y| < A$ dần tới $0$ khi $x_n \to \infty$.
:::

::: answer chk:pgn-ball
1. Ta có $\tilde x = (0, 0, 2)$, và tỉ số phải bằng $|x| = \frac12$. Với cực bắc, các khoảng cách là $\frac12$ và $1$. Với $(1, 0, 0)$, chúng là $\frac{\sqrt5}{2}$ và $\sqrt5$.
2. Ở bước 4. Nó làm cho nhân dần tới $0$ tại mọi điểm $y$ không ở gần $x_0$. Ở bước 1 nó cũng cần thiết, vì riêng $|x - y|^{-n}$ thì không điều hòa.
3. Nghiệm là $x_1$. Hàm $x_1$ điều hòa với các giá trị biên $y_1$, và nghiệm là duy nhất.
:::

::: answer chk:pgn-consequences
1. Giữa $\frac29$ và $6$, theo @eq:pgn-harnack với $R = 2$ và $\rho = 1$.
2. Theo @prop:pgn-reflection, $v$ thác triển được thành một hàm điều hòa $V$ trên $\mathbb{R}^n$ với $|V(x)| \le 1 + |x|$. Theo phần 2 của @cor:plp-liouville, hàm này là afin. Nó bằng $0$ trên mặt phẳng $x_n = 0$, nên $v = c \, x_n$ với một hằng số $c$, $|c| \le 1$.
3. Biến đổi Kelvin của $x_3$ là $\frac{x_3}{|x|^3}$. Hàm này có đúng các giá trị cần có khi $|x| = 1$, và nó dần tới $0$.
:::

::: answer chk:pgn-perron
1. Ở bước 1, giá trị lớn nhất làm cho dãy $v_k$ tăng. Ở bước 2, nó cho một phần tử của $S_g$ nằm trên cả $V_k$ lẫn $w$.
2. Các hàm điều hòa là các hàm afin, và các hàm điều hòa dưới là các hàm lồi. Hàm lồi lớn nhất với $v(0) \le g(0)$ và $v(1) \le g(1)$ là dây cung $u_g(x) = (1 - x) g(0) + x \, g(1)$.
3. Hình cầu $B(0, 1)$ không gặp vỏ cầu, và $x_0$ nằm trên biên của nó. Vậy $a = 0$ và $R = 1$ là một cách chọn.
:::

::: answer chk:pgn-irregular
1. Nghiệm vẫn là $0$. Theo nguyên lý cực đại, $u_g \le 0$. Với $\varepsilon > 0$, hàm $\max\big( {-1}, -\varepsilon ( \frac{1}{|x|} - 1 ) \big)$, với giá trị $-1$ tại $0$, thuộc $S_g$. Khi $\varepsilon \to 0$, hàm này dần tới $0$ tại mỗi $x \in U$.
2. Có, đó là hằng số $0$. Ví dụ cho thấy mỗi $v \in S_g$ không vượt quá $0$ trên $U$, và theo tính liên tục thì cũng vậy tại điểm $0$.
3. Các điểm $t e_1$ với $0 \le t < 1$ không chính quy. Gần một điểm như vậy, phần bù của $U$ là một phần của đoạn thẳng, nên mọi số hạng từ một chỗ nào đó trở đi của chuỗi đều bằng $0$. Đầu mút $e_1$ nằm trên mặt cầu đơn vị. Ở đó $U$ có một hình cầu ngoài, và điểm này chính quy.
:::

::: answer chk:pgn-computing
1. Kết quả đúng là $1$. Vậy công thức quá thô đối với $x$ này, và điểm này hẳn phải ở gần mặt cầu. Mọi kết quả với $x$ và $m$ này đều vô dụng.
2. Tại một điện tích, $\Phi(x - s_j)$ bằng vô cực, nên $v$ sẽ không điều hòa trên $U$ và liên tục trên $\bar U$. Khi đó nguyên lý cực đại không áp dụng được cho $v - u$.
3. Nếu giá trị lớn nhất được lấy trên toàn bộ $\partial U$ thì sai số tại tâm không vượt quá $2 \cdot 10^{-6}$. Một giá trị lớn nhất trên nhiều điểm chỉ làm cho điều này trở nên hợp lý.
:::

::: answer chk:pgn-p4-link
1. Xác suất là hàm điều hòa bằng $1$ khi $|x| = 1$ và bằng $0$ khi $|x| = 2$. Đó là $\frac{2}{|x|} - 1$.
2. Nó bằng $\int G(x, y) \, dy$, nên $-\Delta u = 1$ trên hình cầu và $u = 0$ trên mặt cầu. Do đó $u = \frac16 (1 - |x|^2)$ và $u(0) = \frac16$.
:::

## Lời giải

::: solution exr:pgn-harmonic
Gọi $\delta_{ij}$ là $1$ khi $i = j$ và $0$ trong các trường hợp khác. Từ $\partial_i \Phi = -\frac{1}{n\omega_n} x_i |x|^{-n}$ và $\partial_j |x|^{-n} = -n x_j |x|^{-n-2}$ ta được
$$ \partial_j \partial_i \Phi(x) = -\frac{1}{n\omega_n} \Big( \frac{\delta_{ij}}{|x|^n} - \frac{n x_i x_j}{|x|^{n+2}} \Big) . $$
Đặt $j = i$ rồi cộng lại. Tổng các $\delta_{ii}$ bằng $n$, và tổng các $x_i^2$ bằng $|x|^2$. Vậy $\Delta\Phi = -\frac{1}{n\omega_n} \big( n|x|^{-n} - n|x|^{-n} \big) = 0$.
:::

::: solution exr:pgn-cube-flux
Trên mặt cầu, $\nabla\Phi \cdot \frac{x}{r} = -\frac{1}{n\omega_n r^{n-1}}$, và diện tích bằng $n\omega_n r^{n-1}$. Tích của chúng bằng $-1$.

Bỏ hình cầu $\bar B(0, \frac12)$ ra khỏi hình lập phương. Trên phần còn lại, $\nabla\Phi$ có divergence bằng $0$. Theo định lý divergence, thông lượng ra khỏi hình lập phương bằng thông lượng ra khỏi mặt cầu, nên nó bằng $-1$. Sáu mặt được hoán đổi với nhau bởi các phép quay và phép phản xạ không làm thay đổi $\Phi$. Vậy thông lượng ra khỏi một mặt bằng $-\frac16$.
:::

::: solution exr:pgn-quarter-plane
1. Khi $y_2 = 0$, điểm $y$ cách đều $(a, b)$ và $(a, -b)$, và cũng cách đều $(-a, b)$ và $(-a, -b)$. Vậy thương bằng $1$ và lôgarit bằng $0$. Khi $y_1 = 0$, các cặp là $(a, b), (-a, b)$ và $(a, -b), (-a, -b)$.
2. Góc cực $\theta$ điều hòa trên góc phần tư, vì nó là phần ảo của lôgarit. Nó bằng $0$ trên cạnh $x_2 = 0$ và bằng $\frac\pi2$ trên cạnh $x_1 = 0$. Vậy $u = 1 - \frac{2\theta}{\pi}$ bị chặn và có đúng các giá trị cần có. Tại $(\sqrt3, 1)$, góc bằng $\frac\pi6$, và $u = \frac23$.
:::

::: solution exr:pgn-center
Ta có $K(0, y) = \frac{r^2}{n\omega_n r \cdot r^n} = \frac{1}{n\omega_n r^{n-1}}$, tức là $1$ chia cho diện tích của mặt cầu. Vậy công thức Poisson tại $x = 0$ chính là tính chất giá trị trung bình. Nếu $x \ne 0$ thì $|x - y|$ phụ thuộc vào $y$, và $K(x, y)$ cũng vậy. Vậy chỉ có $x = 0$ có tính chất này.
:::

::: solution exr:pgn-shell
Như trong @ex:pgn-uniform-ball, vỏ cầu mỏng bán kính $s$ đóng góp $\frac{s^2}{\max(s, |x|)} \, ds$. Với $\rho = |x|$:

- Khi $\rho \le a$, $u = \int_a^b s \, ds = \frac{b^2 - a^2}{2}$.
- Khi $a \le \rho \le b$, $u = \int_a^\rho \frac{s^2}{\rho} \, ds + \int_\rho^b s \, ds = \frac{b^2}{2} - \frac{\rho^2}{6} - \frac{a^3}{3\rho}$.
- Khi $\rho \ge b$, $u = \int_a^b \frac{s^2}{\rho} \, ds = \frac{b^3 - a^3}{3\rho}$.

Thế là hằng số trong phần rỗng, nên trường bằng $0$ ở đó. Giữa hai bán kính, trường bằng $-u' = \frac{\rho}{3} - \frac{a^3}{3\rho^2}$, một hàm tăng. Ở bên ngoài, trường bằng $\frac{b^3 - a^3}{3\rho^2}$, một hàm giảm. Vậy trường mạnh nhất trên mặt ngoài $\rho = b$.
:::

::: solution exr:pgn-symmetry
*Phần 1.* Với mỗi $x$, hàm $h_x$ giải một bài toán Dirichlet, và theo @cor:plp-uniqueness thì chỉ có một nghiệm.

*Phần 2.* Cố định $x$ và viết $v(y) = G(x, y)$. Khi $y \to x$ thì $\Phi(y - x) \to \infty$ và $h_x$ bị chặn, nên $v \to \infty$. Do đó $v > 0$ trên $\bar B(x, \varepsilon) \setminus \{x\}$ với $\varepsilon$ nhỏ. Trên $U \setminus \bar B(x, \varepsilon)$, hàm $v$ điều hòa. Nó liên tục trên bao đóng, và trên biên nó bằng $0$ hoặc dương. Nguyên lý cực đại cho $v \ge 0$.

Bây giờ cho $U$ liên thông. Khi đó $U \setminus \{x\}$ cũng liên thông, vì $n \ge 2$. Giả sử $v(y) = 0$ với một $y \ne x$ nào đó trong $U$. Khi đó hàm điều hòa $v \ge 0$ đạt cực tiểu tại $y$. Theo @thm:plp-strong-maximum áp dụng cho $-v$, hàm này bằng $0$ trên $U \setminus \{x\}$. Nhưng $v > 0$ ở gần $x$.

*Phần 3.* Cho $x \ne y$, $v = G(x, \cdot)$ và $w = G(y, \cdot)$. Cho $\varepsilon$ đủ nhỏ để các hình cầu đóng bán kính $\varepsilon$ quanh $x$ và $y$ rời nhau và nằm trong $U$. Gọi $V_\varepsilon$ là $U$ bỏ đi các hình cầu này. Gần $\bar V_\varepsilon$, cả hai hàm đều thuộc lớp $C^2$, và trên $V_\varepsilon$ chúng điều hòa. Trên $\partial U$ cả hai đều bằng $0$. Vậy đồng nhất thức thứ hai trên $V_\varepsilon$ là
$$ 0 = \int_{\partial B(x, \varepsilon)} (v \, \partial_\nu w - w \, \partial_\nu v) \, dS + \int_{\partial B(y, \varepsilon)} (v \, \partial_\nu w - w \, \partial_\nu v) \, dS , $$
trong đó $\nu$ hướng vào trong các hình cầu. Gần $x$, hàm $w$ thuộc lớp $C^2$, và $v = \Phi(\cdot - x) - h_x$. Như ở bước 2 của chứng minh @thm:pgn-representation, tích phân thứ nhất dần tới $-w(x)$ khi $\varepsilon \to 0$. Phần chứa $h_x$ dần tới $0$, vì hàm dưới dấu tích phân của nó bị chặn. Trên mặt cầu thứ hai, $v$ và $w$ đổi vai trò cho nhau, và tích phân dần tới $+v(y)$. Vậy $v(y) = w(x)$, tức là $G(x, y) = G(y, x)$.
:::

::: solution exr:pgn-harnack-three
Trước hết cho $u$ điều hòa trên một tập mở quanh hình cầu đóng. Với $|x| = \frac12$ và $|y| = 1$, khoảng cách nằm giữa $\frac12$ và $\frac32$. Vậy
$$ 4\pi K(x, y) = \frac{3/4}{|x - y|^3} \quad \text{nằm giữa} \quad \frac{3/4}{27/8} = \frac29 \quad \text{và} \quad \frac{3/4}{1/8} = 6 . $$
Nhân với $u(y) \ge 0$ rồi lấy trung bình trên mặt cầu, trung bình này bằng $u(0)$ với thừa số $1$. Trong trường hợp tổng quát, áp dụng @prop:pgn-harnack, mà chứng minh của nó dùng các hình cầu nhỏ hơn và một giới hạn.

Đặt $u(x) = \frac{1 - |x|^2}{|x - e_1|^3}$, tức là $4\pi K(x, e_1)$. Hàm này dương và điều hòa với $u(0) = 1$. Tại $\frac12 e_1$ nó bằng $\frac{3/4}{1/8} = 6$, và tại $-\frac12 e_1$ nó bằng $\frac{3/4}{27/8} = \frac29$.
:::

::: solution exr:pgn-half-ball
1. Đặt $g(y) = u(y)$ khi $|y| = 1$, $y_n \ge 0$, và $g(y) = -u(y^*)$ khi $y_n < 0$. Vì $u = 0$ khi $y_n = 0$ nên $g$ liên tục. Gọi $V$ là tích phân Poisson của nó. Ta có $|x^* - y| = |x - y^*|$, và phép phản xạ không làm thay đổi $dS$. Vậy
$$ V(x^*) = \int K(x^*, y) g(y) \, dS(y) = \int K(x, y^*) g(y) \, dS(y) = \int K(x, y) g(y^*) \, dS(y) = -V(x) . $$
   Do đó $V = 0$ khi $x_n = 0$. Trên biên của $B^+$, các hàm $V$ và $u$ trùng nhau. Theo tính duy nhất, $V = u$ trên $B^+$, và $V$ là thác triển cần tìm.
2. Hàm $V$ điều hòa trên hình cầu, và $V = \partial_n V = 0$ khi $x_n = 0$. Ta chứng minh rằng mọi đạo hàm của $V$ đều bằng $0$ tại các điểm có $x_n = 0$. Các đạo hàm theo các hướng $e_1, \dots, e_{n-1}$ của $V$ và của $\partial_n V$ bằng $0$ ở đó. Một đạo hàm có ít nhất hai thừa số $\partial_n$ được đưa về các đạo hàm này bằng cách dùng lặp đi lặp lại $\partial_n^2 V = -(\partial_1^2 + \dots + \partial_{n-1}^2) V$. Vậy chuỗi Taylor của $V$ tại $0$ bằng $0$. Theo @prop:plp-analytic và nhận xét sau nó, $V = 0$ trên hình cầu.
:::

::: solution exr:pgn-half-ball-green
Gọi $G$ là hàm Green @eq:pgn-ball-green của hình cầu, với $r = 1$. Ta khẳng định rằng $G^+(x, y) = G(x, y) - G(x^*, y)$ với $x \in B^+$.

Xem như một hàm của $y$, $G(x^*, y)$ điều hòa trên $B^+$ và liên tục trên $\bar B^+$, vì cực $x^*$ của nó nằm dưới mặt phẳng. Vậy $G^+ = \Phi(y - x) - h(y)$ với $h$ liên tục trên $\bar B^+$ và điều hòa trên $B^+$. Khi $|y| = 1$, cả hai số hạng đều bằng $0$. Khi $y_n = 0$ ta có $y = y^*$. Công thức của $G$ chỉ chứa các khoảng cách, nên $G(x^*, y) = G(x, y^*) = G(x, y)$. Vậy $G^+ = 0$ trên toàn bộ biên của $B^+$, và theo tính duy nhất, nó là hàm Green.

Với $n = 3$ có bốn điện tích: $1$ tại $x$, $-\frac{1}{|x|}$ tại $\tilde x = \frac{x}{|x|^2}$, $-1$ tại $x^*$, và $+\frac{1}{|x|}$ tại ảnh phản xạ của $\tilde x$.
:::

::: solution exr:pgn-kelvin
Đặt $\rho = |x|$. Khi đó $J_{ij} = \partial_j \sigma_i = \rho^{-2} \big( \delta_{ij} - \frac{2 x_i x_j}{\rho^2} \big)$, với $\delta_{ij}$ bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Ma trận trong ngoặc là một phép phản xạ, nên $J$ đối xứng và $J J^{\mathsf T} = \rho^{-4} I$. Toán tử Laplace xuyên tâm (@eq:plp-radial-laplacian) cho $\Delta \rho^{-2} = (-2)(n - 4) \rho^{-4}$. Do đó
$$ \Delta \sigma_i = x_i \, \Delta \rho^{-2} + 2 \, \partial_i \rho^{-2} = \big( {-2(n - 4)} - 4 \big) x_i \rho^{-4} = (4 - 2n) \, x_i \rho^{-4} . $$

Đặt $w(x) = u(\sigma(x))$, và viết $\nabla u$ và $\Delta u$ cho các giá trị tại $\sigma(x)$. Quy tắc đạo hàm hàm hợp cho
$$ \Delta w = \sum_{i, j} (J J^{\mathsf T})_{ij} \, \partial_i \partial_j u + \nabla u \cdot \Delta\sigma = \rho^{-4} \Delta u + (4 - 2n) \rho^{-4} \, x \cdot \nabla u , $$
$$ x \cdot \nabla w = (J x) \cdot \nabla u = -\rho^{-2} \, x \cdot \nabla u . $$
Hàm $\rho^{2-n}$ điều hòa, với gradient $(2 - n) \rho^{-n} x$. Vậy
$$ \Delta(\rho^{2-n} w) = \rho^{2-n} \Delta w + 2 (2 - n) \rho^{-n} \, x \cdot \nabla w = \rho^{-n-2} \Delta u + \big( (4 - 2n) - 2(2 - n) \big) \rho^{-n-2} \, x \cdot \nabla u . $$
Ngoặc cuối cùng bằng $0$, và đây chính là @eq:pgn-kelvin-laplacian. Thừa số $\rho^{-n-2}$ không bao giờ bằng $0$, và $\sigma$ ánh xạ $U^\circ$ lên $U$. Vậy $\mathcal{K}u$ điều hòa khi và chỉ khi $u$ điều hòa.

Cuối cùng $\sigma(\sigma(x)) = x$ và $|\sigma(x)| = \frac1\rho$. Vậy $\mathcal{K}(\mathcal{K}u)(x) = \rho^{2-n} \cdot \rho^{n-2} \, u(x) = u(x)$.
:::

::: solution exr:pgn-half-space
*Tính điều hòa.* Theo @eq:pgn-gradient, $P(x, y) = -2 \, \partial_n \Phi(x - y)$ với $y$ trong mặt phẳng. Một đạo hàm của một hàm điều hòa là điều hòa, nên $P$ điều hòa theo $x$. Cho $x$ nằm trong một hình cầu đóng $\bar B \subset \mathbb{R}^n_+$. Ở đó $P$ cùng các đạo hàm cấp một và cấp hai của nó theo $x$ có giá trị tuyệt đối không vượt quá $C (1 + |y|)^{-n}$, với một hằng số $C$ phụ thuộc vào $\bar B$. Hàm này khả tích trên $\mathbb{R}^{n-1}$, và $g$ bị chặn. Theo @thm:mct-parameter-derivative, ta có thể lấy đạo hàm hai lần dưới dấu tích phân, nên $\Delta u = 0$.

*Tính bị chặn.* Hàm $P > 0$ có tích phân bằng $1$ theo @eq:pgn-half-space-mass. Vậy $|u| \le \sup|g|$.

*Các giá trị biên.* Cho $M = \sup |g|$, $y_0 \in \mathbb{R}^{n-1}$ và $\varepsilon > 0$. Chọn $\delta$ với $|g(y) - g(y_0)| \le \varepsilon$ khi $|y - y_0| < \delta$. Cho $|x - (y_0, 0)| < \frac\delta2$. Khi $|y - y_0| \ge \delta$ ta có $|x - y| \ge |y - y_0| - \frac\delta2 \ge \frac12 |y - y_0|$. Vậy
$$ |u(x) - g(y_0)| \le \varepsilon + 2M \cdot \frac{2 x_n}{n\omega_n} \int_{|y - y_0| \ge \delta} \frac{2^n \, dy}{|y - y_0|^n} . $$
Tích phân cuối cùng hữu hạn, vì số mũ $n$ lớn hơn số chiều $n - 1$. Chặn này dần tới $\varepsilon$ khi $x_n \to 0$.

*Tính duy nhất.* Gọi $w$ là hiệu của hai nghiệm bị chặn, với $w = 0$ trên mặt phẳng. Theo @prop:pgn-reflection với $W = \mathbb{R}^n$, hàm này thác triển được thành một hàm điều hòa trên $\mathbb{R}^n$, và thác triển đó bị chặn. Theo @cor:plp-liouville nó là hằng số, và hằng số đó bằng $0$.
:::

::: solution exr:pgn-exterior-ball
1. Đây là phần 2 của @exr:plp-exterior.
2. Cho $v$ giải bài toán Dirichlet trong hình cầu đơn vị với dữ kiện $g$ (@thm:pgn-dirichlet-ball). Đặt $u = \mathcal{K}v$, tức là $u(x) = \frac{1}{|x|} v\big( \frac{x}{|x|^2} \big)$ khi $|x| \ge 1$. Hàm này điều hòa khi $|x| > 1$, liên tục khi $|x| \ge 1$, và bằng $g$ khi $|x| = 1$. Vì $|v| \le \max|g|$ nên nó dần tới $0$ ở vô cực.
   Với $|y| = 1$, @eq:pgn-ratio cho $\big| \frac{x}{|x|^2} - y \big| = \frac{|x - y|}{|x|}$. Vậy
$$ u(x) = \frac{1}{|x|} \cdot \frac{1 - |x|^{-2}}{4\pi} \int \frac{|x|^3 g(y)}{|x - y|^3} \, dS(y) = \frac{|x|^2 - 1}{4\pi} \int_{|y| = 1} \frac{g(y)}{|x - y|^3} \, dS(y) . $$
3. Ta có $|x| \, u(x) = v\big( \frac{x}{|x|^2} \big) \to v(0)$, và đó là trung bình của $g$ trên mặt cầu. Nhìn từ rất xa, mặt cầu trông như một điện tích điểm $4\pi v(0)$.
:::

::: solution exr:pgn-punctured-disc
1. Giả sử $u$ là một hàm như vậy, và đặt $C = \max u$. Với $\varepsilon > 0$, hàm $q(x) = \varepsilon \log \frac{1}{|x|}$ điều hòa khi $0 < |x| < 1$ và bằng $0$ trên đường tròn. Với mọi $s$ đủ nhỏ ta có $q \ge C$ trên $|x| = s$. Nguyên lý cực đại trên $s < |x| < 1$ cho $u \le q$ ở đó, và do đó $u \le q$ khi $0 < |x| < 1$. Cho $\varepsilon \to 0$. Khi đó $u \le 0$ khi $0 < |x| < 1$, và theo tính liên tục thì $u(0) \le 0$. Điều này mâu thuẫn với $u(0) = 1$.
2. Theo @prop:plp-radial, nghiệm là $\frac{\log |x|}{\log \delta}$. Với $\delta = 10^{-6}$ và $|x| = \frac12$, giá trị này là $\frac{\log 2}{6 \log 10} = 0.0502$. Khi $\delta \to 0$ nó dần tới $0$, nhưng chậm.
:::

::: solution exr:pgn-exterior-cone
1. Ta có thể lấy $\alpha < \pi$. Đặt $s = \frac12$ và $\beta = r^{1/2} \cos\frac\theta2$. Đây là phần thực của $\sqrt z$, nên nó điều hòa ở ngoài tia $\theta = \pi$. Trong $U \cap B(0, \rho)$ ta có $|\theta| \le \pi - \alpha$, và điều này cũng đúng với mọi điểm của $\bar U \cap B(0, \rho)$ trừ $0$. Ở đó $\cos\frac\theta2 \ge \cos\frac{\pi - \alpha}{2} > 0$. Vậy $\beta$ liên tục, bằng $0$ tại $0$ và dương ở những chỗ khác trên $\bar U \cap \bar B(0, \frac\rho2)$. Nó là một hàm chắn gần $0$, và @lem:pgn-barrier cho thấy $0$ chính quy.
2. Quay để đoạn thẳng là $\theta = \pi$, $0 \le r \le \rho$. Lấy $s = \frac14$ và $\beta = r^{1/4} \cos\frac\theta4$. Hàm này điều hòa ở ngoài tia $\theta = \pi$, do đó điều hòa trên $U \cap B(0, \rho)$. Nó là một hàm chẵn của $\theta$, nên các giới hạn của nó từ hai phía của tia trùng nhau, và $\beta$ liên tục trên $\mathbb{R}^2$. Vì $\cos\frac\theta4 \ge \cos\frac\pi4 > 0$, nó dương trừ tại $0$. Vậy nó là một hàm chắn gần $0$.

Trong $\mathbb{R}^3$ điều này không đúng: trong @ex:pgn-spine, phần bù của $U$ chứa một đoạn thẳng có đầu mút tại $0$, và $0$ không chính quy.
:::

::: solution exr:pgn-green-essay
1. Với $y \in \partial U$ và $t > 0$ nhỏ, ta có $G(x, y - t\nu) \ge 0 = G(x, y)$. Vậy $\partial_\nu G(x, y) \le 0$. Đặt $u = 1$ trong @eq:pgn-green-solution, với $f = 0$ và $g = 1$. Điều này cho $1 = -\int_{\partial U} \partial_\nu G(x, y) \, dS(y)$, nên tổng điện tích bằng $-1$. Thành nhận đúng điện tích ngược dấu.
2. Với $\Gamma = 4\pi G$, công thức là $u(x) = -\frac{1}{4\pi} \int_{\partial U} u(y) \, \partial_\nu \Gamma(x, y) \, dS(y)$. Theo phần 1, giá trị $u(x)$ là một trung bình của các giá trị biên. Trọng số tại $y$ là mật độ điện tích, lấy với dấu ngược lại, mà một điện tích đơn vị tại $x$ hút về $y$. Vậy một thí nghiệm với một điện tích tại $x$ cho $u(x)$ với mọi giá trị biên.
3. Cố định $x$ với $0 < |x| < 1$. Giả sử $h_x$ tồn tại. Gọi $h$ là hàm của @def:pgn-green cho toàn bộ hình cầu. Khi đó $w = h_x - h$ liên tục trên hình cầu đóng, điều hòa khi $0 < |y| < 1$ và bằng $0$ trên mặt cầu. Với $\varepsilon > 0$, so sánh $\pm w$ với $\varepsilon (\frac{1}{|y|} - 1)$ như trong @ex:pgn-punctured-ball. Điều này cho $w = 0$, và theo tính liên tục thì cả tại $0$. Vậy $h_x(0) = h(0) = \Phi(x) - G(x, 0)$, trong đó $G$ là hàm Green của hình cầu, và $G(x, 0) > 0$. Nhưng @def:pgn-green đòi hỏi $h_x(0) = \Phi(x)$. Đây là một mâu thuẫn. Nói theo ngôn ngữ vật lý, một điểm không giữ được điện tích.
:::

::: solution exr:pgn-perron-1923
1. Một hàm $w$ điều hòa trên với $w \ge g$ trên $\partial U$ khi và chỉ khi $-w$ thuộc $S_{-g}$. Vậy $\bar u_g = \inf w = -\sup(-w) = -u_{-g}$. Theo @thm:pgn-perron, hàm này điều hòa. Nếu $v \in S_g$ và $w$ như trên thì $v - w$ điều hòa dưới, và nó không vượt quá $0$ trên $\partial U$. Vậy $v \le w$ trên $U$. Lấy cận trên đúng theo $v$ và cận dưới đúng theo $w$.
2. Theo @thm:pgn-regular, bài toán có một nghiệm $h$. Theo @thm:pgn-perron, $h = u_g$, và cùng định lý đó áp dụng cho $-g$ cho $-h = u_{-g}$. Vậy $\bar u_g = h = u_g$.
3. Ở đó $u_g = 0$, nên $\bar u_g \ge 0$. Với $\varepsilon > 0$, đặt $w = \min\big( 1, \varepsilon ( \frac{1}{|x|} - 1 ) \big)$ với $w(0) = 1$. Hàm này liên tục trên hình cầu đóng và điều hòa trên trên $U$, vì nó là giá trị nhỏ nhất của hai hàm điều hòa. Trên $\partial U$ nó bằng $g$. Vậy $0 \le \bar u_g \le w$, và cho $\varepsilon \to 0$ ta được $\bar u_g = 0$.

Vậy ở đây hai cách dựng cho cùng một kết quả, mặc dù hàm chung đó không giải bài toán.
:::

::: solution exr:pgn-ellipsoid-square
Đặt $q = 1 - x_1^2 - \frac{x_2^2}{0.64} - \frac{x_3^2}{0.36}$. Hàm này bằng $0$ trên $\partial U$, và $\Delta q = -2 \big( 1 + \frac{1}{0.64} + \frac{1}{0.36} \big)$. Hàm $x_1^2 + c \, q$ điều hòa khi $\frac1c = 1 + \frac{1}{0.64} + \frac{1}{0.36}$, nên $c = 0.18725618$. Đây cũng là giá trị tại tâm.

Chương trình cho các sai số sau, trước hết là trên biên rồi đến bên trong.

| $k$ | $s = 1.5$ | $s = 2$ | $s = 3$ | $s = 4$ |
| --- | --- | --- | --- | --- |
| $25$ | $8.0 \cdot 10^{-2}$, $6.0 \cdot 10^{-2}$ | $4.3 \cdot 10^{-2}$, $3.5 \cdot 10^{-2}$ | $1.8 \cdot 10^{-2}$, $1.5 \cdot 10^{-2}$ | $8.6 \cdot 10^{-3}$, $7.1 \cdot 10^{-3}$ |
| $50$ | $3.1 \cdot 10^{-2}$, $2.1 \cdot 10^{-2}$ | $1.2 \cdot 10^{-2}$, $9.4 \cdot 10^{-3}$ | $2.9 \cdot 10^{-3}$, $2.2 \cdot 10^{-3}$ | $8.8 \cdot 10^{-4}$, $6.7 \cdot 10^{-4}$ |
| $100$ | $1.2 \cdot 10^{-2}$, $7.5 \cdot 10^{-3}$ | $2.8 \cdot 10^{-3}$, $1.8 \cdot 10^{-3}$ | $2.5 \cdot 10^{-4}$, $1.3 \cdot 10^{-4}$ | $3.6 \cdot 10^{-5}$, $1.7 \cdot 10^{-5}$ |
| $200$ | $2.0 \cdot 10^{-3}$, $1.1 \cdot 10^{-3}$ | $1.9 \cdot 10^{-4}$, $1.0 \cdot 10^{-4}$ | $4.8 \cdot 10^{-6}$, $2.2 \cdot 10^{-6}$ | $2.3 \cdot 10^{-7}$, $1.0 \cdot 10^{-7}$ |

Trong mỗi trường hợp, sai số bên trong nhỏ hơn sai số trên biên, đúng như @eq:pgn-error-bound nói. Với dữ kiện này, mặt lớn hơn thì tốt hơn. Nghiệm là một đa thức, nên nó điều hòa trên toàn không gian, và thế của các điện tích ở xa thì trơn hơn. Với $s = 2$ và $k = 200$, chương trình cho giá trị $0.18725632$ tại tâm.
:::

::: solution exr:pgn-lean-radial
Trong Mathlib, đạo hàm cấp một của $s \mapsto s^{-1}$ bằng $-(s^2)^{-1}$ với mọi $s$ thực, vì ở đó $0^{-1} = 0$.

```lean
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

theorem one_div_radial {r : ℝ} (hr : 0 < r) :
    deriv (deriv fun s : ℝ => s⁻¹) r + 2 / r * deriv (fun s : ℝ => s⁻¹) r = 0 := by
  have h1 : (deriv fun s : ℝ => s⁻¹) = fun s => -(s ^ 2)⁻¹ := by
    funext s
    exact deriv_inv
  have h : HasDerivAt (fun s : ℝ => -(s ^ 2)⁻¹) (2 / r ^ 3) r := by
    have h2 := HasDerivAt.fun_inv (hasDerivAt_pow 2 r) (by positivity)
    refine HasDerivAt.congr_deriv (HasDerivAt.fun_neg h2) ?_
    norm_num
    field_simp
  rw [h1, h.deriv]
  field_simp
  ring
```

Trên giấy, $w' = -\frac{1}{r^2}$ và $w'' = \frac{2}{r^3}$, nên $w'' + \frac2r w' = \frac{2}{r^3} - \frac{2}{r^3} = 0$.
:::
