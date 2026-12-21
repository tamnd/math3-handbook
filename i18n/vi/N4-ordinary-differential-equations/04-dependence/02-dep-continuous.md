---
title: Sự phụ thuộc liên tục
source: content/N4-ordinary-differential-equations/04-dependence/02-dep-continuous.md
source_hash: "5aefd911"
translator: agent
reviewed_by: ""
---

N3 đã chứng minh rằng nghiệm của một bài toán giá trị ban đầu chỉ dịch chuyển một chút khi giá trị ban đầu và vế phải dịch chuyển một chút (@thm:cmap-dependence). Chứng minh cần một điều kiện Lipschitz trên cả một dải. Các hệ của Chương 3 chỉ thỏa một điều kiện Lipschitz trên các tập compact, và các nghiệm của chúng có thể dừng tại một thời điểm hữu hạn. Mục này chứng minh ước lượng với cận sắc hơn của @cor:dep-gronwall-affine, rồi chứng minh rằng dòng của Chương 3 liên tục trên một tập mở.

## Hai phương trình và hai điểm xuất phát

Cho $U \subseteq \mathbb{R} \times \mathbb{R}^n$ mở, và cho $\mathbf{f}$ và $\mathbf{g}$ liên tục trên $U$. Ta so sánh một nghiệm của $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ với một nghiệm của $\mathbf{y}' = \mathbf{g}(t, \mathbf{y})$. Phương trình thứ hai là một mô hình của một sai số trong phương trình thứ nhất: một hằng số tự nhiên chỉ biết tới ba chữ số, hay một số hạng mà mô hình bỏ qua. Một phương pháp số cũng giải một phương trình hơi khác, như @sec:dep-one-step chỉ ra.

::: theorem thm:dep-continuous (Sự phụ thuộc liên tục vào dữ kiện)
Cho $J$ là một khoảng với $t_0 \in J$, và cho $\mathbf{x}, \mathbf{y} \colon J \to \mathbb{R}^n$ là nghiệm của $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ và $\mathbf{y}' = \mathbf{g}(t, \mathbf{y})$. Cho $D \subseteq U$ chứa các đồ thị của $\mathbf{x}$ và $\mathbf{y}$, và cho $L > 0$ và $\varepsilon \ge 0$ là các số với
$$ \lVert \mathbf{f}(t, \mathbf{u}) - \mathbf{f}(t, \mathbf{v}) \rVert \le L \lVert \mathbf{u} - \mathbf{v} \rVert \quad \text{và} \quad \lVert \mathbf{f}(t, \mathbf{v}) - \mathbf{g}(t, \mathbf{v}) \rVert \le \varepsilon $$
với mọi $(t, \mathbf{u}), (t, \mathbf{v}) \in D$. Khi đó với mọi $t \in J$
$$ \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \le \lVert \mathbf{x}(t_0) - \mathbf{y}(t_0) \rVert \, e^{L|t - t_0|} + \frac{\varepsilon}{L} \big( e^{L|t - t_0|} - 1 \big) . $$ {#eq:dep-continuous}
:::

::: proof
Trước hết cho $t \ge t_0$, và cho $u(s) = \lVert \mathbf{x}(s) - \mathbf{y}(s) \rVert$. Phương trình tích phân @eq:exu-integral cho cả hai nghiệm cho
$$ \mathbf{x}(s) - \mathbf{y}(s) = \mathbf{x}(t_0) - \mathbf{y}(t_0) + \int_{t_0}^{s} \big( \mathbf{f}(r, \mathbf{x}(r)) - \mathbf{f}(r, \mathbf{y}(r)) \big) \, dr + \int_{t_0}^{s} \big( \mathbf{f}(r, \mathbf{y}(r)) - \mathbf{g}(r, \mathbf{y}(r)) \big) \, dr . $$
Các điểm $(r, \mathbf{x}(r))$ và $(r, \mathbf{y}(r))$ nằm trong $D$. Vậy hàm dưới dấu tích phân thứ nhất có chuẩn không quá $L u(r)$ và hàm thứ hai không quá $\varepsilon$, và
$$ u(s) \le u(t_0) + \int_{t_0}^{s} \big( L u(r) + \varepsilon \big) \, dr \qquad (t_0 \le s \le t) . $$
@cor:dep-gronwall-affine trên $[t_0, t]$ cho @eq:dep-continuous tại $s = t$.

Với $t < t_0$ ta đảo ngược thời gian. Các ánh xạ $\tilde{\mathbf{x}}(s) = \mathbf{x}(-s)$ và $\tilde{\mathbf{y}}(s) = \mathbf{y}(-s)$ là nghiệm của $\tilde{\mathbf{x}}' = -\mathbf{f}(-s, \tilde{\mathbf{x}})$ và $\tilde{\mathbf{y}}' = -\mathbf{g}(-s, \tilde{\mathbf{y}})$ trên $-J$. Các vế phải mới thỏa cùng hai bất đẳng thức với cùng $L$ và $\varepsilon$ trên tập đối xứng. Phần đầu, tại thời điểm $-t > -t_0$, cho cận với $e^{L(t_0 - t)}$.
:::

::: lean thm:dep-continuous
:::

Hai trường hợp riêng đáng được đặt tên. Với $\mathbf{g} = \mathbf{f}$ ta có thể lấy $\varepsilon = 0$, và hai nghiệm của một phương trình thỏa
$$ \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert \le \lVert \mathbf{x}(t_0) - \mathbf{y}(t_0) \rVert \, e^{L|t - t_0|} . $$ {#eq:dep-two-starts}
Với $\mathbf{x}(t_0) = \mathbf{y}(t_0)$ chỉ còn lại số hạng thứ hai: một sai số $\varepsilon$ trong trường cho một sai số không quá $\varepsilon (e^{L|t - t_0|} - 1)/L$ trong nghiệm. Với $L|t - t_0|$ nhỏ, sai số này xấp xỉ $\varepsilon |t - t_0|$, sai số của một sự trôi đều. N3 có cận $\big( \lVert \mathbf{x}(t_0) - \mathbf{y}(t_0) \rVert + \varepsilon (t - t_0) \big) e^{L(t - t_0)}$. Vì $e^{Lx} - 1 = \int_0^x L e^{Ls} \, ds \le L x e^{Lx}$, cận @eq:dep-continuous không bao giờ lớn hơn.

Hằng số $L$ chỉ cần đúng trên tập $D$ nơi hai nghiệm chạy, và $D$ không cần lồi. Một tập nhỏ hơn cho một $L$ nhỏ hơn và một cận tốt hơn. Nhưng định lý đòi biết trước các đồ thị của cả hai nghiệm, và ta thường chỉ biết một trong hai. Bổ đề của phần tiếp theo lấp khoảng trống này.

@fig:dep-tube cho thấy định lý hoạt động với phương trình $y' = \sin y + \cos t$, với $L = 1$. Năm nghiệm xuất phát trong một khoảng độ dài $0.2$, và @eq:dep-two-starts giữ chúng trong một ống quanh nghiệm ở giữa, ống có độ rộng tăng như $0.2 e^t$. Độ trải thực sự lúc đầu tăng một chút rồi co lại. Cận chỉ tính đến sự tăng với tốc độ lớn nhất.

::: figure fig:dep-tube {fig=n4-dep-tube width=0.55}
Năm nghiệm của $y' = \sin y + \cos t$ với $y(0) = 0.4, 0.45, \dots, 0.6$ trên $[0, 2]$, và ống $|y - y_{\text{giữa}}(t)| \le 0.1 e^t$ từ @eq:dep-two-starts với $L = 1$. Độ trải của năm giá trị tăng từ $0.2$ lên khoảng $0.27$ gần $t = 0.6$ rồi giảm xuống khoảng $0.10$ tại $t = 2$, trong khi độ rộng của ống tăng tới $0.2 e^2 \approx 1.48$.
:::

Ở đây ống quá rộng. Cận dùng tốc độ tăng lớn nhất tại mọi điểm, nhưng các nghiệm dành phần lớn thời gian ở nơi $\partial f / \partial y = \cos y < 0$, và ở đó chúng xích lại gần nhau. Phương trình biến phân của @sec:dep-variational đo tốc độ thực sự.

## Các nghiệm xuất phát gần thì ở gần

Một nghiệm qua $\boldsymbol{\xi}$ tồn tại trên một khoảng compact $[t_0, t_1]$ nào đó. Câu hỏi là các nghiệm qua các điểm lân cận có tồn tại trên cùng khoảng đó không. Chúng không nhất thiết tồn tại trên một khoảng dài hơn. Với $x' = x^2$ nghiệm với $x(0) = 1$ tồn tại trên $[0, 1)$, và với mỗi $\eta > 1$ nghiệm với $x(0) = \eta$ dừng tại $1/\eta < 1$ (@ex:exu-flow-quadratic). Nhưng trên mỗi khoảng compact nằm trong khoảng cực đại, mọi nghiệm có điểm xuất phát gần đều tồn tại.

::: lemma lem:dep-near (Các nghiệm gần nhau tồn tại lâu như nhau)
Cho $\mathbf{f}$ liên tục và Lipschitz địa phương theo $\mathbf{x}$ trên $U$, và cho $\mathbf{x}$ là nghiệm của $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ trên $[t_0, t_1]$ với $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Khi đó có các số $\delta > 0$ và $L$ với tính chất sau. Với mỗi $\boldsymbol{\eta}$ thỏa $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \delta$, nghiệm cực đại $\mathbf{y}$ với $\mathbf{y}(t_0) = \boldsymbol{\eta}$ tồn tại trên $[t_0, t_1]$, và
$$ \lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L(t - t_0)} \qquad (t_0 \le t \le t_1) . $$
Điều tương tự đúng trên một khoảng $[t_1, t_0]$ ở bên trái $t_0$, với $e^{L(t_0 - t)}$.
:::

::: proof
Với $r > 0$ cho $K_r$ là tập các điểm $(t, \mathbf{z})$ với $t_0 \le t \le t_1$ và $\lVert \mathbf{z} - \mathbf{x}(t) \rVert \le r$. Nó đóng và bị chặn, nên nó compact. Với $r = 0$ nó là đồ thị của $\mathbf{x}$, một tập con compact của $U$. Ta khẳng định rằng $K_r \subseteq U$ với một $r > 0$ nào đó. Nếu không, có các điểm $(s_k, \mathbf{z}_k) \notin U$ với $s_k \in [t_0, t_1]$ và $\lVert \mathbf{z}_k - \mathbf{x}(s_k) \rVert \le 1/k$. Một dãy con của $(s_k)$ hội tụ tới một điểm $s^* \in [t_0, t_1]$, và dọc theo dãy con đó $\mathbf{z}_k \to \mathbf{x}(s^*)$ do tính liên tục của $\mathbf{x}$. Phần bù của $U$ đóng, nên $(s^*, \mathbf{x}(s^*)) \notin U$. Điều này sai, vì đồ thị của $\mathbf{x}$ nằm trong $U$.

Cố định một $r$ như vậy. Theo @lem:exu-compact-lipschitz có một $L > 0$ với $\lVert \mathbf{f}(t, \mathbf{u}) - \mathbf{f}(t, \mathbf{v}) \rVert \le L \lVert \mathbf{u} - \mathbf{v} \rVert$ trên $K_r$. Cho $\delta = r e^{-L(t_1 - t_0)}$, cho $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \delta$, và cho $\mathbf{y}$ là nghiệm cực đại với $\mathbf{y}(t_0) = \boldsymbol{\eta}$, với đầu mút phải $\omega_+$ của khoảng của nó. Cho $\tau$ là cận trên đúng của các thời điểm $s < \min(t_1, \omega_+)$ sao cho $\lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert < r$ với mọi $t \in [t_0, s]$. Trên $[t_0, \tau)$ các đồ thị của $\mathbf{x}$ và $\mathbf{y}$ nằm trong $K_r$, và @eq:dep-two-starts với $D = K_r$ cho
$$ \lVert \mathbf{y}(t) - \mathbf{x}(t) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L(t - t_0)} < \delta e^{L(t_1 - t_0)} = r . $$ {#eq:dep-near-bound}
Nếu $\omega_+ \le t_1$ thì $\tau = \omega_+$, vì nếu không thì cận chặt tại $\tau$ và tính liên tục của $\mathbf{y} - \mathbf{x}$ sẽ cho một $s$ lớn hơn. Khi đó đồ thị của $\mathbf{y}$ trên $[t_0, \omega_+)$ ở trong tập compact $K_r$, điều mà @thm:exu-blowup không cho phép. Vậy $\omega_+ > t_1$. Cùng lập luận đó cho $\tau = t_1$, và @eq:dep-near-bound đúng trên $[t_0, t_1)$, và tại $t_1$ do tính liên tục.

Với một khoảng ở bên trái $t_0$, áp dụng điều này cho phương trình đảo ngược $\mathbf{x}' = -\mathbf{f}(-t, \mathbf{x})$.
:::

## Dòng là liên tục

Bây giờ cho $\mathbf{f} \colon W \to \mathbb{R}^n$ Lipschitz địa phương trên một tập mở $W \subseteq \mathbb{R}^n$, với dòng $\varphi$ trên tập $\Omega$ của @def:exu-flow. Chương 3 để ngỏ hai câu hỏi: $\Omega$ có mở không, và $\varphi$ có liên tục trên đó không? Bổ đề trả lời cả hai.

::: proposition prop:dep-flow-continuous (Dòng là liên tục)
Tập $\Omega$ mở trong $\mathbb{R} \times W$, và dòng $(t, \boldsymbol{\xi}) \mapsto \varphi_t(\boldsymbol{\xi})$ liên tục trên $\Omega$.
:::

::: proof
Cho $(t, \boldsymbol{\xi}) \in \Omega$. Khoảng cực đại $J(\boldsymbol{\xi})$ mở và chứa $0$ và $t$, nên nó chứa một khoảng $[t_-, t_+]$ với $t_- < \min(0, t)$ và $t_+ > \max(0, t)$. @lem:dep-near trên $[0, t_+]$ và trên $[t_-, 0]$ cho các số $\delta > 0$ và $L$ sao cho với $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert < \delta$ khoảng $J(\boldsymbol{\eta})$ chứa $[t_-, t_+]$, và
$$ \lVert \varphi_s(\boldsymbol{\eta}) - \varphi_s(\boldsymbol{\xi}) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L|s|} \qquad (t_- \le s \le t_+) . $$
Vậy tập mở $(t_-, t_+) \times B(\boldsymbol{\xi}, \delta)$ chứa $(t, \boldsymbol{\xi})$ và nằm trong $\Omega$. Điều này chứng minh rằng $\Omega$ mở. Với $(s, \boldsymbol{\eta})$ trong tập này,
$$ \lVert \varphi_s(\boldsymbol{\eta}) - \varphi_t(\boldsymbol{\xi}) \rVert \le \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert \, e^{L \max(|t_-|, t_+)} + \lVert \varphi_s(\boldsymbol{\xi}) - \varphi_t(\boldsymbol{\xi}) \rVert . $$
Số hạng thứ nhất nhỏ khi $\boldsymbol{\eta}$ gần $\boldsymbol{\xi}$. Số hạng thứ hai nhỏ khi $s$ gần $t$, vì nghiệm $s \mapsto \varphi_s(\boldsymbol{\xi})$ liên tục.
:::

Nói riêng, mỗi ánh xạ thời gian $t$ $\varphi_t$ xác định trên một tập mở $W_t = \{ \boldsymbol{\xi} : t \in J(\boldsymbol{\xi}) \}$ và liên tục trên đó. Theo @thm:exu-flow nó ánh xạ $W_t$ một đối một lên $W_{-t}$, với ánh xạ ngược $\varphi_{-t}$, cũng liên tục. Vậy mỗi ánh xạ thời gian $t$ là một phép đồng phôi giữa các tập mở. Với $x' = x^2$, $W_t = (-\infty, 1/t)$ khi $t > 0$, tập này mở, như mệnh đề nói.

Tính liên tục đúng trên mỗi khoảng thời gian compact, nhưng các hằng số phụ thuộc vào khoảng. Với $x' = x$ dòng là $\varphi_t(\xi) = \xi e^t$, và hai điểm xuất phát cách nhau $d$ thì tại thời điểm $t$ cách nhau $d e^t$. Số $\delta = \varepsilon e^{-T}$ giữ khoảng cách dưới $\varepsilon$ cho tới thời điểm $T$, nhưng không $\delta$ nào dùng được với mọi $T$. Tính liên tục là một phát biểu về một thời điểm cố định, và @sec:dep-sensitive quay lại các khoảng thời gian dài.

## Tham số

Nhiều phương trình chứa các số chỉ được biết một cách thô: một tốc độ tăng trưởng, một khối lượng, một hệ số ma sát. Cho $P \subseteq \mathbb{R}^m$ mở, và xét
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}, \boldsymbol{\mu}) , \qquad \mathbf{x}(t_0) = \boldsymbol{\xi} , $$ {#eq:dep-parameter-system}
trong đó $\mathbf{f}$ liên tục trên một tập mở $V \subseteq \mathbb{R} \times \mathbb{R}^n \times P$ và Lipschitz địa phương theo $(\mathbf{x}, \boldsymbol{\mu})$. Cho $\mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu})$ là nghiệm cực đại. Mẹo là coi tham số như một ẩn nữa không thay đổi.

::: proposition prop:dep-parameters (Sự phụ thuộc vào tham số)
Cho $\mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu})$ tồn tại trên $[t_0, t_1]$. Khi đó có một $\delta > 0$ sao cho với $\lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert + \lVert \boldsymbol{\nu} - \boldsymbol{\mu} \rVert < \delta$ nghiệm $\mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu})$ tồn tại trên $[t_0, t_1]$, và $\mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu}) \to \mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu})$ đều theo $t \in [t_0, t_1]$ khi $(\boldsymbol{\eta}, \boldsymbol{\nu}) \to (\boldsymbol{\xi}, \boldsymbol{\mu})$.
:::

::: proof
Hệ
$$ \mathbf{x}' = \mathbf{f}(t, \mathbf{x}, \mathbf{m}) , \qquad \mathbf{m}' = \mathbf{0} $$
với ẩn $(\mathbf{x}, \mathbf{m})$ trong $\mathbb{R}^{n + m}$ có vế phải liên tục và Lipschitz địa phương theo $(\mathbf{x}, \mathbf{m})$. Nghiệm của nó với giá trị ban đầu $(\boldsymbol{\eta}, \boldsymbol{\nu})$ là $(\mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu}), \boldsymbol{\nu})$, vì $\mathbf{m}$ luôn bằng $\boldsymbol{\nu}$. Dùng chuẩn $\lVert \mathbf{x} \rVert + \lVert \mathbf{m} \rVert$ trên $\mathbb{R}^{n + m}$, và áp dụng @lem:dep-near cho hệ này. Nó cho sự tồn tại trên $[t_0, t_1]$ và cận $\lVert \mathbf{x}(t; \boldsymbol{\eta}, \boldsymbol{\nu}) - \mathbf{x}(t; \boldsymbol{\xi}, \boldsymbol{\mu}) \rVert \le \big( \lVert \boldsymbol{\eta} - \boldsymbol{\xi} \rVert + \lVert \boldsymbol{\nu} - \boldsymbol{\mu} \rVert \big) e^{L(t_1 - t_0)}$.
:::

Cùng mẹo đó loại thời gian khỏi vế phải. Với ẩn $(\tau, \mathbf{x})$, hệ ôtônôm $\tau' = 1$, $\mathbf{x}' = \mathbf{f}(\tau, \mathbf{x})$ có nghiệm $(t_0 + t, \mathbf{x}(t_0 + t))$ với điểm xuất phát $(t_0, \boldsymbol{\xi})$. Dòng của nó chứa cùng lúc các nghiệm với mọi thời điểm ban đầu. Để dòng của hệ này liên tục ta cần một trường Lipschitz địa phương theo $(\tau, \mathbf{x})$, điều này đúng khi $\mathbf{f}$ thuộc lớp $C^1$. Khi đó @prop:dep-flow-continuous nói rằng nghiệm phụ thuộc liên tục vào $(t, t_0, \boldsymbol{\xi})$ đồng thời. Cái giá của mẹo này là thêm một chiều, và cái được là mỗi định lý về các hệ ôtônôm áp dụng được cho mọi hệ.

::: example ex:dep-parameter-growth (Một tốc độ tăng trưởng)
Với $x' = \mu x$, $x(0) = \xi$, nghiệm là $x(t; \xi, \mu) = \xi e^{\mu t}$. Nó liên tục theo $(t, \xi, \mu)$, như mệnh đề nói. Với $\xi = 1$, một sai số $0.01$ trong $\mu = 1$ làm $x(t)$ thay đổi khoảng $0.01\, t e^t$: khoảng $0.03$ tại $t = 1$ và khoảng $7.4$ tại $t = 5$. Trên một khoảng dài, một sai số nhỏ trong một tham số cho một sai số lớn trong nghiệm, và thừa số $t$ đứng trước $e^t$ là một dấu hiệu đầu tiên của các số hạng thế kỷ của @sec:dep-differentiable.
:::

::: check chk:dep-continuous
1. Hai nghiệm của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ với một hằng số Lipschitz $L = 2$ xuất phát cách nhau $10^{-6}$. Hãy chặn khoảng cách của chúng tại $t = 3$.
2. Trường $\mathbf{g}$ khác $\mathbf{f}$ không quá $10^{-3}$, và $L = 1$. Hai nghiệm xuất phát tại cùng một điểm. Hãy chặn khoảng cách của chúng tại $t = 2$.
3. Tại sao @lem:dep-near cần một khoảng compact $[t_0, t_1]$ nằm trong khoảng cực đại?
:::
