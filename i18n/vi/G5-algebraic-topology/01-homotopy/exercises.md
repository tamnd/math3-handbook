---
title: Bài tập
source: content/G5-algebraic-topology/01-homotopy/exercises.md
source_hash: "9bb61a20"
translator: agent
reviewed_by: ""
---

::: exercise exr:htpy-letters-word {level=1}
Hãy xếp các chữ cái của từ TOPOLOGY, theo các chữ in hoa không chân của @fig:htpy-letters, vào các kiểu đồng luân. Hãy tìm hai chữ của từ này có cùng kiểu đồng luân nhưng không đồng phôi, và chứng minh rằng chúng không đồng phôi.
:::

::: exercise exr:htpy-rn-contract {level=1}
Hãy viết một đồng luân từ ánh xạ đồng nhất của $\mathbb{R}^n$ đến ánh xạ hằng tại một điểm $c$. Hãy kiểm tra rằng nó liên tục, và rằng nó giữ $c$ cố định tại mọi thời điểm.
:::

::: exercise exr:htpy-retract-closed {level=1}
Hãy chứng minh @prop:htpy-retract-closed: một co rút $A$ của một không gian Hausdorff $X$ là đóng. (Hãy chứng tỏ rằng $A = \{ x : r(x) = x \}$ và rằng phần bù là mở.) Hãy cho một ví dụ về một co rút không đóng của một không gian không Hausdorff.
:::

::: exercise exr:htpy-mobius-minus-core {level=1}
Cho $M$ là dải Möbius của @ex:htpy-mobius và $C$ là đường tròn lõi của nó. Hãy chứng tỏ rằng $M \setminus C$ có kiểu đồng luân của $S^1$. Hãy đẩy mỗi điểm ra xa lõi, lên mép của dải.
:::

::: exercise exr:htpy-lean-contractible {level=1 lean=true}
Hãy chứng minh trong Lean rằng $\mathbb{R}^n$ co rút được. Trong Mathlib, `EuclideanSpace ℝ (Fin n)` là $\mathbb{R}^n$, và `ContractibleSpace X` nói rằng $X$ có kiểu đồng luân của một điểm.

```lean
import Mathlib.Analysis.Convex.Contractible
import Mathlib.Analysis.InnerProductSpace.PiL2

example (n : ℕ) : ContractibleSpace (EuclideanSpace ℝ (Fin n)) := by
  sorry
```
:::

::: lean exr:htpy-lean-contractible
:::

::: exercise exr:htpy-punctured-explicit {level=2}
Cho $p \in \mathbb{R}^n$ và $\rho > 0$. Hãy viết một phép co rút biến dạng tường minh của $\mathbb{R}^n \setminus \{ p \}$ lên mặt cầu $|x - p| = \rho$, và kiểm tra ba điều kiện của @def:htpy-deformation-retraction.
:::

::: exercise exr:htpy-into-contractible {level=2}
Cho $Y$ co rút được. Hãy chứng tỏ rằng mỗi ánh xạ $f \colon X \to Y$ là đồng luân không, và rằng hai ánh xạ bất kỳ $X \to Y$ là đồng luân với nhau. Mỗi ánh xạ đi ra từ một không gian co rút được có đồng luân không không?
:::

::: exercise exr:htpy-contractible-id {level=2}
Hãy chứng tỏ rằng một không gian $X$ co rút được khi và chỉ khi $X$ khác rỗng và $\mathrm{id}_X$ đồng luân không. Sau đó hãy chứng tỏ rằng một không gian co rút được là liên thông đường.
:::

::: exercise exr:htpy-solid-torus {level=2}
Hãy chứng tỏ rằng xuyến đặc $S^1 \times D^2$ có một phép co rút biến dạng lên đường tròn $S^1 \times \{ 0 \}$. Sau đó hãy chứng tỏ rằng xuyến đặc trong $\mathbb{R}^3$ thu được bằng cách quay đĩa $(x - 2)^2 + z^2 \le 1$, $y = 0$, quanh trục $z$ đồng phôi với $S^1 \times D^2$.
:::

::: exercise exr:htpy-projective-minus-point {level=2}
Mặt phẳng xạ ảnh $\mathbb{R}P^2$ là đĩa $D^2$ với $x$ và $-x$ được dán với mỗi $x \in S^1$. Hãy chứng tỏ rằng $\mathbb{R}P^2$ bỏ đi lớp của tâm co rút biến dạng lên ảnh của $S^1$, và rằng ảnh này là một đường tròn.
:::

::: exercise exr:htpy-cone-cylinder {level=2}
Hãy chứng tỏ rằng trụ ánh xạ của ánh xạ từ $X$ vào một điểm đồng phôi với nón $C X$, và rằng trụ ánh xạ của $\mathrm{id}_X$ đồng phôi với $X \times I$. Hãy dùng tính chất phổ dụng của không gian thương theo cả hai chiều.
:::

::: exercise exr:htpy-core-compute {level=2 compute=true}
Hãy dùng hàm `Core` của gói Go `finitespace` trên các không gian mặt của mười phức. Năm phức đầu là một điểm, một cạnh, một đường đi qua ba đỉnh, biên của một tam giác và tam giác đó. Ba phức tiếp theo là biên của một hình vuông, hai tam giác chung một cạnh, và hai biên tam giác có một đỉnh chung. Hai phức cuối là đồ thị theta với mỗi cạnh bị cắt làm đôi và biên của một tứ diện. Hãy liệt kê số điểm của mỗi không gian mặt và của lõi của nó. Những lõi nào là một điểm, và vì sao các phức đó là những phức co rút được?
:::

::: exercise exr:htpy-mapping-cylinder-proof {level=3}
Hãy chứng minh @thm:htpy-mapping-cylinder. Hãy chứng tỏ rằng công thức của $H$ tôn trọng phép dán $[x, 1] = f(x)$, và rằng $H$ liên tục trên $M_f \times I$ theo @lem:htpy-quotient-product. Hãy kiểm tra rằng $H$ là một phép co rút biến dạng lên $Y$.
:::

::: exercise exr:htpy-disc-hep-proof {level=3}
Hãy hoàn thành chứng minh của @thm:htpy-disc-hep. Hãy chứng tỏ rằng hai công thức của $r$ trùng nhau tại nơi $|x| = 1 - t/2$, rằng $r$ ánh xạ $D^n \times I$ vào $D^n \times \{ 0 \} \cup S^{n-1} \times I$, và rằng $r$ giữ cố định các điểm của tập này. Hãy chứng tỏ thêm rằng $r(x, t)$ nằm trên đường thẳng đi qua $(0, 2)$ và $(x, t)$.
:::

::: exercise exr:htpy-comb {level=3}
Cho $P$ là không gian cái lược. Hãy chứng tỏ rằng $P$ có một phép co rút biến dạng lên mỗi điểm $(x, 0)$ của đáy. Sau đó hãy chứng tỏ rằng với $0 < y \le 1$, nó không có phép co rút biến dạng nào lên điểm $(0, y)$, như trong @prop:htpy-comb-no-retraction.
:::

::: exercise exr:htpy-triangle-boundary-core {level=3}
Cho $X$ là không gian mặt của biên của tam giác có các đỉnh $0$, $1$ và $2$. Hãy vẽ biểu đồ Hasse của nó. Hãy chứng tỏ rằng $X$ không có điểm đập nào, nên nó là lõi của chính nó và có $6$ điểm. Hãy chứng tỏ rằng $X$ không đồng phôi với đường tròn bốn điểm, và kết luận rằng hai không gian có các kiểu đồng luân khác nhau. Sau đó hãy tìm một không gian hữu hạn $8$ điểm là một không gian hữu hạn cực tiểu và là một mô hình của biên của một hình vuông.
:::

::: exercise exr:htpy-stong {level=4 source=stong1966}
Hãy chứng tỏ rằng một không gian hữu hạn cực tiểu liên thông có nhiều hơn một điểm thì có ít nhất bốn điểm. Sau đó hãy chứng tỏ rằng một không gian hữu hạn cực tiểu liên thông có đúng bốn điểm đồng phôi với đường tròn bốn điểm. (Hãy bắt đầu tại một điểm cực tiểu $x$, và xét các phần tử cực tiểu của $\hat{F}_x$.)
:::

::: exercise exr:htpy-mccord {level=4 source=mccord1966}
Cho $S$ là đường tròn bốn điểm, với $a, b < c, d$. Các xích $\{ a, c \}$, $\{ a, d \}$, $\{ b, c \}$ và $\{ b, d \}$ của nó là các cạnh của một hình vuông $Q$ với các đỉnh $a$, $c$, $b$ và $d$, theo thứ tự này. Định nghĩa $\mu \colon Q \to S$ bởi $\mu(v) = v$ tại một đỉnh, và cho $\mu(z)$ là điểm đầu mút nhỏ hơn của cạnh với một điểm $z$ bên trong một cạnh. Hãy chứng tỏ rằng $\mu$ liên tục, và rằng $\mu^{-1}(U_v)$ co rút được với mỗi điểm $v$ của $S$. McCord đã chứng minh rằng một ánh xạ có tính chất này cảm sinh các đẳng cấu trên mọi nhóm đồng luân, và rằng cùng phép dựng đó dùng được cho mọi không gian $T_0$ hữu hạn.
:::
