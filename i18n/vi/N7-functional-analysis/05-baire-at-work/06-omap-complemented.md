---
title: Không gian con có bù
source: content/N7-functional-analysis/05-baire-at-work/06-omap-complemented.md
source_hash: "b3c7c598"
translator: agent
reviewed_by: ""
---

Chương 1 đã chỉ ra rằng ảnh của một phép chiếu bị chặn là một không gian con có bù (@def:bsp-complemented), và đã hứa chứng minh chiều ngược lại. Định lý đồ thị đóng chứng minh điều đó.

::: theorem thm:omap-complemented (Không gian con có bù và phép chiếu)
Cho $X$ là một không gian Banach.

1. Cho $P \colon X \to X$ tuyến tính với $P^2 = P$. Nếu ảnh và hạt nhân của $P$ đóng, thì $P$ bị chặn.
2. Một không gian con đóng $M$ của $X$ có bù khi và chỉ khi nó là ảnh của một phép chiếu bị chặn.
:::

::: proof
1. Gọi $M$ là ảnh và $N$ là hạt nhân của $P$. Mỗi $x$ bằng $P x + (x - P x)$ với $P x \in M$ và $x - P x \in N$. Cho $x_k \to x$ và $P x_k \to y$. Khi đó $y \in M$, vì $M$ đóng, và $x_k - P x_k \to x - y$ nằm trong $N$, vì $N$ đóng. Vậy $P x = P y + P(x - y) = y$. Đồ thị của $P$ đóng, và @thm:omap-closed-graph cho thấy $P$ bị chặn.
2. Chương 1 đã chứng minh rằng ảnh của một phép chiếu bị chặn là có bù. Ngược lại, cho $X = M + N$ với $N$ đóng và $M \cap N = \{0\}$. Mỗi $x$ viết được thành $m + n$ theo đúng một cách, và $P(m + n) = m$ là một phép chiếu tuyến tính có ảnh $M$ và hạt nhân $N$. Theo phần 1, nó bị chặn.
:::

::: lean thm:omap-complemented
:::

Phần 1 cần hạt nhân đóng. Cho $X$ là một không gian Banach vô hạn chiều, cho $\varphi$ là một phiếm hàm tuyến tính không bị chặn trên $X$ như trong @exr:bop-unbounded-functional, và chọn $x_0$ với $\varphi(x_0) = 1$. Khi đó $P x = \varphi(x) x_0$ có $P^2 x = \varphi(x) \varphi(x_0) x_0 = P x$, và ảnh của nó là đường thẳng đóng đi qua $x_0$. Hạt nhân của nó là hạt nhân của $\varphi$, vốn không đóng. Và $P$ không bị chặn, vì $\lVert P x \rVert = |\varphi(x)| \, \lVert x_0 \rVert$.

Chuẩn của phép chiếu phụ thuộc vào góc giữa $M$ và $N$. Cho $M$ là trục thứ nhất của $\mathbb{R}^2$ với chuẩn Euclid, và $N$ là đường thẳng tạo với nó góc $30^\circ$. Phép chiếu lên $M$ dọc theo $N$ là $P(x, y) = (x - \sqrt{3} \, y, 0)$. Theo bất đẳng thức Cauchy-Schwarz, $|x - \sqrt3 \, y| \le 2 \lVert (x, y) \rVert$, với dấu bằng tại $v = (\frac12, -\frac{\sqrt3}{2})$. Vậy $\lVert P \rVert = 2$, như @fig:omap-projection cho thấy. Góc nhỏ hơn cho chuẩn lớn hơn, và khi góc co về $0$, chuẩn tăng không bị chặn.

::: figure fig:omap-projection {fig=n7-omap-projection width=0.55}
Phép chiếu $P$ của $\mathbb{R}^2$ lên đường thẳng $M$ dọc theo đường thẳng $N$ tạo góc $30^\circ$. Vectơ đơn vị $v$ đi tới $P v = (2, 0)$, nên $\lVert P \rVert = 2$.
:::

Để có một ví dụ trong không gian Banach, cho $M$ và $N$ là tập các hàm chẵn và tập các hàm lẻ trong $C[-1, 1]$. Cả hai đều đóng, $M \cap N = \{0\}$, và $f(x) = \frac12 \big( f(x) + f(-x) \big) + \frac12 \big( f(x) - f(-x) \big)$. Phép chiếu lên $M$ dọc theo $N$ có chuẩn $1$, vì $\frac12 |f(x) + f(-x)| \le \lVert f \rVert_\infty$, với dấu bằng khi $f = 1$.

Trong một không gian Hilbert, mỗi không gian con đóng $M$ đều có bù, nhờ phép chiếu trực giao $P_M$ của @prop:hilb-projection-operator, với phần bù $M^\perp$ và $\lVert P_M \rVert = 1$. Ngược lại, một phép chiếu $P$ trên một không gian Hilbert với $\lVert P \rVert \le 1$ là trực giao. Cho $m$ thuộc ảnh và $n$ thuộc hạt nhân của nó. Với mỗi số thực $t$, $P(m + t n) = m$, nên
$$ \lVert m \rVert^2 \le \lVert m + t n \rVert^2 = \lVert m \rVert^2 + 2 t \langle m, n \rangle + t^2 \lVert n \rVert^2 . $$
Tam thức bậc hai theo $t$ này đạt giá trị nhỏ nhất tại $t = 0$, nên đạo hàm $2 \langle m, n \rangle$ của nó tại $0$ bằng $0$.

Trong một không gian Banach, mỗi không gian con hữu hạn chiều đều có bù (@prop:hahn-finite-complemented), và mỗi không gian con đóng có đối chiều hữu hạn cũng vậy (@prop:bsp-finite-codim). Chương 1 đã chiếu $c$ lên $c_0$. Trong không gian lớn hơn $\ell^\infty$, không có phép chiếu nào lên $c_0$ bị chặn. Phillips chứng minh điều này năm 1940: $c_0$ không có bù trong $\ell^\infty$ [@phillips1940]. Ta bỏ qua chứng minh, mà [@albiackalton2016, Chapter 2] trình bày.

## Mọi phần bù đều đẳng cấu

Một không gian con đóng có thể có nhiều phần bù đóng, nhưng định lý toán tử ngược bị chặn cho thấy chúng đều đẳng cấu với nhau. Cho $X = M + N$ với $M$ và $N$ đóng và $M \cap N = \{0\}$. Ánh xạ $J n = [n]$ từ $N$ vào không gian thương $X / M$ là tuyến tính và bị chặn, với $\lVert [n] \rVert \le \lVert n \rVert$. Nó là đơn ánh, vì $[n] = 0$ nghĩa là $n \in M \cap N$. Nó là toàn ánh, vì $[m + n] = [n]$. Cả $N$ và $X / M$ đều là không gian Banach (@thm:bsp-quotient-banach), nên $J$ là một đẳng cấu theo @thm:omap-bounded-inverse. Vậy mỗi phần bù đóng của $M$ đều đẳng cấu với $X / M$. Trong ví dụ của @fig:omap-projection, chuẩn của $[n]$ là khoảng cách từ $n$ tới $M$, và $\lVert J^{-1} \rVert = 2$, bằng chuẩn của $P$.

::: check chk:omap-complemented
1. Trong $\mathbb{R}^2$ với chuẩn $\lVert \cdot \rVert_\infty$, tìm chuẩn của phép chiếu lên trục thứ nhất dọc theo đường thẳng $y = 2 x$.
2. Cho $P$ là một phép chiếu bị chặn. Chứng minh rằng $I - P$ là một phép chiếu bị chặn có ảnh là hạt nhân của $P$.
3. Chứng minh phần 1 của @thm:omap-complemented dùng tính đầy đủ của $X$ ở đâu?
:::
