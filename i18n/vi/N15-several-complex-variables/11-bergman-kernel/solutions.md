---
title: "Lời giải"
source: content/N15-several-complex-variables/11-bergman-kernel/solutions.md
source_hash: "1fbdb545"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:berg-opening
1. $F'(z) = \frac{2i}{(z+i)^2}$ và $\lvert F'(i) \rvert = \frac12$. Vì $F(i) = 0$, ta được $m_H(i) = \frac14 \cdot \frac1\pi = \frac{1}{4\pi}$.
2. $m_\Omega(a) \ge m_{\Omega'}(a)$. Hạn chế trên $\Omega$ của một hàm trên $\Omega'$ có cùng giá trị tại $a$, và tích phân của hạn chế này không lớn hơn.
3. Các hàm hằng $f = c / \sqrt\pi$ với $\lvert c \rvert = 1$. Theo @eq:berg-disc-norm, mỗi hệ số khác làm tăng tích phân, nhưng không làm tăng $f(0)$.
:::

::: answer chk:berg-kernel
1. Ta dùng $\int_\Delta z \, d\lambda = 0$ và $\int_\Delta \lvert z \rvert^2 \, d\lambda = \frac\pi2$. Vậy $(f, z) = \int (1 - 2i \bar z) z \, d\lambda = - i \pi$, và $(z, f) = i\pi$ là liên hợp phức của số này. Với $w = \frac i2$, ta có $\bar w = - \frac i2$ và $K_w(z) = \frac{1}{\pi (1 + \frac i2 z)^2}$.
2. Nhân này bằng 0 đối với các điểm thuộc hai tập khác nhau. Không gian $A^2(\Omega)$ là tổng trực giao của $A^2(\Omega_1)$ và $A^2(\Omega_2)$, với các hàm được kéo dài bằng 0. Với $z, w \in \Omega_1$, nhân này là $K_{\Omega_1}(z, w)$.
3. Cận đối với các tập compact trong phần 1. Nếu $e^{-\varphi}$ gần 0 thì một hàm có thể lớn mà có chuẩn nhỏ.
:::

::: answer chk:berg-examples
1. Đối với cặp thứ nhất, $\langle z, w \rangle = 0$, nên $K = \frac{2}{\pi^2} = 0.2026$. Đối với cặp thứ hai, $\langle z, w \rangle = \frac12 \cdot \overline{\frac i2} = - \frac i4$, nên $K = \frac{2}{\pi^2} (1 + \frac i4)^{-3} = 0.1373 - 0.1241 \, i$.
2. Trên $\Delta \setminus \{0\}$, ta có $\int \lvert z \rvert^{-2} \, d\lambda = 2\pi \int_0^1 \frac{d\varrho}{\varrho} = \infty$. Trên $T$, biến $z$ chạy khắp một đĩa có diện tích $\pi \lvert w \rvert^2$. Thừa số này triệt tiêu với $\lvert w \rvert^{-2}$, và tích phân bằng $\pi^2$.
3. Không có miền nào. Đối với $B_2$, $\Delta^2$ và $E$, ta thấy $K_\Omega(z, z) \to \infty$ ở biên từ các công thức. Trên $T$, đặt $q = \lvert z \rvert^2 / \lvert w \rvert^2 < 1$. Khi đó $K_T = \bigl( \pi^2 \lvert w \rvert^2 (1 - q)^2 (1 - \lvert w \rvert^2)^2 \bigr)^{-1}$. Tại một điểm biên, $w \to 0$ hoặc $\lvert w \rvert \to 1$ hoặc $q \to 1$, và các thừa số còn lại không vượt quá 1.
:::

::: answer chk:berg-metric
1. $\sqrt2 \int_0^{1/2} \frac{dt}{1 - t^2} = \sqrt2 \operatorname{artanh} \frac12 = \frac{\log 3}{\sqrt2} = 0.777$.
2. Ở đây $1 - \lvert z \rvert^2 = \frac34$. Với $v = (1, 0)$, giá trị là $3 \bigl( \frac43 + \frac14 \cdot \frac{16}{9} \bigr) = \frac{16}{3}$. Với $v = (0, 1)$, giá trị là $3 \cdot \frac43 = 4$.
3. $f = 1$. Tại điểm biên 0, thương dần tới $1 / \frac1\pi = \pi$.
:::

::: answer chk:berg-boundary
1. Với $\rho = \frac{1}{2R} (\lvert z \rvert^2 - R^2)$, gradient có độ dài 1 trên biên, và $\lambda = \frac{1}{2R}$. Vậy giới hạn là $\frac{1}{4 \pi^2 R}$. Nhân là $\frac{2 R^2}{\pi^2 (R^2 - \lvert z \rvert^2)^3}$, và $R^2 - \lvert z \rvert^2 = d (2R - d)$. Từ đó ta được $\frac{2 R^2}{\pi^2 (2R)^3}$, tức là cùng số đó.
2. Tập $E_-$ chứa toàn bộ $\Phi(\Omega \cap U)$, và tính đơn điệu là đủ. Tập $E_+$ không nhất thiết là tập con của $V$. Vậy ta chỉ biết $K_{\Phi(\Omega \cap U)} \le K_{E_+ \cap V}$, và bổ đề so sánh $E_+ \cap V$ với $E_+$.
3. Giới hạn là $\frac{1}{4\pi}$ trên cả hai đường tròn. Với $n = 1$, mỗi tập mở đều giả lồi, mỗi điểm biên trơn đều giả lồi mạnh, và tích là rỗng.
:::

::: answer chk:berg-hypersurface
1. Với $\rho = \operatorname{Im} w$, ta có $\rho_{\bar z} = 0$ và $\rho_{\bar w} = \frac i2$. Vậy $L = \partial / \partial \bar z$, sai khác một thừa số, và $[L, \bar L] = 0$.
2. Chỉ có $w^2$, là hạn chế của một hàm chỉnh hình. Từ @eq:berg-heisenberg, ta được $L \bar z = 1$ và $L \lvert z \rvert^2 = z$.
:::

::: answer chk:berg-bochner
1. Trong @prop:berg-cr. Chỉ đối với một hàm CR $f$ mới tồn tại một thác triển $f_1$ với $\bar\partial f_1 = 0$ tại mọi điểm của $\partial\Omega$.
2. Không. Từ @eq:berg-sphere-field, ta được $L(\bar z w) = w^2 \ne 0$. Vậy hàm này không phải là hàm CR. Cũng có một lý do không dùng đạo hàm. Tích phân của $\bar z w \cdot z \bar w$ trên mặt cầu là số dương. Đối với một hàm liên tục $F$ trên hình cầu đóng và chỉnh hình ở bên trong, $\int F \cdot z \bar w \, d\sigma = 0$: ta thay $z$ bằng $e^{i\theta} z$ và lấy trung bình theo $\theta$.
3. Khi đó $\alpha = \rho \beta_1$ ở bên trong và bằng 0 ở bên ngoài. Dạng này liên tục, nhưng nói chung không thuộc lớp $C^1$, và @thm:hart-compact không áp dụng được.
:::

::: answer chk:berg-lewy-extension
1. Sang phía trong, là phía có $\rho = \lvert z \rvert^2 + \lvert w \rvert^2 - 1 < 0$. Ở gần $(1, 0)$, hàm $\sum_k e^{-\sqrt k} z^k$ của @ex:berg-sphere không thác triển được sang phía ngoài. Giả sử hàm này thác triển được, và lấy $w = 0$. Khi đó thác triển và chuỗi có cùng các giá trị trên một cung của đường tròn $\lvert z \rvert = 1$. Theo định lý Morera, chuỗi thác triển chỉnh hình được qua $z = 1$. Đĩa đóng tâm $\frac12$ bán kính $\frac12$ chỉ gặp đường tròn đơn vị tại $1$. Vậy chuỗi Taylor tại $\frac12$ hội tụ tại một $x > 1$ nào đó. Các hệ số của chuỗi Taylor này là tổng của các số $\ge 0$. Vậy ta có thể đổi thứ tự các số hạng của tổng kép, và tổng này là $\sum_k e^{-\sqrt k} x^k$. Nhưng chuỗi này phân kỳ.
2. Với các $w$ này, dạng $\alpha(\cdot, w)$ bằng 0, nên $u_0(\cdot, w) = 0$. Định lý đồng nhất chuyển kết quả này đến mọi $w \in V$ với $\lvert z \rvert > r$.
:::

::: answer chk:berg-lewy
1. $u = \bar z$.
2. Trong phép phản xạ. Hàm $V$ có các giá trị biên $2\pi\psi$, và @thm:harm-schwarz-reflection cần các giá trị này là số thực.
3. Ở gần $(0, 1)$ thì có: ở đó $\psi(t) = t^3$ và $\psi' = 3t^2$ giải tích thực, nên định lý Cauchy-Kovalevskaya cho ta một nghiệm. Ở gần $(0, 0)$ thì không, vì $\lvert t \rvert^3$ thuộc lớp $C^1$ nhưng không giải tích thực.
:::

## Bài tập

::: solution exr:berg-radius
Dùng $F(z) = \frac{z - a}{R}$ trong @eq:berg-transform:
$$ K(z, w) = \frac{1}{R^2} \cdot \frac{1}{\pi \bigl( 1 - \frac{(z - a) \overline{(w - a)}}{R^2} \bigr)^2} = \frac{R^2}{\pi \bigl( R^2 - (z - a) \overline{(w - a)} \bigr)^2} . $$
:::

::: solution exr:berg-center
Ánh xạ tuyến tính $F(z) = (z_1 / a_1, \ldots, z_n / a_n)$ đưa $\Omega$ lên $B_n$, với $\det F' = (a_1 \cdots a_n)^{-1}$. Theo @eq:berg-transform và @eq:berg-ball,
$$ K_\Omega(0, 0) = \frac{n!}{\pi^n \, a_1^2 \cdots a_n^2} . $$
Thể tích của $\Omega$ là $a_1^2 \cdots a_n^2 \cdot \frac{\pi^n}{n!}$, nên tích của hai số này bằng 1.
:::

::: solution exr:berg-product
Cố định $(w, w') \in \Omega_1 \times \Omega_2$ và đặt $k(z, z') = K_{\Omega_1}(z, w) \, K_{\Omega_2}(z', w')$. Hàm này chỉnh hình, và theo định lý Fubini, $\lVert k \rVert^2 = K_{\Omega_1}(w, w) K_{\Omega_2}(w', w') < \infty$.

Cho $f \in A^2(\Omega_1 \times \Omega_2)$. Theo định lý Fubini, $f(\cdot, z') \in A^2(\Omega_1)$ với hầu hết mọi $z'$. Với các $z'$ này,
$$ \int_{\Omega_1} \overline{K_{\Omega_1}(z, w)} \, f(z, z') \, d\lambda(z) = f(w, z') , \qquad \lvert f(w, z') \rvert^2 \le K_{\Omega_1}(w, w) \int_{\Omega_1} \lvert f(z, z') \rvert^2 \, d\lambda(z) . $$
Công thức thứ hai cho thấy $f(w, \cdot) \in A^2(\Omega_2)$. Hàm $\bar k f$ khả tích, nên
$$ (k, f) = \int_{\Omega_2} \overline{K_{\Omega_2}(z', w')} \, f(w, z') \, d\lambda(z') = f(w, w') . $$
Chỉ có một hàm trong $A^2(\Omega_1 \times \Omega_2)$ có tính chất này với mọi $f$, và hàm đó là nhân.
:::

::: solution exr:berg-entire
1. Cho $f \in A^2(\mathbb{C}^n)$ và $a \in \mathbb{C}^n$. Theo @eq:hsev-l2-bound cho đa đĩa có mọi bán kính bằng $\delta$, ta có $\lvert f(a) \rvert^2 \le (\pi \delta^2)^{-n} \lVert f \rVert^2$ với mỗi $\delta > 0$. Cho $\delta \to \infty$.
2. Trọng chỉ phụ thuộc vào các số $\lvert z_j \rvert$. Vậy chứng minh của @prop:berg-reinhardt vẫn dùng được với $e^{-\lvert z \rvert^2} d\lambda$ thay cho $d\lambda$, và các đơn thức là một hệ trực giao đầy đủ. Trong tọa độ cực,
$$ \lVert z^\alpha \rVert_\varphi^2 = \prod_{j=1}^n 2\pi \int_0^\infty \varrho^{2\alpha_j + 1} e^{-\varrho^2} \, d\varrho = \pi^n \alpha! , \qquad K_\varphi(z, w) = \frac{1}{\pi^n} \sum_\alpha \frac{z^\alpha \bar w^\alpha}{\alpha!} = \frac{1}{\pi^n} \, e^{\langle z, w \rangle} . $$
:::

::: solution exr:berg-punctured
Tập $\Delta \setminus \{0\}$ là một miền Reinhardt. Với $k \in \mathbb{Z}$, ta có $\int \lvert z \rvert^{2k} \, d\lambda = 2\pi \int_0^1 \varrho^{2k+1} \, d\varrho$, và tích phân này hữu hạn chỉ khi $k \ge 0$. Theo chứng minh của @prop:berg-reinhardt, chuỗi Laurent của $f \in A^2(\Delta \setminus \{0\})$ chỉ chứa các lũy thừa trong $\Lambda = \mathbb{N}_0$. Vậy chuỗi này là một chuỗi lũy thừa, và nó xác định thác triển của $f$ lên $\Delta$. Một điểm có độ đo 0, nên chuẩn không thay đổi.

Do đó $A^2(\Delta \setminus \{0\})$ là không gian gồm mọi hạn chế của các hàm trong $A^2(\Delta)$, với cùng tích trong. Nhân là $\frac{1}{\pi (1 - z \bar w)^2}$.
:::

::: solution exr:berg-triangle
Trên $T$, ta có $w \ne 0$, và $z = 0$ là có thể. Vậy $z^a w^b$ chỉnh hình với $a \ge 0$ và $b \in \mathbb{Z}$. Trước hết ta lấy tích phân trên $\lvert z \rvert < \lvert w \rvert$:
$$ \lVert z^a w^b \rVert^2 = \int_\Delta \lvert w \rvert^{2b} \, \frac{\pi \lvert w \rvert^{2a+2}}{a + 1} \, d\lambda(w) = \frac{2\pi^2}{a+1} \int_0^1 \varrho^{2(a + b) + 3} \, d\varrho . $$
Số này hữu hạn khi và chỉ khi $a + b \ge -1$, và khi đó nó bằng $\frac{\pi^2}{(a+1)(a+b+2)}$.

Đặt $m = a + b + 1 \ge 0$, $x = z \overline{z'}$ và $y = w \overline{w'}$. Khi đó $x^a y^b = \frac1y \bigl( \frac xy \bigr)^a y^m$, và
$$ K_T = \frac{1}{\pi^2 y} \sum_{a=0}^\infty (a+1) \Bigl( \frac xy \Bigr)^a \sum_{m=0}^\infty (m+1) \, y^m = \frac{1}{\pi^2 \, y \, \bigl( 1 - \frac xy \bigr)^2 (1 - y)^2} . $$
Đây là @eq:berg-triangle.
:::

::: solution exr:berg-increasing
Đặt $k_\nu = K_{\Omega_\nu}(\cdot, w)$ và $c_\nu = K_{\Omega_\nu}(w, w)$. Theo phần 5 của @thm:berg-kernel, các số $c_\nu$ giảm và không nhỏ hơn $K_\Omega(w, w)$. Gọi $c$ là giới hạn của chúng.

Mỗi tập compact $Q \subset \Omega$ là tập con của một $\Omega_\mu$ nào đó. Với $\nu \ge \mu$, chuẩn của $k_\nu$ trên $\Omega_\mu$ không vượt quá $\sqrt{c_\nu} \le \sqrt{c_1}$. Vậy theo @eq:berg-compact cho $\Omega_\mu$, các hàm $k_\nu$ với $\nu \ge \mu$ có một cận chung trên $Q$. Theo @thm:hsev-montel cho $\Omega_1, \Omega_2, \ldots$ và một dãy đường chéo, mỗi dãy con của $(k_\nu)$ có một dãy con hội tụ đều địa phương trên $\Omega$ đến một hàm $k \in \mathcal{O}(\Omega)$.

Ta có $k(w) = c$. Theo @thm:mct-fatou, với $k_\nu$ được kéo dài bằng 0, $\lVert k \rVert^2 \le \lim c_\nu = c$. Nếu $c > 0$, phần 4 của @thm:berg-kernel cho ta $K_\Omega(w, w) \ge \lvert k(w) \rvert^2 / \lVert k \rVert^2 \ge c$. Với $c = 0$, điều này cũng đúng. Vậy $c = K_\Omega(w, w)$, và với $K_w = K_\Omega(\cdot, w)$
$$ \lVert k - K_w \rVert^2 = \lVert k \rVert^2 - 2 \operatorname{Re} (K_w, k) + \lVert K_w \rVert^2 \le c - 2c + c = 0 . $$
Vậy $k = K_w$ với mỗi dãy con như vậy. Do đó toàn bộ dãy $(k_\nu)$ hội tụ đều địa phương đến $K_w$.
:::

::: solution exr:berg-bidisc
Theo @ex:berg-metric-ball, một đường cong $\gamma = (\gamma_1, \gamma_2)$ trên $[0, 1]$ có độ dài $\sqrt2 \int_0^1 \sqrt{h_1^2 + h_2^2} \, dt$ với $h_j = \lvert \gamma_j' \rvert / (1 - \lvert \gamma_j \rvert^2)$. Cho $\gamma$ đi từ $(0, 0)$ đến $(r, s)$.

*Cận dưới.* Ta chỉ ra rằng $\int_0^1 h_1 \, dt \ge R = \operatorname{artanh} r$. Với $r > 0$, gọi $t_0$ là không điểm cuối cùng của $\gamma_1$. Với $t > t_0$, ta có $\bigl\lvert \frac{d}{dt} \lvert \gamma_1 \rvert \bigr\rvert \le \lvert \gamma_1' \rvert$, nên $h_1$ không nhỏ hơn đạo hàm của $\operatorname{artanh} \lvert \gamma_1 \rvert$. Lấy tích phân từ $t_0$ đến 1. Tương tự, $\int h_2 \, dt \ge S = \operatorname{artanh} s$. Độ dài của vectơ $\int (h_1, h_2) \, dt$ không vượt quá tích phân của độ dài. Vậy độ dài của $\gamma$ không nhỏ hơn $\sqrt2 \sqrt{R^2 + S^2}$.

*Một đường cong có độ dài này.* Lấy $\gamma(t) = (\tanh(Rt), \tanh(St))$. Khi đó $h_1 = R$ và $h_2 = S$. Khoảng cách là
$$ \sqrt{2} \, \sqrt{(\operatorname{artanh} r)^2 + (\operatorname{artanh} s)^2} . $$
Với $0 < s < r$, thương $h_1 / h_2$ không phải là hằng số trên đoạn thẳng từ $(0, 0)$ đến $(r, s)$. Vậy đoạn thẳng này dài hơn $\gamma$.
:::

::: solution exr:berg-isometry
Theo @eq:berg-metric-ball, $\lvert v \rvert_0^2 = (n+1) \lvert v \rvert^2$. Vậy ánh xạ tuyến tính $A = F'(0)$ thỏa mãn $\lvert A v \rvert = \lvert v \rvert$ với mọi $v$, nên là một ánh xạ unita. Ánh xạ $A^{-1} \circ F$ biến $B_n$ vào $B_n$, giữ cố định điểm 0, và có đạo hàm $I$ tại đó. Theo @thm:hsev-cartan, ánh xạ này là ánh xạ đồng nhất. Vậy $F = A$.

Nhờ các tự đẳng cấu $\varphi_a$, ta được nhiều hơn. Chỉ cần một ánh xạ chỉnh hình $B_n \to B_n$ giữ nguyên mêtric Bergman tại một điểm thì ánh xạ đó đã là một tự đẳng cấu.
:::

::: solution exr:berg-annulus-projection
Trong tọa độ cực, $\int_A \overline{z^k} \, \bar z \, d\lambda = 0$ với $k \ne -1$. Với $k = -1$, hàm $\overline{z^{-1}} \, \bar z = 1$ có tích phân $\pi (1 - r^2)$. Theo @ex:berg-annulus, $\lVert z^{-1} \rVert^2 = 2\pi \log \frac1r$. Vậy
$$ P_A \bar z = \frac{1 - r^2}{2 \log(1/r)} \cdot \frac1z , \qquad u = \bar z - \frac{1 - r^2}{2 \log(1/r)} \cdot \frac1z . $$
Ở đây $u = \bar z - P_A \bar z$ là một nghiệm của $\bar\partial u = d\bar z$ và trực giao với $A^2(A)$. Vậy đây là nghiệm có chuẩn nhỏ nhất. Trên đĩa, nghiệm này là $\bar z$ (@ex:berg-projection).
:::

::: solution exr:berg-one-variable
Dùng $L = \frac{\partial}{\partial\bar z} - i z \frac{\partial}{\partial u}$ từ @eq:berg-heisenberg. Nếu $f$ chỉ phụ thuộc vào $z$ thì $L f = \partial f / \partial \bar z = 0$, nên $f$ là một hàm chỉnh hình của $z$. Nếu $f$ chỉ phụ thuộc vào $u$ thì $- i z f'(u) = 0$, kể cả tại các điểm có $z \ne 0$. Vậy $f' = 0$, và $f$ là hàm hằng.

Trên siêu mặt phẳng $\operatorname{Im} w = 0$, câu trả lời thứ hai thì khác: ở đó mỗi hàm của $u$ thuộc lớp $C^1$ là một hàm CR.
:::

::: solution exr:berg-flat-piece
Trên $M$, trường duy nhất, sai khác một thừa số, là $\partial / \partial\bar z$. Hàm $f$ không phụ thuộc vào $z$, nên là một hàm CR.

Gọi $F$ là thác triển. Hàm $w \mapsto F(0, w)$ liên tục ở gần 0 trên $\{ \operatorname{Im} w \ge 0 \}$ và chỉnh hình với $\operatorname{Im} w > 0$. Trên trục thực, hàm này có các giá trị thực $h(w)$. Theo phần 2 của @thm:harm-schwarz-reflection, hàm này thác triển được thành một hàm chỉnh hình ở gần 0. Vậy $h$ giải tích thực ở gần 0.

Chẳng hạn, $h(u) = e^{-1/u^2}$ với $h(0) = 0$ là hàm trơn và không giải tích thực tại 0. Đối với phía kia, ta dùng $w \mapsto F(0, -w)$. Vậy hàm $f$ này không thác triển được sang phía nào của $M$, mặc dù $M$ và $f$ trơn.
:::

::: solution exr:berg-moments
1. Theo @thm:berg-bochner, tồn tại một hàm liên tục $F$ trên hình cầu đóng, chỉnh hình ở bên trong, với $F = f$ trên $S$. Với $\zeta = (z, w) \in S$, đặt $q(\zeta) = z^a w^b$ và $m = a + b \ge 1$. Hàm $\lambda \mapsto \lambda^m F(\lambda \zeta)$ liên tục với $\lvert \lambda \rvert \le 1$, chỉnh hình với $\lvert \lambda \rvert < 1$, và bằng 0 tại $\lambda = 0$. Vậy trung bình của hàm này trên đường tròn đơn vị bằng 0. Độ đo $\sigma$ không thay đổi qua $\zeta \mapsto e^{i\theta} \zeta$. Do đó
$$ \int_S f q \, d\sigma = \int_S \Bigl( \frac{1}{2\pi} \int_0^{2\pi} F(e^{i\theta} \zeta) \, e^{i m \theta} \, d\theta \Bigr) q(\zeta) \, d\sigma(\zeta) = 0 . $$
2. Lấy $f = \lvert z \rvert^2$. Cũng phép quay đó cho ta $\int_S f q \, d\sigma = e^{i m \theta} \int_S f q \, d\sigma$ với mọi $\theta$, nên tích phân bằng 0. Nhưng $L f = z w \ne 0$ (@ex:berg-boundary-sphere).

Trong trường hợp một biến, điều kiện $\oint f z^{k} \, dz = 0$ với mọi $k \ge 0$ cũng là điều kiện đủ. Ở đây thì không.
:::

::: solution exr:berg-compute
1. Đặt $r_0 = \lvert z \rvert^2 + \lvert w \rvert^4 - 1$. Gradient thực của hàm này tại một điểm có các tọa độ thực là $(2z, 4 w^3)$. Tại $p$, gradient là $(\sqrt3, \sqrt2)$, với độ dài $\sqrt5$. Vậy $\nu = \frac{1}{\sqrt5} (\sqrt3, \sqrt2)$ và $\rho = r_0 / \sqrt5$. Các vectơ tiếp xúc phức tại $p$ là các bội của vectơ đơn vị $\frac{1}{\sqrt5} (\sqrt2, -\sqrt3)$. Dạng Levi của $r_0$ là $\lvert v_1 \rvert^2 + 4 \lvert w \rvert^2 \lvert v_2 \rvert^2$ với $4 \lvert w \rvert^2 = 2$. Do đó
$$ \lambda = \frac{1}{\sqrt5} \cdot \frac{2 + 2 \cdot 3}{5} = \frac{8}{5\sqrt5} = 0.71554 , \qquad \lim_{d \to 0} d^3 K_E = \frac{\lambda}{2 \pi^2} = 0.03625 . $$
2. Các chuẩn có trong @ex:berg-ellipsoid. Chương trình dùng lôgarit của chúng, vì các số $a!$ quá lớn khi $a$ lớn.

```go file=examples/N15/bergman/bergman.go region=kernel
// LogNorm gives the logarithm of ‖z^a w^b‖² on a domain.
type LogNorm func(a, b int) float64

func lgamma(x float64) float64 {
    v, _ := math.Lgamma(x)
    return v
}

// Ball is for |z|² + |w|² < 1, Bidisc for |z|, |w| < 1.
func Ball(a, b int) float64 {
    return 2*math.Log(math.Pi) + lgamma(float64(a+1)) + lgamma(float64(b+1)) - lgamma(float64(a+b+3))
}

func Bidisc(a, b int) float64 {
    return 2*math.Log(math.Pi) - math.Log(float64(a+1)*float64(b+1))
}

// Ellipsoid is for |z|² + |w|⁴ < 1.
func Ellipsoid(a, b int) float64 {
    c := float64(b+3) / 2
    return 2*math.Log(math.Pi) + lgamma(float64(a+1)) + lgamma(c) -
        math.Log(float64(b+1)) - lgamma(float64(a+1)+c)
}

// Diagonal sums |z^a w^b|² / ‖z^a w^b‖² for a, b < n, with x = |z|² > 0
// and y = |w|² > 0.
func Diagonal(norm LogNorm, x, y float64, n int) float64 {
    lx, ly := math.Log(x), math.Log(y)
    s := 0.0
    for a := range n {
        for b := range n {
            s += math.Exp(float64(a)*lx + float64(b)*ly - norm(a, b))
        }
    }
    return s
}

// Limit multiplies the kernel at p - dν by d³. The point p and the normal ν
// have real coordinates.
func Limit(norm LogNorm, p, nu [2]float64, d float64, n int) float64 {
    z, w := p[0]-d*nu[0], p[1]-d*nu[1]
    return d * d * d * Diagonal(norm, z*z, w*w, n)
}
```

Tổng với $n = 200$ cho ta $0.03872$ khi $d = 0.1$. Khi $d = 0.01$, ta cần nhiều số hạng hơn: $n = 2000$ cho ta $0.03648$. Công thức tường minh @eq:berg-ellipsoid cho ta cùng các số này, và $0.03625$ khi $d = 0.0001$. Ở gần biên, chuỗi hội tụ chậm, vì số các số hạng cần dùng tăng như $\frac1d$ theo mỗi biến.
:::

::: solution exr:berg-annulus-zeros
Đặt $\ell = \log \frac1r$.

1. Với $t = -r$, cả hai lũy thừa trong @eq:berg-annulus là $(-r)^k$, nên
$$ g(-r) = \frac{1}{2 \ell} + 2 \sum_{k=1}^\infty (-1)^k b_k , \qquad b_k = \frac{k \, r^k}{1 - r^{2k}} . $$
Ta có $b_{k+1} / b_k \le \frac{k+1}{k} \, r \le 2r < 1$. Vậy các $b_k$ giảm về 0, và tổng đan dấu không nhỏ hơn $-b_1$. Từ đó ta được $g(-r) \ge \frac{1}{2\ell} - \frac{2r}{1 - r^2}$, và cận này dương khi và chỉ khi $r \ell < \frac14 (1 - r^2)$. Hàm $r \log \frac1r$ tăng với $r < \frac1e$. Vậy với $r \le \frac1{10}$, hàm này không vượt quá $\frac{\log 10}{10} < 0.231$, và $\frac14 (1 - r^2) \ge 0.247$.
2. Đặt $q = r^2$, và cho $x$ với $q < x < 1$. Ta dùng $\frac{1}{1 - q^k} = 1 + \frac{q^k}{1 - q^k}$ cho các lũy thừa của $t = -x$, và $\sum_{k \ge 1} k (-x)^k = - \frac{x}{(1+x)^2}$:
$$ g(-x) = \frac{1}{2\ell} - \frac{x}{(1 + x)^2} + \sum_{k=1}^\infty (-1)^k \, \frac{k \, q^k}{1 - q^k} \bigl( x^k + x^{-k} \bigr) . $$
Chuỗi này hội tụ đều với $x$ ở gần 1. Vậy khi $x \to 1$, giới hạn là
$$ \frac{1}{2\ell} - \frac14 + 2 \sum_{k=1}^\infty (-1)^k \, \frac{k \, q^k}{1 - q^k} . $$
Tổng cuối cùng là số âm, vì các số hạng đan dấu, có giá trị tuyệt đối giảm dần, và số hạng đầu tiên âm. Hơn nữa, $\frac{1}{2\ell} \le \frac{1}{2 \log 10} < 0.218$. Vậy giới hạn này là số âm.
3. Hàm $x \mapsto g(-x)$ liên tục trên $(r^2, 1)$. Hàm này dương tại $x = r$ và âm ở gần 1. Vậy hàm này có một không điểm $x_0 \in (r, 1)$. Với $\lvert z \rvert^2 = x_0$ và $w = -z$, ta có $t = -x_0 \ne 0$, và $\pi t \, K_A(z, -z) = g(-x_0) = 0$. Nếu $F \colon A \to D$ song chỉnh hình thì @eq:berg-transform cho ta $K_D(F(z), F(-z)) = 0$, vì các định thức khác 0.

Skwarczyński là người đầu tiên tìm ra các không điểm như vậy, đối với các hình vành khăn có $r < e^{-2}$ [@skwarczynski1969]. Rosenthal mở rộng kết quả này cho mọi $r$ với $0 < r < 1$ [@dinew2010].
:::

::: solution exr:berg-proper
1. Đặt $\Omega_1 = \{ z \in \Omega : \det F'(z) \ne 0 \}$. Theo @thm:hsev-inverse, tập mở này là hợp đếm được của các tập mở mà trên đó $F$ là đơn ánh. Vậy tập này là hợp rời đếm được của các tập Borel $B_i$ mà trên đó $F$ là đơn ánh. Với $f \in A^2(\Omega')$, phép đổi biến trên mỗi $B_i$ cho ta
$$ \int_\Omega \lvert f \circ F \rvert^2 \, \lvert \det F' \rvert^2 \, d\lambda = \sum_i \int_{F(B_i)} \lvert f \rvert^2 \, d\lambda = \int_{\Omega'} N \, \lvert f \rvert^2 \, d\lambda \le m \, \lVert f \rVert^2 , $$
trong đó $N(w) \le m$ là số nghịch ảnh của $w$ trong $\Omega_1$. Vậy $T f = (f \circ F) \det F'$ thuộc $A^2(\Omega)$ với $\lVert T f \rVert^2 \le m \lVert f \rVert^2$. Chọn $f$ với $\lVert f \rVert \le 1$ và $\lvert f(F(z)) \rvert^2 = K_{\Omega'}(F(z), F(z))$. Khi đó $\lvert T f(z) \rvert^2 \le m \, K_\Omega(z, z)$, theo phần 4 của @thm:berg-kernel.
2. Ở đây $E = F^{-1}(B_2)$ và $\det F' = 2w$. Mỗi điểm của $B_2$ có tọa độ thứ hai $\ne 0$ có đúng hai nghịch ảnh. Vậy $N = 2$ hầu khắp nơi, và $T / \sqrt2$ giữ nguyên chuẩn và tích trong. Toán tử này đưa $z^a w^b$ đến $\sqrt2 \, z^a w^{2b+1}$, là một bội của một đơn thức với lũy thừa lẻ của $w$, và mỗi đơn thức như vậy đều xuất hiện. Vậy một hệ trực chuẩn đầy đủ $(e_j)$ gồm các đơn thức trên $B_2$ cho ta phần lẻ của một hệ như vậy trên $E$. Trong @eq:berg-monomials, phần lẻ của $K_E$ là
$$ \sum_j \tfrac{1}{\sqrt2} \, T e_j(z, w) \, \overline{\tfrac{1}{\sqrt2} \, T e_j(z', w')} = \tfrac12 \cdot 2w \cdot 2 \overline{w'} \, K_{B_2}\bigl( F(z, w), F(z', w') \bigr) . $$
*Kiểm tra.* Theo ký hiệu của @eq:berg-ellipsoid, phần lẻ theo $y$ là
$$ \frac{1}{4 \pi^2 s^3} \Bigl( \frac{3s - y}{(s - y)^3} - \frac{3s + y}{(s + y)^3} \Bigr) = \frac{1}{4 \pi^2 s^3} \cdot \frac{16 \, s^3 y}{(s^2 - y^2)^3} = \frac{4 y}{\pi^2 (1 - x - y^2)^3} . $$
Theo @eq:berg-ball, số này bằng $2 y \, K_{B_2}(F(z, w), F(z', w'))$.
:::

::: solution exr:berg-wong
Ta viết $e = (0, \ldots, 0, 1)$ và $\eta B_n = \{ \eta \zeta : \zeta \in B_n \}$.

*Bước 1.* Đặt $A = \Psi'(0)$, và cho $v, v'$ là các vectơ đơn vị. Hàm $\lambda \mapsto \langle \Psi(\lambda v), v' \rangle$ ánh xạ $\Delta$ vào $\Delta$ và 0 đến 0. Theo bổ đề Schwarz, $\lvert \langle A v, v' \rangle \rvert \le 1$. Vậy mọi giá trị kỳ dị của $A$ không vượt quá 1, và $\lvert \det A \rvert$ là tích của chúng. Nếu tích này bằng 1 thì tất cả chúng đều bằng 1, và $A$ là unita. Khi đó $A^{-1} \circ \Psi$ ánh xạ $B_n$ vào $B_n$, giữ cố định điểm 0 và có đạo hàm $I$ tại đó. Theo @thm:hsev-cartan, đây là ánh xạ đồng nhất, nên $\Psi = A$.

*Bước 2.* Giả sử $G(x) \in \partial\Omega$ với một $x \in D$ nào đó. Theo phần 2 của @lem:plsh-strong, tồn tại một hàm xác định đa điều hòa dưới ngặt $\rho$ ở gần $G(x)$. Hàm $\rho \circ G$ đa điều hòa dưới ở gần $x$, không vượt quá 0, và bằng 0 tại $x$. Theo nguyên lý cực đại, hàm này bằng 0 ở gần $x$. Theo @eq:plsh-levi-map, dạng Levi của hàm này là $L_\rho(G; G' v) = 0$, nên $G' = 0$ ở gần $x$. Theo @thm:hsev-identity, $G$ là ánh xạ hằng.

Các ánh xạ $F_\nu$ bị chặn đều. Theo @thm:hsev-montel, mỗi dãy con có một dãy con hội tụ đều địa phương đến một ánh xạ $G \colon \Omega \to \mathbb{C}^n$, với các giá trị trong $\overline\Omega$ và $G(a) = p$. Vậy $G$ là ánh xạ hằng và bằng $p$. Do đó $F_\nu \to p$ đều địa phương.

*Bước 3, các hằng số.* Ở gần $p$, lấy một hàm xác định $\rho$ thuộc lớp $C^2$, và với $q \in \partial\Omega$ ở gần $p$, lấy hàm $\rho / \lvert d\rho(q) \rvert$. Các trị riêng $\lambda_j(q)$ là các hàm liên tục của $q$, không kể thứ tự của chúng. Vậy chúng nằm giữa hai hằng số dương. Các đạo hàm cấp hai của $\rho$ liên tục đều ở gần $p$. Vậy sai số $o(\lvert z - q \rvert^2)$ trong công thức Taylor tại $q$ nhỏ đều theo $q$, và các đa thức $Q$ có hệ số bị chặn.

Cố định $\varepsilon > 0$ nhỏ hơn mọi $\lambda_j(q)$. Khi đó $C$ và $M$ có thể được chọn chung cho mọi $q$ ở gần $p$. Ánh xạ $\Phi_q$ là một ánh xạ unita và một phép tịnh tiến, tiếp theo là ánh xạ đồng nhất cộng với một đa thức bậc 2 có hệ số bị chặn. Vậy tồn tại $r, r' > 0$ sao cho mỗi $\Phi_q$ song chỉnh hình trên hình cầu $U_q$ bán kính $r$ quanh $q$, và ảnh của ánh xạ này chứa $V = \{ \lvert w \rvert < r' \}$. Với $r$ và $r'$ nhỏ, chứng minh của @thm:berg-boundary cho ta
$$ E_{+,q} \cap V \subseteq \Phi_q(\Omega \cap U_q) \subseteq E_{-,q} . $$

*Bước 3, các ánh xạ.* Đặt $a_\nu = F_\nu(a)$, gọi $q_\nu$ là một điểm biên gần $a_\nu$ nhất, và $d_\nu$ là khoảng cách giữa chúng. Khi đó $q_\nu \to p$, và $a_\nu$ nằm trên pháp tuyến trong tại $q_\nu$. Viết $\Phi_\nu$ và $E_{\pm,\nu}$ thay cho $\Phi_q$ và $E_{\pm,q}$ khi $q = q_\nu$. Như trong chứng minh của định lý, $w_\nu = \Phi_\nu(a_\nu)$ có $w_\nu' = 0$ và $-q_\pm(w_\nu) = d_\nu + O(d_\nu^2)$, trong đó $q_\pm$ là các hàm của $E_{\pm,\nu}$.

Gọi $A_\pm$ là các ánh xạ afin từ $E_{\pm,\nu}$ lên $B_n$ trong chứng minh của @lem:berg-model, và đặt $b_\pm = A_\pm(w_\nu)$. Các ánh xạ $\varphi_b$ là các ánh xạ của @prop:hsev-automorphisms. Khi đó
$$ h_\pm = A_\pm^{-1} \circ \varphi_{b_\pm} \colon B_n \to E_{\pm,\nu} , \qquad h_\pm(0) = w_\nu $$
song chỉnh hình. Vì $w_\nu \to 0$, ta có $b_\pm \to e$.

Cố định $\eta \in (0, 1)$. Từ công thức của $\varphi_b$, ta tính được $1 - \langle \varphi_b(\zeta), b \rangle = (1 - \lvert b \rvert^2) / (1 - \langle \zeta, b \rangle)$. Với $\zeta \in \eta B_n$, giá trị tuyệt đối của số này không vượt quá $(1 - \lvert b \rvert^2) / (1 - \eta)$. Hơn nữa, $\lvert \varphi_b(\zeta) - b \rvert^2 \le 2 \operatorname{Re} (1 - \langle \varphi_b(\zeta), b \rangle)$. Vậy $\varphi_{b_+} \to e$ đều trên $\eta B_n$. Các ánh xạ $A_+^{-1}$ đưa $e$ đến 0, và các phần tuyến tính của chúng bị chặn. Do đó $h_+(\eta B_n) \subseteq E_{+,\nu} \cap V$ với $\nu$ lớn, và
$$ g_\nu(\zeta) = F_\nu^{-1} \bigl( \Phi_\nu^{-1} ( h_+(\eta \zeta) ) \bigr) , \qquad g_\nu \colon B_n \to \Omega , \quad g_\nu(0) = a . $$

Cho $Q \subset \Omega$ là một tập compact có $a$ thuộc phần trong. Theo bước 2, $F_\nu(Q) \subseteq U_{q_\nu}$ với $\nu$ lớn. Vậy $H_\nu = h_-^{-1} \circ \Phi_\nu \circ F_\nu$ được xác định ở gần $Q$, với các giá trị trong $B_n$ và $H_\nu(a) = 0$. Ở gần 0, ta có $H_\nu(g_\nu(\zeta)) = h_-^{-1}(h_+(\eta \zeta))$.

*Bước 3, định thức.* Theo @thm:berg-transform, $\lvert \det h_\pm'(0) \rvert^2 \, K_{E_{\pm,\nu}}(w_\nu, w_\nu) = K_{B_n}(0, 0)$. Vậy theo @eq:berg-model,
$$ \lvert \det (H_\nu \circ g_\nu)'(0) \rvert^2 = \eta^{2n} \, \frac{K_{E_{-,\nu}}(w_\nu, w_\nu)}{K_{E_{+,\nu}}(w_\nu, w_\nu)} = \eta^{2n} \prod_{j<n} \frac{\lambda_j(q_\nu) - \varepsilon}{\lambda_j(q_\nu) + \varepsilon} \cdot \Bigl( \frac{d_\nu + O(d_\nu^2)}{d_\nu + O(d_\nu^2)} \Bigr)^{n+1} . $$
Thừa số cuối cùng dần tới 1 khi $\nu \to \infty$. Bây giờ cho $Q_1 \subset Q_2 \subset \cdots$ là các tập compact có hợp của các phần trong là $\Omega$, với $a$ thuộc phần trong của $Q_1$. Với mỗi $k$ đủ lớn, lấy $\varepsilon = \frac1k$ và $\eta = 1 - \frac1k$. Sau đó chọn $\nu = \nu_k$ lớn đến mức $g_\nu$ được xác định, $H_\nu$ được xác định ở gần $Q_k$, và thừa số cuối cùng không nhỏ hơn $1 - \frac1k$. Ta viết $g_k$ và $H_k$ cho các ánh xạ này. Khi đó $\liminf \lvert \det (H_k \circ g_k)'(0) \rvert \ge 1$.

*Bước 4.* Theo @thm:hsev-montel và một dãy đường chéo, ta có thể giả sử $g_k \to g$ đều địa phương trên $B_n$ và $H_k \to H$ đều địa phương trên $\Omega$. Các giá trị của $g$ thuộc $\overline\Omega$, và $g(0) = a \in \Omega$. Theo bước 2, $g(B_n) \subseteq \Omega$. Các giá trị của $H$ thuộc hình cầu đóng, và $H(a) = 0$. Nếu $\lvert H(x) \rvert = 1$ với một $x$ nào đó thì giá trị tuyệt đối của hàm $\langle H, H(x) \rangle$ lớn nhất tại $x$. Khi đó hàm này là hằng trên tập liên thông $\Omega$, trái với $H(a) = 0$. Vậy $H(\Omega) \subseteq B_n$.

Đặt $\Psi = H \circ g \colon B_n \to B_n$. Ở gần 0, các ánh xạ $H_k \circ g_k$ hội tụ đều đến $\Psi$, nên các đạo hàm của chúng tại 0 cũng hội tụ. Do đó $\Psi(0) = 0$ và $\lvert \det \Psi'(0) \rvert \ge 1$. Theo bước 1, $\Psi$ là ánh xạ unita.

Đặt $g_0 = g \circ \Psi^{-1}$. Khi đó $H \circ g_0 = \mathrm{id}$ trên $B_n$. Vậy $\det g_0' \ne 0$, và theo @thm:hsev-inverse, tập $g_0(B_n)$ là tập mở. Trên tập này, $g_0 \circ H = \mathrm{id}$. Theo @thm:hsev-identity, điều này đúng trên tập liên thông $\Omega$. Vậy $H \colon \Omega \to B_n$ song chỉnh hình, với ánh xạ ngược $g_0$.

Định lý đầu tiên thuộc loại này là của Burns và Shnider, bằng các phương pháp của Chern và Moser. Wong [@wong1977] và Rosay thấy rằng chỉ cần biết biên ở gần $p$ là đủ. Pinchuk làm cho chứng minh đơn giản hơn bằng một phép đổi thang đo, và chứng minh của ta thuộc loại này. Các nhận xét này dựa theo [@sukhov2019].
:::

::: solution exr:berg-lean
Vectơ `kerVec b ev w` là $k_w$. Trong Mathlib, tích trong tuyến tính theo vị trí thứ hai, như trong chương này.

```lean
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Reproducing

open ComplexConjugate

variable {X ι H : Type*} [Fintype ι] [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- The vector that represents the evaluation at `w`. -/
noncomputable def kerVec (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (w : X) : H :=
  ∑ i, conj (ev (b i) w) • b i

theorem kerVec_inner (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (w : X) (f : H) :
    inner ℂ (kerVec b ev w) f = ev f w := by
  conv_rhs => rw [← b.sum_repr f]
  simp only [kerVec, sum_inner, inner_smul_left, Complex.conj_conj, map_sum, map_smul,
    Finset.sum_apply, Pi.smul_apply, smul_eq_mul, b.repr_apply_apply]
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

theorem ev_kerVec (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (z w : X) :
    ev (kerVec b ev w) z = ∑ i, ev (b i) z * conj (ev (b i) w) := by
  simp only [kerVec, map_sum, map_smul, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  exact Finset.sum_congr rfl fun i _ => mul_comm _ _

theorem kerVec_unique (b : OrthonormalBasis ι ℂ H) (ev : H →ₗ[ℂ] X → ℂ) (w : X) (k : H)
    (hk : ∀ f, inner ℂ k f = ev f w) : k = kerVec b ev w :=
  ext_inner_right ℂ fun f => by rw [hk f, kerVec_inner]
```

Chứng minh thứ nhất viết $f = \sum_i \langle b_i, f \rangle \, b_i$ và dùng tính tuyến tính của $\mathrm{ev}$. Trong chứng minh cuối cùng, hai vectơ có cùng các tích trong thì bằng nhau. Đối với số chiều vô hạn, Mathlib có `RKHS.kernel`, trong đó các phiếm hàm lấy giá trị phải bị chặn.
:::
