---
title: "Sự tiếp xúc và góc vuông"
source: content/G24-olympiad-geometry/10-circle-inversion/03-ivc-angles.md
source_hash: "687a070a"
translator: agent
reviewed_by: ""
---

Phép nghịch đảo uốn đường thẳng thành đường tròn, nhưng nó bảo toàn hai điều quan trọng trong các bài toán Olympic: sự tiếp xúc và góc vuông. Nhờ hai điều này, ta biến hai đường tròn thành hai đường tròn đồng tâm.

## Các đường cong và ảnh của chúng

Trong chương này, một *đường cong* là một đường thẳng hoặc một đường tròn. Với một đường cong $\kappa$, viết $\kappa'$ cho cả đường thẳng hoặc cả đường tròn chứa ảnh của $\kappa$ theo @thm:ivc-line-circle. Đường cong $\kappa'$ đi qua $O$ khi và chỉ khi $\kappa$ là một đường thẳng. Các điểm khác $O$ của $\kappa'$ là ảnh của các điểm khác $O$ của $\kappa$, và $(\kappa')' = \kappa$.

Một đường thẳng và một đường tròn tiếp xúc với nhau khi chúng có đúng một điểm chung (@def:cir-tangent), và hai đường tròn tiếp xúc với nhau khi chúng có đúng một điểm chung. Hai đường thẳng có một điểm chung thì không được coi là tiếp xúc theo nghĩa này. Hai đường tròn tiếp xúc với nhau tại $T$ có một tiếp tuyến chung tại $T$ (@thm:rax-radical-axis (c)).

## Sự tiếp xúc được bảo toàn

::: proposition prop:ivc-tangent (Hai đường cong tiếp xúc) {lean="none: G24 không viết Lean; chứng minh đếm số điểm chung"}
Cho $\kappa_1$ và $\kappa_2$ là hai đường cong khác nhau, không đồng thời là đường thẳng.

(a) Nếu $\kappa_1$ và $\kappa_2$ tiếp xúc với nhau tại một điểm $T \ne O$ thì $\kappa_1'$ và $\kappa_2'$ tiếp xúc với nhau tại $T'$.

(b) Nếu $\kappa_1$ và $\kappa_2$ tiếp xúc với nhau tại $O$ thì $\kappa_1'$ và $\kappa_2'$ là hai đường thẳng khác nhau và song song với nhau.

(c) Nếu $\ell_1$ và $\ell_2$ là hai đường thẳng khác nhau và song song với nhau thì $\ell_1'$ và $\ell_2'$ tiếp xúc với nhau tại $O$.
:::

::: proof
Phép nghịch đảo là một song ánh của mặt phẳng bỏ đi điểm $O$. Vậy các điểm chung khác $O$ của $\kappa_1'$ và $\kappa_2'$ là ảnh của các điểm chung khác $O$ của $\kappa_1$ và $\kappa_2$. Điểm $O$ chỉ nằm trên cả $\kappa_1'$ và $\kappa_2'$ khi cả $\kappa_1$ và $\kappa_2$ là đường thẳng.

(a) Ở đây $\kappa_1$ và $\kappa_2$ chỉ có điểm chung $T$, và chúng không đồng thời là đường thẳng. Vậy $T'$ là điểm chung duy nhất của $\kappa_1'$ và $\kappa_2'$. Hai ảnh này không đồng thời là đường thẳng: nếu chúng đều là đường thẳng thì $\kappa_1$ và $\kappa_2$ đều đi qua $O$, và $O$ là một điểm chung thứ hai. Vậy $\kappa_1'$ và $\kappa_2'$ tiếp xúc với nhau tại $T'$.

(b) Cả hai đường cong đi qua $O$, nên $\kappa_1'$ và $\kappa_2'$ là đường thẳng. Hai đường thẳng này không có điểm chung nào khác $O$, và $O$ không nằm trên cả hai. Vậy chúng song song với nhau, và chúng khác nhau vì $\kappa_1 \ne \kappa_2$.

(c) Có nhiều nhất một trong hai đường thẳng đi qua $O$, nên có nhiều nhất một trong hai đường $\ell_1'$ và $\ell_2'$ là đường thẳng. Cả $\ell_1'$ và $\ell_2'$ đi qua $O$, và chúng không có điểm chung nào khác, vì $\ell_1$ và $\ell_2$ không có điểm chung.
:::

Kiểu tiếp xúc có thể thay đổi. Hai đường tròn $x^2 + y^2 = 1$ và $(x - 3)^2 + y^2 = 4$ tiếp xúc ngoài với nhau tại $(1, 0)$, vì khoảng cách $3$ giữa hai tâm bằng $1 + 2$. Xét phép nghịch đảo có tâm là gốc tọa độ và $k = 1$. Đường tròn thứ nhất được giữ nguyên. Theo @thm:ivc-line-circle (d) với $p = 5$, đường tròn thứ hai biến thành đường tròn có tâm $(\tfrac35, 0)$ và bán kính $\tfrac25$. Bây giờ khoảng cách giữa hai tâm là $\tfrac35 = 1 - \tfrac25$, nên hai ảnh tiếp xúc trong với nhau. Trong @sec:ivc-uses, ta cần biết kiểu tiếp xúc, và ta xác định nó bằng @eq:ivc-power.

## Góc được bảo toàn

*Góc* giữa hai đường cong tại một điểm chung $X$ là góc giữa hai tiếp tuyến của chúng tại $X$, một số từ $0^\circ$ đến $90^\circ$. Tiếp tuyến của một đường thẳng là chính đường thẳng đó. Gọi $\theta$ là góc định hướng từ tiếp tuyến này đến tiếp tuyến kia, lấy từ $0^\circ$ đến $180^\circ$. Khi đó góc giữa hai đường cong là số nhỏ hơn trong hai số $\theta$ và $180^\circ - \theta$. Vậy $\theta$ và $-\theta$ ứng với cùng một góc. @fig:ivc-angle minh họa chứng minh của mệnh đề sau.

::: proposition prop:ivc-angle (Góc giữa hai đường cong) {lean="none: G24 không viết Lean; Mathlib có đạo hàm của phép nghịch đảo dưới tên EuclideanGeometry.hasFDerivAt_inversion trong Mathlib/Geometry/Euclidean/Inversion/Calculus.lean"}
Cho $X \ne O$ là một điểm.

(a) Cho đường cong $\kappa$ đi qua $X$, có tiếp tuyến $t$ tại $X$, và gọi $t'$ là tiếp tuyến của $\kappa'$ tại $X'$. Khi đó $\measuredangle(OX, t') \equiv -\measuredangle(OX, t)$.

(b) Cho hai đường cong $\kappa_1$ và $\kappa_2$ đi qua $X$, có các tiếp tuyến $t_1$ và $t_2$ tại $X$. Khi đó các tiếp tuyến $t_1'$ và $t_2'$ của $\kappa_1'$ và $\kappa_2'$ tại $X'$ thỏa mãn $\measuredangle(t_1', t_2') \equiv -\measuredangle(t_1, t_2)$. Vậy góc giữa $\kappa_1'$ và $\kappa_2'$ tại $X'$ bằng góc giữa $\kappa_1$ và $\kappa_2$ tại $X$.
:::

::: figure fig:ivc-angle {fig=g24-ivc-angle width=0.65}
Chứng minh của @prop:ivc-angle. Đường tròn nét đứt $\sigma$ đi qua $O$ và tiếp xúc với tiếp tuyến $t$ của $\kappa$ tại $X$. Ảnh của nó là đường thẳng $t'$, song song với tiếp tuyến $s$ của $\sigma$ tại $O$, và $t'$ tiếp xúc với ảnh $\kappa'$ tại $X'$.
:::

::: proof
(a) Trước hết, xét trường hợp $t$ là đường thẳng $OX$. Nếu $\kappa = t$ thì $\kappa' = t$, và $t' = t$. Nếu $\kappa \ne t$ thì $\kappa$ là một đường tròn tiếp xúc với đường thẳng $OX$ tại $X$, nên $O$ không nằm trên $\kappa$. Đường thẳng $OX$ là ảnh của chính nó theo @thm:ivc-line-circle (a), nên theo @prop:ivc-tangent (a), đường cong $\kappa'$ tiếp xúc với $OX$ tại $X'$. Ta lại có $t' = OX$, và cả hai góc định hướng bằng $0^\circ$.

Bây giờ xét trường hợp $t \ne OX$ (@fig:ivc-angle). Đường vuông góc với $t$ tại $X$ và đường trung trực $m$ của $OX$ không song song, nên chúng cắt nhau tại một điểm $Z$. Đường tròn $\sigma$ có tâm $Z$ và đi qua $X$ thì cũng đi qua $O$, và nó tiếp xúc với $t$ tại $X$ (@thm:cir-tangent-radius). Ta chỉ ra rằng $\sigma' = t'$.

Nếu $\kappa = \sigma$ thì $\sigma'$ là một đường thẳng, và tiếp tuyến của nó tại $X'$ là chính $\sigma'$. Nếu $\kappa$ là đường thẳng $t$ thì $\kappa$ tiếp xúc với $\sigma$ tại $X$. Nếu $\kappa \ne \sigma$ là một đường tròn thì tâm của $\kappa$ nằm trên đường vuông góc với $t$ tại $X$, cũng như $Z$. Giả sử $\kappa$ và $\sigma$ có một điểm chung thứ hai $Y$. Khi đó cả hai tâm nằm trên đường trung trực của $XY$. Đường trung trực này không đi qua $X$, nên nó cắt đường vuông góc với $t$ tại $X$ ở nhiều nhất một điểm. Khi đó hai tâm trùng nhau, và $\kappa = \sigma$, vì cả hai đường tròn đi qua $X$; điều này sai. Vậy khi $\kappa \ne \sigma$, đường cong $\kappa$ luôn tiếp xúc với $\sigma$ tại $X$, và $O$ không nằm trên $\kappa$, vì $\kappa$ và $\sigma$ chỉ gặp nhau tại $X$. Theo @prop:ivc-tangent (a), $\kappa'$ tiếp xúc với $\sigma'$ tại $X'$. Ở đây $\sigma'$ là một đường thẳng và $\kappa'$ là một đường tròn, nên $\sigma'$ là tiếp tuyến $t'$.

Theo @thm:ivc-line-circle (c), $\sigma'$ song song với tiếp tuyến $s$ của $\sigma$ tại $O$. Phép đối xứng qua $m$ biến $\sigma$ thành chính nó, vì $Z$ nằm trên $m$, và nó đổi chỗ $O$ và $X$. Vậy nó biến tiếp tuyến $t$ tại $X$ thành tiếp tuyến $s$ tại $O$, và biến đường thẳng $OX$ thành chính nó. Theo @prop:dan-reflection (b), $\measuredangle(OX, s) \equiv -\measuredangle(OX, t)$. Vì $t'$ song song với $s$ nên $\measuredangle(OX, t') \equiv \measuredangle(OX, s)$.

(b) Đường thẳng $OX$ đi qua $X'$. Theo (a) và các quy tắc của @prop:dan-laws,
$$ \measuredangle(t_1', t_2') \equiv \measuredangle(OX, t_2') - \measuredangle(OX, t_1') \equiv -\measuredangle(OX, t_2) + \measuredangle(OX, t_1) \equiv -\measuredangle(t_1, t_2) . $$
Theo nhận xét trước mệnh đề, góc giữa hai đường cong bằng góc giữa hai ảnh của chúng.
:::

Hai đường tròn trực giao (@def:rax-orthogonal) khi và chỉ khi hai bán kính tại một điểm chung vuông góc với nhau, tức là khi hai tiếp tuyến tại điểm đó vuông góc với nhau. Một đường thẳng cắt một đường tròn theo góc vuông khi và chỉ khi đường thẳng đó đi qua tâm của đường tròn. Vậy phép nghịch đảo bảo toàn góc vuông giữa hai đường cong tại mỗi điểm chung khác $O$.

## Những đường tròn biến thành chính nó

::: theorem thm:ivc-orthogonal (Các đường tròn trực giao với đường tròn nghịch đảo) {lean="none: G24 không viết Lean; chứng minh dùng phép vị tự trong phần (d) của thm:ivc-line-circle"}
Cho $\omega \ne \Gamma$ là một đường tròn.

(a) Ảnh của $\omega$ là chính $\omega$ khi và chỉ khi $\omega$ trực giao với $\Gamma$.

(b) Nếu $\omega$ đi qua một điểm $X$ và qua ảnh $X' \ne X$ của điểm đó thì $\omega$ trực giao với $\Gamma$.
:::

::: proof
(a) Nếu $\omega$ đi qua $O$ thì ảnh của nó là một đường thẳng, và $\omega$ không trực giao với $\Gamma$, vì phương tích của $O$ là $0 \ne k^2$ (@prop:rax-orthogonal). Bây giờ cho $\omega$ không đi qua $O$. Gọi $P$ và $\rho$ là tâm và bán kính của $\omega$, và lấy $p$, $\lambda$, $Q$ như trong @thm:ivc-line-circle (d). Nếu $\omega$ trực giao với $\Gamma$ thì $p = k^2$ theo @prop:rax-orthogonal. Vậy $\lambda = 1$, phép vị tự $h$ là phép đồng nhất, và ảnh $h(\omega)$ là $\omega$. Ngược lại, giả sử ảnh của $\omega$ là chính $\omega$. Khi đó $Q = P$ và $\lvert \lambda \rvert \rho = \rho$. Nếu $P = O$ thì ảnh có bán kính $k^2/\rho$, nên $\rho = k$ và $\omega = \Gamma$, trái với giả thiết. Nếu $P \ne O$ thì từ $Q = P$ ta có $\lambda = 1$, tức là $p = k^2$, và $\omega$ trực giao với $\Gamma$.

(b) Đường thẳng $OX$ cắt $\omega$ tại hai điểm khác nhau $X$ và $X'$, và hai điểm này nằm trên cùng một tia gốc $O$. Theo @prop:rax-power, $\operatorname{pow}(O, \omega) = \overline{OX} \cdot \overline{OX'} = \lvert OX \rvert \lvert OX' \rvert = k^2$. Vậy $\omega$ trực giao với $\Gamma$ theo @prop:rax-orthogonal.
:::

Trên một đường tròn $\omega \ne \Gamma$ là ảnh của chính nó, chỉ có hai điểm chung với $\Gamma$ đứng yên. Một đường thẳng là ảnh của chính nó khi và chỉ khi nó đi qua $O$, và khi đó nó cũng vuông góc với $\Gamma$.

::: proposition prop:ivc-power-circle (Phép nghịch đảo biến một đường tròn thành chính nó) {lean="none: G24 không viết Lean; mệnh đề là trường hợp lambda = 1 của phần (d) trong thm:ivc-line-circle"}
Cho $\omega$ là một đường tròn, và cho $P$ là một điểm nằm bên ngoài $\omega$, với $p = \operatorname{pow}(P, \omega) > 0$. Phép nghịch đảo có tâm $P$ và bán kính $\sqrt{p}$ biến $\omega$ thành chính nó. Với mỗi điểm $X$ của $\omega$, ảnh $X'$ là điểm thứ hai của đường thẳng $PX$ trên $\omega$, và $X' = X$ khi $PX$ tiếp xúc với $\omega$.
:::

::: proof
Tâm của đường tròn $\omega$ không phải là $P$, nên $\omega \ne \Gamma$. Vì $\operatorname{pow}(P, \omega) = k^2$ nên đường tròn $\omega$ trực giao với $\Gamma$ (@prop:rax-orthogonal), và nó là ảnh của chính nó theo @thm:ivc-orthogonal (a). Trong chứng minh của @thm:ivc-line-circle (d), ta đã có $X' = h(Y)$, với $Y$ là điểm thứ hai của $PX$ trên $\omega$. Ở đây $\lambda = 1$, nên $X' = Y$.
:::

## Hai đường tròn đồng tâm

::: theorem thm:ivc-concentric (Hai đường tròn trở thành đồng tâm) {lean="none: G24 không viết Lean; chứng minh dùng các họ đường tròn đồng trục của Chương 3"}
Cho $\omega_1$ và $\omega_2$ là hai đường tròn có tâm khác nhau và không có điểm chung, và gọi $L_1$ và $L_2$ là các điểm giới hạn của họ đường tròn đồng trục $\{\omega_1, \omega_2\}$. Khi đó $L_1$ và $L_2$ không nằm trên đường tròn nào trong hai đường tròn này, và phép nghịch đảo có tâm $L_1$ và bán kính tùy ý biến $\omega_1$ và $\omega_2$ thành hai đường tròn có cùng tâm $L_2'$.
:::

::: proof
Hai đường tròn có một trục đẳng phương $\ell$, nên chúng tạo thành một họ đường tròn đồng trục (@def:rax-coaxal). Lấy $m$, $K$ và $c$ như trong @prop:rax-limit-points (a). Nếu $c \le 0$ thì hai đường tròn có điểm chung theo @prop:rax-limit-points (b) và (c), điều này sai. Vậy $c > 0$, và theo (d), $L_1$ và $L_2$ là hai điểm của $m$ cách $K$ một khoảng $\sqrt{c}$. Đặt một cái thước trên $m$ với $K$ ở số $0$, sao cho $L_1$ và $L_2$ ở các số $\pm\sqrt{c}$. Một đường tròn của họ này có tâm ở số $q$ và bán kính $\rho$ thỏa mãn $q^2 - \rho^2 = c$, nên phương tích của điểm $\pm\sqrt{c}$ đối với nó là $(q \mp \sqrt{c})^2 - \rho^2 = 2c \mp 2q\sqrt{c}$. Phương tích này chỉ bằng $0$ nếu $q^2 = c$, tức là $\rho = 0$. Vậy không có điểm giới hạn nào nằm trên $\omega_1$ hoặc $\omega_2$.

Gọi $\mathcal{F}'$ là tập hợp các đường tròn có tâm nằm trên $\ell$ sao cho $K$ có phương tích $-c$ đối với chúng. Theo @prop:rax-orthogonal-family (a), $\mathcal{F}'$ là một họ đường tròn đồng trục có trục đẳng phương $m$, và $K$ có phương tích $-c < 0$ đối với mỗi đường tròn của họ này. Áp dụng @prop:rax-limit-points (b) cho $\mathcal{F}'$, ta thấy mọi đường tròn của $\mathcal{F}'$ đều đi qua $L_1$ và $L_2$. Lấy hai đường tròn $\sigma_1$ và $\sigma_2$ của $\mathcal{F}'$, chẳng hạn hai đường tròn có tâm $K$ và $K + w$, với $w$ là một vectơ đơn vị dọc theo $\ell$. Theo @prop:rax-orthogonal-family (b), cả hai trực giao với $\omega_1$ và với $\omega_2$.

Bây giờ xét phép nghịch đảo có tâm $L_1$. Hai đường tròn $\sigma_1$ và $\sigma_2$ đi qua $L_1$, nên $\sigma_1'$ và $\sigma_2'$ là đường thẳng (@thm:ivc-line-circle (c)). Hai đường thẳng này khác nhau và cùng đi qua $L_2'$. Hai đường tròn $\omega_1$ và $\omega_2$ không đi qua $L_1$, nên $\omega_1'$ và $\omega_2'$ là đường tròn. Hai đường tròn trực giao thì có điểm chung, và ở đây các điểm chung ấy khác $L_1$. Vậy theo @prop:ivc-angle, đường tròn $\omega_1'$ cắt $\sigma_1'$ và $\sigma_2'$ theo góc vuông. Một đường thẳng cắt một đường tròn theo góc vuông thì đi qua tâm của đường tròn đó. Vậy tâm của $\omega_1'$ là điểm chung $L_2'$ của hai đường thẳng, và điều tương tự đúng với $\omega_2'$.
:::

Trong @fig:ivc-concentric, trục đẳng phương là $x = 5$, và điểm $K = (5, 0)$ có phương tích $c = 9$, nên $L_1 = (2, 0)$ và $L_2 = (8, 0)$. Phép nghịch đảo có tâm $L_2$ với $k^2 = \operatorname{pow}(L_2, \omega_1) = 48$ biến $\omega_1$ thành chính nó (@thm:ivc-orthogonal (a)). Với $\omega_2$, ta có $p = \tfrac{75}{2}$ và $\lambda = \tfrac{32}{25}$, nên ảnh của nó có tâm $(0, 0) = L_1'$ và bán kính $\tfrac85$.

::: figure fig:ivc-concentric {fig=g24-ivc-concentric width=0.95}
(a) Đường tròn $\omega_1$ có tâm $(0, 0)$ và bán kính $4$, còn $\omega_2$ có tâm $(\tfrac74, 0)$ và bán kính $\tfrac54$. Hai đường tròn nét đứt đi qua các điểm giới hạn $L_1$ và $L_2$ của chúng. (b) Phép nghịch đảo có tâm $L_2$ và $k^2 = 48$ biến $\omega_1$ thành chính nó. Ảnh của $\omega_2$ có tâm $L_1'$, và hai đường tròn nét đứt trở thành hai đường thẳng đi qua $L_1'$.
:::

::: check chk:ivc-angles
1. Một đường tròn và một đường thẳng tiếp xúc với nhau tại $O$. Ảnh của chúng là gì?
2. Tìm mọi đường tròn có tâm $(5, 0)$ và là ảnh của chính nó qua phép nghịch đảo có tâm $(0, 0)$ và $k = 3$.
3. Trong @fig:ivc-concentric, kiểm tra rằng đường tròn có tâm $(5, 0)$ và bán kính $3$ trực giao với $\omega_1$ và với $\omega_2$.
4. Hai đường tròn cắt nhau theo góc vuông tại $X$. Chúng có cắt nhau theo góc vuông tại điểm chung thứ hai không?
:::
