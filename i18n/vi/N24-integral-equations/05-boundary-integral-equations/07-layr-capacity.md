---
title: "Mật độ cân bằng"
source: content/N24-integral-equations/05-boundary-integral-equations/07-layr-capacity.md
source_hash: "201ee4bf"
translator: agent
reviewed_by: ""
---

Lấy một hình trụ dài bằng kim loại có mặt cắt $\Gamma$, và đặt một điện tích đơn vị trên mỗi đơn vị chiều dài của hình trụ. Các điện tích di chuyển cho đến khi không còn lực nào dọc theo kim loại tác dụng lên chúng. Khi đó thế vị là hằng số trên $\Gamma$, và do đó là hằng số trong $\Omega$. Mật độ của điện tích này là hàm $\psi_0$ của @thm:layr-neumann. Hai nghiệm của phương trình cho bài toán Neumann trong sai khác nhau một bội của hàm này, và hàm này đã cho giá trị ở vô cực trong bài toán Dirichlet ngoài.

::: theorem thm:layr-equilibrium (Mật độ cân bằng) {lean="none: thư viện không có thế vị của các lớp và không có dung lượng lôgarit"}
1. Có đúng một $\psi_0 \in C(\Gamma)$ sao cho $K'\psi_0 = - \frac12 \psi_0$ và $\int_\Gamma \psi_0 \, ds = 1$.
2. Thế vị $S_0\psi_0$ có một giá trị không đổi $V$ trên $\Omega \cup \Gamma$. Nếu $\psi \in C(\Gamma)$ có thế vị $S_0\psi$ là hằng số trên $\Gamma$, thì $\psi$ là một bội của $\psi_0$.
3. Hàm $\psi_0$ nhận giá trị thực, và $\psi_0(y) > 0$ với mọi $y \in \Gamma$.
4. Phương trình $S_0\psi = 0$ trên $\Gamma$ chỉ có nghiệm $\psi = 0$ trong $C(\Gamma)$ khi và chỉ khi $V \ne 0$.
:::

::: proof
*Phần 1* đã có trong @thm:layr-neumann.

*Phần 2.* Đặt $v = S_0\psi_0$. Khi đó $\partial_n^{\mathrm{in}} v = K'\psi_0 + \frac12 \psi_0 = 0$, nên $v$ là hằng số trong $\Omega$, theo @lem:layr-parallel, và cũng là hằng số ấy trên $\Gamma$, do tính liên tục. Bây giờ cho $S_0\psi$ là hằng số trên $\Gamma$. Theo @cor:harm-uniqueness, $S_0\psi$ là hằng số trong $\Omega$, nên $K'\psi + \frac12 \psi = \partial_n^{\mathrm{in}} S_0\psi = 0$. Theo phần 1 của @thm:layr-neumann, $\psi$ là một bội của $\psi_0$.

*Phần 3.* Nhân của $K'$ là thực, nên liên hợp phức của $\psi_0$ có cùng hai tính chất như $\psi_0$. Do đó $\psi_0$ nhận giá trị thực. Ta so sánh $v$ với hằng số $V$ ở miền ngoài. Theo @eq:layr-single-infinity, $v(x) \to -\infty$ khi $|x| \to \infty$, và $v = V$ trên $\Gamma$. Vậy $v \le V$ trên mỗi đường tròn lớn, và theo @thm:harm-maximum, bất đẳng thức này cũng đúng trong phần của $\Omega'$ ở bên trong đường tròn ấy. Do đó $v \le V$ trong $\Omega'$. Nếu $v$ có giá trị $V$ tại một điểm của $\Omega'$, thì $v$ đạt giá trị lớn nhất tại điểm ấy, và $v$ là hằng số trong tập liên thông $\Omega'$. Vậy $v < V$ trong $\Omega'$.

Cho $y \in \Gamma$ và $0 < \varepsilon < \varepsilon_0$, và đặt $z = y + \varepsilon \, n(y)$. Theo phần 4 của @lem:layr-tube, hình tròn đóng bán kính $\varepsilon$ quanh $z$ chỉ có một điểm chung với $\Gamma$ là $y$, và phần còn lại của hình tròn là tập con của $\Omega'$. Trên đường tròn $|x - z| = \frac\varepsilon2$, hàm liên tục $V - v$ có giá trị nhỏ nhất $\eta$ dương. Hàm
$$ h(x) = V - \frac{\eta}{\log 2} \, \log \frac{\varepsilon}{|x - z|} $$
điều hòa với $x \ne z$, có giá trị $V$ trên đường tròn $|x - z| = \varepsilon$ và giá trị $V - \eta$ trên đường tròn $|x - z| = \frac\varepsilon2$. Vậy $v \le h$ trên cả hai đường tròn, và theo @thm:harm-maximum, bất đẳng thức cũng đúng ở giữa hai đường tròn. Với $x = y + s \, n(y)$ và $0 < s < \frac\varepsilon2$, ta có $|x - z| = \varepsilon - s$, và
$$ \frac{V - v(x)}{s} \ge \frac{\eta}{s \log 2} \, \log \frac{\varepsilon}{\varepsilon - s} \ge \frac{\eta}{\varepsilon \log 2} . $$
Khi $s \to 0$, vế trái tiến tới $- \partial_n^{\mathrm{ex}} v(y)$, theo định lý giá trị trung bình trên pháp tuyến. Mặt khác, $\partial_n^{\mathrm{ex}} v = K'\psi_0 - \frac12 \psi_0 = - \psi_0$. Vậy $\psi_0(y) \ge \frac{\eta}{\varepsilon \log 2} > 0$.

*Phần 4.* Nếu $V = 0$, thì $S_0\psi_0 = 0$ trên $\Gamma$. Nếu $V \ne 0$ và $S_0\psi = 0$ trên $\Gamma$, thì $\psi = a \psi_0$, theo phần 2. Vậy $a V = 0$, và $a = 0$.
:::

Hàm $\psi_0$ là **mật độ cân bằng** của $\Gamma$. Số $V$ phụ thuộc vào đơn vị độ dài, vì $\log$ phụ thuộc vào đơn vị này. Người ta thường viết $V$ như thế vị của một hình tròn: **dung lượng lôgarit** của $\Gamma$ là số dương $c(\Gamma)$ sao cho
$$ V = \frac{1}{2\pi} \log \frac{1}{c(\Gamma)} , \qquad c(\Gamma) = e^{-2\pi V} . $$ {#eq:layr-capacity}

Theo @eq:layr-single-infinity, thế vị của $\psi_0$ ở xa gần bằng $\frac{1}{2\pi} \log \frac{1}{|x|}$. Vậy $\frac{1}{2\pi} \log \frac{|x|}{c(\Gamma)}$, sai khác một sai số nhỏ, là hiệu của thế vị giữa $\Gamma$ và một điểm $x$ ở xa. Ta tính hai ví dụ.

::: example ex:layr-capacity-disc (Hình tròn)
Trên một đường tròn bán kính $r$, nhân của $K$ là hằng số, nên $K' = K$ và $K'1 = -\frac12$. Vậy $\psi_0 = \frac{1}{2\pi r}$, và giá trị của $S_0\psi_0$ tại tâm là $V = \frac{1}{2\pi} \log \frac1r$. Dung lượng của một đường tròn bằng bán kính của nó.
:::

::: example ex:layr-capacity-ellipse (Điện tích trên một elip)
Cho $\gamma(t) = (a \cos t, b \sin t)$ với $a \ge b > 0$. Theo @ex:layr-opening, hàm $k(\gamma(t), \gamma(\tau)) \, |\gamma'(\tau)|$ chỉ phụ thuộc vào $t + \tau$. Ta gọi hàm này là $p(t + \tau)$. Tích phân của $p$ trên một chu kỳ là $K1 = - \frac12$. Đặt $\psi(\gamma(t)) = \frac{1}{2\pi |\gamma'(t)|}$, nghĩa là $\psi \, ds = \frac{dt}{2\pi}$. Khi đó
$$ (K'\psi)(\gamma(t)) = \int_0^{2\pi} \frac{p(t + \tau)}{|\gamma'(t)|} \, \frac{d\tau}{2\pi} = - \frac12 \cdot \frac{1}{2\pi |\gamma'(t)|} . $$
Vậy $\psi$ là mật độ cân bằng:
$$ \psi_0(\gamma(t)) = \frac{1}{2\pi \sqrt{a^2 \sin^2 t + b^2 \cos^2 t}} . $$ {#eq:layr-ellipse-equilibrium}
Mật độ này lớn nhất ở hai đầu của trục dài, với giá trị $\frac{1}{2\pi b}$, và nhỏ nhất ở hai đầu của trục ngắn, với giá trị $\frac{1}{2\pi a}$. Với $a = 2$ và $b = 1$, các giá trị này là .1592 và .0796 (@fig:layr-equilibrium).

Để tìm dung lượng, ta tính thế vị tại 0. Viết dưới dạng số phức, $\gamma(t) = a \cos t + i b \sin t = \frac{a + b}{2} \, e^{it} \, (1 + q e^{-2it})$ với $q = \frac{a - b}{a + b}$. Vậy
$$ V = - \frac{1}{2\pi} \int_0^{2\pi} \log|\gamma(t)| \, \frac{dt}{2\pi} = - \frac{1}{2\pi} \log \frac{a + b}{2} - \frac{1}{2\pi} \int_0^{2\pi} \log|1 + q e^{-2it}| \, \frac{dt}{2\pi} . $$
Hàm $\log|1 + qz|$ điều hòa với $|z| < \frac1q$. Tích phân cuối cùng là trung bình của hàm này trên đường tròn đơn vị, nên theo @thm:harm-mean-value, tích phân ấy bằng $\log 1 = 0$. Dung lượng của elip là
$$ c(\Gamma) = \frac{a + b}{2} . $$ {#eq:layr-ellipse-capacity}
Khi $b \to 0$, elip trở thành một đoạn thẳng có độ dài $2a$, và dung lượng tiến tới $\frac a2$, tức là một phần tư của độ dài này.
:::

::: figure fig:layr-equilibrium {fig=n24-layr-equilibrium width=0.98}
Mật độ cân bằng được vẽ bằng bề rộng của một dải quanh đường cong. Bên trái: elip có các bán trục 2 và 1. Bên phải: một hình vuông có các góc được làm tròn, $\gamma(t) = e^{it} - \frac19 e^{-3it}$. Tại các góc, mật độ là .239, và ở giữa các cạnh, mật độ là .119.
:::

Các điện tích đẩy nhau, nên chúng tập trung ở những chỗ đường cong xa phần điện tích còn lại. Trên hình vuông được làm tròn góc, $\psi_0$ tại các góc lớn gấp đôi giá trị ở giữa các cạnh. @exr:layr-dilation cho thấy dung lượng thay đổi thế nào theo tỉ lệ.

::: pitfall pit:layr-capacity-one (Dung lượng bằng 1)
Ta cũng có thể giải bài toán Dirichlet bằng một lớp đơn, $S_0\psi = f$ trên $\Gamma$. Theo phần 4 của @thm:layr-equilibrium, phương trình này có nhiều nhất một nghiệm nếu $c(\Gamma) \ne 1$. Nếu $c(\Gamma) = 1$, thì $S_0\psi_0 = 0$ trên $\Gamma$, và phương trình không dùng được: nếu $\psi$ là một nghiệm thì $\psi + a\psi_0$ cũng là nghiệm, và với $f = 1$ thì không có nghiệm nào. Đường tròn đơn vị là một đường cong như vậy, elip có các bán trục 1.5 và .5 và hình vuông được làm tròn góc trong @fig:layr-equilibrium cũng thế. Do đó một chương trình chạy đúng với một đường cong đo bằng mét có thể thất bại với chính đường cong ấy khi dùng một đơn vị khác. Với $c(\Gamma) \ne 1$ và $f$ trơn, một nghiệm tồn tại. Đây là một phương trình loại một, và lý thuyết của loại phương trình này ở Mục 7.6.
:::

Trong cảnh báo này, khẳng định cho $f = 1$ và $V = 0$ có một chứng minh ngắn. Nếu $S_0\psi = 1$ trên $\Gamma$, thì $\psi = a\psi_0$, theo phần 2 của định lý, và $S_0\psi = aV = 0$.

::: check chk:layr-capacity
1. Một đường cong có $V = .1$. Dung lượng lôgarit của đường cong này là bao nhiêu? Có một mật độ $\psi \ne 0$ nào sao cho $S_0\psi = 0$ trên $\Gamma$ hay không?
2. Các giá trị biên $f$ thỏa mãn $1 \le f \le 3$. Giới hạn ở vô cực của nghiệm bị chặn ở bên ngoài $\Gamma$ có thể nhận những giá trị nào?
3. Chỉ ra rằng có một mật độ $\psi$ sao cho $S_0\psi = 1$ trên $\Gamma$ nếu $c(\Gamma) \ne 1$, và tìm tổng điện tích của mật độ ấy.
:::
