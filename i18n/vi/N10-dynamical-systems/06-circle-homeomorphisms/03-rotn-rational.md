---
title: Số quay hữu tỉ
source: content/N10-dynamical-systems/06-circle-homeomorphisms/03-rotn-rational.md
source_hash: "94c28ddc"
translator: agent
reviewed_by: ""
---

Một phép quay theo $p/q$ chỉ có các quỹ đạo tuần hoàn, tất cả đều có chu kỳ nguyên tố $q$. Một đồng phôi đường tròn có số quay $p/q$ có ít nhất một quỹ đạo tuần hoàn, và mọi quỹ đạo tuần hoàn của nó đều có chu kỳ nguyên tố $q$. Chúng nằm trên đường tròn theo thứ tự của một quỹ đạo của phép quay, và mọi quỹ đạo khác đều dần tới một trong số chúng.

## Điểm tuần hoàn

Ta viết các số hữu tỉ ở dạng tối giản, $p/q$ với $q \ge 1$. Hai bất đẳng thức trong bổ đề sau là công cụ của mục này.

::: lemma lem:rotn-compare (So sánh với một số hữu tỉ)
Cho $F$ là một phép nâng của một đồng phôi đường tròn, và cho $p$ và $q \ge 1$ là các số nguyên.

1. Nếu $F^q(x) \ge x + p$ với một $x$ nào đó, thì $\rho(F) \ge p/q$. Nếu $F^q(x) > x + p$ với mọi $x$, thì $\rho(F) > p/q$.
2. Nếu $F^q(x) \le x + p$ với một $x$ nào đó, thì $\rho(F) \le p/q$. Nếu $F^q(x) < x + p$ với mọi $x$, thì $\rho(F) < p/q$.
:::

::: proof
Giả sử $F^q(x) \ge x + p$. Vì $F^q$ tăng và giao hoán với các phép tịnh tiến nguyên, $F^{2q}(x) \ge F^q(x + p) = F^q(x) + p \ge x + 2p$, và bằng quy nạp $F^{jq}(x) \ge x + jp$. Khi đó $\rho(F) = \lim_j (F^{jq}(x) - x)/(jq) \ge p/q$. Nếu $F^q(x) - x - p > 0$ với mọi $x$, thì hàm liên tục có chu kỳ $1$ này có một giá trị nhỏ nhất dương $\delta$. Cùng phép quy nạp cho $F^{jq}(x) \ge x + j(p + \delta)$, và $\rho(F) \ge (p + \delta)/q$. Phần 2 cũng vậy, với các bất đẳng thức đổi chiều.
:::

::: theorem thm:rotn-rational (Số quay hữu tỉ)
Cho $f$ là một đồng phôi đường tròn và $p/q$ là một phân số tối giản.

1. Nếu $\rho(f) = p/q$ theo modulo $1$, thì $f$ có một điểm tuần hoàn có chu kỳ nguyên tố $q$, và với phép nâng $F$ có $\rho(F) = p/q$, điểm $x$ tuần hoàn đúng khi $F^q(x) = x + p$. Ngược lại, nếu $f$ có một điểm tuần hoàn có chu kỳ nguyên tố $q$, thì $\rho(f) = k/q$ theo modulo $1$ với một số nguyên $k$ nào đó nguyên tố cùng nhau với $q$.
2. Nếu $\rho(f) = p/q$, mọi điểm tuần hoàn của $f$ đều có chu kỳ nguyên tố $q$.
3. Nếu $\rho(f)$ vô tỉ, $f$ không có điểm tuần hoàn nào.
:::

::: proof
Cho $F$ là một phép nâng với $\rho(F) = p/q$, và đặt $G = F^q - p$. Đó là phép nâng của $f^q$ với $\rho(G) = q\rho(F) - p = 0$, theo @thm:rotn-rotation-number.

Ánh xạ $G$ có một điểm bất động. Nếu không, $G(x) - x$ có dấu không đổi, và theo @lem:rotn-compare với $q = 1$ và $p = 0$, hoặc $\rho(G) > 0$ hoặc $\rho(G) < 0$. Một điểm bất động của $G$ là một điểm với $F^q(x) = x + p$, và ảnh của nó trên đường tròn có $f^q(\pi(x)) = \pi(x)$. Vậy $f$ có một điểm tuần hoàn.

Bây giờ cho $\pi(x)$ là một điểm tuần hoàn bất kỳ của $f$, với $f^n(\pi(x)) = \pi(x)$ cho một $n \ge 1$. Khi đó $F^n(x) = x + k$ với một số nguyên $k$, nên $F^{jn}(x) = x + jk$, và $\rho(F) = k/n$. Vậy $k/n = p/q$, và $n = dq$ và $k = dp$ với một số nguyên $d \ge 1$. Khi đó $G^d(x) = F^{dq}(x) - dp = x$. Nếu $G(x) > x$, thì $G^2(x) > G(x)$, vì $G$ tăng, và cuối cùng $G^d(x) > x$. Điều này sai, và $G(x) < x$ cũng vậy. Vậy $G(x) = x$, tức là $F^q(x) = x + p$, và chu kỳ nguyên tố $r$ của $\pi(x)$ chia hết $q$. Tương tự, $F^r(x) = x + s$ cho $\rho(F) = s/r$, và $r = q$ vì $p/q$ tối giản. Điều này chứng minh 2 và phần còn lại của 1.

Nếu $f$ có một điểm tuần hoàn có chu kỳ nguyên tố $q$, lập luận trên cho $\rho(F) = k/q$ với một số nguyên $k$ nào đó, và $\rho(f)$ hữu tỉ. Điều này chứng minh 3 và chiều ngược lại trong 1, ở đó tử số nguyên tố cùng nhau với $q$: nếu $k/q = p'/q'$ với $q' < q$, thì theo phần 2 các điểm tuần hoàn sẽ có chu kỳ nguyên tố $q'$.
:::

Phần thứ nhất có trong Mathlib dưới tên `CircleDeg1Lift.translationNumber_eq_rat_iff`: với một phép nâng liên tục, số tịnh tiến bằng $m/n$ đúng khi $F^n(x) = x + m$ với một $x$ nào đó. Nói riêng, $\rho(f) = 0$ đúng khi $f$ có một điểm bất động.

## Thứ tự của một quỹ đạo tuần hoàn

Phép quay theo $p/q$ đẩy các điểm của một quỹ đạo lên trước $p$ vị trí trong số $q$ điểm của quỹ đạo, theo thứ tự vòng. Một quỹ đạo tuần hoàn của $f$ được sắp xếp theo cùng cách đó.

::: proposition prop:rotn-order (Các quỹ đạo được sắp thứ tự như với phép quay)
Cho $F$ là một phép nâng của một đồng phôi đường tròn với $\rho(F) = \rho$, và cho $x \in \mathbb{R}$. Nếu $\rho$ vô tỉ, thì với mọi số nguyên $n_1, m_1, n_2, m_2$
$$ F^{n_1}(x) + m_1 < F^{n_2}(x) + m_2 \iff n_1 \rho + m_1 < n_2 \rho + m_2 . $$ {#eq:rotn-order}
Nếu $\rho = p/q$ và $F^q(x) = x + p$, điều đó vẫn đúng khi thay cả hai bất đẳng thức ngặt bằng $\le$.
:::

::: proof
Cho $\rho$ vô tỉ, và giả sử $F^{n_1}(x) + m_1 < F^{n_2}(x) + m_2$. Đặt $y = F^{n_2}(x)$, $k = n_1 - n_2$ và $m = m_2 - m_1$. Khi đó $F^k(y) < y + m$. Nếu $k = 0$, thì $m > 0$ và khẳng định đúng. Nếu $k > 0$, hàm liên tục $F^k(z) - z - m$ không có không điểm, vì một không điểm sẽ là một điểm tuần hoàn và theo @thm:rotn-rational thì $\rho$ sẽ hữu tỉ. Hàm này âm tại $y$, nên nó âm ở mọi nơi. Theo @lem:rotn-compare, $\rho < m/k$, tức là $n_1 \rho + m_1 < n_2 \rho + m_2$. Nếu $k < 0$, đặt $z = F^k(y)$; khi đó $F^{-k}(z) > z - m$ với $-k > 0$, và tương tự $-k\rho > -m$, cùng một kết luận. Chiều ngược lại có được bằng cách đổi chỗ các chỉ số, vì không vế nào có thể là một đẳng thức: $F^{n_1}(x) + m_1 = F^{n_2}(x) + m_2$ với $n_1 \ne n_2$ sẽ làm cho $\pi(x)$ tuần hoàn. Trường hợp hữu tỉ là @exr:rotn-order.
:::

Vậy ánh xạ $n\rho + m \mapsto F^n(x) + m$ giữ nguyên thứ tự. Trên đường tròn điều này có nghĩa là các điểm $x_j = f^j(x)$ nối tiếp nhau theo cùng thứ tự vòng như các điểm $j\rho$ của quỹ đạo của $0$ dưới phép quay. Với một quỹ đạo tuần hoàn có $\rho = p/q$, điểm tiếp theo của quỹ đạo sau $x_0$, khi đi quanh đường tròn theo chiều dương, là $x_j$ với $jp \equiv 1 \pmod q$.

## Các quỹ đạo khác đi đâu

::: proposition prop:rotn-rational-limit (Mọi quỹ đạo đều dần tới một quỹ đạo tuần hoàn)
Cho $f$ là một đồng phôi đường tròn với $\rho(f) = p/q$. Với mọi điểm $x$, tập giới hạn $\omega$ $\omega(x)$ là một quỹ đạo tuần hoàn.
:::

::: proof
Cho $F$ là một phép nâng với $\rho(F) = p/q$ và $G = F^q - p$, như trong chứng minh của @thm:rotn-rational. Tập $\Phi$ các điểm bất động của nó đóng, khác rỗng và bất biến qua phép tịnh tiến một đoạn $1$. Cho $x \notin \Phi$, chẳng hạn $G(x) > x$, và cho $z$ là điểm nhỏ nhất của $\Phi$ ở trên $x$. Vì $G$ tăng, $x < G(x) < G(z) = z$, và bằng quy nạp $G^n(x)$ tăng và luôn ở dưới $z$. Giới hạn $w$ của nó thỏa mãn $G(w) = w$ do tính liên tục, nên $w \in \Phi$, và $w = z$. Trường hợp $G(x) < x$ cũng vậy. Vậy $f^{qn}(\pi(x))$ dần tới điểm tuần hoàn $\pi(z)$, và $f^{qn + j}(\pi(x))$ dần tới $f^j(\pi(z))$ với mỗi $j$. Do đó $\omega(x)$ là quỹ đạo của $\pi(z)$.
:::

@fig:rotn-periodic cho thấy điều này với một thành viên của họ Arnold có số quay $\frac25$. Nó có hai quỹ đạo tuần hoàn, một quỹ đạo hút và một quỹ đạo đẩy. Mọi quỹ đạo khác rời quỹ đạo đẩy và tiến lại gần quỹ đạo hút. Mọi quỹ đạo, tuần hoàn hay không, đều đi qua năm cung giữa các điểm của quỹ đạo hút theo thứ tự của phép quay theo $\frac25$.

::: figure fig:rotn-periodic {fig=n10-rotn-periodic panels=2 width=1.0}
Ánh xạ $f_{\omega, K}$ của @eq:rotn-arnold với $\omega = 0.405$ và $K = 0.9$, có $\rho = \frac25$. (a) Đồ thị của $F^5(x) - x - 2$ trên $[0, 1]$. Năm không điểm có hệ số góc âm của nó tạo thành chu trình $5$ điểm hút, đi qua $0.0322$, và năm không điểm có hệ số góc dương tạo thành một chu trình $5$ điểm đẩy. (b) Chu trình hút trên đường tròn, các điểm được đánh số theo thứ tự của quỹ đạo: mỗi bước đi lên trước hai vị trí trong số năm điểm, như phép quay theo $\frac25$.
:::

@thm:rotn-rational là lý do số quay có thể được tính chính xác trong nhiều trường hợp: một khi đã tìm được một quỹ đạo tuần hoàn thì ta biết số quay. Nó cũng là lý do số quay rất thường hữu tỉ với một họ ánh xạ, điều mà @sec:rotn-staircase làm cho chính xác.

::: check chk:rotn-rational
1. Một đồng phôi đường tròn có một điểm có chu kỳ nguyên tố $6$. Số quay của nó có thể bằng bao nhiêu?
2. Một đồng phôi đường tròn có thể có một điểm bất động và một điểm có chu kỳ nguyên tố $2$ không?
3. Một quỹ đạo tuần hoàn với $\rho = \frac37$ là $x_0, \ldots, x_6$. Điểm nào theo sau $x_0$ theo chiều dương trên đường tròn?
:::
