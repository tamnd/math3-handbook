---
title: "Lời giải"
source: content/G8-riemannian-geometry/09-comparison-theorems/solutions.md
source_hash: "eda0d895"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rtop-opening
1. Theo @eq:rtop-cosines với $k = 1$, ta có $\cos c = \cos a \cos b + \sin a \sin b \cos\alpha$. Với $a = b = \frac{\pi}{2}$, vế phải là $\cos\alpha$, nên $c = \alpha$. Với $a = \pi$, nó là $-\cos t$, nên $c = \pi - t$ với mỗi $\alpha$: cạnh thứ nhất kết thúc tại điểm đối.
2. Ta có $\angle_0(3, 4, 5) = 90°$, vì $3^2 + 4^2 = 5^2$. Tam giác có các cạnh $0.3$, $0.4$, $0.5$ có cùng góc đó với $k = 0$. Với $k = 1$, bản lề có các cạnh $0.3$, $0.4$ và góc $90°$ có $\cos c = \cos 0.3 \cos 0.4$, nên $c = 0.49510 < 0.5$. Vì $\operatorname{side}_1$ tăng theo góc, $\angle_1(0.3, 0.4, 0.5)$ lớn hơn $90°$.
3. Ta có $\hat{y}(t) = \frac12(a^2 + t^2 - 2at\cos\alpha)$. Vậy $\hat{y}'' = 1$, $\hat{y}(0) = \frac{a^2}{2} = \mathrm{md}_0(a)$ và $\hat{y}'(0) = -a\cos\alpha$.
:::

::: answer chk:rtop-hessian
1. Cả hai. Phần 1 đúng với $k = 1$ ngoài $\operatorname{Cut}(p)$, tức là khi $r < \frac{\pi}{2}$, và nó cho $\operatorname{Hess} r \le \cot r \, (g - dr^2)$. Phần 2 đúng với $k = 4$, khi $r < D_4 = \frac{\pi}{2}$, và đây lại là cả miền. Nó cho $\operatorname{Hess} r \ge 2\cot 2r \, (g - dr^2)$.
2. Trong phần 1, bất đẳng thức $r < D_k$ là một kết quả: độ cong lớn hơn cho các điểm liên hợp muộn nhất là tại $D_k$. Trong phần 2, đa tạp có thể kéo dài tiếp sau $D_k$. Chẳng hạn $K = 0 \le k$ đúng trong $\mathbb{R}^n$ với mỗi $k > 0$, nhưng $\mathrm{sn}_k(D_k) = 0$, nên vế phải không có nghĩa tại đó.
3. Đây là @eq:rtop-md-hessian với $k = 0$. Trên $\partial_r$ luôn có đẳng thức. Theo mọi hướng, đẳng thức xảy ra dọc theo $\gamma$ cho đến $t_0$ nếu $K(\sigma) = 0$ với mọi mặt phẳng $\sigma \ni \gamma'(t)$, $t \le t_0$. Điều này cũng là cần. Thật vậy, nếu $\operatorname{Hess} r = \frac{1}{r}$ trên các vectơ pháp tuyến tại $t_0$, thì theo câu cuối của @lem:rtop-sturm, $K(E, \gamma') = 0$ trên $(0, t_0)$ với mỗi trường đơn vị pháp tuyến song song $E$.
:::

::: answer chk:rtop-rauch
1. So sánh với $\tilde{M} = \mathbb{R}^n$, nơi $|\tilde{J}| = t|\tilde{J}'(0)|$ và không có điểm liên hợp nào. Vậy $|J(t)| \ge t|J'(0)|$ với mọi $t$, và $\frac{|J(t)|}{t}$ tăng.
2. Đa tạp có độ cong lớn hơn, $\tilde{M}$. Cho $\tilde{M} = S^2$ và $M = \mathbb{R}^2$. Khi đó $M$ không có điểm liên hợp nào, nhưng với $t > \pi$, có những khoảng mà trên đó thương $\frac{|J|}{|\tilde{J}|} = \frac{t}{|\sin t|}$ không tăng. Vậy kết luận sai sau điểm liên hợp đầu tiên của $\tilde\gamma$.
3. Ở đây $1 \le K \le 4$, nên các cận là $\frac{\pi}{2}$ và $\pi$. Mọi đường trắc địa có điểm liên hợp đầu tiên tại $\frac{\pi}{2}$ (@ex:jac-cpn), vì mỗi $\gamma'$ nằm trong một mặt phẳng có độ cong $4$. Vậy chỉ cận dưới xảy ra.
:::

::: answer chk:rtop-statement
1. Theo @thm:rtop-toponogov với $k = 0$, nó không quá $\sqrt{3^2 + 4^2} = 5$. Trong mặt phẳng, nó bằng $5$.
2. Chu vi là $3 < 2\pi$. Vậy mỗi góc ít nhất là $\angle_1(1, 1, 1) = 69.465°$.
3. Không, trên cả đa tạp thì không. Trên một hình cầu nhỏ, bất đẳng thức ngược lại đúng (@cor:rtop-ball). Trên một xuyến phẳng, ta có $K \le 0$, nhưng khoảng cách giữa hai đầu mút của một bản lề dài không quá đường kính, nên nhỏ hơn trong mặt phẳng.
:::

::: answer chk:rtop-proof
1. Trong ước lượng của $\operatorname{Hess} r_1$ bằng @thm:rtop-hessian, và trong $a, \ell \le D_k$ theo @thm:svar-bonnet-myers. Trên một đường tròn có độ dài $10$ với $k = 1$, ước lượng thứ nhất không nói gì, vì không có hướng pháp tuyến nào, còn điều thứ hai sai.
2. Cho $t_0 < t_1$, và cho $h$ là hàm tuyến tính với $h(t_0) = u(t_0)$ và $h(t_1) = u(t_1)$. Khi đó $u - h$ thỏa mãn $(u - h)'' \le 0$ theo nghĩa hàm tựa. Nó bằng $0$ tại hai đầu mút của $[t_0, t_1]$. Theo @lem:rtop-minimum với $k = 0$, trên một khoảng được dời về $[0, t_1 - t_0]$, ta có $u \ge h$ ở giữa. Vậy $u$ lõm.
3. Nó không khả vi ở nơi $c$ gặp quỹ tích cắt của $p$, mà một hàm tựa phải thuộc lớp $C^2$.
:::

::: answer chk:rtop-klingenberg
1. Nhân mêtric với $4$. Khi đó $0 < K \le 1$, và bán kính đơn ánh ít nhất là $\pi$. Trong mêtric cũ, $\operatorname{inj}(M) \ge \frac{\pi}{2}$. Một điểm cắt của $p$ cách $p$ ít nhất một khoảng như vậy, nên ta cũng có $\operatorname{diam} M \ge \frac{\pi}{2}$.
2. Giả thiết $K > 0$ được dùng trong @lem:svar-synge, bổ đề cho các vòng kín ngắn hơn. Giả thiết $K \le 1$ được dùng cho khẳng định rằng không có điểm liên hợp nào cho đến khoảng cách $i_0 < \pi$.
3. Vận tốc của nó tại $q$ trực giao với $c'(i_0)$, còn các nửa của $c$ có các vận tốc $\pm c'(i_0)$ tại $q$.
:::

::: answer chk:rtop-sphere
1. Trên $S^n$: điểm $p$, tới hạn theo định nghĩa, và $-p$, nơi mỗi vectơ đơn vị thuộc $\Gamma_{-p}$. Một điểm khác chỉ có một đường trắc địa ngắn nhất đến $p$, nên nó chính quy. Trên $\mathbb{R}P^2$: điểm $p$ và mọi điểm ở khoảng cách $\frac{\pi}{2}$ đến $p$. Một điểm như vậy có hai đường trắc địa ngắn nhất đến $p$, với các hướng ngược nhau.
2. Trong bước 1, để có $\cos D < 0$. Với $D = \frac{\pi}{2}$, @eq:rtop-angle cho phép $\alpha = \frac{\pi}{2}$, nếu $a$ hoặc $b$ bằng $\frac{\pi}{2}$.
3. Nhân mêtric với $3.9$. Khi đó $\frac{1}{3.9} \le K \le 1$, và $\frac{1}{3.9} > \frac14$. Theo @thm:rtop-sphere, định lý có chứng minh đầy đủ ở đây với $n$ chẵn, $M$ đồng phôi với $S^4$.
:::

::: answer chk:rtop-nonnegative
1. Phủ phổ dụng là mặt phẳng, và $\Gamma$ gồm các phép tịnh tiến. Với mặt phẳng, $\Gamma = \{1\}$ và không có phần tử nào. Với mặt trụ, $\Gamma \cong \mathbb{Z}$: phần tử ngắn nhất là một phần tử sinh, nên có một phần tử. Với xuyến, $\Gamma$ là một dàn, và một vectơ ngắn nhất $g_1$ cùng một vectơ ngắn nhất $g_2$ nằm ngoài $\mathbb{Z}g_1$ sinh ra nó. (Nếu không, hãy đưa một vectơ khác, bằng các bội nguyên của $g_1$ và $g_2$, về dạng $xg_1 + yg_2$ với $|x|, |y| \le \frac12$. Nó ngắn hơn $g_2$. Vậy nó thuộc $\mathbb{Z} g_1$, và vectơ ban đầu được sinh bởi $g_1$ và $g_2$.) Vậy có hai phần tử.
2. Nó được dùng cho $|g_i^{-1}g_j| \ge |g_j|$, và bất đẳng thức này cho góc. Các số $|g_j|$ là nhỏ nhất, vì $g_i^{-1}g_j$ đã là một ứng viên trong cùng bước đó.
3. Trong $\tilde{M}$, các phần tử $g_i$ và $g_j$ cho một tam giác có ba cạnh là đường trắc địa ngắn nhất. Trong $M$, cả ba đỉnh đều là $p$, và các vòng kín không phải là đường trắc địa ngắn nhất giữa hai đầu mút của chúng. Vậy @thm:rtop-toponogov không áp dụng được cho chúng.
:::

::: answer chk:rtop-computing
1. Hàm $j$ là độ dài của một trường Jacobi dọc theo đường trắc địa. Theo @cor:rtop-conjugate-distance, nó không có không điểm nào trong $(0, 2.5133)$, vì $K \le 1.5625$. Đường trắc địa mà ta tìm có độ dài không quá $a + b$.
2. Hai cạnh có độ dài $1$. Trong một mặt phẳng $M_k^2$, một phép phản xạ đổi chỗ chúng. Trên mặt ellipsoid không có phép đẳng cự nào như vậy.
3. Hai đầu mút có thể liên hợp hoặc gần như liên hợp dọc theo đường trắc địa. Khi đó $j$ gần $0$, và lượng hiệu chỉnh của $v$ lớn hoặc không xác định. Phương pháp cũng có thể tìm ra một đường trắc địa không ngắn nhất.
:::

## Bài tập

::: solution exr:rtop-right-angle
Ở đây $\cos\alpha = 0$. Với $k = 1$: $\cos c = \cos^2 1$, nên $c = 1.274556$. Với $k = 0$: $c = \sqrt2 = 1.414214$. Với $k = -1$: $\cosh c = \cosh^2 1$, nên $c = 1.513374$.
:::

::: solution exr:rtop-conjugate-bounds
Theo @cor:rtop-conjugate-distance với $b = 4$ và $a = 1$, điểm liên hợp đầu tiên ở một khoảng cách thuộc $[\frac{\pi}{2}, \pi]$. Trên mặt cầu bán kính $\frac12$, ta có $K = 4$ và khoảng cách là $\frac{\pi}{2}$. Trên mặt cầu đơn vị, $K = 1$ và khoảng cách là $\pi$.
:::

::: solution exr:rtop-pinching
Với $c = 1.2$, hệ số kẹp là $1.2^{-4} = 0.48225$ (@ex:rtop-spheroid-pinching). Với $c < 1$, ta có $K = \frac{c^2}{w^4}$ với $c \le w \le 1$. Vậy $K$ đi từ $c^2$ đến $c^{-2}$, và hệ số kẹp là $c^4 = 0.4096$ với $c = 0.8$. Cả hai số đều lớn hơn $\frac14$, và các mặt này compact và đơn liên. Vậy định lý áp dụng được sau khi nhân mêtric với một hằng số.
:::

::: solution exr:rtop-hexagonal
Các vectơ ngắn nhất của dàn là sáu vectơ đơn vị tại các góc $0°, 60°, \dots, 300°$. Cho $g_1$ là một trong số đó. Nhóm con sinh bởi $g_1$ chỉ chứa $\pm g_1$ trong sáu vectơ này, nên $g_2$ là một trong bốn vectơ còn lại. Góc là $60°$ hoặc $120°$. Trong mỗi trường hợp, $g_1$ và $g_2$ sinh ra dàn. Sai khác dấu, chúng là hai vectơ kề nhau, hoặc một vectơ và vectơ thứ hai kể từ nó. Vectơ nằm giữa hai vectơ như vậy là tổng của chúng.
:::

::: solution exr:rtop-circle
Cho $\xi(\theta) = \cos\theta \, e_1 + \sin\theta \, e_2$ với một cơ sở trực chuẩn của $T_pM$. Tập $A$ gồm mọi $\theta$ với $c(\xi(\theta)) > r$ là mở, vì $c$ liên tục (@lem:svar-cut-continuous). Vậy nó là một hợp các khoảng, hoặc là cả đường tròn. Vận tốc của $\theta \mapsto \exp_p(r\xi(\theta))$ là $J(r)$, với trường Jacobi dọc theo $\gamma_\xi$ có $J(0) = 0$ và $J'(0) = \xi'(\theta)$ (@prop:jac-dexp). Trường này pháp tuyến với $|J'(0)| = 1$. Với $\theta \in A$, không có điểm liên hợp nào trên $(0, r]$. So sánh một đường trắc địa của $M_k^2$, trong vai trò của đa tạp có độ cong nhỏ hơn, với $\gamma_\xi$. Theo @thm:rtop-rauch, $|J(r)| \le \mathrm{sn}_k(r)$. Tích phân trên $A$ không quá $2\pi \, \mathrm{sn}_k(r)$. Nếu $r < \operatorname{inj}(p)$, thì $c(\xi) > r$ với mọi $\xi$.
:::

::: solution exr:rtop-revolution
1. Các trường Jacobi pháp tuyến dọc theo một kinh tuyến xuất phát từ tâm là các bội của $f(r)E$ với $E$ song song. Vậy $\operatorname{Hess} r(w, w) = \frac{f'}{f}$ với một vectơ đơn vị $w \perp \partial_r$, và $\operatorname{Hess} r(\partial_r, \cdot) = 0$. Đặt $W = f' \, \mathrm{sn}_k - f \, \mathrm{cs}_k$. Khi đó $W(0) = 0$ và $W' = f'' \, \mathrm{sn}_k + kf \, \mathrm{sn}_k = (k - K) f \, \mathrm{sn}_k \le 0$, chừng nào $r < D_k$. Vậy $W \le 0$, nghĩa là $\frac{f'}{f} \le \frac{\mathrm{cs}_k}{\mathrm{sn}_k}$. Cho $k > 0$ và giả sử $b > D_k$. Vì $W \le 0$, thương $\frac{f}{\mathrm{sn}_k}$ giảm trên $(0, D_k)$, nên nó luôn không quá $1$, và $f(D_k) \le 0$. Điều này sai. Vậy $r < D_k$ ở mọi nơi.
2. Đẳng thức tại $r_0$ có nghĩa là $W(r_0) = 0$. Vì $W$ giảm với $W(0) = 0$, nó bằng $0$ trên $[0, r_0]$. Vậy $W' = 0$ ở đó, và $K = k$.
:::

::: solution exr:rtop-equivalent
Ta cần $|a - b| \le d \le \min(a + b, 2D_k - a - b)$. Điều này được suy ra từ các giả thiết. Vậy theo @prop:rtop-cosines, góc $\alpha_0 = \angle_k(a, b, d)$ xác định, và $d = \operatorname{side}_k(a, b, \alpha_0)$. Hàm $\operatorname{side}_k(a, b, \cdot)$ tăng ngặt trên $[0, \pi]$. Vậy $\operatorname{side}_k(a, b, \alpha_0) \le \operatorname{side}_k(a, b, \alpha)$ đúng khi và chỉ khi $\alpha_0 \le \alpha$.

Điều này cũng cho phần 1 từ phần 2, đối với một bản lề có hai cạnh là đường trắc địa ngắn nhất và $a, b < D_k$. Giả sử khoảng cách giữa hai đầu mút $d > 0$ của nó thỏa mãn $a + b + d < 2D_k$. Nối hai đầu mút bằng một đường trắc địa ngắn nhất. Khi đó phần 2 cho $\alpha \ge \angle_k(a, b, d)$.
:::

::: solution exr:rtop-long-sides
Nhìn từ tâm của mặt cầu, một cạnh có độ dài $\pi$ ứng với góc $\frac{3}{2}\pi$. Cho $q = \frac23 e_3$, và cho các cạnh xuất phát theo các hướng $e_1$ và $e_2$. Điểm $\frac23(\cos\varphi \, e_3 + \sin\varphi \, e_i)$ với $\varphi = \frac32\pi$ là $-\frac23 e_i$. Vậy hai đầu mút là $-\frac23 e_1$ và $-\frac23 e_2$, với góc $\frac{\pi}{2}$ tại tâm và khoảng cách $\frac23 \cdot \frac{\pi}{2} = \frac{\pi}{3}$. Trong mặt cầu đơn vị, cả hai cạnh có độ dài $\pi$ kết thúc tại $-q$, nên $\operatorname{side}_1(\pi, \pi, \frac{\pi}{2}) = 0$. Ta có $K = \frac94 \ge 1$, và $b = \pi \le D_1$. Nhưng không cạnh nào ngắn nhất, vì đường kính là $\frac23\pi < \pi$.
:::

::: solution exr:rtop-angle-sum
Với $k = 0$, không có điều kiện nào về chu vi. Theo phần 2 của @thm:rtop-toponogov, mỗi góc ít nhất bằng góc của tam giác phẳng có cùng các cạnh, và các góc đó có tổng là $\pi$. Với $K \ge 1$ và ba cạnh có độ dài $1$, chu vi $3$ nhỏ hơn $2\pi$. Vậy mỗi góc ít nhất là $69.465°$, và tổng ít nhất là $208.39°$.
:::

::: solution exr:rtop-diameter-pi
Cho $\gamma$ là một đường trắc địa ngắn nhất từ $p$ đến $q$, có độ dài $\pi$, và cho $\alpha$ là góc giữa $\gamma'(0)$ và $c'(0)$. Theo @thm:rtop-toponogov với $k = 1$, $a = \pi$ và $b = t \le \pi$, ta được $d(q, c(t)) \le \operatorname{side}_1(\pi, t, \alpha)$. Theo @eq:rtop-cosines, $\cos \operatorname{side}_1(\pi, t, \alpha) = -\cos t$, nên số này là $\pi - t$ với mỗi $\alpha$. Mặt khác, $d(q, c(t)) \ge d(q, p) - d(p, c(t)) \ge \pi - t$. Vậy đẳng thức xảy ra. Với $t = \pi$, ta được $c(\pi) = q$. Ta cũng có $d(p, c(t)) \ge \pi - (\pi - t) = t$, nên $c$ ngắn nhất cho đến thời điểm $\pi$.
:::

::: solution exr:rtop-horoball
*Giới hạn.* Với $x \in M$, đặt $b_T(x) = d(\gamma(T), x) - T$. Với $T' > T$, ta có $d(\gamma(T'), x) \le d(\gamma(T), x) + T' - T$, nên $b_T(x)$ giảm theo $T$. Nó ít nhất là $-d(\gamma(0), x)$, vì $d(\gamma(T), \gamma(0)) = T$. Vậy giới hạn $b(x)$ tồn tại. Một điểm thuộc $B$ khi và chỉ khi $b_T(x) < 0$ với một $T > 0$ nào đó, và điều này đúng khi và chỉ khi $b(x) < 0$. Vậy $M \setminus B = \{b \ge 0\}$. Ta chứng minh rằng $b \circ c$ lõm. Nếu nó $\ge 0$ tại hai đầu mút của $[0, L]$, thì nó $\ge 0$ ở giữa chúng, và đây là khẳng định. Với $n = 1$, mỗi $M$ đầy đủ có một tia là $\mathbb{R}$, và ở đó khẳng định là rõ ràng. Cho $n \ge 2$, và cho $c$ có tốc độ đơn vị.

*Đạo hàm cấp hai.* Đặt $\ell_T(t) = d(\gamma(T), c(t))$ và cho $C$ là khoảng cách lớn nhất từ một điểm của $c$ đến $\gamma(0)$. Vậy $\ell_T \ge T - C$ trên $[0, L]$. Cho $T > C$. Theo @prop:rtop-support với $k = 0$, hàm $y = \frac12 \ell_T^2$ có $y'' \le 1$ theo nghĩa hàm tựa. Cho $z$ là một hàm tựa của $y$ tại $t_0$ với $z''(t_0) \le 2$. Khi đó $\sqrt{2z} \ge \ell_T$ ở gần $t_0$, với đẳng thức tại $t_0$, và
$$ (\sqrt{2z})''(t_0) = \frac{z''(t_0)}{\ell_T(t_0)} - \frac{z'(t_0)^2}{\ell_T(t_0)^3} \le \frac{2}{T - C} . $$
Vậy với $\eta = \frac{2}{T - C}$, hàm $h_T(t) - \frac{\eta}{2} t^2$, trong đó $h_T = \ell_T - T$, có đạo hàm cấp hai $\le 0$ theo nghĩa hàm tựa. Theo câu 2 của @chk:rtop-proof, nó lõm.

*Kết thúc.* Khi $T \to \infty$, ta có $\eta \to 0$ và $h_T \to b \circ c$ tại mỗi điểm. Một giới hạn của các hàm lõm là lõm. Vậy $b \circ c$ lõm.
:::

::: solution exr:rtop-closed-length
Theo @thm:rtop-klingenberg, $\operatorname{inj}(M) \ge \pi$. Cho $c \colon [0, \ell] \to M$ là một đường trắc địa có tốc độ đơn vị với $c(0) = c(\ell) = p$. Đặt $v = c'(0)$ và $w = -c'(\ell)$. Khi đó $c(t) = \exp_p(tv)$ và $c(\ell - t) = \exp_p(tw)$, nên
$$ \exp_p(\tfrac{\ell}{2} v) = c(\tfrac{\ell}{2}) = \exp_p(\tfrac{\ell}{2} w) . $$
Ta có $v \ne w$. Nếu không, $c(\ell - t) = c(t)$ với mọi $t$, và đạo hàm tại $t = \frac{\ell}{2}$ cho $c'(\frac{\ell}{2}) = 0$. Giả sử $\ell < 2\pi$. Khi đó $\frac{\ell}{2} v$ và $\frac{\ell}{2} w$ là hai vectơ khác nhau trong hình cầu mở bán kính $\operatorname{inj}(M)$, trên đó $\exp_p$ là đơn ánh. Đây là một mâu thuẫn. Vậy $\ell \ge 2\pi$. Với một đường trắc địa đóng, $w = -v$. Chứng minh không dùng giả thiết rằng $c$ không tự cắt.
:::

::: solution exr:rtop-two-balls
Cho $D_1$ và $D_2$ là hai hình cầu và $X$ là kết quả. Cho $Y$ là kết quả của phép dán bằng ánh xạ đồng nhất thay cho $h$. Không gian $Y$ đồng phôi với $S^n$: biến $x \in D_1$ thành $(x, \sqrt{1 - |x|^2})$ và $x \in D_2$ thành $(x, -\sqrt{1 - |x|^2})$. Đây là một song ánh liên tục từ một không gian compact lên một không gian Hausdorff.

Định nghĩa $H \colon D_1 \to D_1$ bởi $H(rx) = r \, h(x)$ với $0 \le r \le 1$ và $|x| = 1$. Nó liên tục, kể cả tại $0$ vì $|H(y)| = |y|$. Nghịch đảo của nó là $rx \mapsto r \, h^{-1}(x)$, nên $H$ là một phép đồng phôi và bằng $h$ trên biên. Cho $F \colon X \to Y$ là $H$ trên $D_1$ và là ánh xạ đồng nhất trên $D_2$. Với $x$ thuộc biên của $D_1$, điểm $F(x) = h(x)$ trong $D_1$ được dán trong $Y$ với $h(x)$ trong $D_2$, và điểm này là ảnh của điểm được dán với $x$ trong $X$. Vậy $F$ được định nghĩa tốt và liên tục. Nó là song ánh, $X$ compact và $Y$ là Hausdorff. Vậy $F$ là một phép đồng phôi.

Chứng minh này không cho một vi phôi. Nếu $h$ là một vi phôi, thì nói chung $H$ không khả vi tại $0$: đạo hàm của nó tại đó sẽ là một ánh xạ tuyến tính bằng $h$ trên các vectơ đơn vị. Thực ra, có những đa tạp được dán theo cách này từ hai hình cầu mà không vi phôi với một mặt cầu.
:::

::: solution exr:rtop-count
1. Với hai trong các vectơ, $|v_i - v_j|^2 = 2 - 2\cos\alpha \ge 1$. Vậy các hình cầu mở bán kính $\frac12$ quanh $v_1, \dots, v_m$ rời nhau. Chúng cũng rời hình cầu bán kính $\frac12$ quanh $0$, vì $|v_i| = 1$. Tất cả $m + 1$ hình cầu nằm trong hình cầu bán kính $\frac32$ quanh $0$. Vậy $(m + 1)(\frac12)^n \le (\frac32)^n$.
2. Sắp thứ tự các vectơ theo góc của chúng trong $[0, 2\pi)$. Nếu $m \ge 2$, thì $m$ hiệu của các vectơ kề nhau, kể cả hiệu từ vectơ cuối đến vectơ đầu, có tổng là $360°$, và mỗi hiệu ít nhất là $60°$. Vậy $m \le 6$. Sáu vectơ đơn vị tại các góc $0°, 60°, \dots, 300°$ cho thấy rằng $6$ có thể xảy ra.
:::

::: solution exr:rtop-perimeter
Cho $q = c(0)$ và $r = c(b)$ là hai đầu mút của $c$, với $d(p, q) = a$, $d(p, r) = d$ và $d(q, r) = b$. Đặt $\ell(t) = d(p, c(t))$. Theo @thm:svar-bonnet-myers, mọi khoảng cách không quá $\pi$.

*Trường hợp thứ nhất: $\ell(s) = \pi$ với một $s \in [0, b]$.* Cả hai phần của $c$ là các đường trắc địa xuất phát từ $c(s)$. Theo @exr:rtop-diameter-pi, đối với các điểm $c(s)$ và $p$, ta có $\ell(t) = \pi - |t - s|$ trên $[0, b]$. Vậy $a = \pi - s$ và $d = \pi - (b - s)$, và $a + b + d = 2\pi$. Đường kính là $\pi$.

*Trường hợp thứ hai: $b = \pi$.* Theo cùng bài tập đó, đối với $q$ và $r$, một đường trắc địa ngắn nhất từ $q$ đến $p$ thỏa mãn $d(r, p) = \pi - a$. Vậy $a + b + d = 2\pi$, và đường kính là $\pi$.

*Trường hợp thứ ba: $\ell < \pi$ trên $[0, b]$ và $b < \pi$.* Giả sử $a + b + d \ge 2\pi$. Đặt $s_1 = \pi - a > 0$. Vì $a + b \ge 2\pi - d > \pi$, ta có $s_1 < b$. Theo @prop:rtop-support, hàm $y = 1 - \cos\ell$ thỏa mãn $y'' + y \le 1$ theo nghĩa hàm tựa. Hàm $\varphi(t) = -\cos(t - s_1)$ thỏa mãn $\varphi'' + \varphi = 0$. Vậy $u = \varphi - \cos\ell = y - 1 + \varphi$ thỏa mãn $u'' + u \le 0$ theo nghĩa hàm tựa. Tại hai đầu mút
$$ u(0) = -\cos(\pi - a) - \cos a = 0 , \qquad u(b) = \cos(a + b) - \cos d . $$
Ta có $\pi < a + b < 2\pi$ và $\cos(a + b) = \cos(2\pi - a - b)$ với $0 < 2\pi - a - b \le d < \pi$. Vậy $u(b) \ge 0$. Theo @lem:rtop-minimum với $k = 1$ và $b < \pi$, ta được $u \ge 0$ trên $[0, b]$. Tại $s_1$, điều này nói rằng $\cos\ell(s_1) \le \varphi(s_1) = -1$. Vậy $\ell(s_1) = \pi$, trái với giả thiết của trường hợp này.

Vậy trong trường hợp thứ ba $a + b + d < 2\pi$, còn trong hai trường hợp kia tổng là $2\pi$ và đường kính là $\pi$. Điều này chứng minh cả hai phần.
:::

::: solution exr:rtop-diameter-limit
1. Trong $\mathbb{R}P^n$ với $K = 1$, khoảng cách giữa các đường thẳng $[x]$ và $[y]$ với các vectơ đơn vị là $\arccos|\langle x, y \rangle|$, với giá trị lớn nhất $\frac{\pi}{2}$. Nhóm $\pi_1(\mathbb{R}P^n)$ có hai phần tử, còn $S^n$ đơn liên với $n \ge 2$. Trong $\mathbb{C}P^n$ với $1 \le K \le 4$, khoảng cách là $\arccos|\langle z, w \rangle_{\mathbb{C}}|$ (@ex:rgeo-cpn), lại với giá trị lớn nhất $\frac{\pi}{2}$. Với $n \ge 2$, đồng điều $H_2(\mathbb{C}P^n) \cong \mathbb{Z}$ không phải là đồng điều của $S^{2n}$.
2. Không gian thương $M = S^n/\Gamma$ đầy đủ và liên thông với $K = 1$. Nếu đường kính của nó lớn hơn $\frac{\pi}{2}$, thì nó sẽ đồng phôi với $S^n$ theo @thm:rtop-grove-shiohama, và do đó đơn liên. Nhưng $S^n \to M$ là phủ phổ dụng, và $\pi_1(M) \cong \Gamma \ne \{1\}$.
3. Đặt $a = d(p, x)$, $b = d(q, x)$, và cho $u'$ là vectơ ban đầu của một đường trắc địa ngắn nhất từ $x$ đến $q$. Vì $x$ tới hạn, có $u \in \Gamma_x$ với $\langle u, u' \rangle \ge 0$. Theo @thm:rtop-toponogov
$$ 0 = \cos d(p, q) \ge \cos a \cos b + \sin a \sin b \cos\alpha \ge \cos a \cos b \ge 0 , $$
    vì $0 < a, b \le \frac{\pi}{2}$. Vậy $\cos a \cos b = 0$, và một trong hai số $a$ và $b$ là $\frac{\pi}{2}$.
4. Trong cả hai không gian: điểm $p$ và mọi điểm ở khoảng cách $\frac{\pi}{2}$ đến $p$. Nếu $0 < d(p, x) < \frac{\pi}{2}$, thì $x \notin \operatorname{Cut}(p)$ và $\Gamma_x$ có một phần tử, nên $x$ chính quy. Cho $d(p, x) = \frac{\pi}{2}$. Trong $\mathbb{R}P^n$ có hai đường trắc địa ngắn nhất từ $x$ đến $p$, với các hướng ngược nhau, nên $x$ tới hạn. Trong $\mathbb{C}P^n$, cho $x = [w]$ và $p = [z]$ với các vectơ đơn vị $z \perp w$ đối với tích phức. Các đường trắc địa $[\cos t \, w + \sin t \, e^{is} z]$ dẫn từ $x$ đến $p$, và chúng ứng với các vectơ nằm ngang $e^{is}z$. Nếu $v$ nằm ngang tại $w$, thì một trong hai vectơ $\pm z$ có tích trong thực $\ge 0$ với nó. Vậy $x$ tới hạn. Nhiều điểm ở khoảng cách lớn nhất là tới hạn, và dòng từ $p$ đến một điểm $q$ không tồn tại.
:::

::: solution exr:rtop-thousand
Phép thử `TestThousandHinges` trong `examples/G8/comparison` làm điều này. Các điểm là các điểm ngẫu nhiên theo phân phối chuẩn, được chiếu lên mặt ellipsoid. Các cạnh nằm giữa $0.25$ và $1.25$, nên $a + b < 2.5133$, và góc nằm giữa $0.05\pi$ và $\pi$. Bước là $h = 0.1$, với sai số của khoảng cách nhỏ hơn $10^{-5}$. Tất cả $1000$ khoảng cách giữa hai đầu mút nằm giữa $\operatorname{side}_k$ với $k = 1.5625$ và với $k = 0.30864$. Lấy vị trí là $0$ tại giá trị thứ nhất và là $1$ tại giá trị thứ hai. Các vị trí đi từ $0.0531$ đến $0.9974$. Vậy trên mặt này cả hai cận gần như đạt được.
:::

::: solution exr:rtop-lean
Trên khoảng mở, thương có đạo hàm $\frac{f'g - fg'}{g^2} \ge 0$. Khoảng này lồi, và một hàm trên một tập lồi của $\mathbb{R}$ có đạo hàm $\ge 0$ ở phần trong thì tăng.

```lean
example (f g : ℝ → ℝ) (b : ℝ) (hf : Differentiable ℝ f) (hg : Differentiable ℝ g)
    (hpos : ∀ t ∈ Set.Ioo 0 b, 0 < g t)
    (hW : ∀ t ∈ Set.Ioo 0 b, 0 ≤ deriv f t * g t - f t * deriv g t) :
    MonotoneOn (fun t => f t / g t) (Set.Ioo 0 b) := by
  apply monotoneOn_of_deriv_nonneg (convex_Ioo 0 b)
  · exact hf.continuous.continuousOn.div hg.continuous.continuousOn
      fun t ht => (hpos t ht).ne'
  · rw [interior_Ioo]
    exact fun t ht => ((hf t).div (hg t) (hpos t ht).ne').differentiableWithinAt
  · rw [interior_Ioo]
    intro t ht
    have h : deriv (fun t => f t / g t) t =
        (deriv f t * g t - f t * deriv g t) / g t ^ 2 :=
      deriv_div (hf t) (hg t) (hpos t ht).ne'
    rw [h]
    exact div_nonneg (hW t ht) (sq_nonneg _)
```
:::
