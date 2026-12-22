---
title: "Định lý Mantel"
source: content/D3-graph-theory/08-turan/01-tur-mantel.md
source_hash: "f90e15ce"
translator: agent
reviewed_by: ""
---

Một đồ thị không có tam giác vẫn có thể có nhiều cạnh: đồ thị hai phía đầy đủ $K_{a,b}$ hoàn toàn không có chu trình lẻ, và nó có $ab$ cạnh. Mục này chỉ ra rằng không đồ thị nào không có tam giác làm tốt hơn $K_{a,b}$ tốt nhất.

## Số cực trị

::: definition def:tur-extremal-number (Số cực trị)
Cho $H$ là một đồ thị. Một đồ thị $G$ là [không chứa $H$]{.idx} nếu không đồ thị con nào của $G$ đẳng cấu với $H$. **Số cực trị** $\operatorname{ex}(n, H)$ là số cạnh lớn nhất của một đồ thị không chứa $H$ trên $n$ đỉnh. Một đồ thị không chứa $H$ trên $n$ đỉnh với $\operatorname{ex}(n, H)$ cạnh là một [đồ thị cực trị]{.idx} cho $H$.
:::

::: lean def:tur-extremal-number
:::

Ở đây “đồ thị con” không có nghĩa là đồ thị con cảm sinh. Một đồ thị chứa $C_4$ nếu nó có bốn đỉnh $a, b, c, d$ với các cạnh $ab$, $bc$, $cd$, $da$, bất kể $ac$ và $bd$ có là cạnh hay không. Mọi đồ thị trên $n$ đỉnh có nhiều nhất $\binom{n}{2}$ cạnh, nên $\operatorname{ex}(n, H) \le \binom{n}{2}$, với đẳng thức khi $H$ có nhiều hơn $n$ đỉnh.

## Ba cách chứng minh

::: theorem thm:tur-mantel (Định lý Mantel)
Một đồ thị trên $n$ đỉnh không có tam giác có nhiều nhất $\lfloor n^2/4 \rfloor$ cạnh. Đồ thị duy nhất không có tam giác và có $\lfloor n^2/4 \rfloor$ cạnh là $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$. Vậy $\operatorname{ex}(n, K_3) = \lfloor n^2/4 \rfloor$.
:::

::: lean thm:tur-mantel
:::

Cách chứng minh thứ nhất nhìn vào hai đầu mút của một cạnh. Nếu $uv$ là một cạnh của một đồ thị không có tam giác, thì không đỉnh nào kề với cả $u$ và $v$, như @fig:tur-mantel cho thấy. Vậy các lân cận $N(u)$ và $N(v)$ rời nhau, và $\deg u + \deg v \le n$.

::: figure fig:tur-mantel {fig=d3-tur-mantel width=0.62}
Một cạnh $uv$ trong một đồ thị không có tam giác. Các lân cận của $u$ và $v$ là hai tập đỉnh rời nhau, nên $\deg u + \deg v \le n$. Ở đây $\deg u + \deg v = 4 + 5 = 9$ và $n = 10$.
:::

::: proof
**Cách chứng minh thứ nhất, bằng quy nạp theo $n$.** Với $n \le 2$ cận đúng. Cho $n \ge 3$, và cho $G$ không có tam giác. Nếu $G$ không có cạnh, không có gì phải chứng minh. Ngược lại, lấy một cạnh $uv$. Đồ thị $G - u - v$ không có tam giác và có $n - 2$ đỉnh, nên nó có nhiều nhất $(n-2)^2/4$ cạnh. Số cạnh tại $u$ hoặc $v$ là $\deg u + \deg v - 1 \le n - 1$. Vậy
$$ e(G) \le \frac{(n-2)^2}{4} + n - 1 = \frac{n^2}{4} . $$
Vì $e(G)$ là số nguyên, $e(G) \le \lfloor n^2/4 \rfloor$.

**Cách chứng minh thứ hai, bằng tập độc lập lớn nhất.** Cho $A$ là một tập độc lập của $G$ có kích thước lớn nhất $\alpha$, và cho $B$ là tập $n - \alpha$ đỉnh còn lại. Với mỗi đỉnh $v$, tập $N(v)$ là độc lập, vì một cạnh bên trong $N(v)$ sẽ khép một tam giác với $v$. Vậy $\deg v \le \alpha$. Không cạnh nào có cả hai đầu mút trong $A$, nên mỗi cạnh có một đầu mút trong $B$, và
$$ e(G) \le \sum_{v \in B} \deg v \le (n - \alpha)\, \alpha \le \frac{n^2}{4} . $$ {#eq:tur-mantel-chain}
Bước cuối cùng là $(n - 2\alpha)^2 \ge 0$.

Bây giờ cho $e(G) = \lfloor n^2/4 \rfloor$. Khi đó $(n - \alpha) \alpha = \lfloor n^2/4 \rfloor$, nên $\alpha$ bằng $\lfloor n/2 \rfloor$ hoặc $\lceil n/2 \rceil$. Bất đẳng thức thứ nhất của @eq:tur-mantel-chain là đẳng thức, nên không cạnh nào có cả hai đầu mút trong $B$. Bất đẳng thức thứ hai là đẳng thức, nên mỗi đỉnh của $B$ có bậc $\alpha$ và kề với mọi đỉnh của $A$. Vậy $G$ là đồ thị hai phía đầy đủ với hai phía $A$ và $B$.
:::

Cách chứng minh thứ ba đếm các cạnh tại cả hai đầu mút của mọi cạnh. Mỗi đỉnh $v$ là đầu mút của $\deg v$ cạnh, nên
$$ \sum_{uv \in E} (\deg u + \deg v) = \sum_{v} (\deg v)^2 . $$ {#eq:tur-square-sum}
Theo bất đẳng thức Cauchy-Schwarz cho các vectơ $(\deg v)_v$ và $(1, \dots, 1)$, và theo bổ đề bắt tay (@thm:handshake),
$$ \sum_v (\deg v)^2 \ge \frac{1}{n} \Big( \sum_v \deg v \Big)^2 = \frac{4 e(G)^2}{n} . $$ {#eq:tur-cs-degrees}
Trong một đồ thị không có tam giác, mỗi số hạng ở vế trái của @eq:tur-square-sum nhiều nhất là $n$, nên $4e(G)^2/n \le n \, e(G)$, và $e(G) \le n^2/4$. Cùng phép đếm này cho nhiều hơn khi đồ thị có tam giác.

## Số tam giác khi vượt quá cận

::: proposition prop:tur-triangle-count (Nhiều cạnh cho nhiều tam giác) {lean="none: a long counting argument over the edges"}
Một đồ thị $G$ với $n$ đỉnh và $m$ cạnh có ít nhất $\dfrac{m (4m - n^2)}{3n}$ tam giác.
:::

::: proof
Với một cạnh $uv$, các tập $N(u)$ và $N(v)$ nằm trong một tập gồm $n$ đỉnh, nên chúng có chung ít nhất $\deg u + \deg v - n$ đỉnh. Mỗi láng giềng chung $w$ cho tam giác $uvw$. Lấy tổng trên các cạnh. Mỗi tam giác được đếm một lần cho mỗi cạnh trong ba cạnh của nó, nên theo @eq:tur-square-sum và @eq:tur-cs-degrees, số tam giác $T$ thỏa mãn
$$ 3T \ge \sum_{uv \in E} (\deg u + \deg v - n) = \sum_v (\deg v)^2 - mn \ge \frac{4m^2}{n} - mn . $$
:::

Với $n$ chẵn và $m = n^2/4 + 1$, cận này cho nhiều hơn $n/3$ tam giác. Vậy chỉ một cạnh vượt quá cận Mantel đã buộc có nhiều tam giác, chứ không phải một. Giá trị thật là $n/2$: Rademacher đã chứng minh rằng một đồ thị có $\lfloor n^2/4 \rfloor + 1$ cạnh có ít nhất $\lfloor n/2 \rfloor$ tam giác, và $K_{\lfloor n/2 \rfloor, \lceil n/2 \rceil}$ thêm một cạnh cho thấy cận này là chặt (@exr:tur-triangle-count).

::: check chk:tur-mantel
1. Tìm $\operatorname{ex}(5, K_3)$ và đồ thị cực trị.
2. Cách chứng minh thứ hai dùng điều $G$ không có tam giác ở đâu?
3. Một đồ thị có 6 đỉnh và 10 cạnh. Chứng minh rằng nó có ít nhất ba tam giác.
:::
