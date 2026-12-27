---
title: "Lời giải"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/solutions.md
source_hash: "1ebac11f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:genf-opening
1. Phép trượt thứ nhất dời $(x, y)$ đi $(a\sin 2\pi y, 0)$. Tích phân của $\sin 2\pi y$ trên một chu kỳ bằng $0$, nên trung bình là $(0, 0)$. Với phép tịnh tiến, trung bình là $(\frac13, 0)$.
2. Một điểm là bất động khi và chỉ khi $a\sin 2\pi y$ là một số nguyên. Với $a = \frac12$ điều này có nghĩa là $\sin 2\pi y = 0$, nên các điểm bất động là các đường tròn $y = 0$ và $y = \frac12$. Với $a = 1$ các đường tròn $y = \frac14$ và $y = \frac34$ cũng bất động. Trên hai đường tròn đầu, các điểm không di chuyển trong mặt phẳng. Trên hai đường tròn kia chúng di chuyển đi $\pm1$, nên các đường của chúng trong mặt phẳng không đóng.
3. Ta có $\partial_yV = a\sin 2\pi y$ và $\partial_{x'}V = b\sin 2\pi x'$. Vậy $x_1 - x = \partial_yV(x_1, y)$ và $y_1 - y = -\partial_{x'}V(x_1, y)$ là hai phương trình của @eq:genf-two-shears.
:::

::: answer chk:genf-arnold
1. Theo @thm:cup-kunneth các số Betti là các hệ số của tích $(1 + t^2)(1 + t)^2$, và tổng của chúng là $2 \cdot 4 = 8$. Tích của lớp của mặt cầu và hai lớp của các đường tròn là một lớp khác không, nên độ dài cup ít nhất là $3$. Bốn lớp có bậc dương với tích có bậc nhiều nhất là $4$ đều phải có bậc $1$. Nhưng các lớp bậc $1$ đến từ $T^2$, ở đó mọi tích của ba lớp như vậy đều bằng không. Vậy độ dài cup là $3$. Dạng (a) đòi hỏi $4$ điểm bất động và (b) đòi hỏi $8$.
2. Với ánh xạ đồng nhất, $d\varphi_z - 1 = 0$, nên mỗi điểm bất động đều suy biến nếu $\dim M > 0$. Định lý cần các điểm bất động không suy biến.
3. Lấy dòng của $\frac1{2\pi}\sin 2\pi y$ tại thời điểm $1$, tức là $(x, y) \mapsto (x + \cos 2\pi y, y)$. Điểm $(0, 0)$ đi một lần quanh mặt xuyến và là bất động. Quỹ đạo của nó không co rút được, vì phép nâng của nó lên mặt phẳng kết thúc tại $(1, 0)$.
:::

::: answer chk:genf-generating
1. Cho $W = -V$. Theo @eq:genf-step ta có $x - x' = \partial_yW(x', y)$ và $y - y' = -\partial_xW(x', y)$. Ánh xạ $\Phi^{-1}$ đưa $(x', y')$ đến $(x, y)$. Vậy đối với $\Phi^{-1}$ biến $x'$ là vị trí cũ, và $y$ là động lượng mới.
2. Trong phần 1, số hạng $-\langle y_{j + 1}, x_{j + 1} \rangle$ với $j = N - 1$ là $-\langle y_0, x_0 \rangle$, và điều này cần $z_N = z_0$. Trong phần 4, tổng của mọi hiệu $x_{j + 1} - x_j$ bằng $0$. Điều này cho $Q$, và nó cũng làm cho $\mathcal{A}$ trở thành một hàm trên $X_N$.
3. Ta được $\mathcal{A} = \langle y_0, x_1 - x_0 \rangle + \langle y_1, x_0 - x_1 \rangle = \langle y_0 - y_1, x_1 - x_0 \rangle$. Các điểm tới hạn là các đường với $z_1 = z_0$. Chúng thuộc về ánh xạ đồng nhất, mà với nó mọi điểm đều bất động.
:::

::: answer chk:genf-conley-zehnder
1. Ở đây $r = 0$, nên $w = 1$ trong $H^0(X^b, X^a)$ với $X^a = \emptyset$ khi $a < -1$. Tập $X^b$ rỗng với $b \le -1$ và khác rỗng với $b > -1$. Vậy $c(w) = -1$, giá trị nhỏ nhất. Với $-1 < b \le 1$ tập $X^b$ không chứa điểm nào có $u = 0$, nên $\alpha$ bằng $0$ trên đó. Với $b > 1$ nó chứa đường tròn $\xi = 0$, và $\alpha$ khác $0$. Vậy $c(\alpha w) = 1$.
2. Khi đó $k = 0$ và mọi điểm đều là tới hạn với cùng một giá trị. Tập $P$ phải chứa tất cả chúng, nên nó không phải là một hợp của các hình cầu, và hạn chế của $\alpha$ xuống $P = X$ khác $0$.
3. Hàm $\xi$ không phải là tổng của một dạng toàn phương không có hạt nhân và một hàm bị chặn. Với $k = 1$ một dạng như vậy là $c\xi^2$ với $c \ne 0$, và $\xi - c\xi^2$ không bị chặn.
:::

::: answer chk:genf-morse
1. Các đạo hàm cấp hai là $-4\pi^2\cos 2\pi x$ và $-4\pi^2\cos 2\pi y$. Chỉ số là $2$ tại $(0, 0)$, là $1$ tại $(\frac12, 0)$ và $(0, \frac12)$, và là $0$ tại $(\frac12, \frac12)$. Các cận với $m = 2$ là $\binom20 = 1$, $\binom21 = 2$ và $\binom22 = 1$. Số điểm tới hạn của mỗi chỉ số bằng đúng cận tương ứng.
2. Nó là khoảng $|v^-| < \rho$ cùng với hai phần của khoảng này tại nơi $|v^-| > \sqrt\varepsilon$. Trong dãy của cặp, $H^0$ của khoảng đi đơn ánh vào $H^0$ của hai phần, nhóm này có số chiều $2$. Đối hạt nhân có số chiều $1$, và nó là $H^1$ của cặp. Mọi nhóm khác của cặp đều bằng $0$.
3. Mọi điểm bất động của nó đều suy biến.
:::

::: answer chk:genf-examples
1. Mỗi thừa số trong ba thừa số đổi dấu dưới $(x, y) \mapsto (-x, -y)$. Vậy ánh xạ này đổi chỗ điểm cực đại và điểm cực tiểu, và các giá trị của chúng có dấu ngược nhau.
2. Ánh xạ là $(x, y) \mapsto (x + c\cos 2\pi y, y)$. Với một điểm như vậy, $c\cos 2\pi y \ne 0$ phải là một số nguyên. Nó tồn tại khi và chỉ khi $c \ge 1$.
3. Tổng và tổng đan dấu của các số nguyên khác nhau một số chẵn. Chỉ số và tổng đan dấu được định nghĩa cho các điểm không suy biến, còn $(0, 0)$ là suy biến.
:::

::: answer chk:genf-zero-section
1. $\mathcal{A}_0 = -V(x_1, 0) + y_1(x_2 - x_1) - V(x_2, y_1)$ với các biến $x_1$, $x_2$ và $y_1$.
2. Ảnh của $O$ là đường tròn $y = 1$. Nó không gặp $O$, mà theo @thm:genf-zero-section thì nó phải gặp.
3. Với $|y|$ trong miền không có phép cắt, dòng là $x' = 0$, $y' = -\partial_xS$. Vậy $\varphi(O)$ là đồ thị của $-dS$, và nó gặp $O$ tại các điểm tới hạn của $S$.
:::

::: answer chk:genf-next
1. Hàng thứ nhất, trong đó không gian các vòng thay cho các đường gãy. Một vòng không có góc. Tác dụng của nó được định nghĩa bằng chính $H_t$, nên không cần các hàm sinh của các bước nhỏ.
2. Phân thớ tiếp xúc của $T^{2n}$ là tầm thường, nên lớp Chern thứ nhất của nó bằng $0$. Nhưng $[\omega] \ne 0$, vì tích phân của $\omega^n$ khác $0$. Vậy $[\omega]$ không phải là một bội của lớp Chern.
3. Cho $P = T^{2n} \times T^{2n}$ và cho $L$ là đường chéo. Nó là một đa tạp con Lagrange. Ta có $\pi_2(P) = 0$, và $\pi_1(L) \to \pi_1(P)$ là đơn ánh, nên $\pi_2(P, L) = 0$ theo dãy khớp của cặp. Ánh xạ $\mathrm{id} \times \varphi$ là dòng của $-H_t$ trên thừa số thứ hai. Ảnh của $L$ là đồ thị của $\varphi$, và nó hoành với $L$ khi và chỉ khi $d\varphi_z - 1$ khả nghịch tại mỗi điểm bất động. Vậy ta được $4^n$ điểm bất động, như trong @thm:genf-nondegenerate-torus. Định lý của chương này nói nhiều hơn, vì nó chỉ đếm các điểm co rút được và chỉ cần giả thiết của nó cho các điểm này.
:::

::: answer chk:genf-link-dynamics
1. Ta có $\mathcal{H}(x_0) = \frac{\kappa}{2\pi}\cos 2\pi x_0$. Các điểm tới hạn là $x_0 = 0$ và $x_0 = \frac12$ theo modulo $1$. Theo @eq:genf-twist, $y = \frac1\tau(x' - x) = 0$. Vậy các điểm bất động là $(0, 0)$ và $(\frac12, 0)$.
2. Ánh xạ có định thức $1$, và nó giữ các đường thẳng $y = 0$ và $y = 1$. Phép nâng $(x + y - \frac12, y)$ dời đường thứ nhất đi $-\frac12$ và đường thứ hai đi $\frac12$. Các điểm bất động của nó là mọi điểm với $y = \frac12$.
3. Mỗi phép nâng dời cả hai đường thẳng đi cùng một số $\frac13 + k$, tức là theo cùng một hướng.
:::

## Bài tập

::: solution exr:genf-shear
Trong mặt phẳng, độ dịch chuyển là $(a\sin 2\pi y, 0)$. Các điểm bất động co rút được có độ dịch chuyển $0$ (@prop:genf-lift), nên chúng là các điểm của các đường tròn $y = 0$ và $y = \frac12$. Mọi điểm bất động là các điểm mà tại đó $a\sin 2\pi y$ là một số nguyên. Với $a < 1$ đó cũng là hai đường tròn này. Với mỗi số nguyên $k$ mà $0 < |k| < a$ có thêm hai đường tròn, và với $|k| = a$ có thêm một.

Ma trận $d\varphi - 1$ có nhiều nhất một phần tử khác không, đó là $2\pi a\cos 2\pi y$ ở góc trên bên phải. Nó không khả nghịch, nên không điểm bất động nào là không suy biến, và $\varphi$ là suy biến.
:::

::: solution exr:genf-circle
Đường tròn là compact, nên $f$ có một giá trị lớn nhất và một giá trị nhỏ nhất. Nếu chúng đạt được tại các điểm khác nhau, thì đó là hai điểm tới hạn. Nếu không, thì $f$ là hằng và mọi điểm đều là tới hạn. Hàm $\cos 2\pi x$ có đạo hàm $-2\pi\sin 2\pi x$, và đạo hàm này bằng $0$ đúng tại $0$ và $\frac12$.
:::

::: solution exr:genf-cosines
Gradient là $-2\pi(\sin 2\pi x, \sin 2\pi y)$. Nó bằng $0$ khi và chỉ khi $x, y \in \{ 0, \frac12 \}$. Ma trận các đạo hàm cấp hai là ma trận chéo với các phần tử $-4\pi^2\cos 2\pi x$ và $-4\pi^2\cos 2\pi y$. Vậy $(0, 0)$ có chỉ số $2$ và giá trị $2$. Các điểm $(\frac12, 0)$ và $(0, \frac12)$ có chỉ số $1$ và giá trị $0$. Điểm $(\frac12, \frac12)$ có chỉ số $0$ và giá trị $-2$. Có một, hai và một điểm với các chỉ số $0$, $1$ và $2$.
:::

::: solution exr:genf-translations
Chỉ có ánh xạ đồng nhất. Cho $\tau_v(z) = z + v$. Nếu $v \notin \mathbb{Z}^{2n}$, thì $\tau_v$ không có điểm bất động trên $T^{2n}$, nên nó không thuộc $\operatorname{Ham}(T^{2n})$ theo @thm:genf-arnold-torus. Nếu $v \in \mathbb{Z}^{2n}$, thì $\tau_v$ là ánh xạ đồng nhất, dòng của $H = 0$. Đây là một chứng minh thứ hai của @thm:hflw-torus-translation.
:::

::: solution exr:genf-rotation
Cho trục là trục thứ ba, và cho $h$ là độ cao còn $\theta$ là góc. Ngoài các cực, dạng diện tích là $\pm d\theta \wedge dh$, với dấu của định hướng. Trường $2\pi\alpha\,\partial_\theta$ thỏa mãn $i_X\omega = \pm2\pi\alpha\,dh$, và điều này đúng tại các cực nhờ tính liên tục. Vậy nó là trường của hàm trơn $H = \pm2\pi\alpha h$ trên $S^2$, và $\varphi = \varphi_H$.

Ánh xạ $\varphi^k$ là phép quay theo góc $2\pi k\alpha$. Với $k \ge 1$ số $k\alpha$ không phải là số nguyên, nên $\varphi^k$ chỉ giữ cố định các cực.
:::

::: solution exr:genf-linear
Từ $x' = Ax + By$ ta được $x = A^{-1}(x' - By)$ rồi $y' = CA^{-1}x' + (D - CA^{-1}B)y$. Với một ma trận symplectic, $A^TC$ và $AB^T$ đối xứng và $A^TD - C^TB = 1$. Vậy $CA^{-1}$ và $A^{-1}B$ đối xứng. Từ $D = (A^T)^{-1}(1 + C^TB)$ và $(A^T)^{-1}C^T = (CA^{-1})^T = CA^{-1}$ ta được $D - CA^{-1}B = (A^T)^{-1}$. Cho
$$ V(x', y) = \langle x' - A^{-1}x', y \rangle + \tfrac12\langle A^{-1}By, y \rangle - \tfrac12\langle CA^{-1}x', x' \rangle . $$
Khi đó $\partial_yV = x' - A^{-1}x' + A^{-1}By = x' - x$. Ngoài ra $\partial_xV = y - (A^T)^{-1}y - CA^{-1}x' = y - y'$. Đây là @eq:genf-step.

Với $n = 1$ và $A = 0$ định thức là $-BC = 1$. Vậy các ma trận có các hàng $(0, b)$ và $(-\frac1b, d)$ với $b \ne 0$. Khi đó $x' = by$, nên $x'$ và $y$ không độc lập, và không có hàm nào của $(x', y)$.
:::

::: solution exr:genf-short-orbit
Cho $z(t)$ là phép nâng lên $\mathbb{R}^2$ của quỹ đạo của một điểm bất động. Vectơ $z(1) - z(0)$ thuộc $\mathbb{Z}^2$, và độ dài của nó nhiều nhất là độ dài của quỹ đạo, nên nhỏ hơn $1$. Vectơ nguyên duy nhất như vậy là $0$. Vậy phép nâng là đóng, và quỹ đạo co rút được.

Với phần thứ hai lấy $H = \frac1{2\pi}\sin 2\pi y$. Quỹ đạo của $(0, 0)$ là $(t, 0)$ với $0 \le t \le 1$. Nó có độ dài $1$, nó đóng trên mặt xuyến, và phép nâng của nó không đóng.
:::

::: solution exr:genf-one-step
Ở đây $x_1 = x_0$, nên $\mathcal{A}(z_0) = \langle y_0, x_0 - x_0 \rangle - V(x_0, y_0) = -V(z_0)$ trên $X_1 = T^{2n}$. Theo phần 4 của @prop:genf-generating các điểm tới hạn của $V$ là các điểm bất động của $\Phi$. Theo @ex:genf-four-numbers độ dài cup của $T^{2n}$ là $2n$. Vậy theo @rem:genf-compact hàm $V$ trên $T^{2n}$ có ít nhất $2n + 1$ điểm tới hạn.
:::

::: solution exr:genf-spheres
Cho $\sigma_i$ là kéo lùi của lớp $\ne 0$ trong $H^{d_i}(S^{d_i}; \mathbb{F}_2)$. Khi đó $\sigma_i^2 = 0$. Theo @thm:cup-kunneth, áp dụng $l - 1$ lần, $2^l$ tích $\sigma_I = \prod_{i \in I}\sigma_i$ với $I \subseteq \{ 1, \dots, l \}$ lập thành một cơ sở của đối đồng điều. Vậy tổng các số chiều là $2^l$.

Tích $\sigma_1 \cdots \sigma_l$ khác $0$, nên độ dài cup ít nhất là $l$. Mỗi lớp có bậc dương là một tổng của các tích $\sigma_I$ với $I \ne \emptyset$. Trong một tích của $l + 1$ lớp như vậy, mỗi số hạng chứa ít nhất $l + 1$ thừa số $\sigma_i$. Vậy một $\sigma_i$ nào đó xuất hiện hai lần, và số hạng bằng $0$. Do đó độ dài cup là $l$.
:::

::: solution exr:genf-least
Theo @rem:genf-compact một hàm trên $T^2$ có ít nhất $2 + 1 = 3$ điểm tới hạn, và @ex:genf-three có đúng ba. Theo phần 2 của @prop:genf-morse-inequality với $m = 2$ và $k = 0$ một hàm Morse có ít nhất $4$ điểm tới hạn. Hàm $\cos 2\pi x + \cos 2\pi y$ là một hàm Morse có đúng bốn điểm (@exr:genf-cosines).
:::

::: solution exr:genf-inverse
Cho $\varphi = \varphi_H$ và $K_t = -H_{1 - t}$. Đường cong $w(t) = \varphi_H^{1 - t}(\varphi^{-1}(z))$ bắt đầu tại $z$ và có vận tốc $-X_{H_{1 - t}}(w) = X_{K_t}(w)$. Vậy $\varphi_K = \varphi^{-1}$, và các quỹ đạo của $K$ là các quỹ đạo của $H$ theo chiều ngược lại. Dòng nâng của $K$ kết thúc ở $\tilde\varphi^{-1}$. Ánh xạ này có cùng các điểm bất động với $\tilde\varphi$. Vậy $\varphi$ và $\varphi^{-1}$ có cùng các điểm bất động co rút được.

Nếu chiều của một quỹ đạo thay đổi, thì tích phân của $\langle y, dx \rangle$ đổi dấu. Tích phân của $K_t$ dọc theo $w$ bằng số đối của tích phân của $H_t$ dọc theo quỹ đạo. Vậy tác dụng với $K$ bằng số đối của tác dụng với $H$.
:::

::: solution exr:genf-no-fixed-point
Cho $\varphi(x, y) = (x + \frac12 + \frac14\sin 2\pi y, y)$. Nó có định thức $1$, và $(x + s(\frac12 + \frac14\sin 2\pi y), y)$ với $0 \le s \le 1$ là một phép đẳng luân xuất phát từ ánh xạ đồng nhất qua các vi phôi symplectic. Độ dịch chuyển theo $x$ nằm giữa $\frac14$ và $\frac34$, nên nó không bao giờ là một số nguyên và không có điểm bất động. Ánh xạ này không phải là một phép tịnh tiến. Trung bình của độ dịch chuyển là $(\frac12, 0)$.
:::

::: solution exr:genf-arctan
Cho $E(u, \xi) = \arctan\xi$. Đạo hàm của nó theo $\xi$ là $1/(1 + \xi^2) > 0$, nên không có điểm tới hạn. Mọi đạo hàm của $1/(1 + \xi^2)$ đều bị chặn, và $|E| < \frac\pi2$.

Ở đây $E = Q + g$ với $Q = 0$, và dạng này có hạt nhân. Bước đầu tiên hỏng là phần 1 của @lem:genf-flow. Gradient tiến tới $0$ khi $|\xi| \to \infty$, nên không có cận $|\nabla E| \ge \kappa > 0$ nào trên một dải không có giá trị tới hạn. Với $a < -\frac\pi2 < b$ tập $X^a$ rỗng còn $X^b$ thì không, nhưng $-\frac\pi2$ không phải là một giá trị tới hạn. Vậy phần 1 của @lem:genf-lusternik hỏng với lớp $1$.
:::

::: solution exr:genf-periodic
Nhóm $\operatorname{Ham}(T^{2n})$ chứa $\varphi^k$ (@thm:hflw-ham-group). Vậy @thm:genf-arnold-torus và @thm:genf-nondegenerate-torus áp dụng được cho $\varphi^k$ và cho hai cận.

Một điểm được $\varphi^k$ giữ cố định có thể đã được $\varphi^d$ giữ cố định với một ước $d < k$ của $k$. Chẳng hạn cho $\varphi$ là dòng của $\varepsilon(\cos 2\pi x + \cos 2\pi y)$ trên $T^2$ tại thời điểm $1$, với $k\varepsilon < 1/\pi^2$. Khi đó $\varphi^k$ là dòng của $k\varepsilon(\cos 2\pi x + \cos 2\pi y)$ tại thời điểm $1$. Theo @sec:hflw-opening nó có đúng bốn điểm bất động, và $\varphi$ giữ cố định tất cả chúng. Vậy không điểm nào có chu kỳ nhỏ nhất $k$ nếu $k \ge 2$.
:::

::: solution exr:genf-closed-form
Cho $\chi \colon \mathbb{R}^n \to [0, 1]$ là một hàm trơn có giá compact, bằng $1$ với $|y| \le R$. Với một hàm $S$ trên $T^n$ cho $\psi_S$ là dòng của $-\chi(y)S(x)$ tại thời điểm $1$. Chừng nào $|y| \le R$, các phương trình là $x' = 0$ và $y' = dS_x$. Vậy $\psi_S(x, y) = (x, y + dS_x)$ với mọi điểm mà $|y| + \max|dS| \le R$.

Nếu $\alpha = dS$, lấy $R = \max|dS|$. Khi đó $\psi_S(O) = \Gamma_\alpha$.

Ngược lại cho $\Gamma_\alpha = \varphi(O)$ với $\varphi \in \operatorname{Ham}(T^*T^n)$. Trừ khỏi $\alpha$ dạng hằng $c = \sum_jc_j\,dx_j$ có cùng các tích phân trên $n$ vòng tọa độ. Hiệu này có tích phân $0$ trên mỗi đường cong đóng, vì mỗi đường cong như vậy đồng luân với một tích của các vòng tọa độ. Vậy theo @lem:hflw-primitive $\alpha = c + dS$ với một hàm $S$. Lấy $R = |c| + 2\max|dS|$. Ánh xạ $\psi_{-S}$ đưa điểm $(x, c + dS_x)$ đến $(x, c)$. Vậy $\psi_{-S} \circ \varphi$, một phần tử của $\operatorname{Ham}(T^*T^n)$, đưa $O$ đến đồ thị của $c$. Theo @thm:genf-zero-section đồ thị này gặp $O$, nên $c = 0$ và $\alpha = dS$.
:::

::: solution exr:genf-ergodic
*Các điểm tuần hoàn.* Khối lượng điểm tại một cực là bất biến, nên $f$ giữ cố định cực đó. Giả sử $z$ là một điểm tuần hoàn có chu kỳ nhỏ nhất $k$ và không phải là một cực. Độ đo có khối lượng $\frac1k$ tại mỗi điểm của quỹ đạo của $z$ là bất biến. Nó là ergodic, vì một tập bất biến chứa mọi điểm của quỹ đạo hoặc không chứa điểm nào. Nó không phải là diện tích, và nó không phải là khối lượng điểm tại một cực. Vậy sẽ có một độ đo ergodic thứ tư, một mâu thuẫn. Do đó các cực là các điểm tuần hoàn duy nhất, và cả hai đều bất động.

*Ánh xạ là Hamilton.* Ta co giãn dạng diện tích $\omega$ để có diện tích $1$. Như trong @exr:genf-rotation, $R_k \in \operatorname{Ham}(S^2)$. Nếu $h_k$ giữ nguyên định hướng, thì nó là một vi phôi symplectic, và $g_k = h_k \circ R_k \circ h_k^{-1}$ thuộc $\operatorname{Ham}(S^2)$ theo @thm:hflw-ham-group. Nếu $h_k$ đổi định hướng, thì thay $h_k$ bằng $h_k \circ \rho$ và $R_k$ bằng $\rho^{-1} \circ R_k \circ \rho$ với phép phản xạ $\rho$ qua một mặt phẳng chứa trục. Điều này không làm thay đổi $g_k$, và $\rho^{-1} \circ R_k \circ \rho$ lại là một phép quay.

Các ánh xạ $g_k$ hội tụ đến $f$ cùng với mọi đạo hàm. Vậy $f$ giữ nguyên $\omega$, và $\psi_k = g_k^{-1} \circ f$ hội tụ đến ánh xạ đồng nhất theo nghĩa $C^1$. Với $k$ lớn, @thm:lagr-near-identity cho một $1$-dạng đóng nhỏ $\alpha$ trên $S^2$ tương ứng với $\psi_k$. Với $0 \le s \le 1$ dạng $s\alpha$ tương ứng với một vi phôi symplectic $\psi^s$, với $\psi^0 = \mathrm{id}$ và $\psi^1 = \psi_k$, vì ta có thể lấy một hình cầu theo chuẩn $C^1$ làm tập các dạng được phép. Theo chứng minh của định lý đó, $\psi^s$ được dựng từ $s\alpha$ bằng phép hợp thành với các ánh xạ cố định và các nghịch đảo, nên nó trơn theo $s$. Cho $X_s$ là trường của nó. Dạng $i_{X_s}\omega$ là đóng. Mỗi đường cong đóng trong $S^2$ co rút được, nên dạng này có tích phân $0$ trên đường cong đó. Theo @lem:hflw-primitive có các hàm $H_s$, trơn theo $s$, với $dH_s = i_{X_s}\omega$. Vậy $\psi_k \in \operatorname{Ham}(S^2)$, và $f = g_k \circ \psi_k$ cũng thuộc $\operatorname{Ham}(S^2)$.

Vậy cận dưới là hai điểm bất động trong các dạng (a) và (b) với $S^2$ đạt được ở một ánh xạ có động lực học khác xa động lực học của một phép quay.
:::

::: solution exr:genf-compute
Chương trình tìm được bốn điểm tới hạn. Bảng cho $z_0$, giá trị của $\mathcal{A}$ và chỉ số.

| $z_0$ | $\mathcal{A}$ | chỉ số |
| --- | --- | --- |
| $(.2169, .3520)$ | $-.11479$ | $3$ |
| $(.4067, .9090)$ | $-.03147$ | $4$ |
| $(.8265, .5910)$ | $.03147$ | $4$ |
| $(.7478, .1480)$ | $.11479$ | $5$ |

Ở đây $n(N - 1) = 3$. Theo @prop:genf-morse-inequality có ít nhất $1$, $2$ và $1$ điểm với các chỉ số $3$, $4$ và $5$ nếu mọi điểm tới hạn đều không suy biến. Chương trình tìm được đúng các số này. Nó không chứng minh rằng không có điểm nào khác. Phép thử trong `examples/G16/fixedpoints` kiểm tra bảng này.
:::

::: solution exr:genf-lean
Ta tính bốn đạo hàm của tác dụng. Mỗi đạo hàm là một biểu thức tuyến tính theo các góc và các đạo hàm của $V_0$ và $V_1$. Đạo hàm là duy nhất, nên bốn điều kiện là bốn phương trình tuyến tính.

```lean
example (V₀ V₁ : ℝ → ℝ → ℝ) (x₀ y₀ x₁ y₁ a₀ b₀ a₁ b₁ : ℝ)
    (ha₀ : HasDerivAt (fun x => V₀ x y₀) a₀ x₁) (hb₀ : HasDerivAt (fun y => V₀ x₁ y) b₀ y₀)
    (ha₁ : HasDerivAt (fun x => V₁ x y₁) a₁ x₀) (hb₁ : HasDerivAt (fun y => V₁ x₀ y) b₁ y₁)
    (A : ℝ → ℝ → ℝ → ℝ → ℝ)
    (hA : A = fun x y x' y' => y * (x' - x) - V₀ x' y + (y' * (x - x') - V₁ x y')) :
    (HasDerivAt (fun x => A x y₀ x₁ y₁) 0 x₀ ∧ HasDerivAt (fun y => A x₀ y x₁ y₁) 0 y₀ ∧
      HasDerivAt (fun x => A x₀ y₀ x y₁) 0 x₁ ∧ HasDerivAt (fun y => A x₀ y₀ x₁ y) 0 y₁) ↔
    (x₁ = x₀ + b₀ ∧ y₁ = y₀ - a₀) ∧ (x₀ = x₁ + b₁ ∧ y₀ = y₁ - a₁) := by
  subst hA
  have h1 : HasDerivAt (fun x => y₀ * (x₁ - x) - V₀ x₁ y₀ + (y₁ * (x - x₁) - V₁ x y₁))
      (y₁ - y₀ - a₁) x₀ :=
    ((((hasDerivAt_id' x₀).const_sub x₁).const_mul y₀).sub_const (V₀ x₁ y₀)).add
      ((((hasDerivAt_id' x₀).sub_const x₁).const_mul y₁).sub ha₁) |>.congr_deriv (by ring)
  have h2 : HasDerivAt (fun y => y * (x₁ - x₀) - V₀ x₁ y + (y₁ * (x₀ - x₁) - V₁ x₀ y₁))
      (x₁ - x₀ - b₀) y₀ :=
    (((hasDerivAt_id' y₀).mul_const (x₁ - x₀)).sub hb₀).add_const
      (y₁ * (x₀ - x₁) - V₁ x₀ y₁) |>.congr_deriv (by ring)
  have h3 : HasDerivAt (fun x => y₀ * (x - x₀) - V₀ x y₀ + (y₁ * (x₀ - x) - V₁ x₀ y₁))
      (y₀ - y₁ - a₀) x₁ :=
    ((((hasDerivAt_id' x₁).sub_const x₀).const_mul y₀).sub ha₀).add
      ((((hasDerivAt_id' x₁).const_sub x₀).const_mul y₁).sub_const (V₁ x₀ y₁))
      |>.congr_deriv (by ring)
  have h4 : HasDerivAt (fun y => y₀ * (x₁ - x₀) - V₀ x₁ y₀ + (y * (x₀ - x₁) - V₁ x₀ y))
      (x₀ - x₁ - b₁) y₁ :=
    (((hasDerivAt_id' y₁).mul_const (x₀ - x₁)).sub hb₁).const_add
      (y₀ * (x₁ - x₀) - V₀ x₁ y₀) |>.congr_deriv (by ring)
  constructor
  · rintro ⟨k1, k2, k3, k4⟩
    have e1 := k1.unique h1
    have e2 := k2.unique h2
    have e3 := k3.unique h3
    have e4 := k4.unique h4
    exact ⟨⟨by linarith, by linarith⟩, by linarith, by linarith⟩
  · rintro ⟨⟨e1, e2⟩, e3, e4⟩
    exact ⟨h1.congr_deriv (by linarith), h2.congr_deriv (by linarith),
      h3.congr_deriv (by linarith), h4.congr_deriv (by linarith)⟩
```
:::
