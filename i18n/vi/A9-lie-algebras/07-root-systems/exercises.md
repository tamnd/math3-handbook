---
title: "Bài tập"
source: content/A9-lie-algebras/07-root-systems/exercises.md
source_hash: "22665c53"
translator: agent
reviewed_by: ""
---

Trừ khi bài tập nói khác đi, $\Phi$ là một hệ nghiệm trong không gian euclid $E$, và $\Delta$ là một cơ sở nghiệm của $\Phi$.

::: exercise exr:rsys-b2-axioms {level=1}
Cho $\Phi = \{\pm\varepsilon_1, \pm\varepsilon_2, \pm\varepsilon_1 \pm \varepsilon_2\}$ trong $\mathbb{R}^2$. Kiểm tra các tiên đề (R1) đến (R4) bằng tọa độ: viết ra $s_\alpha(x, y)$ cho một nghiệm của mỗi cặp $\pm\alpha$, và tìm mọi giá trị của $\langle\beta, \alpha\rangle$.
:::

::: exercise exr:rsys-g2-positive {level=1}
Lấy $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = -2\varepsilon_1 + \varepsilon_2 + \varepsilon_3$ như trong @ex:rsys-g2-coordinates.

1. Viết sáu nghiệm dương của $G_2$ bằng tọa độ và nói những nghiệm nào ngắn.
2. Tìm $\gamma$ có tổng các tọa độ bằng $0$ và $(\gamma, \alpha_1) = (\gamma, \alpha_2) = 1$. Tính chiều cao của các nghiệm dương bằng $\gamma$.
:::

::: exercise exr:rsys-b2-dual {level=1}
Cho $\Phi$ là hệ nghiệm $B_2$ của @exr:rsys-b2-axioms. Viết ra $\Phi^\vee$. Tìm một ánh xạ tuyến tính $f$ là một đẳng cấu từ $\Phi^\vee$ đến $\Phi$, và tìm ảnh của các phần tử dài và của các phần tử ngắn của $\Phi^\vee$.
:::

::: exercise exr:rsys-regular {level=1}
Cho $\gamma = (1, 3, 2)$, và cho $\Phi$ là hệ nghiệm $B_3$ trong $\mathbb{R}^3$.

1. Chứng tỏ rằng $\gamma$ chính quy, và tìm $\Phi^+(\gamma)$ và $\Delta(\gamma)$.
2. Mô tả buồng của $\gamma$ bằng ba bất đẳng thức. $B_3$ có bao nhiêu buồng?
:::

::: exercise exr:rsys-a3-d3 {level=2}
Chứng tỏ rằng $A_3$ và $D_3$ đẳng cấu. Cho một ánh xạ tuyến tính trên cơ sở nghiệm của $A_3$ và ảnh của mọi nghiệm dương.
:::

::: exercise exr:rsys-pairs {level=2}
Đây là một chứng minh thứ hai rằng $\langle\alpha, \beta\rangle\langle\beta, \alpha\rangle \in \{0, 1, 2, 3\}$. Cho $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$. Đặt $a = \langle\alpha, \beta\rangle$ và $b = \langle\beta, \alpha\rangle$.

1. Tìm ma trận của $s_\alpha s_\beta$ trên mặt phẳng của $\alpha$ và $\beta$ trong cơ sở $\alpha, \beta$, và vết của nó.
2. Chứng tỏ rằng $s_\alpha s_\beta$ là một phép quay của mặt phẳng này và không phải là ánh xạ đồng nhất. Suy ra rằng $0 \leq ab \leq 3$.
3. Tìm cấp của phép quay với mỗi giá trị của $ab$.
:::

::: exercise exr:rsys-difference {level=2}
Chứng minh phần 1 của @cor:rsys-difference mà không dùng @prop:rsys-pairs: dùng bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz) để chứng tỏ rằng $\langle\alpha, \beta\rangle < 2$ khi $\alpha$ không dài hơn $\beta$.
:::

::: exercise exr:rsys-obtuse {level=2}
1. Chứng minh @lem:rsys-obtuse cho hai phần tử của một cơ sở nghiệm mà không dùng @cor:rsys-difference: nhìn vào các hệ số của $s_\alpha(\beta)$.
2. Hai nghiệm đơn có thể tạo những góc nào?
:::

::: exercise exr:rsys-dual {level=2}
Cho $\Delta^\vee = \{\alpha^\vee : \alpha \in \Delta\}$. Chứng tỏ rằng $\Delta^\vee$ là một cơ sở nghiệm của $\Phi^\vee$. Ở bước đầu, chứng tỏ rằng một vectơ chính quy $\gamma$ của $\Phi$ cũng chính quy đối với $\Phi^\vee$, và tìm $(\Phi^\vee)^+(\gamma)$.
:::

::: exercise exr:rsys-rank-two-chambers {level=2}
Cho $R_m$ với $m \in \{2, 3, 4, 6\}$ là hệ nghiệm của @ex:rsys-four với các nghiệm $\beta_0, \dots, \beta_{2m - 1}$. Đọc các chỉ số theo modulo $2m$.

1. Chứng tỏ rằng các cơ sở nghiệm của $R_m$ là các tập $\{\beta_k, \beta_{k + m - 1}\}$ với $0 \leq k < 2m$. Góc giữa hai nghiệm đơn là bao nhiêu?
2. Suy ra một lần nữa rằng $A_2$, $B_2$ và $G_2$ có $6$, $8$ và $12$ buồng. Một nghiệm nằm trong bao nhiêu cơ sở nghiệm?
:::

::: exercise exr:rsys-compute {level=2 compute=true}
Dùng các hàm Go `Closure` và `Positive` để dựng $A_3$, $B_3$, $C_3$ và $D_4$ từ các nghiệm đơn của chúng. Kiểm tra rằng chúng có $12$, $18$, $18$ và $24$ nghiệm, và đếm các nghiệm dương theo từng chiều cao.
:::

::: exercise exr:rsys-lean {level=2 lean=true}
Chứng minh trong Lean rằng bình phương của mỗi phép phản xạ của một phép ghép cặp nghiệm là ánh xạ đồng nhất. Dùng `RootPairing.reflection_sq`.

```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (P : RootPairing ι R M N) (i : ι) :
    P.reflection i ^ 2 = 1 := by
  sorry
```
:::

::: exercise exr:rsys-rank-two {level=3}
Đây là một chứng minh thứ hai của @thm:rsys-rank-two. Cho $\Phi$ có hạng $2$ và cơ sở nghiệm $\{\alpha, \beta\}$, với $\alpha$ không dài hơn $\beta$.

1. Chứng tỏ rằng $(\langle\alpha, \beta\rangle, \langle\beta, \alpha\rangle)$ là $(0, 0)$, $(-1, -1)$, $(-1, -2)$ hoặc $(-1, -3)$.
2. Cho $\Phi'$ là một hệ nghiệm thứ hai với một cơ sở nghiệm $\{\alpha', \beta'\}$ và cùng hai số nguyên đó. Chứng tỏ rằng $\Phi$ và $\Phi'$ đẳng cấu.
3. Suy ra rằng có đúng bốn hệ nghiệm hạng $2$ sai khác đẳng cấu.
:::

::: exercise exr:rsys-base-exists {level=3}
Đây là một chứng minh thứ hai rằng các cơ sở nghiệm tồn tại. Cố định một cơ sở của $E$. Gọi $v \in E$ là dương, và viết $v > 0$, nếu $v \neq 0$ và tọa độ khác không đầu tiên của nó là một số dương. Viết $v > w$ nếu $v - w > 0$. Cho $\Phi^+$ là tập các phần tử dương của $\Phi$ theo nghĩa này. Cho $\Delta$ là tập các phần tử của $\Phi^+$ không phải là tổng của hai phần tử của $\Phi^+$.

1. Chứng tỏ rằng một tổng của các vectơ dương và một bội dương của một vectơ dương là dương, và với $v \neq w$ có đúng một trong hai điều $v > w$ và $w > v$ đúng.
2. Chứng tỏ rằng $\Delta$ là một cơ sở nghiệm của $\Phi$ với các nghiệm dương $\Phi^+$. Không dùng một vectơ chính quy.
3. Tìm $\Delta$ cho $B_n$ và cơ sở chuẩn tắc của $\mathbb{R}^n$.
:::

::: exercise exr:rsys-add-simple {level=3}
1. Cho một chứng minh thứ hai của khẳng định đầu tiên trong @prop:rsys-add-simple: nếu $\beta \in \Phi^+$ và $(\beta, \alpha) \leq 0$ với mọi $\alpha \in \Delta$, áp dụng @lem:rsys-independent cho $\Delta \cup \{\beta\}$.
2. Cho $\alpha \in \Delta$. Chứng tỏ rằng $s_\alpha$ đưa tập $\Phi^+ \setminus \{\alpha\}$ lên chính nó.
3. Cho $\sigma$ là tổng của mọi nghiệm dương. Chứng tỏ rằng $\langle\sigma, \alpha\rangle = 2$ với mọi $\alpha \in \Delta$, và kiểm tra điều này cho $G_2$.
:::

::: exercise exr:rsys-simple-irreducible {level=3}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ với một đại số con xuyến tối đại $H$, và cho $\Phi = \Phi_1 \cup \dots \cup \Phi_m$ là phân tích của hệ nghiệm của nó thành các phần bất khả quy. Cho $I_i$ là không gian sinh của mọi $t_\alpha$ và $L_\alpha$ với $\alpha \in \Phi_i$.

1. Chứng tỏ rằng $L = I_1 \oplus \dots \oplus I_m$, và mỗi $I_i$ là một iđêan.
2. Chứng tỏ rằng $I_1, \dots, I_m$ là các iđêan đơn của $L$.
3. Các iđêan đơn của một đại số nửa đơn $L$ có số chiều $11$ với $\dim H = 3$, có hệ nghiệm chứa một phần $A_2$, là gì?
:::

::: exercise exr:rsys-killing-g2 {level=4 source=killing1888b}
Bài tập này tìm các hệ nghiệm hạng $2$, trong đó có $G_2$, từ hai số nguyên và không dùng tích trong. Cho $a_{12}, a_{21} \leq 0$ là các số nguyên cùng bằng $0$ hoặc cùng khác $0$. Trên một không gian vectơ thực $V$ với cơ sở $\alpha_1, \alpha_2$ cho $S_1$ và $S_2$ là các ánh xạ tuyến tính với
$$ \begin{aligned} S_1(\alpha_1) &= -\alpha_1, & S_1(\alpha_2) &= \alpha_2 - a_{21}\alpha_1, \\ S_2(\alpha_2) &= -\alpha_2, & S_2(\alpha_1) &= \alpha_1 - a_{12}\alpha_2 . \end{aligned} $$
Cho $\Psi$ là tập mọi ảnh của $\alpha_1$ và $\alpha_2$ qua các tích của $S_1$ và $S_2$.

1. Đặt $T = S_1S_2$. Chứng tỏ rằng $\det T = 1$ và $\operatorname{tr} T = a_{12}a_{21} - 2$.
2. Chứng tỏ rằng $a_{12}a_{21} \leq 3$ nếu $\Psi$ hữu hạn.
3. Chứng tỏ rằng với $a_{12}a_{21} = 0, 1, 2, 3$ ánh xạ $T$ có cấp $2, 3, 4, 6$, và $\Psi$ hữu hạn.
4. Tìm mười hai phần tử của $\Psi$ với $a_{12} = -1$ và $a_{21} = -3$.
:::

::: exercise exr:rsys-coxeter {level=4 source=coxeter1934}
Cho $G$ là một nhóm hữu hạn các ánh xạ trực giao của mặt phẳng euclid, được sinh bởi các phép phản xạ qua các đường thẳng đi qua $0$, với ít nhất hai đường thẳng khác nhau.

1. Chứng tỏ rằng có một số nguyên $m \geq 2$ sao cho $G$ gồm $m$ phép quay theo các bội của $360^\circ/m$ và $m$ phép phản xạ. Với $m \geq 3$ chứng tỏ rằng $G$ đẳng cấu với nhóm nhị diện $D_m$ của @def:grp-dihedral.
2. Cho $u, v$ là một cơ sở của mặt phẳng, và giả sử $G$ đưa $\mathbb{Z}u + \mathbb{Z}v$ đến chính nó. Chứng tỏ rằng $m \in \{2, 3, 4, 6\}$. Vậy cấp của $G$ là $4$, $6$, $8$ hoặc $12$.
3. Chứng tỏ rằng các phép phản xạ của $A_1 \times A_1$, $A_2$, $B_2$ và $G_2$ sinh ra các nhóm có bốn cấp này, và mỗi nhóm trong số đó đưa dàn nghiệm đến chính nó.
:::
