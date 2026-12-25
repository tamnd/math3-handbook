---
title: "Săn biểu đồ bằng phủ"
source: content/A10-homological-algebra/01-chain-complexes/03-chcx-covers.md
source_hash: "dfd13b41"
translator: agent
reviewed_by: ""
---

## Phần tử của một vật không có phần tử

Một phép săn biểu đồ lần theo các phần tử. Một vật của một phạm trù abel không có phần tử, nhưng nó có các cấu xạ $x\colon X \to A$ đi vào nó, từ mọi vật $X$. Ta dùng chúng như các phần tử. Một cấu xạ $f\colon A \to B$ gửi $x$ đến $fx$, và $f$ là đơn cấu đúng khi $fx = 0$ kéo theo $x = 0$. Một bước của phép săn không còn đúng: nếu $f\colon A \to B$ là toàn cấu, một cấu xạ $x\colon X \to B$ không nhất thiết có dạng $fy$ với $y\colon X \to A$. Với $\mathbb{Z}/4 \to \mathbb{Z}/2$ và $x = 1_{\mathbb{Z}/2}$ thì không có $y$ như vậy, vì mỗi đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}/4$ có ảnh nằm trong $\{0, 2\}$. Nhưng ta có thể thay $X$ bằng một vật có một toàn cấu đến nó.

::: proposition prop:chcx-covers (Toàn cấu và phủ)
Một cấu xạ $f\colon A \to B$ trong một phạm trù abel là toàn cấu đúng khi với mọi $x\colon X \to B$ có một toàn cấu $p\colon Y \to X$ và một cấu xạ $y\colon Y \to A$ với $fy = xp$.
:::

::: proof
Cho $f$ là toàn cấu và $x\colon X \to B$. Đặt $r = (x, -f)\colon X \oplus A \to B$, và cho $(p, y)\colon Y \to X \oplus A$ là một hạt nhân của $r$. Khi đó $xp = fy$, và ta chỉ ra rằng $p$ là toàn cấu. Cho $h\colon X \to T$ thỏa $hp = 0$. Khi đó $(h, 0)\colon X \oplus A \to T$ là $0$ trên hạt nhân của $r$. Vì $f$ là toàn cấu, $r$ là toàn cấu, nên $r$ là đối hạt nhân của hạt nhân của nó, và $(h, 0) = vr$ với một $v\colon B \to T$ nào đó. Vậy $vf = 0$, và $v = 0$ vì $f$ là toàn cấu. Vậy $h = vx = 0$.

Ngược lại, lấy $x = 1_B$. Khi đó $fy = p$ là toàn cấu, nên $f$ là toàn cấu.
:::

::: lean prop:chcx-covers
:::

Ta gọi $p\colon Y \to X$ là một *phủ* của $X$, và ta nói rằng $x$ nâng được lên $A$ *sau một phủ*. @fig:chcx-cover cho thấy hình vuông của chứng minh và ví dụ.

::: figure fig:chcx-cover {fig=a10-chcx-cover width=0.95}
Một phép nâng sau một phủ. Trái: $f$ là toàn cấu, và $x$ nâng được lên $A$ sau phủ $p$. Phải: cấu xạ đồng nhất của $\mathbb{Z}/2$ không nâng được dọc theo $\mathbb{Z}/4 \to \mathbb{Z}/2$, nhưng nó nâng được sau phủ $\mathbb{Z}/4 \to \mathbb{Z}/2$, với cấu xạ nâng là cấu xạ đồng nhất của $\mathbb{Z}/4$.
:::

::: proposition prop:chcx-exact-covers (Tính khớp và phủ)
Cho $A \xrightarrow{f} B \xrightarrow{g} C$ thỏa $gf = 0$. Dãy này khớp tại $B$ đúng khi với mọi $x\colon X \to B$ có $gx = 0$, có một phủ $p\colon Y \to X$ và một $y\colon Y \to A$ với $fy = xp$.
:::

::: proof
Cho $j\colon K \to B$ là một hạt nhân của $g$, và viết $f = je$ với $e\colon A \to K$. Dãy là khớp đúng khi $e$ là toàn cấu. Các cấu xạ $x$ có $gx = 0$ là các $jx'$ với $x'\colon X \to K$, và $fy = xp$ nói cùng một điều với $ey = x'p$, vì $j$ là đơn cấu. Vậy khẳng định này là @prop:chcx-covers cho $e$.
:::

::: lean prop:chcx-exact-covers
:::

Một phép săn cũng phải định nghĩa các cấu xạ.

::: lemma lem:chcx-descent (Phép hạ dọc theo một phủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $p\colon Y \to X$ là một phủ và $y\colon Y \to T$ là một cấu xạ. Có một $x\colon X \to T$ với $y = xp$ đúng khi $yu = 0$ với mọi $u\colon U \to Y$ có $pu = 0$. Cấu xạ $x$ này là duy nhất.
:::

::: proof
Nếu $y = xp$ thì $yu = xpu = 0$. Ngược lại, cho $u$ là một hạt nhân của $p$. Vì $p$ là toàn cấu, nó là một đối hạt nhân của $u$, và $yu = 0$ cho một $x$ duy nhất.
:::

Vậy một phép săn với các phần tử trở thành một chứng minh trong $\mathcal{A}$ theo các quy tắc sau.

1. Một phần tử của $A$ trở thành một cấu xạ $x\colon X \to A$. Tổng và hiệu là tổng và hiệu của $\operatorname{Hom}(X, A)$.
2. "Chọn một nghịch ảnh" trở thành "sau một phủ, có một $y$". Sau đó ta hợp thành mọi cấu xạ đã chọn cho đến lúc đó với phủ này, và giữ nguyên tên của chúng.
3. Một đẳng thức đúng sau một phủ thì đúng cả trước phủ đó, vì phủ là toàn cấu.
4. "Điều này không phụ thuộc vào cách chọn" trở thành @lem:chcx-descent.

Hai phủ $Y \to X$ và $Y' \to X$ có một phủ chung, theo @prop:chcx-covers với $f$ và $x$ là hai phủ đó. Vậy một phép săn có thể dùng bao nhiêu phủ tùy theo nhu cầu. Với các bó, một phủ làm việc mà một phủ mở làm: một lát cắt của một bó thương chỉ nâng được trên các tập mở nhỏ hơn.

## Bổ đề năm

::: theorem thm:chcx-five (Bổ đề năm)
Cho
$$ \begin{array}{ccccccccc} A_1 & \xrightarrow{f_1} & A_2 & \xrightarrow{f_2} & A_3 & \xrightarrow{f_3} & A_4 & \xrightarrow{f_4} & A_5 \\ \downarrow a_1 & & \downarrow a_2 & & \downarrow a_3 & & \downarrow a_4 & & \downarrow a_5 \\ B_1 & \xrightarrow{g_1} & B_2 & \xrightarrow{g_2} & B_3 & \xrightarrow{g_3} & B_4 & \xrightarrow{g_4} & B_5 \end{array} $$
là một biểu đồ giao hoán trong một phạm trù abel, với các hàng khớp.

1. Nếu $a_2$ và $a_4$ là đơn cấu và $a_1$ là toàn cấu, thì $a_3$ là đơn cấu.
2. Nếu $a_2$ và $a_4$ là toàn cấu và $a_5$ là đơn cấu, thì $a_3$ là toàn cấu.
3. Nếu $a_1$ là toàn cấu, $a_2$ và $a_4$ là đẳng cấu và $a_5$ là đơn cấu, thì $a_3$ là một đẳng cấu.
:::

::: proof
Với phần 1, cho $x\colon X \to A_3$ thỏa $a_3 x = 0$. Khi đó $a_4 f_3 x = g_3 a_3 x = 0$, nên $f_3 x = 0$. Sau một phủ, $x = f_2 y$. Khi đó $g_2 a_2 y = a_3 f_2 y = 0$, nên sau một phủ $a_2 y = g_1 z'$, và sau thêm một phủ nữa $z' = a_1 z$. Bây giờ $a_2 f_1 z = g_1 a_1 z = a_2 y$, nên $f_1 z = y$, và $x = f_2 f_1 z = 0$. Đẳng thức này cũng đúng trước các phủ.

Phần 2 là phần 1 trong $\mathcal{A}^{\mathrm{op}}$. Với phần 3, trong một phạm trù abel, một cấu xạ vừa là đơn cấu vừa là toàn cấu là một đẳng cấu.
:::

::: lean thm:chcx-five
:::

F6 chứng minh các bổ đề này cho môđun và chuyển chúng sang trường hợp chung nhờ định lý nhúng (@thm:abc-freyd-mitchell), một định lý mà F6 không chứng minh. Chứng minh ở trên không cần phép nhúng nào.

## Bổ đề con rắn

::: theorem thm:chcx-snake (Bổ đề con rắn)
Cho
$$ \begin{array}{ccccccccc} & & A & \xrightarrow{f} & B & \xrightarrow{g} & C & \to & 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c & & \\ 0 & \to & A' & \xrightarrow{f'} & B' & \xrightarrow{g'} & C' & & \end{array} $$ {#eq:chcx-snake-diagram}
là một biểu đồ giao hoán trong một phạm trù abel, với các hàng khớp. Cho $\kappa\colon \ker c \to C$ và $\pi\colon A' \to \operatorname{coker} a$ là các cấu xạ chính tắc. Có duy nhất một $\delta\colon \ker c \to \operatorname{coker} a$ với tính chất sau:
$$ \text{nếu } p \text{ là một phủ của } X \text{ và } gy = \kappa x p, \ f'w = by, \ \text{ thì } \ \delta x p = \pi w $$ {#eq:chcx-snake-rule}
với mọi $x\colon X \to \ker c$, $p\colon Y \to X$, $y\colon Y \to B$ và $w\colon Y \to A'$. Dãy
$$ \ker a \to \ker b \to \ker c \xrightarrow{\ \delta\ } \operatorname{coker} a \to \operatorname{coker} b \to \operatorname{coker} c $$ {#eq:chcx-snake}
là khớp. Nếu $f$ là đơn cấu thì $\ker a \to \ker b$ cũng vậy. Nếu $g'$ là toàn cấu thì $\operatorname{coker} b \to \operatorname{coker} c$ cũng vậy. Cấu xạ $\delta$ là tự nhiên: một cấu xạ từ biểu đồ này đến một biểu đồ thứ hai cho một hình vuông giao hoán với hai cấu xạ nối.
:::

::: proof
*Phép dựng.* Theo @prop:chcx-covers cho toàn cấu $g$, có một phủ $p\colon Y \to \ker c$ và một $y\colon Y \to B$ với $gy = \kappa p$. Khi đó $g'by = cgy = c\kappa p = 0$, nên $by = f'w$ với một $w\colon Y \to A'$ duy nhất. Để hạ $\pi w$ dọc theo $p$, cho $u\colon U \to Y$ thỏa $pu = 0$. Khi đó $gyu = 0$, nên sau một phủ $yu = fv$. Vậy $f'wu = bfv = f'av$, và $wu = av$, vì $f'$ là đơn cấu. Vậy $\pi wu = 0$, và @lem:chcx-descent cho một $\delta$ duy nhất với $\delta p = \pi w$.

*Quy tắc.* Cho $x, p_1, y_1, w_1$ như trong @eq:chcx-snake-rule. Sau một phủ, $x p_1 = p t$ với một $t$ nào đó, vì $p$ là toàn cấu. Khi đó $g(y_1 - yt) = \kappa(xp_1 - pt) = 0$, nên sau một phủ $y_1 - yt = fv$. Như trước, $w_1 - wt = av$, nên $\pi w_1 = \pi wt = \delta pt = \delta x p_1$. Quy tắc với $x = 1$ xác định $\delta$.

*Tính khớp.* Hợp thành của hai cấu xạ kề nhau là $0$. Với hai hợp thành có $\delta$, điều này suy ra từ quy tắc. Nếu $x$ đến từ $\ker b$, lấy $w = 0$. Và $\pi w$ đi đến lớp của $f'w = by$ trong $\operatorname{coker} b$, tức là $0$. Bây giờ ta dùng @prop:chcx-exact-covers.

- Tại $\ker b$: cho $x\colon X \to B$ thỏa $bx = 0$ và $gx = 0$. Sau một phủ, $x = fv$. Khi đó $f'av = bfv = 0$, nên $av = 0$, và $v$ phân tích qua $\ker a$.
- Tại $\ker c$: cho $\delta x = 0$, và chọn $y$ và $w$ sau một phủ như trong quy tắc. Khi đó $\pi w = 0$, nên sau một phủ $w = av$. Vậy $b(y - fv) = f'w - f'av = 0$, và $y - fv$ phân tích qua $\ker b$ và đi đến $gy = \kappa x$.
- Tại $\operatorname{coker} a$: cho $x\colon X \to \operatorname{coker} a$ đi đến $0$ trong $\operatorname{coker} b$. Sau một phủ, $x = \pi w$, và sau thêm một phủ nữa $f'w = by$. Khi đó $cgy = g'f'w = 0$, nên $gy = \kappa z$ với một $z$ nào đó, và quy tắc cho $\delta z = \pi w = x$.
- Tại $\operatorname{coker} b$: biểu đồ trong $\mathcal{A}^{\mathrm{op}}$ có cùng dạng, và ở đó đây là trường hợp của $\ker b$.

Nếu $f$ là đơn cấu thì hạn chế của nó lên $\ker a$ cũng vậy, và khẳng định về $g'$ là đối ngẫu.

*Tính tự nhiên.* Cho $\varphi\colon \ker c \to \ker \tilde c$ và $\psi\colon \operatorname{coker} a \to \operatorname{coker} \tilde a$ đến từ một cấu xạ đến một biểu đồ thứ hai, có cấu xạ nối là $\tilde\delta$. Hợp thành $y$ và $w$ của phép dựng với cấu xạ này. Quy tắc cho $\tilde\delta$, với $x = \varphi$, cho $\tilde\delta \varphi p = \psi \pi w = \psi \delta p$, nên $\tilde\delta\varphi = \psi\delta$.
:::

::: lean thm:chcx-snake
:::

Quy tắc @eq:chcx-snake-rule là công thức từng bước của A6 (@thm:exsq-snake): nâng lên, áp dụng $b$, kéo về, lấy lớp. Trong đó không có dấu nào.

::: lemma lem:chcx-three-by-three (Bổ đề ba nhân ba) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho
$$ \begin{array}{ccccccccc} 0 & \to & A_1 & \xrightarrow{u_1} & A_2 & \xrightarrow{u_2} & A_3 & \to & 0 \\ & & \downarrow \alpha_1 & & \downarrow \alpha_2 & & \downarrow \alpha_3 & & \\ 0 & \to & B_1 & \xrightarrow{v_1} & B_2 & \xrightarrow{v_2} & B_3 & \to & 0 \\ & & \downarrow \gamma_1 & & \downarrow \gamma_2 & & \downarrow \gamma_3 & & \\ 0 & \to & C_1 & \xrightarrow{w_1} & C_2 & \xrightarrow{w_2} & C_3 & \to & 0 \end{array} $$
là một biểu đồ giao hoán trong một phạm trù abel, và giả sử các cột $0 \to A_j \to B_j \to C_j \to 0$ là khớp.

1. Nếu hai hàng đầu khớp thì hàng thứ ba cũng khớp.
2. Nếu hai hàng cuối khớp thì hàng thứ nhất cũng khớp.
3. Nếu hàng thứ nhất và hàng thứ ba khớp và $v_2 v_1 = 0$, thì hàng thứ hai khớp.
:::

::: proof
Với phần 1, áp dụng @thm:chcx-snake cho hai hàng đầu. Các hạt nhân của các $\alpha_j$ là $0$ và các đối hạt nhân của chúng là các $C_j$, nên @eq:chcx-snake là hàng thứ ba. Phần 2 là đối ngẫu.

Với phần 3, cho $v_1 x = 0$. Khi đó $w_1\gamma_1 x = \gamma_2 v_1 x = 0$, nên $\gamma_1 x = 0$ và $x = \alpha_1 s$. Bây giờ $\alpha_2 u_1 s = v_1\alpha_1 s = 0$ cho $s = 0$, nên $v_1$ là đơn cấu. Đối ngẫu lại, $v_2$ là toàn cấu. Tại $B_2$, cho $v_2 x = 0$. Khi đó $w_2 \gamma_2 x = 0$, nên sau một phủ $\gamma_2 x = w_1 \gamma_1 y$ với một $y$ nào đó đi vào $B_1$. Vậy $\gamma_2(x - v_1 y) = 0$ và $x - v_1 y = \alpha_2 s$. Khi đó $\alpha_3 u_2 s = v_2 x - v_2 v_1 y = 0$, nên $u_2 s = 0$, và sau một phủ $s = u_1 t$. Vậy $x = v_1(y + \alpha_1 t)$.
:::

::: check chk:chcx-covers
1. Trong $\mathsf{Mod}_R$, vì sao luôn có thể lấy phủ $Y$ trong @prop:chcx-covers là một môđun tự do?
2. Bước nào trong phép dựng $\delta$ dùng việc $f'$ là đơn cấu, và bước nào dùng tính khớp tại $B$?
3. Hãy cho một biểu đồ với $v_2v_1 \neq 0$ và mọi giả thiết khác của phần 3 của @lem:chcx-three-by-three. (Gợi ý: lấy $A_1 = 0$, $A_2 = A_3$ và $C_3 = 0$.)
:::
