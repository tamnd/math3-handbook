---
title: Hàm liên tục là khả tích
source: content/N2-multivariable-calculus/10-multiple-integrals/02-mult-continuous.md
source_hash: "e3146630"
translator: agent
reviewed_by: ""
---

Chứng minh rằng một hàm liên tục trên $[a, b]$ là khả tích (@thm:continuous-integrable) đã dùng một sự kiện: một hàm liên tục trên một tập compact là liên tục đều. Sự kiện đó đúng trên mọi tập compact của $\mathbb{R}^n$ (@thm:uniform-continuity-rn), nên chứng minh chuyển sang được cho các hộp. Ta cần thêm một khái niệm. Đường kính của một hộp $R$ có các cạnh dài $h_1, \dots, h_n$ là $\operatorname{diam} R = \sqrt{h_1^2 + \dots + h_n^2}$, độ dài đường chéo dài nhất của nó. Hai điểm của $R$ khác nhau nhiều nhất $h_i$ ở tọa độ thứ $i$, nên khoảng cách giữa chúng không vượt quá $\operatorname{diam} R$.

::: theorem thm:continuous-integrable-box (Hàm liên tục trên một hộp là khả tích)
Cho $Q$ là một hộp trong $\mathbb{R}^n$ và $f \colon Q \to \mathbb{R}$ liên tục. Khi đó $f$ khả tích trên $Q$. Chính xác hơn, với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $U(f, P) - L(f, P) \le \varepsilon \, v(Q)$ với mọi phân hoạch $P$ của $Q$ có các hộp con đều có đường kính nhỏ hơn $\delta$.
:::

::: proof
Hộp $Q$ là compact, nên $f$ bị chặn trên $Q$ theo @thm:extreme-value-rn và liên tục đều theo @thm:uniform-continuity-rn. Cho $\varepsilon > 0$, và chọn $\delta > 0$ sao cho $|f(\mathbf{x}) - f(\mathbf{y})| < \varepsilon$ với mọi $\mathbf{x}, \mathbf{y}$ thuộc $Q$ có $\lVert \mathbf{x} - \mathbf{y} \rVert < \delta$. Cho $P$ là một phân hoạch có các hộp con với đường kính nhỏ hơn $\delta$. Mỗi hộp con $R$ là compact, nên theo @thm:extreme-value-rn có các điểm $\mathbf{x}$ và $\mathbf{y}$ thuộc $R$ với $f(\mathbf{x}) = M_R(f)$ và $f(\mathbf{y}) = m_R(f)$. Khoảng cách giữa chúng nhỏ hơn $\delta$, nên $M_R(f) - m_R(f) < \varepsilon$. Do đó
$$ U(f, P) - L(f, P) = \sum_R \big( M_R(f) - m_R(f) \big) v(R) \le \varepsilon \sum_R v(R) = \varepsilon \, v(Q) , $$
theo @lem:mult-volume-sum. Các phân hoạch có hộp con nhỏ là tồn tại: cắt mỗi cạnh thành $k$ phần bằng nhau, với $k$ đủ lớn để $\operatorname{diam} Q / k < \delta$. Vì $\varepsilon$ tùy ý, $f$ khả tích theo @prop:mult-riemann-criterion.
:::

::: lean thm:continuous-integrable-box
:::

Chứng minh cho nhiều hơn tính khả tích. Mỗi tổng Riemann $S$ ứng với $P$ và tích phân đều nằm giữa $L(f, P)$ và $U(f, P)$, nên
$$ \Big| S - \int_Q f \Big| \le \varepsilon \, v(Q) $$ {#eq:mult-riemann-sum-error}
ngay khi mọi hộp con có đường kính nhỏ hơn $\delta$. Nói cách khác: với một hàm liên tục, các tổng Riemann hội tụ về tích phân khi các hộp con co lại, bất kể ta chọn điểm nào trong chúng. @sec:mult-cubature dùng điều này để tính tích phân.

## Các quy tắc của tích phân

Các quy tắc của N1 (@thm:integral-properties) đúng trên các hộp, với cùng các chứng minh.

::: theorem thm:mult-integral-properties (Tính chất của tích phân trên một hộp)
Cho $f$ và $g$ khả tích trên hộp $Q$, và $c$ là một số thực.

1. Các hàm $f + g$ và $cf$ khả tích, và $\int_Q (f + g) = \int_Q f + \int_Q g$ và $\int_Q cf = c \int_Q f$.
2. Nếu $f \le g$ trên $Q$, thì $\int_Q f \le \int_Q g$.
3. Hàm $|f|$ khả tích, và $\big| \int_Q f \big| \le \int_Q |f|$.
4. Nếu $m \le f \le M$ trên $Q$, thì $m \, v(Q) \le \int_Q f \le M \, v(Q)$.
5. Nếu $P$ là một phân hoạch của $Q$, thì $f$ khả tích trên mỗi hộp con $R$ của $P$, và $\int_Q f = \sum_R \int_R f$.
:::

::: proof
Chứng minh các phần 1 đến 3 là chứng minh của @thm:integral-properties, với các hộp con thay cho các khoảng. Phần 4 suy ra từ phần 2 và phần 2 của @chk:mult-boxes. Với phần 5, cho $\varepsilon > 0$ và chọn một phân hoạch $P'$ với $U(f, P') - L(f, P') < \varepsilon$. Theo @lem:mult-refinement, ta có thể thay $P'$ bằng phân hoạch mịn chung của nó với $P$, nên ta có thể coi $P'$ mịn hơn $P$. Các hộp con của $P'$ nằm trong một hộp con $R$ của $P$ lập thành một phân hoạch $P'_R$ của $R$, và
$$ L(f, P') = \sum_R L(f, P'_R) , \qquad U(f, P') = \sum_R U(f, P'_R) . $$
Mỗi số hạng $U(f, P'_R) - L(f, P'_R)$ không âm và tổng các số hạng này nhỏ hơn $\varepsilon$, nên mỗi số hạng nhỏ hơn $\varepsilon$, và $f$ khả tích trên $R$. Các số $\int_Q f$ và $\sum_R \int_R f$ đều nằm giữa $L(f, P')$ và $U(f, P')$, nên chúng khác nhau ít hơn $\varepsilon$. Vì $\varepsilon$ tùy ý, chúng bằng nhau.
:::

::: lean thm:mult-integral-properties
:::

::: pitfall pit:mult-bounded-needed
Một hàm phải bị chặn thì các tổng trong @eq:mult-sums mới là các số, và tính bị chặn chưa đủ cho tính khả tích. Đặt $f(x, y) = 1$ khi $x$ và $y$ đều hữu tỉ và $f(x, y) = 0$ trong các trường hợp còn lại, trên $Q = [0, 1]^2$. Mỗi hộp con chứa điểm của cả hai loại, nên $L(f, P) = 0$ và $U(f, P) = 1$ với mọi phân hoạch, và $f$ không khả tích. Đây là hàm của @prop:ri-dirichlet với hai biến.
:::

::: example ex:mult-midpoint-sum (Một tổng Riemann)
Cho $f(x, y) = e^{x + y}$ trên $Q = [0, 1]^2$, chia thành bốn hình vuông cạnh $\frac12$, và chọn tâm của mỗi hình vuông. Các tâm có $x + y$ bằng $\frac12$, 1, 1 và $\frac32$, nên tổng Riemann là
$$ \tfrac14 \big( e^{1/2} + 2e + e^{3/2} \big) \approx 2.892 . $$
Tích phân bằng $(e - 1)^2 \approx 2.952$, như @sec:mult-fubini sẽ chứng tỏ, nên tổng thô này đã cách tích phân không quá $0.07$.
:::

::: check chk:mult-continuous
1. Cho $f$ liên tục trên $Q$ với $f \ge 0$, và giả sử $f(\mathbf{a}) > 0$ tại một điểm $\mathbf{a}$ của $Q$. Chứng minh rằng $\int_Q f > 0$.
2. Cho $f(x, y) = x^2 + y^2$ trên $Q = [0, 1]^2$. Các hộp con phải nhỏ đến mức nào để $U(f, P) - L(f, P) \le 0.01$? Dùng cận $|f(\mathbf{x}) - f(\mathbf{y})| \le 2\sqrt2 \lVert \mathbf{x} - \mathbf{y} \rVert$ trên $Q$.
:::
