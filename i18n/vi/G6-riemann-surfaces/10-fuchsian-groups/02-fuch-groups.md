---
title: "Nhóm Fuchs"
source: content/G6-riemann-surfaces/10-fuchsian-groups/02-fuch-groups.md
source_hash: "297e6c3d"
translator: agent
reviewed_by: ""
---

Nhóm của một phép phủ $\mathbb{D} \to X$ tác động không có điểm bất động. Nhóm của các phép lát còn có thể chứa các phép quay của một viên lát, nên bây giờ ta cho phép có điểm bất động. Ta làm việc với $H$ và viết
$$ \operatorname{PSL}(2, \mathbb{R}) = \operatorname{SL}(2, \mathbb{R}) / \{ \pm I \} \cong \operatorname{Aut}(H) , $$
trong đó $\pm M$ chỉ ánh xạ $z \mapsto \frac{az + b}{cz + d}$ (@prop:conf-half-plane-automorphisms). Với $z = x + iy$, ta sẽ thường dùng
$$ \operatorname{Im}(Mz) = \frac{\operatorname{Im} z}{|cz + d|^2} . $$ {#eq:fuch-imaginary-part}

## Ba loại tự đẳng cấu

Theo @thm:conf-types, một ánh xạ Möbius là parabolic, eliptic, hyperbolic hoặc loxodromic, tùy theo vết của nó. Ở đây các ma trận là thực, nên loại cuối cùng không xảy ra.

::: proposition prop:fuch-trace-types (Các loại trong $H$) {lean="none: Lean chỉ chứng minh rằng vết phân loại các ma trận thành các loại eliptic, parabolic và hyperbolic của Mathlib; thiếu các điểm bất động, phép quay và các dạng chuẩn"}
Cho $T \neq 1$ trong $\operatorname{PSL}(2, \mathbb{R})$ có vết $\pm \tau$.

1. Nếu $|\tau| < 2$ thì $T$ là eliptic. Nó có đúng một điểm bất động $p$ trong $H$, và trong một tọa độ đĩa $w$ với $w(p) = 0$, nó là một phép quay $w \mapsto e^{i \theta} w$.
2. Nếu $|\tau| = 2$ thì $T$ là parabolic. Nó có đúng một điểm bất động ở vô cực và không có điểm bất động nào trong $H$, và nó liên hợp trong $\operatorname{PSL}(2, \mathbb{R})$ với $z \mapsto z + 1$ hoặc với $z \mapsto z - 1$.
3. Nếu $|\tau| > 2$ thì $T$ là hyperbolic. Nó có đúng hai điểm bất động ở vô cực và không có điểm bất động nào trong $H$, và nó liên hợp với $z \mapsto \lambda z$ với $\lambda > 1$ và $\sqrt{\lambda} + 1/\sqrt{\lambda} = |\tau|$.
:::

::: proof
Các điểm bất động là các nghiệm của $cz^2 + (d - a) z - b = 0$, và $z = \infty$ là một nghiệm nếu $c = 0$. Biệt thức là $(d - a)^2 + 4bc = \tau^2 - 4$. Vậy có hai điểm bất động liên hợp, một điểm bất động thực hoặc ở vô cực, hoặc hai điểm như vậy.

Trong trường hợp thứ nhất, đặt $w = \frac{z - p}{z - \bar{p}}$. Khi đó $T$ trở thành một tự đẳng cấu của $\mathbb{D}$ cố định $0$, nên nó là một phép quay (@thm:conf-disc-automorphisms). Trong trường hợp thứ hai, một phần tử của $\operatorname{PSL}(2, \mathbb{R})$ đưa điểm bất động về $\infty$. Khi đó $T(z) = \lambda z + b$, và $\lambda = 1$, vì $\infty$ là điểm bất động duy nhất. Một ánh xạ $z \mapsto \mu z$ với $\mu > 0$ làm cho $b = \pm 1$. Trong trường hợp thứ ba, ta đưa các điểm bất động về $0$ và $\infty$, và đổi chỗ chúng bằng $- 1/z$ nếu cần. Khi đó $T(z) = \lambda z$ với $\lambda > 1$, và ma trận của nó có các phần tử $\sqrt{\lambda}$ và $1/\sqrt{\lambda}$.
:::

Chẳng hạn, $z \mapsto 2z$ là hyperbolic, $z \mapsto z + 1$ là parabolic, và $z \mapsto - 1/z$ là eliptic với điểm bất động $i$ và $\theta = \pi$. @fig:fuch-types cho thấy các điểm di chuyển như thế nào.

::: figure fig:fuch-types {fig=g6-fuch-types width=1.0}
Các điểm $T^n(z)$ với một điểm $z$ trong $H$. (a) Eliptic: các điểm nằm trên một đường tròn hyperbolic quanh điểm bất động, ở đây với $T^6 = 1$. (b) Parabolic: $T(z) = z + 1$ di chuyển dọc theo các đường nằm ngang. (c) Hyperbolic: $T(z) = \frac{3}{2} z$ di chuyển dọc theo các tia từ $0$, ra xa $0$ và về phía $\infty$.
:::

## Các nhóm rời rạc

::: definition def:fuch-fuchsian (Nhóm Fuchs)
Một **nhóm Fuchs** là một nhóm con rời rạc $\Gamma$ của $\operatorname{PSL}(2, \mathbb{R})$. Điều này nghĩa là có một lân cận $W$ của $\{ I, - I \}$ trong $\operatorname{SL}(2, \mathbb{R}) \subset \mathbb{R}^4$ sao cho không có $\pm M \neq 1$ nào trong $\Gamma$ có ma trận nằm trong $W$. Điểm bất động trong $H$ của một phần tử eliptic của $\Gamma$ là một **điểm eliptic của nhóm Fuchs** $\Gamma$. Số phần tử của nhóm con ổn định $\Gamma_p$ của nó là *cấp* của nó.
:::

::: lean def:fuch-fuchsian
:::

Qua $C(z) = \frac{z - i}{z + i}$, các từ này cũng áp dụng cho các nhóm tự đẳng cấu của $\mathbb{D}$.

::: theorem thm:fuch-discrete (Nhóm rời rạc tác động gián đoạn thực sự) {lean="none: Lean chỉ chứng minh rằng một nhóm rời rạc tác động gián đoạn thực sự; thiếu chiều ngược lại và các khẳng định về nhóm ổn định và các đĩa"}
Cho $\Gamma$ là một nhóm con của $\operatorname{PSL}(2, \mathbb{R})$. Khi đó $\Gamma$ rời rạc khi và chỉ khi với mỗi tập compact $K \subset H$ chỉ có hữu hạn $g \in \Gamma$ với $gK \cap K \neq \varnothing$. Trong trường hợp này:

1. mỗi nhóm con ổn định $\Gamma_p$ với $p \in H$ là một nhóm cyclic hữu hạn;
2. mỗi $p \in H$ có các đĩa mở $U$ nhỏ tùy ý với $gU = U$ khi $g \in \Gamma_p$ và $gU \cap U = \varnothing$ với các $g \in \Gamma$ còn lại.
:::

::: proof
Cho $K$ là tập compact, với $|z| \leq R$ và $\operatorname{Im} z \geq \varepsilon > 0$ trên $K$. Cho $M$ là một ma trận với $z \in K$ và $Mz \in K$. Theo @eq:fuch-imaginary-part, $|cz + d|^2 \leq R/\varepsilon$, và $|az + b| = |Mz| \, |cz + d|$ cũng bị chặn. Các phần ảo $c \operatorname{Im} z$ và $a \operatorname{Im} z$ bị chặn, nên $a$ và $c$ bị chặn, và do đó $b$ và $d$ cũng vậy. Vậy mọi ma trận $M$ như thế nằm trong một tập bị chặn của $\mathbb{R}^4$.

Cho $\Gamma$ rời rạc, và giả sử có vô hạn $g$ thỏa mãn $gK \cap K \neq \varnothing$. Các ma trận của chúng có một dãy hội tụ $M_n \to M$ với các $\pm M_n$ khác nhau, và $\det M = 1$. Vậy $M_n^{-1} M_{n+1} \to I$, và các phần tử này khác $1$. Đây là một mâu thuẫn.

Cho $\Gamma$ thỏa mãn điều kiện trên các tập compact. Nếu $\Gamma$ không rời rạc thì có vô hạn phần tử khác nhau $g_n \in \Gamma$ với các ma trận $M_n \to I$. Khi đó $g_n i \to i$. Vậy $g_n K$ gặp $K$ với một đĩa đóng $K$ quanh $i$ và mọi $n$ đủ lớn, mâu thuẫn.

1. Với $K = \{ p \}$, ta thấy $\Gamma_p$ hữu hạn. Trong một tọa độ đĩa $w$ tại $p$, nó là một nhóm hữu hạn các phép quay $w \mapsto \zeta w$. Nếu nó có $m$ phần tử thì các số $\zeta$ là các căn bậc $m$ của đơn vị.
2. Cho $K$ là một đĩa hyperbolic đóng quanh $p$. Chỉ có hữu hạn $g \notin \Gamma_p$ thỏa mãn $gK \cap K \neq \varnothing$. Lấy một bán kính $r$ nhỏ hơn bán kính của $K$ với $2r < d(p, gp)$ cho các $g$ này. Đĩa mở $U$ có bán kính này thỏa mãn $gU \cap U = \varnothing$ với mọi $g \notin \Gamma_p$, và $\Gamma_p$ biến nó thành chính nó.
:::

Vậy các điểm eliptic không có điểm giới hạn trong $H$, và mỗi quỹ đạo là một tập đóng không có điểm giới hạn trong $H$. Các quỹ đạo không nhất thiết rời rạc ở vô cực. Nếu $\Gamma$ không có phần tử eliptic thì phần 2 nói rằng $\Gamma$ tác động bằng một tác động phủ (@def:covr-action). Ngược lại, cho $\Gamma$ tác động trên $H$ bằng một tác động phủ, và cho $V$ là một lân cận của $i$ có các ảnh rời nhau. Nếu $\Gamma$ không rời rạc thì $g_n i \in V$ với một $g_n \neq 1$ nào đó. Vậy theo @thm:unfm-quotients, mỗi mặt Riemann hyperbolic là một thương $H/\Gamma$ theo một nhóm Fuchs không có phần tử eliptic. Mục 10.6 chứng tỏ rằng mỗi thương như vậy là một mặt Riemann.

## Các ví dụ

::: example ex:fuch-modular-groups (Nhóm modula và các nhóm con của nó)
Các ma trận có phần tử nguyên tạo thành một tập con rời rạc của $\mathbb{R}^4$. Vậy ảnh $\Gamma(1) = \operatorname{PSL}(2, \mathbb{Z})$ của nhóm modula là một nhóm Fuchs, và mỗi nhóm con của nó cũng vậy. Với $N \geq 1$, đặt
$$ \Gamma_0(N) = \{ M \in \operatorname{SL}_2(\mathbb{Z}) : c \equiv 0 \bmod N \} , \qquad \Gamma(N) = \{ M \in \operatorname{SL}_2(\mathbb{Z}) : M \equiv I \bmod N \} . $$
Chúng là các nhóm ma trận. Khi chúng tác động trên $H$, ta dùng cùng các tên cho các ảnh của chúng trong $\operatorname{PSL}(2, \mathbb{Z})$. Điều này quan trọng đối với chỉ số. Ma trận $- I$ nằm trong $\Gamma_0(N)$, nên chỉ số của $\Gamma_0(N)$ như nhau đối với ma trận và đối với ánh xạ. Nhưng $- I \notin \Gamma(N)$ khi $N \geq 3$, nên chỉ số đối với ánh xạ bằng một nửa chỉ số đối với ma trận. Với một số nguyên tố $p$, nhóm $\operatorname{SL}_2(\mathbb{F}_p)$ có $p (p^2 - 1)$ phần tử. Nó được sinh bởi $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ t & 1 \end{pmatrix}$, nên phép rút gọn $\operatorname{SL}_2(\mathbb{Z}) \to \operatorname{SL}_2(\mathbb{F}_p)$ là toàn ánh. Vậy $\Gamma(p)$ có chỉ số $\frac{p(p^2 - 1)}{2}$ trong $\operatorname{PSL}(2, \mathbb{Z})$ khi $p \geq 3$, và
$$ \operatorname{PSL}(2, \mathbb{Z}) / \Gamma(7) \cong \operatorname{PSL}(2, \mathbb{F}_7) $$ {#eq:fuch-level-seven}
có $168$ phần tử. Theo @prop:fuch-trace-types, một phần tử eliptic của $\operatorname{PSL}(2, \mathbb{Z})$ có vết $0$ hoặc $\pm 1$. Một ma trận $M \equiv \pm I \bmod 7$ có vết $\pm 2 \bmod 7$. Vậy $\Gamma(7)$ không có phần tử eliptic.
:::

Nhóm bát giác của Mục 10.1 là một ví dụ thứ hai. Tính rời rạc của nó sẽ suy ra từ phép lát. Nói chung, khó thấy được từ các phần tử sinh xem một nhóm có rời rạc hay không. Chẳng hạn, một phép quay với góc không phải là bội hữu tỉ của $2\pi$ sinh ra một nhóm không rời rạc.

::: check chk:fuch-groups
1. Ánh xạ $z \mapsto \frac{2z + 1}{z + 1}$ thuộc loại nào? Tìm các điểm bất động của nó.
2. Với những $\lambda > 0$ nào thì $z \mapsto z + 1$ và $z \mapsto \lambda z$ sinh ra một nhóm Fuchs?
3. Chứng tỏ rằng nhóm abel $\{ z \mapsto z + b : b \in \mathbb{Q} \}$ không phải là nhóm Fuchs.
:::
