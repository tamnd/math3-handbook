---
title: "Các họ đường tròn"
source: content/G24-olympiad-geometry/03-radical-axis/05-rax-coaxal.md
source_hash: "e3074a9e"
translator: agent
reviewed_by: ""
---

Mọi đường tròn đi qua hai điểm $X$ và $Y$ đều có trục đẳng phương chung là $XY$. Còn những tập hợp đường tròn nào khác có chung một trục đẳng phương?

## Các đường tròn đồng trục

::: definition def:rax-coaxal (Các đường tròn đồng trục) {lean="none: G24 không viết Lean"}
Một họ gồm ít nhất hai đường tròn có tâm đôi một khác nhau là một họ **các đường tròn đồng trục** nếu mọi cặp đường tròn trong họ này đều có cùng một trục đẳng phương.
:::

::: proposition prop:rax-limit-points (Ba loại họ đường tròn đồng trục) {lean="none: G24 không viết Lean"}
Cho các đường tròn của một họ đường tròn đồng trục có trục đẳng phương $\ell$.

(a) Các tâm của chúng nằm trên một đường thẳng $m \perp \ell$. Gọi $K$ là điểm chung của $\ell$ và $m$, khi đó $K$ có cùng một phương tích $c$ đối với mọi đường tròn của họ. Một đường tròn có tâm $Q$ nằm trên $m$ và bán kính $\rho$ có thể được thêm vào họ khi và chỉ khi $\lvert KQ \rvert^2 - \rho^2 = c$.

(b) Nếu $c < 0$ thì mọi đường tròn của họ đều đi qua hai điểm của $\ell$ cách $K$ một khoảng $\sqrt{-c}$.

(c) Nếu $c = 0$ thì mọi đường tròn của họ đều tiếp xúc với $\ell$ tại $K$.

(d) Nếu $c > 0$ thì không có hai đường tròn nào của họ có điểm chung. Gọi $L_1$ và $L_2$ là hai điểm của $m$ cách $K$ một khoảng $\sqrt{c}$, gọi là các *điểm giới hạn* của họ. Khi đó mỗi đường tròn của họ chứa đúng một điểm giới hạn ở bên trong.
:::

::: proof
(a) Gọi $Q_1$ là tâm của một đường tròn. Với mọi tâm $Q$ khác, đường thẳng $Q_1 Q$ vuông góc với $\ell$ theo @thm:rax-radical-axis (a), nên nó là đường thẳng $m$ đi qua $Q_1$ và vuông góc với $\ell$. Điểm $K$ nằm trên mọi trục đẳng phương, nên các phương tích của nó bằng nhau. Bây giờ cho $Q$ nằm trên $m$ và cho $\Gamma$ có tâm $Q$ và bán kính $\rho$. Với $P$ nằm trên $\ell$, @thm:pyt-similar trong tam giác $PKQ$ (hoặc $P = K$, hoặc $Q = K$) cho
$$ \operatorname{pow}(P, \Gamma) = \lvert PK \rvert^2 + \lvert KQ \rvert^2 - \rho^2 . $$ {#eq:rax-power-on-axis}
Nếu $\lvert KQ \rvert^2 - \rho^2 = c$ thì mọi điểm của $\ell$ có phương tích $\lvert PK \rvert^2 + c$ đối với $\Gamma$ và đối với mỗi đường tròn của họ, nên $\ell$ là trục đẳng phương. Nếu không thì $K$ có hai phương tích khác nhau.

(b), (c) Theo @eq:rax-power-on-axis, một điểm $P$ của $\ell$ nằm trên một đường tròn của họ khi và chỉ khi $\lvert PK \rvert^2 = -c$. Điều này cho hai điểm nếu $c < 0$, và chỉ cho điểm $K$ nếu $c = 0$. Trong trường hợp (c), bán kính $QK$ vuông góc với $\ell$, nên $\ell$ là tiếp tuyến tại $K$ theo @thm:cir-tangent-radius (a).

(d) Một điểm chung của hai đường tròn có phương tích $0$ đối với cả hai, nên nó nằm trên $\ell$. Nhưng theo @eq:rax-power-on-axis, không có điểm nào của $\ell$ nằm trên đường tròn nào của họ. Với các điểm giới hạn, lấy một cái thước trên $m$ với $K$ ở số $0$, $L_1$ ở số $\sqrt{c}$, $L_2$ ở số $-\sqrt{c}$ và $Q$ ở số $q$, nên $\rho^2 = q^2 - c$. Khi đó
$$ \operatorname{pow}(L_1, \Gamma) = (\sqrt{c} - q)^2 - q^2 + c = 2\sqrt{c}\,(\sqrt{c} - q), \qquad \operatorname{pow}(L_2, \Gamma) = 2\sqrt{c}\,(\sqrt{c} + q) . $$
Tích của chúng là $4c\,(c - q^2) = -4c\rho^2 < 0$. Vậy đúng một trong hai phương tích là số âm, và đúng một điểm giới hạn nằm bên trong $\Gamma$.
:::

## Hai họ cắt nhau vuông góc

::: proposition prop:rax-orthogonal-family (Hai họ trực giao với nhau) {lean="none: G24 không viết Lean"}
Cho $\mathcal{F}$ là một họ đường tròn đồng trục như trong @prop:rax-limit-points (a). Gọi $\mathcal{F}'$ là tập hợp các đường tròn có tâm nằm trên $\ell$ sao cho $K$ có phương tích $-c$ đối với chúng.

(a) $\mathcal{F}'$ là một họ đường tròn đồng trục với trục đẳng phương $m$.

(b) Mọi đường tròn của $\mathcal{F}'$ trực giao với mọi đường tròn của $\mathcal{F}$.

(c) Một đường tròn trực giao với hai đường tròn của $\mathcal{F}$ thì thuộc $\mathcal{F}'$.
:::

::: proof
(a) Khi đổi vai trò của $\ell$ và $m$ cho nhau, @eq:rax-power-on-axis nói rằng mọi điểm $P$ của $m$ có phương tích $\lvert PK \rvert^2 - c$ đối với mỗi đường tròn của $\mathcal{F}'$. Hai đường tròn của $\mathcal{F}'$ có cùng tâm thì có cùng bán kính, nên các tâm đôi một khác nhau. Vậy hai đường tròn bất kỳ của $\mathcal{F}'$ có trục đẳng phương là $m$.

(b) Cho $\Gamma \in \mathcal{F}$ có tâm $Q$ và bán kính $\rho$, và cho $\Gamma' \in \mathcal{F}'$ có tâm $Q'$ và bán kính $\rho'$. Khi đó $\rho^2 = \lvert KQ \rvert^2 - c$ và $\rho'^2 = \lvert KQ' \rvert^2 + c$. Vì $KQ \perp KQ'$, @thm:pyt-similar cho $\lvert QQ' \rvert^2 = \lvert KQ \rvert^2 + \lvert KQ' \rvert^2 = \rho^2 + \rho'^2$. Theo @prop:rax-orthogonal, hai đường tròn trực giao.

(c) Cho $\Sigma$, có tâm $S$ và bán kính $\sigma$, trực giao với $\Gamma_1, \Gamma_2 \in \mathcal{F}$. Theo @prop:rax-orthogonal, $\operatorname{pow}(S, \Gamma_1) = \sigma^2 = \operatorname{pow}(S, \Gamma_2)$, nên $S$ nằm trên $\ell$. Theo @eq:rax-power-on-axis, $\sigma^2 = \lvert SK \rvert^2 + c$, nên $\operatorname{pow}(K, \Sigma) = \lvert KS \rvert^2 - \sigma^2 = -c$.
:::

Hằng số của $\mathcal{F}'$ là $-c$. Vậy khi $c \ne 0$, một trong hai họ đi qua hai điểm, và hai điểm này là các điểm giới hạn của họ kia (@fig:rax-families).

::: figure fig:rax-families {fig=g24-rax-families width=0.6}
Các đường tròn đi qua $X$ và $Y$ (nét liền) và các đường tròn trực giao với chúng (nét đứt). Hai điểm $X$ và $Y$ là các điểm giới hạn của họ nét đứt.
:::

::: example ex:rax-disjoint-pair (Hai đường tròn không có điểm chung)
Cho $\Gamma_1$ và $\Gamma_2$ có tâm khác nhau và không có điểm chung. Chứng minh rằng có hai điểm $L_1$, $L_2$ sao cho các đường tròn trực giao với cả $\Gamma_1$ và $\Gamma_2$ chính là các đường tròn đi qua $L_1$ và $L_2$.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:rax-families, hãy lấy hai đường tròn nét đứt. Các đường tròn trực giao với chúng là các đường tròn nét liền.

::: proof
Hai đường tròn tạo thành một họ đường tròn đồng trục với trục $\ell$, và $c > 0$ vì $K$ nằm bên ngoài cả hai đường tròn (@thm:rax-radical-axis (d)). Gọi $L_1$, $L_2$ là các điểm giới hạn của họ này. Theo @prop:rax-orthogonal-family (b) và (c), các đường tròn trực giao với cả hai đường tròn đã cho là các đường tròn của $\mathcal{F}'$. Áp dụng @prop:rax-limit-points (b) cho $\mathcal{F}'$, ta thấy chúng đi qua $L_1$ và $L_2$. Ngược lại, một đường tròn $\Sigma$ đi qua $L_1$ và $L_2$ có tâm nằm trên $\ell$, đường trung trực của $L_1 L_2$, và $\operatorname{pow}(K, \Sigma) = \overline{KL_1} \cdot \overline{KL_2} = -c$ theo @prop:rax-power. Vậy $\Sigma \in \mathcal{F}'$.
:::

::: check chk:rax-coaxal
1. Các đường tròn của một họ đường tròn đồng trục có tâm $(q, 0)$, và gốc tọa độ có phương tích $c = 4$ đối với chúng. Đường tròn có tâm $(5, 0)$ có bán kính bằng bao nhiêu? Điểm giới hạn nào nằm bên trong nó?
2. Các đường tròn đi qua $(0, 3)$ và $(0, -3)$ tạo thành một họ đường tròn đồng trục. Tìm $\ell$, $m$, $K$ và $c$.
3. Với họ ở câu 2, đường tròn nào của $\mathcal{F}'$ có tâm $(0, 4)$?
:::
