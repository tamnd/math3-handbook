---
title: "Lời giải"
source: content/A9-lie-algebras/07-root-systems/solutions.md
source_hash: "edc40ec9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsys-opening
1. Gương của $\varepsilon_1$ đổi dấu tọa độ thứ nhất, nên $\beta$ đi đến $-\varepsilon_1 + \varepsilon_2$. Gương của $\beta$ đưa $\varepsilon_1$ đến $\varepsilon_1 - (\varepsilon_1 + \varepsilon_2) = -\varepsilon_2$.
2. Với $A_2$ không có nghiệm nào: các góc giữa các nghiệm là bội của $60^\circ$, nên không nghiệm nào trực giao với một nghiệm. Với $B_2$ là mọi nghiệm: mỗi nghiệm trực giao với một nghiệm khác có cùng độ dài.
3. Đi $2\cos45^\circ = \sqrt2$ lần. Đây không phải là một số nguyên.
:::

::: answer chk:rsys-axioms
1. Tập thứ nhất thỏa mãn mọi tiên đề trừ (R2). Trong tập thứ hai (R1) và (R2) đúng. (R4) đúng: với $\alpha = \tfrac12(\varepsilon_1 + \varepsilon_2)$ ta có $\langle\varepsilon_i, \alpha\rangle = 2$ và $\langle\alpha, \varepsilon_i\rangle = 1$. (R3) sai, vì $s_{\varepsilon_1}(\alpha) = \tfrac12(-\varepsilon_1 + \varepsilon_2)$ không thuộc tập này.
2. Có. Cả sáu nghiệm có cùng độ dài, và $f$ đưa nghiệm đến nghiệm. Vậy $(f(\beta), f(\alpha)) = \tfrac12\langle\beta, \alpha\rangle(\alpha, \alpha) = (\beta, \alpha)$ với mọi nghiệm $\alpha, \beta$. Các nghiệm sinh ra mặt phẳng, nên $f$ giữ nguyên tích trong.
3. $\alpha^\vee = 2\alpha/2 = \alpha$, nên $\Phi^\vee = \Phi$.
:::

::: answer chk:rsys-pairs
1. $s_\alpha(\beta) = \beta - 3\alpha$ là một nghiệm, và dây của $\beta$ dọc theo $\alpha$ không có chỗ trống. Vậy $\beta - \alpha$, $\beta - 2\alpha$ và $\beta - 3\alpha$ là nghiệm. Nghiệm thứ tư là $\alpha - \beta$.
2. Không. Nếu góc khác $90^\circ$, bình phương tỉ số của các độ dài là $1$, $2$ hoặc $3$, chứ không phải $5$. Với các nghiệm đối nhau nó là $1$.
3. Dây của $\beta$ dọc theo $\alpha$ có $r = 0$ và $q \geq 1$, vì $\beta - \alpha \notin \Phi$. (Ở đây $\beta \neq \pm\alpha$, vì $2\alpha$ và $0$ không phải là nghiệm.) Vậy $\langle\beta, \alpha\rangle = -q < 0$, và dấu là âm.
:::

::: answer chk:rsys-rank-two
1. $B_2$. Các góc trong các hệ khác là bội của $90^\circ$, $60^\circ$ hoặc $30^\circ$.
2. Trong $A_1 \times A_1$, $B_2$ và $G_2$. Trong $A_2$ không có.
3. Số chiều là $2 + \lvert\Phi\rvert$, nên nó là $6$, $8$, $10$ hoặc $14$.
:::

::: answer chk:rsys-bases
1. Một cơ sở nghiệm có hai nghiệm tạo một góc tù hoặc góc vuông và không đối nhau, nên góc là $120^\circ$. Các nghiệm tạo góc này với $\alpha$ là $\beta$ và $-(\alpha + \beta)$. Cả $\{\alpha, \beta\}$ và $\{\alpha, -\alpha - \beta\}$ là cơ sở nghiệm. Với cơ sở nghiệm thứ hai, $-\beta = \alpha + (-\alpha - \beta)$ là nghiệm dương thứ ba.
2. Nó không chính quy đối với $B_2$, vì nó trực giao với $\varepsilon_1 - \varepsilon_2$. Nó chính quy đối với $A_1 \times A_1$, vì $(\gamma, \pm\varepsilon_i) = \pm1$.
3. $-\Delta$ là một cơ sở của $E$. Đối với $-\Delta$ các hệ số của một nghiệm đổi dấu, nên chúng vẫn đều $\geq 0$ hoặc đều $\leq 0$. Các nghiệm dương của $-\Delta$ là các phần tử của $\Phi^-$.
:::

::: answer chk:rsys-chambers
1. $v_1 > v_2 > 0$. Đây là hình quạt $45^\circ$ giữa phần dương của trục thứ nhất và đường chéo.
2. $-\Delta$: với $\gamma \in C(\Delta)$ buồng đối diện chứa $-\gamma$, và $(-\gamma, -\alpha) > 0$ với $\alpha \in \Delta$.
3. Hai. Gương của $\pm\alpha$ là điểm $0$ của đường thẳng $E$, và nó để lại hai nửa đường thẳng.
:::

::: answer chk:rsys-heights
1. $A_2$: $\alpha_1$ và $\alpha_2$ có chiều cao $1$, $\alpha_1 + \alpha_2$ có chiều cao $2$. $B_2$ với nghiệm ngắn $\alpha_2$: $\alpha_1$ và $\alpha_2$ có chiều cao $1$, $\alpha_1 + \alpha_2$ có chiều cao $2$ và $\alpha_1 + 2\alpha_2$ có chiều cao $3$.
2. $\varepsilon_i - \varepsilon_j = \alpha_i + \alpha_{i+1} + \dots + \alpha_{j-1}$ có chiều cao $j - i$.
3. Nó thuộc $Q$, vì các hệ số của nó là số nguyên. Nó không phải là một nghiệm, theo (R2), vì $\alpha_1 + \alpha_2$ là một nghiệm.
:::

::: answer chk:rsys-irreducible
1. Hạng là $2 + 2 = 4$, và có $6 + 8 = 14$ nghiệm. Một vectơ $v = v_1 + v_2$ chính quy khi và chỉ khi $v_1$ và $v_2$ chính quy đối với hai phần, và các dấu của hai phần độc lập với nhau. Vậy có $6 \cdot 8 = 48$ buồng.
2. Không trong hạng $2$, theo @thm:rsys-rank-two. Trong hạng $3$ hợp trực giao của $A_1$ và $B_2$ có $2 + 8 = 10$ nghiệm.
3. Hạng của $\Phi$ là $1$, nên $\Phi = \{\alpha, -\alpha\}$. Hai nghiệm này không trực giao, nên $\Phi$ bất khả quy, và $L$ là đơn theo @thm:rsys-simple-irreducible.
:::

::: answer chk:rsys-classical
1. Chúng là $\varepsilon_1, \varepsilon_2, \varepsilon_3$ và $\varepsilon_i \pm \varepsilon_j$ với $i < j$, tất cả là chín. Với $\varepsilon_1 = \alpha_1 + \alpha_2 + \alpha_3$ và $\varepsilon_2 = \alpha_2 + \alpha_3$ ta được $\varepsilon_1 + \varepsilon_2 = \alpha_1 + 2\alpha_2 + 2\alpha_3$, có chiều cao $5$.
2. $B_4$ và $C_4$ có $32$ nghiệm, và $D_4$ có $24$. Các nghiệm dài của $C_4$ là $8$ vectơ $\pm2\varepsilon_i$.
3. $\varepsilon_1$ thuộc $B_n$ và không thuộc $B_n^\vee = C_n$. Với câu hỏi thứ hai, đếm các nghiệm $\alpha$ mà có một nghiệm $\beta \neq \pm\alpha$ với $\langle\beta, \alpha\rangle = \pm2$. Một đẳng cấu giữ nguyên số này. Theo @prop:rsys-pairs một $\alpha$ như vậy ngắn hơn $\beta$, nên nó là một nghiệm ngắn, và mọi nghiệm ngắn đều thuộc loại này. $B_3$ có $6$ nghiệm ngắn và $C_3$ có $12$.
:::

## Lời giải

::: solution exr:rsys-b2-axioms
Tập này có $8$ phần tử, nó chứa cơ sở $\varepsilon_1, \varepsilon_2$, và nó không chứa $0$. Đây là (R1). Các bội $c\alpha$ của một nghiệm lại phải có các tọa độ thuộc $\{0, 1, -1\}$, nên $c = \pm1$. Đây là (R2). Các phép phản xạ là

| $\alpha$ | $s_\alpha(x, y)$ | $\langle(x, y), \alpha\rangle$ |
| --- | --- | --- |
| $\varepsilon_1$ | $(-x, y)$ | $2x$ |
| $\varepsilon_2$ | $(x, -y)$ | $2y$ |
| $\varepsilon_1 + \varepsilon_2$ | $(-y, -x)$ | $x + y$ |
| $\varepsilon_1 - \varepsilon_2$ | $(y, x)$ | $x - y$ |

$\Phi$ gồm các vectơ khác không có các tọa độ thuộc $\{0, 1, -1\}$. Mỗi $s_\alpha$ đổi dấu hoặc đổi chỗ các tọa độ, nên nó đưa $\Phi$ đến chính nó. Đây là (R3). Cột cuối có các giá trị nguyên trên $\Phi$, nên (R4) đúng. Các giá trị là $0, \pm2$ với $\alpha$ ngắn, và $0, \pm1, \pm2$ với $\alpha$ dài.
:::

::: solution exr:rsys-g2-positive
1. Các nghiệm dương nằm trong bảng. Các nghiệm ngắn có $(\beta, \beta) = 2$, và các nghiệm dài có $(\beta, \beta) = 6$.

| Nghiệm | Tọa độ | Độ dài | $(\beta, \gamma)$ |
| --- | --- | --- | --- |
| $\alpha_1$ | $(1, -1, 0)$ | ngắn | $1$ |
| $\alpha_2$ | $(-2, 1, 1)$ | dài | $1$ |
| $\alpha_1 + \alpha_2$ | $(-1, 0, 1)$ | ngắn | $2$ |
| $2\alpha_1 + \alpha_2$ | $(0, -1, 1)$ | ngắn | $3$ |
| $3\alpha_1 + \alpha_2$ | $(1, -2, 1)$ | dài | $4$ |
| $3\alpha_1 + 2\alpha_2$ | $(-1, -1, 2)$ | dài | $5$ |

2. Cho $\gamma = (x, y, z)$. Từ $x + y + z = 0$ điều kiện thứ hai là $-3x = 1$, nên $x = -\tfrac13$. Điều kiện thứ nhất cho $y = -\tfrac43$, và do đó $z = \tfrac53$. Vì $(\gamma, \alpha_i) = 1$, số $(\beta, \gamma)$ là tổng các hệ số của $\beta$, tức chiều cao của nó.
:::

::: solution exr:rsys-b2-dual
Các đối nghiệm là $\pm2\varepsilon_1$, $\pm2\varepsilon_2$ và $\pm\varepsilon_1 \pm \varepsilon_2$. Cho $f(\varepsilon_1) = \tfrac12(\varepsilon_1 + \varepsilon_2)$ và $f(\varepsilon_2) = \tfrac12(\varepsilon_1 - \varepsilon_2)$. Khi đó $f$ đưa các phần tử dài $2\varepsilon_1$, $2\varepsilon_2$ đến các nghiệm dài $\varepsilon_1 + \varepsilon_2$, $\varepsilon_1 - \varepsilon_2$, và đưa các phần tử ngắn $\varepsilon_1 + \varepsilon_2$, $\varepsilon_1 - \varepsilon_2$ đến các nghiệm ngắn $\varepsilon_1$, $\varepsilon_2$. Cùng với các phần tử đối, $f(\Phi^\vee) = \Phi$. Các vectơ $f(\varepsilon_1)$ và $f(\varepsilon_2)$ trực giao và có bình phương độ dài $\tfrac12$. Vậy $(f(v), f(w)) = \tfrac12(v, w)$, và $f$ giữ nguyên các phép ghép cặp.

Một phần tử dài của $\Phi^\vee$ là đối nghiệm của một nghiệm ngắn. Vậy $\alpha \mapsto f(\alpha^\vee)$ đưa $\Phi$ đến chính nó và đổi chỗ các nghiệm dài và các nghiệm ngắn.
:::

::: solution exr:rsys-regular
1. Các giá trị trên $\varepsilon_1, \varepsilon_2, \varepsilon_3$ là $1, 3, 2$. Các tổng và các hiệu của hai số trong các số này khác $0$, nên $\gamma$ chính quy. Các nghiệm dương cùng các giá trị của chúng là

| Giá trị | Các nghiệm |
| --- | --- |
| $1$ | $\varepsilon_1$, $\varepsilon_3 - \varepsilon_1$, $\varepsilon_2 - \varepsilon_3$ |
| $2$ | $\varepsilon_3$, $\varepsilon_2 - \varepsilon_1$ |
| $3$ | $\varepsilon_2$, $\varepsilon_1 + \varepsilon_3$ |
| $4$ | $\varepsilon_1 + \varepsilon_2$ |
| $5$ | $\varepsilon_2 + \varepsilon_3$ |

Mọi giá trị là số nguyên, nên các nghiệm có giá trị $1$ không phải là tổng của hai nghiệm dương. Một cơ sở nghiệm của $B_3$ có ba phần tử. Vậy $\Delta(\gamma) = \{\varepsilon_2 - \varepsilon_3, \varepsilon_3 - \varepsilon_1, \varepsilon_1\}$.

2. Buồng này là $C(\Delta(\gamma))$, nên nó cho bởi $v_2 > v_3$, $v_3 > v_1$ và $v_1 > 0$. Một vectơ chính quy đối với $B_3$ khi và chỉ khi các tọa độ của nó khác $0$ và có các giá trị tuyệt đối khác nhau. Các dấu của $v_i$ và $v_i \pm v_j$ chỉ phụ thuộc vào các dấu của các tọa độ và vào thứ tự của $\lvert v_1\rvert, \lvert v_2\rvert, \lvert v_3\rvert$, và chúng xác định cả hai. Vậy có $2^3 \cdot 3! = 48$ buồng.
:::

::: solution exr:rsys-a3-d3
Cho $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$ với $i = 1, 2, 3$ là cơ sở nghiệm của $A_3$. Định nghĩa $f$ bởi
$$ f(\alpha_1) = \varepsilon_2 - \varepsilon_3, \qquad f(\alpha_2) = \varepsilon_1 - \varepsilon_2, \qquad f(\alpha_3) = \varepsilon_2 + \varepsilon_3 . $$
Ở cả hai bên ba vectơ có $(\alpha, \alpha) = 2$, vectơ thứ nhất và vectơ thứ ba trực giao, và hai tích trong còn lại là $-1$. Vậy $f$ giữ nguyên các tích trong của một cơ sở, và nó là một đẳng cấu tuyến tính giữ nguyên tích trong. Các nghiệm dương khác của $A_3$ đi đến
$$ f(\alpha_1 + \alpha_2) = \varepsilon_1 - \varepsilon_3, \qquad f(\alpha_2 + \alpha_3) = \varepsilon_1 + \varepsilon_3, \qquad f(\alpha_1 + \alpha_2 + \alpha_3) = \varepsilon_1 + \varepsilon_2 . $$
Sáu ảnh là các vectơ $\varepsilon_i \pm \varepsilon_j$ với $i < j$. Cùng với các vectơ đối của chúng, đó là mọi nghiệm của $D_3$. Vậy $f(A_3) = D_3$, và $f$ là một đẳng cấu.
:::

::: solution exr:rsys-pairs
1. $s_\beta(\alpha) = \alpha - a\beta$ và $s_\alpha(\beta) = \beta - b\alpha$. Vậy $s_\alpha s_\beta(\alpha) = -\alpha - a(\beta - b\alpha) = (ab - 1)\alpha - a\beta$ và $s_\alpha s_\beta(\beta) = -s_\alpha(\beta) = b\alpha - \beta$. Ma trận là
$$ \begin{bmatrix} ab - 1 & b \\ -a & -1 \end{bmatrix} , $$
với vết $ab - 2$.
2. Cả hai phép phản xạ đưa mặt phẳng đến chính nó và có định thức $-1$ trên đó. Vậy tích là trực giao với định thức $1$, và theo @prop:orth-two-by-two nó là một phép quay theo một góc $\varphi$, với vết $2\cos\varphi$. Nó không phải là ánh xạ đồng nhất: nếu không thì $s_\alpha = s_\beta$ trên mặt phẳng, nên $s_\beta(\alpha) = -\alpha$, và $\alpha$ sẽ là một bội của $\beta$, trái với (R2). Vậy $-2 \leq 2\cos\varphi < 2$, và $0 \leq ab < 4$. Theo (R4), $ab$ là một số nguyên.
3. $\cos\varphi = \tfrac12(ab - 2)$ là $-1, -\tfrac12, 0, \tfrac12$ với $ab = 0, 1, 2, 3$. Vậy $\varphi$ là $180^\circ$, $120^\circ$, $90^\circ$ hoặc $60^\circ$ sai khác dấu, và các cấp là $2, 3, 4, 6$.
:::

::: solution exr:rsys-difference
Cho $(\alpha, \beta) > 0$. Nếu $\alpha - \beta$ là một nghiệm, thì $\beta - \alpha$ cũng vậy. Vậy ta có thể đổi chỗ hai nghiệm và giả sử $(\alpha, \alpha) \leq (\beta, \beta)$. Theo (R2) các nghiệm không tỉ lệ với nhau, nên bất đẳng thức Cauchy-Schwarz là ngặt:
$$ (\alpha, \beta)^2 < (\alpha, \alpha)(\beta, \beta) \leq (\beta, \beta)^2 . $$
Vậy $0 < (\alpha, \beta) < (\beta, \beta)$ và $0 < \langle\alpha, \beta\rangle < 2$. Theo (R4) số này là $1$. Vậy $s_\beta(\alpha) = \alpha - \beta$ là một nghiệm theo (R3).
:::

::: solution exr:rsys-obtuse
1. Cho $\alpha \neq \beta$ thuộc cơ sở nghiệm. Theo (R3), $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ là một nghiệm. Các hệ số của nó trong cơ sở nghiệm là $1$ tại $\beta$, $-\langle\beta, \alpha\rangle$ tại $\alpha$ và $0$ ở những chỗ khác. Theo (B2) chúng đều $\geq 0$, vì một trong số đó là $1$. Vậy $\langle\beta, \alpha\rangle \leq 0$ và $(\alpha, \beta) \leq 0$.
2. Theo @prop:rsys-pairs các góc là $90^\circ$, $120^\circ$, $135^\circ$ và $150^\circ$. Chúng xuất hiện trong các cơ sở nghiệm của $A_1 \times A_1$, $A_2$, $B_2$ và $G_2$.
:::

::: solution exr:rsys-dual
Theo @thm:rsys-base-exists có một $\gamma$ chính quy với $\Delta = \Delta(\gamma)$. Các số $(\alpha^\vee, \gamma)$ và $(\alpha, \gamma)$ có cùng dấu, vì $\alpha^\vee$ là một bội dương của $\alpha$. Vậy $\gamma$ chính quy đối với $\Phi^\vee$, và $(\Phi^\vee)^+(\gamma)$ là tập các $\beta^\vee$ với $\beta \in \Phi^+$. Cho $\Delta'$ là cơ sở nghiệm của $\Phi^\vee$ thuộc về $\gamma$.

Cho $\alpha \in \Delta$. Khi đó $\alpha^\vee = \sum_{\delta \in \Delta'} m_\delta\delta$ với các số nguyên $m_\delta \geq 0$. Mỗi $\delta$ là $\beta^\vee$ với một nghiệm dương $\beta$ của $\Phi$. Vậy $\delta$ là một tổ hợp của $\Delta$ với các hệ số $\geq 0$. Với $\alpha' \in \Delta$ có $\alpha' \neq \alpha$, hệ số của $\alpha'$ trong $\alpha^\vee$ là $0$. Vậy nó là $0$ trong mỗi $\delta$ có $m_\delta > 0$, và các $\delta$ này là bội của $\alpha$. Có ít nhất một $\delta$ như vậy. Nó là một nghiệm dương của $\Phi^\vee$ và là một bội của $\alpha^\vee$, nên $\delta = \alpha^\vee$ theo (R2). Vậy $\alpha^\vee \in \Delta'$.

Điều này cho $\Delta^\vee \subseteq \Delta'$. Cả hai tập có số phần tử bằng hạng, nên $\Delta^\vee = \Delta'$ là một cơ sở nghiệm.
:::

::: solution exr:rsys-rank-two-chambers
1. Một cơ sở nghiệm là $\Delta(\gamma)$ với một $\gamma$ chính quy. Các nghiệm có các hướng $j \cdot 180^\circ/m$, và không nghiệm nào trực giao với $\gamma$. Vậy nửa mặt phẳng mở $(v, \gamma) > 0$ chứa $m$ nghiệm kề nhau $\beta_k, \dots, \beta_{k + m - 1}$. Cơ sở nghiệm có hai phần tử, và các nghiệm dương khác là tổ hợp của chúng với các hệ số $\geq 0$. Vậy chúng nằm trong hình quạt giữa hai nghiệm đơn. Vậy các nghiệm đơn là hai nghiệm ngoài cùng, $\beta_k$ và $\beta_{k + m - 1}$. Ngược lại, cho $\gamma$ là vectơ nằm chính giữa các hướng của $\beta_k$ và $\beta_{k + m - 1}$. Các góc của nó với hai nghiệm này là $\tfrac12(m - 1) \cdot 180^\circ/m < 90^\circ$, và các góc của nó với $m$ nghiệm còn lại, là các nghiệm đối, lớn hơn $90^\circ$. Vậy $\gamma$ chính quy, và cơ sở nghiệm của nó là $\{\beta_k, \beta_{k + m - 1}\}$. Góc là $(m - 1) \cdot 180^\circ/m = 180^\circ - 180^\circ/m$.

2. $2m$ tập này khác nhau: nửa mặt phẳng của $\{\beta_k, \beta_{k+m-1}\}$ chứa các nghiệm $\beta_k, \dots, \beta_{k+m-1}$, và các tập này khác nhau với các $k$ khác nhau. Vậy có $2m$ cơ sở nghiệm, và theo @prop:rsys-chambers-bases có $2m$ buồng: $6$, $8$ và $12$ với $m = 3, 4, 6$. Nghiệm $\beta_j$ nằm trong các cơ sở nghiệm ứng với $k = j$ và $k = j - m + 1$. Chúng khác nhau, vì $1 \leq m - 1 < 2m$. Vậy mỗi nghiệm nằm trong hai cơ sở nghiệm.
:::

::: solution exr:rsys-compute
`Closure` áp dụng cho `SimpleA(3)`, `SimpleB(3)`, `SimpleC(3)` và `SimpleD(4)` cho các nghiệm. `Positive` với vectơ của `HeightVector` cho các nghiệm dương, và các tích trong với vectơ này là các chiều cao. Phép thử `TestPrint` in ra các số. Chạy nó bằng `go test ./A9/rootsys -run TestPrint -v` trong thư mục `examples`.

| Loại | Số nghiệm | Số nghiệm dương có chiều cao $1, 2, 3, \dots$ |
| --- | --- | --- |
| $A_3$ | $12$ | $3, 2, 1$ |
| $B_3$ | $18$ | $3, 2, 2, 1, 1$ |
| $C_3$ | $18$ | $3, 2, 2, 1, 1$ |
| $D_4$ | $24$ | $4, 3, 3, 1, 1$ |

Các số nghiệm khớp với @prop:rsys-classical.
:::

::: solution exr:rsys-lean
```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [AddCommGroup M] [Module R M]
    [AddCommGroup N] [Module R N] (P : RootPairing ι R M N) (i : ι) :
    P.reflection i ^ 2 = 1 :=
  P.reflection_sq i
```

Một `RootPairing` có các nghiệm trong một môđun $M$ và các đối nghiệm trong một môđun $N$ trên một vành giao hoán, với một phép ghép cặp hoàn hảo giữa hai môđun. Các phép phản xạ của nó là các tự đẳng cấu tuyến tính của $M$, và $1$ là ánh xạ đồng nhất.
:::

::: solution exr:rsys-rank-two
1. Theo @lem:rsys-obtuse, $(\alpha, \beta) \leq 0$. Các hàng của @prop:rsys-pairs có các số $\leq 0$ là bốn cặp đó.

2. Cho $f \colon E \to E'$ là ánh xạ tuyến tính với $f(\alpha) = \alpha'$ và $f(\beta) = \beta'$. Các công thức cho $s_\alpha$ và $s_\beta$ trên $\alpha$ và $\beta$ chỉ chứa hai số nguyên đó. Vậy $f \circ s_\alpha = s_{\alpha'} \circ f$ và $f \circ s_\beta = s_{\beta'} \circ f$. Theo phần 3 của @prop:rsys-add-simple, $\Phi$ gồm mọi ảnh của $\alpha$ và $\beta$ qua các tích của $s_\alpha$ và $s_\beta$, và điều tương tự đúng cho $\Phi'$. Vậy $f(\Phi) = \Phi'$.

Còn phải so sánh các phép ghép cặp. Giả sử các số nguyên khác $0$. Khi đó $(\beta, \beta)/(\alpha, \alpha) = \langle\beta, \alpha\rangle/\langle\alpha, \beta\rangle$ và $(\alpha, \beta) = \tfrac12\langle\beta, \alpha\rangle(\alpha, \alpha)$. Vậy với $c = (\alpha', \alpha')/(\alpha, \alpha)$ ta được $(f(v), f(w)) = c(v, w)$ với $v, w \in \{\alpha, \beta\}$, và sau đó với mọi $v, w \in E$. Vậy $f$ giữ nguyên mọi phép ghép cặp. Nếu cả hai số nguyên là $0$, thì $\Phi = \{\pm\alpha, \pm\beta\}$ và $\Phi' = \{\pm\alpha', \pm\beta'\}$, và mọi phép ghép cặp là $0$ hoặc $\pm2$ ở cả hai bên.

3. Mọi hệ nghiệm có một cơ sở nghiệm, nên theo các phần 1 và 2 có nhiều nhất bốn hệ sai khác đẳng cấu. Bốn hệ nghiệm của @ex:rsys-four có $4$, $6$, $8$ và $12$ nghiệm, nên không có hai hệ nào trong số đó đẳng cấu, và có đúng bốn hệ.
:::

::: solution exr:rsys-base-exists
1. Với một tổng $v + w$ của các vectơ dương nhìn vào vị trí đầu tiên mà $v$ hoặc $w$ khác $0$. Cả hai tọa độ ở đó $\geq 0$, và một tọa độ $> 0$, nên $v + w > 0$. Khẳng định về các bội thấy rõ từ định nghĩa. Với $v \neq w$ có đúng một trong $v - w$ và $w - v$ có một số dương ở vị trí khác không đầu tiên của nó.

2. Vì $0 \notin \Phi$, phần 1 với $w = 0$ chứng tỏ rằng $\Phi$ là hợp rời của $\Phi^+$ và $-\Phi^+$.

*Các tổng.* Ta chứng tỏ rằng mỗi $\beta \in \Phi^+$ là một tổng của các phần tử của $\Delta$, cho phép lặp lại. Nếu không thì cho $\beta$ là phần tử nhỏ nhất của tập hữu hạn $\Phi^+$ mà điều này sai. Khi đó $\beta \notin \Delta$, nên $\beta = \beta_1 + \beta_2$ với $\beta_i \in \Phi^+$. Vì $\beta - \beta_1 = \beta_2 > 0$ và $\beta - \beta_2 = \beta_1 > 0$, cả hai nhỏ hơn $\beta$. Vậy chúng là tổng của các phần tử của $\Delta$, và $\beta$ cũng vậy, mâu thuẫn.

*Các góc.* Cho $\alpha \neq \beta$ thuộc $\Delta$ với $(\alpha, \beta) > 0$. Khi đó $\alpha \neq -\beta$, và $\alpha - \beta$ là một nghiệm theo @cor:rsys-difference. Một trong $\alpha - \beta$ và $\beta - \alpha$ thuộc $\Phi^+$. Vậy $\alpha = (\alpha - \beta) + \beta$ hoặc $\beta = (\beta - \alpha) + \alpha$ là một tổng của hai phần tử của $\Phi^+$, mâu thuẫn. Vậy $(\alpha, \beta) \leq 0$.

*Tính độc lập.* Cho $\sum_{\alpha \in \Delta} c_\alpha\alpha = 0$. Cho $v$ là tổng các $c_\alpha\alpha$ có $c_\alpha > 0$. Khi đó $v$ cũng là tổng các $-c_\beta\beta$ có $c_\beta < 0$. Vậy $(v, v)$ là một tổng của các số $c_\alpha(-c_\beta)(\alpha, \beta) \leq 0$, và $v = 0$. Nếu một $c_\alpha$ nào đó dương, thì $v$ sẽ dương theo phần 1. Vậy không có số nào như vậy, và theo cùng một cách không có $c_\beta$ nào âm.

Vậy $\Delta$ độc lập. Nó sinh ra $E$, vì các nghiệm sinh ra không gian này và chúng là tổ hợp của $\Delta$. Điều này cho (B1), và bước thứ nhất cho (B2) với các nghiệm dương $\Phi^+$.

3. Các nghiệm dương là $\varepsilon_i$ và $\varepsilon_i \pm \varepsilon_j$ với $i < j$. Theo @prop:rsys-classical đây là các nghiệm dương của cơ sở nghiệm $\varepsilon_1 - \varepsilon_2, \dots, \varepsilon_{n-1} - \varepsilon_n, \varepsilon_n$. Tập các nghiệm dương xác định cơ sở nghiệm (Mục 7.5), nên đây là $\Delta$.
:::

::: solution exr:rsys-add-simple
1. Theo @thm:rsys-base-exists có $\gamma$ với $(\gamma, \beta') > 0$ với mọi $\beta' \in \Phi^+$. Cho $\beta \in \Phi^+$ với $(\beta, \alpha) \leq 0$ với mọi $\alpha \in \Delta$. Khi đó $\beta \notin \Delta$, vì $(\beta, \beta) > 0$. Theo @lem:rsys-obtuse tập $S = \Delta \cup \{\beta\}$ thỏa mãn các điều kiện của @lem:rsys-independent. Vậy $S$ độc lập tuyến tính. Nhưng $\Delta$ là một cơ sở của $E$, mâu thuẫn. Vậy có $\alpha \in \Delta$ với $(\beta, \alpha) > 0$.

2. Cho $\beta \in \Phi^+$ với $\beta \neq \alpha$. Theo (R2), $\beta$ không phải là một bội của $\alpha$, nên nó có một hệ số dương tại một $\alpha' \in \Delta$ nào đó với $\alpha' \neq \alpha$. Nghiệm $s_\alpha(\beta) = \beta - \langle\beta, \alpha\rangle\alpha$ có cùng hệ số tại $\alpha'$, nên nó dương. Nó không phải là $\alpha$, vì $s_\alpha(-\alpha) = \alpha$ và $\beta \neq -\alpha$. Vậy $s_\alpha$ đưa tập này vào chính nó. Vì $s_\alpha^2 = 1$, nó đưa tập này lên chính nó.

3. Theo phần 2, $s_\alpha$ hoán vị các số hạng của $\sigma - \alpha$, nên $s_\alpha(\sigma - \alpha) = \sigma - \alpha$. Vậy $s_\alpha(\sigma) = \sigma - \alpha + s_\alpha(\alpha) = \sigma - 2\alpha$. Theo @eq:rsys-reflection, $\langle\sigma, \alpha\rangle = 2$. Với $G_2$ tổng là $\sigma = 10\alpha_1 + 6\alpha_2$. Vậy $\langle\sigma, \alpha_1\rangle = 20 - 18 = 2$ và $\langle\sigma, \alpha_2\rangle = -10 + 12 = 2$.
:::

::: solution exr:rsys-simple-irreducible
1. Nếu $m = 1$, thì $I_1 = L$, vì các $t_\alpha$ sinh ra $H$. Cho $m \geq 2$. Khi đó $\Phi$ là hợp trực giao của $\Phi_i$ và các phần khác, và $I_i$ là iđêan của @eq:rsys-ideal. Cho $H_i$ là không gian sinh của các $t_\alpha$ với $\alpha \in \Phi_i$. Các $H_i$ cùng nhau sinh ra $H$. Tập $\Phi_i$ nằm trong một không gian thực có số chiều $\ell_i$, hạng của $\Phi_i$, nên $\dim_{\mathbb{C}} H_i \leq \ell_i$. Tổng các $\ell_i$ là hạng của $\Phi$, tức là $\dim_{\mathbb{C}} H$. Vậy $H = H_1 \oplus \dots \oplus H_m$. Mỗi không gian nghiệm nằm trong đúng một $I_i$. Vậy $L = I_1 \oplus \dots \oplus I_m$.

2. Cho $I$ là một iđêan đơn của $L$. Nếu $I = L$, thì $\Phi$ bất khả quy theo @thm:rsys-simple-irreducible, và $I = I_1$. Cho $I \neq L$. Theo nửa sau của chứng minh định lý này, $\Phi$ là hợp trực giao của hai tập khác rỗng $\Phi_I$ và $\Phi_J$. Ở đây $\Phi_I$ là tập các nghiệm có $L_\alpha \subseteq I$. Mỗi $\Phi_i$ bất khả quy, và nó là hợp của các tập trực giao $\Phi_i \cap \Phi_I$ và $\Phi_i \cap \Phi_J$. Vậy nó nằm trong một trong hai tập $\Phi_I$ và $\Phi_J$. Chọn $i$ với $\Phi_i \subseteq \Phi_I$. Với $\alpha \in \Phi_i$ phần tử $t_\alpha$ là một bội của $h_\alpha \in [L_\alpha, L_{-\alpha}] \subseteq I$. Vậy $I_i \subseteq I$. Vì $I$ là đơn và $I_i$ là một iđêan khác không, $I_i = I$.

Vậy mọi iđêan đơn của $L$ là một trong các $I_i$. Theo @thm:kill-simple-ideals, $L$ là tổng trực tiếp của các iđêan đơn của nó. Nếu một $I_i$ nào đó không đơn, các iđêan đơn sẽ nằm trong các iđêan còn lại, và tổng của chúng sẽ không phải là $L$ theo phần 1. Vậy mọi $I_i$ là đơn.

3. Có $11 - 3 = 8$ nghiệm, và hạng là $3$. Phần $A_2$ có $6$ nghiệm và hạng $2$, nên còn lại hai nghiệm và hạng $1$. Đây là một phần $A_1$. Các iđêan có số chiều $2 + 6 = 8$ và $1 + 2 = 3$. Các hệ nghiệm của chúng là $A_2$ và $A_1$. Đại số $\mathfrak{sl}_3 \oplus \mathfrak{sl}_2$ là một ví dụ. Iđêan có số chiều $3$ là không gian sinh của $h_\alpha$, $e_\alpha$, $f_\alpha$, nên nó đẳng cấu với $\mathfrak{sl}_2$. Việc iđêan kia đẳng cấu với $\mathfrak{sl}_3$ suy ra từ định lý mà ta dẫn từ Chương 9 trong Mục 7.4.
:::

::: solution exr:rsys-killing-g2
1. Trong cơ sở $\alpha_1, \alpha_2$ mỗi $S_i$ là tam giác với các phần tử đường chéo $1, -1$. Vậy $\det S_i = -1$ và $\det T = 1$. Như trong @exr:rsys-pairs, $T(\alpha_1) = S_1(\alpha_1 - a_{12}\alpha_2) = (a_{12}a_{21} - 1)\alpha_1 - a_{12}\alpha_2$ và $T(\alpha_2) = -S_1(\alpha_2) = a_{21}\alpha_1 - \alpha_2$. Vậy vết là $a_{12}a_{21} - 2$.

2. $T$ đưa tập hữu hạn $\Psi$ vào chính nó và là đơn ánh, nên nó hoán vị $\Psi$. Vậy một lũy thừa $T^k$ nào đó với $k \geq 1$ giữ cố định mọi phần tử của $\Psi$. Vì $\Psi$ sinh ra $V$, $T^k = 1$. Vậy $T$ chéo hóa được trên $\mathbb{C}$, và các trị riêng $\lambda, \lambda^{-1}$ của nó có giá trị tuyệt đối $1$. Vậy $\lvert\operatorname{tr} T\rvert \leq 2$, và $a_{12}a_{21} \leq 4$. Nếu tích là $4$, thì $\lambda + \lambda^{-1} = 2$, nên $\lambda = 1$ và $T = 1$. Nhưng khi đó $S_1 = S_2$, vì $S_2^2 = 1$. Điều này sai, vì $S_1(\alpha_1) = -\alpha_1$ và $S_2(\alpha_1) = \alpha_1 - a_{12}\alpha_2$. Vậy tích nhiều nhất là $3$.

3. Cho $p = a_{12}a_{21}$. Theo định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), $T^2 - (p - 2)T + 1 = 0$.

- $p = 0$: cả hai số nguyên là $0$, và $T = -1$ có cấp $2$.
- $p = 1$: $T^2 + T + 1 = 0$. Vậy $T^3 - 1 = (T - 1)(T^2 + T + 1) = 0$. Ngoài ra $T \neq 1$, vì $3 \neq 0$. Cấp là $3$.
- $p = 2$: $T^2 = -1$, và cấp là $4$.
- $p = 3$: $T^2 - T + 1 = 0$. Vậy $T^3 + 1 = (T + 1)(T^2 - T + 1) = 0$ và $T^3 = -1$. Cấp chia hết $6$ và không chia hết $3$. Nó không phải là $2$, vì $T^2 = 1$ sẽ cho $T^3 = T = -1$ và $T^2 - T + 1 = 3$. Vậy cấp là $6$.

Vì $S_i^2 = 1$, mọi tích của các ánh xạ $S_1$ và $S_2$ có thể được viết với các thừa số xen kẽ. Ta có $S_1S_2 = T$ và $S_2S_1 = T^{-1}$. Ngoài ra $S_2 = T^{-1}S_1$. Vậy mỗi tích là $T^k$ hoặc $T^kS_1$. Nếu $T$ có cấp hữu hạn, có hữu hạn tích, và $\Psi$ hữu hạn.

4. $S_1(\alpha_2) = \alpha_2 + 3\alpha_1$ và $S_2(\alpha_1) = \alpha_1 + \alpha_2$. Ta đi theo hai vectơ:
$$ \begin{gathered} \alpha_1 \xrightarrow{S_2} \alpha_1 + \alpha_2 \xrightarrow{S_1} 2\alpha_1 + \alpha_2, \\ \alpha_2 \xrightarrow{S_1} 3\alpha_1 + \alpha_2 \xrightarrow{S_2} 3\alpha_1 + 2\alpha_2 . \end{gathered} $$
Ở đây $S_2$ giữ cố định $2\alpha_1 + \alpha_2$, và $S_1$ giữ cố định $3\alpha_1 + 2\alpha_2$. Ngoài ra $S_i(\alpha_i) = -\alpha_i$. Vậy sáu vectơ này và các vectơ đối của chúng lập thành một tập mà cả hai ánh xạ bảo toàn, và đó là $\Psi$. Đây là các nghiệm của $G_2$ trong @ex:rsys-g2-positive.
:::

::: solution exr:rsys-coxeter
1. Theo @prop:orth-two-by-two mỗi phần tử của $G$ là một phép quay hoặc một phép phản xạ. Tích của hai phép phản xạ qua hai đường thẳng khác nhau là một phép quay khác $1$, nên $G$ chứa một phép quay như vậy. Cho $C$ là nhóm các phép quay trong $G$. Cho $\theta$ là góc nhỏ nhất với $0^\circ < \theta < 360^\circ$ của một phần tử của $C$. Nếu $C$ chứa phép quay theo $\varphi$, viết $\varphi = q\theta + \theta'$ với một số nguyên $q$ và $0 \leq \theta' < \theta$. Phép quay theo $\theta'$ thuộc $C$, nên $\theta' = 0$. Với $\varphi = 360^\circ$ ta được $\theta = 360^\circ/m$ với $m \geq 2$. Vậy $C$ gồm $m$ phép quay theo các bội của $360^\circ/m$. Cho $s \in G$ là một phép phản xạ. Với một phép phản xạ thứ hai $s' \in G$ tích $s's$ thuộc $C$, nên $s' \in Cs$. Các phần tử của $Cs$ có định thức $-1$, nên chúng là phép phản xạ. Vậy $G = C \cup Cs$ có $m$ phép phản xạ và $2m$ phần tử.

Cho $m \geq 3$, và cho $p$ là một điểm trên đường thẳng của $s$ với $p \neq 0$. Các ảnh của $p$ qua $C$ là các đỉnh của một đa giác đều $m$ cạnh có tâm $0$. Các phép quay trong $C$ đưa đa giác này đến chính nó, và $s$ cũng vậy, vì $s$ đưa ảnh của $p$ qua phép quay theo $\varphi$ đến ảnh qua phép quay theo $-\varphi$. Vậy $G$ chứa trong nhóm các phép đối xứng của đa giác, tức là $D_m$. Nhóm này có $2m$ phần tử (@thm:grp-dihedral-elements), nên $G$ bằng nó.

2. Cho $r$ là phép quay theo $360^\circ/m$. Vì $r$ đưa $\mathbb{Z}u + \mathbb{Z}v$ đến chính nó, ma trận của nó trong cơ sở $u, v$ có các phần tử nguyên. Vậy vết $2\cos(360^\circ/m)$ của nó là một số nguyên. Nó thuộc $\{-2, -1, 0, 1\}$, vì góc khác $0$. Vậy $360^\circ/m$ là $180^\circ$, $120^\circ$, $90^\circ$ hoặc $60^\circ$, và $m \in \{2, 3, 4, 6\}$. Cấp của $G$ là $2m$.

3. Cho $G$ là nhóm mà các phép phản xạ của $R_m$ sinh ra. Các phần tử của nó hoán vị tập hữu hạn $R_m$, mà tập này sinh ra mặt phẳng. Vậy $G$ hữu hạn. Các gương của $\beta_j$ và $\beta_k$ tạo góc $(j - k) \cdot 180^\circ/m$, nên $s_{\beta_j}s_{\beta_k}$ là phép quay theo hai lần góc này, một bội của $360^\circ/m$. Một phép quay trong $G$ là tích của một số chẵn phép phản xạ, nên góc của nó cũng là một bội của $360^\circ/m$. Với $j = 1$ và $k = 0$ phép quay theo $360^\circ/m$ xuất hiện. Vậy phần 1 đúng với $m$ này, và cấp là $2m$: $4$, $6$, $8$, $12$. Mỗi phép phản xạ đưa $\mu \in Q$ đến $\mu - \langle\mu, \alpha\rangle\alpha \in Q$ (Mục 7.7), nên $G$ đưa dàn nghiệm đến chính nó. Vậy bốn hệ nghiệm cho cả bốn cấp của phần 2.
:::
