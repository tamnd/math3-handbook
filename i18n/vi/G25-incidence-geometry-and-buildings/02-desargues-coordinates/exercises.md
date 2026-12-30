---
title: "Bài tập"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/exercises.md
source_hash: "261e5934"
translator: agent
reviewed_by: ""
---

::: exercise exr:dsrg-join-quaternion {level=1}
Tìm đường thẳng của $\mathbf{P}^2(\mathbb{H})$ qua $[1 : j : 0]$ và $[0 : i : 1]$. Điểm nào trong hai điểm $[k : i : 0]$ và $[k : -i : 0]$ nằm trên đường thẳng đó?
:::

::: exercise exr:dsrg-one-plus-one {level=1}
Làm việc trong bản đồ $z = 1$ của $\mathbf{P}^2(\mathbb{F}_3)$, với trục $x$ làm $m$, đường thẳng $z = 0$ làm $l$, và $O = (0, 0)$, $I = (1, 0)$, $P = (0, 1)$. Vẽ $1 + 1$ bằng @eq:dsrg-sum, rồi cộng $1$ vào kết quả. Hãy nêu các điểm $Q$ và $S$ của cả hai hình vẽ.
:::

::: exercise exr:dsrg-gamma-five {level=1}
Cho $l$ là đường thẳng $z = 0$ của $\mathbf{P}^2(\mathbb{F}_5)$. Viết ra các phần tử của $\Gamma(C, l)$ với $C = [1 : 0 : 0]$ và với $C = [0 : 0 : 1]$. Mặt phẳng này có tất cả bao nhiêu phép cộng tuyến có tâm?
:::

::: exercise exr:dsrg-square {level=1}
Cho $F$ là một trường. Tìm ba điểm chéo của tứ đỉnh $(0, 0)$, $(1, 0)$, $(1, 1)$, $(0, 1)$ của bản đồ $z = 1$ của $\mathbf{P}^2(F)$, với $F = \mathbb{R}$, với $F = \mathbb{F}_3$ và với $F = \mathbb{F}_4$. Khi nào ba điểm này cùng nằm trên một đường thẳng?
:::

::: exercise exr:dsrg-groups {level=2}
Cho $D$ là một vành chia, và cho $C$ là một điểm và $l$ là một đường thẳng của $\mathbf{P}^2(D)$.

1. Cho $C$ nằm trên $l$. Chứng minh rằng $\Gamma(C, l)$ đẳng cấu với nhóm $D$ với phép cộng.
2. Cho $C$ không nằm trên $l$. Chứng minh rằng $\Gamma(C, l)$ đẳng cấu với nhóm $D^\times$ của các phần tử khác không với phép nhân.
:::

::: exercise exr:dsrg-quaternion-dual {level=2}
Với $q = a + bi + cj + dk$ trong $\mathbb{H}$, đặt $\bar q = a - bi - cj - dk$. Khi đó $\overline{qr} = \bar r \bar q$. Với một cột $u = (x, y, z)$ của $\mathbb{H}^3$, cho $u^*$ là hàng $(\bar x, \bar y, \bar z)$.

1. Chứng minh rằng $\mathbf{P}^2(\mathbb{H})$ đẳng cấu với mặt phẳng đối ngẫu của nó.
2. Với một điểm $[u]$, cho $\pi([u])$ là đường thẳng $u^* v = 0$. Chứng minh rằng $\pi$ là một song ánh từ các điểm tới các đường thẳng, và rằng $[v]$ nằm trên $\pi([u])$ khi và chỉ khi $[u]$ nằm trên $\pi([v])$.
3. Chứng minh rằng không điểm $[u]$ nào nằm trên đường thẳng $\pi([u])$ của nó.
:::

::: exercise exr:dsrg-dual-desargues {level=2}
Chứng minh rằng một mặt phẳng xạ ảnh là mặt phẳng Desargues khi và chỉ khi mặt phẳng đối ngẫu của nó là mặt phẳng Desargues.
:::

::: exercise exr:dsrg-flags {level=2}
Cho $D$ là một vành chia, và cho $G$ là nhóm các phép cộng tuyến của $\mathbf{P}^2(D)$.

1. Cho $P$ là một điểm trên một đường thẳng $k$, và $P'$ là một điểm trên một đường thẳng $k'$. Chứng minh rằng có một $\alpha \in G$ với $\alpha(P) = P'$ và $\alpha(k) = k'$.
2. Cho $P, Q, R, O$ là bốn điểm mà không có ba điểm nào cùng nằm trên một đường thẳng, và cho $P', Q', R', O'$ cũng là bốn điểm như vậy. Chứng minh rằng có một $\alpha \in G$ biến bốn điểm thứ nhất thành bốn điểm thứ hai, theo thứ tự này.
:::

::: exercise exr:dsrg-commute-figure {level=2}
Cho $\Pi$ là một mặt phẳng Pappus, với $m$, $l$, $O$ như trong @sec:dsrg-drawing. Vẽ tổng $S$ của $A$ và $B$ với điểm phụ $P$ và các điểm $Y$, $Q$, $Z$ của @eq:dsrg-sum. Giả sử $A$, $B$ và $S$ khác $O$, và đặt $P_2 = OZ \cap PX$.

1. Chứng minh rằng $P_2$ là một điểm phụ được phép dùng.
2. Áp dụng định lý Pappus cho bảng có các hàng $O, A, S$ và $Q, P, P_2$, và chứng minh rằng tổng của $B$ và $A$ với điểm phụ $P_2$ là $S$.
:::

::: exercise exr:dsrg-count-figures {level=2 compute=true}
Một hình Desargues là một điểm $C$ cùng với hai tam giác phối cảnh từ $C$, trong đó thứ tự của hai tam giác không quan trọng.

1. Dùng `CountDesargues` của examples/G25/desargues để đếm các hình trong các mặt phẳng cấp $2$, $3$, $4$ và $5$ trên các trường. Mọi hình đó có khép kín không?
2. Chứng minh rằng mỗi mặt phẳng cấp $n$, dù là mặt phẳng Desargues hay không, có
$$ \tfrac12 (n^2 + n + 1) \binom{n + 1}{3} n^2 (n - 1)(n - 2)(n^2 - 2n + 2) $$
hình.
:::

::: exercise exr:dsrg-third-centre {level=2}
Cho $A \ne B$ là các điểm của một đường thẳng $l$ của một mặt phẳng xạ ảnh $\Pi$. Giả sử $\Pi$ là $(A, l)$-bắc cầu và $(B, l)$-bắc cầu. Chứng minh rằng $\Pi$ là $(C, l)$-bắc cầu với mỗi điểm $C$ của $l$.
:::

::: exercise exr:dsrg-unit-coordinates {level=2}
Chuẩn của $q = a + bi + cj + dk$ là $|q| = \sqrt{a^2 + b^2 + c^2 + d^2}$, và $|qr| = |q| |r|$. Một cột đơn vị là một $(x, y, z) \in \mathbb{H}^3$ với $|x|^2 + |y|^2 + |z|^2 = 1$.

1. Chứng minh rằng mỗi điểm của $\mathbf{P}^2(\mathbb{H})$ là $[u]$ với một cột đơn vị $u$ nào đó, và rằng hai cột đơn vị $u$ và $v$ cho cùng một điểm khi và chỉ khi $v = u \lambda$ với $|\lambda| = 1$.
2. Tìm một cột đơn vị cho $[1 : i : 0]$ mà không có phần tử thực nào ngoài $0$.
3. Cho $q \ne 0$. Chứng minh rằng $[v] \mapsto [qv]$ là một phép cộng tuyến, và rằng nó cố định $[1 : i : 0]$ khi và chỉ khi $qi = iq$. Với những $q$ nào thì nó là ánh xạ đồng nhất?
:::

::: exercise exr:dsrg-abelian-homologies {level=2}
Cho $\Pi$ là một mặt phẳng Desargues, và cho $O$ là một điểm không nằm trên đường thẳng $l$. Chứng minh rằng $\Pi$ là mặt phẳng Pappus khi và chỉ khi nhóm $\Gamma(O, l)$ là nhóm abel.
:::

::: exercise exr:dsrg-lean-quaternions {level=2 lean=true}
Mathlib viết các quaternion trên $\mathbb{R}$ là `Quaternion ℝ`. Phần tử `⟨a, b, c, d⟩` là $a + bi + cj + dk$. Hãy chứng minh trong Lean rằng có hai quaternion không giao hoán. Khi đó, theo @thm:rpp-pappus-commutative, định lý Pappus không đúng trong $\mathbf{P}^2(\mathbb{H})$.

```lean
import Mathlib

theorem quaternions_not_commutative :
    ∃ a b : Quaternion ℝ, a * b ≠ b * a := by
  sorry
```

Hai quaternion bằng nhau khi và chỉ khi bốn hệ số của chúng bằng nhau. Bổ đề `Quaternion.imK_mul` cho hệ số của $k$ trong một tích.
:::

::: exercise exr:dsrg-prime-power {level=3}
Cho $\Pi$ là một mặt phẳng cấp hữu hạn $n$ và là $(C, l)$-bắc cầu với mỗi điểm $C$ của một đường thẳng $l$. Chứng minh rằng $n$ là một lũy thừa của số nguyên tố. Không dùng hạt nhân $K$.
:::

::: exercise exr:dsrg-converse {level=3}
Cho $\Pi$ là một mặt phẳng Desargues. Cho $PQR$ và $P'Q'R'$ là hai tam giác với $P \ne P'$, $Q \ne Q'$, $R \ne R'$, và giả sử các cạnh của chúng thỏa mãn $PQ \ne P'Q'$, $PR \ne P'R'$ và $QR \ne Q'R'$. Giả sử rằng các điểm $X$, $Y$, $Z$ của @eq:dsrg-meets khác nhau và cùng nằm trên một đường thẳng $l$, và rằng không đỉnh nào nằm trên $l$. Chứng minh rằng $PP'$, $QQ'$ và $RR'$ cùng đi qua một điểm. Dùng định lý Desargues cho các tam giác $P P' Y$ và $Q Q' Z$.
:::

::: exercise exr:dsrg-order-four {level=3}
Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $4$ bất kỳ, và cho $A, B, C, D$ là một tứ đỉnh của $\Pi$.

1. Chứng minh rằng có đúng hai điểm $U$ và $V$ của $\Pi$ không nằm trên đường thẳng nào trong sáu đường thẳng nối hai trong bốn điểm đó.
2. Chứng minh rằng đường thẳng $UV$ chứa ba điểm chéo.
3. Chứng minh rằng không có ba điểm nào trong sáu điểm $A, B, C, D, U, V$ cùng nằm trên một đường thẳng.
:::

::: exercise exr:dsrg-both-kinds {level=3}
Cho $X$ là mặt phẳng Fano cùng với một điểm thứ tám $E$ không nằm trên đường thẳng nào của $X$. Cho $\Pi = F(X)$ là bổ sung tự do.

1. Chứng minh rằng $\Pi$ là một mặt phẳng xạ ảnh, và rằng $\Pi$ có một tứ đỉnh có ba điểm chéo cùng nằm trên một đường thẳng.
2. Cho $A, B, C$ là các điểm của mặt phẳng Fano không cùng nằm trên một đường thẳng. Chứng minh rằng $A, B, C, E$ là một tứ đỉnh của $\Pi$, và rằng các điểm chéo của nó không cùng nằm trên một đường thẳng.
3. Suy ra rằng $\Pi$ không phải là mặt phẳng Desargues.
:::

## Cùng trao đổi

- Một người bạn nói rằng số có trước, và điểm là cặp số. @thm:dsrg-coordinates nói gì với điều này? Những bước nào trong chứng minh định lý này dùng một phép chọn, và những bước nào không dùng?
- Định lý Desargues có một chứng minh trong không gian mà không cần tọa độ, nhưng trong một mặt phẳng, định lý này có thể sai. Vậy vì sao việc đòi hỏi định lý này làm một tiên đề của mặt phẳng là tự nhiên?
- Trong một mặt phẳng hữu hạn, Desargues kéo theo Pappus, và chứng minh của ta đi qua định lý Wedderburn. Bạn sẽ thử cách nào nếu bạn muốn một chứng minh chỉ dùng điểm và đường thẳng?
- *Dạy lại cho người khác.* Vẽ một đường thẳng với các điểm $0$ và $1$ trên một tấm bảng, và để hai người nghe cộng $2$ và $3$ với các điểm phụ khác nhau. Rồi vẽ các đường gãy của mặt phẳng Moulton và để họ cộng $2$ và $-1$.
- Dự án: Viết một chương trình tìm các hình Pappus trong mặt phẳng trên $\mathbb{H}$ với các điểm có tọa độ nguyên nhỏ, và đếm xem có bao nhiêu hình trong số đó khép kín.
