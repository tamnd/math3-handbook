---
title: "Giới hạn, đối giới hạn, vật lũy thừa"
source: content/F10-topos-theory/03-sheaves-sites/04-shfs-structure.md
source_hash: "0640a0d2"
translator: agent
reviewed_by: ""
---

Mục này dựng các giới hạn, các đối giới hạn và các vật lũy thừa của các bó từ các giới hạn, các đối giới hạn và các vật lũy thừa của các tiền bó. Các giới hạn và các vật lũy thừa không cần thay đổi. Các đối giới hạn cần một lần áp dụng $\mathbf{a}$, và chúng giữ hai luật giao hoán của các tập hợp.

::: proposition prop:shfs-limits-colimits (Giới hạn và đối giới hạn của các bó) {lean="none: Mathlib có các sự kiện này trong các tệp Sites/Limits và Sites/LeftExact, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site, và cho mọi biểu đồ là nhỏ.

1. $\mathsf{Sh}(\mathcal{C}, J)$ có mọi giới hạn, và chúng được tạo tại mỗi giai đoạn, như trong $\mathsf{PSh}(\mathcal{C})$.
2. $\mathsf{Sh}(\mathcal{C}, J)$ có mọi đối giới hạn. Đối giới hạn của một biểu đồ $D$ các bó là $\mathbf{a}$ của đối giới hạn của nó trong $\mathsf{PSh}(\mathcal{C})$.
3. Các đối giới hạn ổn định qua kéo lùi. Cho $(\rho_k \colon F_k \to F)_k$ là một đối nón đối giới hạn trong $\mathsf{Sh}(\mathcal{C}, J)$, và cho $u \colon G \to F$ là một ánh xạ bó. Khi đó các phép chiếu $F_k \times_F G \to G$ tạo thành một đối nón đối giới hạn.
4. Các giới hạn hữu hạn giao hoán với các đối giới hạn lọc. Với một phạm trù lọc $I$, một phạm trù hữu hạn $K$ và một biểu đồ $D \colon I \times K \to \mathsf{Sh}(\mathcal{C}, J)$, ánh xạ chính tắc $\operatorname{colim}_i \lim_k D(i, k) \to \lim_k \operatorname{colim}_i D(i, k)$ là một đẳng cấu.
:::

::: proof
1. Đây là phần 3 của @thm:shfs-sheafification, cùng với @thm:lim-pointwise, vì một giới hạn trong $\mathsf{PSh}(\mathcal{C})$ nằm trong phạm trù con đầy thì là một giới hạn trong phạm trù con ấy.

2. Các đối giới hạn của các tiền bó tồn tại và được tạo tại mỗi giai đoạn, theo đối ngẫu của @thm:lim-pointwise và phần 2 của @prop:lim-set. Cho $Q$ là đối giới hạn của $i D$ trong $\mathsf{PSh}(\mathcal{C})$. Liên hợp trái $\mathbf{a}$ bảo toàn các đối giới hạn (@thm:adj-preserves-limits), nên $\mathbf{a} Q$ là một đối giới hạn của $\mathbf{a} i D$. Đối đơn vị $\mathbf{a} i \to 1$ là một đẳng cấu theo phần 2 của @thm:shfs-sheafification, nên $\mathbf{a} Q$ là một đối giới hạn của $D$.

3. Trước hết cho mọi vật là các tập hợp. Cho $X = \operatorname{colim}_k X_k$ với các ánh xạ $\rho_k$, và cho $u \colon Y \to X$ là một ánh xạ. Khi đó $Y \times_X X_k$ là tập các cặp $(y, x)$ với $x \in X_k$ và $u(y) = \rho_k(x)$, và ánh xạ $\operatorname{colim}_k (Y \times_X X_k) \to Y$ đưa lớp của $(y, x)$ tới $y$. Ánh xạ này là toàn ánh, vì mỗi $u(y)$ bằng một $\rho_k(x)$ nào đó. Với $(y, x)$ và $(y, x')$ ta có $\rho_k(x) = \rho_l(x')$, nên theo phần 2 của @prop:lim-set có một xích các bước sinh nối $x$ với $x'$. Mỗi phần tử của xích có ảnh $u(y)$ trong $X$, nên ghép nó với $y$ cho một xích từ $(y, x)$ tới $(y, x')$. Do đó ánh xạ là đơn ánh. Trong $\mathsf{PSh}(\mathcal{C})$ điều này cũng đúng, vì các tích thớ và các đối giới hạn được tạo tại mỗi giai đoạn.

   Bây giờ cho $Q$ là đối giới hạn của các $F_k$ trong $\mathsf{PSh}(\mathcal{C})$, với đơn vị $\eta \colon Q \to \mathbf{a} Q = F$. Cho $Q' = Q \times_F G$ trong $\mathsf{PSh}(\mathcal{C})$. Theo trường hợp các tiền bó, $Q'$ là đối giới hạn trong $\mathsf{PSh}(\mathcal{C})$ của các tiền bó $F_k \times_Q Q' = F_k \times_F G$. Đây là các bó theo phần 1, nên theo phần 2, $\mathbf{a} Q'$ là đối giới hạn của chúng trong các bó. Vì $\mathbf{a}$ bảo toàn các tích thớ, $\mathbf{a} Q' \cong \mathbf{a} Q \times_{\mathbf{a} F} \mathbf{a} G$. Ở đây $\mathbf{a} \eta \colon \mathbf{a} Q \to \mathbf{a} F$ là một đẳng cấu, nên $\mathbf{a} Q' \cong G$, và các ánh xạ đối giới hạn là các phép chiếu.

4. Trong $\mathsf{PSh}(\mathcal{C})$ ánh xạ này là một đẳng cấu, vì nó là một song ánh tại mỗi giai đoạn theo @thm:lim-filtered-commute. Viết $\operatorname{colim}^{\mathsf{Sh}}$ và $\operatorname{colim}^{\mathsf{PSh}}$ cho hai đối giới hạn. Theo các phần 1 và 2 và @thm:shfs-sheafification,
$$ \begin{aligned} \operatorname{colim}^{\mathsf{Sh}}_i \lim_k D(i, k) &= \mathbf{a} \operatorname{colim}^{\mathsf{PSh}}_i \lim_k D(i, k) \\ &\cong \mathbf{a} \lim_k \operatorname{colim}^{\mathsf{PSh}}_i D(i, k) \cong \lim_k \mathbf{a} \operatorname{colim}^{\mathsf{PSh}}_i D(i, k) . \end{aligned} $$
Đẳng cấu cuối cùng đúng vì $\mathbf{a}$ bảo toàn các giới hạn hữu hạn, và vế phải là $\lim_k \operatorname{colim}^{\mathsf{Sh}}_i D(i, k)$. Mỗi ánh xạ trong dãy này giao hoán với các ánh xạ đi từ $\lim_k D(i, k)$ và các ánh xạ đi tới $\operatorname{colim}_i D(i, k)$. Vậy hợp thành là ánh xạ chính tắc.
:::

::: example ex:shfs-coproduct (Một đối tích các bó)
Trên không gian rời rạc $X = \{p, q\}$, lấy hai bản sao của bó cuối $1$. Đối tích của chúng trong các tiền bó có hai phần tử tại mỗi giai đoạn, và nó là tiền bó $P$ của @ex:shfs-two-points. Vậy đối tích của chúng trong các bó là $P^{++}$, với các kích thước $(1, 2, 2, 4)$ tại $(\varnothing, \{p\}, \{q\}, X)$. @fig:shfs-colimit so sánh hai đối tích. Đối tích bó có ít phần tử hơn tại $\varnothing$, và nhiều phần tử hơn tại $X$, nơi một phần tử là một cách chọn một bản sao trên mỗi điểm.
:::

::: figure fig:shfs-colimit {fig=f10-shfs-colimit width=0.95}
Đối tích $1 \sqcup 1$ trên không gian rời rạc $\{p, q\}$. Bên trái: đối tích theo từng giai đoạn, với hai phần tử tại mỗi tập trong bốn tập mở. Bên phải: đối tích của các bó. Tại tập rỗng, hai phần tử trở thành một. Tại $X$ xuất hiện hai phần tử mới, lấy hai bản sao khác nhau trên $p$ và trên $q$. Chương trình tính cả hai cột kích thước.
:::

Bó đầu đến từ tiền bó rỗng $0$. Một phần tử của $0^+(c)$ là một lớp $[S, x]$ với một họ $x$ cho $0$, nên $S$ là rỗng. Do đó $0^+(c)$ có một phần tử nếu $\varnothing$ phủ $c$, và không có phần tử nào trong trường hợp ngược lại. Tiền bó này là một bó. Nếu $S$ phủ $c$ và có một họ tương thích trên $S$, thì $f^* \varnothing = \varnothing$ phủ nguồn của mỗi $f \in S$, nên $\varnothing$ phủ $c$ theo tính bắc cầu. Trên một không gian, bó đầu có một phần tử tại $\varnothing$ và không có phần tử nào ở nơi khác.

## Vật lũy thừa

::: proposition prop:shfs-exponential (Vật lũy thừa của các bó) {lean="none: Mathlib có điều này trong tệp Sites/CartesianClosed, và chương này không có liên kết với Lean"}
Cho $F$ là một bó và $P$ là một tiền bó trên một site $(\mathcal{C}, J)$. Khi đó vật lũy thừa $F^P$ trong $\mathsf{PSh}(\mathcal{C})$ là một bó. Vậy $\mathsf{Sh}(\mathcal{C}, J)$ là đóng Descartes, và các vật lũy thừa của nó là các vật lũy thừa của các tiền bó.
:::

::: proof
Nhắc lại $F^P(c) = \operatorname{Nat}(\mathsf{y}(c) \times P, F)$ từ @thm:mcc-presheaf-ccc. Cho $S$ phủ $c$. Theo @prop:gtop-matching-map, mỗi ánh xạ $S \to F^P$ phải mở rộng theo đúng một cách qua $S \to \mathsf{y}(c)$. Theo phép liên hợp của @thm:mcc-presheaf-ccc, tự nhiên theo biến thứ nhất, điều này nói rằng phép hợp thành với
$$ m \colon S \times P \to \mathsf{y}(c) \times P $$
là một song ánh $\operatorname{Hom}(\mathsf{y}(c) \times P, F) \to \operatorname{Hom}(S \times P, F)$.

Ánh xạ $m$ là đơn ánh tại mỗi giai đoạn. Một phần tử của $(\mathsf{y}(c) \times P)(d)$ là một cặp $(g, z)$ với $g \colon d \to c$, và $(g, z) \cdot h = (gh, z \cdot h)$ nằm trong $S \times P$ khi và chỉ khi $h \in g^* S$. Sàng này phủ $d$, nên $m$ là toàn ánh địa phương. Theo @lem:shfs-local-bijection, phép hợp thành với $m$ là một song ánh. Với các bó $G$ và $H$, song ánh $\operatorname{Hom}(H \times G, F) \cong \operatorname{Hom}(H, F^G)$ khi đó là một song ánh giữa các tập Hom của các bó, vì các tích của các bó là các tích của các tiền bó.
:::

::: check chk:shfs-structure
1. Với tôpô tầm thường, @prop:shfs-limits-colimits nói gì?
2. Giả sử mọi sàng đều phủ. Đối tích của hai bó là gì, và $F^P$ là gì?
3. Trên một không gian, cho $U$ là tập mở và khác rỗng. Đối tích bó $1 \sqcup 1$ tại $U$ có phải là tập các ánh xạ hằng địa phương $U \to \{0, 1\}$ không?
:::
