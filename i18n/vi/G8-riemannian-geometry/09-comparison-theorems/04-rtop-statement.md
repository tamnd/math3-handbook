---
title: "Định lý Toponogov"
source: content/G8-riemannian-geometry/09-comparison-theorems/04-rtop-statement.md
source_hash: "fe006107"
translator: agent
reviewed_by: ""
---

## Hai dạng

::: theorem thm:rtop-toponogov (Toponogov)
Cho $M$ là một đa tạp Riemann đầy đủ, liên thông, có số chiều $n \ge 2$ với $K \ge k$. Mọi đường trắc địa dưới đây có tốc độ đơn vị.

1. *Bản lề.* Cho $\gamma \colon [0, a] \to M$ là một đường trắc địa ngắn nhất từ $q$ đến $p$, và cho $c \colon [0, b] \to M$ là một đường trắc địa bất kỳ xuất phát từ $q$, với $b \le D_k$. Gọi $\alpha$ là góc giữa $\gamma'(0)$ và $c'(0)$. Khi đó
$$ d(p, c(b)) \le \operatorname{side}_k(a, b, \alpha) . $$ {#eq:rtop-toponogov}
2. *Tam giác.* Cho ba điểm khác nhau của $M$ được nối bởi ba đường trắc địa ngắn nhất, với chu vi nhỏ hơn $2D_k$. Khi đó có một tam giác trong $M_k^2$ có cùng các cạnh, và mỗi góc của tam giác trong $M$ ít nhất bằng góc của tam giác trong $M_k^2$ tại cùng vị trí.
:::

Đây là **định lý Toponogov** (@fig:rtop-toponogov). Nếu $k \le 0$, thì $D_k = \infty$, và các điều kiện $b \le D_k$ và về chu vi là hiển nhiên đúng. Trong phần 1, ta có $a \le D_k$ theo @thm:svar-bonnet-myers, nên $\operatorname{side}_k(a, b, \alpha)$ xác định.

Trong phần 2, tam giác trong $M_k^2$ tồn tại: mỗi cạnh không dài hơn tổng của hai cạnh kia, nên nó không quá một nửa chu vi và nhỏ hơn $D_k$. Khi đó @prop:rtop-cosines cho các góc.

::: lemma lem:rtop-equivalent (Hai dạng tương đương với nhau)
Cho $0 < a, b < D_k$, và cho $d > 0$ thỏa mãn $|a - b| \le d \le a + b$ và $a + b + d < 2D_k$. Khi đó với $\alpha \in [0, \pi]$
$$ d \le \operatorname{side}_k(a, b, \alpha) \quad \Longleftrightarrow \quad \alpha \ge \angle_k(a, b, d) . $$ {#eq:rtop-equivalent}
:::

Chứng minh là @exr:rtop-equivalent. Giả sử phần 1 đúng. Lấy hai cạnh của một tam giác như trong phần 2, có độ dài $a$ và $b$ và góc $\alpha$ giữa chúng, và gọi $d$ là độ dài của cạnh thứ ba. Theo phần 1, $d \le \operatorname{side}_k(a, b, \alpha)$, nên $\alpha \ge \angle_k(a, b, d)$. Điều này chứng minh phần 2. Vậy trong mục tiếp theo chỉ còn phần 1.

## Vai trò của các giả thiết

*Một cạnh là ngắn nhất.* Cạnh kia có thể là một đường trắc địa bất kỳ, kể cả một đường không ngắn nhất. Nhưng nếu không cạnh nào ngắn nhất, thì định lý sai. Trên mặt cầu bán kính $\frac23$, ta có $K = \frac94 \ge 1$. Hai đường trắc địa có độ dài $\pi$ xuất phát từ một điểm và tạo góc vuông kết thúc ở khoảng cách $\frac{\pi}{3}$. Mô hình với $k = 1$ cho $0$ (@exr:rtop-long-sides).

*Độ dài của cạnh kia.* Với $k = 1$ và $b = 2\pi$, cạnh $c$ trong mô hình khép kín, và khoảng cách giữa hai đầu mút trong $S^2$ là $a$. Trên mặt cầu bán kính $\frac23$, điểm $c(2\pi)$ là $-q$. Khoảng cách từ nó đến $p$ là $\frac{2\pi}{3} - a$, và số này lớn hơn $a$ khi $a < \frac{\pi}{3}$.

*Chu vi.* Với $K \ge k > 0$, chu vi của một tam giác có các cạnh là đường trắc địa ngắn nhất luôn không quá $2D_k$. @exr:rtop-perimeter chứng minh điều này bằng các phương pháp của mục tiếp theo. Nếu chu vi là $2D_k$ và các cạnh ngắn hơn $D_k$, thì tam giác trong mô hình là một đường tròn lớn và mọi góc của nó đều là $\pi$.

*Số chiều.* Với $n = 1$ không có mặt phẳng nào, và $K \ge k$ không nói gì. Một đường tròn có độ dài $10$ có các đường trắc địa ngắn nhất có độ dài $5 > \pi$.

*Tính đầy đủ.* Chứng minh cần các đường trắc địa ngắn nhất từ $p$ đến mọi điểm của $c$.

## Ví dụ

::: example ex:rtop-paraboloid-hinge (Một bản lề trên một mặt paraboloid)
Lấy mặt paraboloid $z = \frac12(x^2 + y^2)$, điểm thấp nhất $q$ của nó, và bản lề có các cạnh $1$, $1$ và góc $60°$. Các cạnh là các kinh tuyến, và chúng ngắn nhất. Độ cong là $1$ tại $q$ và dương ở mọi nơi. Vậy $k = 0$ cho $d \le 1$. Một chương trình (@sec:rtop-computing) tìm được $d = 0.910548$. Số này cũng lớn hơn $0.86851$, giá trị ứng với độ cong $1$.
:::

::: figure fig:rtop-toponogov {fig=g8-rtop-toponogov width=1.0}
(a) Một tam giác có các cạnh là đường trắc địa ngắn nhất trên mặt ellipsoid có các bán trục $1$, $1.2$, $1.5$, trong đó $K \ge 0.30864$. Hai cạnh có độ dài $1$, cạnh thứ ba có độ dài $0.92143$. Các góc là $60°$, $69.60°$ và $68.15°$. (b) Tam giác có cùng các cạnh trong mặt phẳng mô hình với $k = 0.30864$, trên một mặt cầu bán kính $1.8$. Các góc của nó nhỏ hơn: $57.37°$, $65.07°$ và $65.07°$.
:::

::: example ex:rtop-cpn (Đẳng thức theo một số hướng)
Trong $\mathbb{C}P^n$, $n \ge 2$, ta có $K \ge 1$. Lấy hai đường trắc địa $[\cos t \, z + \sin t \, w]$ và $[\cos t \, z + \sin t \, w']$ có độ dài $a < \frac{\pi}{2}$. Ở đây $z$, $w$, $w'$ là các vectơ đơn vị, cả $w$ và $w'$ nằm ngang tại $z$, và $w' \perp w$ đối với tích trong thực. Hai đầu mút cách nhau một khoảng $\arccos |\cos^2 a + \sin^2 a \, \langle w, w' \rangle_{\mathbb{C}}|$ (@ex:rgeo-cpn). Nếu $\langle w, w' \rangle_{\mathbb{C}} = 0$, thì khoảng cách là $\arccos(\cos^2 a) = \operatorname{side}_1(a, a, \frac{\pi}{2})$. Vậy đẳng thức xảy ra. Nếu $w' = iw$, thì khoảng cách là $\arccos \sqrt{\cos^4 a + \sin^4 a}$, và số này nhỏ hơn. Đó là $\operatorname{side}_4(a, a, \frac{\pi}{2})$: bản lề nằm trong một $\mathbb{C}P^1$, tức là một mặt cầu bán kính $\frac12$.
:::

::: check chk:rtop-statement
1. Cho $K \ge 0$, cho $\gamma$ là một đường trắc địa ngắn nhất có độ dài $3$ và $c$ là một đường trắc địa có độ dài $4$, với một góc vuông. Khoảng cách lớn nhất có thể có giữa hai đầu mút là bao nhiêu?
2. Một tam giác có các cạnh là đường trắc địa ngắn nhất có độ dài $1$ nằm trên một đa tạp với $K \ge 1$. Bạn biết gì về các góc của nó?
3. Định lý có nói gì khi $K \le k$ không?
:::
