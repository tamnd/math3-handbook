---
title: Lời giải
source: content/G5-algebraic-topology/01-homotopy/solutions.md
source_hash: "2910c6db"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:htpy-examples
1. $H(x, t) = (1 - t) x^2$. Nó liên tục, $H_0(x) = x^2$ và $H_1(x) = 0$.
2. Trong mặt xuyến cả bốn góc là một điểm, nên $(1, 0)$, $(0, 1)$ và $(1, 1)$ được dán vào $(0, 0)$. Trong mặt phẳng xạ ảnh các góc tạo thành hai lớp: $(0, 0)$ được dán vào $(1, 1)$, và $(1, 0)$ được dán vào $(0, 1)$.
3. Không. Tập $q^{-1}(q(0))$ là $\{ 0, 1 \}$, nhưng $J(0, t) = 0$ và $J(1, t) = 1 - t$, và $q(1 - t) \ne q(0)$ với $0 < t < 1$. Vậy $q \circ J$ không hằng trên các tập $q^{-1}(y) \times \{ t \}$.
:::

::: answer chk:htpy-classes
1. Đoạn thẳng từ $z$ đến $-z$ đi qua $0$: tại $t = 1/2$ đồng luân đường thẳng cho $\tfrac12 z - \tfrac12 z = 0$, điểm này không thuộc $S^1$.
2. Một ánh xạ từ một điểm là một điểm, và một đồng luân giữa các ánh xạ như vậy là một đường đi. Vậy $[\{ * \}, Y]$ là tập các thành phần liên thông đường của $Y$. Nó có $2$ phần tử với $S^0$ và $1$ phần tử với $S^1 \vee S^1$.
3. Hạn chế của $F$ lên $S^1$ là ánh xạ hằng $1$, và đồng luân $F((1 - t) x)$ kết thúc ở ánh xạ hằng $F(0) = 0$.
:::

::: answer chk:htpy-equivalence
1. Theo @prop:htpy-composition, một tương đương đồng luân $f \colon X \to Y$ cho một song ánh $[\{ * \}, X] \to [\{ * \}, Y]$, $[x] \mapsto [f(x)]$. Tập $[\{ * \}, \{ 1 \}]$ có $1$ phần tử, còn $[\{ * \}, \mathbb{R} \setminus \{ 0 \}]$ có $2$, mỗi nửa đường thẳng một phần tử.
2. Chữ số 1 co rút được. Các chữ số 0, 6 và 9 có kiểu đồng luân của đường tròn. Chữ số 8 có kiểu đồng luân của hình số tám.
3. Đồng luân xuyên tâm $H(x, t) = (1 - t) x + t x / |x|$ của @prop:htpy-punctured-space giữ hình vành khăn trong chính nó, vì $|H(x, t)| = (1 - t)|x| + t$ nằm giữa $1$ và $|x|$. Vậy nó là một phép co rút biến dạng lên đường tròn đơn vị, và @lem:htpy-deformation-equivalence áp dụng được.
:::

::: answer chk:htpy-retraction
1. Không: $[0, 1]$ liên thông, và ảnh của một không gian liên thông qua một ánh xạ là liên thông, nhưng $\{ 0, 1 \}$ thì không. Có với $\mathbb{R} \setminus \{ \tfrac12 \}$: cho $r(x) = 0$ với $x < \tfrac12$ và $r(x) = 1$ với $x > \tfrac12$. Nó liên tục, vì cả hai nửa đường thẳng đều mở.
2. $H((z, s), t) = (z, (1 - t) s)$.
3. Cho $H((x, 1), t) = ((1 - t) x, 1)$ trên thanh ngang và cho $H$ giữ cố định mỗi điểm của thân. Hai công thức trùng nhau tại $(0, 1)$, nơi thanh ngang gặp thân, nên $H$ liên tục theo bổ đề dán. Nó bắt đầu ở ánh xạ đồng nhất, kết thúc trong thân và giữ cố định thân.
:::

::: answer chk:htpy-cylinder
1. $M_{\mathrm{id}}$ đồng phôi với $X \times I$ (@exr:htpy-cone-cylinder). Với phép nhúng điểm $0$ vào $I$, trụ ánh xạ là đoạn $\{ 0 \} \times I$ với đầu $(0, 1)$ của nó được dán vào điểm $0$ của $I$. Đó là hai đoạn thẳng nối với nhau tại một đầu, tức là lại một đoạn thẳng đóng.
2. Các điểm $(z, 1)$ với $z^2 = 1$, tức là $(1, 1)$ và $(-1, 1)$.
3. $S(I)$ đồng phôi với đĩa đóng $D^2$: nón trên $I$ là một tam giác, và hai tam giác dán dọc theo một cạnh tạo thành một hình vuông.
:::

::: answer chk:htpy-extension
1. Với $n = 1$, tại $(0, 1)$: $|x| = 0 \le \tfrac12$, nên $r = (0, 0)$. Tại $(\tfrac12, 1)$: $|x| = \tfrac12 = 1 - \tfrac12$, và cả hai công thức cho $(1, 0)$. Tại $(1, \tfrac12)$: $|x| = 1 \ge \tfrac34$, nên $r = (1, 2 - \tfrac32) = (1, \tfrac12)$, một điểm bất động.
2. Đồ thị đầy đủ trên $5$ đỉnh có $E = 10$, nên có $10 - 5 + 1 = 6$ đường tròn. Một chu trình có $n$ đỉnh có $E = n$, nên có $1$ đường tròn.
3. Thương $S^1/A$ lại là một đường tròn. Biến $S^1$ thành một đồ thị với các đầu của $A$ làm đỉnh, và $A$ cùng cung còn lại làm cạnh. Khi đó $A$ là một đồ thị con chứa mọi đỉnh, nên $(S^1, A)$ có tính chất theo @lem:htpy-graph-hep, và $A$ co rút được. Theo @thm:htpy-collapse, ánh xạ thương $S^1 \to S^1/A$ là một tương đương đồng luân.
:::

::: answer chk:htpy-finite
1. Các tập mở là các tập đóng xuống: $\varnothing$, $\{ a \}$, $\{ b \}$, $\{ a, b \}$, $\{ a, b, c \}$, $\{ a, b, d \}$ và $S$.
2. Có. Nếu $m$ là phần tử lớn nhất, thì $\mathrm{id} \le c_m$, với $c_m$ là ánh xạ hằng tại $m$. Vậy $\mathrm{id} \simeq c_m$ theo @lem:htpy-finite-order-homotopy, và không gian khác rỗng.
3. Ba cạnh $01$, $02$ và $12$. Mỗi cạnh có $012$ là điểm duy nhất ở trên nó, nên mỗi cạnh là một điểm đập trên. Một đỉnh nằm dưới hai cạnh và $012$, và hai cạnh đó không có phần tử nhỏ nhất. Điểm $012$ nằm trên sáu điểm không có phần tử lớn nhất.
:::

## Bài tập

::: solution exr:htpy-letters-word
Các chữ T, L, G và Y co rút được. Các chữ O (ba lần) và P có kiểu đồng luân của đường tròn. Vậy từ này có hai lớp: $\{ T, L, G, Y \}$ và $\{ O, P \}$. Các chữ O và P có cùng kiểu đồng luân nhưng không đồng phôi. Bỏ một điểm bất kỳ khỏi O để lại một không gian liên thông. Bỏ khỏi P điểm nơi đuôi gặp vòng để lại hai mảnh, cung mở của vòng và đuôi. Một phép đồng phôi giữ tính chất này, nên O và P không đồng phôi. Tương tự T và L không đồng phôi: một điểm của T cắt nó thành ba mảnh, và không điểm nào của L làm vậy.
:::

::: solution exr:htpy-rn-contract
Cho $H(x, t) = (1 - t) x + t c$. Mỗi tọa độ của $H$ là một đa thức theo các tọa độ của $x$ và theo $t$, nên $H$ liên tục. Khi đó $H_0 = \mathrm{id}$, $H_1$ là ánh xạ hằng $c$, và $H(c, t) = (1 - t) c + t c = c$.
:::

::: solution exr:htpy-retract-closed
Cho $r \colon X \to A$ là một phép co rút, và $i \colon A \to X$ là phép nhúng. Nếu $x \in A$, thì $r(x) = x$. Nếu $r(x) = x$, thì $x \in A$, vì $r(x) \in A$. Vậy $A = \{ x : r(x) = x \}$. Cho $x \notin A$. Khi đó $r(x) \ne x$, và vì $X$ là Hausdorff nên có các tập mở rời nhau $U \ni x$ và $V \ni r(x)$. Tập $W = U \cap (i r)^{-1}(V)$ mở và chứa $x$. Với $y \in W$, ta có $y \in U$ và $r(y) \in V$, nên $r(y) \ne y$ và $y \notin A$. Vậy phần bù của $A$ mở.

Với một không gian không Hausdorff, lấy hai điểm $a < b$ với các tập mở $\varnothing$, $\{ a \}$ và $\{ a, b \}$. Ánh xạ hằng tại $a$ liên tục, nên nó là một phép co rút lên $\{ a \}$. Nhưng $\{ a \}$ không đóng, vì $\{ b \}$ không mở.
:::

::: solution exr:htpy-mobius-minus-core
Trong hình vuông $[0, 1] \times [-1, 1]$, tập $M \setminus C$ đến từ $U = \{ (s, y) : y \ne 0 \}$. Nó mở và là hợp của các lớp, nên ánh xạ thương thu hẹp trên $U$ là một ánh xạ thương lên $M \setminus C$, như trong @ex:htpy-punctured-torus. Trên $U$ cho
$$ J((s, y), t) = \Big(s, \frac{y}{|y|} \big((1 - t) |y| + t\big)\Big) . $$
Nó di chuyển mỗi điểm dọc theo đoạn thẳng đứng của nó đến $y = 1$ hoặc $y = -1$, và nó giữ cố định các điểm với $|y| = 1$. Tọa độ thứ hai là một hàm lẻ theo $y$, nên $J((0, y), t)$ được dán với $J((1, -y), t)$. Theo @cor:htpy-quotient-homotopy, $J$ cho một phép co rút biến dạng của $M \setminus C$ lên ảnh $E$ của hai cạnh $y = \pm 1$.

Phép dán nối $(0, 1)$ với $(1, -1)$ và $(0, -1)$ với $(1, 1)$, nên hai cạnh tạo thành một đường tròn. Với $w(u) = (\cos 2 \pi u, \sin 2 \pi u)$, gửi $(s, 1)$ đến $w(s/2)$ và $(s, -1)$ đến $w((s + 1)/2)$. Phép gửi này tôn trọng phép dán, nên nó cho một song ánh liên tục $E \to S^1$, theo @thm:spq-quotient-universal và phiên bản cho tập đóng của lập luận ở trên. Không gian $E$ compact và $S^1$ là Hausdorff, nên $E \cong S^1$ theo @thm:tcpt-homeomorphism.
:::

::: solution exr:htpy-lean-contractible
Mathlib có một instance, `RealTopologicalVectorSpace.contractibleSpace`, nói rằng mỗi không gian vectơ tôpô thực là co rút được. Chứng minh của nó áp dụng `Convex.contractibleSpace` cho toàn bộ không gian. Lean tìm thấy instance này cho $\mathbb{R}^n$.

```lean
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Analysis.InnerProductSpace.PiL2

example (n : ℕ) : ContractibleSpace (EuclideanSpace ℝ (Fin n)) := by
  infer_instance
```
:::

::: solution exr:htpy-punctured-explicit
Cho
$$ H(x, t) = p + \Bigl( (1 - t) + \frac{t \rho}{|x - p|} \Bigr) (x - p) . $$
Thừa số trong ngoặc lớn là dương, nên $H(x, t) \ne p$, và $H$ liên tục trên $(\mathbb{R}^n \setminus \{ p \}) \times I$, vì $|x - p| > 0$. Ta có $H_0 = \mathrm{id}$. Điểm $H_1(x) = p + \rho (x - p)/|x - p|$ nằm trên mặt cầu. Nếu $|x - p| = \rho$, thừa số là $(1 - t) + t = 1$, nên $H(x, t) = x$ với mỗi $t$.
:::

::: solution exr:htpy-into-contractible
Cho $G$ là một đồng luân từ $\mathrm{id}_Y$ đến ánh xạ hằng tại $y_0$. Khi đó $G(f(x), t)$ là một đồng luân từ $f$ đến ánh xạ hằng tại $y_0$, nên $f$ đồng luân không. Hai ánh xạ $f, g \colon X \to Y$ đều đồng luân với cùng một ánh xạ hằng, nên $f \simeq g$ theo @thm:htpy-equivalence-relation. Có, mỗi ánh xạ $f$ từ một không gian co rút được $X$ là đồng luân không. Nếu $G$ là một đồng luân từ $\mathrm{id}_X$ đến ánh xạ hằng tại $x_0$, thì $f(G(x, t))$ là một đồng luân từ $f$ đến ánh xạ hằng tại $f(x_0)$.
:::

::: solution exr:htpy-contractible-id
Cho $X \simeq \{ * \}$ nhờ $f \colon X \to \{ * \}$ và $g \colon \{ * \} \to X$. Khi đó $X$ chứa $g(*)$, và $\mathrm{id}_X \simeq g f$, là ánh xạ hằng tại $g(*)$. Ngược lại, cho $X$ khác rỗng, và cho $\mathrm{id}_X$ đồng luân với ánh xạ hằng $c$ tại một điểm $x_0$. Cho $f$ là ánh xạ vào điểm và $g(*) = x_0$. Khi đó $f g = \mathrm{id}$ và $g f = c \simeq \mathrm{id}_X$.

Cho $H$ là một đồng luân từ $\mathrm{id}_X$ đến ánh xạ hằng tại $x_0$. Với mỗi $x$, đường đi $t \mapsto H(x, t)$ đi từ $x$ đến $x_0$. Vậy $X$ liên thông đường.
:::

::: solution exr:htpy-solid-torus
Đồng luân $H((z, w), t) = (z, (1 - t) w)$ nằm trong $S^1 \times D^2$, giữ cố định mỗi điểm $(z, 0)$, và kết thúc tại $(z, 0)$. Vậy nó là một phép co rút biến dạng lên $S^1 \times \{ 0 \}$.

Cho $\Phi((\cos \theta, \sin \theta), (u, v)) = ((2 + u) \cos \theta, (2 + u) \sin \theta, v)$. Nó liên tục, và nó ánh xạ vào hình xuyến đặc $T$, vì điểm này có khoảng cách $2 + u$ đến trục $z$ và $(2 + u - 2)^2 + v^2 \le 1$. Nghịch đảo của nó gửi $(x, y, z) \in T$ đến $((x, y)/r, (r - 2, z))$ với $r = \sqrt{x^2 + y^2} \ge 1$, ánh xạ này liên tục. Vậy $\Phi$ là một phép đồng phôi.
:::

::: solution exr:htpy-projective-minus-point
Cho $q \colon D^2 \to \mathbb{R}P^2$ là ánh xạ thương và $U = D^2 \setminus \{ 0 \}$. Tập $U$ mở trong $D^2$ và là hợp của các lớp, nên như trong @ex:htpy-punctured-torus, hạn chế của $q$ lên $U$ là một ánh xạ thương lên $\mathbb{R}P^2$ bỏ đi lớp của $0$. Đồng luân $J(x, t) = (1 - t) x + t x / |x|$ của $U$ giữ cố định mỗi điểm của $S^1$, nên $q \circ J$ hằng trên mỗi lớp $\{ x, -x \}$. Theo @cor:htpy-quotient-homotopy, nó cho một đồng luân của $q(U)$, là một phép co rút biến dạng lên $q(S^1)$.

Ảnh $q(S^1)$ là $S^1$ với $z$ và $-z$ được dán lại. Đường tròn $S^1$ đóng trong $D^2$ và là hợp của các lớp, nên tương tự, $q$ thu hẹp trên $S^1$ là một ánh xạ thương lên $q(S^1)$. Ánh xạ $z \mapsto z^2$ từ $S^1$ vào chính nó là toàn ánh và nhận cùng một giá trị đúng trên các cặp như vậy. Theo @thm:spq-quotient-universal, nó cho một song ánh liên tục từ $q(S^1)$ lên $S^1$. Không gian $q(S^1)$ compact và $S^1$ là Hausdorff, nên đây là một phép đồng phôi (@thm:tcpt-homeomorphism).
:::

::: solution exr:htpy-cone-cylinder
Cho $f$ ánh xạ $X$ vào điểm $*$. Không gian $M_f$ là $X \times I$ và $*$ với mỗi $(x, 1)$ được dán vào $*$. Ánh xạ thương $X \times I \to M_f$ hằng trên $X \times \{ 1 \}$, nên nó cho một ánh xạ $\alpha \colon C X \to M_f$ theo @thm:spq-quotient-universal. Theo chiều ngược lại, ánh xạ thương $X \times I \to C X$ và ánh xạ $* \mapsto$ đỉnh nón phù hợp với phép dán, nên chúng cho $\beta \colon M_f \to C X$. Cả $\alpha \beta$ và $\beta \alpha$ đều là ánh xạ đồng nhất trên các lớp của các điểm của $X \times I$ và của $*$, nên $\alpha$ là một phép đồng phôi.

Với $\mathrm{id}_X$, không gian $M_{\mathrm{id}}$ là $X \times I$ và $X$ với $(x, 1)$ được dán vào $x$. Ánh xạ $X \times I \to M_{\mathrm{id}}$ liên tục. Ánh xạ từ hợp rời vào $X \times I$ là ánh xạ đồng nhất trên $X \times I$ và gửi $x \in X$ đến $(x, 1)$ phù hợp với phép dán, nên nó cho một ánh xạ $M_{\mathrm{id}} \to X \times I$. Hai ánh xạ là nghịch đảo của nhau.
:::

::: solution exr:htpy-core-compute
Hàm `ExampleCore` của tệp kiểm thử in ra bảng này, từ các không gian mặt đến các lõi của chúng.

| Phức | Số điểm | Lõi |
|---|---|---|
| một điểm | 1 | 1 |
| một cạnh | 3 | 1 |
| một đường đi qua 3 đỉnh | 5 | 1 |
| biên của một tam giác | 6 | 6 |
| tam giác | 7 | 1 |
| biên của một hình vuông | 8 | 8 |
| hai tam giác chung một cạnh | 11 | 1 |
| biên của hai tam giác chung một đỉnh | 11 | 11 |
| đồ thị theta, đã chia nhỏ | 11 | 11 |
| biên của một tứ diện | 14 | 14 |

Các lõi một điểm thuộc về điểm, cạnh, đường đi, tam giác và hai tam giác chung một cạnh. Các phức này co rút được: ba phức đầu là các cây (@lem:htpy-tree), và hai phức cuối có thể vẽ thành các tập lồi trong mặt phẳng. Các phức còn lại có các kiểu đồng luân $S^1$, $S^1 \vee S^1$ và $S^2$ (@prop:htpy-graph-wedge cho các đồ thị), và các không gian mặt của chúng là lõi của chính chúng, nên các không gian mặt không co rút được theo @cor:htpy-core-unique. Định lý của McCord (@exr:htpy-mccord) giải thích vì sao hai câu trả lời khớp nhau.
:::

::: solution exr:htpy-mapping-cylinder-proof
Cho $\pi \colon (X \times I) \sqcup Y \to M_f$ là ánh xạ thương. Định nghĩa $J$ trên $((X \times I) \sqcup Y) \times I$ bởi $J((x, s), t) = \pi(x, (1 - t) s + t)$ và $J(y, t) = \pi(y)$. Nó liên tục trên mỗi mảnh trong hai mảnh. Tại một điểm được dán, $J((x, 1), t) = \pi(x, 1) = \pi(f(x)) = J(f(x), t)$. Vậy $J$ hằng trên mỗi tập $(\pi \times \mathrm{id})^{-1}(z, t)$. Ánh xạ $\pi \times \mathrm{id}$ là một ánh xạ thương theo @lem:htpy-quotient-product, nên $J$ cho một ánh xạ liên tục $H$ trên $M_f \times I$ theo @thm:spq-quotient-universal, và $H$ là công thức của định lý.

Khi đó $H_0 = \mathrm{id}$. Tiếp theo, $H_1([x, s]) = [x, 1] = f(x)$, nên $H_1$ ánh xạ $M_f$ vào $Y$. Cuối cùng $H(y, t) = y$ với mỗi $y \in Y$ và mỗi $t$. Vậy $H$ là một phép co rút biến dạng lên $Y$, và $M_f \simeq Y$ theo @lem:htpy-deformation-equivalence.
:::

::: solution exr:htpy-disc-hep-proof
Đường thẳng qua $(0, 2)$ và $(x, t)$ là tập các điểm $(\lambda x, 2 - \lambda (2 - t))$. Nó gặp đáy, nơi tọa độ cuối là $0$, tại $\lambda = 2/(2 - t)$, ở điểm $(2x/(2 - t), 0)$. Điểm này nằm trong $D^n$ khi và chỉ khi $|x| \le 1 - t/2$. Với $x \ne 0$, đường thẳng gặp mặt bên, nơi $|\lambda x| = 1$, tại $\lambda = 1/|x|$, ở điểm $(x/|x|, 2 - (2 - t)/|x|)$. Đây là hai công thức.

Tại $|x| = 1 - t/2 = (2 - t)/2$, công thức thứ nhất cho $(x/|x|, 0)$, và công thức thứ hai cho $(x/|x|, 2 - 2) = (x/|x|, 0)$. Vậy chúng trùng nhau. Hai tập của các trường hợp là đóng, và trên tập thứ hai $|x| \ge 1 - t/2 \ge \tfrac12$, nên công thức liên tục. Theo @thm:tmap-pasting, $r$ liên tục.

Trong trường hợp thứ nhất $r(x, t)$ nằm trong $D^n \times \{ 0 \}$. Trong trường hợp thứ hai, $|x| \le 1$ cho $(2 - t)/|x| \ge 2 - t \ge 1$, và $|x| \ge (2 - t)/2$ cho $(2 - t)/|x| \le 2$. Vậy tọa độ cuối nằm trong $[0, 1]$, và $r(x, t) \in S^{n-1} \times I$. Một điểm $(x, 0)$ với $|x| \le 1$ thuộc trường hợp thứ nhất, và $r(x, 0) = (x, 0)$. Một điểm $(x, t)$ với $|x| = 1$ thuộc trường hợp thứ hai, và $r(x, t) = (x, 2 - (2 - t)) = (x, t)$. Vậy $r$ là một phép co rút.
:::

::: solution exr:htpy-comb
Cho $x_0 \in [0, 1]$. Trong phép co rút điểm của $P$ ở @sec:htpy-retraction, thay nửa sau bằng $H((x, y), t) = ((2 - 2t) x + (2t - 1) x_0, 0)$ với $t \ge \tfrac12$, đồng luân này di chuyển đáy bên trong chính nó đến $(x_0, 0)$. Hai nửa trùng nhau tại $t = \tfrac12$, nên $H$ liên tục theo bổ đề dán. Nó đi từ ánh xạ đồng nhất đến ánh xạ hằng tại $(x_0, 0)$, và cả hai nửa đều giữ cố định $(x_0, 0)$.

Bây giờ cho $0 < y_0 \le 1$, $c = (0, y_0)$, và cho $H$ là một phép co rút biến dạng của $P$ lên $c$. Cho $U$ là tập các điểm của $P$ với $y > y_0/2$. Nó mở trong $P$ và chứa $c$. Tập $H^{-1}(U)$ mở và chứa $\{ c \} \times I$, nên theo @thm:tcpt-tube nó chứa $W \times I$ với một tập mở $W \ni c$. Với $n$ lớn, điểm $q = (1/n, y_0)$ nằm trong $W$, và đường đi $t \mapsto H(q, t)$ nằm trong $U$ và đi từ $q$ đến $c$. Nhưng $U$ là hợp của các đoạn $\{ 1/m \} \times (y_0/2, 1]$ và $\{ 0 \} \times (y_0/2, 1]$, và đoạn với $x = 1/n$ vừa mở vừa đóng trong $U$. Một đường đi trong $U$ bắt đầu trong đoạn đó thì ở lại trong đó, nên nó không thể đến $c$. Đây là một mâu thuẫn.
:::

::: solution exr:htpy-triangle-boundary-core
Các điểm là các đỉnh $0$, $1$, $2$ và các cạnh $01$, $02$, $12$, với một đỉnh nằm dưới một cạnh khi nó là một đầu của cạnh đó. Biểu đồ Hasse là một chu trình sáu cạnh, qua $0$, $01$, $1$, $12$, $2$, $02$ và quay về $0$, với các đỉnh ở thấp và các cạnh ở cao. Mỗi đỉnh nằm dưới hai cạnh, không có phần tử nhỏ nhất, và mỗi cạnh nằm trên hai đỉnh, không có phần tử lớn nhất. Vậy không có điểm đập nào, và $X$ là một không gian hữu hạn cực tiểu có $6$ điểm. Vậy nó là lõi của chính nó, theo định nghĩa của lõi. Một phép đồng phôi là một song ánh, nên $X$ không đồng phôi với đường tròn bốn điểm, và theo @thm:htpy-stong hai không gian này có kiểu đồng luân khác nhau. Không gian mặt của biên một hình vuông, với $4$ đỉnh và $4$ cạnh, tương tự là một chu trình $8$ điểm và không có điểm đập nào.
:::

::: solution exr:htpy-stong
Cho $X$ là một không gian hữu hạn cực tiểu liên thông có ít nhất hai điểm, và cho $x$ là một điểm cực tiểu. Nếu $\hat{F}_x$ rỗng, thì $\{ x \} = U_x$ sẽ mở, và phần bù của nó sẽ là một tập đóng xuống, nên cũng mở. Điều này không thể xảy ra, vì $X$ liên thông. Vậy $\hat{F}_x$ khác rỗng, và nó không có phần tử nhỏ nhất, vì $x$ không phải là điểm đập. Một thứ tự bộ phận hữu hạn chỉ có một phần tử cực tiểu thì phần tử đó là phần tử nhỏ nhất, nên $\hat{F}_x$ có hai phần tử cực tiểu $c \ne d$, không so sánh được với nhau. Điểm $x$ là cực đại trong $\hat{U}_c$: một điểm $z$ với $x < z < c$ sẽ nằm trong $\hat{F}_x$ dưới $c$. Vì $c$ không phải là điểm đập, $\hat{U}_c$ có một phần tử cực đại thứ hai $b \ne x$. Khi đó $b \ne d$, vì $b < c$ và $d$ không so sánh được với $c$. Vậy $x$, $b$, $c$ và $d$ là bốn điểm phân biệt.

Cho $X = \{ x, b, c, d \}$. Các điểm $x$ và $b$ không so sánh được, vì cả hai đều cực đại trong $\hat{U}_c$. Tập $\hat{U}_d$ chứa $x$ và không có phần tử lớn nhất, nên nó chứa một điểm khác. Điểm này là $b$, vì $c$ không so sánh được với $d$. Vậy thứ tự là $x, b < c, d$, không có quan hệ nào khác, và $X$ là đường tròn bốn điểm.
:::

::: solution exr:htpy-mccord
Các tập mở của $S$ được liệt kê trong lời giải của @chk:htpy-finite, và các tập $U_v$ là $\{ a \}$, $\{ b \}$, $\{ a, b, c \}$ và $\{ a, b, d \}$. Nghịch ảnh $\mu^{-1}(\{ a \})$ là $a$ cùng phần trong của các cạnh $ac$ và $ad$, một cung mở quanh $a$. Tương tự $\mu^{-1}(\{ b \})$ là một cung mở quanh $b$. Nghịch ảnh của $\{ a, b, c \}$ là $Q \setminus \{ d \}$, và nghịch ảnh của $\{ a, b, d \}$ là $Q \setminus \{ c \}$. Mỗi tập mở của $S$ là một hợp của các tập $U_v$, nên nghịch ảnh của nó mở, và $\mu$ liên tục. Một cung mở đồng phôi với một khoảng mở, và một đường tròn bỏ đi một điểm đồng phôi với một khoảng mở, nên mỗi nghịch ảnh $\mu^{-1}(U_v)$ co rút được. Trong trường hợp tổng quát, McCord dùng *phức thứ tự* của một không gian $T_0$ hữu hạn, mà các đơn hình là các xích của nó, và gửi mỗi điểm đến đỉnh nhỏ nhất của đơn hình mở chứa nó [@mccord1966].
:::
