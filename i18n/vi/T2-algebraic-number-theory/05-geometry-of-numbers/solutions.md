---
title: "Lời giải"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/solutions.md
source_hash: "cdec6298"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:geon-opening
1. Các chuẩn trong iđêan này là các bội của $3$. Phương trình $a^2 + 5b^2 = 3$ vô nghiệm, nên $3$ không xuất hiện. Phần tử $1 + \sqrt{-5}$ có chuẩn $6$, nhỏ nhất có thể.
2. Có $\alpha \neq 0$ trong $\mathfrak{a}$ với $\operatorname{N}(\alpha) \leq \frac4\pi\operatorname{N}\mathfrak{a} = 1.27\ldots \cdot \operatorname{N}\mathfrak{a}$. Thương là một số nguyên dương, nên nó bằng $1$, và $\alpha$ sinh ra $\mathfrak{a}$. Vậy mọi iđêan của $\mathbb{Z}[i]$ là iđêan chính.
3. Phần chồng của hai đĩa cho một hiệu của hai điểm. Hiệu này chỉ là một điểm của tập khi tập đóng với phép trừ. Các điểm $(a + \frac12, b + \frac12)$ với các số nguyên $a, b$ ứng với mỗi hình vuông đơn vị một điểm, và các hiệu của chúng nằm trong $\mathbb{Z}^2$.
:::

::: answer chk:geon-lattices
1. Không. Định thức là $1 \cdot 4 - 2 \cdot 3 = -2$, nên dàn mà chúng sinh ra có đối thể tích $2$ và chỉ số $2$ trong $\mathbb{Z}^2$.
2. Vì $(0, 1) = 2(\frac12, \frac12) - (1, 0)$, các vectơ $(1, 0)$ và $(\frac12, \frac12)$ sinh ra $\Gamma$. Chúng độc lập, nên $\Gamma$ là một dàn, và đối thể tích của nó là $\frac12$.
3. Theo @thm:geon-discrete với $n = 1$, chúng là $\{0\}$ và các nhóm $\mathbb{Z}a$ với $a > 0$.
:::

::: answer chk:geon-minkowski
1. Định lý cần $\pi r^2 > 4$, nên $r > 2/\sqrt\pi = 1.12\ldots$. Thật ra một đĩa đóng chỉ cần $r \geq 1$.
2. Không. Một điểm nguyên $(x, y) \neq 0$ trên đó sẽ có $y = x\sqrt2$, mà $\sqrt2$ là số vô tỉ. Đây không phải một mâu thuẫn, vì đoạn thẳng có diện tích $0$.
3. Theo @lem:geon-blichfeldt, có các điểm khác nhau $x, y \in S$ với $x - y \in \Lambda$. Bản tịnh tiến $S - y$ chứa $0$ và $x - y$.
:::

::: answer chk:geon-first-uses
1. Ta có $5^2 = 25 \equiv -1 \pmod{13}$. Điểm với $x = 2$ và $y = 10 - 13 = -3$ nằm trong dàn, và $4 + 9 = 13$.
2. Khi đó $-1$ không phải một bình phương modulo $p$, nên không có $u$. Kết luận cũng sai, vì một tổng của hai bình phương không bao giờ bằng $3$ modulo $4$.
3. Các câu trả lời có thể là $q = 2$, $p_1 = 3$ với sai số $\lvert 2\sqrt2 - 3 \rvert = 0.17\ldots$, và $q = 5$, $p_1 = 7$ với $\lvert 5\sqrt2 - 7 \rvert = 0.07\ldots$. Cả hai nhỏ hơn $\frac15$.
:::

::: answer chk:geon-embedding
1. $j_K(a + bi) = (a, b)$ với $r_1 = 0$ và $r_2 = 1$. Chuẩn của $(2 + i)$ là $5$ và $d_K = -4$, nên đối thể tích là $\frac12 \cdot 2 \cdot 5 = 5$.
2. Chúng là $\frac12\sqrt3$ và $\sqrt5$.
3. Không căn bậc năm nào của $1$ là số thực trừ $1$, nên $r_1 = 0$ và $r_2 = 2$. Đối thể tích là $\frac14\sqrt{125} = 2.79\ldots$.
:::

::: answer chk:geon-bodies
1. Bổ đề cho $2 \cdot \frac\pi2 \cdot \frac{t^3}{6} = \frac{\pi t^3}{6}$. Mỗi hình nón có diện tích đáy $\pi(t/2)^2$ và chiều cao $t$, nên hai hình nón có thể tích $2 \cdot \frac13 \cdot \frac{\pi t^2}{4} \cdot t$, là cùng một số.
2. Thể tích là $2t^2$, và đối thể tích là $\sqrt{40}$. Vậy $t^2 = 2\sqrt{40}$ và $t = 3.55\ldots$. Với $\alpha = a + b\sqrt{10}$, tổng hai giá trị tuyệt đối là $2\max(\lvert a \rvert, \lvert b \rvert\sqrt{10})$. Vậy $b = 0$ và $\lvert a \rvert \leq 1$, và các phần tử là $0, 1, -1$.
3. Ở đây $r_2 = 0$, nên ta cần $c_1c_2 \geq \sqrt8$, và $c_2 = 0.2829$ là đủ. Một ví dụ là $\alpha = 3 + 2\sqrt2 = 5.82\ldots$ với liên hợp $3 - 2\sqrt2 = 0.17\ldots$.
:::

::: answer chk:geon-bound
1. $M_K$ là $\frac4\pi = 1.27\ldots$, $\sqrt2 = 1.41\ldots$ và $\frac2\pi\sqrt7 = 1.68\ldots$. Tất cả đều nhỏ hơn $2$. Vậy mỗi iđêan khác không $\mathfrak{a}$ chứa một phần tử có chuẩn $\pm\operatorname{N}\mathfrak{a}$, và nó là iđêan chính.
2. Cho $v = 2$ và $w = 1 + \sqrt{-5}$, với các chuẩn $4$ và $6$. Thương là $\operatorname{Re}(v\bar w)/\operatorname{N}(v) = \frac24$, nên $q = 1$, và $w$ trở thành $-1 + \sqrt{-5}$ có cùng chuẩn. Bây giờ thương là $-\frac12$, và $q = 0$. Vậy $2$ là một phần tử ngắn nhất, với chuẩn $4 = 2 \cdot 2$. Iđêan này không phải iđêan chính.
3. Theo @eq:geon-lower với $n = 3$, chặn là $(\frac{27}{6})^2 = 20.25$ khi $r_2 = 0$ và $\frac{\pi^2}{16} \cdot 20.25 = 12.49\ldots$ khi $r_2 = 1$. Biệt thức là một số nguyên, và khi $r_2 = 0$ nó dương.
:::

::: answer chk:geon-hermite
1. Ta cần $\pi^n \leq 400$. Vì $\pi^5 = 306.0\ldots$ và $\pi^6 = 961.3\ldots$, chỉ $n \leq 5$ là có thể.
2. Một phần tử ngoài $\mathbb{Q}$ có thể nằm trong một trường nhỏ hơn giữa $\mathbb{Q}$ và $K$. Chứng minh cần $\alpha$ có $n$ liên hợp khác nhau.
3. Với $\sigma_1$ phức, giá trị $\lvert\sigma_1(\alpha)\rvert > 1$ cũng xuất hiện tại $\bar\sigma_1$, nên $\sigma_1(\alpha)$ có thể là số thực. Trường $\mathbb{Q}(\zeta_5)$ chứa $\mathbb{Q}(\sqrt5)$. Số $\alpha = \frac12(1 + \sqrt5)$ có các giá trị $1.61\ldots$ và $-0.61\ldots$, mỗi giá trị tại một cặp phép nhúng.
:::

## Bài tập

::: solution exr:geon-covolume
Định thức là $4 \cdot 3 - 1 \cdot 1 = 11$, nên đối thể tích là $11$. Ta có $(5, 4) = (4, 1) + (1, 3)$ và $(-3, 2) = -(4, 1) + (1, 3)$. Phép đổi cơ sở có định thức $1 \cdot 1 - 1 \cdot (-1) = 2$. Vậy hai vectơ nằm trong dàn, nhưng chúng không phải một cơ sở. Chúng sinh ra một dàn con có chỉ số $2$. Đối thể tích của nó là $5 \cdot 2 + 4 \cdot 3 = 22$.
:::

::: solution exr:geon-rotated-square
Hình vuông đã quay lồi và đối xứng, và diện tích của nó là $9 > 4 = 2^2\operatorname{covol}(\mathbb{Z}^2)$. Vậy @thm:geon-minkowski áp dụng được.
:::

::: solution exr:geon-163
$M_K = \frac4\pi \cdot \frac12 \cdot \sqrt{163} = 8.127\ldots$, nên $k \leq 8$. Chứng minh của @prop:idfn-class-bound cho $\operatorname{N}(\alpha) \leq \sqrt{163/3} \cdot \operatorname{N}\mathfrak{a} = 7.37\ldots \cdot \operatorname{N}\mathfrak{a}$, nên $k \leq 7$.
:::

::: solution exr:geon-congruence
Ánh xạ $\mathbb{Z}^2 \to \mathbb{Z}/7\mathbb{Z}$, $(x, y) \mapsto x - 3y$, là một đồng cấu toàn ánh, và các điểm này là hạt nhân của nó. Vậy chỉ số là $7$. Theo @prop:geon-index, chúng là một dàn có đối thể tích $7$. Các vectơ $(7, 0)$ và $(3, 1)$ nằm trong đó. Định thức của chúng là $7$, nên chúng sinh ra một dàn con có chỉ số $7/7 = 1$, và chúng là một cơ sở.
:::

::: solution exr:geon-bases
Giả sử $B\mathbb{Z}^n = B'\mathbb{Z}^n$. Mỗi cột của $B'$ nằm trong $B\mathbb{Z}^n$, nên $B' = BU$ với một ma trận nguyên $U$. Tương tự $B = B'U'$ với các số nguyên trong $U'$. Khi đó $B = BUU'$, và $B$ khả nghịch, nên $UU' = I$. Các định thức của $U$ và $U'$ là các số nguyên có tích $1$, nên $\det U = \pm1$.

Ngược lại, cho $B' = BU$ với các số nguyên trong $U$ và $\det U = \pm1$. Theo công thức với ma trận phụ hợp, $U^{-1}$ có các phần tử nguyên. Vậy $U\mathbb{Z}^n \subseteq \mathbb{Z}^n$ và $U^{-1}\mathbb{Z}^n \subseteq \mathbb{Z}^n$, điều này cho $U\mathbb{Z}^n = \mathbb{Z}^n$ và $B'\mathbb{Z}^n = BU\mathbb{Z}^n = B\mathbb{Z}^n$.

Nếu $B$ và $B'$ là các cơ sở của cùng một dàn thì $\lvert\det B'\rvert = \lvert\det B\rvert\lvert\det U\rvert = \lvert\det B\rvert$.
:::

::: solution exr:geon-index
Cho $\Lambda = B\mathbb{Z}^n$, và cho $\Lambda'$ có chỉ số $m$. Với $\lambda \in \Lambda$, phần tử $m\lambda$ bằng $0$ trong nhóm $\Lambda/\Lambda'$ có cấp $m$, nên $m\Lambda \subseteq \Lambda'$. Vậy $\Lambda'$ sinh ra $\mathbb{R}^n$. Là một nhóm con của $\Lambda$, nó rời rạc. Theo @thm:geon-discrete, nó là một dàn. Cho $B'$ là ma trận của một cơ sở của $\Lambda'$. Vì $\Lambda' \subseteq \Lambda$, ta có $B' = BA$ với một ma trận nguyên $A$ và $\det A \neq 0$. Ánh xạ $x \mapsto Bx$ là một đẳng cấu từ $\mathbb{Z}^n$ lên $\Lambda$ đưa $A\mathbb{Z}^n$ tới $\Lambda'$. Vậy $m$ là chỉ số của $A\mathbb{Z}^n$ trong $\mathbb{Z}^n$. Đây là nhóm con mà các cột của $A$ sinh ra, tức là các hàng của ma trận chuyển vị. Theo @prop:fab-index-det, $m = \lvert\det A\rvert$. Vậy
$$ \operatorname{covol}(\Lambda') = \lvert\det B'\rvert = \lvert\det A\rvert\lvert\det B\rvert = m\operatorname{covol}(\Lambda) . $$
Nếu $\Lambda' \subseteq \Lambda$ là hai dàn thì lại có $B' = BA$ với $\det A \neq 0$, và chỉ số $\lvert\det A\rvert$ là hữu hạn.
:::

::: solution exr:geon-compact
Cho $C$ compact, lồi và đối xứng với $v(C) \geq 2^n\operatorname{covol}(\Lambda)$. Với $k \geq 1$, đặt $C_k = (1 + \frac1k)C$. Tập này bị chặn, lồi và đối xứng, và $v(C_k) = (1 + \frac1k)^nv(C) > 2^n\operatorname{covol}(\Lambda)$. Theo định lý, có $\lambda_k \neq 0$ trong $C_k \cap \Lambda$. Mọi $\lambda_k$ nằm trong tập bị chặn $2C$, vì $C$ chứa $0$ và lồi. Vậy chúng có hữu hạn giá trị, và một giá trị $\lambda$ xuất hiện với vô hạn $k$. Với các $k$ này, điểm $\lambda/(1 + \frac1k)$ nằm trong $C$. Các điểm này tiến tới $\lambda$, và $C$ đóng, nên $\lambda \in C$.
:::

::: solution exr:geon-x2-2y2
Theo quy tắc cho $-2$ (T1, @thm:qres-supplements), có một số nguyên $u$ với $u^2 \equiv -2 \pmod p$. Các điểm $(x, y) \in \mathbb{Z}^2$ với $x \equiv uy \pmod p$ là một dàn có đối thể tích $p$. Với chúng $x^2 + 2y^2 \equiv (u^2 + 2)y^2 \equiv 0 \pmod p$. Tập $x^2 + 2y^2 < 2p$ là phần trong của một elip có các bán trục $\sqrt{2p}$ và $\sqrt p$, nên diện tích của nó là $\pi\sqrt2\,p = 4.44\ldots p > 4p$. Nó lồi và đối xứng. Vậy nó chứa một điểm của dàn khác $0$. Tại đó $x^2 + 2y^2$ là một bội của $p$ nằm giữa $0$ và $2p$, nên nó là $p$.
:::

::: solution exr:geon-real-quadratic
Ở đây $n = 2$ và $r_2 = 0$, nên @eq:geon-lower cho $\lvert d_K \rvert \geq (\frac{4}{2})^2 = 4$. Biệt thức dương, vì dấu của nó là $(-1)^{r_2}$. Theo @thm:nrmd-stickelberger, nó bằng $0$ hoặc $1$ modulo $4$, nên nó là $4$ hoặc ít nhất là $5$. Theo @eq:nrmd-quadratic, giá trị $4$ sẽ cần $K = \mathbb{Q}(\sqrt1) = \mathbb{Q}$, và trường này không phải trường bậc hai. Vậy $d_K \geq 5$. Trường $\mathbb{Q}(\sqrt5)$ có $d_K = 5$.
:::

::: solution exr:geon-short-plane
Cho $r^2 = 4\operatorname{covol}(\Lambda)/\pi$. Đĩa đóng $\lvert x \rvert \leq r$ compact, lồi và đối xứng với diện tích $\pi r^2 = 4\operatorname{covol}(\Lambda)$. Theo @cor:geon-compact, nó chứa một vectơ $v \neq 0$ của $\Lambda$. Vậy $\lvert v \rvert^2 \leq \frac4\pi\operatorname{covol}(\Lambda)$, với $\frac4\pi = 1.27\ldots$. Bổ đề của A7 có $\frac2{\sqrt3} = 1.15\ldots$, tốt hơn. Theo @exr:geon-dense, hằng số này là tốt nhất có thể.
:::

::: solution exr:geon-linear-forms
Cho $A = (a_{ij})$, để $L(x) = Ax$ có các thành phần $L_i(x)$. Với $0 < \varepsilon \leq 1$, xét tập $C_\varepsilon$ các $x \in \mathbb{R}^n$ với $\lvert L_1(x) \rvert < (1 + \varepsilon)c_1$ và $\lvert L_i(x) \rvert < c_i$ với $i \geq 2$. Nó là ảnh qua $A^{-1}$ của một hộp mở tâm $0$, nên nó bị chặn, lồi và đối xứng, và thể tích của nó là
$$ \frac{1}{\lvert D \rvert}\,2(1 + \varepsilon)c_1 \cdot 2c_2 \cdots 2c_n \geq 2^n(1 + \varepsilon) > 2^n = 2^n\operatorname{covol}(\mathbb{Z}^n) . $$
Theo @thm:geon-minkowski, nó chứa một $x_\varepsilon \in \mathbb{Z}^n$ nào đó với $x_\varepsilon \neq 0$. Mọi điểm này nằm trong tập bị chặn $C_1$. Vậy với $\varepsilon = 1, \frac12, \frac13, \dots$ có một điểm $x$ xuất hiện vô hạn lần. Nó thỏa mãn $\lvert L_i(x) \rvert < c_i$ với $i \geq 2$, và $\lvert L_1(x) \rvert < (1 + \varepsilon)c_1$ với $\varepsilon$ nhỏ tùy ý. Vậy $\lvert L_1(x) \rvert \leq c_1$.
:::

::: solution exr:geon-volume
Viết $V_{r_1,r_2}(t)$ cho thể tích của $B_{r_1,r_2}(t)$. Vật có thể tích vì nó bị chặn và lồi. Quy nạp bắt đầu với một tọa độ. Vật $B_{1,0}(t)$ là khoảng $[-t, t]$ có độ dài $2t$, và $2^1t^1/1! = 2t$. Vật $B_{0,1}(t)$ là đĩa $\lvert z \rvert \leq t/2$ có diện tích $\frac{\pi t^2}{4}$, và $\frac\pi2 \cdot \frac{t^2}{2!}$ là cùng một số.

Cho công thức đúng với $(r_1, r_2)$ và $n = r_1 + 2r_2$, và đặt $F = 2^{r_1}(\frac\pi2)^{r_2}$. Với một tọa độ thực mới $x$, ta dùng tích phân lặp (N2, @thm:fubini-box) cho hàm bằng $1$ trên vật và bằng $0$ bên ngoài. Với $x$ cố định có $\lvert x \rvert \leq t$, các tọa độ khác chạy trong $B_{r_1,r_2}(t - \lvert x \rvert)$. Với $\lvert x \rvert = t$, đây là điểm $0$, có thể tích $0$. Vậy
$$ V_{r_1+1,r_2}(t) = \int_{-t}^{t} F\,\frac{(t - \lvert x \rvert)^n}{n!}\,dx = 2F\int_0^t \frac{(t - x)^n}{n!}\,dx = 2F\,\frac{t^{n+1}}{(n+1)!} . $$
Với một tọa độ phức mới $z = x + iy$, ta lấy tích phân trên đĩa $\lvert z \rvert \leq t/2$. Hàm $F(t - 2\lvert z \rvert)^n/n!$ của $z$ liên tục ở đó, và tọa độ cực (N2, @thm:polar-integral) cho
$$ V_{r_1,r_2+1}(t) = \int_0^{t/2} F\,\frac{(t - 2\rho)^n}{n!}\,2\pi\rho\,d\rho = \frac\pi2 F\int_0^t \frac{(t - s)^n}{n!}\,s\,ds , $$
trong đó $s = 2\rho$, nên $2\pi\rho\,d\rho = \frac\pi2s\,ds$. Tích phân từng phần cho
$$ \int_0^t \frac{(t - s)^n}{n!}\,s\,ds = \Bigl[ -\frac{(t - s)^{n+1}}{(n+1)!}\,s \Bigr]_0^t + \int_0^t \frac{(t - s)^{n+1}}{(n+1)!}\,ds = \frac{t^{n+2}}{(n+2)!} . $$
Vậy $V_{r_1,r_2+1}(t) = \frac\pi2F\,\frac{t^{n+2}}{(n+2)!}$. Mọi cặp $(r_1, r_2) \neq (0, 0)$ đạt được từ $(1, 0)$ hoặc $(0, 1)$ bằng các bước như vậy, và công thức đúng với mọi cặp.
:::

::: solution exr:geon-circle
Đặt $V = \operatorname{covol}(\Lambda)$, cho $P$ là ô của một cơ sở, và cho $\delta > 0$ là một số với $\lvert p \rvert \leq \delta$ với mọi $p \in P$. Cho $U$ là hợp của các ô $\lambda + P$ với $\lambda \in \Lambda$ và $\lvert\lambda\rvert \leq R$. Các ô này rời nhau, nên diện tích của $U$ là $N(R)V$. Mọi điểm $\lambda + p$ của $U$ có độ dài nhiều nhất là $R + \delta$. Vậy $N(R)V \leq \pi(R + \delta)^2$.

Cho $R \geq \delta$ và $\lvert x \rvert \leq R - \delta$. Theo @eq:geon-tiling, $x = \lambda + p$, và $\lvert\lambda\rvert \leq \lvert x \rvert + \lvert p \rvert \leq R$. Vậy $U$ chứa đĩa bán kính $R - \delta$, và $N(R)V \geq \pi(R - \delta)^2$. Kết hợp lại
$$ \lvert N(R)V - \pi R^2 \rvert \leq \pi(2R\delta + \delta^2) \leq \pi(2\delta + \delta^2)R \qquad (R \geq 1, \; R \geq \delta) . $$
Với $1 \leq R < \delta$, chặn trên của $N(R)V$ vẫn đúng, và $\pi R^2 - N(R)V \leq \pi R^2 \leq \pi\delta R$. Vậy $c = \pi(2\delta + \delta^2)/V$ là một hằng số dùng được.
:::

::: solution exr:geon-growth
Trong chứng minh của @thm:geon-ramified-prime ta có $\lvert d_K \rvert \geq a_n$ và $a_{n+1}/a_n = \frac\pi4(1 + \frac1n)^{2n}$. Vì $(1 + \frac1n)^n$ tiến tới $e$, các thương tiến tới $\frac{\pi e^2}{4} = \bigl( \frac{e\sqrt\pi}{2} \bigr)^2$. Chọn $c'$ với $c < c' < \frac{e\sqrt\pi}{2}$. Có $m$ với $a_{n+1}/a_n \geq c'^2$ với mọi $n \geq m$. Vậy $a_n \geq a_mc'^{2(n-m)}$ với $n \geq m$, và
$$ \frac{\sqrt{\lvert d_K \rvert}}{c^n} \geq \frac{\sqrt{a_n}}{c^n} \geq \sqrt{a_m}\,c'^{-m}\Bigl( \frac{c'}{c} \Bigr)^n . $$
Vế phải tiến tới vô cực, nên nó lớn hơn $1$ với mọi $n$ đủ lớn.

Với một trường hoàn toàn thực, $r_2 = 0$, và $\sqrt{\lvert d_K \rvert} \geq n^n/n!$. Ở đây thương của hai số hạng liên tiếp là $(1 + \frac1n)^n$ và tiến tới $e$. Cùng lập luận đó cho phép mọi $c$ với $1 < c < e = 2.71\ldots$.
:::

::: solution exr:geon-good-basis
Cho $v$ là một vectơ khác không ngắn nhất của $\Lambda$. Nó tồn tại vì $\Lambda$ rời rạc. Nhóm $\Lambda \cap \mathbb{R}v$ rời rạc, nên nó là $\mathbb{Z}v'$ với một $v'$ nào đó. Ta có $v = kv'$, và $v$ ngắn nhất, nên $k = \pm1$ và $\Lambda \cap \mathbb{R}v = \mathbb{Z}v$. Chứng minh của @thm:geon-discrete, với $v$ là cơ sở của $\Lambda \cap \mathbb{R}v$, cho một vectơ $w$ sao cho $v, w$ là một cơ sở của $\Lambda$.

Cho $q$ là một số nguyên gần nhất với $v \cdot w/\lvert v \rvert^2$, và thay $w$ bởi $w - qv$. Khi đó $v, w$ vẫn là một cơ sở, và $\lvert v \cdot w \rvert \leq \frac12\lvert v \rvert^2$. Ngoài ra $\lvert v \rvert \leq \lvert w \rvert$, vì $v$ ngắn nhất. Vậy $\lvert v \cdot w \rvert \leq \frac12\lvert v \rvert\lvert w \rvert$. Bình phương của đối thể tích là
$$ \lvert v \rvert^2\lvert w \rvert^2 - (v \cdot w)^2 \geq \tfrac34\lvert v \rvert^2\lvert w \rvert^2 . $$
Căn bậc hai của bất đẳng thức này là điều phải chứng minh.
:::

::: solution exr:geon-dense
*Mặt phẳng.* Theo @exr:geon-good-basis, có một cơ sở $v, w$ với $\operatorname{covol}(\Lambda) \geq \frac{\sqrt3}{2}\lvert v \rvert\lvert w \rvert \geq \frac{\sqrt3}{2}$. Dàn có cơ sở $(1, 0)$, $(\frac12, \frac{\sqrt3}{2})$ có đối thể tích này. Bình phương độ dài của $x(1, 0) + y(\frac12, \frac{\sqrt3}{2})$ là $x^2 + xy + y^2$, một số nguyên dương với $(x, y) \neq 0$. Vậy đối thể tích nhỏ nhất là $\frac{\sqrt3}{2} = 0.86\ldots$.

*Không gian, cơ sở.* Cho $a$ là một vectơ khác không ngắn nhất của $\Lambda$. Cho $b$ là một vectơ ngắn nhất sao cho $a, b$ là một phần của một cơ sở, và cho $c$ là một vectơ ngắn nhất sao cho $a, b, c$ là một cơ sở. Như trong lời giải trước, $a$ sinh ra $\Lambda \cap \mathbb{R}a$. Chứng minh của @thm:geon-discrete bổ sung nó thành một cơ sở, nên $b$ và $c$ tồn tại. Đặt
$$ A = \lvert a \rvert^2, \quad B = \lvert b \rvert^2, \quad C = \lvert c \rvert^2, \quad f = b \cdot c, \quad g = a \cdot c, \quad h = a \cdot b . $$
Vì $b$ và $c$ cũng là các lựa chọn có thể ở bước trước, $A \leq B \leq C$. Các vectơ $b \pm a$ có thể được chọn thay cho $b$, nên $\lvert b \pm a \rvert^2 \geq B$, và đây là $2\lvert h \rvert \leq A$. Tương tự, $c \pm a$ và $c \pm b$ cho $2\lvert g \rvert \leq A$ và $2\lvert f \rvert \leq B$. Ngoài ra $\lvert c + a + b \rvert^2 \geq C$, nên
$$ A + B + 2(f + g + h) \geq 0 . $$
Ta có thể đổi dấu của $a$, $b$ hoặc $c$, và mỗi phép đổi như vậy đổi dấu hai trong các số $f, g, h$. Vậy ta đưa được về một trong hai trường hợp. Hoặc cả ba số dương, hoặc cả ba số nhiều nhất là $0$. Các vectơ giữ tính chất nhỏ nhất của chúng, nên mọi bất đẳng thức vẫn đúng.

*Không gian, bất đẳng thức.* Bình phương của đối thể tích là định thức của các tích trong,
$$ D = ABC + 2fgh - Af^2 - Bg^2 - Ch^2 . $$
Ta khẳng định rằng $2D \geq ABC$. Đặt $E = 2D - ABC = ABC + 4fgh - 2Af^2 - 2Bg^2 - 2Ch^2$.

Trường hợp thứ nhất. Điểm $(f, g, h)$ nằm trong hộp $0 \leq f \leq \frac B2$, $0 \leq g \leq \frac A2$, $0 \leq h \leq \frac A2$. Theo từng biến riêng, $E$ là một hàm lõm. Vậy ta có thể đưa lần lượt từng tọa độ tới một đầu của khoảng của nó mà không làm $E$ lớn lên, và chỉ cần xét các đỉnh. Tại các đỉnh với $h = 0$ ta có $E \geq ABC - \frac12AB^2 - \frac12A^2B = \frac12AB(2C - A - B) \geq 0$. Tại các đỉnh với $f = 0$ ta có $E \geq ABC - \frac12A^2B - \frac12A^2C = \frac12A\bigl( B(C - A) + C(B - A) \bigr) \geq 0$. Với $f = \frac B2$, $g = 0$, $h = \frac A2$,
$$ E = ABC - \tfrac12AB^2 - \tfrac12A^2C = \tfrac12A\bigl( B(C - B) + C(B - A) \bigr) \geq 0 . $$
Với $f = \frac B2$, $g = h = \frac A2$, số hạng $4fgh = \frac12A^2B$ triệt tiêu $2Bg^2$, và $E$ lại có cùng giá trị đó. Gọi giá trị này là $E_0$.

Trường hợp thứ hai. Đặt $f = -f'$, $g = -g'$, $h = -h'$. Khi đó $(f', g', h')$ nằm trong cùng hộp đó, với $f' + g' + h' \leq \frac12(A + B)$ theo bất đẳng thức cho $c + a + b$, và $E = ABC - 4f'g'h' - 2Af'^2 - 2Bg'^2 - 2Ch'^2$. Hàm $E$ lõm theo từng biến riêng. Nó cũng lõm dọc theo mỗi đường thẳng mà trên đó một tọa độ cố định và tổng hai tọa độ kia không đổi. Với một đường thẳng có $h'$ cố định, hệ số của bình phương tham số là $4h' - 2A - 2B \leq -2B < 0$. Với $g'$ cố định nó là $4g' - 2A - 2C < 0$, và với $f'$ cố định nó là $4f' - 2B - 2C \leq -2C < 0$. Mọi mặt có số chiều ít nhất $1$ của đa diện này chứa một đoạn thẳng theo một trong các hướng đó qua mỗi điểm trong của nó. Tại một đầu của đoạn thẳng, $E$ không lớn hơn, và đầu đó nằm trong một mặt có số chiều nhỏ hơn. Vậy lại chỉ cần xét các đỉnh.

Nếu $f' + g' + h' < \frac12(A + B)$ tại một đỉnh thì đó là một đỉnh của hộp. Đỉnh $(\frac B2, \frac A2, \frac A2)$ không nằm trong đa diện, và tại các đỉnh khác $E \geq 0$ theo trường hợp thứ nhất. Nếu tổng bằng $\frac12(A + B)$ thì hai tọa độ nằm ở đầu các khoảng của chúng, và tọa độ thứ ba được xác định. Nếu một tọa độ bằng $0$ thì các tọa độ khác nhiều nhất là các đầu trên của chúng. Khi đó tổng $\frac12(A + B)$ cho $(\frac B2, \frac A2, 0)$, $(\frac B2, 0, \frac A2)$, hoặc $(0, \frac A2, \frac A2)$ với $A = B$, đều là các đỉnh của hộp. Nếu không, không tọa độ nào bằng $0$, và hai tọa độ nằm ở đầu trên. Nếu một trong hai là $f' = \frac B2$ thì tọa độ thứ ba bằng $0$. Vậy $g' = h' = \frac A2$ và $f' = \frac12(B - A)$. Tại đó
$$ E = A\Bigl( BC - \tfrac12A(B - A) - \tfrac12(B - A)^2 - \tfrac12AB - \tfrac12AC \Bigr) = A\bigl( BC - \tfrac12B^2 - \tfrac12AC \bigr) , $$
và đây là $E_0 \geq 0$ từ trường hợp thứ nhất. Vậy $E \geq 0$ trong mọi trường hợp.

*Không gian, kết quả.* Nếu mọi vectơ khác không có độ dài ít nhất $1$ thì $D \geq \frac12ABC \geq \frac12$, và đối thể tích ít nhất là $\frac{1}{\sqrt2} = 0.70\ldots$. Giá trị này đạt được. Cho $\Lambda$ là tập các vectơ $\frac{1}{\sqrt2}(x, y, z)$ với các số nguyên $x, y, z$ có tổng chẵn. Các điểm nguyên có tổng chẵn có chỉ số $2$ trong $\mathbb{Z}^3$, nên $\operatorname{covol}(\Lambda) = 2 \cdot 2^{-3/2} = \frac1{\sqrt2}$. Với $(x, y, z) \neq 0$, số $x^2 + y^2 + z^2$ chẵn và dương, nên nó ít nhất là $2$, và độ dài ít nhất là $1$.
:::

::: solution exr:geon-thousand
Cả $1$ và $2$ đều xuất hiện $500$ lần. Thương là một số nguyên dương và nhiều nhất là $M_K = 2.847$, nên không giá trị nào khác là có thể. Nó bằng $1$ khi và chỉ khi iđêan là iđêan chính. Nhóm lớp có cấp $2$ (A7, @prop:dede-class-z-sqrt-5), nên các iđêan có thương $2$ là các iđêan trong lớp kia. Phép thử `TestThousand` trong `examples/T2/lattice` làm phép tính này.
:::

::: solution exr:geon-lean
Trong Mathlib, một dàn là một nhóm con, ở đây là nhóm sinh trên $\mathbb{Z}$ bởi cơ sở chính tắc, và ô là `ZSpan.fundamentalDomain`. Thể tích của nó là $1$. Định lý cho một điểm của nhóm này, và `Module.Basis.mem_span_iff_repr_mem` biến nó thành hai số nguyên.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory in
example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 4 < volume C) :
    ∃ a : Fin 2 → ℤ, a ≠ 0 ∧ (fun i => (a i : ℝ)) ∈ C := by
  let b := Pi.basisFun ℝ (Fin 2)
  have hfund := ZSpan.isAddFundamentalDomain b volume
  have hcell : volume (ZSpan.fundamentalDomain b) = 1 := by
    rw [ZSpan.fundamentalDomain_pi_basisFun, volume_pi_pi]
    simp
  have hC : volume (ZSpan.fundamentalDomain b) *
      2 ^ Module.finrank ℝ (Fin 2 → ℝ) < volume C := by
    rw [hcell]
    norm_num
    exact hvol
  have : Countable (Submodule.span ℤ (Set.range b)).toAddSubgroup :=
    inferInstanceAs (Countable (Submodule.span ℤ (Set.range b)))
  obtain ⟨x, hx0, hxC⟩ :=
    exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure
      (L := (Submodule.span ℤ (Set.range b)).toAddSubgroup) hfund hsym hconv hC
  have hx := (b.mem_span_iff_repr_mem ℤ (x : Fin 2 → ℝ)).mp x.2
  choose a ha using hx
  have hax : (fun i => (a i : ℝ)) = (x : Fin 2 → ℝ) := by
    ext i
    simpa [b] using ha i
  refine ⟨a, ?_, hax ▸ hxC⟩
  rintro rfl
  apply hx0
  ext i
  simpa using (congrFun hax i).symm
```
:::
