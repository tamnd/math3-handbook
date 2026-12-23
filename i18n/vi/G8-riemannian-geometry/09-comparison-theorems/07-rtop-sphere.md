---
title: "Các định lý mặt cầu"
source: content/G8-riemannian-geometry/09-comparison-theorems/07-rtop-sphere.md
source_hash: "94fed35d"
translator: agent
reviewed_by: ""
---

Trên mặt cầu, mỗi điểm $p$ có một điểm xa nhất $q$, và dòng dọc theo các kinh tuyến đi từ $p$ đến $q$. Mục này tìm một dòng như vậy trên mỗi đa tạp đầy đủ có $K \ge 1$ và có đường kính lớn hơn $\frac{\pi}{2}$.

## Điểm tới hạn của một hàm khoảng cách

Cho $M$ đầy đủ và liên thông, $p \in M$ và $x \ne p$. Hàm $d(p, \cdot)$ không trơn trên quỹ tích cắt. Nhưng ta biết nó giảm theo những hướng nào: dọc theo các đường trắc địa ngắn nhất đến $p$. Cho $\Gamma_x \subset T_xM$ là tập các vectơ ban đầu của mọi đường trắc địa ngắn nhất có tốc độ đơn vị từ $x$ đến $p$. Tập này compact và khác rỗng.

::: definition def:rtop-critical (Điểm tới hạn)
Điểm $x$ là một **điểm tới hạn của một hàm khoảng cách** $d(p, \cdot)$ nếu với mỗi $v \in T_xM$ có $u \in \Gamma_x$ với $\langle u, v \rangle \ge 0$. Chính $p$ cũng được gọi là tới hạn. Các điểm khác gọi là *chính quy*.
:::

Vậy $x$ chính quy khi và chỉ khi có một $v$ với $\langle u, v \rangle < 0$ với mọi $u \in \Gamma_x$ (@fig:rtop-critical). Khi đó ta có thể đi ra xa $p$ theo hướng $v$.

::: lemma lem:rtop-berger-max (Berger)
Nếu $d(p, \cdot)$ có một cực đại địa phương tại $q \ne p$, thì $q$ là điểm tới hạn đối với $p$.
:::

::: proof
Cho $v \in T_qM$ là một vectơ đơn vị và $c(t) = \exp_q(tv)$. Với $t_j \to 0$, $t_j > 0$, cho $u_j$ là vectơ ban đầu của một đường trắc địa ngắn nhất $\sigma_j$ từ $c(t_j)$ đến $p$, và cho $u_j \to u$ theo một dãy con. Khi đó $u \in \Gamma_q$. Cho $\theta_j$ là góc giữa $u_j$ và $-c'(t_j)$, tức là hướng quay về $q$. Cố định một $s > 0$ nhỏ. Khoảng cách đến $\sigma_j(s)$ trơn ở gần $q$, với các cận không phụ thuộc $j$. Vậy
$$ d(p, q) \le d(p, c(t_j)) - s + d(\sigma_j(s), q) \le d(p, c(t_j)) - t_j \cos\theta_j + C t_j^2 . $$ {#eq:rtop-berger-max}
Với $j$ lớn, ta có $d(p, c(t_j)) \le d(p, q)$, nên $\cos\theta_j \le Ct_j$. Khi qua giới hạn, $\langle u, -v \rangle \le 0$.
:::

::: example ex:rtop-torus-critical (Xuyến vuông)
Trên $\mathbb{R}^2/\mathbb{Z}^2$, cho $p = 0$. Một điểm nằm ngoài quỹ tích cắt chỉ có một $u$, nên nó chính quy. Trên quỹ tích cắt (@ex:svar-cut-examples), một điểm $(\frac12, y)$ với $0 < |y| < \frac12$ có hai vectơ $u$, cả hai đều có một phần theo hướng của $-y$. Vậy nó chính quy. Với $y = 0$, hai vectơ đó ngược nhau, và điểm này tới hạn. Điểm $(\frac12, \frac12)$ với bốn vectơ cũng tới hạn. Vậy có bốn điểm tới hạn: $0$, $(\frac12, 0)$, $(0, \frac12)$ và $(\frac12, \frac12)$.
:::

::: figure fig:rtop-critical {fig=g8-rtop-critical width=1.0}
Xuyến vuông với $p$ ở các góc của ô. Các mũi tên là các vectơ của $\Gamma_x$, và các đoạn thẳng là các đường trắc địa ngắn nhất đến $p$. (a) Điểm $(\frac12, 0)$ và điểm giữa $(\frac12, \frac12)$ tới hạn: không nửa mặt phẳng nào chứa mọi mũi tên trong phần trong của nó. (b) Điểm $(\frac12, 0.3)$ trên quỹ tích cắt và điểm $(0.3, 0.7)$ chính quy. Đường nét đứt có mọi mũi tên nằm về một phía.
:::

## Định lý Grove và Shiohama

Một **định lý mặt cầu** suy ra từ các cận của độ cong và của kích thước rằng một đa tạp là một mặt cầu.

::: theorem thm:rtop-grove-shiohama (Grove và Shiohama)
Cho $M$ là một đa tạp Riemann đầy đủ, liên thông, có số chiều $n \ge 2$ với $K \ge 1$ và $\operatorname{diam} M > \frac{\pi}{2}$. Khi đó $M$ đồng phôi với $S^n$.
:::

::: proof
*Kế hoạch: lấy hai điểm $p$ và $q$ có khoảng cách lớn nhất. Theo định lý Toponogov, không điểm nào khác tới hạn. Vậy có một trường vectơ trên $M \setminus \{p, q\}$ có dòng đi từ $p$ đến $q$ (@fig:rtop-sphere).*

Theo @thm:svar-bonnet-myers, $M$ compact. Cho $D = \operatorname{diam} M = d(p, q) > \frac{\pi}{2}$.

*Bước 1. Góc tại một điểm thứ ba.* Cho $x \ne p, q$, với $a = d(x, p)$ và $b = d(x, q)$. Cho $u \in \Gamma_x$, cho $u'$ là vectơ ban đầu của một đường trắc địa ngắn nhất từ $x$ đến $q$, và $\alpha$ là góc giữa chúng. Ta khẳng định rằng $\alpha > \frac{\pi}{2}$. Theo @thm:rtop-toponogov và @eq:rtop-cosines với $k = 1$
$$ \cos D \ge \cos a \cos b + \sin a \sin b \cos\alpha . $$ {#eq:rtop-angle}
Ở đây $0 < a, b \le D$ và $\cos D < 0$. Giả sử $\cos\alpha \ge 0$. Khi đó $\cos a \cos b \le \cos D < 0$. Vậy một trong hai số $a$ và $b$, giả sử là $a$, nhỏ hơn $\frac{\pi}{2}$, và số kia lớn hơn. Vì $b \le D$, ta có $\cos b \ge \cos D$, nhưng $|\cos b| \cos a < |\cos b| \le |\cos D|$ vì $a > 0$. Vậy $\cos a \cos b > \cos D$. Đây là một mâu thuẫn.

Suy ra $q$ là điểm duy nhất ở khoảng cách $D$ đến $p$: một điểm $x$ khác như vậy sẽ là tới hạn theo @lem:rtop-berger-max. Khi đó với $v = u'$ sẽ có $u \in \Gamma_x$ với $\langle u, u' \rangle \ge 0$. Tương tự, không điểm $x \ne p, q$ nào tới hạn đối với $p$ hoặc đối với $q$.

*Bước 2. Một trường vectơ.* Cho $\varepsilon > 0$ với $2\varepsilon < \operatorname{inj}(M)$ và $4\varepsilon < D$. Ta cần một trường trơn $X$ trên $M \setminus \{p, q\}$ với
$$ \langle X(x), u \rangle < 0 \qquad \text{với mọi } x \ne p, q \text{ và } u \in \Gamma_x , $$ {#eq:rtop-field}
sao cho nó là $\operatorname{grad} d(p, \cdot)$ khi $0 < d(p, x) \le \varepsilon$ và là $-\operatorname{grad} d(q, \cdot)$ khi $0 < d(q, x) \le \varepsilon$.

Với $x_0 \ne p, q$, cho $Y$ là một trường trơn ở gần $x_0$ với $Y(x_0) = u'$ như trong bước 1. Khi đó $\langle Y, u \rangle < 0$ với mọi $u \in \Gamma_x$, nếu $x$ nằm trong một lân cận nhỏ $N$ của $x_0$. Nếu không thì có $x_j \to x_0$ và $u_j \in \Gamma_{x_j}$ với $\langle Y, u_j \rangle \ge 0$. Một giới hạn của các $u_j$ thuộc $\Gamma_{x_0}$, trái với bước 1. Nếu $d(p, x_0) > \varepsilon$ và $d(q, x_0) > \varepsilon$, hãy chọn $N$ nằm ngoài hai hình cầu đóng. Cùng với các tập $0 < d(p, x) < 2\varepsilon$ và $0 < d(q, x) < 2\varepsilon$ và các trường xuyên tâm của chúng, các $N$ này phủ $M \setminus \{p, q\}$. Trên tập thứ nhất $\Gamma_x = \{-\operatorname{grad} d(p, \cdot)\}$, còn trên tập thứ hai $-\operatorname{grad} d(q, \cdot) = u'$. Vậy @eq:rtop-field cũng đúng với các trường xuyên tâm. Điều kiện @eq:rtop-field lồi theo $X$. Dán chúng bằng một phân hoạch đơn vị (@thm:pou-partition-exists). Trên các hình cầu đóng bán kính $\varepsilon$, chỉ một tập của phủ có đóng góp, nên $X$ là trường xuyên tâm ở đó.

*Bước 3. Dòng đi ra xa $p$.* Cho $M_\varepsilon$ là tập compact gồm mọi $x$ với $d(p, x) \ge \varepsilon$ và $d(q, x) \ge \varepsilon$. Tập mọi $u \in \Gamma_x$ với $x \in M_\varepsilon$ là compact, nên có $\mu > 0$ với $\langle X, u \rangle \le -\mu$ trên tập đó. Cho $\varphi(t)$ là một đường dòng của $X$ trong $M_\varepsilon$, và $h(t) = d(p, \varphi(t))$. Ta khẳng định rằng
$$ h(t) - h(t_1) \ge \mu (t - t_1) \qquad \text{khi } t \ge t_1 . $$ {#eq:rtop-growth}
Cố định $t$, cho $u \in \Gamma_{\varphi(t)}$, và cho $\sigma$ là đường trắc địa ngắn nhất đến $p$ với $\sigma'(0) = u$. Với $s > 0$ nhỏ, hàm $\eta = d(\sigma(s), \cdot)$ trơn ở gần $\varphi(t)$ và có gradient $-u$ tại đó. Vậy với $\tau > 0$ nhỏ
$$ h(t - \tau) \le h(t) - s + \eta(\varphi(t - \tau)) = h(t) + \tau \langle X, u \rangle + O(\tau^2) \le h(t) - \mu\tau + O(\tau^2) . $$
Vậy với mỗi $\mu_1 < \mu$, hàm $h(t) - \mu_1 t$ có giá trị tại $t$ lớn hơn tại mọi $t - \tau$ với $\tau > 0$ nhỏ. Một hàm liên tục trên $[t_1, t_2]$ có tính chất này tại mỗi $t > t_1$ thì không có giá trị nào nhỏ hơn giá trị tại $t_1$. Thật vậy, giả sử cực tiểu trên $[t_1, t_2]$ đạt tại $m$. Nếu $m > t_1$, thì có các giá trị nhỏ hơn ở ngay trước $m$. Điều này chứng minh @eq:rtop-growth cho $\mu_1$, rồi cho $\mu$.

*Bước 4. Phép đồng phôi.* Với một vectơ đơn vị $\omega \in T_pM$, cho $\varphi_\omega$ là đường dòng với $\varphi_\omega(t) = \exp_p(t\omega)$ khi $0 < t \le \varepsilon$. Sau $\varepsilon$, khoảng cách đến $p$ không xuống dưới $\varepsilon$ lần nào nữa, vì trường là xuyên tâm ở đó. Theo @eq:rtop-growth, đường này rời $M_\varepsilon$ trước thời điểm $\varepsilon + \frac{D}{\mu}$. Vậy nó đi vào hình cầu bán kính $\varepsilon$ quanh $q$, và ở đó nó chạy dọc theo một bán kính đến $q$. Nó đến $q$ tại một thời điểm hữu hạn $T(\omega)$. Ngược lại, cho $x \ne p, q$. Cũng theo @eq:rtop-growth, đường dòng qua $x$ rời $M_\varepsilon$ khi đi ngược thời gian. Nó chỉ có thể làm điều này bằng cách đi vào hình cầu quanh $p$, nên nó đến từ $p$. Vậy mỗi $x \ne p, q$ là $\varphi_\omega(t)$ với đúng một $\omega$ và đúng một $t \in (0, T(\omega))$.

Thời điểm mà $\varphi_\omega$ đi vào hình cầu quanh $q$ phụ thuộc liên tục vào $\omega$, vì dòng liên tục và $X$ trực giao với biên của hình cầu. Vậy $T$ liên tục. Cho $S$ là mặt cầu đơn vị của $T_pM$. Ta định nghĩa
$$ \Psi \colon S \times [0, 1] \to M , \qquad \Psi(\omega, s) = \varphi_\omega(s \, T(\omega)) , \quad \Psi(\omega, 0) = p , \ \Psi(\omega, 1) = q . $$ {#eq:rtop-homeo}
Ánh xạ này liên tục: ở gần $s = 0$ ta có $d(p, \Psi(\omega, s)) = s \, T(\omega)$, và ở gần $s = 1$ ta có $d(q, \Psi(\omega, s)) = (1 - s) T(\omega)$. Nó là toàn ánh. Nó chỉ dán các điểm có $s = 0$ với nhau, và các điểm có $s = 1$ với nhau. Ánh xạ $(\omega, s) \mapsto (\sin(\pi s) \, \omega, \cos(\pi s))$ từ $S \times [0, 1]$ đến mặt cầu đơn vị của $T_pM \times \mathbb{R}$ là toàn ánh và dán cùng các điểm đó. Vậy có một song ánh $S^n \to M$ biến ánh xạ này thành ánh xạ kia. Cả hai ánh xạ đều liên tục từ một không gian compact lên một không gian Hausdorff, nên cả hai là ánh xạ thương. Do đó song ánh này liên tục theo cả hai chiều.
:::

::: figure fig:rtop-sphere {fig=g8-rtop-sphere width=1.0}
Mặt ellipsoid có các bán trục $0.7$, $0.75$, $0.9$, trong đó $K \ge 1.0754$. (a) Khoảng cách giữa hai cực $p$ và $q$ là $2.5231$. Các đường nét đậm là các đường dòng của trường $X = -\operatorname{grad} z$, trường này thỏa mãn @eq:rtop-field. (b) Dọc theo ba trong các đường này, với độ dài cung $s$, góc giữa $X$ và đường trắc địa ngắn nhất đến $p$ luôn lớn hơn $\frac{\pi}{2}$.
:::

::: example ex:rtop-half-pi (Giới hạn $\frac{\pi}{2}$)
Với $n \ge 2$, không gian $\mathbb{C}P^n$ với $1 \le K \le 4$ có đường kính $\frac{\pi}{2}$ (@ex:svar-cut-examples), và nó không đồng phôi với $S^{2n}$, vì đồng điều của nó ở bậc $2$ khác $0$. Không gian $\mathbb{R}P^n$ với $K = 1$ cũng có đường kính $\frac{\pi}{2}$. Vậy định lý sai nếu đường kính bằng $\frac{\pi}{2}$ (@exr:rtop-diameter-limit).
:::

## Độ cong bị kẹp

Một đa tạp Riemann có độ cong dương có **độ cong bị kẹp** với hệ số $\delta$ nếu $K(\sigma) \ge \delta \, K(\sigma')$ với mọi mặt phẳng $\sigma$ và $\sigma'$, kể cả tại các điểm khác nhau. Nếu bất đẳng thức là ngặt, thì độ cong *bị kẹp ngặt* với hệ số $\delta$. Sau khi nhân mêtric với một hằng số, điều này có nghĩa là $\delta \le K \le 1$.

::: theorem thm:rtop-sphere (Định lý mặt cầu của Rauch, Berger và Klingenberg)
Cho $M$ là một đa tạp Riemann compact, đơn liên, có số chiều $n \ge 2$ với $\frac14 < K \le 1$. Khi đó $M$ đồng phôi với $S^n$.
:::

::: proof
Tập các mặt phẳng của một đa tạp compact là compact, nên $K$ có một giá trị nhỏ nhất $\delta > \frac14$. Một đa tạp đơn liên thì định hướng được: phủ kép định hướng của nó (@prop:stk-double-cover) không thể liên thông. Nếu $n$ chẵn, thì $\operatorname{inj}(M) \ge \pi$ theo @thm:rtop-klingenberg. Nếu $n$ lẻ, ta dùng phát biểu của Klingenberg trong @sec:rtop-klingenberg, điều mà ta chưa chứng minh. Khoảng cách giữa một điểm và một điểm cắt của nó ít nhất là $\operatorname{inj}(M)$, nên $\operatorname{diam} M \ge \pi$. Nhân mêtric với $\delta$. Bây giờ $K \ge 1$ và $\operatorname{diam} M \ge \pi\sqrt{\delta} > \frac{\pi}{2}$. Khẳng định chính là @thm:rtop-grove-shiohama.
:::

Mêtric của $\mathbb{C}P^n$ với $\frac14 \le K \le 1$ cho thấy rằng không thể lấy cả giá trị $\frac14$. Trên $\mathbb{R}P^n$, ta có $K = 1$, nên cần có “đơn liên”.

::: example ex:rtop-spheroid-pinching (Mặt ellipsoid tròn xoay)
Trên mặt ellipsoid tròn xoay có các bán trục $1, 1, c$, $c \ge 1$, độ cong là $\frac{c^2}{w^4}$ với $1 \le w \le c$ (@ex:rcur-spheroid). Vậy nó đi từ $c^{-2}$ đến $c^2$, và hệ số kẹp là $c^{-4}$. Hệ số này lớn hơn $\frac14$ khi $c < \sqrt2$.
:::

::: check chk:rtop-sphere
1. Những điểm nào của $S^n$ tới hạn đối với $p$? Những điểm nào tới hạn trên $\mathbb{R}P^2$?
2. Chứng minh của @thm:rtop-grove-shiohama dùng giả thiết đường kính lớn hơn $\frac{\pi}{2}$ ở đâu?
3. Một đa tạp $M$ compact, đơn liên, có số chiều $4$ có $1 \le K \le 3.9$. Hỏi $M$ là gì?
:::
