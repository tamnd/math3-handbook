---
title: Các dạng khác của tính compact
source: content/G1-topology/05-compact-spaces/04-tcpt-variants.md
source_hash: "cb17129b"
translator: agent
reviewed_by: ""
---

Với không gian mêtric, N3 đã chứng minh rằng tính compact qua phủ và tính compact qua dãy trùng nhau (@thm:cpt-sequential-equivalence). Trong một không gian tôpô chúng khác nhau, và có thêm hai dạng nằm giữa chúng.

::: definition def:tcpt-limit-point-compact (Không gian compact theo điểm tụ)
Một không gian tôpô $X$ là **compact theo điểm tụ** khi mỗi tập con vô hạn của $X$ có một điểm giới hạn trong $X$.
:::

::: lean def:tcpt-limit-point-compact
:::

::: definition def:tcpt-countably-compact (Không gian compact đếm được)
Một không gian tôpô $X$ là **compact đếm được** khi mỗi phủ mở đếm được của $X$ có một phủ con hữu hạn.
:::

::: lean def:tcpt-countably-compact
:::

Một không gian là compact theo dãy khi mỗi dãy trong nó có một dãy con hội tụ, như trong @def:cpt-sequentially-compact, với sự hội tụ theo nghĩa của @def:tsp-convergence.

::: theorem thm:tcpt-variants (Các dạng của tính compact)
Cho $X$ là một không gian tôpô.

1. Nếu $X$ compact hay compact theo dãy thì $X$ compact đếm được.
2. Nếu $X$ compact đếm được thì $X$ compact theo điểm tụ.
3. Nếu $X$ là một không gian Hausdorff và compact theo điểm tụ thì $X$ compact đếm được.
4. Nếu $X$ là một không gian mêtric thì bốn dạng trùng nhau.
:::

::: proof
1. Theo định nghĩa, một không gian compact là compact đếm được. Cho $X$ compact theo dãy, và cho $U_1, U_2, \dots$ là một phủ mở không có phủ con hữu hạn. Chọn $x_n \notin U_1 \cup \dots \cup U_n$. Một dãy con $(x_{n_k})$ hội tụ tới một điểm $x$, và $x \in U_N$ với một $N$ nào đó. Khi đó $x_{n_k} \in U_N$ với $k$ lớn. Nhưng khi $n_k \ge N$ thì điểm $x_{n_k}$ không nằm trong $U_N$.
2. Cho $A$ là một tập vô hạn không có điểm giới hạn nào. Lấy các điểm phân biệt $b_1, b_2, \dots$ của $A$, và cho $B$ là tập các điểm đó. Khi đó $B$ cũng không có điểm giới hạn nào, nên nó đóng, và mỗi $b_n$ có một tập mở $V_n$ với $V_n \cap B = \{ b_n \}$. Các tập $X \setminus B$ và $V_1, V_2, \dots$ tạo thành một phủ mở đếm được, và không phần hữu hạn nào của nó phủ $B$.
3. Cho $U_1, U_2, \dots$ là một phủ mở không có phủ con hữu hạn, và chọn $x_n \notin U_1 \cup \dots \cup U_n$ như trên. Mỗi điểm nằm trong một $U_N$ nào đó, và khi đó nó khác $x_n$ với mọi $n \ge N$. Vậy không điểm nào bằng vô hạn số hạng, và tập $A$ các điểm $x_n$ là vô hạn. Cho $x$ là một điểm giới hạn của $A$, và lấy $N$ với $x \in U_N$. Tập hữu hạn $F = \{ x_1, \dots, x_{N - 1} \} \setminus \{ x \}$ là đóng, vì các điểm là đóng trong một không gian Hausdorff. Vậy $U_N \setminus F$ là một tập mở chứa $x$, và nó không chứa điểm nào của $A$ ngoài $x$. Điều này không thể xảy ra với một điểm giới hạn của $A$.
4. Theo @thm:cpt-sequential-equivalence và các phần 1 và 2, chỉ cần chứng minh rằng một không gian mêtric compact theo điểm tụ là compact theo dãy. Nếu một dãy nhận một giá trị nào đó vô hạn lần thì nó có một dãy con hằng. Nếu không, tập các giá trị của nó vô hạn và có một điểm giới hạn $x$. Mỗi hình cầu $B(x, 1/k)$ chứa vô hạn số hạng, nên ta có thể chọn $n_1 < n_2 < \cdots$ với $d(x_{n_k}, x) < 1/k$.
:::

::: lean thm:tcpt-variants
:::

@fig:tcpt-variants vẽ bốn dạng cùng các mũi tên của định lý, và một ví dụ trên mỗi mũi tên không đúng. Cho $Y = \{ a, b \}$ với tôpô thô, và cho $X = \mathbb{N} \times Y$. Mỗi tập con khác rỗng của $X$ có một điểm giới hạn: điểm $(n, b)$ là một điểm giới hạn của mỗi tập chứa $(n, a)$, và $(n, a)$ là một điểm giới hạn của mỗi tập chứa $(n, b)$. Nhưng các tập $\{ n \} \times Y$ tạo thành một phủ mở đếm được không có phủ con hữu hạn. Vậy $X$ compact theo điểm tụ nhưng không compact đếm được. Phần 3 cho thấy một ví dụ như vậy không thể là một không gian Hausdorff.

::: figure fig:tcpt-variants {fig=g1-tcpt-variants width=0.9}
Bốn dạng của tính compact. Một mũi tên liền là một phép kéo theo của @thm:tcpt-variants. Một mũi tên bị gạch chéo là không đúng, và nhãn của nó nêu tên một không gian mà ở đó nó không đúng. Trong một không gian mêtric, cả bốn dạng trùng nhau.
:::

Không gian các số thứ tự đếm được cho ta các sự khác nhau còn lại. Trang bị cho $[0, \omega_1)$ tôpô thứ tự của nó, như trong @ex:tsp-omega-one.

::: proposition prop:tcpt-omega-one (Các số thứ tự đếm được)
Không gian $[0, \omega_1)$ là compact theo dãy nhưng không compact.
:::

::: proof
Các tập mở $[0, \alpha)$ với $\alpha < \omega_1$ phủ $[0, \omega_1)$. Một phần hữu hạn của chúng có một $\alpha$ lớn nhất, và nó bỏ sót $\alpha$. Vậy không gian không compact.

Cho $(\alpha_n)$ là một dãy các số thứ tự đếm được. Gọi một chỉ số $n$ là một đỉnh khi $\alpha_m < \alpha_n$ với mọi $m > n$. Nếu có vô hạn đỉnh $n_1 < n_2 < \cdots$ thì $\alpha_{n_1} > \alpha_{n_2} > \cdots$ sẽ là một dãy giảm vô hạn các số thứ tự, điều không tồn tại. Vậy sau đỉnh cuối cùng, mỗi chỉ số $n$ có một chỉ số $m$ về sau với $\alpha_m \ge \alpha_n$, và điều này cho một dãy con $\gamma_1 \le \gamma_2 \le \cdots$. Cận trên đúng $\gamma$ của nó là một số thứ tự đếm được, vì $\omega_1$ là chính quy (@thm:cof-successor-regular), nên một tập đếm được các số thứ tự đếm được bị chặn dưới $\omega_1$ (@lem:cof-bounded). Nếu dãy con là hằng kể từ một chỉ số nào đó thì nó hội tụ. Nếu không, mỗi tập mở chứa $\gamma$ chứa một khoảng $(\delta, \gamma]$ với $\delta < \gamma$. Có một $\gamma_k$ lớn hơn $\delta$, và khi đó mọi số hạng về sau nằm trong $(\delta, \gamma]$. Vậy $\gamma_k \to \gamma$.
:::

Phần đầu của chứng minh dùng việc $\omega_1$ là một số thứ tự giới hạn; phần thứ hai dùng việc $\omega_1$ có độ đồng cuối không đếm được. @fig:tcpt-omega-one minh họa phần thứ hai. Theo phần 1 của @thm:tcpt-variants, không gian này compact đếm được. Vậy tính compact đếm được không suy ra tính compact, và theo phần 4, không gian $[0, \omega_1)$ không khả mêtric. Sự không đúng còn lại cần một không gian lớn hơn. Chương 9 chứng minh rằng mỗi tích các không gian compact là compact, và @exr:tcpt-not-sequential dùng điều này để tìm một không gian compact có một dãy không có dãy con hội tụ nào.

::: figure fig:tcpt-omega-one {fig=g1-tcpt-omega-one width=0.95}
Các số thứ tự nhỏ hơn $\omega_1$ vẽ trên một đường thẳng. Các vạch là một dãy các số thứ tự đếm được, và $\gamma$ là cận trên đúng của chúng. Nó vẫn là một số thứ tự đếm được, nằm rất xa phía dưới $\omega_1$, và một dãy con hội tụ tới nó.
:::

::: check chk:tcpt-variants
1. Chứng minh rằng một tập con đóng của một không gian compact đếm được là compact đếm được.
2. Tập $\mathbb{N}$ với tôpô rời rạc có compact theo điểm tụ không? Với tôpô đối hữu hạn thì sao?
3. Trang bị cho $[0, \omega_1]$ tôpô thứ tự của nó. Chứng minh rằng $\omega_1$ là một điểm giới hạn của $[0, \omega_1)$, và không dãy số thứ tự đếm được nào hội tụ tới $\omega_1$.
:::
