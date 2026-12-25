---
title: "Định lý Erdős-Stone"
source: content/D3-graph-theory/08-turan/06-tur-erdos-stone.md
source_hash: "fc74d047"
translator: agent
reviewed_by: ""
---

Với $H = K_{r+1}$, số cực trị xấp xỉ $(1 - \frac{1}{r}) \frac{n^2}{2}$, và với $H$ hai phía nó là $o(n^2)$. Một con số quyết định câu trả lời cho mọi đồ thị $H$: sắc số của nó.

## Định lý

Viết $K_{r+1}(t)$ cho đồ thị $(r+1)$-phần đầy đủ có mọi phần kích thước $t$, tức là $T_{r+1}((r+1)t)$. Đó là một đồ thị lớn với $\chi = r + 1$.

::: theorem thm:tur-erdos-stone (Định lý Erdős-Stone) {lean="none: thư viện này chỉ có dạng với bậc nhỏ nhất, chưa có dạng với số cạnh"}
Cho $r \ge 1$, $t \ge 1$ và $\varepsilon > 0$. Có một $n_0$ sao cho mọi đồ thị trên $n \ge n_0$ đỉnh với ít nhất $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ cạnh đều chứa $K_{r+1}(t)$.
:::

Định lý Turán nói rằng khoảng $(1 - \frac{1}{r}) \frac{n^2}{2}$ cạnh là đủ cho một $K_{r+1}$. Định lý Erdős-Stone nói rằng thêm $\varepsilon n^2$ cạnh nữa cho một $K_{r+1}$ thổi phồng với các phần lớn tùy ý. Ở đây ta không chứng minh nó. Chứng minh trong D7 Tổ hợp cực trị, Chương 2 đếm các đồ thị con đầy đủ theo tinh thần của @thm:tur-kst. Chương 5 của cuốn đó đưa ra một chứng minh thứ hai bằng bổ đề chính quy.

::: theorem thm:tur-erdos-simonovits (Erdős và Simonovits) {lean="none: Mathlib has the Erdős-Stone-Simonovits theorem only as an asymptotic equivalence with the Turán density, without its explicit value"}
Cho $H$ là một đồ thị có ít nhất một cạnh, và cho $\chi(H) = r + 1$. Khi đó
$$ \operatorname{ex}(n, H) = \left(1 - \frac{1}{r} + o(1)\right) \frac{n^2}{2} . $$
:::

::: proof
Đồ thị Turán $T_r(n)$ là $r$-tô màu được, với một màu cho mỗi phần. Mọi đồ thị con của nó cũng $r$-tô màu được, nên $T_r(n)$ không chứa $H$. Nó chứa $T_r(r \lfloor n/r \rfloor)$, nên cùng với @prop:tur-edge-count,
$$ \operatorname{ex}(n, H) \ge t_r(n) \ge \left(1 - \frac{1}{r}\right) \frac{(n - r)^2}{2} = \left(1 - \frac{1}{r} - o(1)\right) \frac{n^2}{2} . $$
Với cận trên, tô màu $H$ bằng $r + 1$ màu. Khi đó $|V(H)| = t$ đỉnh của nó nằm trong $r + 1$ tập độc lập kích thước nhiều nhất $t$, nên $H$ là một đồ thị con của $K_{r+1}(t)$. Theo @thm:tur-erdos-stone, với mỗi $\varepsilon > 0$ và mọi $n$ đủ lớn, một đồ thị có $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ cạnh chứa $K_{r+1}(t)$ và do đó chứa $H$. Vậy $\operatorname{ex}(n, H) < (1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ với mọi $n$ đủ lớn.
:::

## Mật độ Turán

Tỉ số $\operatorname{ex}(n, H) / \binom{n}{2}$ là mật độ cạnh lớn nhất của một đồ thị không chứa $H$ trên $n$ đỉnh. Nó không tăng theo $n$. Lấy một đồ thị không chứa $H$ là $G$ trên $n$ đỉnh với $\operatorname{ex}(n, H)$ cạnh, và lần lượt bỏ từng đỉnh. Mỗi cạnh còn lại trong $n - 2$ đồ thị trong số $n$ đồ thị $G - v$, và mỗi $G - v$ đều không chứa $H$, nên $n \operatorname{ex}(n - 1, H) \ge (n - 2) \operatorname{ex}(n, H)$. Chia cho $n(n-1)(n-2)/2$ ta được khẳng định. Vậy giới hạn dưới đây tồn tại.

::: definition def:tur-turan-density (Mật độ Turán)
**Mật độ Turán** của một đồ thị $H$ là
$$ \pi(H) = \lim_{n \to \infty} \frac{\operatorname{ex}(n, H)}{\binom{n}{2}} . $$
:::

::: lean def:tur-turan-density
:::

Theo @thm:tur-erdos-simonovits, $\pi(H) = 1 - \frac{1}{\chi(H) - 1}$ với mọi $H$ có cạnh. Vậy $\pi(K_3) = \pi(C_5) = \pi(\text{đồ thị Petersen}) = \frac{1}{2}$, $\pi(K_4) = \frac{2}{3}$, và $\pi(H) = 0$ với $H$ hai phía. Các giá trị $1 - 1/r$ là những mật độ duy nhất có thể có. @fig:tur-erdos-stone cho các mật độ của ba đồ thị.

::: figure fig:tur-erdos-stone {fig=d3-tur-erdos-stone width=0.75}
Mật độ $\operatorname{ex}(n, H)/\binom{n}{2}$ với $4 \le n \le 40$. Với $K_4$ và $K_3$, các giá trị chính xác $t_3(n)$ và $\lfloor n^2/4 \rfloor$ giảm dần về các giới hạn $2/3$ và $1/2$. Với $C_4$, đường cong là cận trên của @exr:tur-reiman, và các chấm là các đồ thị cực $\operatorname{ER}_2$, $\operatorname{ER}_3$, $\operatorname{ER}_5$; cả hai đều dần về 0.
:::

Định lý giải quyết bậc thứ nhất của $\operatorname{ex}(n, H)$ cho mọi $H$ không hai phía. Với $H$ hai phía, nó chỉ nói $\operatorname{ex}(n, H) = o(n^2)$, và bậc thực sự là phần còn mở của lĩnh vực này. Erdős và Simonovits đã phỏng đoán rằng với mọi $H$ hai phía có một số hữu tỉ $\gamma \in [1, 2)$ với $\operatorname{ex}(n, H) = \Theta(n^{\gamma})$. Mục trước đã chỉ ra $\gamma = 3/2$ cho $C_4$.

::: check chk:tur-erdos-stone
1. Tìm $\pi(H)$ cho bánh xe $W_5$ (một chu trình 5 đỉnh và một đỉnh nối với mọi đỉnh của nó) và cho hình lập phương $Q_3$.
2. Dùng @thm:tur-erdos-simonovits để tìm $\lim_n \operatorname{ex}(n, K_{3,3,3}) / n^2$.
3. Cho một đồ thị $H$ với $\pi(H) = \pi(K_3)$ chứa $K_3$ và không phải là $K_3$.
:::
