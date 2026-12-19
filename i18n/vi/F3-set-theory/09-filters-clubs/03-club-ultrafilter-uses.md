---
title: Siêu lọc trong ứng dụng
source: content/F3-set-theory/09-filters-clubs/03-club-ultrafilter-uses.md
source_hash: "8a68c7e3"
translator: agent
reviewed_by: ""
---

Một siêu lọc trên $\omega$ quyết định, với mỗi tính chất của các số tự nhiên, xem “hầu hết” các $n$ có tính chất đó hay không. Mục này dùng quyết định đó hai lần: để cho mỗi dãy bị chặn một giới hạn, và để tìm một tập vô hạn trên đó một phép tô màu các cặp là hằng.

## Giới hạn theo một siêu lọc

Cho $U$ là một siêu lọc trên $\omega$, và cho $(x_n)$ là một dãy số thực. Một số thực $L$ là một *giới hạn của* $(x_n)$ *theo* $U$ nếu tập $\{n : |x_n - L| < \varepsilon\}$ thuộc $U$ với mỗi $\varepsilon > 0$. Khi đó ta viết $L = \lim_U x_n$. Nếu $U$ là bộ lọc Fréchet thì đây là giới hạn thông thường. Một siêu lọc lớn hơn, nên nhiều dãy hơn có giới hạn theo nó.

::: example ex:club-ultralimit (Mỗi dãy bị chặn có một giới hạn theo $U$)
Cho $(x_n)$ bị chặn, với mỗi $x_n$ nằm trong một khoảng $[a_0, b_0]$. Khi đó $(x_n)$ có đúng một giới hạn theo $U$.

*Sự tồn tại.* Ta chia đôi khoảng hết lần này đến lần khác. Giả sử tập $I_k = \{n : x_n \in [a_k, b_k]\}$ thuộc $U$; điều này đúng với $k = 0$, vì $I_0 = \omega$. Gọi $m$ là trung điểm của $[a_k, b_k]$. Khi đó $I_k$ là hợp của hai tập các $n$: tập có $x_n \in [a_k, m]$ và tập có $x_n \in [m, b_k]$. Theo phần 3 của @prop:club-ultrafilter-char, một trong hai tập thuộc $U$, và ta lấy nửa tương ứng làm $[a_{k+1}, b_{k+1}]$. Các khoảng lồng nhau co lại thành một điểm $L$. Với $\varepsilon > 0$, lấy $k$ với $b_k - a_k < \varepsilon$. Mỗi $n \in I_k$ có $|x_n - L| < \varepsilon$, nên tập các $n$ này thuộc $U$.

*Tính duy nhất.* Nếu $L \ne L'$ đều là giới hạn, đặt $\varepsilon = |L - L'| / 2$. Các tập $\{n : |x_n - L| < \varepsilon\}$ và $\{n : |x_n - L'| < \varepsilon\}$ rời nhau và đều thuộc $U$. Giao $\emptyset$ của chúng thuộc $U$, điều này không thể xảy ra.
:::

Giới hạn theo $U$ có các tính chất của giới hạn thông thường. Giới hạn của một tổng là tổng các giới hạn, và giới hạn của một tích là tích các giới hạn: trong mỗi trường hợp, hãy lấy giao của hai tập thuộc $U$. Nếu $U = \langle \{k\} \rangle$ là bộ lọc chính thì $\lim_U x_n = x_k$, và điều này không thú vị. Nếu $U$ không chính và $x_n \to L$ theo nghĩa thông thường thì $\lim_U x_n = L$, vì $U$ chứa mỗi tập có phần bù hữu hạn. Với một dãy không có giới hạn thông thường, siêu lọc sẽ chọn. Nếu $x_n = (-1)^n$ thì $\lim_U x_n = 1$ nếu $U$ chứa các số chẵn, và bằng $-1$ nếu không. @fig:club-ultralimit cho thấy một ví dụ thứ hai.

::: figure fig:club-ultralimit {fig=f3-club-ultralimit width=0.85}
Dãy $x_n = (-1)^n (1 + 1/(n + 1))$, với $U$ là một siêu lọc không chính chứa các số chẵn. Dải là $|x - 1| < \varepsilon$ với $\varepsilon = 0.15$. Các số hạng nằm trong dải, được tô màu, có chỉ số thuộc $U$, nên $\lim_U x_n = 1$.
:::

## Định lý Ramsey cho các cặp

Với một tập $X$, gọi $[X]^2$ là tập các tập con hai phần tử của $X$. Một *phép tô màu* các cặp của $\omega$ là một hàm $c : [\omega]^2 \to \{0, 1\}$. Ta viết $c(n, m)$ thay cho $c(\{n, m\})$. Một tập $H \subseteq \omega$ là *thuần nhất* đối với $c$ nếu $c$ là hằng trên $[H]^2$.

::: theorem thm:club-ramsey (Định lý Ramsey cho các cặp)
Với mỗi phép tô màu $c : [\omega]^2 \to \{0, 1\}$, có một tập vô hạn $H \subseteq \omega$ thuần nhất đối với $c$.
:::

::: proof
Cho $U$ là một siêu lọc không chính trên $\omega$, lấy từ @thm:club-ultrafilter-exists. Với $n \in \omega$ và $i \in \{0, 1\}$, đặt $R^i_n = \{m > n : c(n, m) = i\}$. Hai tập $R^0_n$ và $R^1_n$ rời nhau, và hợp $\{m : m > n\}$ của chúng có phần bù hữu hạn, nên nó thuộc $U$. Theo @prop:club-ultrafilter-char, đúng một trong hai tập thuộc $U$. Gọi $f(n)$ là màu $i$ có $R^i_n \in U$.

Các tập $\{n : f(n) = 0\}$ và $\{n : f(n) = 1\}$ phủ $\omega$, nên một trong hai thuộc $U$. Gọi nó là $A$, và gọi màu của nó là $i$. Ta chọn $h_0 < h_1 < \dots$ trong $A$ bằng đệ quy. Gọi $h_0$ là phần tử nhỏ nhất của $A$. Khi đã có $h_0, \dots, h_k$, tập
$$
A \cap R^i_{h_0} \cap R^i_{h_1} \cap \dots \cap R^i_{h_k}
$$ {#eq:club-ramsey-step}
là giao của hữu hạn phần tử của $U$, nên nó thuộc $U$. Một siêu lọc không chính không chứa tập hữu hạn nào, nên tập này vô hạn. Gọi $h_{k+1}$ là phần tử nhỏ nhất của nó. Khi đó $h_{k+1} > h_k$, $h_{k+1} \in A$, và $c(h_j, h_{k+1}) = i$ với mỗi $j \le k$. Vậy $H = \{h_k : k \in \omega\}$ vô hạn, và $c(h_j, h_k) = i$ mỗi khi $j < k$.
:::

::: lean thm:club-ramsey
:::

Chứng minh không thực hiện lựa chọn nào sau khi cố định $U$: mỗi $h_{k+1}$ là một phần tử nhỏ nhất. @fig:club-ramsey cho thấy một phép tô màu và một tập thuần nhất. Bản thân định lý Ramsey không cần tiên đề chọn. Trong @exr:club-ramsey, bạn thay $U$ bằng một dãy các tập vô hạn. D2 nghiên cứu dạng hữu hạn của định lý, với các số Ramsey.

::: figure fig:club-ramsey {fig=f3-club-ramsey width=0.75}
Phép tô màu các cặp $\{n, m\}$ với $n < m \le 11$, cho màu $1$ khi $n + m$ là số nguyên tố. Một ô vuông tô đặc ở cột $n$ và hàng $m$ đánh dấu màu $1$, và một ô vuông rỗng đánh dấu màu $0$. Tập $H = \{2, 4, 6, 8, 10\}$ thuần nhất với màu $0$: các cặp của nó, được khoanh tròn, có tổng chẵn lớn hơn $2$.
:::

Một hệ quả: mỗi dãy $(x_n)$ các số thực đôi một khác nhau có một dãy con đơn điệu. Hãy tô cặp $n < m$ màu $0$ nếu $x_n < x_m$ và màu $1$ nếu $x_n > x_m$. Một tập thuần nhất vô hạn $H$ cho một dãy con tăng hoặc giảm.

## Siêu tích {#sec:club-ultraproducts link=F2}

F2, Chương 8 dựng các cấu trúc mới từ các cấu trúc cũ bằng siêu lọc (@def:lsk-ultraproduct). Ta trình bày phép dựng cho các tập. Cho $(M_i)_{i \in I}$ là một họ các tập khác rỗng, và cho $U$ là một siêu lọc trên $I$. Với hai hàm $f, g$ trong tích $\prod_{i \in I} M_i$, đặt $f \sim_U g$ nếu $\{i : f(i) = g(i)\} \in U$. Đây là một quan hệ tương đương. Nó phản xạ vì $I \in U$, và nó bắc cầu vì $\{i : f(i) = h(i)\}$ chứa giao của hai tập thuộc $U$. *Siêu tích* $\prod_{i \in I} M_i / U$ là tập các lớp tương đương $[f]$. Nếu mọi $M_i$ là cùng một tập $M$ thì nó là một *siêu lũy thừa* của $M$.

Một quan hệ trên các thừa số cho một quan hệ trên siêu tích theo cùng cách đó. Lấy $M_i = \mathbb{R}$ với mỗi $i \in \omega$, và $U$ không chính. Đặt $[f] < [g]$ nếu $\{n : f(n) < g(n)\} \in U$. Thứ tự này là toàn phần. Với hai lớp $[f]$ và $[g]$, ba tập nơi $f < g$, $f = g$ và $f > g$ phủ $\omega$, và đúng một trong số chúng thuộc $U$. Ở đây siêu lọc làm công việc chính: với bộ lọc Fréchet, thứ tự sẽ không toàn phần. Mỗi số thực $r$ cho lớp $[r]$ của dãy hằng. Lớp $\varepsilon = [n \mapsto 1/(n + 1)]$ dương và nhỏ hơn mỗi $[r]$ với $r > 0$, vì tập các $n$ có $0 < 1/(n + 1) < r$ có phần bù hữu hạn. Vậy siêu lũy thừa có các phần tử dương nhỏ vô hạn. Định lý Łoś (@thm:lsk-los) nói rằng một câu bậc nhất đúng trong một siêu tích đúng khi tập các $i$ mà nó đúng trong $M_i$ thuộc $U$. Vậy siêu lũy thừa của $\mathbb{R}$ là một trường sắp thứ tự, như $\mathbb{R}$.

::: check chk:club-ultrafilter-uses
1. Cho $U$ là một siêu lọc không chính trên $\omega$ chứa các số chẵn. Hãy tìm $\lim_U x_n$ với $x_n = 1/(n + 1)$ và với $x_n = (-1)^n + 1/(n + 1)$. Bạn có thể tìm $\lim_U (-1)^{n(n+1)/2}$ từ các sự kiện này không?
2. Hãy tô cặp $\{n, m\}$ theo tính chẵn lẻ của $n + m$. Hãy tìm một tập thuần nhất vô hạn màu $0$. Có tập nào như thế màu $1$ không?
3. Trong siêu lũy thừa của $\mathbb{R}$ ở trên, hãy so sánh lớp $[n \mapsto n]$ với lớp $[r]$ của mỗi số thực $r$.
:::
