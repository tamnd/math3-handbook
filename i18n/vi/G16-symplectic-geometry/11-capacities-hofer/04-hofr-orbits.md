---
title: "Quỹ đạo đóng trên nhiều mức"
source: content/G16-symplectic-geometry/11-capacities-hofer/04-hofr-orbits.md
source_hash: "9e2f252b"
translator: agent
reviewed_by: ""
---

Một dung lượng chặn giá trị lớn nhất của các hàm không có quỹ đạo nhanh. Bây giờ ta lật ngược điều này. Nếu một họ các mức của một hàm nằm trong một tập có dung lượng hữu hạn, thì nhiều mức trong số đó mang các quỹ đạo đóng. Điều này chứng minh giả thuyết Weinstein cho các siêu mặt kiểu tiếp xúc trong $\mathbb{R}^{2n}$, như Chương 8 đã hứa.

## Một tập trù mật các mức

Một *quỹ đạo đóng* của một trường $X$ là một nghiệm $x$ của $x' = X(x)$ không phải là hằng và có $x(T) = x(0)$ với một $T > 0$ nào đó. Trên một mức chính quy của $F$ các quỹ đạo của $X_F$ là các đường đặc trưng (@prop:hflw-characteristics). Vậy một quỹ đạo đóng của $X_F$ trên mức đó vạch ra một đường đặc trưng đóng.

::: theorem thm:hofr-dense-orbits (Quỹ đạo đóng trên một tập trù mật các mức) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic, cho $F \colon M \to \mathbb{R}$ là trơn, và cho $e > 0$. Giả sử $F^{-1}([-e, e])$ là compact và không chứa điểm tới hạn nào của $F$, $F^{-1}(0)$ khác rỗng, và $c_{HZ}(F^{-1}((-e, e))) < \infty$. Khi đó các số $t \in (-e, e)$ mà $F^{-1}(t)$ mang một quỹ đạo đóng của $X_F$ lập thành một tập con trù mật của $(-e, e)$.
:::

::: proof
Cho $U = F^{-1}((-e, e))$.

*Mọi mức đều khác rỗng.* Trên $U$ ánh xạ $F$ không có điểm tới hạn, nên $F(U)$ là mở theo định lý hàm ngược. Với $[a, b] \subset (-e, e)$ tập $F(U) \cap [a, b] = F(F^{-1}([a, b]))$ là compact, vì $F^{-1}([a, b])$ là một tập con đóng của một tập compact. Vậy $F(U)$ cũng đóng trong $(-e, e)$. Nó chứa $0$, và $(-e, e)$ là liên thông. Do đó $F(U) = (-e, e)$.

*Một hàm trên một dải các mức.* Cho $-e < \alpha < \beta < e$, và giả sử không mức $F^{-1}(t)$ nào với $\alpha < t < \beta$ mang một quỹ đạo đóng. Chọn $m > c_{HZ}(U)$. Theo @lem:pou-step có một hàm trơn $f \colon \mathbb{R} \to [0, m]$ với giá là một tập con compact của $(\alpha, \beta)$, và với $f = m$ trên một khoảng mở. Đặt $H = f \circ F$.

Giá của $H$ nằm trong $F^{-1}(\operatorname{supp} f)$, một tập con đóng của $F^{-1}([-e, e])$. Vậy nó là compact, và nó nằm trong $U$. Ta có $0 \le H \le m$. Vì mọi mức trong $(-e, e)$ đều khác rỗng, $H = m$ trên một tập mở khác rỗng, và $H = 0$ trên tập mở khác rỗng $F^{-1}((-e, \alpha))$.

*Các quỹ đạo của $H$.* Ta có $dH = f'(F)\,dF$, vậy $X_H = f'(F)X_F$. Ngoài ra $dF(X_F) = \omega(X_F, X_F) = 0$, vậy $F$ là hằng trên mỗi nghiệm của $x' = X_H(x)$. Cho $x$ là một nghiệm như vậy mà không phải là hằng, với $F(x(t)) = t_1$. Khi đó $x' = f'(t_1)X_F(x)$ với $f'(t_1) \ne 0$. Vậy $t_1$ nằm trong $(\alpha, \beta)$, và $y(s) = x(s/f'(t_1))$ là nghiệm của $y' = X_F(y)$. Nếu $x(T) = x(0)$ với $T > 0$, thì $y(|f'(t_1)|T) = y(0)$. Vậy mức của $t_1$ mang một quỹ đạo đóng, điều mà ta đã loại trừ. Do đó $H$ không có quỹ đạo đóng nào cả, và $H$ chấp nhận được đối với $U$. Điều này cho $m = m(H) \le c_{HZ}(U)$, một mâu thuẫn.

Vậy mọi khoảng $(\alpha, \beta) \subseteq (-e, e)$ chứa một mức có một quỹ đạo đóng.
:::

Các mức không nhất thiết liên thông, và chúng không nhất thiết là biên của một miền. Quỹ đạo trên mức của $t_1$ có chu kỳ $|f'(t_1)|T$, và chứng minh không cho cận nào cho chu kỳ này, vì độ dốc của $f$ không được kiểm soát. @fig:hofr-levels cho thấy hàm $f$ và dải các mức nơi nó sống.

::: figure fig:hofr-levels {fig=g16-hofr-levels width=0.95}
(a) Hàm $f$ của chứng minh, với giá trong $(\alpha, \beta)$ và phần phẳng ở độ cao $m$. Đường nét đứt là mức $m$. (b) Các mức $F = t$ gần đường elip $S = \{ F = 0 \}$ với $F = \frac14q^2 + p^2 - 1$. Dải màu xám là giá của $H = f \circ F$, và bốn đường cong là các mức với $t = -.4, -.2, .2, .4$.
:::

## Các mức trong một không gian pha

Trong $\mathbb{R}^{2n}$ mọi tập bị chặn có dung lượng hữu hạn, vì nó nằm trong một hình cầu $B^{2n}(R)$ và $c_{HZ}(B^{2n}(R)) = \pi R^2$. Vậy ta chỉ cần một họ compact các mức gần một mức compact.

::: lemma lem:hofr-tube (Một ống các mức) {lean="none: Mathlib has no flows of vector fields on manifolds"}
Cho $H \colon \mathbb{R}^{2n} \to \mathbb{R}$ là trơn, và cho $S = H^{-1}(c)$ là compact, khác rỗng và không có điểm tới hạn. Khi đó có $e > 0$, một tập mở $N \supseteq S$ với bao đóng compact và một vi phôi địa phương đơn ánh $\Psi \colon S \times (-e, e) \to \mathbb{R}^{2n}$ lên $N$ với $\Psi(x, 0) = x$ và $H(\Psi(x, t)) = c + t$.
:::

::: proof
Tập $O$ các điểm mà $dH \ne 0$ là mở và chứa $S$. Chọn các tập compact $C \subset C' \subset O$ sao cho $S$ nằm trong phần trong của $C$ và $C$ nằm trong phần trong của $C'$. Theo @prop:pou-cutoff có một hàm trơn $\chi$ với giá trong $C'$ và $\chi = 1$ trên $C$. Trường $Y = \chi\nabla H/|\nabla H|^2$, được mở rộng bằng $0$, là trơn với giá compact. Vậy dòng $\psi_t$ của nó xác định với mọi $t$. Cho $b$ là một cận của $|Y|$, và cho $d > 0$ là khoảng cách từ $S$ đến phần bù của phần trong của $C$. Khi đó $|\psi_t(x) - x| \le b|t|$. Đặt $e = d/(2b)$. Với $x \in S$ và $|t| < e$ đường cong $\psi_s(x)$, $0 \le s \le t$, ở lại trong $C$, nơi mà $dH(Y) = 1$. Vậy $H(\psi_t(x)) = c + t$.

Cho $\Psi(x, t) = \psi_t(x)$. Nó là đơn ánh: $H$ xác định $t$, và $\psi_t$ là đơn ánh. Ánh xạ $\psi_t$ đưa $S$ vào trong mức của $c + t$, nên $d\psi_t$ đưa $T_xS$ vào trong không gian tiếp xúc của mức này. Vectơ $Y$ không tiếp xúc với mức này, vì $dH(Y) = 1$. Vậy đạo hàm của $\Psi$ là đơn ánh, và $\Psi$ là một vi phôi địa phương. Ảnh $N$ của nó là mở. Với $|t| \le e$ ta có $|\psi_t(x) - x| \le d/2$, nên bao đóng của $N$ nằm trong tập compact $\Psi(S \times [-e, e]) \subseteq C$.
:::

::: corollary cor:hofr-levels-rn (Các mức gần một mức compact) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Cho $H \colon \mathbb{R}^{2n} \to \mathbb{R}$ là trơn, và cho $H^{-1}(c)$ là compact, khác rỗng và không có điểm tới hạn. Khi đó có $e > 0$ sao cho các mức $H^{-1}(t)$ với một tập trù mật các số $t \in (c - e, c + e)$ mang các quỹ đạo đóng của $X_H$.
:::

::: proof
Lấy $e$ và $N$ từ @lem:hofr-tube, và áp dụng @thm:hofr-dense-orbits trên đa tạp symplectic $(N, \omega_0)$ cho $F = H - c$ và một số $e' < e$. Tập $F^{-1}([-e', e']) = \Psi(S \times [-e', e'])$ là compact và không có điểm tới hạn. Tập $F^{-1}((-e', e'))$ nằm trong một hình cầu $B^{2n}(R)$, nên dung lượng của nó trong $N$ nhiều nhất là $\pi R^2$ theo @prop:hofr-hz-monotone. Trường của $F$ trên $N$ là $X_H$. Vậy với một tập trù mật các số $t \in (c - e', c + e')$ có các quỹ đạo đóng của $X_H$ trên $H^{-1}(t)$.
:::

Đây là phát biểu mà Chương 3 đã báo trước. Định lý của Ginzburg và Gürel, được dẫn ở đó, cho thấy ta không thể nói "mọi mức": họ tìm được một hàm thuộc lớp $C^2$ trên $\mathbb{R}^4$, là một ánh xạ riêng, với một mức chính quy không mang quỹ đạo đóng nào [@ginzburggurel2003]. Năm 1990 Struwe chứng minh nhiều hơn tính trù mật. Với một hàm trơn có một mức chính quy compact, hầu như mọi mức ở gần đó mang một quỹ đạo đóng, theo nghĩa độ đo Lebesgue [@struwe1990].

## Các siêu mặt kiểu tiếp xúc

Với một siêu mặt kiểu tiếp xúc, mọi mức ở gần nó trông như nhau, và do đó một quỹ đạo đóng ở gần cho một quỹ đạo đóng trên siêu mặt.

::: theorem thm:hofr-weinstein-rn (Viterbo) {lean="none: Mathlib has no symplectic manifolds"}
Cho $S \subset \mathbb{R}^{2n}$ là một siêu mặt compact khác rỗng kiểu tiếp xúc. Khi đó $S$ có một đường đặc trưng đóng.
:::

::: proof
Cho $Z$ là một trường vectơ Liouville gần $S$ và hoành với $S$, và cho $\alpha$ là hạn chế của $i_Z\omega_0$ trên $S$. Theo @prop:cntc-contact-type có $\varepsilon > 0$ và một vi phôi $\Psi$ từ $(-\varepsilon, \varepsilon) \times S$ lên một tập mở $N \supseteq S$ với $\Psi(0, x) = x$ và $\Psi^*\omega_0 = d(e^s\alpha)$.

*Trường của $s$.* Trên $(-\varepsilon, \varepsilon) \times S$ cho $\Omega = d(e^s\alpha) = e^s(ds \wedge \alpha + d\alpha)$, và cho $R$ là trường Reeb của $\alpha$, với $\alpha(R) = 1$ và $i_Rd\alpha = 0$. Ta xem $R$ là một trường trên tích không có thành phần theo hướng của $s$. Khi đó
$$ i_{e^{-s}R}\Omega = ds(R)\,\alpha - \alpha(R)\,ds + i_Rd\alpha = -ds . $$ {#eq:hofr-reeb-level}
Vậy trường của hàm $s$ đối với $\Omega$ là $-e^{-s}R$. Trên mỗi mức $\{ t \} \times S$ các quỹ đạo của nó là các quỹ đạo Reeb của $\alpha$, chạy lùi với tốc độ không đổi $e^{-t}$. Nói riêng, các quỹ đạo đóng trên $\{ t \} \times S$ là cùng các đường cong với mọi $t$.

*Dung lượng.* Cho $0 < e < \varepsilon$, và cho $F = s \circ \Psi^{-1}$ trên $N$. Tập $F^{-1}([-e, e]) = \Psi([-e, e] \times S)$ là compact, $dF \ne 0$ trên đó, và $F^{-1}(0) = S$. Tập $F^{-1}((-e, e))$ bị chặn, nên dung lượng của nó trong $(N, \omega_0)$ là hữu hạn theo @prop:hofr-hz-monotone. Theo @thm:hofr-dense-orbits có một mức $F^{-1}(t)$ mang một quỹ đạo đóng của $X_F$.

*Trở lại $S$.* Ánh xạ $\Psi$ chuyển $\Omega$ thành $\omega_0$ và $s$ thành $F$, nên nó đưa các quỹ đạo của $-e^{-s}R$ đến các quỹ đạo của $X_F$. Vậy $\alpha$ có một quỹ đạo Reeb đóng trên $S$, và theo phần 2 của @prop:cntc-contact-type đường cong của nó là một đường đặc trưng đóng của $S$.
:::

Dòng Liouville giải thích bước cuối mà không cần công thức. Ánh xạ tại thời điểm $s$ của nó nhân $\omega_0$ với $e^s$, nên nó đưa các đường thẳng hạt nhân của $\omega_0$ trên một mức đến các đường thẳng hạt nhân trên một mức khác, và các đường đặc trưng đóng đến các đường đặc trưng đóng. Chương 8 liệt kê những gì đã biết về giả thuyết Weinstein trong trường hợp tổng quát (@sec:cntc-weinstein).

::: check chk:hofr-orbits
1. Cho $F = \pi|z|^2 - 1$ trên $\mathbb{R}^{2n}$. Những mức nào mang các quỹ đạo đóng, và chu kỳ của chúng là bao nhiêu?
2. Chứng minh của @thm:hofr-dense-orbits dùng việc $F^{-1}(0)$ khác rỗng ở đâu?
3. Chứng tỏ rằng một siêu mặt compact lồi $S \subset \mathbb{R}^{2n}$ bao quanh $0$, với các mặt phẳng tiếp xúc không đi qua $0$, là siêu mặt kiểu tiếp xúc với $Z(z) = \frac12z$.
:::
