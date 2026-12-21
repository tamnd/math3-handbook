---
title: Thành phần liên thông và tựa thành phần
source: content/G1-topology/04-connected-spaces/03-tcon-components.md
source_hash: "5317ddd1"
translator: agent
reviewed_by: ""
---

Một không gian không liên thông thì vỡ thành nhiều mảnh. Có hai cách tự nhiên để cắt nó ra. Một cách dùng các tập liên thông, như trong N3 (@def:mcon-component). Cách kia dùng các tập vừa mở vừa đóng.

::: definition def:tcon-component (Thành phần liên thông)
Cho $X$ là một không gian tôpô và $x \in X$. **Thành phần liên thông** của $x$ là hợp $C(x)$ của mọi tập con liên thông của $X$ chứa $x$.
:::

::: lean def:tcon-component
:::

::: proposition prop:tcon-components-partition (Các thành phần liên thông)
Cho $X$ là một không gian tôpô.

1. Mỗi thành phần liên thông $C(x)$ là liên thông và đóng, và nó là tập con liên thông lớn nhất của $X$ chứa $x$.
2. Hai thành phần liên thông thì bằng nhau hoặc rời nhau, nên các thành phần liên thông tạo thành một phân hoạch của $X$.
3. Nếu $X$ có hữu hạn thành phần liên thông thì mỗi thành phần là mở.
:::

::: proof
Tập $C(x)$ là hợp của các tập liên thông chứa $x$, nên nó liên thông theo @thm:tcon-union, và nó chứa mỗi tập đó. Bao đóng của nó liên thông theo @thm:tcon-closure và chứa $x$, nên $\overline{C(x)} \subseteq C(x)$, và $C(x)$ đóng. Nếu $C(x)$ và $C(y)$ có một điểm chung thì $C(x) \cup C(y)$ liên thông và chứa $x$ và $y$. Vậy nó nằm trong $C(x)$ và trong $C(y)$, và $C(x) = C(y)$. Ở phần 3, phần bù của một thành phần là một hợp hữu hạn các tập đóng, nên nó đóng.
:::

::: lean prop:tcon-components-partition
:::

Một không gian là hoàn toàn không liên thông khi mỗi thành phần liên thông chỉ có một điểm (@def:mcon-totally-disconnected). Tập các số hữu tỉ, tập Cantor và đường thẳng Sorgenfrey là những ví dụ (@exr:tcon-q-cantor và @exr:tcon-sorgenfrey).

::: definition def:tcon-quasi-component (Tựa thành phần)
Cho $X$ là một không gian tôpô và $x \in X$. **Tựa thành phần** của $x$ là giao $Q(x)$ của mọi tập con vừa mở vừa đóng của $X$ chứa $x$.
:::

::: lean def:tcon-quasi-component
:::

Một điểm $y$ nằm trong $Q(x)$ khi không có tập vừa mở vừa đóng nào chứa một trong hai điểm $x$, $y$ mà không chứa điểm kia. Nếu một tập vừa mở vừa đóng chứa $y$ mà không chứa $x$ thì phần bù của nó chứa $x$ mà không chứa $y$. Vậy đây là một quan hệ tương đương, và các tựa thành phần là các lớp của nó.

::: proposition prop:tcon-quasi (Thành phần liên thông và tựa thành phần)
Cho $X$ là một không gian tôpô.

1. Các tựa thành phần tạo thành một phân hoạch của $X$, và mỗi tựa thành phần là đóng.
2. Với mỗi $x$, thành phần liên thông $C(x)$ nằm trong tựa thành phần $Q(x)$.
3. Hai tập này có thể khác nhau. Trong không gian con $X = \{ p, q \} \cup \bigcup_{n \ge 1} S_n$ của mặt phẳng, với $S_n = \{ 1/n \} \times [0, 1]$, $p = (0, 0)$ và $q = (0, 1)$, thành phần liên thông của $p$ là $\{ p \}$, còn tựa thành phần của nó là $\{ p, q \}$.
:::

::: proof
Các phần 1 và 2 là @exr:tcon-quasi-proof. Với phần 3, mỗi đoạn $S_n$ đóng trong $X$. Nó cũng mở, vì nó là vết của một dải đứng không gặp đoạn nào khác. Vậy $X \setminus S_n$ là một tập vừa mở vừa đóng quanh $p$ với mỗi $n$, và $Q(p) \subseteq \{ p, q \}$.

Cho $W$ là một tập vừa mở vừa đóng quanh $p$. Vì $W$ mở, nó chứa các điểm của $X$ trong một hình tròn quanh $p$, nên nó giao $S_n$ với mọi $n$ đủ lớn. Tập $W \cap S_n$ vừa mở vừa đóng trong tập liên thông $S_n$, nên nó bằng $S_n$. Vậy $W$ chứa các điểm $(1/n, 1)$ với mọi $n$ đủ lớn, và chứa giới hạn $q$ của chúng, vì $W$ đóng. Vậy $Q(p) = \{ p, q \}$.

Thành phần liên thông $C(p)$ nằm trong $\{ p, q \}$ theo phần 2. Hai điểm này có các hình tròn rời nhau quanh chúng, nên $\{ p, q \}$ không liên thông, và $C(p) = \{ p \}$.
:::

::: lean prop:tcon-quasi
:::

@fig:tcon-quasi vẽ không gian này. Điểm $q$ là giới hạn của các đầu trên của các đoạn, và $p$ là giới hạn của các chân của chúng, nên không có tập vừa mở vừa đóng nào tách chúng. Dù vậy chúng vẫn nằm trong những thành phần liên thông khác nhau.

::: figure fig:tcon-quasi {fig=g1-tcon-quasi width=0.7}
Các đoạn $S_n = \{ 1/n \} \times [0, 1]$ và hai điểm $p$ và $q$. Mỗi tập vừa mở vừa đóng chứa $p$ thì chứa mọi đoạn trừ hữu hạn đoạn, và do đó chứa $q$. Thành phần liên thông của $p$ là $\{ p \}$, còn tựa thành phần của nó là $\{ p, q \}$.
:::

Không gian trong chứng minh không compact. Trong một không gian Hausdorff compact, thành phần liên thông và tựa thành phần trùng nhau (@exr:tcon-compact-quasi).

::: check chk:tcon-components
1. Tìm các thành phần liên thông của $[0, 1] \cup (2, 3) \cup \{ 4 \}$, một không gian con của $\mathbb{R}$.
2. Tìm các thành phần liên thông của không gian $\{ 1, 2, 3 \}$ với các tập mở $\varnothing$, $\{ 1 \}$, $\{ 1, 2 \}$, $\{ 3 \}$, $\{ 1, 3 \}$, $\{ 1, 2, 3 \}$.
3. Chứng tỏ rằng một phép đồng phôi gửi mỗi thành phần liên thông lên một thành phần liên thông.
:::
