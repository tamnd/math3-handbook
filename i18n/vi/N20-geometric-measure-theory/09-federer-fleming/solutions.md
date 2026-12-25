---
title: "Lời giải"
source: content/N20-geometric-measure-theory/09-federer-fleming/solutions.md
source_hash: "2426d9f2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fefl-opening
1. Ta có $\mathbf{M}(T_k') = k \cdot \frac{1}{\sqrt k} = \sqrt k$. Và $\frac{1}{\sqrt k} T_k' = T_k$, nên giới hạn là luồng $T$ của @ex:curr-spread.
2. Lát cắt là $0$. Hàm $f$ là hằng trên mỗi đoạn thẳng, nên với $r \ne \frac jk$, chỗ cắt tách trọn các đoạn thẳng, và không xuất hiện đầu mút mới nào.
3. Từ $1$ đến $5$. Mỗi điểm tốn ít nhất $1$.
:::

::: answer chk:fefl-deformation
1. Ta có $u = (0.1, 0.2, 0.4)$ và mọi $k_i = 0$. Số nhỏ thứ ba là $0.4$, nên $\lambda(x) = 0.8$. Chia cho $0.8$ ta được $\psi(x) = (0.625, 0.75, 1)$, một điểm của mặt trên $x_3 = 1$.
2. Tập $\{\lambda < t\}$ chứa các điểm có $|u_i| < \frac t2$ với $m + 1$ chỉ số đầu tiên. Độ đo của nó ít nhất là $t^{m+1}$. Vậy $|\{\lambda^{-(m+1)} > s\}| \ge \frac1s$ với $s \ge 1$, và $\int_1^\infty \frac{ds}{s} = \infty$.
3. Ta có $S = 0$, vì $\mathbf{M}(S) \le c \, \varepsilon \, \mathbf{M}(\partial T) = 0$. Với $T$ là dòng nguyên, số $\mathbf{M}(P)$ là một bội nguyên của $\varepsilon^m$ và không quá $c \, \mathbf{M}(T)$. Nếu $c \, \mathbf{M}(T) < \varepsilon^m$ thì $P = 0$.
:::

::: answer chk:fefl-isoperimetric
1. Tỉ số là $\frac{\sqrt{\pi} \, r}{2 \pi r} = \frac{1}{2 \sqrt\pi} \approx 0.282$. Nó không phụ thuộc vào $r$, vì cả hai vế của @eq:fefl-isoperimetric có thứ nguyên của một độ dài lũy thừa $m - 1$.
2. Nó cho $\mathbf{M}(S) = 0$, nên $T = P + \partial R$. Nếu không có $S = 0$ thì bước cuối chỉ nói rằng $T = \partial R + S$.
3. Toàn bộ dãy hội tụ yếu tới $0$, vì các đường tròn rời khỏi mỗi tập compact. Không có lưới hữu hạn nào. Lấy một dạng $\omega$ có giá compact với $\lVert \omega \rVert \le 1$, $\lVert d\omega \rVert \le 1$ và $a = [\![S]\!](\omega) > 0$, rồi dời nó cùng với $T_j$. Hữu hạn dòng $P_i$ có giá compact đều bằng $0$ tại dạng đã dời khi $j$ lớn. Vậy $\mathbf{F}_{\mathbb{Z}}(T_j - P_i) \ge a$ theo @eq:curr-flat-bound.
:::

::: answer chk:fefl-slices-bv
1. Theo $x_1$, lát cắt là $[\![(y, \frac43 y)]\!]$ với $0 < y < 3$ và $0$ ở những chỗ khác, với tích phân $3$. Theo $x_2$, nó là $[\![(\frac34 y, y)]\!]$ với $0 < y < 4$, với tích phân $4$. Cả hai không quá $\mathbf{M}(T) = 5$.
2. Với $x_1$ và $0 < y < 1$, nó là độ đo Lebesgue trên $\{y\} \times [0, 1]$. Với $x_2$, nó là $0$, vì $T(\varphi \, dx^2) = 0$ với mọi $\varphi$.
3. Biên là $0$, và $\nu$ là ảnh của độ đo độ dài. Nó có mật độ $\frac{2}{\sqrt{1 - y^2}}$ trên $(-1, 1)$. Câu trả lời là không: khi $y \to 1$, khoảng bán kính $r = 1 - y$ quanh $y$ có độ đo $2 \arccos(1 - 2r)$, xấp xỉ $4 \sqrt r$. Thương của số này với $2r$ tiến ra vô cực.
:::

::: answer chk:fefl-rectifiable-slices
1. Các lát cắt theo $x_1$ trải ra trên các đoạn thẳng, nên giả thiết không được thỏa mãn. Trong chứng minh, chỗ đó là @lem:fefl-graphs: không có họ đếm được các đồ thị nào mang các lát cắt. Vậy Bước 1 không tìm được tập $E$ nào.
2. Tập của Bước 1 tồn tại, và Bước 2 cho hướng tiếp tuyến. Trong Bước 3, số bội là $\theta = \frac12$, không phải là số nguyên.
3. Với cùng một $z$, hiệu của hai giá trị thử là $z |x - x'|$. Với $z$ và $z'$ khác nhau, có thêm một số hạng $(z - z') \frac \rho2$, và @eq:fefl-graph không suy ra được.
:::

::: answer chk:fefl-compactness
1. Giới hạn là $[\![2]\!]$. Khối lượng giảm từ $3$ xuống $1$, nên khối lượng $2$ bị mất.
2. Đó là @thm:fefl-boundary-rectifiability với $T = [\![E]\!]$ và $m = n$.
3. Chứng minh cho số chiều $1$ cho thấy rằng $\mu(\{x\})$ là một số nguyên với mỗi $x$. Ở đây nó là $\frac12$ tại $p$.
:::

::: answer chk:fefl-plateau
1. Chỉ có $2 [\![p, q]\!]$. Nó được định cỡ bởi dạng của @exr:fefl-segment, nên nó có khối lượng nhỏ nhất. Một dòng cực tiểu khác có giá nằm trong đoạn thẳng từ $p$ đến $q$ (@exr:fefl-hull). Hiệu của hai dòng là một chu trình có số chiều $1$ trên một đường thẳng, với giá compact, nên nó là $0$ theo @cor:curr-constancy.
2. Ảnh $p_\# T_j$ phải lại là một phần lấp của $S$. Biên của nó là $p_\# S$, và đây là $S$ vì $p$ giữ yên $\operatorname{supp} S$.
3. Hình trụ có $2 \pi \cdot 0.5 = 3.142$ và hai hình tròn có $6.283$. Trong ba mặt này, mặt dây xích có diện tích nhỏ nhất.
:::

::: answer chk:fefl-calibrations
1. Dạng thứ nhất đóng nhưng có đối khối lượng $2$, nên nó không phải là dạng định cỡ. Dạng thứ hai thì phải: $d\phi = -\sin(x_1) \, dx^1 \wedge dx^1 \wedge dx^2 = 0$, và đối khối lượng của nó là $|\cos x_1| \le 1$.
2. Gọi các diện tích là $a$ và $a'$. Khi đó $T(dx^1 \wedge dx^2) = a - a'$, nhỏ hơn $\mathbf{M}(T) = a + a'$. Vậy $T$ không được định cỡ bởi dạng này. Nhưng nó cực tiểu hóa khối lượng. Phép chiếu $p$ lên mặt phẳng không làm tăng khối lượng. Với một phần lấp $T'$ của $\partial T$, dòng $p_\# T' - T$ là một chu trình có số chiều cao nhất trong mặt phẳng với giá compact, nên nó là $0$. Do đó $\mathbf{M}(T) \le \mathbf{M}(T')$.
3. Ta có $\langle Jv, w \rangle = \langle \partial_{y_1}, w \rangle = \cos \alpha$. Giá trị $1$ cần $\alpha = 0$, và khi đó mặt phẳng là mặt phẳng phức.
:::

::: answer chk:fefl-computing
1. Cho hình hộp là $[0, 3]^3$. Một hình vuông nằm ngang ở độ cao $z$ nhận $w = -1 + \frac23 z$ đối với pháp tuyến hướng lên. Một hình vuông trực giao với trục $x$ tại vị trí $x$ nhận $w = \frac12 - \frac13 x$ đối với pháp tuyến $e_1$, và điều tương tự đúng với $y$. Với mỗi hình lập phương, các hiệu là $\frac23$, $-\frac13$ và $-\frac13$, với tổng $0$. Mọi giá trị có giá trị tuyệt đối không quá $1$. Trên hình vuông trên $w = 1$ và trên hình vuông dưới $w = -1$, nên $\sum_e w_e c_e = 9 + 9 = 18$.
2. Ta có $p = c$, $q = 0$, và tổng là $\sum_e c_e$.
3. Lấy $y_0 = y_2 = -1$ và $y_s = 0$ với mọi $s$ khác. Tam giác $0, 1, 2$ thay đường đi từ $0$ qua $1$ tới $2$ bằng một cạnh, và tam giác $2, 3, 4$ làm như vậy từ $2$ tới $4$. Đường đi mới là $0 \to 2 \to 4 \to 0$.
:::

## Bài tập

::: solution exr:fefl-short
1. Ta có $\mathbf{M}(T_k) = k \cdot \frac1k = 1$. Có $2k$ đầu mút và chúng khác nhau, nên $\mathbf{M}(\partial T_k) = 2k$.
2. Với $\omega = \omega_1 \, dx + \omega_2 \, dy$,
$$ T_k(\omega) = \sum_{j=1}^k \int_0^{1/k} \omega_1(x, \tfrac jk) \, dx \to T(\omega) = \int_0^1 \omega_1(0, y) \, dy . $$
Ở đây $\omega_1(x, \frac jk) = \omega_1(0, \frac jk) + O(\frac1k)$, và phần còn lại là một tổng Riemann. Giới hạn sống trên đoạn thẳng $\{0\} \times [0, 1]$, với $\lVert T \rVert$ là độ dài và $\vec{T} = e_1$.
3. Không. Đoạn thẳng có tiếp tuyến $e_2$ tại mỗi điểm, còn với một dòng khả trường thì $\vec{T}$ tiếp xúc với tập đó hầu khắp nơi. Các khối lượng bị chặn, nhưng khối lượng của các biên thì không.
:::

::: solution exr:fefl-triangle
Đặt $\phi = dx^1 \wedge dx^2$, và định hướng $\Delta$ sao cho $[\![\Delta]\!](\phi) = a$.

1. Dòng $[\![\Delta]\!]$ được định cỡ bởi $\phi$ và có khối lượng $a$. Dùng @prop:fefl-calibration.

2. Giả sử $\mathbf{M}(T) = a$. Khi đó $T$ cũng được định cỡ bởi $\phi$, nên $\vec{T} = e_1 \wedge e_2$ hầu khắp nơi. Đặt $N = T \llcorner x_3^2$. Theo @eq:curr-product-rule,
$$ \partial N = (\partial T) \llcorner x_3^2 - T \llcorner (2 x_3 \, dx^3) = 0 . $$
Số hạng thứ nhất là $0$ vì $\partial T$ sống trong mặt phẳng $x_3 = 0$. Số hạng thứ hai là $0$ vì $\langle dx^3 \wedge \alpha, e_1 \wedge e_2 \rangle = 0$ với mỗi đối vectơ $\alpha$. Vậy $N$ là một chu trình có giá compact, và $N = \partial R$ theo @cor:curr-cone. Vì $d\phi = 0$,
$$ 0 = R(d\phi) = N(\phi) = \int x_3^2 \, d\lVert T \rVert . $$
Vậy $\lVert T \rVert$ tập trung trên mặt phẳng, và $\operatorname{supp} T$ nằm trong đó. Điều này mâu thuẫn với giả thiết.
:::

::: solution exr:fefl-segment
Đặt $e = \frac{q - p}{|q - p|}$ và $\phi = \sum_i e_i \, dx^i$. Dạng này đóng, đối khối lượng của nó là $|e| = 1$, và $[\![p, q]\!](\phi) = \langle e, q - p \rangle = |q - p| = \mathbf{M}([\![p, q]\!])$.

Cho $\phi = \sum_i a_i \, dx^i$ với các $a_i$ hằng là một dạng khác như vậy. Khi đó $|a| \le 1$ và $\langle a, e \rangle = 1$. Theo trường hợp dấu bằng của bất đẳng thức Cauchy-Schwarz, $a = e$. Vậy chỉ có một dạng.
:::

::: solution exr:fefl-polygon
Gọi $E_k$ là miền giữa $S$ và $P_k$. Khi đó $[\![S]\!] - [\![P_k]\!] = \partial [\![E_k]\!]$. Đa giác gồm $k$ tam giác có diện tích $\frac12 \sin \frac{2\pi}{k}$. Vậy
$$ \mathbf{F}_{\mathbb{Z}}([\![S]\!] - [\![P_k]\!]) \le \pi - \frac k2 \sin \frac{2\pi}{k} \to 0 . $$
Với $k = 6$, cận là $\pi - \frac{3 \sqrt3}{2} \approx 0.544$. Đường tròn và đa giác chỉ gặp nhau tại $6$ điểm, nên $\mathbf{M}([\![S]\!] - [\![P_6]\!]) = 2\pi + 6 \approx 12.28$. Hai đường cong ở gần nhau, nhưng khối lượng không nhận ra điều đó.
:::

::: solution exr:fefl-curve-grid
Gọi $N$ là số nguyên nhỏ nhất với $N \ge \frac \ell\varepsilon$, nên $N \le \frac \ell\varepsilon + 1$. Cắt đường cong tại $a = x_0, x_1, \dots, x_N = b$ thành $N$ mảnh có độ dài không quá $\varepsilon$. Gọi $v_i$ là một đỉnh gần $x_i$ nhất. Khi đó mỗi tọa độ của $v_i - x_i$ có giá trị tuyệt đối không quá $\frac \varepsilon2$, và $|v_i - x_i| \le \frac{\varepsilon}{\sqrt2}$.

*Các cạnh.* Tổng các giá trị tuyệt đối của các tọa độ không quá $\sqrt2 \, \varepsilon$ với $x_i - x_{i-1}$. Vậy với $v_i - v_{i-1}$, nó không quá $(\sqrt2 + 2) \, \varepsilon < 4 \varepsilon$. Nó là một bội nguyên của $\varepsilon$, nên nó không quá $3 \varepsilon$. Do đó có một đường đi $Q_i$ dọc theo các cạnh từ $v_{i-1}$ tới $v_i$ có độ dài không quá $3 \varepsilon$. Đặt $P = \sum_i Q_i$. Khi đó $\mathbf{M}(P) \le 3 \varepsilon N \le 3 (\ell + \varepsilon)$.

*Các vòng.* Gọi $L_i$ là đường cong kín chạy dọc theo mảnh thứ $i$ tới $x_i$, rồi tới $v_i$, quay lại dọc theo $Q_i$ tới $v_{i-1}$ và tới $x_{i-1}$. Độ dài của nó không quá $\varepsilon + \sqrt2 \, \varepsilon + 3 \varepsilon < 6 \varepsilon$. Ta lấy $Q_i$ trong hình chữ nhật có hai đỉnh đối nhau $v_{i-1}$ và $v_i$. Khi đó mọi điểm của $L_i$ cách $x_i$ một khoảng không quá $\varepsilon + \frac{\varepsilon}{\sqrt2} < 2 \varepsilon$. Vậy nón $R_i$ trên $L_i$ với đỉnh này có $\partial R_i = L_i$ và $\mathbf{M}(R_i) \le \frac12 \cdot 2 \varepsilon \cdot 6 \varepsilon = 6 \varepsilon^2$. Với $R = \sum_i R_i$, ta được $\mathbf{M}(R) \le 6 \varepsilon^2 N \le 6 \varepsilon (\ell + \varepsilon)$.

*Tổng.* Trong $\sum_i L_i$, các đoạn thẳng giữa $x_i$ và $v_i$ triệt tiêu nhau với $0 < i < N$. Vậy $\partial R = T + [\![b, v_N]\!] - [\![a, v_0]\!] - P$, và
$$ T = P + \partial R + S , \qquad S = [\![a, v_0]\!] - [\![b, v_N]\!] , \qquad \mathbf{M}(S) \le \sqrt2 \, \varepsilon . $$
Cận cuối cùng có dạng $c \, \varepsilon \, \mathbf{M}(\partial T)$ với $a \ne b$. Hai cận kia có thêm một $\varepsilon$. Nó chỉ quan trọng khi $\ell < \varepsilon$: một đường cong ngắn có thể cắt đường thẳng chính giữa hai đỉnh, và khi đó $P$ là cả một cạnh. Trong @thm:fefl-deformation, vị trí tốt của lưới tránh được điều này.
:::

::: solution exr:fefl-centers
Với $0 \le t \le 1$, tập $\{\lambda < t\}$ là một hình lập phương cạnh $t$. Vậy $\lambda$ có mật độ $n t^{n-1}$ trên $[0, 1]$, và trung bình của $\lambda^{-k}$ là $\int_0^1 n \, t^{n-1-k} \, dt = \frac{n}{n - k}$ với $k < n$.

1. Với $n = 2$ và $k = 1$, đây là $2$.
2. Với $k = n - 1$, nó là $n$.
3. Nó là vô hạn. Một ánh xạ kéo giãn độ dài theo $\frac1\lambda$ có thể kéo giãn một khối lượng $n$ chiều theo $\lambda^{-n}$. Không có vị trí nào của lưới làm cho lượng này khả tích với mọi dòng. Điều đó là tất yếu. Biên của hình lập phương có $\mathcal{H}^n = 0$, nên theo @thm:curr-absolute, dòng chuẩn tắc duy nhất có số chiều $n$ trên đó là $0$. Một phép đẩy lên biên sẽ làm mất toàn bộ dòng. Dòng $R$ được quét ra có số chiều $n + 1$, nên nó cũng là $0$, và nó không thể bù cho phần bị mất.
:::

::: solution exr:fefl-dust
Ta có $\mathbf{M}(T_k) = k^2 \cdot k^{-2} = 1$. Với $k \ge 2$, các đoạn thẳng rời nhau, vì $k^{-2} < \frac1k$. Vậy $\mathbf{M}(\partial T_k) = 2k^2$, và điều này cũng đúng với $k = 1$. Với $\omega = \omega_1 \, dx + \omega_2 \, dy$,
$$ T_k(\omega) = \sum_{i,j=1}^k \int_0^{k^{-2}} \omega_1( \tfrac ik + t, \tfrac jk ) \, dt \to \int_{[0, 1]^2} \omega_1 \, dx \, dy , $$
vì tổng của các số $k^{-2} \omega_1(\frac ik, \frac jk)$ là một tổng Riemann và phần còn lại là $O(k^{-2})$. Giới hạn là luồng của @ex:curr-spread, không khả trường. Mọi số bội là $1$, nhưng khối lượng của các biên không bị chặn, và định lý đóng cần cận này.
:::

::: solution exr:fefl-annulus
Đặt $\phi = dx^1 \wedge dx^2$, gọi $p$ là phép chiếu lên mặt phẳng, và gọi $D_r$ là hình tròn bán kính $r$.

1. Với $A = \{1 \le |x| \le 2\}$ trong mặt phẳng, $\partial [\![A]\!] = [\![S_2]\!] - [\![S_1]\!]$ và $[\![A]\!](\phi) = 3 \pi = \mathbf{M}([\![A]\!])$. Vậy $[\![A]\!]$ được định cỡ và cực tiểu hóa khối lượng. Cho $T$ là một phần lấp khác có khối lượng nhỏ nhất. Theo @prop:fefl-calibration, nó được định cỡ bởi $\phi$, và lập luận của @exr:fefl-triangle cho thấy rằng $\operatorname{supp} T$ nằm trong mặt phẳng. Khi đó $T - [\![A]\!]$ là một chu trình có số chiều $2$ trong $\mathbb{R}^2$ với giá compact. Theo @cor:curr-constancy, nó là $0$.

2. Dòng $[\![D_2]\!] + [\![D_1]\!]$ có số bội $2$ trên $D_1$ và $1$ trên hình vành. Khối lượng của nó là $4 \pi + \pi = 5 \pi$, và đây cũng là giá trị của nó tại $\phi$. Vậy nó được định cỡ, và nó là dòng cực tiểu duy nhất theo cùng lập luận đó.
:::

::: solution exr:fefl-hull
Nếu $\partial T = 0$ thì $0$ là một phần lấp, nên $T = 0$, và $\operatorname{supp} T = \varnothing \subset C$. Vậy ta xét trường hợp $\partial T \ne 0$. Khi đó $C$ compact và khác rỗng. Cho $T$ được cho bởi $E$, $\theta$ và $\tau$.

1. Cho $x \in \operatorname{supp} T \setminus C$. Theo phép tách ngặt, có một vectơ đơn vị $e$ và một số $a$ sao cho $\langle e, x \rangle > a$ và $\langle e, z \rangle \le a$ với mọi $z \in C$. Tập $\{f > 0\}$ là một lân cận của $x$, nên nó có độ đo dương đối với $\lVert T \rVert$.

2. Ánh xạ $p$ là ánh xạ điểm gần nhất tới nửa không gian $\{f \le 0\}$. Nó có hằng số Lipschitz $1$ và giữ yên $C$, nên $p_\# T$ là một phần lấp nguyên của $\partial T$. Trên $\{f \le 0\}$ nó là ánh xạ đồng nhất. Trên $\{f \ge 0\}$ nó là $z \mapsto Pz + ae$ với ánh xạ tuyến tính $Pv = v - \langle v, e \rangle e$. Cho $x \in E$ với $f(x) > 0$, đặt $V = T_xE$, và gọi $g = \nabla^E f(x)$ là hình chiếu của $e$ lên $V$. Lấy một cơ sở trực chuẩn $v_1, \dots, v_m$ của $V$ với $g = |g| v_1$. Khi đó $Pv_i = v_i$ với $i \ge 2$, còn $Pv_1 = v_1 - |g| e$ trực giao với các $v_i$ này và có độ dài $\sqrt{1 - |g|^2}$. Vậy $|\Lambda_m P \, \tau| = \sqrt{1 - |g|^2}$, và @eq:curr-rectifiable-image cho
$$ \mathbf{M}(p_\# T) \le \int_{E \cap \{f \le 0\}} \theta \, d\mathcal{H}^m + \int_{E \cap \{f > 0\}} \sqrt{1 - |\nabla^E f|^2} \; \theta \, d\mathcal{H}^m . $$
Vì $\mathbf{M}(T) \le \mathbf{M}(p_\# T)$, căn này bằng $1$ hầu khắp nơi trên $E \cap \{f > 0\}$. Vậy $\nabla^E f = 0$ ở đó.

3. Với $s > 0$, các lát cắt theo $f$ là các lát cắt theo $f^+ = \max(f, 0)$. Ta có $\nabla^E f^+ = \nabla^E f$ trên $\{f > 0\}$ và $\nabla^E f^+ = 0$ hầu khắp nơi trên phần còn lại của $E$. Theo @prop:curr-integral-slices cho $f^+$, $\int_0^\infty \mathbf{M}(\langle T, f, s \rangle) \, ds = \int_E |\nabla^E f^+| \, \theta \, d\mathcal{H}^m = 0$. Vậy $\langle T, f, s \rangle = 0$ với hầu hết mọi $s > 0$, và khi đó
$$ \partial( T \llcorner \{f \le s\} ) = (\partial T) \llcorner \{f \le s\} + \langle T, f, s \rangle = \partial T . $$
Vậy $T \llcorner \{f \le s\}$ là một phần lấp nguyên của $\partial T$. Khối lượng của nó là $\mathbf{M}(T) - \lVert T \rVert(\{f > s\})$, nhỏ hơn $\mathbf{M}(T)$ khi $s$ nhỏ. Đây là một mâu thuẫn. Vậy giá của mỗi dòng cực tiểu hóa khối lượng nằm trong bao lồi của giá của biên của nó.
:::

::: solution exr:fefl-catenoid
Chương trình `Catenoid` của gói `plateau` trả về $h$ và diện tích với một $c$ cho trước, và `Root` giải tìm $c$ bằng phép chia đôi.

| $h$ | $c$ | diện tích |
| --- | --- | --- |
| $0.5$ | $0.9675$ | $3.108$ |
| $1.0$ | $0.8483$ | $5.992$ |
| $1.1$ | $0.8046$ | $6.512$ |
| $1.2$ | $0.7451$ | $7.000$ |
| $1.3$ | $0.6416$ | $7.440$ |

Hai hình tròn có $2 \pi = 6.283$. Các diện tích bằng nhau tại $h = 1.0554$.

Để tìm khoảng cách lớn nhất, đặt $t = \frac{h}{2c}$. Phương trình nói rằng $c = \frac{1}{\cosh t}$, nên $h = \frac{2t}{\cosh t}$. Đạo hàm bằng $0$ khi $t \tanh t = 1$, với nghiệm $t = 1.1997$. Vậy khoảng cách lớn nhất là $1.3255$. Với một $h$ nhỏ hơn có hai nghiệm, và $t$ nhỏ hơn ứng với $c$ lớn hơn.
:::

::: solution exr:fefl-omega
1. Các dạng $\alpha_j = dx^j \wedge dy^j$ giao hoán với nhau và có bình phương bằng $0$. Vậy $\frac12 \Omega^2 = \sum_{j < k} \alpha_j \wedge \alpha_k$. Trong $\mathbb{C}^2$, đây là $dx^1 \wedge dy^1 \wedge dx^2 \wedge dy^2$, dạng thể tích. Trong $\mathbb{C}^3$, nó là tổng của ba số hạng $\alpha_1 \wedge \alpha_2$, $\alpha_1 \wedge \alpha_3$ và $\alpha_2 \wedge \alpha_3$. Chúng là các dạng cơ sở khác nhau, sai khác dấu, nên chuẩn Euclid là $\sqrt3$. Theo @thm:fefl-wirtinger, đối khối lượng là $1$.

2. Bốn vectơ này trực chuẩn. Các số hạng có $\alpha_3$ chứa $dy^3$, bằng $0$ trên cả bốn vectơ. Số hạng thứ nhất có giá trị $\cos \alpha$. Vậy giá trị là $\cos \alpha$, và nó bằng $1$ chỉ khi $\alpha = 0$, khi đó mặt phẳng là $\mathbb{C}^2 \times \{0\}$.
:::

::: solution exr:fefl-lines
Hai hình tròn gặp nhau tại một điểm, nên cả hai dòng có khối lượng $2 \pi$. Trên $D_1$, dạng $\Omega$ là $dx^1 \wedge dy^1$, và trên $D_2$, nó là $dx^2 \wedge dy^2$. Vậy $([\![D_1]\!] + [\![D_2]\!])(\Omega) = 2 \pi$, và tổng được định cỡ bởi $\Omega$.

Với hiệu, đặt $\Omega' = dx^1 \wedge dy^1 - dx^2 \wedge dy^2$. Phép đẳng cự $(z, w) \mapsto (z, \overline{w})$ biến $\Omega$ thành $\Omega'$, nên $\Omega'$ cũng là một dạng định cỡ. Giá trị của nó trên $[\![D_1]\!] - [\![D_2]\!]$ là $\pi + \pi = 2 \pi$.

Giá $D_1 \cup D_2$ không phải là một mặt ở gần $0$. Trong một mặt, $0$ có những lân cận nhỏ tùy ý vẫn liên thông khi ta bỏ $0$ đi. Ở đây mỗi lân cận nhỏ của $0$ tách thành các phần của $D_1$ và của $D_2$. Vậy một dòng cực tiểu hóa khối lượng có thể có chỗ tự cắt với đối chiều $2$.
:::

::: solution exr:fefl-code
Lấy `Box(2, 2, 2)` và xích $c$ trên ba mặt, mỗi mặt có bốn hình vuông. Chương trình `Least` trả về $12$, khối lượng của chính $c$.

Để chứng minh, cho $i \in \{1, 2, 3\}$. Mọi hình vuông của $c$ trực giao với $e_i$ nằm trong một mặt và có cùng dấu $\sigma_i$ đối với $e_i$. Cho $w^i$ bằng $\sigma_i$ trên mỗi hình vuông của hình hộp trực giao với $e_i$, và bằng $0$ trên mọi hình vuông khác. Đây là dạng hằng đo hình chiếu dọc theo $e_i$. Nó thỏa mãn $D^{\mathsf T} w^i = 0$, vì mỗi hình lập phương có hai mặt như vậy với dấu ngược nhau. Như trong phần 1 của @prop:fefl-grid, các hình vuông của $c + Dy$ trực giao với $e_i$ có khối lượng ít nhất là $\sum_e w^i_e c_e = 4$. Ba hướng cùng nhau cho ít nhất $12$.

Ba mặt đối diện của hình lập phương, với các dấu đúng, có cùng biên và cũng có khối lượng $12$. Vậy xích cực tiểu không duy nhất.
:::

::: solution exr:fefl-unimodular
Mỗi khối của $D$ có cùng tính chất như $D$. Vậy chỉ cần chứng minh rằng một ma trận vuông $A$ thuộc loại này có định thức $0$, $1$ hoặc $-1$. Ta dùng quy nạp theo cỡ. Với cỡ $1$, định thức là phần tử đó. Với cỡ lớn hơn có ba trường hợp.

- Một hàng của $A$ là $0$. Khi đó $\det A = 0$.
- Một hàng có đúng một phần tử khác $0$. Khai triển theo hàng này. Vậy $\det A$ là $\pm 1$ nhân với một định thức nhỏ hơn cùng loại.
- Mỗi hàng có một số $1$ và một số $-1$. Khi đó tổng của các cột là $0$, nên $\det A = 0$.

Cho $A$ là một khối vuông không suy biến và cho $b$ nguyên. Theo quy tắc Cramer, $x_i = \frac{\det A_i}{\det A}$, trong đó $A_i$ có $b$ ở chỗ của cột thứ $i$. Tử số nguyên và mẫu số là $\pm 1$. Vậy $x$ nguyên. Các đỉnh của quy hoạch tuyến tính là nghiệm của những phương trình như vậy, và đây là lý do thứ hai cho phần 2 của @prop:fefl-grid.
:::

::: solution exr:fefl-closure-one
Đặt $K = \sup_j ( \mathbf{M}(T_j) + \mathbf{M}(\partial T_j) )$.

1. Thay mỗi cạnh $F$ có số bội $p_F$ bằng $|p_F|$ mũi tên song song theo hướng của dấu của $p_F$. Hệ số của $\partial P$ tại một đỉnh là số mũi tên kết thúc ở đó trừ đi số mũi tên bắt đầu ở đó. Nếu $\partial P \ne 0$, hãy bắt đầu tại một đỉnh có hệ số âm và đi theo các mũi tên chưa dùng chừng nào còn có thể. Cuộc đi này chỉ có thể dừng tại một đỉnh có hệ số dương. Bỏ đường đi này đi. Khối lượng của biên giảm $2$, và phần còn lại vẫn là một xích thuộc loại này. Sau $\frac12 \mathbf{M}(\partial P)$ bước, biên là $0$. Khi đó mỗi cuộc đi theo các mũi tên chưa dùng quay về điểm xuất phát của nó, và ta bỏ các đường đi kín cho tới khi không còn mũi tên nào. Mỗi mũi tên được dùng một lần, nên mọi độ dài cộng lại là $\sum_F |p_F| \varepsilon = \mathbf{M}(P)$.

2. Theo @thm:fefl-deformation với $\varepsilon = \frac1j$ và các nhận xét sau nó, $T_j = P_j + \partial R_j + S_j$ với $\mathbf{M}(R_j) + \mathbf{M}(S_j) \le \frac{cK}{j} \to 0$. Vậy ta cũng có $P_j \to T$ yếu. Mọi $P_j$ nằm trong cùng một hình cầu, và $\mathbf{M}(P_j) + \mathbf{M}(\partial P_j) \le K'$ với $K' = cK$. Theo phần 1, $P_j$ là một tổng của không quá $\frac12 K'$ đường đi và của các đường đi kín $\gamma_{j,1}, \gamma_{j,2}, \dots$ có độ dài $\ell_{j,1} \ge \ell_{j,2} \ge \dots$. Bổ sung cả hai danh sách bằng các đường đi hằng. Vì $\sum_i \ell_{j,i} \le K'$, ta có $\ell_{j,i} \le \frac{K'}{i}$.

Tham số hóa mỗi đường đi trên $[0, 1]$ với tốc độ hằng. Mọi ánh xạ này có hằng số Lipschitz $K'$ và có giá trị trong cùng một hình cầu. Theo @thm:asc-arzela-ascoli và một dãy đường chéo, ta có thể giả sử rằng với mỗi $i$, các ánh xạ $\gamma_{j,i}$ hội tụ đều tới một ánh xạ Lipschitz $\gamma_i$. Ta có thể giả sử điều tương tự với từng đường đi trong các đường đi còn lại. Hội tụ đều với một hằng số Lipschitz chung cho hội tụ yếu của các ảnh của $[\![0, 1]\!]$. Theo @eq:curr-homotopy và @eq:curr-affine-homotopy, hiệu là biên của một dòng có khối lượng không quá $K' \sup |\gamma_{j,i} - \gamma_i|$, cộng với hai đoạn thẳng ngắn ở hai đầu.

3. Cho $\gamma$ là một đường đi kín có độ dài $\ell$ qua điểm $x_0$, và cho $L_\omega$ là một hằng số Lipschitz của $\omega$. Một dạng có hệ số hằng là vi phân của một hàm, nên nó có tích phân $0$ dọc theo $\gamma$. Trừ đi dạng hằng $\omega(x_0)$:
$$ \Big| \int_\gamma \omega \Big| = \Big| \int_\gamma \big( \omega - \omega(x_0) \big) \Big| \le L_\omega \, \ell^2 . $$
Vậy các đường đi kín với $i > N$ đóng góp không quá
$$ L_\omega \sum_{i > N} \ell_{j,i}^2 \le L_\omega \, \ell_{j,N+1} \, K' \le \frac{L_\omega K'^2}{N + 1} $$
với mỗi $j$. Độ dài của $\gamma_i$ không quá $\liminf_j \ell_{j,i}$. Theo bổ đề Fatou cho các tổng, $\sum_i \operatorname{length}(\gamma_i) \le K'$, và cùng cận đó đúng với phần đuôi của các giới hạn.

*Kết thúc.* Gọi $T'$ là tổng của các giới hạn của không quá $\frac12 K'$ đường đi và của mọi $[\![\gamma_i]\!] = \gamma_{i\#} [\![0, 1]\!]$. Tổng này hội tụ theo khối lượng. Theo phần 3, các giới hạn khi $j \to \infty$ và $N \to \infty$ đổi chỗ được cho nhau, nên $P_j \to T'$ và $T = T'$. Mỗi số hạng là khả trường theo @prop:curr-rectifiable-image, nên $T$ khả trường. Các $\gamma_i$ kín, nên $\partial T$ là tổng của hữu hạn đầu mút của các đường đi còn lại, có kèm dấu. Vậy $T$ là dòng nguyên.

Các đường đi kín nhỏ chỉ có thể tan ra nếu số lượng và tổng độ dài của chúng vẫn lớn. Nhưng một đường đi kín có độ dài $\ell$ chỉ được tính với $\ell^2$, và đây là lý do khiến chúng biến mất trong giới hạn.
:::

::: solution exr:fefl-two-fillings
1. Gọi $A$ là tập các $t \in (0, h)$ với $\langle T, x_3, t \rangle = 0$, và giả sử $A$ không phải là tập có độ đo không. Khi đó có một $t \in A$ mà với nó $T_1 = T \llcorner \{x_3 \le t\}$ là chuẩn tắc. Biên của nó là $(\partial T) \llcorner \{x_3 \le t\}$, đường tròn dưới cùng với dấu của nó. Vậy $T - T_1$ lấp đường tròn trên. Theo dạng định cỡ $\pm dx^1 \wedge dx^2$, một phần lấp của một đường tròn đơn vị trong một mặt phẳng nằm ngang có khối lượng ít nhất là $\pi$. Vậy $\mathbf{M}(T) = \mathbf{M}(T_1) + \mathbf{M}(T - T_1) \ge 2 \pi$, mâu thuẫn.

2. Đặt $T_s = T \llcorner \{ |x_3 - \frac h2| < s \}$ với $0 < s < \frac h2$, và gọi $\ell(s)$ là tổng khối lượng của các lát cắt tại $\frac h2 + s$ và $\frac h2 - s$. Với hầu hết mọi $s$, các lát cắt này là các dòng nguyên có số chiều $1$ và $\partial T_s$ là hiệu của chúng. Chúng là các chu trình, vì $\partial T$ sống trong các mặt phẳng $x_3 = 0$ và $x_3 = h$. Theo @thm:fefl-isoperimetric, chúng có các phần lấp với tổng khối lượng không quá $c^2 \ell(s)^2$. Nếu ta thay $T_s$ bằng hiệu của các phần lấp này, ta được một phần lấp khác của $S_h$. Vì $T$ có khối lượng nhỏ nhất,
$$ g(s) \le c^2 \, \ell(s)^2 . $$
Theo @thm:curr-slicing, $\ell(s) \le g'(s)$ với hầu hết mọi $s$. Theo phần 1, $\ell > 0$ hầu khắp nơi, nên $g(s) \ge \int_0^s \ell > 0$ với $s > 0$. Vậy $\frac{g'}{\sqrt g} \ge \frac1c$, nghĩa là $(\sqrt g)' \ge \frac{1}{2c}$ hầu khắp nơi. Hàm $\sqrt g$ tăng, nên nó tăng thêm ít nhất bằng tích phân của đạo hàm của nó. Do đó $\sqrt{g(s)} \ge \frac{s}{2c}$, và $\delta = \frac{1}{4c^2}$.

3. Gọi $H$ là tập các $h > 0$ mà với chúng hai hình tròn, có khối lượng $2\pi$, cực tiểu hóa khối lượng.

*Tập $H$ khác rỗng, và nó bị chặn dưới bởi $1$.* Với $h < 1$, hình trụ có diện tích $2 \pi h < 2 \pi$, nên $h \notin H$. Cho $h \notin H$. Theo @thm:fefl-plateau, có một phần lấp $T$ có khối lượng nhỏ nhất, và $\mathbf{M}(T) < 2\pi$. Theo phần 2 với $s \to \frac h2$, ta được $\frac{\delta h^2}{4} \le 2 \pi$. Vậy mỗi $h > \sqrt{8 \pi / \delta}$ thuộc $H$.

*Tập $H$ có phần tử nhỏ nhất.* Cho $h_j \in H$ và $h_j \to h > 0$. Hai hình tròn ứng với $h_j$ hội tụ yếu tới hai hình tròn ứng với $h$. Theo @cor:fefl-limits, chúng cực tiểu hóa khối lượng, nên $h \in H$. Vậy $H$ đóng trong $(0, \infty)$, và nó có phần tử nhỏ nhất $h_0 \ge 1$.

*Hai phần lấp.* Lấy $h_j < h_0$ với $h_j \to h_0$, và cho $T_j$ là các phần lấp cực tiểu hóa khối lượng của $S_{h_j}$. Vì $h_j \notin H$, $\mathbf{M}(T_j) < 2\pi$. Các giá nằm trong bao lồi của các đường tròn, nên trong cùng một hình cầu. Theo @thm:fefl-compactness, một dãy con hội tụ tới một dòng nguyên $T$ với $\partial T = S_{h_0}$. Theo @cor:fefl-limits, nó cực tiểu hóa khối lượng, và $\mathbf{M}(T_j) \to \mathbf{M}(T)$. Vì $h_0 \in H$, $\mathbf{M}(T) = 2\pi$.

Gọi $A$ là tập đóng $\{ |x_3 - \frac{h_0}{2}| \le \frac{h_0}{4} \}$ trong hình cầu này. Với $j$ lớn, nó chứa phần của $\operatorname{supp} T_j$ có $|x_3 - \frac{h_j}{2}| < \frac{h_0}{8}$. Vậy $\lVert T_j \rVert(A) \ge \frac{\delta h_0^2}{64}$ theo phần 2. Theo @exr:curr-semicontinuity, $\lVert T_j \rVert \to \lVert T \rVert$ yếu-sao, và phần 2 của @prop:hcov-weak-limits cho
$$ \lVert T \rVert(A) \ge \limsup_j \lVert T_j \rVert(A) \ge \frac{\delta h_0^2}{64} > 0 . $$
Hai hình tròn không có khối lượng trong $A$. Vậy $T$ là một phần lấp thứ hai của $S_{h_0}$ có khối lượng nhỏ nhất $2 \pi$.
:::

::: solution exr:fefl-lean
Mathlib định nghĩa `IsTotallyUnimodular` bằng các cách chọn đơn ánh các hàng và các cột, và `isTotallyUnimodular_iff_fintype` bỏ được từ đơn ánh. Bổ đề `fromRows_one_isTotallyUnimodular_iff` nói rằng có thể thêm các hàng của ma trận đơn vị. Một phần tử của ma trận phụ hợp là một định thức của những hàng như vậy, nên nó là $0$ hoặc $\pm 1$. Định thức của $A$ là $\pm 1$, và nghịch đảo của nó cũng vậy.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.TotallyUnimodular
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

open Matrix

/-- An entry of the adjugate is a minor of `A` with the rows of `1` added. -/
theorem adjugate_mem {n : Type*} [Fintype n] [DecidableEq n]
    {A : Matrix n n ℤ} (hA : A.IsTotallyUnimodular) (i j : n) :
    A.adjugate i j ∈ Set.range SignType.cast := by
  have hB := (fromRows_one_isTotallyUnimodular_iff A).mpr hA
  have h : A.updateRow j (Pi.single i 1) =
      (fromRows A (1 : Matrix n n ℤ)).submatrix
        (fun k => if k = j then Sum.inr i else Sum.inl k) id := by
    ext k l
    by_cases hk : k = j
    · have h1 : (1 : Matrix n n ℤ) i l = if i = l then 1 else 0 :=
        Matrix.one_apply
      simp [hk, h1, Pi.single_apply, eq_comm]
    · simp [hk]
  rw [adjugate_apply, h]
  exact (isTotallyUnimodular_iff_fintype _).mp hB n _ _

theorem inv_entries {n : Type*} [Fintype n] [DecidableEq n]
    {A : Matrix n n ℤ} (hA : A.IsTotallyUnimodular) (hd : A.det ≠ 0)
    (i j : n) : A⁻¹ i j = 0 ∨ A⁻¹ i j = 1 ∨ A⁻¹ i j = -1 := by
  obtain ⟨s, hs⟩ := (isTotallyUnimodular_iff_fintype A).mp hA n id id
  obtain ⟨t, ht⟩ := adjugate_mem hA i j
  rw [submatrix_id_id] at hs
  have hu : A.det = 1 ∨ A.det = -1 := by
    rw [← hs] at hd ⊢
    cases s <;> simp at hd ⊢
  have h1 : Ring.inverse A.det * A.det = 1 :=
    Ring.inverse_mul_cancel _ (Int.isUnit_iff.mpr hu)
  have h2 : Ring.inverse A.det = 1 ∨ Ring.inverse A.det = -1 := by
    generalize Ring.inverse A.det = r at h1 ⊢
    rcases hu with h | h <;> rw [h] at h1 <;> omega
  have h3 : A⁻¹ i j = Ring.inverse A.det * A.adjugate i j := by
    rw [inv_def]
    rfl
  rw [h3, ← ht]
  rcases h2 with h | h <;> rw [h] <;> cases t <;> simp
```
:::

::: solution exr:fefl-lagrangian
Cho $v_1, \dots, v_m$ trực chuẩn trong $\mathbb{R}^{2m}$, và gọi $A$ là ma trận phức $m \times m$ có các cột này. Khi đó $\langle dz_1 \wedge \dots \wedge dz_m, v_1 \wedge \dots \wedge v_m \rangle = \det A$, nên $\langle \phi, v_1 \wedge \dots \wedge v_m \rangle = \operatorname{Re} \det A$.

*Dạng định cỡ.* Áp dụng quá trình Gram-Schmidt trên $\mathbb{C}$ cho các cột. Quá trình này trừ khỏi mỗi cột một tổ hợp của các cột trước, và điều đó không làm thay đổi định thức. Các cột mới $w_j$ trực giao đối với tích trong Hermite, với $|w_j| \le |v_j| = 1$. Ma trận $W$ có các cột này thỏa mãn $|\det W|^2 = \det(W^* W) = \prod_j |w_j|^2$. Vậy $|\det A| = \prod_j |w_j| \le 1$, và $\operatorname{Re} \det A \le 1$. Dạng $\phi$ có hệ số hằng, nên nó đóng.

*Dấu bằng.* Cho $\operatorname{Re} \det A = 1$. Vì $|\det A| \le 1$, ta có $\det A = 1$, và mọi $|w_j| = 1 = |v_j|$. Cột $v_j$ là tổng của $w_j$ và của một vectơ trực giao, nên $w_j = v_j$. Do đó các $v_j$ trực chuẩn đối với tích trong Hermite. Vậy $A$ unita với $\det A = 1$, và $V = A(\mathbb{R}^m)$ với định hướng của $Ae_1, \dots, Ae_m$.

Ngược lại, cho $U$ unita với $\det U = 1$ và $V = U(\mathbb{R}^m)$. Tích vô hướng thực là phần thực của tích trong Hermite. Vậy các cột của $U$ là một cơ sở trực chuẩn của $V$, và giá trị của $\phi$ là $\operatorname{Re} \det U = 1$.

Các dòng được định cỡ bởi $\phi$ được gọi là *Lagrange đặc biệt* (special Lagrangian). Harvey và Lawson đưa ra chúng trong [@harveylawson1982].
:::
