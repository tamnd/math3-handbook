---
title: Bất đẳng thức Muirhead
source: content/A17-matrix-analysis/03-majorization/08-majz-muirhead.md
source_hash: "96dc70a9"
translator: agent
reviewed_by: ""
---

Muirhead công bố định lý này vào năm 1902 cho các số mũ nguyên. Chứng minh dưới đây đúng với mọi số mũ thực $\ge 0$.

Cho $a \in [0, \infty)^n$ là một danh sách số mũ, và cho $x \in (0, \infty)^n$. Đặt
$$ M_a(x) = \sum_{\sigma} x_{\sigma(1)}^{a_1} x_{\sigma(2)}^{a_2} \cdots x_{\sigma(n)}^{a_n} , $$ {#eq:majz-muirhead-sum}
trong đó tổng chạy qua mọi $n!$ hoán vị $\sigma$ của $\{1, \dots, n\}$. Với $n = 3$ và các biến $x, y, z$, ta được
$$ \begin{aligned} M_{(3,0,0)} &= 2(x^3 + y^3 + z^3) , \qquad M_{(1,1,1)} = 6xyz , \\ M_{(2,1,0)} &= x^2y + x^2z + y^2x + y^2z + z^2x + z^2y . \end{aligned} $$

Tổng $M_a(x)$ không thay đổi khi ta hoán vị các phần tử của $x$, hoặc các phần tử của $a$. Với khẳng định thứ hai, cho $a'_i = a_{\pi(i)}$. Khi đó số hạng của $\sigma$ trong $M_{a'}$ là số hạng của $\sigma \circ \pi^{-1}$ trong $M_a$.

::: theorem thm:majz-muirhead (Bất đẳng thức Muirhead) {lean="none: Mathlib không có tính trội"}
Cho $a, b \in [0, \infty)^n$. Khi đó $M_a(x) \le M_b(x)$ với mọi $x \in (0, \infty)^n$ khi và chỉ khi $a \prec b$.
:::

::: proof
Cho $a \prec b$. Theo phần 2 của @lem:majz-transfers, có các phép biến đổi T với $a = T_r \cdots T_1 b$. Vậy chỉ cần chỉ ra rằng $M_{Tb} \le M_b$ khi $T$ là một phép biến đổi T, rồi áp dụng điều này $r$ lần. Giả sử $T$ tác động lên các vị trí $j$ và $k$. Chọn một hoán vị $\pi$ đưa $j$ và $k$ tới $1$ và $2$, và hoán vị các phần tử của $Tb$ và của $b$ bằng $\pi$. Việc này không thay đổi tổng nào, nên ta có thể giả sử $j = 1$ và $k = 2$. Khi đó, với một $t \in [0, 1]$ nào đó, với $a = Tb$,
$$ a_1 = tb_1 + (1 - t)b_2 , \qquad a_2 = (1 - t)b_1 + tb_2 , \qquad a_i = b_i \quad (i \ge 3) . $$
Đặt $c = a_1 + a_2 = b_1 + b_2$.

Với mỗi $\sigma$, gọi $\sigma'$ là $\sigma$ với các giá trị $\sigma(1)$ và $\sigma(2)$ được đổi chỗ. Các hoán vị chia thành các cặp $\{\sigma, \sigma'\}$. Cố định một cặp, và đặt $u = x_{\sigma(1)}$, $v = x_{\sigma(2)}$, $w = u/v$ và $R = \prod_{i \ge 3} x_{\sigma(i)}^{a_i}$. Cặp này đóng góp $R(u^{a_1}v^{a_2} + u^{a_2}v^{a_1})$ vào $M_a(x)$, và $R(u^{b_1}v^{b_2} + u^{b_2}v^{b_1})$ vào $M_b(x)$. Cho $h(\beta) = w^\beta + w^{-\beta}$ với $\beta$ thực. Vì $a_2 = c - a_1$,
$$ u^{a_1}v^{a_2} + u^{a_2}v^{a_1} = (uv)^{c/2} \, h(a_1 - c/2) , $$
và tương tự, cặp này đóng góp $R(uv)^{c/2} h(b_1 - c/2)$ vào $M_b(x)$.

Hàm $h$ là hàm chẵn. Theo @thm:bder-chain-rule, $h'(\beta) = (\log w)(w^\beta - w^{-\beta})$. Với $\beta \ge 0$, cả hai thừa số đều $\ge 0$ nếu $w \ge 1$, và cả hai đều $\le 0$ nếu $w < 1$. Vậy $h' \ge 0$ trên $[0, \infty)$, và $h$ tăng ở đó theo @prop:derivative-sign-monotone. Bây giờ
$$ a_1 - \frac{c}{2} = (2t - 1) \frac{b_1 - b_2}{2} , \qquad b_1 - \frac{c}{2} = \frac{b_1 - b_2}{2} , $$
nên $|a_1 - c/2| \le |b_1 - c/2|$. Do đó $h(a_1 - c/2) \le h(b_1 - c/2)$. Ta nhân với $R(uv)^{c/2} > 0$ và cộng trên mọi cặp. Ta được $M_a(x) \le M_b(x)$.

Ngược lại, cho $M_a \le M_b$ trên $(0, \infty)^n$. Cố định $1 \le k \le n - 1$ và $s > 1$, và cho $x$ có $k$ phần tử bằng $s$ và $n - k$ phần tử bằng $1$. Mỗi số hạng của $M_a(x)$ là $s^e$, trong đó $e$ là một tổng của $k$ phần tử của $a$. Có một $\sigma$ đưa các vị trí của $k$ phần tử lớn nhất của $a$ tới các vị trí của các phần tử $s$, nên có một số hạng là $s^{S_k(a)}$. Mọi số hạng đều dương, nên $M_a(x) \ge s^{S_k(a)}$. Mỗi số hạng của $M_b(x)$ nhiều nhất bằng $s^{S_k(b)}$ theo @eq:majz-max-form, vì $s > 1$. Vậy $M_b(x) \le n! \, s^{S_k(b)}$, và
$$ s^{S_k(a) - S_k(b)} \le n! \qquad \text{với mọi } s > 1 . $$
Nếu $S_k(a) > S_k(b)$, vế trái không bị chặn khi $s \to \infty$. Vậy $S_k(a) \le S_k(b)$. Với $k = n$, cho $x = (s, \dots, s)$ với $s > 0$. Khi đó $M_a(x) = n! \, s^{S_n(a)}$ và $M_b(x) = n! \, s^{S_n(b)}$. Vậy $s^{S_n(a) - S_n(b)} \le 1$ với mọi $s > 0$. Với $s > 1$, ta được $S_n(a) \le S_n(b)$, và với $s < 1$, ta được bất đẳng thức ngược lại. Vậy $a \prec b$.
:::

Nửa đầu của chứng minh không dùng dạng nào của bất đẳng thức giữa trung bình cộng và trung bình nhân, nên nó cho một chứng minh của bất đẳng thức đó. Theo phần 5 của @prop:majz-order, $(1, \dots, 1) \prec (n, 0, \dots, 0)$. Ở đây $M_{(1, \dots, 1)}(x) = n! \, x_1 \cdots x_n$ và $M_{(n, 0, \dots, 0)}(x) = (n - 1)! \sum_i x_i^n$. Vậy định lý cho $x_1 \cdots x_n \le \frac1n \sum_i x_i^n$, và với $x_i = y_i^{1/n}$, đây là bất đẳng thức giữa trung bình cộng và trung bình nhân $(y_1 \cdots y_n)^{1/n} \le (y_1 + \dots + y_n)/n$ với các $y_i$ dương.

::: example ex:majz-muirhead-three (Ba biến)
Ta có $(1, 1, 1) \prec (2, 1, 0) \prec (3, 0, 0)$. Với quan hệ thứ hai, phép biến đổi T trên các vị trí 1 và 2 với $t = 2/3$ đưa $(3, 0, 0)$ tới $(2, 1, 0)$. Vậy, với $x, y, z$ dương,
$$ 6xyz \le x^2y + x^2z + y^2x + y^2z + z^2x + z^2y \le 2(x^3 + y^3 + z^3) . $$
:::

Các biến phải dương. Với $x = (-1, 0, 0)$, mỗi số hạng của $M_{(2,1,0)}(x)$ chứa hai biến khác nhau, nên $M_{(2,1,0)}(x) = 0$. Nhưng $M_{(3,0,0)}(x) = -2$. Vậy bất đẳng thức không đúng tại điểm này, mặc dù $(2, 1, 0) \prec (3, 0, 0)$.

::: check chk:majz-muirhead
1. Tính $M_{(1,1,0)}$ và $M_{(2,0,0)}$ theo ba biến, và viết bất đẳng thức mà @thm:majz-muirhead cho.
2. Chỉ ra rằng cả $M_{(4,1,1)} \le M_{(3,3,0)}$ lẫn $M_{(3,3,0)} \le M_{(4,1,1)}$ đều không đúng trên toàn bộ $(0, \infty)^3$.
3. Dùng định lý để so sánh $M_{(2,2,0)}$ và $M_{(3,1,0)}$.
:::
