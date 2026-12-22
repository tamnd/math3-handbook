---
title: "Từ một tỉ lệ đến mọi tỉ lệ"
source: content/N11-elliptic-equations/10-krylov-safonov/05-eks-covering.md
source_hash: "7a70fb6e"
translator: agent
reviewed_by: ""
---

## Một bổ đề phủ

Ước lượng độ đo xét một hình lập phương và một độ cao. Ta muốn dùng nó trên các hình lập phương nhỏ và với các độ cao $M$, $M^2$, $M^3$, v.v. Một bổ đề về tập hợp ghép các hình lập phương nhỏ lại với nhau.

Chia $Q_1$ thành $2^n$ hình lập phương bằng nhau, chia mỗi hình trong số đó thành $2^n$ hình lập phương bằng nhau, và cứ tiếp tục như thế. Tất cả các hình lập phương xuất hiện, kể cả $Q_1$, là các *hình lập phương nhị phân* của $Q_1$. Mỗi hình lập phương nhị phân $Q \ne Q_1$ được cắt ra từ một hình lập phương có cạnh dài gấp đôi, gọi là *hình lập phương mẹ* của nó.

::: lemma lem:eks-covering (Phủ bằng các hình lập phương mẹ)
Giả sử $E \subset G \subset Q_1$ đo được, $0 < \delta < 1$ và $|E| \le \delta$. Giả sử với mỗi hình lập phương nhị phân $Q \ne Q_1$ thỏa mãn $|E \cap Q| > \delta \, |Q|$, hình lập phương mẹ của $Q$ nằm trong $G$. Khi đó $|E| \le \delta \, |G|$.
:::

::: proof
Lấy các hình lập phương dừng của @lem:ecz-stopping-cubes cho hàm $\mathbf{1}_E$ trên $Q_1$ và độ cao $\delta \ge |E|$. Theo cách xây dựng trong chứng minh của bổ đề đó, chúng là các hình lập phương nhị phân $Q_1', Q_2', \dots$ không có điểm trong chung, và mỗi hình được cắt ra từ một hình lập phương có trung bình không vượt quá $\delta$. Trong mỗi hình ta có $|E \cap Q_k'| > \delta \, |Q_k'|$, và $\mathbf{1}_E \le \delta < 1$ hầu khắp nơi bên ngoài các hình đó. Vậy hầu hết các điểm của $E$ thuộc một trong các hình lập phương này. Không hình nào là $Q_1$, vì $|E| \le \delta$. Do đó mỗi hình có một hình lập phương mẹ $P_k$. Theo giả thiết, $P_k \subset G$. Hình lập phương $P_k$ đã bị cắt, nên trung bình của $\mathbf{1}_E$ trên nó không lớn hơn $\delta$: $|E \cap P_k| \le \delta \, |P_k|$.

Hai hình trong các $P_k$ có thể bằng nhau, hoặc hình này có thể nằm trong hình kia. Chỉ giữ lại những hình không nằm trong hình nào lớn hơn, mỗi hình một lần. Chúng không có điểm trong chung, và chúng vẫn phủ hầu hết $E$. Vậy
$$ |E| \le \sum_P |E \cap P| \le \delta \sum_P |P| \le \delta \, |G| . $$
:::

@fig:eks-covering cho thấy các hình lập phương và các hình lập phương mẹ của chúng với một tập $E$ gồm ba phần.

::: figure fig:eks-covering {fig=n11-eks-covering width=0.9}
Bổ đề phủ với $\delta = \frac12$. (a) Tập $E$ trong hình vuông đơn vị. (b) Các hình vuông nhị phân lớn nhất mà $E$ chiếm hơn một nửa, có đường viền, và hợp $G$ của các hình vuông mẹ của chúng, tô nhạt. Bổ đề nói rằng $|E| \le \frac12 |G|$.
:::

Từ thông tin về các hình lập phương gần đầy, bổ đề này cho một kết quả mạnh hơn về toàn bộ tập $E$. Nếu tập $E$ chiếm phần lớn $Q$, thì toàn bộ hình lập phương mẹ nằm trong tập lớn hơn $G$. Vì thế $G$ lớn hơn $E$ theo một thừa số cố định.

## Sự giảm của các giá trị lớn

::: theorem thm:eks-weak-harnack (Bất đẳng thức Harnack yếu)
Có các hằng số phổ dụng $\varepsilon \in (0, 1)$ và $C$ với tính chất sau. Giả sử $R > 0$ và $Q_{4 \sqrt n R}(x_0) \subset U$. Giả sử $u \in W^{2,n}_{\mathrm{loc}}(U)$ thỏa mãn $u \ge 0$ và $-A : D^2 u \ge f$ hầu khắp nơi trong $Q_{4 \sqrt n R}(x_0)$, với $f_- \in L^n(Q_{4 \sqrt n R}(x_0))$. Đặt
$$ N = \min_{Q_{3R}(x_0)} u + R \, \lVert f_- \rVert_{L^n(Q_{4 \sqrt n R}(x_0))} . $$ {#eq:eks-n}
Khi đó với mọi $t > 0$
$$ |\{ x \in Q_R(x_0) : u(x) > t \}| \le C \, |Q_R| \, \Big( \frac Nt \Big)^\varepsilon . $$ {#eq:eks-decay}
:::

::: proof
*Trường hợp chuẩn hóa.* Trước hết giả sử $x_0 = 0$, $R = 1$, $\min_{Q_3} u \le 1$ và $\lVert f_- \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0$, như trong @lem:eks-measure. Ta chứng minh bằng quy nạp rằng
$$ |\{ x \in Q_1 : u(x) > M^k \}| \le (1 - \mu)^k \qquad (k = 1, 2, \dots) . $$ {#eq:eks-induction}
Với $k = 1$, điều này suy ra từ @eq:eks-measure. Lấy $k \ge 2$, và giả sử bất đẳng thức đúng với $k - 1$. Ta dùng @lem:eks-covering với
$$ E = \{ x \in Q_1 : u > M^k \} , \qquad G = \{ x \in Q_1 : u > M^{k-1} \} , \qquad \delta = 1 - \mu . $$
Ta có $E \subset G$ và $|E| \le |\{ x \in Q_1 : u > M \}| \le \delta$.

Lấy một hình lập phương nhị phân $Q = Q_{2^{-i}}(y_0)$ với $i \ge 1$ và $|E \cap Q| > \delta |Q|$, và gọi $P$ là hình lập phương mẹ của nó. Tạm giả sử $P$ không nằm trong $G$, nên $u(z) \le M^{k-1}$ tại một điểm $z \in P$. Ta nhìn $Q$ qua kính lúp. Đặt
$$ v(y) = M^{-(k-1)} \, u(y_0 + 2^{-i} y) . $$ {#eq:eks-rescaled}
Ánh xạ $y \mapsto y_0 + 2^{-i} y$ biến $Q_1$ thành $Q$. Nó biến $Q_3$ thành một hình lập phương chứa $P$, nên $\min_{Q_3} v \le 1$. Nó đưa $Q_{4 \sqrt n}$ vào trong $Q_{4 \sqrt n}$, vì $\frac12 + 2^{-i} \cdot 2 \sqrt n \le \frac12 + \sqrt n \le 2 \sqrt n$. Vậy $v$ xác định và không âm ở đó. Ma trận của $v$ là $A(y_0 + 2^{-i} y)$, với cùng các cận, và vế phải của $v$ là $\tilde f(y) = 2^{-2i} M^{-(k-1)} f(y_0 + 2^{-i} y)$. Nhờ phép đổi biến ta được
$$ \lVert \tilde f_- \rVert_{L^n(Q_{4 \sqrt n})} \le 2^{-2i} \, 2^i \, M^{-(k-1)} \lVert f_- \rVert_{L^n(Q_{4 \sqrt n})} \le \varepsilon_0 . $$ {#eq:eks-rescaled-norm}
Vậy @lem:eks-measure áp dụng được cho $v$, và $|\{ y \in Q_1 : v \ge M \}| \le 1 - \mu$. Theo các biến cũ, $|\{ x \in Q : u > M^k \}| \le \delta |Q|$. Điều này mâu thuẫn với cách chọn $Q$, nên $P \subset G$. Từ bổ đề ta được $|E| \le \delta |G| \le (1 - \mu)^k$.

*Một lũy thừa.* Đặt $\varepsilon = - \frac{\log(1 - \mu)}{\log M}$, nên $M^{-\varepsilon} = 1 - \mu$. Ta có $0 < \varepsilon \le 1$, vì $\mu \le \frac12$ và $M \ge 2$. Với $s \ge 1$, lấy $k \ge 0$ sao cho $M^k \le s < M^{k+1}$. Khi đó
$$ |\{ x \in Q_1 : u > s \}| \le (1 - \mu)^k = \frac{M^{-\varepsilon (k+1)}}{1 - \mu} \le 2 s^{-\varepsilon} . $$ {#eq:eks-decay-one}
Với $s < 1$, vế phải lớn hơn $1 = |Q_1|$, nên @eq:eks-decay-one đúng với mọi $s > 0$.

*Trường hợp tổng quát.* Giả sử $N > 0$, và đặt $N' = (1 + \frac{1}{\varepsilon_0}) N$. Hàm $v(y) = \frac{1}{N'} u(x_0 + Ry)$ thỏa mãn $\min_{Q_3} v \le 1$. Vế phải của $v$ là $\frac{R^2}{N'} f(x_0 + Ry)$, và phần âm của nó có chuẩn $\frac{R}{N'} \lVert f_- \rVert_{L^n(Q_{4 \sqrt n R}(x_0))} \le \varepsilon_0$. Vậy @eq:eks-decay-one đúng với $v$. Với $t = N' s$, đó là @eq:eks-decay với $C = 2 (1 + \frac{1}{\varepsilon_0})^\varepsilon$. Nếu $N = 0$, dùng cùng lập luận với một số $N > 0$ bất kỳ, rồi cho nó tiến tới $0$.
:::

Trong định lý, ta có thể lấy $\varepsilon$ nhỏ hơn, vì với $N > t$ cận này là hiển nhiên. Vậy $\varepsilon < 1$ không phải là một hạn chế. Chứng minh cũng cho thấy vì sao số mũ $n$ là đúng đối với $f$ ở đây: theo @eq:eks-rescaled-norm, chuẩn của $f$ trong $L^n$ nhỏ đi trên các hình lập phương nhỏ, theo thừa số $2^{-i}$. Phép thay đổi tỉ lệ không làm hỏng điều gì.

Tên gọi này đến từ dạng sau. Bất đẳng thức Harnack chặn $\sup u$ theo $\inf u$. Với một nghiệm trên, ta chỉ được trung bình của một lũy thừa nhỏ. Theo công thức bánh nhiều tầng (@prop:fub-layer-cake), áp dụng cho $u^q$ với $q = \frac\varepsilon2$, và với $|\{ u > t \}| \le |Q_R|$ khi $t \le N$, ta có
$$ \frac{1}{|Q_R|} \int_{Q_R(x_0)} u^q \, dx \le N^q + C \int_N^\infty q \, t^{q-1} \Big( \frac Nt \Big)^{2q} dt = (1 + C) \, N^q . $$ {#eq:eks-mean}

::: example ex:eks-tiny (Độ lớn của các hằng số)
Lấy $n = 2$ và $a_0 = a_1 = 1$. Khi đó $\alpha = 2$, $K = 20.57$ và $M = 985$. Tại $0$ ta có $-\Delta \varphi = 63195$, và đó là $C_\varphi$. Với $C_* = \frac{4 \sqrt2}{2 \sqrt\pi} = 1.596$, chứng minh cho $\mu = (2 \cdot 1.596 \cdot 63195)^{-2} = 2.46 \cdot 10^{-11}$ và $\varepsilon = 3.6 \cdot 10^{-12}$. Với $-\Delta$ và $f = 0$, một dãy các giá trị trung bình nối tiếp nhau cho $\varepsilon = 1$. Vậy chứng minh chỉ cho thấy $\varepsilon$ dương, không hơn.
:::

::: example ex:eks-decay (Số mũ phải nhỏ)
Số $\varepsilon$ nhỏ không chỉ là một điểm yếu của chứng minh. Lấy $n \ge 2$, và lấy $A(x)$ có giá trị riêng $a_0$ theo hướng của $x$ và $a_1$ theo các hướng trực giao. Đặt $q = (n - 1) \frac{a_1}{a_0} - 1$, giả sử $q > 0$, và đặt $u(x) = (|x|^2 + \delta^2)^{-q/2}$ với $\delta > 0$. Từ các đạo hàm cấp hai của $u$ ta được
$$ A : D^2 u = q \, (|x|^2 + \delta^2)^{-\frac q2 - 2} \big( (q + 2) a_0 |x|^2 - (a_0 + (n - 1) a_1) (|x|^2 + \delta^2) \big) . $$
Vì $(q + 2) a_0 = a_0 + (n-1) a_1$, biểu thức này âm. Vậy $u$ là một nghiệm trên dương, và $\min_{Q_3} u \le (\frac{9n}{4})^{-q/2}$ với mọi $\delta$. Nhưng khi $\delta \to 0$ và $t$ lớn, tập $\{ u > t \}$ tiến tới một hình cầu bán kính $t^{-1/q}$, có độ đo $\omega_n \, t^{-n/q}$. Vậy @eq:eks-decay chỉ có thể đúng với $\varepsilon \le \frac nq$, và cận này tiến tới $0$ khi $\frac{a_1}{a_0} \to \infty$. @fig:eks-decay cho thấy ba trường hợp.
:::

::: figure fig:eks-decay {fig=n11-eks-decay width=0.8}
Độ đo của $\{ u > t \} \cap Q_1$ theo $t$ với các hàm của @ex:eks-decay trong mặt phẳng, với $a_0 = 1$, $a_1 = k$ và $\delta = 0.001$. Trên các thang lôgarit, các hệ số góc là $-\frac{2}{k-1}$: $-2$ với $k = 2$, $-1$ với $k = 3$ và $-\frac12$ với $k = 5$.
:::

::: check chk:eks-covering
1. Trong @lem:eks-covering, lấy $\delta = \frac12$ và $E = [0, \frac14]$, với số chiều $1$ và $[0, 1]$ thay cho $Q_1$. Tập $G$ nhỏ nhất được phép là tập nào?
2. Vì sao chứng minh của @thm:eks-weak-harnack cần @lem:eks-measure cho mọi ma trận có cùng các cận, chứ không chỉ cho $A$ đã cho?
3. Giả sử $u \ge 0$ với $-A : D^2 u \ge 0$ trong $Q_{4 \sqrt n}$ và $u(x) = 0$ tại một điểm $x \in Q_3$. @thm:eks-weak-harnack nói gì về $u$ trong $Q_1$?
:::
