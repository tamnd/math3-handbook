---
title: Trụ, nón và phép treo
source: content/G5-algebraic-topology/01-homotopy/05-htpy-cylinder.md
source_hash: "2776b223"
translator: agent
reviewed_by: ""
---

Ba phép dán của G1 dựng các không gian mới từ một không gian $X$ và đoạn đơn vị. Trụ ánh xạ biến mọi ánh xạ thành một phép bao hàm, sai khác tương đương đồng luân. Nón luôn co rút được. Phép treo nâng số chiều của một mặt cầu lên một.

## Trụ ánh xạ

::: definition def:htpy-mapping-cylinder (Trụ ánh xạ) {lean="none: Mathlib không có trụ ánh xạ"}
Cho $f \colon X \to Y$ là một ánh xạ. **Trụ ánh xạ** $M_f$ là không gian dán $(X \times I) \cup_g Y$ của @def:spq-adjunction, với tập đóng $X \times \{ 1 \}$ được gắn vào $Y$ bởi $g(x, 1) = f(x)$.
:::

Vậy $M_f$ là hình trụ $X \times I$ với mặt trên $X \times \{ 1 \}$ được dán vào $Y$ dọc theo $f$. Ta viết $[x, s]$ cho điểm của $(x, s)$, để $[x, 1] = f(x)$. Mặt đáy $X \times \{ 0 \}$ cho một bản sao của $X$ trong $M_f$, qua ánh xạ $j(x) = [x, 0]$. @fig:htpy-mapping-cylinder cho thấy trụ ánh xạ của ánh xạ $z \mapsto z^2$ của đường tròn: mỗi đoạn thẳng đứng trên $z$ kết thúc tại điểm $z^2$ của đường tròn trên cùng. Vậy mỗi điểm của đường tròn trên cùng được hai đoạn gặp.

::: theorem thm:htpy-mapping-cylinder (Trụ ánh xạ co rút về đích của nó) {lean="none: phát biểu dùng trụ ánh xạ, mà Mathlib không có"}
Cho $f \colon X \to Y$ là một ánh xạ. Khi đó $Y$ là một co rút biến dạng của $M_f$, qua đồng luân
$$ H([x, s], t) = [x, (1 - t) s + t] , \qquad H(y, t) = y . $$
Vậy $M_f \simeq Y$.
:::

::: proof
Mỗi điểm $[x, s]$ trượt lên dọc theo đoạn của nó đến mặt trên, nơi nó gặp $Y$ tại $f(x)$, và các điểm của $Y$ giữ cố định. @exr:htpy-mapping-cylinder-proof yêu cầu bạn kiểm tra rằng $H$ được định nghĩa tốt và liên tục; @lem:htpy-quotient-product là bước chính. Khi đó @lem:htpy-deformation-equivalence cho $M_f \simeq Y$.
:::

Phép co rút $r = H_1$ gửi $[x, s]$ thành $f(x)$, nên $r j = f$. Do đó mỗi ánh xạ $f$ là hợp của ánh xạ $j$, đặt $X$ vào $M_f$ làm mặt đáy, và tương đương đồng luân $r$. Sai khác tương đương đồng luân, mọi ánh xạ đều là phép bao hàm của một không gian con.

::: figure fig:htpy-mapping-cylinder {fig=g5-htpy-mapping-cylinder width=0.8}
Một hình vẽ sơ đồ của trụ ánh xạ của $f(z) = z^2$ trên đường tròn. Đường tròn dưới cùng là $X$, đường tròn trên cùng là $Y$, và đoạn trên điểm có góc $\theta$ của $X$ kết thúc tại điểm có góc $2\theta$ của $Y$. Mười sáu đoạn được vẽ; các đoạn trên $z$ và $-z$ kết thúc tại cùng một điểm. Các mũi tên cho thấy phép co rút biến dạng lên $Y$.
:::

## Nón

**Nón trên một không gian** $X$ là $C X = (X \times I) / (X \times \{ 1 \})$, như trong G1 sau @def:spq-adjunction. Lớp của $X \times \{ 1 \}$ là đỉnh của nó. Nón là trụ ánh xạ của ánh xạ từ $X$ vào một điểm (@exr:htpy-cone-cylinder). Ánh xạ $(p, t) \mapsto (1 - t) p$ cho một song ánh liên tục $C S^n \to D^{n+1}$ từ một không gian compact vào một không gian Hausdorff, nên $C S^n \cong D^{n+1}$ theo @thm:tcpt-homeomorphism. Với $n = 1$, đây là @exr:spq-cone-suspension.

::: proposition prop:htpy-cone-contractible (Các nón co rút được) {lean="none: Mathlib không có nón trên một không gian"}
Với mỗi không gian $X$, nón $C X$ có một phép co rút biến dạng lên đỉnh của nó. Vậy $C X$ co rút được.
:::

::: proof
Đồng luân $J((x, s), t) = (x, (1 - t) s + t)$, tiếp theo là ánh xạ thương lên $C X$, là hằng trên $X \times \{ 1 \}$ với mỗi $t$. Vậy nó cho một đồng luân $H$ trên $C X$ theo @cor:htpy-quotient-homotopy. Nó đi từ ánh xạ đồng nhất đến ánh xạ hằng tại đỉnh, và nó giữ đỉnh cố định.
:::

Bản thân không gian $X$ không nhất thiết co rút được: $C S^1$ co rút được còn $S^1$ thì không. Nón cũng cho một phép thử mở rộng @prop:htpy-nullhomotopic-extends cho mọi không gian. Một ánh xạ $f \colon X \to Y$ đồng luân không khi và chỉ khi nó mở rộng được lên $C X$, với $X$ là mặt đáy $X \times \{ 0 \}$. Nếu $H$ là một đồng luân từ $f$ đến một ánh xạ hằng, thì $H$ là hằng trên $X \times \{ 1 \}$ và cho một ánh xạ trên $C X$, theo @thm:spq-quotient-universal. Ngược lại, một mở rộng $F$ cho đồng luân $H(x, t) = F([x, t])$.

## Phép treo

**Phép treo của một không gian** $X$ là không gian $S X$ thu được từ $X \times [-1, 1]$ bằng cách co $X \times \{ 1 \}$ thành một điểm và $X \times \{ -1 \}$ thành một điểm khác. Nó là hai nón trên $X$ được dán dọc theo mặt đáy của chúng (@fig:htpy-cone-suspension).

::: proposition prop:htpy-suspension-sphere (Phép treo của các mặt cầu) {lean="none: Mathlib không có phép treo của một không gian"}
Với $n \ge 0$, phép treo $S(S^n)$ đồng phôi với $S^{n+1}$.
:::

::: proof
Cho $g \colon S^n \times [-1, 1] \to S^{n+1} \subseteq \mathbb{R}^{n+1} \times \mathbb{R}$ là
$$ g(p, t) = \bigl( \sqrt{1 - t^2} \, p, \, t \bigr) . $$
Nó liên tục, và $|g(p, t)|^2 = (1 - t^2) + t^2 = 1$. Nó toàn ánh: một điểm $(u, t)$ của $S^{n+1}$ với $|t| < 1$ là $g(u / |u|, t)$, và các cực $(0, \pm 1)$ là $g(p, \pm 1)$. Nó gửi $S^n \times \{ 1 \}$ thành cực bắc và $S^n \times \{ -1 \}$ thành cực nam, và nó đơn ánh trên các điểm còn lại. Vậy theo @thm:spq-quotient-universal nó cho một song ánh liên tục từ $S(S^n)$ lên $S^{n+1}$. Phép treo compact, vì là ảnh của một không gian compact, và $S^{n+1}$ là Hausdorff, nên song ánh là một phép đồng phôi (@thm:tcpt-homeomorphism).
:::

Với $n = 0$, phép treo của hai điểm $S^0$ là hai đoạn thẳng nối với nhau ở cả hai đầu, một đường tròn. Với $n = 1$, phép treo của đường tròn là mặt cầu $S^2$, với các đường tròn $S^1 \times \{ t \}$ là các vĩ tuyến của nó.

::: figure fig:htpy-cone-suspension {fig=g5-htpy-cone-suspension width=0.9}
(a) Nón trên một đường tròn: các đường tròn $S^1 \times \{ t \}$ co lại về đỉnh khi $t$ tăng từ $0$ đến $1$. (b) Phép treo của một đường tròn: các đường tròn $S^1 \times \{ t \}$ với $t$ từ $-1$ đến $1$, có bán kính $\sqrt{1 - t^2}$, tạo thành mặt cầu $S^2$, theo @prop:htpy-suspension-sphere.
:::

## Hai co rút của một không gian

::: proposition prop:htpy-common-retract (Hai co rút biến dạng của một không gian)
Nếu $A$ và $B$ đều là các co rút biến dạng của một không gian $Z$, thì $A$ và $B$ có cùng kiểu đồng luân.
:::

::: proof
Theo @lem:htpy-deformation-equivalence, các phép bao hàm của $A$ và của $B$ vào $Z$ là các tương đương đồng luân. Vậy $A \simeq Z$ và $Z \simeq B$, và $A \simeq B$ vì $\simeq$ là một quan hệ tương đương trên các không gian (@sec:htpy-equivalence).
:::

::: lean prop:htpy-common-retract
:::

Chẳng hạn, hình vành khăn đóng $1 \le |x| \le 2$ có các phép co rút biến dạng lên đường tròn trong và lên đường tròn ngoài của nó, qua chuyển động theo tia của @prop:htpy-punctured-space. Một ví dụ ít hiển nhiên hơn là trụ ánh xạ $M_\varphi$ của phép co $\varphi \colon \Theta \to S^1 \vee S^1$ của @prop:htpy-theta. Nó co rút biến dạng lên $S^1 \vee S^1$ theo @thm:htpy-mapping-cylinder, và lên đồ thị theta theo @prop:htpy-hep-retract ở dưới. Chiều ngược lại của @prop:htpy-common-retract cũng đúng, và @sec:htpy-extension phát biểu nó: hai không gian cùng kiểu đồng luân là các co rút biến dạng của một không gian.

::: check chk:htpy-cylinder
1. Trụ ánh xạ của ánh xạ đồng nhất của $X$ là gì? Của phép bao hàm một điểm vào $I$ là gì?
2. Trong trụ ánh xạ của $z \mapsto z^2$, những điểm nào của $X \times I$ được dán vào điểm $1$ của $Y$?
3. Phép treo của đoạn $I$ là gì, sai khác đồng phôi?
:::
