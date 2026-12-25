---
title: "Bài tập"
source: content/G12-lie-groups/02-exponential-map/exercises.md
source_hash: "ae6807d1"
translator: agent
reviewed_by: ""
---

::: exercise exr:gexp-axb {level=1}
Cho $G$ là nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$. Tính $\exp(x, y)$ từ chuỗi lũy thừa của ma trận $\begin{pmatrix} x & y \\ 0 & 0 \end{pmatrix}$. Chứng minh rằng $\exp$ là một vi phôi từ $\mathfrak{g}$ lên $G$, và tìm một công thức đóng cho $(x, y) * (x', y')$.
:::

::: exercise exr:gexp-right-angles {level=1}
Tìm vectơ quay của $\exp\hat{\mathbf{b}} \exp\hat{\mathbf{a}}$ với $\mathbf{a} = (\frac{\pi}{2}, 0, 0)$ và $\mathbf{b} = (0, \frac{\pi}{2}, 0)$. Góc giữa phép quay này và $\exp\hat{\mathbf{a}} \exp\hat{\mathbf{b}}$ là bao nhiêu?
:::

::: exercise exr:gexp-degree-two {level=1}
Cho $X$ và $Y$ là các ma trận. Nhân các chuỗi lũy thừa của $e^X$ và $e^Y$ và thay tích vào chuỗi của lôgarit. Chứng minh rằng các số hạng bậc $2$ của $\log(e^X e^Y)$ là $\frac{1}{2}(XY - YX)$.
:::

::: exercise exr:gexp-heisenberg {level=1}
Cho $X$ và $Y$ là các ma trận $3 \times 3$ tam giác trên ngặt. Tính $e^X e^Y$ và $e^{X + Y + \frac{1}{2}[X, Y]}$, và so sánh chúng. Chứng minh rằng $\exp$ là một song ánh từ đại số Lie này lên nhóm $\mathrm{Heis}$ các ma trận tam giác trên với các số một trên đường chéo.
:::

::: exercise exr:gexp-unitary {level=2}
Chứng minh rằng $\exp$ ánh xạ $\mathfrak{u}(n)$ lên toàn bộ $U(n)$, và $\mathfrak{su}(n)$ lên toàn bộ $SU(n)$.
:::

::: exercise exr:gexp-sl2 {level=2}
Chứng minh rằng ảnh của $\exp \colon \mathfrak{sl}(2, \mathbb{R}) \to SL(2, \mathbb{R})$ là $\{ g : \operatorname{tr} g > -2 \} \cup \{-I\}$.
:::

::: exercise exr:gexp-so3-dexp {level=2}
Cho $\mathbf{a} \in \mathbb{R}^3$ với $\theta = |\mathbf{a}| > 0$. Chứng minh rằng
$$ \beta(\operatorname{ad} \hat{\mathbf{a}}) = I - \frac{1 - \cos\theta}{\theta^2} \, \hat{\mathbf{a}} + \frac{\theta - \sin\theta}{\theta^3} \, \hat{\mathbf{a}}^2 , $$
nếu $\mathfrak{so}(3)$ được viết thành $\mathbb{R}^3$. Tìm nghịch đảo dưới cùng dạng, và nói nó tồn tại với những $\theta$ nào.
:::

::: exercise exr:gexp-su2-singular {level=2}
Chứng minh rằng $\det \beta(\operatorname{ad} X) = \big( \frac{2}{\theta} \sin\frac{\theta}{2} \big)^2$ với $X \in \mathfrak{su}(2)$ có $\theta = |\mathbf{a}| > 0$ như trong @ex:gexp-su2. Tìm mọi điểm mà tại đó $\exp \colon \mathfrak{su}(2) \to SU(2)$ không phải là một vi phôi địa phương, và hạt nhân và ảnh của $d\exp_X$ ở đó. $\exp$ có là đơn ánh ở gần một điểm như vậy không?
:::

::: exercise exr:gexp-closed-rn {level=2}
Cho $H$ là một nhóm con đóng của $\mathbb{R}^n$. Tìm các vectơ độc lập tuyến tính $v_1, \dots, v_{p + q}$ với $H = \mathbb{R} v_1 + \dots + \mathbb{R} v_p + \mathbb{Z} v_{p + 1} + \dots + \mathbb{Z} v_{p + q}$.
:::

::: exercise exr:gexp-degree-four {level=2}
Tìm $Z_3 = \frac{1}{12} \big( [X, [X, Y]] + [Y, [Y, X]] \big)$ và $Z_4 = -\frac{1}{24} [Y, [X, [X, Y]]]$ từ @prop:gexp-recursion.
:::

::: exercise exr:gexp-symmetric {level=3}
Chứng minh rằng $\log\big( \exp(\frac{1}{2} X) \exp(Y) \exp(\frac{1}{2} X) \big)$ không có số hạng bậc chẵn. Tính số hạng bậc $3$.
:::

::: exercise exr:gexp-unipotent {level=3}
Cho $N$ là nhóm các ma trận thực $n \times n$ tam giác trên với các số một trên đường chéo, và $\mathfrak{n}$ là đại số Lie của nó. Chứng minh rằng $\exp \colon \mathfrak{n} \to N$ là một vi phôi, và $\exp$ và $\log$ là các ánh xạ đa thức. Suy ra rằng $\exp \mathfrak{h}$ là một nhóm con đóng với mỗi đại số con $\mathfrak{h} \subseteq \mathfrak{n}$.
:::

::: exercise exr:gexp-borel {level=3}
Cho $F \colon G \to H$ là một đồng cấu giữa các nhóm Lie, đo được Borel và không được giả thiết là liên tục. Chứng minh rằng $F$ liên tục, và do đó trơn. Trước hết lấy $G = \mathbb{R}$, và dùng sự kiện rằng với một [[borel-set|tập Borel]] $E \subset \mathbb{R}$ có độ đo Lebesgue dương, tập các hiệu $s - t$ với $s, t \in E$ chứa một khoảng quanh $0$ (@exr:omeas-steinhaus).
:::

::: exercise exr:gexp-sl2c {level=3}
Chứng minh rằng $\exp \colon \mathfrak{sl}(2, \mathbb{C}) \to SL(2, \mathbb{C})$ không phải là toàn ánh, và $\exp \colon \mathfrak{sl}(2, \mathbb{C}) \to SL(2, \mathbb{C})/\{I, -I\}$ là toàn ánh.
:::

::: exercise exr:gexp-goldberg {level=4 source=goldberg1956}
Viết $\log(e^x e^y) = \sum_w c_w w$ thành một tổng theo các từ gồm hai chữ cái không giao hoán. Cho $\gamma_1 = 1$ và $s \gamma_s(t) = \frac{d}{dt} \big( t(1 - t) \gamma_{s - 1}(t) \big)$ với $s \ge 2$. Cho $w$ gồm $m$ khối các chữ cái bằng nhau với các độ dài $s_1, \dots, s_m$, và cho $w$ bắt đầu bằng $x$. Chứng minh rằng
$$ c_w = \int_0^1 a_m(t) \, \gamma_{s_1}(t) \cdots \gamma_{s_m}(t) \, dt , \qquad a_{2k + 1} = t^k (t - 1)^k , \quad a_{2k} = -t^{k - 1} (t - 1)^k . $$
Điều gì thay đổi nếu $w$ bắt đầu bằng $y$? Tìm $c_w$ với $xy$, $xxy$, $xyx$ và $xyxy$. Gợi ý: $\log(1 + u) = \int_0^1 \frac{u}{1 + tu} \, dt$.
:::

::: exercise exr:gexp-zassenhaus {level=4 source=zassenhaus1938}
Chứng minh rằng mỗi nhóm Lie $G$ có một lân cận $U$ của $e$ với tính chất này: nếu một nhóm con rời rạc $\Gamma$ của $G$ được sinh bởi các phần tử của $U$ thì $\Gamma$ lũy linh. Gợi ý: ở gần $e$, hoán tử của hai phần tử ngắn hơn nhiều so với mỗi phần tử đó.
:::

::: exercise exr:gexp-radius {level=2 compute=true}
Cho $X = \theta\hat{\mathbf{e}}_1$ và $Y = \theta\hat{\mathbf{e}}_2$ trong $\mathfrak{so}(3)$, sao cho $e^X$ và $e^Y$ là các phép xoay quanh trục $x$ và trục $y$ với cùng một góc $\theta$. Cho $Z_n(\theta) = \theta^n Z_n(1)$ là các phần của $X * Y$. Ước lượng $\theta$ lớn nhất mà $\sum Z_n(\theta)$ hội tụ từ các số $|Z_n(1)|^{-1/n}$ đến $n = 60$. Rồi dùng @eq:gexp-quaternion cho $\theta$ phức để tìm bán kính này một cách chính xác.
:::

::: exercise exr:gexp-lean {level=2 lean=true}
Chứng minh rằng $e^{A + B} = e^A e^B$ với hai ma trận phức $n \times n$ giao hoán. Chứng minh điều đó trong Lean với Mathlib.

```lean
import Mathlib.Analysis.Normed.Algebra.MatrixExponential

open Matrix NormedSpace

theorem exp_add_of_commuting {n : Type*} [Fintype n] [DecidableEq n]
    (A B : Matrix n n ℂ) (h : A * B = B * A) :
    exp (A + B) = exp A * exp B := by
  sorry
```
:::

::: lean exr:gexp-lean
:::
