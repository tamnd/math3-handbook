---
title: Một hàm liên tục không có đạo hàm
source: content/N1-calculus/14-function-series/06-fs-nowhere-differentiable.md
source_hash: "6eb4a84d"
translator: agent
reviewed_by: ""
---

Hàm $|x|$ liên tục và không có đạo hàm tại 0. Cộng các bản sao tịnh tiến của nó, như $|x| + |x - 1| + |x - 2|$, cho thêm điểm góc, nhưng chỉ hữu hạn điểm góc. Cho đến giữa thế kỷ mười chín, nhiều nhà toán học tin rằng một hàm liên tục có đạo hàm tại hầu hết các điểm. Năm 1872, Weierstrass đưa ra một phản ví dụ: tổng của một chuỗi các sóng côsin, mỗi bước nhanh hơn và nhỏ hơn. @fig:fs-weierstrass-function vẽ các tổng riêng của nó.

::: figure fig:fs-weierstrass-function {fig=n1-weierstrass-function width=1}
Các tổng riêng của hàm Weierstrass $W(x) = \sum_{k \ge 0} 2^{-k} \cos(3^k \pi x)$ trên $[0, 2]$. (a) Tổng của 1 (chấm chấm), 2 (nét đứt) và 3 (nét liền) số hạng đầu. Mỗi số hạng mới thêm số sóng gấp ba với chiều cao bằng một nửa. (b) Tổng của 6 số hạng đầu. Các số hạng còn lại có tổng không vượt quá $2^{-6} + 2^{-7} + \cdots = 2^{-5}$, nên đồ thị này cách đồ thị của $W$ không quá $0.032$.
:::

Tiêu chuẩn M với $M_k = 2^{-k}$ chỉ ra ngay rằng $W$ liên tục. Chứng minh rằng nó không có đạo hàm thì khó hơn (@exr:fs-weierstrass-nowhere). Ta chứng minh cùng kết quả đó cho một hàm xây dựng từ hàm răng cưa thay cho hàm côsin, vì khi đó các hệ số góc dễ đếm. Gọi $s(x)$ là khoảng cách từ $x$ đến số nguyên gần nhất. Vậy $s(x) = x$ trên $[0, \tfrac12]$, $s(x) = 1 - x$ trên $[\tfrac12, 1]$, và $s(x + 1) = s(x)$. Trên mỗi khoảng $[\tfrac m2, \tfrac{m+1}2]$ với $m$ nguyên, $s$ là hàm tuyến tính với hệ số góc $1$ hoặc $-1$.

::: definition def:fs-takagi (Hàm Takagi)
**Hàm Takagi** là
$$ T(x) = \sum_{k=0}^\infty \frac{s(2^k x)}{2^k} , \qquad x \in \mathbb{R} . $$ {#eq:fs-takagi}
:::

::: lean def:fs-takagi
:::

Các số hạng thỏa $0 \le s(2^k x)/2^k \le 2^{-k-1}$, và $\sum_{k \ge 0} 2^{-k-1} = 1$, nên chuỗi hội tụ tại mỗi $x$ và $0 \le T(x) \le 1$. Mỗi số hạng liên tục, vì $|s(x) - s(y)| \le |x - y|$: với mỗi số nguyên $m$, $|x - m| \le |x - y| + |y - m|$, nên $s(x) \le |x - y| + s(y)$, và tương tự khi đổi vai trò của $x$ và $y$. Theo @cor:fs-termwise, $T$ liên tục trên mỗi $[a, b]$, do đó trên $\mathbb{R}$. Đồ thị của nó ở @fig:fs-blancmange.

::: example ex:fs-takagi-values (Các giá trị của hàm Takagi)
1. $T(0) = 0$, và $T(x + 1) = T(x)$, vì $2^k$ là số nguyên.
2. $T(\tfrac12) = s(\tfrac12) = \tfrac12$, vì $2^k \cdot \tfrac12$ là số nguyên khi $k \ge 1$. Tương tự, $T(\tfrac14) = s(\tfrac14) + \tfrac12 s(\tfrac12) = \tfrac14 + \tfrac14 = \tfrac12$.
3. $T(\tfrac13) = \tfrac23$. Với mỗi $k$, số $2^k$ chia cho 3 dư 1 hoặc 2, nên $s(2^k/3) = \tfrac13$, và $T(\tfrac13) = \tfrac13 \sum_{k \ge 0} 2^{-k} = \tfrac23$. Đây là giá trị lớn nhất của $T$ [@allaart2012].
:::

::: figure fig:fs-blancmange {fig=n1-blancmange width=1}
Hàm Takagi. (a) Các tổng $T_1$, $T_2$ và $T_3$ của 1, 2 và 3 số hạng đầu của @eq:fs-takagi (nét đứt, chấm chấm, gạch chấm), và $T$ (nét liền). Mỗi tổng riêng là một đường gấp khúc; các điểm góc không bao giờ dừng. (b) $T$ trên $[\tfrac14, \tfrac12]$. Ở đó $T(\tfrac14 + \tfrac t4) = \tfrac12 + \tfrac14 T(t)$ với $t \in [0, 1]$, nên khung này chứa một bản sao của toàn bộ đồ thị, cao bằng một phần tư, đặt trên đường nét đứt ở độ cao $\tfrac12$.
:::

Để chỉ ra rằng $T$ không có đạo hàm, ta so sánh hệ số góc của các dây cung. Một dây cung của một hàm khả vi có hai đầu nằm ở hai phía của $x$ thì có hệ số góc gần $f'(x)$.

::: lemma lem:fs-straddle (Dây cung vắt qua một điểm)
Cho $f$ khả vi tại $x$, và cho $u_n \le x \le v_n$ với $u_n < v_n$ và $v_n - u_n \to 0$. Khi đó
$$ \frac{f(v_n) - f(u_n)}{v_n - u_n} \to f'(x) . $$
:::

::: proof
Với $y \ne x$, đặt $r(y) = \dfrac{f(y) - f(x)}{y - x} - f'(x)$, và đặt $r(x) = 0$. Theo @def:derivative, $r(y) \to 0$ khi $y \to x$, và $f(y) = f(x) + f'(x)(y - x) + r(y)(y - x)$ với mọi $y$. Lấy đẳng thức này tại $y = v_n$ trừ đi đẳng thức tại $y = u_n$, rồi chia cho $v_n - u_n$:
$$ \frac{f(v_n) - f(u_n)}{v_n - u_n} - f'(x) = r(v_n)\frac{v_n - x}{v_n - u_n} + r(u_n)\frac{x - u_n}{v_n - u_n} . $$
Cả hai phân thức đều nằm trong $[0, 1]$, nên vế phải có giá trị tuyệt đối không vượt quá $|r(v_n)| + |r(u_n)|$. Vì $|v_n - x| \le v_n - u_n$ và $|x - u_n| \le v_n - u_n$, cả $u_n$ và $v_n$ đều dần tới $x$, nên $r(u_n) \to 0$ và $r(v_n) \to 0$ theo @cor:cont-sequential.
:::

::: lean lem:fs-straddle
:::

::: theorem thm:fs-takagi-nowhere (Hàm Takagi không có đạo hàm)
Hàm Takagi $T$ liên tục trên $\mathbb{R}$, và không khả vi tại bất kỳ điểm nào của $\mathbb{R}$.
:::

::: proof
Tính liên tục đã được chứng minh ở trên. Cố định $x \in \mathbb{R}$, và với $n \ge 1$, gọi $j_n$ là số nguyên thỏa $u_n = j_n/2^n \le x < (j_n + 1)/2^n = v_n$. Gọi $D_n$ là hệ số góc của $T$ giữa $u_n$ và $v_n$. Theo @eq:fs-takagi,
$$ D_n = \frac{T(v_n) - T(u_n)}{2^{-n}} = \sum_{k=0}^\infty 2^{n-k} \big( s(2^k v_n) - s(2^k u_n) \big) . $$
Với $k \ge n$, các số $2^k u_n$ và $2^k v_n$ là số nguyên, nên số hạng bằng 0. Với $k < n$, các điểm $2^k u_n$ và $2^k v_n$ là hai bội liên tiếp của $2^{k-n}$. Mỗi số dạng $\tfrac m2$ là một bội của $2^{k-n}$, vì $n - k \ge 1$, nên không có số dạng $\tfrac m2$ nào nằm thực sự giữa hai điểm này. Do đó $s$ tuyến tính trên khoảng giữa chúng, với hệ số góc $\pm 1$, và $s(2^k v_n) - s(2^k u_n) = \pm 2^{k-n}$. Vậy
$$ D_n = \sum_{k=0}^{n-1} (\pm 1) , $$
một tổng của $n$ số hạng, mỗi số hạng bằng $1$ hoặc $-1$. Một tổng như vậy là số nguyên chẵn khi $n$ chẵn và là số nguyên lẻ khi $n$ lẻ. Vậy $D_{n+1} - D_n$ là một số nguyên lẻ, và $|D_{n+1} - D_n| \ge 1$ với mọi $n$. Dãy $(D_n)$ không phải là dãy Cauchy, nên nó không có giới hạn. Nếu $T$ có đạo hàm tại $x$, @lem:fs-straddle sẽ cho $D_n \to T'(x)$. Do đó $T$ không có đạo hàm tại $x$.
:::

::: lean thm:fs-takagi-nowhere
:::

Với $x = \tfrac13$, các hệ số góc đầu tiên là $D_1, \dots, D_6 = 1, 0, 1, 0, 1, 0$, và với $x = 0$, chúng là $D_n = n$. Trong cả hai trường hợp, các dây cung gần $x$ không ổn định về một hệ số góc. Mỗi khung của đồ thị chứa một bản sao của toàn bộ đồ thị, như ở @fig:fs-blancmange (b), nên các điểm góc lặp lại ở mọi tỉ lệ.

::: pitfall pit:fs-chord-straddle
@lem:fs-straddle cần các dây cung có hai đầu ở hai phía của $x$. Với các dây cung nằm về một phía, hệ số góc có thể không dần tới $f'(x)$. Cho $f(x) = x^2 \sin(1/x)$ với $x \ne 0$ và $f(0) = 0$, với $\sin$ lấy từ Chương 16. Khi đó $|f(x)| \le x^2$ cho $f'(0) = 0$. Với $u_n = 1/(2\pi n + \pi/2)$ và $v_n = 1/(2\pi n - \pi/2)$, cả hai đều dương, ta có $f(u_n) = u_n^2$ và $f(v_n) = -v_n^2$, và hệ số góc của các dây cung dần tới $-2/\pi$, không phải 0 (@exr:fs-one-sided-chords). Vậy trong chứng minh ở trên, các điểm $u_n \le x < v_n$ phải nằm ở hai phía của $x$.
:::

::: check chk:fs-nowhere-differentiable
1. Tính $T(\tfrac18)$ và $T(\tfrac34)$.
2. Tính các hệ số góc $D_1$, $D_2$ và $D_3$ của chứng minh với $x = 0$.
3. Vì sao tiêu chuẩn M chỉ ra rằng hàm Weierstrass $W$ của @fig:fs-weierstrass-function liên tục?
:::
