---
title: "Thương của ba mô hình"
source: content/G6-riemann-surfaces/09-uniformization/06-unfm-quotients.md
source_hash: "c73086a4"
translator: agent
reviewed_by: ""
---

Một mặt Riemann không đơn liên có một không gian phủ đơn liên, và không gian này là một trong ba mô hình. Vậy mỗi mặt Riemann là thương của $\mathbb{P}^1$, $\mathbb{C}$ hoặc $\mathbb{D}$ theo một nhóm các tự đẳng cấu.

## Phủ bởi một mô hình

::: lemma lem:unfm-cover (Các phủ của mặt Riemann) {lean="none: Mathlib có ánh xạ phủ nhưng không nâng cấu trúc đa tạp phức dọc theo chúng"}
Cho $X$ là một mặt Riemann và $\pi \colon Y \to X$ là một ánh xạ phủ với $Y$ liên thông. Khi đó $Y$ có đúng một cấu trúc phức làm cho $\pi$ chỉnh hình. Với cấu trúc đó, $Y$ là một mặt Riemann, $\pi$ song chỉnh hình địa phương, và mỗi phép nâng liên tục lên $Y$ của một ánh xạ chỉnh hình vào $X$ đều chỉnh hình.
:::

::: proof
Cho $U_1, U_2, \dots$ là đếm được các đĩa tọa độ được phủ đều phủ kín $X$, với các bản đồ $z_n$. Trên mỗi lá $V$ nằm trên $U_n$, lấy bản đồ $z_n \circ \pi$. Một phép đổi bản đồ về mặt địa phương là $z_m \circ z_n^{-1}$, nên nó chỉnh hình. Hai khẳng định cuối suy ra từ đây, vì trong các bản đồ này, $\pi$ về mặt địa phương là ánh xạ đồng nhất. Cấu trúc là duy nhất: nếu $\pi$ chỉnh hình với một cấu trúc nào đó thì nó đơn ánh địa phương, nên các ánh xạ $z_n \circ \pi$ là các bản đồ của cấu trúc này.

Hai điểm của $Y$ có ảnh khác nhau có các lân cận rời nhau, vì $X$ Hausdorff, còn hai điểm có cùng ảnh nằm trên các lá rời nhau. Còn phải tìm một cơ sở đếm được. Mỗi lá có một cơ sở như vậy, nên chỉ cần chứng minh rằng chỉ có đếm được lá. Một lá cho trước $V$ giao nhiều nhất đếm được lá nằm trên $U_m$, vì chúng cắt ra từ $V$ các tập mở rời nhau. Vậy các lá có thể đạt tới từ một lá bằng một chuỗi hữu hạn, trong đó hai lá kề nhau thì giao nhau, chỉ có đếm được. Hợp của chúng là tập mở, và hợp của các lá còn lại cũng vậy. Vì $Y$ liên thông nên không có lá nào còn lại.
:::

::: theorem thm:unfm-quotients (Mặt Riemann như các thương) {lean="none: chứng minh dùng định lý đơn trị hóa và cấu trúc được nâng lên một phủ, mà Mathlib không có"}
Cho $X$ là một mặt Riemann.

1. Có một ánh xạ phủ chỉnh hình $\pi \colon M \to X$, trong đó $M$ là một trong ba mặt $\mathbb{P}^1$, $\mathbb{C}$ và $\mathbb{D}$. Mô hình $M$ được xác định bởi $X$.
2. Cho $\Gamma$ là nhóm các tự đẳng cấu $g$ của $M$ với $\pi \circ g = \pi$. Nhóm này tác động bằng một tác động phủ, nên không có $g \neq 1$ nào trong $\Gamma$ có điểm bất động. Ánh xạ $\pi$ cho một phép đồng phôi $M/\Gamma \to X$, và $\Gamma \cong \pi_1(X)$.
3. Cho $\pi' \colon M' \to X'$ và $\Gamma'$ thuộc về một mặt Riemann thứ hai $X'$. Khi đó $X$ và $X'$ song chỉnh hình khi và chỉ khi $M = M'$ và $\Gamma' = g \Gamma g^{-1}$ với một $g \in \operatorname{Aut}(M)$ nào đó.
:::

::: proof
1. Về mặt địa phương, một mặt là một đĩa, nên $X$ có một không gian phủ đơn liên (@thm:covr-universal). Theo @lem:unfm-cover, đó là một mặt Riemann đơn liên, và theo @thm:unfm-uniformization, nó song chỉnh hình với một mô hình. Theo @thm:covr-universal, hai không gian phủ đơn liên bất kỳ của $X$ đẳng cấu với nhau. Phép đẳng cấu là một phép nâng, nên nó song chỉnh hình theo @lem:unfm-cover. Vậy $M$ được xác định.
2. Một phép biến đổi phủ là một phép nâng của $\pi$, nên nó chỉnh hình, và $\Gamma$ là nhóm biến đổi phủ. Vậy $\Gamma \cong \pi_1(X)$ theo @thm:covr-deck-group. Cho $\pi(y) = \pi(y')$. Theo @cor:covr-simply-connected-lift, có một phép nâng $g \colon M \to M$ của $\pi$ với $g(y) = y'$. Theo @prop:covr-unique-lift, phép nâng với $y' \mapsto y$ là nghịch đảo của nó. Vậy $\Gamma$ tác động bắc cầu trên mỗi thớ. Ánh xạ phủ $\pi$ mở và toàn ánh, nên nó cho một phép đồng phôi $M/\Gamma \to X$. Cho $V$ là một lá liên thông nằm trên một tập được phủ đều. Nếu $gV$ giao $V$ thì $g$ cố định một điểm của $V$, vì $\pi$ đơn ánh trên $V$, và $g = 1$ theo @prop:covr-unique-lift. Vậy tác động là một tác động phủ.
3. Cho $F \colon X \to X'$ là một ánh xạ song chỉnh hình. Theo @cor:covr-simply-connected-lift, các ánh xạ $F \circ \pi$ và $F^{-1} \circ \pi'$ có các phép nâng $g \colon M \to M'$ và $g' \colon M' \to M$ nghịch đảo của nhau, nếu ta chọn các điểm gốc tương ứng. Chúng chỉnh hình. Vậy $M = M'$, và $g$ là một tự đẳng cấu với $\pi' \circ g = F \circ \pi$. Vậy $g \Gamma g^{-1} = \Gamma'$. Ngược lại, nếu $g \Gamma g^{-1} = \Gamma'$ thì $g$ ánh xạ các quỹ đạo của $\Gamma$ lên các quỹ đạo của $\Gamma'$. Vậy nó cho một song ánh $X \to X'$, và trên các lá địa phương, ánh xạ này là $\pi' \circ g \circ \pi^{-1}$, một ánh xạ chỉnh hình, và ánh xạ ngược của nó cũng vậy.
:::

::: definition def:unfm-hyperbolic-surface (Mặt Riemann hyperbolic)
Một **mặt Riemann hyperbolic** là một mặt Riemann có không gian phủ đơn liên song chỉnh hình với $\mathbb{D}$.
:::

::: lean def:unfm-hyperbolic-surface
:::

## Danh sách

::: proposition prop:unfm-list (Danh sách các mặt Riemann) {lean="none: chứng minh dùng sự kiện mỗi mặt Riemann là thương của phủ phổ dụng của nó, điều này dựa trên định lý đơn trị hóa mà Mathlib không có"}
Cho $X$ là một mặt Riemann.

1. Nếu $X$ không hyperbolic thì nó song chỉnh hình với $\mathbb{P}^1$, với $\mathbb{C}$, với $\mathbb{C} \setminus \{ 0 \}$ hoặc với một xuyến $\mathbb{C}/\Lambda$.
2. Nếu $X$ hyperbolic và $\pi_1(X)$ abel thì $\pi_1(X)$ tầm thường hoặc là nhóm cyclic vô hạn.
3. Nếu $X$ compact có giống $g$ thì $X \cong \mathbb{P}^1$ khi $g = 0$, $X$ là một xuyến $\mathbb{C}/\Lambda$ khi $g = 1$, và $X$ hyperbolic khi $g \geq 2$.
4. Mặt $\mathbb{C} \setminus \{ 0, 1 \}$ là hyperbolic.
:::

::: proof
Ta dùng $\pi \colon M \to X$ và $\Gamma$ từ @thm:unfm-quotients.

1. Nếu $M = \mathbb{P}^1$ thì $\Gamma$ tầm thường theo @prop:unfm-models, và $X \cong \mathbb{P}^1$. Cho $M = \mathbb{C}$. Theo cùng mệnh đề đó, $\Gamma$ gồm các phép tịnh tiến $z \mapsto z + b$. Các số $b$ tạo thành một nhóm con của $\mathbb{C}$. Vì $\Gamma$ tác động bằng một tác động phủ nên không có $b \neq 0$ nào gần $0$, và nhóm con là rời rạc. Nó là $\{ 0 \}$, một nhóm $\mathbb{Z} b$, hoặc một dàn $\Lambda$ (@exr:ell-period-group). Trong trường hợp thứ nhất, $X \cong \mathbb{C}$. Trong trường hợp thứ hai, ánh xạ $z \mapsto e^{2 \pi i z / b}$ cho $X \cong \mathbb{C} \setminus \{ 0 \}$, như trong @ex:rsurf-cylinder. Trong trường hợp thứ ba, $X \cong \mathbb{C}/\Lambda$.
2. Lấy $H$ thay cho $\mathbb{D}$. Theo @prop:conf-half-plane-automorphisms, các phần tử của $\Gamma$ là $T(z) = \frac{az + b}{cz + d}$ với các hệ số thực và $ad - bc = 1$. Cho $T \in \Gamma$, $T \neq 1$. Một điểm bất động thỏa mãn $c z^2 + (d - a) z - b = 0$. Phương trình này không có nghiệm trong $H$, nên nó không có hai nghiệm liên hợp. Vậy $T$ có một hoặc hai điểm bất động trên $\mathbb{R} \cup \{ \infty \}$ và không có điểm bất động nào khác. Sau một phép liên hợp trong $\operatorname{Aut}(H)$, các điểm này là $\infty$, hoặc $0$ và $\infty$. Mỗi $S \in \Gamma$ giao hoán với $T$, nên nó hoán vị các điểm bất động của $T$.

   Nếu $T$ chỉ cố định $\infty$ thì $T(z) = z + b$ với $b \neq 0$ thực, và $S(z) = \lambda z + \mu$ với $\lambda > 0$. Từ $ST = TS$ ta được $\lambda b = b$, nên $S$ là một phép tịnh tiến thực. Nếu $T$ cố định $0$ và $\infty$ thì $T(z) = \kappa z$ với $\kappa > 0$ và $\kappa \neq 1$. Nếu $S$ đổi chỗ $0$ và $\infty$ thì nó có dạng $- \mu / z$ với $\mu > 0$ và cố định $i \sqrt{\mu}$. Vậy $S(z) = \mu z$ với $\mu > 0$. Trong cả hai trường hợp, $\Gamma$ đẳng cấu với một nhóm con của $\mathbb{R}$, qua $\mu \mapsto \log \mu$ trong trường hợp thứ hai. Nhóm con này rời rạc, vì $\Gamma$ tác động bằng một tác động phủ. Vậy nó là $\mathbb{Z} b$ (@exr:ell-period-group).
3. Nếu $g = 0$ thì $X$ đồng phôi với $S^2$, nên nó đơn liên và compact, và $X \cong \mathbb{P}^1$ theo @thm:unfm-uniformization. Nếu $g = 1$ thì $\pi_1(X) \cong \mathbb{Z}^2$ (@prop:svk-surfaces). Theo phần 2, $X$ không hyperbolic, và trong danh sách của phần 1 chỉ có xuyến có nhóm này. Nếu $g \geq 2$ thì $\pi_1(X)$ không abel (@exr:svk-genus-onto-free), nhưng mọi mặt trong phần 1 đều có nhóm abel.
4. Nhóm $\pi_1(\mathbb{C} \setminus \{ 0, 1 \})$ là nhóm tự do sinh bởi hai phần tử (@ex:svk-figure-eight), nên nó không abel. Bây giờ lập luận như trong phần 3.
:::

Vậy phần lớn các mặt Riemann là hyperbolic. @fig:unfm-quotient-list vẽ danh sách này.

::: figure fig:unfm-quotient-list {fig=g6-unfm-quotient-list width=1.0}
Các mặt Riemann, xếp theo không gian phủ đơn liên của chúng. Hàng trên: mặt cầu chỉ phủ chính nó. Hàng giữa: mặt phẳng phủ chính nó, mặt phẳng thủng và các xuyến. Hàng dưới: đĩa phủ chính nó, các hình vành khăn, và trong rất nhiều mặt khác, mặt phẳng bỏ đi hai điểm và mỗi mặt compact có giống $g \geq 2$. Ở đây vẽ giống $2$.
:::

::: example ex:unfm-running (Các mặt xuyên suốt trong danh sách)
Mặt cầu $\mathbb{P}^1$ là không gian phủ của chính nó, và một xuyến $\mathbb{C}/\Lambda$ được phủ bởi $\mathbb{C}$. Mặt của $y^2 = x^5 - 1$ có giống $2$ và đường bậc bốn Klein có giống $3$ (@prop:brc-klein-automorphisms), nên cả hai đều là $\mathbb{D}/\Gamma$. Đường cong Fermat bậc $d$ có giống $\frac{(d - 1)(d - 2)}{2}$ (@prop:brc-plane-curve-genus). Vậy nó là $\mathbb{P}^1$ khi $d = 1$ và $d = 2$, là một xuyến khi $d = 3$, và là hyperbolic khi $d \geq 4$. Định lý nói rằng có một nhóm $\Gamma$. Nó không chỉ ra các phần tử sinh. Chương 10 tìm các nhóm như vậy từ các phép lát đĩa.
:::

::: example ex:unfm-rings (Hình vành khăn)
Với $\lambda > 1$, cho $\Gamma$ là nhóm các ánh xạ $z \mapsto \lambda^n z$ của $H$. Cho $\log$ là nhánh trên $H$ với $0 < \operatorname{Im} \log z < \pi$, và đặt
$$ w = \exp \Big( \! - \frac{2 \pi i}{\log \lambda} \log z \Big) , \qquad |w| = \exp \Big( \frac{2 \pi \arg z}{\log \lambda} \Big) . $$ {#eq:unfm-ring}
Hai điểm có cùng $w$ đúng khi các lôgarit của chúng sai khác một bội của $\log \lambda$, tức là khi chúng nằm trên cùng một quỹ đạo. Vậy $H/\Gamma$ là hình vành khăn $1 < |w| < R$ với $R = e^{2 \pi^2 / \log \lambda}$. Các nhóm liên hợp có các phần tử sinh với cùng vết sai khác dấu, $\sqrt{\lambda} + 1/\sqrt{\lambda}$, nên $\lambda$ được xác định bởi $\Gamma$. Theo phần 3 của @thm:unfm-quotients, các hình vành khăn với $R$ khác nhau không song chỉnh hình với nhau. Nhóm các ánh xạ $z \mapsto z + n$ cho $w = e^{2 \pi i z}$ và đĩa thủng $0 < |w| < 1$.
:::

::: check chk:unfm-quotients
1. Mô hình nào phủ $\mathbb{C}$ bỏ đi ba điểm? Mô hình nào phủ một xuyến bỏ đi một điểm?
2. Vì sao không có mặt Riemann nào với $\pi_1(X) \cong \mathbb{Z}/2$?
3. Tìm $\lambda$ với hình vành khăn $1 < |w| < 2$.
:::
