---
title: "Đường thẳng và đường tròn"
source: content/G24-olympiad-geometry/10-circle-inversion/02-ivc-circles.md
source_hash: "ab63808f"
translator: agent
reviewed_by: ""
---

Hãy vẽ ảnh của nhiều điểm trên một đường thẳng: các ảnh có vẻ nằm trên một đường tròn đi qua $O$. Ảnh của các điểm trên một đường tròn có vẻ cũng nằm trên một đường tròn, nhưng ở đây không có chuyện “tâm biến thành tâm”. Mục này chứng minh cả hai điều quan sát được.

## Bốn trường hợp

Nhắc lại rằng phương tích của $O$ đối với một đường tròn $\omega$ có tâm $P$ và bán kính $\rho$ là $\operatorname{pow}(O, \omega) = \lvert OP \rvert^2 - \rho^2$. Phương tích này dương khi $O$ nằm bên ngoài $\omega$, bằng $0$ khi $O$ nằm trên $\omega$, và âm khi $O$ nằm bên trong. @fig:ivc-line-circle minh họa các trường hợp (b) và (d) của định lý sau.

::: theorem thm:ivc-line-circle (Ảnh của đường thẳng và đường tròn) {lean="none: G24 không viết Lean; Mathlib có trường hợp đường tròn đi qua tâm nghịch đảo dưới tên EuclideanGeometry.image_inversion_sphere_dist_center trong Mathlib/Geometry/Euclidean/Inversion/ImageHyperplane.lean"}
Xét phép nghịch đảo có tâm $O$ và bán kính $k$, và viết $X'$ cho ảnh của $X$.

(a) Nếu đường thẳng $\ell$ đi qua $O$ thì khi bỏ đi điểm $O$, đường thẳng $\ell$ có ảnh là chính nó.

(b) Cho đường thẳng $\ell$ không đi qua $O$, và gọi $A$ là chân đường vuông góc kẻ từ $O$ đến $\ell$. Ảnh của $\ell$ là đường tròn đường kính $OA'$ bỏ đi điểm $O$. Đường kính này có độ dài $k^2 / \lvert OA \rvert$, và tiếp tuyến của đường tròn tại $O$ song song với $\ell$.

(c) Cho đường tròn $\omega$ đi qua $O$, và gọi $OB$ là một đường kính của $\omega$. Khi bỏ đi điểm $O$, đường tròn $\omega$ có ảnh là đường thẳng đi qua $B'$ và vuông góc với $OB$. Đường thẳng này không đi qua $O$, và song song với tiếp tuyến của $\omega$ tại $O$.

(d) Cho đường tròn $\omega$ có tâm $P$ và bán kính $\rho$, không đi qua $O$, và đặt $p = \operatorname{pow}(O, \omega)$. Gọi $h$ là phép vị tự có tâm $O$ và tỉ số $\lambda = k^2/p$. Khi đó ảnh của $\omega$ là đường tròn $h(\omega)$, có tâm $Q = O + \lambda(P - O)$ và bán kính $k^2 \rho / \lvert p \rvert$. Nếu $P \ne O$ thì $Q \ne P'$. Nếu $P = O$ thì ảnh là đường tròn có tâm $O$ và bán kính $k^2/\rho$.

(e) Trong (d), viết $\omega'$ cho ảnh của $\omega$. Với mọi điểm $X \ne O$,
$$ \operatorname{pow}(X', \omega') = \frac{k^4 \operatorname{pow}(X, \omega)}{p \, \lvert OX \rvert^2} . $$ {#eq:ivc-power}
Vậy nếu $O$ nằm bên ngoài $\omega$ thì một điểm nằm bên trong $\omega$ khi và chỉ khi ảnh của nó nằm bên trong $\omega'$. Nếu $O$ nằm bên trong $\omega$ thì một điểm $X \ne O$ nằm bên trong $\omega$ khi và chỉ khi ảnh của nó nằm bên ngoài $\omega'$.
:::

::: figure fig:ivc-line-circle {fig=g24-ivc-line-circle width=0.95}
(a) Ảnh của một đường thẳng $\ell$ không đi qua $O$ là đường tròn đường kính $OA'$, bỏ đi điểm $O$. Góc vuông tại $A$ trở thành góc vuông tại $X'$. (b) Ảnh của đường tròn $\omega$ là một đường tròn có tâm $Q$, và $Q$ không phải là ảnh $P'$ của tâm $P$.
:::

::: proof
(a) Một điểm $X \ne O$ của $\ell$ và ảnh của nó nằm trên cùng một tia gốc $O$, nên $X'$ nằm trên $\ell$. Mỗi điểm $Y \ne O$ của $\ell$ là ảnh của $Y'$, và $Y'$ cũng nằm trên $\ell$.

(b) Gọi $\sigma$ là đường tròn đường kính $OA'$ (@fig:ivc-line-circle (a)). Điểm $A'$ là ảnh của $A$, và $A'$ nằm trên $\sigma$. Cho $X \ne A$ là một điểm của $\ell$. Khi đó $O$, $A$, $X$ không thẳng hàng, và $\angle OAX = 90^\circ$. Theo @lem:ivc-similar (b), $\angle OX'A' = \angle OAX = 90^\circ$, nên $X'$ nằm trên $\sigma$ theo @cor:cir-semicircle (b). Ngược lại, cho $Y \ne O$ là một điểm của $\sigma$ khác $A'$, và đặt $X = Y'$, khi đó $X' = Y$. Đường tròn $\sigma$ chỉ cắt đường thẳng $OA$ tại $O$ và $A'$, nên $Y$ không nằm trên đường thẳng này, và $X$ cũng vậy. Theo @cor:cir-semicircle (a) và @lem:ivc-similar (b), $\angle OAX = \angle OYA' = 90^\circ$. Vậy $X$ nằm trên $\ell$, vì $\ell$ là đường thẳng đi qua $A$ và vuông góc với $OA$. Đường kính có độ dài $\lvert OA' \rvert = k^2/\lvert OA \rvert$. Tiếp tuyến tại $O$ vuông góc với $OA'$ (@thm:cir-tangent-radius), và $\ell$ cũng vậy, nên hai đường thẳng này song song.

(c) Điểm $B$ khác $O$, và $B'$ nằm trên tia $OB$. Gọi $\ell$ là đường thẳng đi qua $B'$ và vuông góc với $OB$. Khi đó $B'$ là chân đường vuông góc kẻ từ $O$ đến $\ell$, và $\ell$ không đi qua $O$, vì $B' \ne O$. Ngoài ra $(B')' = B$. Theo (b), ảnh của $\ell$ là đường tròn đường kính $OB$ bỏ đi điểm $O$, tức là $\omega$ bỏ đi điểm $O$. Vì “hai lần như không” nên ảnh của $\omega$ bỏ đi điểm $O$ là $\ell$. Tiếp tuyến của $\omega$ tại $O$ vuông góc với $OB$, nên nó song song với $\ell$.

(d) Cho $X$ là một điểm của $\omega$. Khi đó $X \ne O$. Đường thẳng $OX$ cắt $\omega$ tại $X$ và tại một điểm thứ hai $Y$, với $Y = X$ khi đường thẳng này tiếp xúc với $\omega$. Lấy một cái thước trên đường thẳng này với vectơ đơn vị $w$, như trong chứng minh của @prop:hmt-image (b), sao cho $Z - O = \overline{OZ}\,w$ với mọi điểm $Z$ của đường thẳng. Theo @prop:rax-power, $\overline{OX} \cdot \overline{OY} = p$. Do đó $Y - O = (p / \lvert OX \rvert^2)(X - O)$, và
$$ X' - O = \frac{k^2}{\lvert OX \rvert^2} (X - O) = \frac{k^2}{p} (Y - O) . $$
Vậy $X' = h(Y)$. Khi $X$ chạy khắp $\omega$, điểm $Y$ cũng chạy khắp $\omega$, vì điểm thứ hai ứng với $Y$ lại là $X$. Vậy ảnh của $\omega$ là $h(\omega)$. Theo @prop:hmt-image (c), đây là đường tròn có tâm $h(P) = Q$ và bán kính $\lvert \lambda \rvert \rho$. Nếu $P \ne O$ thì $P' = O + (k^2/\lvert OP \rvert^2)(P - O)$. Điểm này chỉ trùng với $Q$ nếu $p = \lvert OP \rvert^2$, tức là $\rho = 0$, điều này sai. Nếu $P = O$ thì $p = -\rho^2$, và $h(\omega)$ có tâm $O$ và bán kính $k^2/\rho$.

(e) Cho $X \ne O$ là một điểm bất kỳ. Đặt $\mu = p/\lvert OX \rvert^2$ và $Y = O + \mu(X - O)$. Phép tính trong (d) lại cho $X' = h(Y)$. Đặt $f(t) = \operatorname{pow}(O + t(X - O), \omega)$. Khai triển bình phương, ta được $f(t) = \lvert OX \rvert^2 t^2 + 2ct + p$ với một số $c$ nào đó. Vì $\mu \lvert OX \rvert^2 = p$ nên $\mu f(1) = p + 2\mu c + \mu^2 \lvert OX \rvert^2 = f(\mu)$. Vậy $\operatorname{pow}(Y, \omega) = \mu \operatorname{pow}(X, \omega)$. Phép vị tự $h$ nhân mọi khoảng cách với $\lvert \lambda \rvert$, nên $\operatorname{pow}(h(Y), h(\omega)) = \lambda^2 \operatorname{pow}(Y, \omega)$. Kết hợp lại, ta được
$$ \operatorname{pow}(X', \omega') = \frac{k^4}{p^2} \cdot \frac{p}{\lvert OX \rvert^2} \operatorname{pow}(X, \omega) , $$
tức là @eq:ivc-power. Thừa số đứng trước $\operatorname{pow}(X, \omega)$ cùng dấu với $p$, và từ đó ta có hai câu cuối của (e).
:::

Vậy ảnh của một đường thẳng hoặc một đường tròn luôn là một đường thẳng hoặc một đường tròn. Trong (a) và (b), đường mà ta vẽ làm ảnh có đi qua $O$, nhưng $O$ không phải là ảnh của điểm nào. Trong (c), ảnh là cả một đường thẳng, và mỗi điểm của đường thẳng này đều là ảnh của một điểm. Trong (d) với $P \ne O$, đường thẳng $OP$ là trục đối xứng của $\omega$ và của ảnh. Vậy hai điểm của $\omega$ trên đường thẳng $OP$ biến thành hai đầu của một đường kính của ảnh. Đây là cách nhanh nhất để tìm $Q$. Nếu $O$ nằm bên trong $\omega$ thì $\lambda < 0$, và $O$ cũng nằm bên trong ảnh.

## Một ví dụ bằng số

::: example ex:ivc-numbers (Tìm ảnh bằng tọa độ)
Lấy $O$ làm gốc tọa độ và $k = 4$. Tìm ảnh của đường tròn $\omega$ có tâm $P = (5, 0)$ và bán kính $1$.
:::

*Ý tưởng.* Đường tròn $\omega$ đối xứng qua trục $x$, và ảnh của nó cũng vậy. Vậy ảnh của hai điểm của $\omega$ trên trục $x$ là hai đầu của một đường kính.

::: proof
Đường tròn $\omega$ cắt trục $x$ tại $(4, 0)$ và $(6, 0)$. Ảnh của hai điểm này là $(4, 0)$, một điểm nằm trên $\Gamma$, và $(\tfrac{8}{3}, 0)$. Vậy ảnh của $\omega$ có tâm $Q = (\tfrac{10}{3}, 0)$ và bán kính $\tfrac{2}{3}$. Kết quả này khớp với @thm:ivc-line-circle (d): $p = 25 - 1 = 24$ và $\lambda = \tfrac{16}{24} = \tfrac{2}{3}$, nên $Q = \tfrac{2}{3}(5, 0)$ và bán kính là $\tfrac{16}{24}$. Ảnh của tâm $P$ là $P' = (\tfrac{16}{5}, 0)$, và $\tfrac{16}{5} \ne \tfrac{10}{3}$.
:::

Ảnh của $\omega$ nằm bên trong $\Gamma$ và tiếp xúc với $\Gamma$ tại $(4, 0)$, vì $\omega$ tiếp xúc ngoài với $\Gamma$ tại điểm đó. Sự tiếp xúc được nghiên cứu trong @sec:ivc-angles.

::: check chk:ivc-circles
1. Tìm ảnh của đường thẳng $x = 2$ qua phép nghịch đảo có tâm $(0, 0)$ và $k = 2$. Đường tròn ảnh thiếu điểm nào?
2. Trong @ex:ivc-numbers, kiểm tra @eq:ivc-power tại $X = P = (5, 0)$.
3. Một đường tròn có tâm $O$ và bán kính $3$, và $k = 6$. Ảnh của đường tròn này là gì?
4. Ảnh của một đường tròn không đi qua $O$ có thể là một đường thẳng không?
:::
