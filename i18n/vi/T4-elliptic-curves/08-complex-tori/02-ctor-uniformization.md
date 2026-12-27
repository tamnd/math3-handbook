---
title: "Mọi đường cong trên số phức đều là một mặt xuyến"
source: content/T4-elliptic-curves/08-complex-tori/02-ctor-uniformization.md
source_hash: "4d599125"
translator: agent
reviewed_by: ""
---

Mọi cặp $g_2, g_3$ với $g_2^3 - 27g_3^2 \neq 0$ đều đến từ một dàn (@thm:ell-uniformization). N5 phát biểu định lý này, và G6, Mục 10.6 chứng minh nó. Mục này áp dụng kết quả đó cho một phương trình Weierstrass bất kỳ.

## Dạng dàn của một phương trình Weierstrass

Cho $E$ là một đường cong eliptic trên $\mathbb{C}$ với các hệ số Weierstrass $[a_1, a_2, a_3, a_4, a_6]$ (@def:glaw-elliptic-curve). Bổ sung bình phương với $\eta = 2y + a_1x + a_3$ cho ta $\eta^2 = 4x^3 + b_2x^2 + 2b_4x + b_6$ (@eq:glaw-square). Đặt $x = X - b_2/12$. Theo lũy thừa của $X$, hệ số của $X^2$ là $-b_2 + b_2 = 0$, hệ số của $X$ là $b_2^2/12 - b_2^2/6 + 2b_4 = -c_4/12$, còn hằng số là
$$ -\frac{4b_2^3}{1728} + \frac{b_2^3}{144} - \frac{b_2b_4}{6} + b_6 = \frac{b_2^3 - 36b_2b_4 + 216b_6}{216} = -\frac{c_6}{216} . $$
Vậy phép thế
$$ X = x + \frac{b_2}{12} , \qquad Y = 2y + a_1x + a_3 $$ {#eq:ctor-to-lattice}
biến $E$ thành dạng dàn
$$ Y^2 = 4X^3 - g_2X - g_3 , \qquad g_2 = \frac{c_4}{12} , \quad g_3 = \frac{c_6}{216} . $$ {#eq:ctor-g2-g3}
Vì $27 \cdot 1728 = 46656 = 216^2$, @eq:glaw-identities cho $g_2^3 - 27g_3^2 = (c_4^3 - c_6^2)/1728 = \Delta \neq 0$. Với $y^2 + y = x^3 - x$, có các hệ số $[0, 0, 1, -1, 0]$, ta được $b_2 = 0$, $b_4 = -2$, $b_6 = 1$, $c_4 = 48$ và $c_6 = -216$. Vậy $X = x$, $Y = 2y + 1$, và
$$ Y^2 = 4X^3 - 4X + 1 , \qquad g_2 = 4 , \quad g_3 = -1 , \quad \Delta = 64 - 27 = 37 . $$ {#eq:ctor-37a}

## Các dàn vị tự và hai bất biến j

::: definition def:ctor-homothetic (Các dàn vị tự)
Hai dàn $\Lambda$ và $\Lambda'$ là **các dàn vị tự** nếu $\Lambda' = c\Lambda$ với một $c \in \mathbb{C}^\times$ nào đó.
:::

N5 gọi những dàn như vậy là *đồng dạng*, và $\Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$ với $\Lambda_{\tau'}$ đồng dạng khi và chỉ khi $\tau' = g\tau$ với $g \in \mathrm{SL}_2(\mathbb{Z})$ (@prop:ell-similar-lattices). Phép nhân với $c$ quay dàn một góc $\arg c$ và co giãn nó theo hệ số $|c|$ (@fig:ctor-homothety). Theo @eq:ell-scaling, $g_2(c\Lambda) = c^{-4}g_2(\Lambda)$ và $g_3(c\Lambda) = c^{-6}g_3(\Lambda)$, nên $j(c\Lambda) = j(\Lambda)$.

::: figure fig:ctor-homothety {fig=t4-ctor-homothety width=0.9}
Dàn vuông $\Lambda = \varpi(\mathbb{Z} + \mathbb{Z}i)$, với $\varpi = \pi/M(\sqrt2, 1) \approx 2.622058$, của $y^2 = x^3 - x$ (chấm rỗng) và $u\Lambda$ với $u = (1 + i)/2$ (chấm đặc), dàn của $y^2 = x^3 + 4x$. Ánh xạ $z \mapsto uz$ quay hình vuông tô bóng của $\Lambda$ một góc $45$ độ và thu nhỏ nó theo hệ số $|u| = 1/\sqrt2$.
:::

::: theorem thm:ctor-j-agree (Hai bất biến j trùng nhau)
Cho $E$ là một đường cong eliptic trên $\mathbb{C}$ với một phương trình Weierstrass. Có đúng một dàn $\Lambda$ thỏa $g_2(\Lambda) = c_4/12$ và $g_3(\Lambda) = c_6/216$. Ánh xạ
$$ \psi(z) = \Big( x, \ \frac{\wp'(z) - a_1x - a_3}{2} \Big) , \quad x = \wp(z) - \frac{b_2}{12} , \qquad \psi(0) = O , $$
là một song ánh và một đẳng cấu nhóm từ $\mathbb{C}/\Lambda$ lên $E(\mathbb{C})$. Hơn nữa $j(\Lambda) = j(E)$.
:::

::: proof
@thm:ell-uniformization cho một dàn có các bất biến này, vì $\Delta \neq 0$. Theo @prop:ell-torus-curve và @eq:ell-group-law, $\Phi(z) = (\wp(z), \wp'(z))$ là một song ánh và một đẳng cấu từ $\mathbb{C}/\Lambda$ lên @eq:ctor-g2-g3, và $\psi$ là $\Phi$ tiếp theo là nghịch đảo của @eq:ctor-to-lattice. Phép thế đó là xạ ảnh, giữ cố định $O = [0 : 1 : 0]$ và biến đường thẳng thành đường thẳng, nên nó tôn trọng luật nhóm của @def:glaw-group. Theo @eq:ell-j, $j(\Lambda) = 1728g_2^3/\Delta = c_4^3/\Delta$, và đây là $j(E)$ theo @eq:glaw-j.

Tính duy nhất. Giả sử $\Lambda'$ có cùng $g_2$, $g_3$. Viết $\Lambda = \omega_1\Lambda_\tau$ và $\Lambda' = \omega_1'\Lambda_{\tau'}$, ta được $j(\tau) = j(\tau')$. Vậy $\tau' = g\tau$ với $g \in \mathrm{SL}_2(\mathbb{Z})$ theo @thm:ell-uniformization, và $\Lambda' = c\Lambda$ theo @prop:ell-similar-lattices. Khi đó $g_2 = c^{-4}g_2$ và $g_3 = c^{-6}g_3$. Nếu $g_2g_3 \neq 0$ thì $c^2 = 1$, và $-\Lambda = \Lambda$ cho $\Lambda' = \Lambda$. Nếu $g_3 = 0$ thì $c^4 = 1$. Ở đây $i\Lambda_i = \Lambda_i$ cho $g_3(\Lambda_i) = -g_3(\Lambda_i) = 0$, nên $j(\Lambda_i) = 1728 = j(\Lambda)$. Như trên, $\Lambda$ vị tự với $\Lambda_i$, nên $i\Lambda = \Lambda$ và $c\Lambda = \Lambda$. Nếu $g_2 = 0$ thì $c^6 = 1$. Với $\rho = e^{2\pi i/3}$ ta có $\rho\Lambda_\rho = \Lambda_\rho$, nên $g_2(\Lambda_\rho) = 0$, và $\Lambda$ vị tự với $\Lambda_\rho$. Các căn bậc sáu của đơn vị là các lũy thừa của $-\rho$, nên một lần nữa $c\Lambda = \Lambda$.
:::

Ta gọi $\Lambda$ là dàn của $E$, và tự do chuyển qua lại giữa $P \in E(\mathbb{C})$ và $z$ với $\psi(z) = P$. Với $y^2 + y = x^3 - x$, $\psi(z) = (\wp(z), (\wp'(z) - 1)/2)$.

## Các đường cong đẳng cấu

::: proposition prop:ctor-homothetic-iso (Các đường cong đẳng cấu đến từ các dàn vị tự)
Cho $E$ và $E'$ là các đường cong eliptic trên $\mathbb{C}$ với các dàn $\Lambda$ và $\Lambda'$. Các khẳng định sau là tương đương:

1. $E$ và $E'$ đẳng cấu qua một phép đổi biến chấp nhận được;
2. $j(E) = j(E')$;
3. $\Lambda$ và $\Lambda'$ vị tự.

Nếu phép đổi biến $[u, r, s, t]$ đưa $E$ về $E'$ thì $\Lambda' = u\Lambda$.
:::

::: proof
Các khẳng định 1 và 2 tương đương theo @thm:glaw-j-classifies, vì $\mathbb{C}$ đóng đại số và có đặc số 0. Theo @thm:ctor-j-agree, $j(E) = j(\Lambda)$ và $j(E') = j(\Lambda')$. Các dàn vị tự có cùng $j$, và bước chứng minh tính duy nhất ở trên cho chiều ngược lại. Với khẳng định cuối, @prop:glaw-delta-scale cho $c_4' = u^{-4}c_4$ và $c_6' = u^{-6}c_6$, và đây là các bất biến của $u\Lambda$ theo @eq:ell-scaling. Tính duy nhất cho $\Lambda' = u\Lambda$.
:::

Chẳng hạn, $y^2 = x^3 - x$ và $y^2 = x^3 + 4x$ đều có $j = 1728$. Phép đổi biến $x = u^2x'$, $y = u^3y'$ đưa $y^2 = x^3 + ax$ về $y'^2 = x'^3 + (a/u^4)x'$. Để đi từ $a = -1$ đến $4$ ta cần $u^4 = -1/4$, và $u = (1 + i)/2$ thỏa điều đó. Vậy hai đường cong đẳng cấu trên $\mathbb{Q}(i)$, với các dàn sai khác nhau một thừa số $u$ (@fig:ctor-homothety). Chúng không đẳng cấu trên $\mathbb{R}$, vì không có $u$ thực nào có $u^4 < 0$.

## Tính các bất biến

@sec:ctor-periods tìm dàn của một đường cong. Đường quay về là một tổng. Các tổng Eisenstein hội tụ chậm, nhưng khai triển của chúng theo $q = e^{2\pi i\tau}$ hội tụ nhanh [@serre1973, Chapter VII]. Với dàn $\omega_1\Lambda_\tau$, các khai triển đó là
$$ g_2 = \frac{(2\pi/\omega_1)^4}{12}\Big(1 + 240\sum_{n \geq 1}\sigma_3(n)q^n\Big) , \qquad g_3 = \frac{(2\pi/\omega_1)^6}{216}\Big(1 - 504\sum_{n \geq 1}\sigma_5(n)q^n\Big) , $$ {#eq:ctor-q-series}
trong đó $\sigma_k(n)$ là tổng các lũy thừa bậc $k$ của các ước của $n$.

::: algorithm alg:ctor-invariants (Các bất biến của một đường cong và của một dàn)
Đầu vào: một phương trình Weierstrass $[a_1, a_2, a_3, a_4, a_6]$, hoặc một cơ sở $\omega_1, \omega_2$ của một dàn.
1. Từ phương trình: $b_2, b_4, b_6 \gets a_1^2 + 4a_2, \ 2a_4 + a_1a_3, \ a_3^2 + 4a_6$
2. | $c_4 \gets b_2^2 - 24b_4$; $c_6 \gets -b_2^3 + 36b_2b_4 - 216b_6$; trả về $c_4/12$, $c_6/216$
3. Từ dàn: rút gọn cơ sở cho đến khi $|\tau| \geq 1$ và $|\operatorname{Re}\tau| \leq \tfrac12$, nên $|q| \leq e^{-\pi\sqrt3} < 0.005$
4. | cộng chuỗi của @eq:ctor-q-series cho đến khi $n^6|q|^n < 10^{-18}$
:::

Khoảng một chục số hạng là đạt độ chính xác của một số double. Trong gói `torus`, `Invariants` và `LatticeInvariants` thực hiện hai nửa này. Các phép kiểm thử so sánh chuỗi với các tổng trực tiếp của N5, kiểm tra $g_3 = 0$ với $\mathbb{Z} + \mathbb{Z}i$, và khôi phục $g_2$, $g_3$ với sai số dưới $10^{-11}$ từ các cơ sở của @sec:ctor-periods cho năm đường cong.

::: check chk:ctor-uniformization
1. Hãy tìm $g_2$, $g_3$, $\Delta$ và $j$ của $y^2 = x^3 - 2$ từ $c_4$ và $c_6$ của nó.
2. Các dàn của $y^2 = x^3 + 1$ và $y^2 = x^3 - 2$ có vị tự không? Hai đường cong đẳng cấu trên trường nào?
3. Nếu $\Lambda' = 2i\Lambda$, hãy biểu diễn $g_2(\Lambda')$ và $g_3(\Lambda')$ qua $g_2(\Lambda)$ và $g_3(\Lambda)$.
:::
