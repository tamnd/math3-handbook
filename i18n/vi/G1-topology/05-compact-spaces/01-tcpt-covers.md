---
title: Không gian compact
source: content/G1-topology/05-compact-spaces/01-tcpt-covers.md
source_hash: "43d7328c"
translator: agent
reviewed_by: ""
---

Một phủ mở của một không gian tôpô $X$ là một họ các tập mở có hợp là $X$, như trong @def:cpt-open-cover. Một phủ con là một phần của họ mà vẫn còn là một phủ.

::: definition def:tcpt-compact (Không gian compact)
Một không gian tôpô $X$ là **compact** khi mỗi phủ mở của $X$ có một phủ con hữu hạn. Một tập con $K$ của $X$ là compact khi nó compact với tư cách là một không gian con.
:::

::: lean def:tcpt-compact
:::

Với một không gian mêtric, đây là @def:cpt-compact. Một tập con $K$ của $X$ là compact đúng khi mỗi họ các tập mở của $X$ có hợp chứa $K$ đều có một phần hữu hạn có hợp chứa $K$. Thật vậy, các tập mở của không gian con $K$ là các tập $U \cap K$ với $U$ mở trong $X$ (@def:spq-subspace). Vì vậy tính compact của một tập con không phụ thuộc vào không gian chứa nó, như trong @prop:cpt-intrinsic.

Một số ví dụ:

- Một không gian hữu hạn là compact, vì nó chỉ có hữu hạn tập mở. Mọi không gian chỉ có hữu hạn tập mở cũng vậy, chẳng hạn một không gian thô.
- Một không gian rời rạc là compact đúng khi nó hữu hạn: các điểm tạo thành một phủ mở, và không phần thực sự nào của nó là một phủ.
- Trong tôpô đối hữu hạn, mỗi tập con $A$ là compact. Lấy một phủ mở của $A$ và một tập $U$ của phủ đó có giao với $A$. Khi đó $A \setminus U$ hữu hạn, và thêm hữu hạn tập nữa của phủ là chứa được nó.
- Khoảng $[0, 1]$ là compact theo @thm:cpt-heine-borel, còn $\mathbb{R}$ thì không: các khoảng $(-n, n)$ phủ nó, và hữu hạn khoảng trong số đó chỉ phủ được một tập bị chặn.
- Trong đường thẳng Sorgenfrey, tập $[0, 1]$ không compact. Các tập $[0, 1 - 1/n)$ với $n \ge 2$ và $[1, 2)$ là mở và phủ $[0, 1]$. Điểm $1$ chỉ nằm trong $[1, 2)$, và hữu hạn tập bất kỳ trong số các tập còn lại bỏ sót mọi điểm của một khoảng $(1 - 1/m, 1)$.

Lấy phần bù thì các phủ bởi tập mở trở thành các họ tập đóng. Một họ tập có tính chất giao hữu hạn khi mỗi phần hữu hạn của nó có giao khác rỗng (@def:cpt-fip). @fig:tcpt-fip vẽ một họ như vậy.

::: figure fig:tcpt-fip {fig=g1-tcpt-fip width=0.75}
Bốn tập đóng $F_1, \dots, F_4$ của một hình tròn. Mỗi hai tập, và mỗi ba tập, trong số đó giao nhau, và cả bốn tập có chung điểm được tô. Trong một không gian compact, điều này luôn xảy ra với một họ có tính chất giao hữu hạn.
:::

::: theorem thm:tcpt-fip (Tính compact qua các tập đóng)
Một không gian tôpô $X$ là compact đúng khi mỗi họ các tập đóng của $X$ có tính chất giao hữu hạn đều có giao khác rỗng.
:::

::: proof
Cho $\mathcal{F}$ là một họ các tập đóng, và cho $\mathcal{U}$ là họ các phần bù của chúng, đây là các tập mở. Theo các luật De Morgan, $\bigcap \mathcal{F} = \varnothing$ đúng khi $\mathcal{U}$ phủ $X$. Một phần hữu hạn của $\mathcal{F}$ có giao rỗng đúng khi phần tương ứng của $\mathcal{U}$ phủ $X$. Vì vậy mệnh đề “mỗi phủ mở có một phủ con hữu hạn” nói rằng một họ tập đóng có giao rỗng thì có một phần hữu hạn có giao rỗng. Đó là phản đảo của mệnh đề trong định lý.
:::

::: lean thm:tcpt-fip
:::

Ví dụ, các tập đóng $[n, \infty)$ của $\mathbb{R}$ có tính chất giao hữu hạn nhưng có giao rỗng. Đây là thêm một chứng minh rằng $\mathbb{R}$ không compact.

::: check chk:tcpt-covers
1. Không gian Sierpiński có compact không? Tập $\mathbb{N}$ với tôpô đối hữu hạn có compact không?
2. Chứng minh rằng $\mathbb{Z}$, với tư cách là không gian con của $\mathbb{R}$, không compact.
3. Dùng @thm:tcpt-fip để chứng minh rằng trong một không gian compact, mỗi dãy giảm $F_1 \supseteq F_2 \supseteq \cdots$ các tập đóng khác rỗng có giao khác rỗng.
:::
