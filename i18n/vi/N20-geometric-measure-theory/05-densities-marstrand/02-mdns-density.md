---
title: "Các tập có mật độ"
source: content/N20-geometric-measure-theory/05-densities-marstrand/02-mdns-density.md
source_hash: "faa1935f"
translator: agent
reviewed_by: ""
---

Cho $\mu$ là một độ đo Radon trên $\mathbb{R}^n$ và $s \ge 0$. Nhắc lại mật độ trên $\Theta^{*s}(\mu, x)$ và mật độ dưới $\Theta_*^s(\mu, x)$ của @def:hcov-density. Mẫu số là $\omega_s r^s$. Với $E$ có độ đo $\mathcal{H}^s$ hữu hạn, mật độ trên nằm giữa $2^{-s}$ và $1$ tại hầu hết mọi điểm của $E$ (@cor:hcov-density-bounds).

## Các tập chính quy

Một tập Borel $E$ có $0 < \mathcal{H}^s(E) < \infty$ được gọi là *chính quy* theo nghĩa của Besicovitch nếu
$$ \Theta_*^s(\mathcal{H}^s \llcorner E, x) = \Theta^{*s}(\mathcal{H}^s \llcorner E, x) = 1 \qquad \text{với } \mathcal{H}^s\text{-hầu hết mọi } x \in E . $$ {#eq:mdns-regular}
Vì mật độ trên không quá $1$ hầu khắp nơi, $E$ chính quy khi và chỉ khi mật độ dưới ít nhất là $1$ hầu khắp nơi.

Theo @thm:rcfb-tangent, mọi tập Borel $m$-khả trường $E$ có $0 < \mathcal{H}^m(E) < \infty$ là chính quy. Vậy một hợp hữu hạn các đường cong trơn là chính quy với $s = 1$. Tại một đầu mút của một đường cong, mật độ là $\frac12$, nhưng các điểm như vậy tạo thành một tập có độ đo không.

Tập bốn góc của @def:rcfb-four-corner có $s = 1$ và không chính quy. Ta tính thương của nó trong @sec:mdns-computing và trong @exr:mdns-four-corner. Vậy số chiều nguyên chưa đủ để có mật độ.

## Mật độ dưới của một tập tự đồng dạng

Tập hút $F$ của các phép đồng dạng $f_1, \dots, f_q$ với tỉ số $r_i \in (0, 1)$ là tập compact khác rỗng duy nhất có $F = \bigcup_i f_i(F)$ (@thm:cmap-hutchinson). Số chiều đồng dạng $s$ của nó thỏa mãn $\sum_i r_i^s = 1$.

::: proposition prop:mdns-self-similar (Các hình cầu trong một tập tự đồng dạng)
Cho $F$ là tập hút của các phép đồng dạng của $\mathbb{R}^n$ với tỉ số $r_1, \dots, r_q$, cho $s > 0$ là số chiều đồng dạng của chúng, và giả sử $\mathcal{H}^s(F) > 0$. Gọi $r_{\min}$ là tỉ số nhỏ nhất. Khi đó $F$ có đường kính dương, và với mọi $x \in F$ và $0 < r < \operatorname{diam} F$ ta có
$$ \mathcal{H}^s(F \cap \overline{B}(x, r)) \ge \Big( \frac{r_{\min}}{\operatorname{diam} F} \Big)^s \mathcal{H}^s(F) \, r^s . $$
Vậy mật độ dưới $\Theta_*^s(\mathcal{H}^s \llcorner F, x)$ dương tại mọi $x \in F$.
:::

::: proof
Theo @thm:haus-self-similar, độ đo này hữu hạn. Một điểm duy nhất có độ đo $0$ khi $s > 0$, nên $\operatorname{diam} F > 0$. Từ $F = \bigcup_i f_i(F)$ ta được các chỉ số $i_1, i_2, \dots$ sao cho $x$ nằm trong mỗi tập $F_k = f_{i_1} \circ \dots \circ f_{i_k}(F)$. Tập $F_k$ là một bản sao của $F$ với tỉ số $\varrho_k = r_{i_1} \cdots r_{i_k}$.

Gọi $k$ là chỉ số đầu tiên có $\varrho_k \operatorname{diam} F \le r$. Vì $r < \operatorname{diam} F$, ta có $k \ge 1$, và cách chọn $k$ cho $\varrho_k \operatorname{diam} F > r_{\min} \, r$. Tập $F_k$ chứa $x$ và có đường kính không quá $r$, nên $F_k \subset F \cap \overline{B}(x, r)$. Theo @prop:haus-scaling, ta có
$$ \mathcal{H}^s(F \cap \overline{B}(x, r)) \ge \mathcal{H}^s(F_k) = \varrho_k^s \, \mathcal{H}^s(F) \ge \Big( \frac{r_{\min} \, r}{\operatorname{diam} F} \Big)^s \mathcal{H}^s(F) . $$
:::

Giả thiết $\mathcal{H}^s(F) > 0$ đúng dưới điều kiện tập mở, theo phần thứ hai của @thm:haus-self-similar. Với tập Cantor, mệnh đề cho cận dưới $6^{-s} = 0.3229$ của mật độ dưới, và tại $x = 0$ giá trị đúng là $0.4170$.

## Một điểm khác của tập Cantor

Số $\frac14 = 0.020202\ldots$ trong cơ số $3$ nằm trong $C$, và nó không phải là đầu mút của một đoạn nào.

::: example ex:mdns-quarter (Thương tại điểm $\frac14$)
Ánh xạ thứ nhất của $C$ biến $\frac34$ thành $\frac14$, và phép đối xứng $x \mapsto 1 - x$ đổi chỗ hai điểm này. Vậy ở gần $\frac14$, tập $C$ là một bản sao đối xứng của chính nó với tỉ số $\frac13$, và điểm đó vẫn ở chỗ cũ. Khoảng trống ở bên phải $\frac13$ kết thúc tại $\frac23 = \frac14 + \frac{5}{12}$. Vậy $q(\frac14, r) = q(\frac14, 3r)$ với $3r < \frac54$, và chỉ cần xét một chu kỳ, $\frac{5}{36} \le r \le \frac{5}{12}$.

Với $\frac14 \le r \le \frac{5}{12}$, hình cầu chứa nửa bên trái của $C$ và không chứa khối lượng nào khác, nên $q = \frac12 (2r)^{-s}$. Giá trị này lớn nhất tại $r = \frac14$, và khi đó bằng $\frac12 \cdot 2^s = 2^{s-1} = 0.7743$.

Với $\frac{5}{36} \le r \le \frac14$, đặt $t = \frac14 - r$, sao cho $0 \le t \le \frac19$. Hình cầu vượt quá $\frac13$ ở bên phải, còn ở bên trái nó thiếu khối lượng $F(t)$ của $[0, t]$. Vậy $q = (\frac12 - F(t))(2r)^{-s}$ với $2r = \frac12 (1 - 4t)$.

*Chặn từ trên.* Ta chứng minh $\frac12 - F(t) \le 2^{s-1} (2r)^s = \frac12 (1 - 4t)^s$. Theo @eq:mdns-extremes ta có $F(t) \ge 2^{-s} t^s$. Hàm $2^{-s} t^s$ lõm và hàm $\frac12 (1 - (1 - 4t)^s)$ lồi trên $[0, \frac19]$. Chúng bằng nhau tại $t = 0$, còn tại $t = \frac19$ hàm thứ nhất là $\frac14 \cdot 2^{-s} = 0.1614$ và hàm thứ hai là $\frac12 (1 - (\frac59)^s) = 0.1549$. Vậy hàm thứ nhất ít nhất bằng hàm thứ hai trên đoạn này.

*Chặn từ dưới.* Giá trị nhỏ nhất đạt được tại $t = \frac19$, tức là tại $r = \frac{5}{36}$. Ở đó $F(\frac19) = \frac14$ và $2r = \frac{5}{18}$, nên $q = \frac14 (\frac{18}{5})^s = \frac12 (\frac65)^s = 0.5610$. Để thấy đây là giá trị nhỏ nhất, hãy dùng $F(t) \le t^s$ và đặt $\varphi(t) = \frac12 - t^s - \frac12 (\frac35)^s (1 - 4t)^s$. Khi đó $\varphi(\frac19) = \frac14 - \frac12 \cdot 3^{-s} = 0$. Hàm $\varphi$ lồi, và $\varphi'(\frac19) = s(-\frac94 + \frac95) < 0$. Vậy $\varphi \ge 0$ trên $[0, \frac19]$, tức là $q \ge \frac12 (\frac65)^s$ ở đó. Với $r \ge \frac14$, giá trị nhỏ nhất ở tại $r = \frac{5}{12}$, và đó là cùng một số.
:::

@fig:mdns-point cho thấy cả hai đường cong. Tại $\frac14$, thương nằm giữa $0.5610$ và $0.7743$. Tại hầu hết mọi điểm, mật độ trên là $(\frac34)^s = 0.8340$ theo @exr:hcov-cantor-densities. Theo @exr:mdns-lower-upper, mật độ dưới không quá $4^{-s}$ hầu khắp nơi, nên ở đó thương dao động với nhân tử ít nhất là $2$.

::: figure fig:mdns-point {fig=n20-mdns-point width=0.95}
Thương $q(x, r)$ của độ đo Cantor theo $\log_3 r$, tại $x = \frac14$ và tại $x = 0$. Các mức là các giá trị cực trị chính xác.
:::

::: check chk:mdns-density
1. Mật độ của $\mathcal{H}^1 \llcorner E$ tại đỉnh của một hình vuông là gì, nếu $E$ là biên của hình vuông đó?
2. Chứng minh của @prop:mdns-self-similar dùng ở đâu việc $x$ là một điểm của $F$?
3. Mật độ dưới của @prop:mdns-self-similar có thể lớn hơn $1$ trên một tập có độ đo dương không?
:::
