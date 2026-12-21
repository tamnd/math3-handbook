---
title: Tính liên thông địa phương
source: content/G1-topology/04-connected-spaces/05-tcon-local.md
source_hash: "ca64f049"
translator: agent
reviewed_by: ""
---

Tính liên thông là một tính chất của cả không gian. Một tính chất thứ hai đòi hỏi những tập liên thông gần mỗi điểm, nhỏ tùy ý.

::: definition def:tcon-locally-connected (Không gian liên thông địa phương)
Một không gian tôpô $X$ là **liên thông địa phương** khi với mỗi $x \in X$ và mỗi lân cận $N$ của $x$, có một tập mở liên thông $V$ với $x \in V \subseteq N$.
:::

::: lean def:tcon-locally-connected
:::

::: definition def:tcon-locally-path-connected (Không gian liên thông đường địa phương)
Một không gian tôpô $X$ là **liên thông đường địa phương** khi với mỗi $x \in X$ và mỗi lân cận $N$ của $x$, có một tập mở liên thông đường $V$ với $x \in V \subseteq N$.
:::

::: lean def:tcon-locally-path-connected
:::

Theo @thm:tcon-paths, một không gian liên thông đường địa phương là liên thông địa phương. Không gian $\mathbb{R}^n$ là liên thông đường địa phương, vì các hình cầu mở của nó lồi, và mỗi tập con mở của $\mathbb{R}^n$ cũng vậy. Một không gian rời rạc là liên thông đường địa phương, vì mỗi điểm là một tập mở, nhưng nó không liên thông khi có từ hai điểm trở lên. Vậy tính chất địa phương không cho tính chất toàn cục.

Tính chất toàn cục cũng không cho tính chất địa phương. Không gian cái lược $K$ của @prop:tcon-comb là liên thông đường, nhưng nó không liên thông địa phương tại điểm $x = (0, \tfrac12)$. Cho $N$ là tập các điểm của $K$ có khoảng cách tới $x$ nhỏ hơn $\tfrac14$, và cho $V \subseteq N$ mở với $x \in V$. Khi đó $V$ chứa một điểm $(1/n, \tfrac12)$ với một $n$ nào đó. Lấy $c$ với $1/(n + 1) < c < 1/n$. Không có điểm nào của $N$ có tọa độ thứ nhất bằng $c$, nên $V$ là hợp của các điểm của nó có tọa độ thứ nhất nhỏ hơn $c$ và các điểm có tọa độ thứ nhất lớn hơn $c$. Cả hai tập đều mở trong $V$ và khác rỗng, nên $V$ không liên thông. @fig:tcon-local vẽ tập $N$.

::: figure fig:tcon-local {fig=g1-tcon-local width=0.75}
Không gian cái lược gần $x = (0, \tfrac12)$. Hình tròn bán kính $\tfrac14$ quanh $x$ cắt cái lược theo một tập $N$ gồm các đoạn thẳng đứng. Một tập mở quanh $x$ trong $N$ chứa những phần của hai đoạn, và một đường thẳng đứng tại $c$ nằm giữa chúng tách nó.
:::

::: theorem thm:tcon-open-path-connected (Thành phần liên thông của tập mở)
Cho $X$ là một không gian tôpô.

1. Không gian $X$ là liên thông địa phương đúng khi, với mỗi tập mở $U$ của $X$, mỗi thành phần liên thông của $U$ là mở.
2. Cho $X$ liên thông đường địa phương và cho $U$ mở trong $X$. Khi đó các thành phần liên thông đường của $U$ là mở, và chúng là các thành phần liên thông của $U$. Nói riêng, mỗi tập con mở liên thông của $X$ là liên thông đường.
:::

::: proof
*Phần 1.* Cho $X$ liên thông địa phương, cho $C$ là một thành phần liên thông của $U$ và cho $x \in C$. Có một tập mở liên thông $V$ với $x \in V \subseteq U$, và $V \subseteq C$ vì $C$ là tập con liên thông lớn nhất của $U$ chứa $x$. Vậy $C$ mở. Ngược lại, cho $N$ là một lân cận của $x$, và cho $U \subseteq N$ mở với $x \in U$. Thành phần liên thông của $x$ trong $U$ là mở và liên thông, nó chứa $x$, và nó nằm trong $N$.

*Phần 2.* Cho $P$ là một thành phần liên thông đường của $U$ và cho $x \in P$. Có một tập mở liên thông đường $V$ với $x \in V \subseteq U$, và mỗi điểm của $V$ được nối với $x$ trong $V$, nên $V \subseteq P$. Vậy $P$ mở. Các thành phần liên thông đường khác của $U$ cũng mở, nên $P$ cũng đóng trong $U$. Cho $C$ là thành phần liên thông của $x$ trong $U$. Khi đó $P \subseteq C$ theo @thm:tcon-paths. Tập $P \cap C = P$ vừa mở vừa đóng trong $C$ và khác rỗng, nên nó bằng $C$.
:::

::: lean thm:tcon-open-path-connected
:::

Với $X = \mathbb{R}^n$, phần 2 lại cho @thm:mcon-open-path-connected. Một tập mở của mặt phẳng tách thành các thành phần liên thông mở, và bên trong mỗi thành phần, hai điểm bất kỳ được nối bởi một đường đi, như trong @fig:tcon-open-set.

::: figure fig:tcon-open-set {fig=g1-tcon-open-set width=0.8}
Một tập mở $U$ của mặt phẳng với ba thành phần liên thông $C_1$, $C_2$ và $C_3$. Một đường đi trong $C_1$ nối hai điểm của nó. Không có đường đi nào trong $U$ nối $C_1$ với $C_2$.
:::

::: check chk:tcon-local
1. Không gian con $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ của $\mathbb{R}$ có liên thông địa phương không?
2. Chứng tỏ rằng $\mathbb{Q}$ không liên thông địa phương.
3. Cho $X$ liên thông và liên thông đường địa phương. Chứng tỏ rằng $X$ liên thông đường.
:::
