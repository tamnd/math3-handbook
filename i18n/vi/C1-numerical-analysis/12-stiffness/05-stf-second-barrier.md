---
title: "Rào cản Dahlquist thứ hai"
source: content/C1-numerical-analysis/12-stiffness/05-stf-second-barrier.md
source_hash: "be398b76"
translator: agent
reviewed_by: ""
---

Phương pháp hình thang là một phương pháp đa bước tuyến tính A-ổn định bậc 2, và BDF2 là một phương pháp khác như vậy. @fig:stf-bdf-regions gợi ý rằng các phương pháp BDF bậc cao hơn mất tính A-ổn định, và @fig:stf-adams-regions cho thấy điều tương tự với các phương pháp Adams. Năm 1963, Dahlquist chứng minh rằng đây không phải là ngẫu nhiên [@dahlquist1963]. Kết quả này là **rào cản Dahlquist thứ hai**.

::: theorem thm:stf-second-barrier (Rào cản Dahlquist thứ hai) {lean="none: chứng minh cần lập luận sao bậc hoặc một ánh xạ của nửa mặt phẳng trái bởi một hàm hữu tỉ, và nó dài"}
Cho một phương pháp đa bước tuyến tính nhất quán là A-ổn định, và cho $\rho$ và $\sigma$ không có nghiệm chung. Khi đó bậc của nó không quá 2. Nếu bậc của nó bằng 2 thì hằng số sai số $C = C_3/\sigma(1)$ của nó thỏa
$$ C \le -\frac{1}{12} . $$ {#eq:stf-barrier-constant}
Phương pháp hình thang có bậc 2 và $C = -\frac{1}{12}$.
:::

Vậy trong các phương pháp A-ổn định bậc 2, phương pháp hình thang có hằng số sai số nhỏ nhất về độ lớn; BDF2 có $C = -\frac{1}{3}$. Chứng minh theo ý tưởng của Dahlquist ở dạng của Hairer và Wanner [@hairer1996, Section V.1]. Nó biến tính A-ổn định thành một điều kiện về dấu của hàm $\sigma/\rho$, chuyển hàm này sang một nửa mặt phẳng, và so sánh hai khai triển tại vô cùng.

## Chứng minh

::: proof
Cho $p \ge 1$ là bậc và $q(\zeta) = \sigma(\zeta)/\rho(\zeta)$.

*Bước 1: một điều kiện về dấu.* Vì $0 \in \mathbb{C}^{-} \subseteq \mathcal{S}$, phương pháp có tính ổn định không, nên $\rho$ không có nghiệm với $\lvert \zeta \rvert > 1$, và các nghiệm của nó trên đường tròn đơn vị là nghiệm đơn. Cho $\lvert \zeta \rvert > 1$. Nếu $\sigma(\zeta) = 0$ thì $q(\zeta) = 0$. Nếu không, đặt $z = \rho(\zeta)/\sigma(\zeta)$. Khi đó $\zeta$ là một nghiệm của $\rho - z \sigma$ nằm ngoài hình tròn đóng, nên $z \notin \mathcal{S}$, và tính A-ổn định cho $\operatorname{Re} z > 0$. Do đó $\operatorname{Re} q(\zeta) = \operatorname{Re} z / \lvert z \rvert^{2} > 0$. Vậy $q$ chỉnh hình trên $\lvert \zeta \rvert > 1$, cả tại $\infty$ với giá trị $\beta_k$, và $\operatorname{Re} q \ge 0$ ở đó.

*Bước 2: khai triển tại $\zeta = 1$.* Theo @thm:lmm-order-conditions với $y = e^{t}$, bậc $p$ nghĩa là $\rho(e^{h}) - h \sigma(e^{h}) = C_{p + 1} h^{p + 1} + O(h^{p + 2})$. Đặt $h = \log \zeta$, bằng $(\zeta - 1) + O((\zeta - 1)^{2})$ gần $\zeta = 1$:
$$ \rho(\zeta) - \log \zeta \, \sigma(\zeta) = C_{p + 1} (\zeta - 1)^{p + 1} + O((\zeta - 1)^{p + 2}) . $$
Chia cho $\rho(\zeta) \log \zeta = \rho'(1) (\zeta - 1)^{2} + O((\zeta - 1)^{3})$, và dùng $\rho'(1) = \sigma(1) \ne 0$ từ tính nhất quán và tính ổn định không:
$$ q(\zeta) = \frac{1}{\log \zeta} - C (\zeta - 1)^{p - 1} + O((\zeta - 1)^{p}) . $$ {#eq:stf-q-expansion}
Cả $q$ và $1/\log \zeta$ đều có một cực điểm đơn tại 1 với thặng dư 1, nên hiệu của chúng chỉnh hình gần 1 và @eq:stf-q-expansion đúng trong cả một lân cận của 1.

*Bước 3: nửa mặt phẳng.* Đặt $\zeta = (w + 1)/(w - 1)$, tức là $w = (\zeta + 1)/(\zeta - 1)$. Khi đó $\lvert \zeta \rvert > 1$ khi và chỉ khi $\lvert w + 1 \rvert > \lvert w - 1 \rvert$, tức là $\operatorname{Re} w > 0$. Đường tròn $\lvert \zeta \rvert = 1$ đi đến trục ảo, $\zeta = 1$ đi đến $w = \infty$, và $\zeta = \infty$ đi đến $w = 1$. Đặt $Q(w) = q((w + 1)/(w - 1))$. Theo Bước 1, $Q$ chỉnh hình trên $\operatorname{Re} w > 0$ với $\operatorname{Re} Q \ge 0$, và nó thác triển liên tục lên trục ảo trừ tại các điểm $w_j = i \eta_j$ đến từ các nghiệm $\zeta_j \ne 1$ của $\rho$ trên đường tròn. Gần $w = \infty$, ta có $\zeta - 1 = 2/(w - 1)$ và
$$ \log \zeta = \log \frac{1 + 1/w}{1 - 1/w} = 2 \Big( \frac{1}{w} + \frac{1}{3 w^{3}} + \dots \Big) , \qquad \frac{1}{\log \zeta} = \frac{w}{2} - \frac{1}{6 w} + O(w^{-3}) , $$
nên @eq:stf-q-expansion trở thành
$$ Q(w) = \frac{w}{2} - \frac{1}{6 w} - C \Big( \frac{2}{w - 1} \Big)^{p - 1} + O(w^{-p}) . $$ {#eq:stf-qw-expansion}

*Bước 4: các cực điểm trên trục.* Mỗi $\zeta_j$ là một nghiệm đơn của $\rho$ và $\sigma(\zeta_j) \ne 0$, nên $Q(w) = c_j/(w - w_j) + g_j(w)$ với $c_j \ne 0$ và $g_j$ chỉnh hình gần $w_j$. Với $w = w_j + \varepsilon e^{i \phi}$, $\lvert \phi \rvert < \pi/2$ và $\varepsilon$ nhỏ, $\operatorname{Re} Q(w) \ge 0$ cho $\operatorname{Re} (c_j e^{-i \phi}) \ge -O(\varepsilon)$. Khi $\varepsilon \to 0$, $\operatorname{Re} (c_j e^{-i \phi}) \ge 0$ với mọi $\lvert \phi \rvert < \pi/2$, và điều này buộc $c_j > 0$.

*Bước 5: một hàm có phần thực không âm.* Đặt
$$ k(w) = Q(w) - \frac{w}{2} - \sum_j \frac{c_j}{w - w_j} . $$
Hàm này chỉnh hình trên $\operatorname{Re} w > 0$ và liên tục trên $\operatorname{Re} w \ge 0$, vì các cực điểm đã bị khử. Trên trục ảo, $w/2$ và mỗi $c_j/(w - w_j)$ là thuần ảo, nên $\operatorname{Re} k(i y) = \operatorname{Re} Q(i y) \ge 0$. Bây giờ giả sử $p \ge 2$. Khi đó $k(w) \to 0$ khi $\lvert w \rvert \to \infty$ theo @eq:stf-qw-expansion. Phần thực của $k$ là một [[harmonic-function|hàm điều hòa]]. Trên nửa hình tròn $\lvert w \rvert < r$, $\operatorname{Re} w > 0$, nó không nhỏ hơn giá trị nhỏ nhất của nó trên biên, và giá trị này tiến đến một số $\ge 0$ khi $r \to \infty$. Vậy $\operatorname{Re} k \ge 0$ trên toàn bộ nửa mặt phẳng.

*Bước 6: phép so sánh.* Khi $x \to \infty$ trên trục thực, $Q(x)$ là số thực, và với $S = \sum_j c_j \ge 0$,
$$ \operatorname{Re} \frac{c_j}{x - i \eta_j} = \frac{c_j x}{x^{2} + \eta_j^{2}} = \frac{c_j}{x} + O(x^{-3}) . $$
Vậy @eq:stf-qw-expansion cho
$$ x \, \operatorname{Re} k(x) \to \begin{cases} -\frac{1}{6} - S & \text{nếu } p \ge 3 , \\ -\frac{1}{6} - 2 C - S & \text{nếu } p = 2 . \end{cases} $$
Với $p \ge 3$, giới hạn này âm, trái với Bước 5. Vậy $p \le 2$. Với $p = 2$, giới hạn phải $\ge 0$, nên $C \le -\frac{1}{12} - \frac{1}{2} S \le -\frac{1}{12}$.

Với phương pháp hình thang, $\rho(\zeta) = \zeta - 1$ và $\sigma(\zeta) = \frac{1}{2} (\zeta + 1)$, nên $C_3 = \frac{1}{6} - \frac{1}{2} \cdot \frac{1}{2} = -\frac{1}{12}$ theo @eq:lmm-constants và $\sigma(1) = 1$.
:::

@fig:stf-barrier-proof cho thấy phép đổi biến của Bước 3. Phần bên ngoài hình tròn đơn vị, nơi Bước 1 cho điều kiện về dấu, trở thành nửa mặt phẳng phải, và các đường tròn $\lvert \zeta \rvert = r$ trở thành các đường tròn quanh điểm $w = 1$, ảnh của $\zeta = \infty$.

::: figure fig:stf-barrier-proof {fig=c1-stf-barrier-proof width=0.95}
Ánh xạ $w = (\zeta + 1)/(\zeta - 1)$. (a) Mặt phẳng $\zeta$ với đường tròn đơn vị và các đường tròn $\lvert \zeta \rvert = 1.5$, $2$ và $3$; phần bên ngoài hình tròn được tô bóng. (b) Mặt phẳng $w$: đường tròn đơn vị đi đến trục ảo, phần bên ngoài hình tròn đi đến $\operatorname{Re} w > 0$, và $\lvert \zeta \rvert = r$ đi đến đường tròn có tâm $(r^{2} + 1)/(r^{2} - 1)$ và bán kính $2 r/(r^{2} - 1)$. Các điểm A đến E là $\zeta = -1$, $i$, $-i$, $2$ và $-2$.
:::

Với phương pháp hình thang, $q(\zeta) = (\zeta + 1)/(2 (\zeta - 1)) = w/2$, nên $Q(w) = w/2$ chính xác và $k = 0$: đó là trường hợp cực biên của chứng minh. Chứng minh cũng cho thấy khi nào đẳng thức xảy ra trong @eq:stf-barrier-constant: khi đó $S = 0$, nên $\rho$ không có nghiệm nào trên đường tròn đơn vị ngoài 1.

## Sao bậc

Năm 1978, G. Wanner, E. Hairer và S. P. Nørsett tìm ra một công cụ hình học cho những rào cản như vậy chỉ trong vài dòng [@wanner1978]. Với một phương pháp Runge-Kutta có hàm ổn định $R$, **sao bậc** là tập
$$ A_{+} = \{ z \in \mathbb{C} : \lvert R(z) \rvert > \lvert e^{z} \rvert \} , $$ {#eq:stf-order-star}
cùng với $A_{-} = \{ \lvert R(z) \rvert < \lvert e^{z} \rvert \}$. Nó so sánh phương pháp với nghiệm chính xác của phương trình thử, chứ không so với số 1. Ba sự kiện làm nó hữu ích.

1. Gần 0, $R(z) e^{-z} = 1 + K z^{p + 1} + O(z^{p + 2})$ với $K \ne 0$ khi $p$ là bậc chính xác. Vậy $\lvert R e^{-z} \rvert > 1$ trên $p + 1$ hình quạt có góc $\pi/(p + 1)$ tại 0, xen kẽ với $p + 1$ hình quạt của $A_{-}$: sao có $2 (p + 1)$ cánh.
2. Mỗi thành phần liên thông bị chặn của $A_{+}$ chứa một cực điểm của $R$. Nếu một thành phần bị chặn $F$ không có cực điểm thì $g = R e^{-z}$ chỉnh hình trên bao đóng của $F$, với $\lvert g \rvert = 1$ trên biên và $\lvert g \rvert > 1$ bên trong, trái với nguyên lý môđun cực đại. Tương tự, mỗi thành phần bị chặn của $A_{-}$ chứa một không điểm của $R$.
3. Trên trục ảo, $\lvert e^{z} \rvert = 1$. Theo @prop:stf-maximum-principle, phương pháp A-ổn định khi và chỉ khi $R$ không có cực điểm trong $\mathbb{C}^{-}$ và $A_{+}$ không gặp trục ảo.

@fig:stf-order-star cho thấy hai sao bậc. Với phương pháp hình thang bậc 2, sáu cánh gặp nhau tại 0. Trục ảo là một phần của biên, và thành phần bị chặn duy nhất của $A_{+}$, ở bên phải, chứa cực điểm $z = 2$. RK4 có bậc 4 và mười cánh. $R$ của nó là một đa thức không có cực điểm, nên theo sự kiện 2, mọi thành phần của $A_{+}$ đều không bị chặn, và $A_{+}$ cắt trục ảo tại những nơi $\lvert y \rvert > 2 \sqrt{2}$.

::: figure fig:stf-order-star {fig=c1-stf-order-star width=0.95}
Các sao bậc, với $A_{+} = \{ \lvert R(z) \rvert > \lvert e^{z} \rvert \}$ được tô bóng. (a) Phương pháp hình thang: 6 cánh gặp nhau tại 0, $A_{+}$ không bao giờ cắt trục ảo, và phần bị chặn của nó ở bên phải chứa cực điểm $z = 2$. (b) RK4: 10 cánh, và $A_{+}$ cắt trục ảo khi $\lvert \operatorname{Im} z \rvert > 2 \sqrt{2}$, nên RK4 không A-ổn định.
:::

Khi phương pháp A-ổn định, các cánh của $A_{+}$ đi vào nửa mặt phẳng phải không thể cắt trục ảo. Wanner, Hairer và Nørsett chứng tỏ rằng các cánh này nằm trong những thành phần bị chặn, mỗi thành phần có một cực điểm. Bằng cách đếm số cánh so với số cực điểm, họ chứng minh rằng một hàm hữu tỉ $R$ A-ổn định với mẫu số bậc $j$ có bậc $p \le 2 j$. Họ cũng xác định những xấp xỉ Padé nào của $e^{z}$ là A-ổn định [@wanner1978]. Với một phương pháp đa bước, các nghiệm của $\rho - z \sigma$ tạo thành một hàm đại số của $z$ với $k$ nhánh, và sao bậc nằm trên mặt Riemann của nó. Khi đó cùng phép đếm đó lại cho rào cản thứ hai [@wanner1978; @hairer1996, Section V.4].

::: check chk:stf-second-barrier
1. Tính hằng số sai số của BDF2 từ $\rho(\zeta) = \zeta^{2} - \frac{4}{3} \zeta + \frac{1}{3}$ và $\sigma(\zeta) = \frac{2}{3} \zeta^{2}$, và so sánh nó với @eq:stf-barrier-constant.
2. Tìm ảnh của $\zeta = 3$ và $\zeta = e^{i \pi/3}$ qua $w = (\zeta + 1)/(\zeta - 1)$.
3. Sao bậc của phương pháp Euler ẩn có bao nhiêu cánh, và cực điểm của $R$ nằm ở đâu?
:::
