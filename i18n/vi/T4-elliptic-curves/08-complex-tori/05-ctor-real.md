---
title: "Các điểm thực như một nhóm con"
source: content/T4-elliptic-curves/08-complex-tori/05-ctor-real.md
source_hash: "5145ec47"
translator: agent
reviewed_by: ""
---

Trên xuyến, một hoặc hai mảnh thực của Chương 2 đến từ phép liên hợp phức.

## Các dàn bất biến dưới phép liên hợp

::: lemma lem:ctor-real-lattice (Các dàn thực)
Cho $\bar\Lambda = \Lambda$. Khi đó $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$ với $\omega_1 > 0$, và $\Lambda$ có một cơ sở $\omega_1, \omega_2$ hoặc là *chữ nhật*, với $\omega_2 \in i\mathbb{R}$, hoặc là *hình thoi*, với $\omega_2 = \omega_1/2 + iv$ và $v > 0$.
:::

::: proof
Với $\lambda \in \Lambda$, cả $\lambda + \bar\lambda = 2\operatorname{Re}\lambda$ và $\lambda - \bar\lambda = 2i\operatorname{Im}\lambda$ đều nằm trong $\Lambda$. Vậy $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$ và $\Lambda \cap i\mathbb{R} = \mathbb{Z}iu$ với $\omega_1, u > 0$, và $\Lambda_0 = \mathbb{Z}\omega_1 + \mathbb{Z}iu$ thỏa mãn $\Lambda_0 \subseteq \Lambda \subseteq \tfrac12\Lambda_0$. Trong các lớp $\omega_1/2$, $iu/2$ và $(\omega_1 + iu)/2$ của $\tfrac12\Lambda_0/\Lambda_0$, hai lớp đầu không nằm trong $\Lambda$. Vậy $\Lambda = \Lambda_0$, hoặc $\Lambda$ có cơ sở $\omega_1$, $(\omega_1 + iu)/2$.
:::

Cho $E$ là một đường cong trên $\mathbb{R}$. Lấy liên hợp các tổng cho $g_2$ và $g_3$ cho thấy $\bar\Lambda$ có cùng các bất biến thực như $\Lambda$, nên $\bar\Lambda = \Lambda$ theo tính duy nhất trong @thm:ctor-j-agree. Lấy liên hợp @eq:ell-wp cho $\wp(\bar z) = \overline{\wp(z)}$, nên $\psi(\bar z) = \overline{\psi(z)}$.

## Một hoặc hai đường tròn

::: theorem thm:ctor-real-components (Các điểm thực)
Cho $E$ là một đường cong eliptic trên $\mathbb{R}$ với dàn $\Lambda$, và $\Lambda \cap \mathbb{R} = \mathbb{Z}\omega_1$.

1. Nếu $\Delta > 0$ thì $\Lambda$ là dàn chữ nhật, $E(\mathbb{R}) = \psi(\mathbb{R}) \cup \psi(\omega_2/2 + \mathbb{R})$ là hai đường tròn, và $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
2. Nếu $\Delta < 0$ thì $\Lambda$ là dàn hình thoi, và $E(\mathbb{R}) = \psi(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z}$.

Trong cả hai trường hợp, $t \mapsto \psi(t\omega_1)$ là một đẳng cấu từ $\mathbb{R}/\mathbb{Z}$ lên mảnh $E^0(\mathbb{R})$ đi qua $O$.
:::

::: proof
Điểm $\psi(z)$ là thực đúng khi $z - \bar z = 2i\operatorname{Im}z \in \Lambda \cap i\mathbb{R}$. Với một dàn chữ nhật, $\Lambda \cap i\mathbb{R} = \mathbb{Z}\omega_2$, nên $z \in \mathbb{R} + \mathbb{Z}\omega_2/2$, và điều này cho hai lớp kề của $\mathbb{R}/\mathbb{Z}\omega_1$. Với một dàn hình thoi, $m\omega_1 + n\omega_2$ là thuần ảo chỉ khi $n = 2k$, $m = -k$, nên $\Lambda \cap i\mathbb{R} = \mathbb{Z}\,2iv$. Khi đó $z \in \mathbb{R} + \mathbb{Z}iv = \mathbb{R} + \Lambda$, vì $iv = \omega_2 - \omega_1/2$. Trong cả hai trường hợp, $t \mapsto \psi(t\omega_1)$ là một đồng cấu liên tục với hạt nhân $\mathbb{Z}$.

Theo @eq:ell-roots, $\Delta = g_2^3 - 27g_3^2 = 16\big((e_1 - e_2)(e_1 - e_3)(e_2 - e_3)\big)^2$. Với một dàn chữ nhật, mỗi nửa chu kỳ $h$ có $\bar h \equiv h$, nên các $e_i$ là thực và $\Delta > 0$. Với một dàn hình thoi, $\bar\omega_2 = \omega_1 - \omega_2$, nên $e_1$ là thực và $e_3 = \bar e_2$. Khi đó $(e_1 - e_2)(e_1 - e_3) = |e_1 - e_2|^2 > 0$ và $(e_2 - e_3)^2 < 0$, nên $\Delta < 0$.
:::

Điều này khớp với @prop:glaw-real-components, và ô van là lớp kề $\psi(\omega_2/2) + E^0(\mathbb{R})$ (@fig:ctor-real).

::: figure fig:ctor-real {fig=t4-ctor-real width=0.95}
Trên: dàn chữ nhật của $y^2 + y = x^3 - x$, với $\Delta = 37$. Các đường $\operatorname{Im}z = 0$ và $\operatorname{Im}z = \operatorname{Im}\omega_2/2$ cho nhánh và ô van ở bên phải. Dưới: dàn hình thoi của $y^2 = x^3 - 2$, với $\Delta = -1728$. Chỉ có trục thực cho các điểm thực, tức là một mảnh duy nhất ở bên phải.
:::

## Các chu kỳ của một đường cong thực

Ta chứng minh các công thức của @alg:ctor-periods. Với một dàn chữ nhật, $\wp$ nhận giá trị thực trên $\mathbb{R}$, trên $i\mathbb{R}$ và trên các đường thẳng qua các nửa chu kỳ song song với chúng. Cho $Q$ là hình chữ nhật đóng với các đỉnh $0$, $\omega_1/2$, $(\omega_1 + \omega_2)/2$ và $\omega_2/2$. Không có hai điểm phân biệt nào của $Q$ đồng dư sai khác dấu modulo $\Lambda$, và $\wp(z) = \wp(w)$ chỉ khi $z \equiv \pm w$. Đi dọc biên của $Q$ từ $0$ qua $\omega_1/2$, $(\omega_1 + \omega_2)/2$ và $\omega_2/2$ trở về $0$. Trên đường mở này, $\wp$ là thực, liên tục và đơn ánh, do đó đơn điệu ngặt. Nó bắt đầu tại $+\infty$, vì $\wp(t) \approx t^{-2}$, nên nó giảm, xuống tới $-\infty$, vì $\wp(it) \approx -t^{-2}$. Do đó $\wp(\omega_1/2) > \wp((\omega_1 + \omega_2)/2) > \wp(\omega_2/2)$. Theo tính chẵn và tính tuần hoàn, $\wp$ ánh xạ trục thực lên $[e_1, \infty)$ và $\omega_2/2 + \mathbb{R}$ lên $[e_3, e_2]$. Vậy các $e_i$ ở đây là các nghiệm $e_1 > e_2 > e_3$ của @sec:ctor-periods. Vì $\omega = dz$, mỗi đường tròn của $E(\mathbb{R})$ có $\int|\omega| = \omega_1$, nên $\Omega_E = 2\omega_1$ khi $\Delta > 0$ và $\Omega_E = \omega_1$ khi $\Delta < 0$.

Với $\omega_2 = iu$, cùng cách đi ấy cho thấy $\wp(\omega_1/2 + is)$ giảm từ $e_1$ xuống $e_2$ khi $s$ chạy trên $[0, u/2]$, một đối một. Vậy $u/2 = \int_{e_2}^{e_1} dX/\sqrt{-f(X)}$. Phép thế $X = e_2 + (e_1 - e_2)\sin^2\theta$ và @eq:ell-agm-period cho $u = \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$. Với một dàn hình thoi, $\wp$ tăng từ $-\infty$ lên $\wp(iv) = e_1$ trên $i(0, v]$. Vậy $v = \int_{-\infty}^{e_1} dX/\sqrt{-f(X)}$, và $X = e_1 - s$ biến tích phân này thành $\tfrac12I(-3e_1)$ trong chứng minh của @prop:ctor-agm-period.

## Lôgarit eliptic

Để tính $\psi(z)$, ta cần $\wp(z)$ và $\wp'(z)$. Viết chuỗi Laurent của @prop:ell-wp-laurent dưới dạng $\wp(z) = z^{-2} + \sum_{k \geq 2} c_kz^{2k-2}$, với $c_2 = g_2/20$ và $c_3 = g_3/28$. So sánh các hệ số trong $\wp'' = 6\wp^2 - g_2/2$, đạo hàm của @eq:ell-differential-equation, cho ta, với $k \geq 4$,
$$ (2k + 1)(k - 3)\,c_k = 3\sum_{m = 2}^{k - 2} c_mc_{k - m} . $$ {#eq:ctor-laurent}
Ở xa $0$, ta dùng @eq:ell-duplication. Với $X = \wp(z)$, $Y = \wp'(z)$ và hệ số góc tiếp tuyến $m = (12X^2 - g_2)/(2Y)$, điểm $\Phi(2z)$ là
$$ X' = \frac{m^2}{4} - 2X , \qquad Y' = -Y - m(X' - X) . $$ {#eq:ctor-double}

Chiều ngược lại là ánh xạ Abel-Jacobi trên $E(\mathbb{R})$. Vì $\wp$ đơn điệu trên $(0, \omega_1/2]$ và trên $\omega_2/2 + [0, \omega_1/2]$, phương pháp chia đôi tìm được $t$ từ $X$, và dấu của $Y$ chọn giữa $t$ và $\omega_1 - t$.

::: algorithm alg:ctor-wp-map (Ánh xạ lên đường cong và chiều ngược lại)
Đầu vào: một dàn và $z \in \mathbb{C}$; hoặc một đường cong thực và một điểm của $E(\mathbb{R})$.
1. Lên đường cong: rút gọn $z$ modulo $\Lambda$ và co giãn chu kỳ ngắn nhất về 1
2. | chia đôi $z$ $k$ lần cho đến khi $|z| \leq 1/3$, và cộng 40 số hạng của chuỗi theo @eq:ctor-laurent
3. | nhân đôi $k$ lần theo @eq:ctor-double và hoàn tác phép co giãn
4. Chiều ngược lại: tìm $(X, Y)$ theo @eq:ctor-to-lattice; nếu $X \geq e_1$, chia đôi để tìm $t \in (0, \omega_1/2]$ với $\wp(t) = X$
5. | trả về $t$ nếu $Y \leq 0$, ngược lại trả về $\omega_1 - t$
6. Ngược lại, chia đôi để tìm $t \in [0, \omega_1/2]$ với $\wp(\omega_2/2 + t) = X$
7. | trả về $\omega_2/2 + t$ nếu $Y \geq 0$, ngược lại trả về $\omega_2/2 + \omega_1 - t$
:::

Sau phép co giãn, tại $|z| \leq 1/3$ các số hạng giảm theo hệ số khoảng 9. Các hàm `Wp` và `Log` trong `examples/T4/torus/wp.go` thực hiện hai nửa này. Với $P = (0, 0)$ trên $y^2 + y = x^3 - x$, @eq:ctor-37a cho $(X, Y) = (0, 1)$ với $e_3 \leq 0 \leq e_2$, nên $P$ nằm trên ô van. `Log` cho
$$ z(P) = \frac{\omega_2}{2} + 0.9295927152853957\ldots , \qquad z(2P) = 1.8591854305707913\ldots , $$
với $2P = (1, 0)$ nằm trên nhánh, và phép thử `TestLog` kiểm tra rằng $2z(P) \equiv z(2P)$. Cremona ghi $P$ là một phần tử sinh của $E(\mathbb{Q}) \cong \mathbb{Z}$ [@cremona1997]. Các bội $nP$ nằm trên ô van khi $n$ lẻ và trên nhánh khi $n$ chẵn.

::: check chk:ctor-real
1. Đường cong nào trong số $y^2 = x^3 - x$, $y^2 = x^3 - 2$ và $y^2 + y = x^3 - x$ có dàn chữ nhật?
2. Với một dàn chữ nhật, hãy nêu $z$ của ba điểm thực cấp 2, và mảnh của $E(\mathbb{R})$ mà mỗi điểm nằm trên.
3. Vì sao một đường cong trên $\mathbb{R}$ với $\Delta < 0$ có đúng một điểm thực cấp 2?
:::
