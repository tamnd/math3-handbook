---
title: "Nguyên lý bất biến LaSalle"
source: content/N4-ordinary-differential-equations/10-lyapunov/05-lyap-lasalle.md
source_hash: "07563e40"
translator: agent
reviewed_by: ""
---

Với con lắc tắt dần $x_1' = x_2$, $x_2' = -\sin x_1 - b x_2$, năng lượng có $\dot E = -b x_2^2$, triệt tiêu trên toàn bộ trục $x_1$. Vậy $E$ không phải là một hàm Lyapunov chặt, và @thm:lyap-asymptotic không áp dụng được. Dù vậy, @fig:lyap-opening cho thấy điều xảy ra: năng lượng giảm với những bậc phẳng, vào những thời điểm nghiệm cắt trục $x_1$. Một nghiệm không thể ở lại trên trục, vì trường cắt ngang trục trừ tại các điểm cân bằng. Vậy năng lượng tiếp tục giảm, và nghiệm dần tới $\mathbf{0}$. Nguyên lý bất biến LaSalle biến lập luận này thành một định lý: một nghiệm dần tới phần của tập $\dot V = 0$ mà một quỹ đạo trọn vẹn có thể ở lại trong đó.

## Điểm giới hạn của một nghiệm

Cho $\boldsymbol{\xi} \in W$ là một điểm có nghiệm tồn tại với mọi $t \ge 0$. Một điểm $\mathbf{q}$ là một điểm giới hạn của nghiệm này nếu có các thời điểm $t_k \to \infty$ với $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$. Ta viết $\omega(\boldsymbol{\xi})$ cho tập các điểm này. Chương 12 gọi nó là tập giới hạn $\omega$ và nghiên cứu nó trong mặt phẳng. Ở đây ta cần bốn tính chất của nó.

::: lemma lem:lyap-limit-set (Các điểm giới hạn của một nghiệm bị chặn)
Cho $\boldsymbol{\xi} \in W$, và giả sử $\varphi_t(\boldsymbol{\xi})$ tồn tại và nằm trong một tập compact $K \subseteq W$ với mọi $t \ge 0$. Khi đó $\omega(\boldsymbol{\xi})$ khác rỗng, compact và nằm trong $K$. Nó bất biến, và nghiệm đi qua mỗi điểm của nó tồn tại với mọi $t \in \mathbb{R}$. Khoảng cách từ $\varphi_t(\boldsymbol{\xi})$ tới $\omega(\boldsymbol{\xi})$ dần tới $0$ khi $t \to \infty$.
:::

::: proof
Viết $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. Dãy $\mathbf{x}(k)$, $k = 1, 2, \dots$, nằm trong $K$, nên có một dãy con hội tụ tới một điểm của $K$, và điểm này thuộc $\omega(\boldsymbol{\xi})$. Mỗi điểm của $\omega(\boldsymbol{\xi})$ là giới hạn của các điểm thuộc $K$, nên $\omega(\boldsymbol{\xi}) \subseteq K$.

Tập này đóng. Cho $\mathbf{q}_j \in \omega(\boldsymbol{\xi})$ dần tới $\mathbf{q}$. Với mỗi $j$ chọn một thời điểm $s_j > j$ với $\lVert \mathbf{x}(s_j) - \mathbf{q}_j \rVert < 1/j$. Khi đó $\mathbf{x}(s_j) \to \mathbf{q}$, nên $\mathbf{q} \in \omega(\boldsymbol{\xi})$. Một tập con đóng của tập compact $K$ là compact.

Tập này bất biến. Cho $\mathbf{q} \in \omega(\boldsymbol{\xi})$ với $\mathbf{x}(t_k) \to \mathbf{q}$, và cho $s$ thuộc khoảng $J(\mathbf{q})$ của nghiệm cực đại đi qua $\mathbf{q}$. Miền xác định của dòng là tập mở và dòng liên tục trên đó (@prop:dep-flow-continuous). Vậy với $k$ lớn, điểm $\varphi_s(\mathbf{x}(t_k))$ được xác định, và nó dần tới $\varphi_s(\mathbf{q})$. Theo tính chất dòng (@thm:exu-flow), $\varphi_s(\mathbf{x}(t_k)) = \mathbf{x}(s + t_k)$, và $s + t_k \to \infty$. Vậy $\varphi_s(\mathbf{q}) \in \omega(\boldsymbol{\xi}) \subseteq K$. Do đó nghiệm đi qua $\mathbf{q}$ ở lại trong tập compact $K$ trên toàn bộ $J(\mathbf{q})$, và @thm:exu-blowup cho $J(\mathbf{q}) = \mathbb{R}$.

Khoảng cách dần tới $0$. Nếu không, có một $\varepsilon > 0$ và các thời điểm $t_k \to \infty$ sao cho $\mathbf{x}(t_k)$ cách $\omega(\boldsymbol{\xi})$ một khoảng ít nhất $\varepsilon$. Một dãy con của $\mathbf{x}(t_k)$ hội tụ, và giới hạn của nó vừa nằm trong $\omega(\boldsymbol{\xi})$ vừa cách tập này ít nhất $\varepsilon$. Đây là một mâu thuẫn.
:::

## Nguyên lý bất biến

Hợp của các tập bất biến là bất biến. Vậy mỗi tập $E \subseteq W$ chứa một tập con bất biến lớn nhất: hợp của mọi tập con bất biến của $E$. Tập này có thể rỗng.

::: theorem thm:lyap-lasalle (Nguyên lý bất biến LaSalle)
Cho $V \colon U \to \mathbb{R}$ thuộc lớp $C^1$ trên một tập mở $U \subseteq W$, và cho $\Omega \subseteq U$ compact và bất biến dương, với $\dot V(\mathbf{x}) \le 0$ với mọi $\mathbf{x} \in \Omega$. Cho $E = \{ \mathbf{x} \in \Omega : \dot V(\mathbf{x}) = 0 \}$, và cho $M$ là tập con bất biến lớn nhất của $E$. Khi đó với mọi $\boldsymbol{\xi} \in \Omega$, khoảng cách từ $\varphi_t(\boldsymbol{\xi})$ tới $M$ dần tới $0$ khi $t \to \infty$.
:::

::: proof
Kế hoạch: $V$ không đổi trên các điểm giới hạn, nên đạo hàm của nó triệt tiêu ở đó, và các điểm giới hạn tạo thành một tập bất biến.

Cho $\boldsymbol{\xi} \in \Omega$ và $\mathbf{x}(t) = \varphi_t(\boldsymbol{\xi})$. Nghiệm ở lại trong tập compact $\Omega$, nên nó tồn tại với mọi $t \ge 0$ theo @thm:exu-blowup. Theo @eq:lyap-chain và $\dot V \le 0$ trên $\Omega$, hàm $v(t) = V(\mathbf{x}(t))$ không tăng. Nó bị chặn dưới bởi giá trị nhỏ nhất của $V$ trên $\Omega$, nên nó dần tới một giới hạn $L$.

Cho $\mathbf{q} \in \omega(\boldsymbol{\xi})$, với $\mathbf{x}(t_k) \to \mathbf{q}$. Vì $\Omega$ đóng, $\mathbf{q} \in \Omega$, và do tính liên tục $V(\mathbf{q}) = \lim v(t_k) = L$. Vậy $V = L$ trên $\omega(\boldsymbol{\xi})$. Theo @lem:lyap-limit-set, $\varphi_s(\mathbf{q}) \in \omega(\boldsymbol{\xi})$ với mọi $s$, nên $V(\varphi_s(\mathbf{q})) = L$ với mọi $s$. Đạo hàm của hằng số này tại $s = 0$ là $\dot V(\mathbf{q}) = 0$ theo @eq:lyap-chain, nên $\mathbf{q} \in E$. Do đó $\omega(\boldsymbol{\xi})$ là một tập con bất biến của $E$, và $\omega(\boldsymbol{\xi}) \subseteq M$. Theo @lem:lyap-limit-set, khoảng cách từ $\mathbf{x}(t)$ tới $\omega(\boldsymbol{\xi})$ dần tới $0$, và khoảng cách tới tập lớn hơn $M$ cũng vậy.
:::

Định lý không đòi hỏi gì về dấu của $V$, và $V$ không nhất thiết có cực tiểu ở đâu cả. Tập $\Omega$ thường là một tập mức dưới $\{ V \le c \}$, bất biến dương theo phần đầu của chứng minh @prop:lyap-sublevel khi nó compact. Để nghiên cứu tính ổn định, ta dùng định lý dưới dạng sau.

::: corollary cor:lyap-lasalle-asymptotic (Ổn định tiệm cận khi không có hàm chặt)
Cho $\mathbf{p}$ là một điểm cân bằng, và cho $V \colon U \to \mathbb{R}$ là một hàm Lyapunov tại $\mathbf{p}$. Giả sử không có quỹ đạo nào khác $\{ \mathbf{p} \}$ nằm trong tập $Z = \{ \mathbf{x} \in U : \dot V(\mathbf{x}) = 0 \}$. Khi đó $\mathbf{p}$ ổn định tiệm cận.
:::

::: proof
Điểm $\mathbf{p}$ ổn định theo @thm:lyap-stability. Chọn $\varepsilon > 0$ với $\overline{B}_\varepsilon \subseteq U$, cho $m > 0$ là giá trị nhỏ nhất của $V$ trên mặt cầu $S_\varepsilon$, và cố định $c \in (0, m)$. Cho $\Omega = \{ \mathbf{x} \in \overline{B}_\varepsilon : V(\mathbf{x}) \le c \}$, một tập compact. Một nghiệm xuất phát trong $\Omega$ không thể tới $S_\varepsilon$: tại thời điểm đầu tiên trên $S_\varepsilon$ nó sẽ có $V \le c < m$, như trong chứng minh @thm:lyap-stability. Vậy nó ở lại trong $B_\varepsilon$ với $V \le c$, và $\Omega$ bất biến dương. Mỗi tập con bất biến của $Z \cap \Omega$ chứa, cùng với mỗi điểm, toàn bộ quỹ đạo của điểm đó, nên nó là $\emptyset$ hoặc $\{ \mathbf{p} \}$. Theo @thm:lyap-lasalle mọi nghiệm xuất phát trong $\Omega$ dần tới $\mathbf{p}$. Tập $\Omega$ chứa tập mở $\{ \mathbf{x} \in B_\varepsilon : V(\mathbf{x}) < c \}$, tập này chứa $\mathbf{p}$, và do đó chứa một hình cầu $B_\eta$.
:::

## Các ví dụ

::: example ex:lyap-damped-pendulum (Con lắc tắt dần)
Cho $b > 0$, và xét $x_1' = x_2$, $x_2' = -\sin x_1 - b x_2$ trên $U = \{ \mathbf{x} : |x_1| < \pi \}$. Năng lượng $E = \frac12 x_2^2 + 1 - \cos x_1$ là một hàm Lyapunov tại $\mathbf{0}$ trên $U$, với $\dot E = -b x_2^2$. Vậy $Z$ là đoạn $x_2 = 0$, $|x_1| < \pi$. Trên một quỹ đạo nằm trong $Z$ ta có $x_2 = 0$ với mọi $t$, do đó $x_2' = -\sin x_1 = 0$ và $x_1 = 0$. Vậy quỹ đạo duy nhất trong $Z$ là điểm cân bằng, và @cor:lyap-lasalle-asymptotic chứng tỏ $\mathbf{0}$ ổn định tiệm cận.

Định lý còn cho một miền nằm trong miền hút. Với $c < 2$, tập $\Omega = \{ \mathbf{x} \in U : E(\mathbf{x}) \le c \}$ là compact, vì $E \ge 2$ tại những nơi có $|x_1| = \pi$. Nó bất biến dương, vì $E$ không tăng dọc theo các nghiệm và một nghiệm trong $\Omega$ không thể tới các đường thẳng $|x_1| = \pi$. Tập con bất biến duy nhất của nó trong $\{ x_2 = 0 \}$ là $\{ \mathbf{0} \}$. Vậy mọi nghiệm xuất phát trong $U$ với $E < 2$ đều dần tới $\mathbf{0}$. Đây là miền nằm bên trong hai đường phân lưu của con lắc không ma sát.
:::

::: example ex:lyap-lasalle-circle (Một nghiệm có thể dần tới một quỹ đạo đóng)
Xét
$$ x_1' = x_2 , \qquad x_2' = -x_1 + x_2 (1 - x_1^2 - x_2^2) , $$ {#eq:lyap-lasalle-system}
và viết $r^2 = x_1^2 + x_2^2$. Khi đó $\frac{d}{dt} r^2 = 2 x_2^2 (1 - r^2)$. Vậy đường tròn đơn vị là một tập bất biến: trên đó trường là $(x_2, -x_1)$, và nghiệm $(\cos t, -\sin t)$ chạy vòng quanh nó. Với $V = (r^2 - 1)^2$ ta được $\dot V = -4 x_2^2 (1 - r^2)^2 \le 0$ trên toàn bộ $\mathbb{R}^2$. Hàm $V$ này không phải là một hàm Lyapunov tại điểm cân bằng nào cả, và @thm:lyap-lasalle không cần một hàm như vậy.

Cho $0 < c < 1$, và cho $\Omega$ là hình vành khăn đóng $V \le c$, nơi $1 - \sqrt c \le r^2 \le 1 + \sqrt c$. Nó compact, và bất biến dương vì $V$ không tăng dọc theo nghiệm nào. Tập $E$ gồm các điểm của $\Omega$ trên trục $x_1$ và đường tròn đơn vị. Tại một điểm $(x_1, 0)$ với $x_1 \ne 0$, trường là $(0, -x_1)$, nên nghiệm rời khỏi trục ngay lập tức. Do đó $M$ là đường tròn đơn vị, và mọi nghiệm xuất phát trong $\Omega$ dần tới nó. Mỗi điểm với $0 < r^2 < 2$ nằm trong một hình vành khăn như vậy, và @exr:lyap-circle-outside xét các điểm với $r^2 \ge 2$. @fig:lyap-lasalle cho thấy các quỹ đạo. Chương 12 gọi một đường tròn như vậy là một chu trình giới hạn.
:::

::: figure fig:lyap-lasalle {fig=n4-lyap-lasalle width=0.7}
Hệ @eq:lyap-lasalle-system với $V = (x_1^2 + x_2^2 - 1)^2$ và $\dot V = -4 x_2^2 (1 - r^2)^2$. Tập $\dot V = 0$ là trục $x_1$ (nét đứt) cùng với đường tròn đơn vị. Tập con bất biến lớn nhất của nó là đường tròn (màu nhấn) cùng với gốc tọa độ. Các quỹ đạo từ bên trong và bên ngoài đường tròn đều dần tới nó, và chúng cắt trục $x_1$ mà không dừng lại ở đó.
:::

::: pitfall pit:lyap-lasalle-set (Tập $E$ không phải là giới hạn)
@thm:lyap-lasalle nói rằng các nghiệm dần tới $M$, không phải tới $E$, và không phải tới một điểm duy nhất. Với con lắc tắt dần, $E$ là cả một đoạn của trục $x_1$, nhưng $M$ là một điểm. Trong @ex:lyap-lasalle-circle tập $M$ là một đường tròn, và nghiệm chạy vòng quanh nó mãi mãi mà không có giới hạn. Ngoài ra, định lý cần tập compact bất biến dương $\Omega$. Thiếu nó, một nghiệm có thể thoát ra vô cùng trong khi $V$ giảm.
:::

::: check chk:lyap-lasalle
1. Với $x_1' = x_2$, $x_2' = -x_1$ và $V = x_1^2 + x_2^2$, tìm $E$ và $M$ trong đĩa $V \le 1$. @thm:lyap-lasalle nói gì?
2. Tìm $\omega(\boldsymbol{\xi})$ cho nghiệm của $x_1' = -x_1$, $x_2' = -2 x_2$ đi qua một điểm $\boldsymbol{\xi}$ bất kỳ.
3. Với lò xo có giảm chấn $x_1' = x_2$, $x_2' = -x_1 - x_2$ và $V = x_1^2 + x_2^2$, tìm $Z$ và kiểm tra điều kiện của @cor:lyap-lasalle-asymptotic.
:::
