---
title: "Đồng dạng và định lý virial"
source: content/C8-classical-mechanics/05-symmetry-noether/07-symn-similarity.md
source_hash: "6341753b"
translator: agent
reviewed_by: ""
---

Một hành tinh xa mặt trời gấp bốn lần cần thời gian gấp tám lần cho quỹ đạo của nó. Để thấy điều này, chỉ cần biết thế năng thay đổi thế nào khi mọi độ dài tăng lên theo một thừa số [@landau1976, §10; @arnold1989, §11].

## Các chuyển động đồng dạng

Một hàm $U$ trên một tập mở $Q \subseteq (\mathbb{R}^3)^N$ có $cQ = Q$ với mọi $c > 0$ là thuần nhất bậc $k$ nếu
$$ U(c\mathbf{x}) = c^kU(\mathbf{x}) , \qquad c > 0 , \ \mathbf{x} \in Q . $$ {#eq:symn-homogeneous}
Lực hấp dẫn có $k = -1$, các lò xo có $k = 2$, và trọng trường $U = mgz$ có $k = 1$.

::: proposition prop:symn-similarity (Các chuyển động đồng dạng)
Cho $U$ trơn trên $Q$ và thuần nhất bậc $k$. Cho $\mathbf{x}(t)$, $t \in (a, b)$, là một nghiệm của $m_i\mathbf{x}_i'' = -\partial U/\partial\mathbf{x}_i$. Với $c > 0$ đặt $\lambda = c^{1 - k/2}$. Khi đó
$$ \mathbf{y}(t) = c\,\mathbf{x}(t/\lambda) , \qquad t \in (\lambda a, \lambda b) , $$ {#eq:symn-similar}
cũng là một nghiệm. Các vận tốc của nó bằng $c^{k/2}$ lần các vận tốc cũ, năng lượng của nó bằng $c^k$ lần và mômen động lượng của nó bằng $c^{1 + k/2}$ lần giá trị cũ.
:::

::: proof
Lấy đạo hàm @eq:symn-homogeneous theo $\mathbf{x}_i$. Điều này cho $c\,\partial_iU(c\mathbf{x}) = c^k\,\partial_iU(\mathbf{x})$, nên $\partial_iU(\mathbf{y}(t)) = c^{k-1}\,\partial_iU(\mathbf{x}(t/\lambda))$. Mặt khác, $\mathbf{y}_i'' = c\lambda^{-2}\mathbf{x}_i''(t/\lambda)$, và $c\lambda^{-2} = c^{k-1}$. Vậy $m_i\mathbf{y}_i'' = -\partial_iU(\mathbf{y})$. Vận tốc có thừa số $c/\lambda = c^{k/2}$. Các thừa số khác suy ra từ đó.
:::

::: lean prop:symn-similarity
:::

Đây là tính chất **đồng dạng cơ học**. Nếu một chuyển động tuần hoàn với chu kỳ $T$, thì chuyển động đồng dạng với nó có chu kỳ $c^{1 - k/2}T$.

| $k$ | Ví dụ | Thừa số thời gian $c^{1 - k/2}$ |
| --- | --- | --- |
| $-1$ | lực hấp dẫn | $c^{3/2}$ |
| $1$ | rơi tự do | $c^{1/2}$ |
| $2$ | lò xo, dao động nhỏ | $1$ |

Với $k = -1$ đây là định luật thứ ba của Kepler cho các quỹ đạo đồng dạng. @prop:nwtn-third-law nói nhiều hơn, vì nó còn so sánh các đường elip có hình dạng khác nhau. Với $k = 2$ chu kỳ không phụ thuộc vào biên độ (@exr:symn-oscillator).

::: example ex:symn-kepler-scaling (Hai quỹ đạo Kepler đồng dạng)
Lấy quỹ đạo xuyên suốt của @ex:nwtn-running-elements và thừa số $c = 2.25$. Thừa số thời gian là $2.25^{3/2} = 3.375$. Quỹ đạo mới xuất phát tại $r = 2.25$ với tốc độ $1.2/\sqrt{2.25} = 0.8$. Chu kỳ của nó là $3.375 \cdot 14.993321 = 50.60246$, năng lượng của nó là $-0.28/2.25$ và mômen động lượng của nó là $1.5 \cdot 1.2 = 1.8$. Việc tính cả hai chu kỳ bằng phương pháp Runge-Kutta cho tỉ số $3.375$ với độ chính xác $10^{-9}$. @fig:symn-similarity cho thấy cả hai quỹ đạo.
:::

::: figure fig:symn-similarity {fig=c8-symn-similarity width=0.9}
Quỹ đạo Kepler xuyên suốt và quỹ đạo đồng dạng với $c = 2.25$, với mặt trời ở tiêu điểm chung. Các chấm chia mỗi chu kỳ thành $12$ khoảng thời gian bằng nhau. Các chấm cùng pha nằm trên một tia từ mặt trời.
:::

Các ánh xạ của @prop:symn-similarity biến chuyển động thành chuyển động, nhưng chúng không là các đối xứng của $L$. Dọc theo chuyển động mới, $L$ bằng $c^k$ lần giá trị cũ của nó. Tác dụng nhận thừa số $c^{1 + k/2}$. Vậy với $k \ne -2$ định lý Noether không áp dụng được, và ta có một quy luật tỉ lệ mà không có tích phân nào. Với $k = -2$ các ánh xạ của vị trí và thời gian giữ nguyên $\hat{L}$ của @eq:symn-extended, và $\sum_i m_i\mathbf{x}_i \cdot \mathbf{x}_i' - 2Et$ không đổi.

## Định lý virial

Với một hàm $f$ của thời gian, viết $\langle f\rangle_\tau = \frac1\tau\int_0^\tau f\,dt$ cho trung bình của nó đến thời điểm $\tau$, và $\langle f\rangle$ cho giới hạn khi $\tau \to \infty$, nếu giới hạn này tồn tại.

::: proposition prop:symn-virial (Định lý virial)
Cho $U$ trơn trên $Q$ và thuần nhất bậc $k$. Cho $\mathbf{x}(t)$ là một chuyển động tồn tại với mọi $t \ge 0$, và cho mọi $\lvert\mathbf{x}_i(t)\rvert$ và $\lvert\mathbf{x}_i'(t)\rvert$ bị chặn. Khi đó
$$ 2\langle T\rangle_\tau - k\langle U\rangle_\tau \to 0 \qquad (\tau \to \infty) , $$ {#eq:symn-virial}
và hiệu này không quá $C/\tau$ với một hằng số $C$. Nếu $k \ne -2$, thì cả hai trung bình có giới hạn, và
$$ 2\langle T\rangle = k\langle U\rangle , \qquad \langle T\rangle = \frac{k}{k + 2}E , \qquad \langle U\rangle = \frac{2}{k + 2}E . $$ {#eq:symn-virial-energy}
:::

::: lean prop:symn-virial
:::

Đây là **định lý virial**. Chứng minh là @exr:symn-virial. Nó xét $G = \sum_i m_i\mathbf{x}_i \cdot \mathbf{x}_i'$, có đạo hàm là $2T - kU$. Trung bình của một đạo hàm thì nhỏ khi hàm bị chặn.

Với $k = 2$ động năng trung bình và thế năng trung bình bằng nhau. Với lực hấp dẫn, $k = -1$, ta được $2\langle T\rangle = -\langle U\rangle$ và $\langle T\rangle = -E$.

::: example ex:symn-virial-orbit (Các trung bình trên quỹ đạo xuyên suốt)
Trên quỹ đạo xuyên suốt $E = -0.28$, nên $\langle 2T\rangle = \langle -U\rangle = 0.56$. Trên một chu kỳ trọn vẹn cả hai trung bình là chính xác, vì $G$ trở về giá trị của nó. Giữa hai thời điểm như vậy chúng khác nhau $\lvert G(\tau) - G(0)\rvert/\tau$. Ở đây $G = rr'$ bằng $0$ lúc xuất phát, và $\lvert G\rvert \le e\sqrt{a} = 0.588$ theo công thức $rr' = e\sqrt{a}\sin u$ với dị thường tâm sai $u$ của @sec:nwtn-kepler-equation. Sau hai mươi chu kỳ, $\tau > 299.8$, các trung bình khác nhau chưa đến $0.002$. @fig:symn-virial cho thấy chúng.
:::

::: figure fig:symn-virial {fig=c8-symn-virial width=0.9}
Các trung bình chạy của $2T$ và $-U$ trên quỹ đạo Kepler xuyên suốt, theo số chu kỳ. Cả hai tiến đến $-2E = 0.56$ (đứt nét), và tại mỗi chu kỳ trọn vẹn chúng bằng giá trị đó.
:::

::: pitfall pit:symn-virial-bounded (Hãy kiểm tra rằng chuyển động bị chặn)
Trên một đường hypebol trong một trường Kepler, $T \to E > 0$ và $U \to 0$, nên các trung bình tiến đến $E$ và $0$, và $2\langle T\rangle = -\langle U\rangle$ là sai. Các vị trí bị chặn cũng chưa đủ. Trong một cú rơi vào tâm, vận tốc không bị chặn, và chuyển động kết thúc sau một thời gian hữu hạn.
:::

::: check chk:symn-similarity
1. Thế năng của một hạt là $U = \lvert\mathbf{x}\rvert^4$. Một quỹ đạo phóng to theo thừa số $4$ thành một quỹ đạo đồng dạng. Chu kỳ thay đổi thế nào?
2. Với $U = \lvert\mathbf{x}\rvert^4$ hãy tìm $\langle T\rangle/E$ trên một chuyển động bị chặn.
3. Hai quỹ đạo Kepler đồng dạng có các chu kỳ $1$ và $27$. Hãy tìm tỉ số các kích thước và tỉ số các năng lượng của chúng.
:::
