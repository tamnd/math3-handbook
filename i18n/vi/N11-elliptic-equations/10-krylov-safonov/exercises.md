---
title: "Bài tập"
source: content/N11-elliptic-equations/10-krylov-safonov/exercises.md
source_hash: "67b3df74"
translator: agent
reviewed_by: ""
---

Nếu không nói gì khác, $U$ mở và bị chặn. Ma trận $A$ đối xứng và đo được với các cận $a_0$ và $a_1$. Ký hiệu $C_n$ là hằng số của @thm:eks-abp.

::: exercise exr:eks-four-dimensions {level=1}
Lấy $n = 4$ và $b = 5$ trong @prop:eks-nonuniqueness. Hãy tìm $\gamma$ và mọi $p$ với $u \in W^{2,p}(B_1)$. Số $b$ phải lớn đến mức nào để có một nghiệm thứ hai trong $W^{2,3}(B_1)$?
:::

::: exercise exr:eks-cosine {level=1}
Lấy $u = \cos x$ trên $(-3, 3)$. Hãy chứng tỏ rằng tập tiếp xúc trên là $[-y_*, y_*]$, và tìm $y_*$ với hai chữ số thập phân từ tiếp tuyến đi qua một đầu mút của đồ thị. Hãy so sánh các độ dốc tại các điểm tiếp xúc với @eq:eks-slopes.
:::

::: exercise exr:eks-means {level=1}
Lấy $M$ là một ma trận đối xứng $n \times n$ với $M \ge 0$.

1. Hãy chứng tỏ rằng $n (\det M)^{1/n} \le \operatorname{tr} M$. Khi nào hai vế bằng nhau?
2. Giả sử $M > 0$. Hãy tìm một ma trận đối xứng $A > 0$ với $\det A = 1$ và $\operatorname{tr}(AM) = n (\det M)^{1/n}$. Điều này nói gì về @eq:eks-det-trace?
:::

::: exercise exr:eks-classify {level=1}
Trong các phương trình sau đây của $u$ trên một tập mở trong $\mathbb{R}^2$, phương trình nào là phương trình eliptic phi tuyến hoàn toàn? Với phương trình nào thì @eq:eks-f-elliptic đúng, hoặc bất đẳng thức cho các hiệu thay cho nó trong @ex:eks-operators đúng?

1. $\Delta u = |\nabla u|^2$.
2. $\max (\Delta u, \ 2 \, \partial_{11} u + \partial_{22} u) = 0$.
3. $\partial_{11} u \, \partial_{22} u - (\partial_{12} u)^2 = 1$.
4. $(1 + (\partial_2 u)^2) \, \partial_{11} u - 2 \, \partial_1 u \, \partial_2 u \, \partial_{12} u + (1 + (\partial_1 u)^2) \, \partial_{22} u = 0$.
:::

::: exercise exr:eks-nonuniqueness {level=2}
Hãy chứng minh @prop:eks-nonuniqueness.

1. Hãy chứng tỏ rằng $0 < \gamma < 1$ tương đương với $b > n - 2$, và tìm các giá trị riêng của $A(x)$.
2. Hãy suy ra hai công thức cho các đạo hàm cấp hai của $|x|^\gamma$ nêu bên dưới mệnh đề.
3. Hãy chứng tỏ rằng $|x|^\gamma \in W^{2,p}(B_1)$ khi và chỉ khi $(2 - \gamma) \, p < n$.
:::

::: exercise exr:eks-one-dimension {level=2}
Lấy $U = (0, d)$. Giả sử $a \ge a_0 > 0$ đo được, và $u \in C([0, d])$ có đạo hàm $u'$ liên tục tuyệt đối trên các khoảng con compact, với $-a u'' \le f$ hầu khắp nơi. Đặt $m = \max(u(0), u(d), 0)$.

1. Không dùng tập tiếp xúc, hãy chứng minh rằng
$$ \max u \le m + \frac{d}{4 a_0} \int_{\{ u > m \}} f_+ \, dx . $$
2. Hãy chứng tỏ rằng không thể thay $\frac{d}{4 a_0}$ bằng một số nhỏ hơn.
3. @thm:eks-abp cho hằng số nào?
:::

::: exercise exr:eks-small-volume {level=2}
Hãy chứng minh @prop:eks-small-volume. Viết $c = c_+ - c_-$, và chuyển số hạng chứa $c_-$ sang vế phải.
:::

::: exercise exr:eks-approximation {level=2}
Giả sử $n \ge 2$ và $b > n - 2$, và $A$ là ma trận @eq:eks-radial-matrix. Lấy $\psi \in C^\infty(\mathbb{R})$ với $0 \le \psi \le 1$, $\psi(s) = 0$ khi $s \le \frac12$ và $\psi(s) = 1$ khi $s \ge 1$, và đặt $A_k(x) = I + b \, \psi(k |x|) \, \frac{x \otimes x}{|x|^2}$.

1. Hãy tìm một hàm $v = \kappa (1 - |x|^2)$ với $-A : D^2 v = 1$ trong $B_1 \setminus \{ 0 \}$.
2. Gọi $u_k$ là nghiệm của $-A_k : D^2 u_k = 1$ trong $B_1$ với $u_k = 0$ trên $\partial B_1$. Hãy chứng tỏ rằng $u_k \to v$ đều trên $\bar B_1$, và tìm một tốc độ hội tụ.
3. Với $p$ nhỏ, các hàm $v + t (|x|^\gamma - 1)$ với $t \in \mathbb{R}$ cũng là các nghiệm mạnh ứng với $A$. Phép xấp xỉ chọn hàm nào trong số đó, và vì sao?
:::

::: exercise exr:eks-line {level=2}
Xét @lem:eks-covering khi số chiều là $1$, với $[0, 1]$ thay cho $Q_1$, và lấy $\delta = \frac12$.

1. Lấy $E = [0, \frac14] \cup [\frac12, \frac58]$. Hãy tìm các khoảng nhị phân $Q$ lớn nhất với $|E \cap Q| > \frac12 |Q|$, các khoảng mẹ của chúng, và tập $G$ nhỏ nhất được phép. Hãy kiểm tra bổ đề.
2. Hãy chứng tỏ rằng bổ đề sai nếu bỏ giả thiết $|E| \le \delta$.
:::

::: exercise exr:eks-liouville {level=2}
Giả sử $u \in W^{2,n}_{\mathrm{loc}}(\mathbb{R}^n)$ thỏa mãn $A : D^2 u = 0$ hầu khắp nơi trong $\mathbb{R}^n$. Gọi $\gamma$ là số mũ của @thm:eks-holder.

1. Hãy chứng tỏ rằng: nếu $|u(x)| \le K (1 + |x|)^\beta$ với một $\beta$ thỏa mãn $0 \le \beta < \gamma$, thì $u$ là hằng số.
2. Hãy chứng tỏ rằng: nếu $u$ bị chặn dưới, thì $u$ là hằng số.
:::

::: exercise exr:eks-flat-boundary {level=2}
Đặt $B_r^+ = \{ x \in B_r : x_n > 0 \}$, và giả sử $u \in W^{2,n}(B_2^+)$ thỏa mãn $-A : D^2 u = f$ hầu khắp nơi trong $B_2^+$ và $u = 0$ khi $x_n = 0$. Đặt $Sx = (x_1, \dots, x_{n-1}, -x_n)$, và đặt $\tilde u = u$ khi $x_n \ge 0$ và $\tilde u(x) = -u(Sx)$ khi $x_n < 0$.

1. Hãy chứng tỏ rằng $\tilde u \in W^{2,n}(B_2)$.
2. Hãy tìm phương trình của $\tilde u$ trong $B_2$, và chứng tỏ rằng ma trận của phương trình đó có các cận $a_0$ và $a_1$.
3. Hãy suy ra rằng @eq:eks-holder đúng trong $B_1^+$ cho tới phần biên phẳng.
4. Với $A$ trơn, ma trận mới có liên tục không? Vì sao điều này gây khó khăn trong Chương 6, và vì sao ở đây thì không?
:::

::: exercise exr:eks-drift {level=3}
Hãy chứng minh @prop:eks-abp-drift. Trước hết giả sử $u$ thuộc lớp $C^2$ trong $U$, và đặt $M = \max_{\bar U} u - m > 0$ và lấy $\mu > 0$ với $\mu \ge \lVert f_+ \rVert_{L^n(U)}$.

1. Hãy chứng tỏ rằng tại các điểm tiếp xúc với $u > m$
$$ (-A : D^2 u)^n \le 2^{n-1} \Big( \frac{f_+^n}{\mu^n} + |b|^n \Big) \big( |\nabla u|^n + \mu^n \big) . $$
2. Dùng @eq:eks-area với $g(p) = (|p|^n + \mu^n)^{-1}$, và tính tích phân của $g$ trên $B_{M/d}$. Hãy suy ra
$$ M \le d \mu \, \big( e^{K / \omega_n} - 1 \big)^{1/n} , \qquad K = \frac{2^{n-1} \big( 1 + \lVert b \rVert_{L^n(U)}^n \big)}{(n a_0)^n} . $$
3. Hãy mở rộng kết quả này cho $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$. Bạn cần $b$ bị chặn ở đâu?
:::

::: exercise exr:eks-c1-proof {level=3}
Hãy chứng minh @prop:eks-c1-estimate. Gọi $\gamma$ là số mũ của @thm:eks-holder, gọi $[v]_s$ là cận trên đúng của $\frac{|v(x) - v(y)|}{|x - y|^\gamma}$ trên mọi $x \ne y$ trong $B_s$, và đặt $S = \sup_{B_1} |u|$. Lấy $\frac12 \le s < t \le \frac34$ và $t' = \frac{s + t}{2}$.

1. Dùng @thm:eks-holder cho $w_h(x) = \frac1h (u(x + he) - u(x))$ với $|e| = 1$ trong các hình cầu nhỏ, rồi cho $h \to 0$. Hãy chứng tỏ rằng $[\nabla u]_s \le C (t - s)^{-\gamma} \sup_{B_{t'}} |\nabla u|$.
2. Hãy chứng tỏ rằng với $y \in B_{t'}$ và $0 < \rho \le \frac{t - s}{4}$ ta có $|\nabla u(y)| \le \rho^\gamma [\nabla u]_t + \frac2\rho S$.
3. Chọn $\rho = \eta (t - s)$ với một hằng số phổ dụng $\eta$ nhỏ, và dùng @lem:esc-absorb.
4. Hãy tìm một cận của $\sup_{B_{1/2}} |\nabla u|$.
:::

::: exercise exr:eks-plane {level=3}
Giả sử $U \subset \mathbb{R}^2$ mở, bị chặn và lồi. Đặt $|A|^2 = \sum a_{ij}^2$ và $\theta = \frac{\operatorname{tr} A}{|A|^2}$. Các chuẩn không ghi tên không gian là chuẩn của $L^2(U)$.

1. Hãy chứng tỏ rằng $|\Delta w - \theta A : D^2 w| \le q \, |D^2 w|$ hầu khắp nơi với $w \in H^2(U)$, trong đó $q = \frac{a_1 - a_0}{\sqrt{a_0^2 + a_1^2}} < 1$.
2. Dùng @thm:edq-convex, hãy chứng tỏ rằng $\lVert D^2 w \rVert \le \frac{1}{1 - q} \lVert \theta A : D^2 w \rVert$ với $w \in H^2(U) \cap H_0^1(U)$.
3. Hãy chứng tỏ rằng với mỗi $f \in L^2(U)$ có đúng một $u \in H^2(U) \cap H_0^1(U)$ thỏa mãn $-A : D^2 u = f$ hầu khắp nơi. Với $w$ cho trước, trước hết giải $-\Delta u = \theta f + \theta A : D^2 w - \Delta w$.
4. Khi số chiều là $n$, cùng lập luận này dùng được nếu $\sup \big( n - \frac{(\operatorname{tr} A)^2}{|A|^2} \big) < 1$. Đây là điều kiện Cordes [@cordes1956]. Với những $b > 0$ nào thì ma trận @eq:eks-radial-matrix thỏa mãn điều kiện này khi $n = 3$? Hãy so sánh với các $b$ mà $|x|^\gamma \in W^{2,2}(B_1)$.
:::

::: exercise exr:eks-hitting {level=4 source=krylovsafonov1979}
Đặt $B = B_{2 \sqrt n}$. Giả sử $F \subset Q_1$ compact với $|F| > 0$, và $w \in W^{2,n}_{\mathrm{loc}}(B \setminus F) \cap C(\bar B)$ thỏa mãn $0 \le w \le 1$, $w = 1$ trên $F$, $w = 0$ trên $\partial B$ và $A : D^2 w = 0$ hầu khắp nơi trong $B \setminus F$. Theo ngôn ngữ của các đường đi ngẫu nhiên, $w(x)$ là xác suất để đường đi xuất phát từ $x$ chạm vào $F$ trước khi rời $B$. Gọi $M$ và $\mu$ là các hằng số của @lem:eks-measure.

1. Giả sử $|F| > 1 - \mu$. Hãy chứng tỏ rằng $w \ge \frac1M$ trên $Q_3$.
2. Lấy $0 < \eta \le 1$. Giả sử $w$ được xác định theo cùng cách trong hình cầu $B_{2n}$ thay cho $B$. Hãy chứng tỏ rằng: nếu $|F| \ge \eta$, thì $w \ge c$ trên $Q_3$, trong đó $c > 0$ chỉ phụ thuộc vào $n$, $a_0$, $a_1$ và $\eta$. Hãy đi theo chứng minh của @eq:eks-induction cho hàm $\lambda w$ với $\lambda = (\min_{Q_3} w)^{-1}$, với các độ cao $M^k < \lambda$.
3. Giả sử $u \in W^{2,n}_{\mathrm{loc}}(\mathbb{R}^n)$ với $A : D^2 u = 0$ và $0 \le u \le 1$ trong $Q_{4 \sqrt n}$. Dùng @thm:eks-weak-harnack, hãy chứng tỏ rằng dao độ của $u$ trên $Q_3$ không vượt quá $1 - c$ với một hằng số phổ dụng $c > 0$. Vậy một cận cho các tập có độ đo dương, như trong tên của bài báo, là đủ để có tính liên tục Hölder.
:::

::: exercise exr:eks-two-limits {level=4 source=nadirashvili1997}
Giả sử $\partial U$ thuộc lớp $C^\infty$, $f$ bị chặn, và $g \in C^2(\bar U)$. Giả sử $A_1, A_2, \dots$ liên tục trên $\bar U$ với các cận $a_0$ và $a_1$, và $A_k \to A$ hầu khắp nơi. Gọi $u_k$ là nghiệm của $-A_k : D^2 u_k = f$ trong $U$ với $u_k = g$ trên $\partial U$.

1. Hãy chứng tỏ rằng một dãy con hội tụ đều trên các tập con compact của $U$.
2. Giả sử có một $u \in W^{2,n}(U)$ với $-A : D^2 u = f$ hầu khắp nơi và $u = g$ trên $\partial U$. Hãy chứng tỏ rằng $u_k \to u$ đều trên $\bar U$ với toàn bộ dãy và với mỗi cách chọn các $A_k$.
3. Với $n \ge 3$, Nadirashvili tìm được một ma trận $A$ và hai dãy loại này với các giới hạn khác nhau. Từ phần 2 ta suy ra điều gì về ma trận $A$ này? Vì sao không có ví dụ như vậy với $U$ lồi trong mặt phẳng?
:::

::: exercise exr:eks-compute {level=2 compute=true}
Lấy lưới với $N = 64$ trên hình vuông đơn vị. Tại mỗi điểm trong, lấy $A$ có các giá trị riêng $1$ và $5$ và một trục có góc ngẫu nhiên, độc lập với các điểm khác. Hãy giải $L_h u = 0$ bằng @alg:eks-scheme, với $u = 1$ tại các điểm biên có $x_1 > \frac12$ và $u = 0$ tại các điểm biên còn lại. Hãy tính dao độ của $u$ trong các đĩa bán kính $2h$, $4h$, $8h$ và $16h$ quanh tâm của hình vuông. Từ đó bạn đọc ra số mũ Hölder nào? Hãy so sánh với @thm:eks-holder.
:::

::: exercise exr:eks-lean-means {level=1 lean=true}
Hãy phát biểu và chứng minh trong Lean: với các số thực $a$, $b$ và $c$ sao cho $a x^2 + 2bxy + cy^2 \ge 0$ với mọi $x$ và $y$, ta có $ac - b^2 \ge 0$ và $2 \sqrt{ac - b^2} \le a + c$. Đó là @eq:eks-det-trace với $n = 2$ và $A = I$.
:::

## Thảo luận

- Hãy giải thích cho một người bạn, với một tờ giấy và một cái bát, vì sao một đỉnh cao phải được nhiều mặt phẳng chạm vào.
- Vì sao ta chuyển được một đạo hàm trong $\operatorname{div}(A \nabla u)$ mà không chuyển được trong $A : D^2 u$? Trong chương này, cái gì thay cho hàm thử?
- Một chứng minh cho $\varepsilon = 3.6 \cdot 10^{-12}$. Đó có phải là một định lý có ích không? Hãy nêu hai kết quả của chương này chỉ cần $\varepsilon > 0$.
- Dự án: hãy chơi trò chơi ở đầu chương với một con xúc xắc trên một bàn cờ $9 \times 9$ ô. Tại mỗi ô, một người nói "hàng" hoặc "cột". Với "hàng", quân cờ đi trong hàng của nó nếu xúc xắc ra từ $1$ đến $5$, và đi trong cột của nó nếu ra $6$. Với "cột" thì ngược lại. Một đồng xu quyết định giữa hai chiều. Người này có thể thay đổi xác suất ra khỏi bàn qua phía đông nhiều đến mức nào?
