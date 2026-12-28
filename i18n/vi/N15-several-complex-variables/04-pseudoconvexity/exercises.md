---
title: "Bài tập"
source: content/N15-several-complex-variables/04-pseudoconvexity/exercises.md
source_hash: "23379b78"
translator: agent
reviewed_by: ""
---

::: exercise exr:plsh-four {level=1}
Những hàm nào sau đây là đa điều hòa dưới trên $\mathbb{C}^2$?

1. $\lvert \operatorname{Re}(z + iw) \rvert$
2. $(\operatorname{Re} z)^2 - (\operatorname{Re} w)^2$
3. $\exp(\lvert z \rvert^2 + \operatorname{Re} w)$
4. $\lvert 1 + z \bar w \rvert^2$
:::

::: exercise exr:plsh-product-square {level=1}
Tìm dạng Levi của $v(z, w) = \lvert zw \rvert^2$. Tại một điểm cho trước, dạng này bằng 0 với những vectơ nào? Các vectơ này liên quan thế nào đến các đường cong $zw = c$?
:::

::: exercise exr:plsh-log-one {level=1}
Chỉ ra rằng $\log(1 + \lvert z \rvert^2)$ đa điều hòa dưới ngặt trên $\mathbb{C}^n$, với dạng Levi không nhỏ hơn $\frac{\lvert w \rvert^2}{(1 + \lvert z \rvert^2)^2}$.
:::

::: exercise exr:plsh-product {level=1}
Cho $u$ và $v$ là các hàm thực thuộc lớp $C^2$ trên một tập mở trong $\mathbb{C}^n$.

1. Biểu diễn $L_{uv}$ qua $L_u$, $L_v$ và các đạo hàm cấp một.
2. Cho $n = 1$ và $z = x + iy$. Chỉ ra rằng $x^2$ và $(x - 1)^2$ điều hòa dưới, nhưng tích của chúng thì không.
3. Cho $u > 0$ và $v > 0$, và giả sử $\log u$ và $\log v$ đa điều hòa dưới. Chỉ ra rằng $uv$ đa điều hòa dưới.
:::

::: exercise exr:plsh-sum-pluriharmonic {level=2}
Cho $v, w \in \operatorname{PSH}(\Omega)$, và giả sử $v + w$ đa điều hòa. Chỉ ra rằng $v$ và $w$ đa điều hòa và thuộc lớp $C^\infty$. Dùng các hàm đã làm trơn cho khẳng định thứ hai.
:::

::: exercise exr:plsh-liouville {level=2}
Cho $v \in \operatorname{PSH}(\mathbb{C}^n)$ với $v \le M < \infty$. Chỉ ra rằng $v$ là hằng số.

1. Cho $n = 1$, cho $m$ là một số thực với $v \le m$ trên đường tròn đơn vị, và cho $R > 1$. So sánh $v$ với một hàm $\alpha + \beta \log \lvert z \rvert$ trên $1 < \lvert z \rvert < R$, rồi cho $R \to \infty$.
2. Xét $n \ge 2$ nhờ các đường thẳng qua 0.
:::

::: exercise exr:plsh-real-part {level=2}
Cho $v$ là hàm đa điều hòa trên một hình cầu tâm 0 trong $\mathbb{C}^n$. Chỉ ra rằng có một hàm chỉnh hình $f$ trên hình cầu với $v = \operatorname{Re} f$. Bắt đầu với các hàm $g_j = 2 \partial_j v$. Sau đó chỉ ra rằng hàm $\log \lvert z \rvert$ trên $\mathbb{C} \setminus \{0\}$ không phải là phần thực của một hàm chỉnh hình.
:::

::: exercise exr:plsh-minimum {level=2}
1. Chỉ ra rằng $\min(0, \operatorname{Re} z)$ không điều hòa dưới trên $\mathbb{C}$.
2. Cho $\Omega$ là tập liên thông, và cho $u_1$ và $u_2$ là các hàm đa điều hòa trên $\Omega$. Giả sử $\min(u_1, u_2)$ đa điều hòa dưới. Chỉ ra rằng $u_1 \le u_2$ trên $\Omega$ hoặc $u_2 \le u_1$ trên $\Omega$.
:::

::: exercise exr:plsh-siegel {level=2}
Cho $D = \{ (z, w) \in \mathbb{C}^2 : \operatorname{Re} w > \lvert z \rvert^2 \}$.

1. Chỉ ra rằng mỗi điểm biên của $D$ là giả lồi mạnh.
2. Hàm $-\log(\operatorname{Re} w - \lvert z \rvert^2)$ có là một hàm vét cạn của $D$ không?
3. Chỉ ra rằng $(z, w) \mapsto \bigl( \frac{2z}{w + 1} , \frac{w - 1}{w + 1} \bigr)$ là một ánh xạ song chỉnh hình từ $D$ lên $B_2$. Dùng ánh xạ này để tìm một hàm vét cạn đa điều hòa dưới ngặt của $D$.
:::

::: exercise exr:plsh-quartic {level=2}
Cho $D = \{ (z, w) \in \mathbb{C}^2 : \operatorname{Im} w > \lvert z \rvert^4 \}$.

1. Chỉ ra rằng $D$ giả lồi, và tìm mọi điểm biên không giả lồi mạnh.
2. Với mỗi điểm $p$ như vậy, tìm một đường thẳng phức chỉ cắt $\overline D$ tại điểm $p$. So sánh với @eq:plsh-kohn-nirenberg.
:::

::: exercise exr:plsh-change {level=2}
1. Cho $\rho = \lvert z \rvert^2 - 1$ là hàm xác định của mặt cầu trong $\mathbb{C}^n$, $n \ge 2$, và $\rho_A = \rho + A \rho^2$ với $A \in \mathbb{R}$. Tìm $L_{\rho_A}(p; w)$ với $\lvert p \rvert = 1$. Với những $A$ nào dạng này nhận giá trị âm? Điều gì xảy ra trên các vectơ tiếp xúc phức?
2. Cho $F \colon U \to U'$ là ánh xạ song chỉnh hình, và cho $\Omega$ và $\Omega'$ có biên thuộc lớp $C^2$ ở gần $p \in U$ và $p' = F(p)$, với $F(\Omega \cap U) = \Omega' \cap U'$. Chỉ ra rằng $\Omega$ thỏa mãn điều kiện Levi tại $p$ khi và chỉ khi $\Omega'$ thỏa mãn điều kiện đó tại $p'$. Chỉ ra kết quả tương tự cho các điểm giả lồi mạnh.
:::

::: exercise exr:plsh-convex {level=2}
Cho $\Omega \subset \mathbb{C}^n$ là tập lồi có biên thuộc lớp $C^2$, và cho $\rho$ là một hàm xác định ở gần $p \in \partial\Omega$. Với $v \in \mathbb{C}^n = \mathbb{R}^{2n}$, đặt $H(v) = \frac{d^2}{dt^2} \rho(p + tv)$ tại $t = 0$.

1. Chỉ ra rằng $H(v) \ge 0$ với mỗi vectơ tiếp xúc thực $v$ tại $p$, tức là khi $d\rho(p) v = 0$.
2. Chỉ ra rằng $L_\rho(p; w) = \frac14 \bigl( H(w) + H(iw) \bigr)$. Suy ra điều kiện Levi tại $p$ mà không dùng @thm:plsh-levi.
3. Nêu một ví dụ có $H(v) < 0$ với một vectơ tiếp xúc thực $v$ tại một điểm thỏa mãn điều kiện Levi.
:::

::: exercise exr:plsh-reinhardt {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền Reinhardt giả lồi với $0 \in \Omega$.

1. Chỉ ra rằng $\Omega$ lồi lôgarit. Dùng ánh xạ $E(\zeta) = (e^{\zeta_1}, \ldots, e^{\zeta_n})$ và @thm:plsh-tube.
2. Chỉ ra rằng $\Omega$ là miền đầy đủ. Dùng các đĩa cho các điểm có một tọa độ bằng 0. Từ @thm:dhol-reinhardt ta biết gì về $\Omega$?
:::

::: exercise exr:plsh-compute {level=2 compute=true}
Với $a > -2$, đặt $D_a = \{ (z, w) \in \mathbb{C}^2 : \lvert z \rvert^4 + \lvert w \rvert^4 + a \lvert zw \rvert^2 < 1 \}$.

1. Chỉ ra rằng $D_a$ bị chặn và có biên thuộc lớp $C^\infty$, và tìm dạng Levi của hàm xác định.
2. Với $a = 1$, $a = 0$ và $a = -\frac12$, hãy tính giá trị nhỏ nhất của dạng Levi tại các vectơ tiếp xúc phức đơn vị, trên một lưới các điểm biên. Do tính đối xứng, chỉ cần lấy $z \ge 0$ và $w \ge 0$. Giá trị nhỏ nhất đạt được ở đâu?
3. Với những $a > -2$ nào thì $D_a$ giả lồi, và với những $a$ nào thì $D_a$ giả lồi mạnh? Chứng minh câu trả lời của bạn.
:::

::: exercise exr:plsh-removable {level=3}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở, cho $g \in \mathcal{O}(\Omega)$ là hàm không đồng nhất bằng 0 trên bất kỳ thành phần nào, và đặt $E = \{ g = 0 \}$. Cho $v \in \operatorname{PSH}(\Omega \setminus E)$, và giả sử mỗi điểm của $E$ có một lân cận $N$ sao cho trên $N \setminus E$ hàm $v$ bị chặn trên. Đặt $V = v$ trên $\Omega \setminus E$, và với $a \in E$, đặt $V(a)$ là giới hạn trên của $v(z)$ khi $z \to a$ với $z \in \Omega \setminus E$.

1. Chỉ ra rằng $V \in \operatorname{PSH}(\Omega)$. Dùng các hàm $v + \frac1j \log \lvert g \rvert$ cho các điểm $a \notin E$, và một giới hạn $a_k \to a$ cho các điểm $a \in E$.
2. Chỉ ra rằng $V$ là hàm duy nhất trong $\operatorname{PSH}(\Omega)$ bằng $v$ trên $\Omega \setminus E$.
3. Chỉ ra bằng một ví dụ rằng điều kiện bị chặn trên là cần thiết.
:::

::: exercise exr:plsh-disc-boundary {level=3}
Cho $\Omega \subset \mathbb{C}^2$ có biên thuộc lớp $C^2$, và cho $\varphi \colon \Delta \to \mathbb{C}^2$ là ánh xạ chỉnh hình khác hằng số, với $\varphi(\Delta) \subset \partial\Omega$.

1. Chỉ ra rằng không có điểm nào của $\varphi(\Delta)$ là giả lồi mạnh.
2. Cho $h \in C^\infty(\mathbb{R})$ có $h(t) = 0$ với $t \le 1$, và có $h'(t) > 0$ và $h''(t) > 0$ với $t > 1$. Chỉ ra rằng $\{ (z, w) : \lvert z \rvert^2 + h(\lvert w \rvert^2) < 1 \}$ là một miền giả lồi bị chặn có biên thuộc lớp $C^\infty$, và tìm các đĩa trong biên của miền này.
:::

::: exercise exr:plsh-worm {level=4 source=krantzpeloso2007}
*Miền hình con sâu của Diederich và Fornaess.* Cho $\mu > 0$, và cho $\eta \colon \mathbb{R} \to [0, \infty)$ là một hàm chẵn, lồi, thuộc lớp $C^\infty$, có $\eta(x) = 0$ khi và chỉ khi $\lvert x \rvert \le \mu$. Đặt
$$ W = \Bigl\{ (z, w) \in \mathbb{C}^2 : w \ne 0 , \ \bigl\lvert z - e^{i \log \lvert w \rvert^2} \bigr\rvert^2 < 1 - \eta \bigl( \log \lvert w \rvert^2 \bigr) \Bigr\} . $$
Với $w$ cố định, đây là một đĩa trong mặt phẳng $z$, và tâm của đĩa quay quanh 0 khi $\lvert w \rvert$ tăng.

1. Chỉ ra rằng $W$ bị chặn và biên của $W$ thuộc lớp $C^\infty$.
2. Chỉ ra rằng $W$ giả lồi. *Gợi ý.* Ở gần một điểm biên, nhân hàm xác định với $e^{2 \arg w}$, trong đó $\arg w$ là một nhánh liên tục, và viết tích qua các hàm chỉnh hình của $z$ và $\log w^2$.
3. Chỉ ra rằng $\partial W$ chứa một hình vành khăn trong đường thẳng $z = 0$. Những điểm biên nào chắc chắn không giả lồi mạnh?
:::

::: exercise exr:plsh-lean {level=2 lean=true}
Chứng minh bằng Lean rằng $\log \lvert z \rvert$ thỏa mãn bất đẳng thức giá trị trung bình tại mỗi điểm $a \ne 0$ và với mỗi bán kính $r > 0$. Trong Mathlib, `Real.circleAverage f c R` là trung bình trên đường tròn tâm $c$ bán kính $R$. Định lý `circleAverage_log_norm_sub_const_eq_log_radius_add_posLog` là một dạng của @eq:plsh-log-mean. Sau đó giải thích vì sao giả thiết $a \ne 0$ là cần thiết trong Lean, nhưng không cần thiết trong bài của ta.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.PosLog

open Real

theorem log_norm_le_circleAverage {a : ℂ} (ha : a ≠ 0) {r : ℝ} (hr : 0 < r) :
    log ‖a‖ ≤ circleAverage (fun z => log ‖z‖) a r := by
  sorry
```
:::

## Cùng trao đổi

- Một hàm lồi của một biến thực có dây cung nằm phía trên đồ thị. Đối với một hàm điều hòa dưới, cái gì thay cho dây cung? Hãy xem lại các quy tắc của @prop:plsh-calculus. Đối với các hàm lồi, mỗi quy tắc có dạng nào, và những ánh xạ nào thay cho các ánh xạ chỉnh hình?
- Một người bạn nói: “Tính giả lồi yếu hơn tính lồi, nên điều kiện Levi là một điều kiện yếu hơn về các đạo hàm cấp hai của $\rho$.” Điều kiện Levi dùng những đạo hàm cấp hai nào, và tại những vectơ nào?
- Trong @thm:plsh-pseudoconvex, các phát biểu từ (1) đến (4) nói về một hàm, một hàm vét cạn, các tập compact và các đĩa. Bạn sẽ dùng phát biểu nào để chứng minh rằng một tập không giả lồi? Phát biểu nào cho một hợp, và phát biểu nào cho một giao?
