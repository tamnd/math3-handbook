---
title: "Những nhóm nào?"
source: content/N16-ergodic-theory/12-amenable-groups/04-flr-groups.md
source_hash: "1bed07b2"
translator: agent
reviewed_by: ""
---

Mọi nhóm hữu hạn là amenable: đặt $F_n = \Gamma$ với mọi $n$. Các nhóm $\mathbb{Z}^d$ là amenable theo @ex:flr-cubes. Bốn phép dựng cho thêm nhiều nhóm.

::: proposition prop:flr-closure (Bốn phép dựng)
Cho $\Gamma$ là một nhóm đếm được.

1. Nếu $\Gamma$ là amenable, thì mỗi nhóm con của nó cũng vậy.
2. Nếu $\Gamma$ là amenable, thì mỗi nhóm thương $\Gamma / N$ cũng vậy.
3. Nếu $N$ là một nhóm con chuẩn tắc của $\Gamma$, và $N$ cùng $\Gamma / N$ là amenable, thì $\Gamma$ là amenable.
4. Nếu $\Gamma$ là hợp của các nhóm con amenable $\Gamma_1 \subseteq \Gamma_2 \subseteq \cdots$, thì $\Gamma$ là amenable.
:::

::: proof
*Phần 1.* Cho $m$ là một trung bình bất biến trên $\Gamma$, và cho $H$ là một nhóm con. Chọn một phần tử từ mỗi tập $Hg$, và gọi $R$ là tập các phần tử này. Mỗi phần tử của $\Gamma$ là $hr$ với đúng một $h \in H$ và đúng một $r \in R$. Với một hàm bị chặn $\varphi$ trên $H$ đặt $\tilde\varphi(hr) = \varphi(h)$. Với $s \in H$ ta có $\tilde\varphi(shr) = \varphi(sh)$. Do đó $\varphi \mapsto m(\tilde\varphi)$ là một trung bình bất biến trên $H$.

*Phần 2.* Gọi $q : \Gamma \to \Gamma / N$ là ánh xạ thương. Khi đó $\varphi \mapsto m(\varphi \circ q)$ là một trung bình bất biến trên $\Gamma / N$, vì $(L_{q(s)}\varphi) \circ q = L_s(\varphi \circ q)$.

*Phần 3.* Cho $m_N$ và $m_Q$ là các trung bình bất biến trên $N$ và $\Gamma / N$. Với một hàm bị chặn $\varphi$ trên $\Gamma$, gọi $\psi(g)$ là trung bình $m_N$ của hàm $n \mapsto \varphi(gn)$. Với $k \in N$ giá trị $\psi(gk)$ là trung bình của $n \mapsto \varphi(gkn)$, và số này là $\psi(g)$, vì $m_N$ bất biến. Vậy $\psi$ là một hàm trên $\Gamma / N$, và ta đặt $m(\varphi) = m_Q(\psi)$. Phiếm hàm này tuyến tính và dương, và $m(1) = 1$. Hàm $L_s\varphi$ dẫn tới $g \mapsto \psi(sg)$, nên $m(L_s\varphi) = m(\varphi)$.

*Phần 4.* Một tập hữu hạn $K \subseteq \Gamma$ nằm trong một $\Gamma_i$ nào đó. Tập $F \subseteq \Gamma_i$ của phần 2 của @thm:flr-folner ứng với $K$ và $\varepsilon$ cũng dùng được trong $\Gamma$.
:::

::: corollary cor:flr-abelian (Các nhóm abel)
Mỗi nhóm abel đếm được là amenable. Tổng quát hơn, giả sử có các nhóm con $\{1\} = \Gamma_0 \subseteq \Gamma_1 \subseteq \dots \subseteq \Gamma_k = \Gamma$ sao cho mỗi $\Gamma_{i-1}$ chuẩn tắc trong $\Gamma_i$ với nhóm thương abel. Khi đó $\Gamma$ là amenable.
:::

::: proof
Cho $\Gamma = \{g_1, g_2, \dots\}$ là một nhóm abel. Nhóm con sinh bởi $g_1, \dots, g_k$ là một nhóm thương của $\mathbb{Z}^k$, nên nó là amenable. Các nhóm con này tăng dần tới $\Gamma$. Với khẳng định thứ hai, áp dụng phần 3 của @prop:flr-closure $k$ lần.
:::

## Nhóm tự do

::: theorem thm:flr-free (Nhóm tự do không phải là amenable)
Nhóm tự do $F$ trên $a$ và $b$ không phải là amenable. Vậy một nhóm đếm được có một nhóm con đẳng cấu với $F$ không phải là amenable.
:::

::: proof
Gọi $W(x)$ là tập các từ rút gọn bắt đầu bằng chữ cái $x$. Theo @eq:riem-free-halves (xem @fig:flr-free) ta có $F = W(a) \cup aW(a^{-1}) = W(b) \cup bW(b^{-1})$. Giả sử $m$ là một trung bình bất biến trên $F$. Bốn tập $W(a), W(a^{-1}), W(b), W(b^{-1})$ rời nhau, và $m(W(a^{-1})) = m(aW(a^{-1}))$. Vậy
$$ 1 \ge m(W(a)) + m(W(a^{-1})) + m(W(b)) + m(W(b^{-1})) \ge m(F) + m(F) = 2 . $$ {#eq:flr-one-two}
Đây là một mâu thuẫn. Khẳng định thứ hai suy ra từ phần 1 của @prop:flr-closure.
:::

::: figure fig:flr-free {fig=n16-flr-free width=0.95 panels=2}
Nhóm tự do là hợp của hai tập theo hai cách, trên các từ có không quá bốn chữ cái. Trái: $W(a)$ (đậm) và $aW(a^{-1})$ (nhạt). Phải: $W(b)$ và $bW(b^{-1})$. Từ $w$, cạnh tới $wa$ đi sang phải, và cạnh tới $wb$ đi lên trên.
:::

Hai hợp này là một [[paradoxical-decomposition|phân tích nghịch lý]] của $F$ (@def:riem-paradoxical), và @eq:flr-one-two là @prop:riem-paradox-no-measure. Điều này giải thích nghịch lý Banach-Tarski (@thm:riem-banach-tarski). Theo định lý Hausdorff, có hai phép quay của không gian sinh ra một nhóm tự do. Trong mặt phẳng điều này không thể xảy ra. Cho $\Gamma$ là một nhóm đếm được các phép đẳng cự $x \mapsto Ux + c$ của mặt phẳng. Các phép tịnh tiến trong $\Gamma$ tạo thành một nhóm con chuẩn tắc abel. Nhóm thương là một nhóm các ma trận trực giao $U$. Các phép quay của nhóm thương tạo thành một nhóm con chuẩn tắc abel, với một nhóm thương có không quá hai phần tử. Vậy $\Gamma$ là amenable theo @cor:flr-abelian.

::: theorem thm:flr-tarski (Tarski, phát biểu không chứng minh)
Một nhóm đếm được là amenable khi và chỉ khi nó không có phân tích nghịch lý nào dưới các phép nhân bên trái với các phần tử của chính nó [@tarski1938].
:::

Một chiều là @prop:riem-paradox-no-measure. Có phải mỗi nhóm không amenable đều chứa một bản sao của $F$?

::: theorem thm:flr-olshanskii (Olshanskii, phát biểu không chứng minh)
Có một nhóm đếm được không phải là amenable và không có nhóm con nào đẳng cấu với $F$ [@olshanskii1980].
:::

## Hình cầu lớn và biên nhỏ

::: example ex:flr-lamplighter (Nhóm người thắp đèn)
Có một ngọn đèn tại mỗi số nguyên. Một phần tử $(A, k)$ gồm tập hữu hạn $A \subset \mathbb{Z}$ các đèn đang sáng, cùng với vị trí $k$ của người thắp đèn. Tích là $(A, k)(B, l) = (A \triangle (B + k), \, k + l)$: phần tử thứ hai được thực hiện từ vị trí mà phần tử thứ nhất đã tới. Phần tử đơn vị là $(\emptyset, 0)$. Đặt $t = (\emptyset, 1)$ và $a = (\{0\}, 0)$. Khi đó $(A, k)t = (A, k + 1)$ là một bước sang phải, và $(A, k)a = (A \triangle \{k\}, k)$ đổi trạng thái của đèn tại vị trí $k$. Vậy $t$ và $a$ sinh ra nhóm (@fig:flr-lamplighter).

Các phần tử với $k = 0$ tạo thành một nhóm con chuẩn tắc abel, và nhóm thương là $\mathbb{Z}$. Vậy nhóm này là amenable. Một dãy Følner là
$$ F_n = \{ (A, k) : -n < k \le 0 , \; A \subseteq [k, k + n) \} , \qquad \lvert F_n \rvert = n \cdot 2^n . $$ {#eq:flr-lamp-folner}
Ta có $t(A, k) = (A + 1, k + 1)$. Phần tử này chỉ rời khỏi $F_n$ khi $k = 0$, nên tỉ lệ bị thay đổi là $2 \cdot 2^n / (n \cdot 2^n) = \frac2n$. Còn $a(A, k) = (A \triangle \{0\}, k)$ luôn thuộc $F_n$, vì $0 \in [k, k + n)$.

Nhưng hình cầu $B_{2n}$ có ít nhất $2^n$ phần tử, và các hình cầu không phải là một dãy Følner (@exr:flr-lamplighter).
:::

::: figure fig:flr-lamplighter {fig=n16-flr-lamplighter width=0.95}
Phần tử $(\{-2, 0, 3\}, 1)$ của nhóm người thắp đèn, và các tích của nó với $t$ và $a$ ở bên phải. Các đèn đang sáng được tô đậm, và hình tam giác cho biết vị trí của người thắp đèn.
:::

Nếu các hình cầu tăng chậm hơn mọi hàm mũ, thì một dãy con của các hình cầu là một dãy Følner (@exr:flr-subexponential).

::: theorem thm:flr-grigorchuk (Grigorchuk, phát biểu không chứng minh)
Có một nhóm hữu hạn sinh mà các hình cầu của nó tăng nhanh hơn mọi lũy thừa của bán kính và chậm hơn mọi hàm mũ. Không thể dựng nhóm này từ các nhóm hữu hạn và các nhóm abel bằng bốn phép dựng của @prop:flr-closure [@grigorchuk1985].
:::

::: check chk:flr-groups
1. Nhóm mọi hoán vị của $\mathbb{N}$ chỉ dời chỗ hữu hạn số là đếm được. Nhóm này có là amenable không?
2. Tính $t^2 a t^{-3} a$ trong nhóm người thắp đèn.
:::
