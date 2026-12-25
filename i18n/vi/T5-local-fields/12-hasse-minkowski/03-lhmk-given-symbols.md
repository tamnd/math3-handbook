---
title: "Một số với các ký hiệu cho trước"
source: content/T5-local-fields/12-hasse-minkowski/03-lhmk-given-symbols.md
source_hash: "93cd3f14"
translator: agent
reviewed_by: ""
---

Trong chứng minh định lý cho bốn biến, ta sẽ cần một số hữu tỉ $x$ mà ký hiệu của nó với một vài số cố định có giá trị cho trước tại mọi chỗ. Trường địa phương $\mathbb{Q}_v$ cho biết ta muốn những dấu nào tại $v$. Có một số $x$ dùng được cho mọi chỗ cùng một lúc hay không? Công thức tích là một trở ngại. Hóa ra đó là trở ngại duy nhất.

::: theorem thm:lhmk-given-symbols (Các ký hiệu cho trước) {lean="none: chứng minh cần công thức tích cho ký hiệu Hilbert, mà thư viện này chưa phát biểu"}
Cho $a_1, \dots, a_m \in \mathbb{Q}^\times$, và với mỗi $i = 1, \dots, m$ và mỗi chỗ $v$, cho một dấu $s_{i,v} \in \{1, -1\}$. Tồn tại $x \in \mathbb{Q}^\times$ với
$$ (a_i, x)_v = s_{i,v} \qquad \text{với mọi } i \text{ và mọi } v $$ {#eq:lhmk-given-symbols}
khi và chỉ khi ba điều kiện sau đúng:

1. hầu hết các dấu $s_{i,v}$ bằng $1$, tức là tất cả, trừ hữu hạn dấu;
2. $\prod_v s_{i,v} = 1$ với mỗi $i$;
3. với mỗi chỗ $v$, có $x_v \in \mathbb{Q}_v^\times$ với $(a_i, x_v)_v = s_{i,v}$ cho $i = 1, \dots, m$.
:::

::: proof
Nếu $x$ tồn tại thì điều kiện 1 và 2 là công thức tích, và $x_v = x$ cho điều kiện 3. Bây giờ giả sử ba điều kiện đúng.

*Kế hoạch.* Gọi $T$ là tập các chỗ có một dấu nào đó là $-1$. Nếu không có chỗ nào trong $T$ gây khó khăn, ta lấy tích của các số nguyên tố trong $T$, rồi nhân thêm một số nguyên tố nữa. Ta chọn số nguyên tố này bằng định lý Dirichlet sao cho $x$ là bình phương tại các chỗ khó. Công thức tích lo phần của số nguyên tố mới. Trong trường hợp tổng quát, xấp xỉ yếu đưa ta trở về trường hợp này.

Ta có thể nhân mỗi $a_i$ với một bình phương, nên giả sử mọi $a_i$ là số nguyên. Gọi $S$ là tập hữu hạn gồm các chỗ $\infty$, $2$ và mọi số nguyên tố là ước của một $a_i$ nào đó. Gọi $T$ là tập các chỗ $v$ mà $s_{i,v} = -1$ với một $i$ nào đó. Tập này hữu hạn theo điều kiện 1.

*Trường hợp 1: $S$ và $T$ không có chỗ chung.* Khi đó $T$ gồm các số nguyên tố lẻ. Đặt
$$ t = \prod_{\ell \in T} \ell , \qquad M = 8\prod_{\ell \in S,\ \ell \neq 2, \infty} \ell . $$
Hai số này nguyên tố cùng nhau. Theo @thm:dzet-dirichlet, có một số nguyên tố $r \equiv t \pmod M$ không thuộc $S \cup T$. Ta khẳng định rằng $x = tr$ có mọi ký hiệu cho trước.

- *Các chỗ trong $S$.* Ở đây các dấu cho trước là $1$. Vì $x > 0$, ta có $(a_i, x)_\infty = 1$. Với các số nguyên tố trong $S$, ta dùng $x \equiv t^2 \pmod M$. Vậy $x \equiv 1 \pmod 8$, vì $t$ lẻ, và với $\ell \in S$ lẻ, số $x$ là một bình phương khác $0$ modulo $\ell$. Theo @prop:padl-squares, $x$ là bình phương trong $\mathbb{Q}_2$ và trong $\mathbb{Q}_\ell$, và mọi ký hiệu của nó tại đó bằng $1$.
- *Các số nguyên tố $\ell \notin S \cup T$, $\ell \neq r$.* Các số $a_i$ và $x$ khả nghịch tại $\ell$, và $\ell$ lẻ. Vậy $(a_i, x)_\ell = 1 = s_{i,\ell}$.
- *Các số nguyên tố $\ell \in T$.* Các số $a_i$ khả nghịch tại $\ell$, và $v_\ell(x) = 1$. Vậy $(a_i, x)_\ell = \left(\frac{a_i}\ell\right)$ theo @eq:lqfm-odd. Điều kiện 3 cho một $x_\ell$ với $s_{i,\ell} = (a_i, x_\ell)_\ell = \left(\frac{a_i}\ell\right)^{v_\ell(x_\ell)}$ với mọi $i$. Với một $i$ nào đó, dấu này là $-1$, vì $\ell \in T$. Vậy $v_\ell(x_\ell)$ lẻ, và $s_{i,\ell} = \left(\frac{a_i}\ell\right) = (a_i, x)_\ell$ với mỗi $i$.
- *Số nguyên tố $r$.* Ta đã biết @eq:lhmk-given-symbols tại mọi chỗ khác. Theo công thức tích và điều kiện 2, ta có
$$ (a_i, x)_r = \prod_{v \neq r} (a_i, x)_v = \prod_{v \neq r} s_{i,v} = s_{i,r} . $$

*Trường hợp 2: trường hợp tổng quát.* Với $v \in S$, lấy $x_v$ từ điều kiện 3. Các bình phương lập thành một nhóm con mở của $\mathbb{Q}_v^\times$: với $v = \infty$, đó là các số dương, và với $v = p$, mọi số trong $1 + 8p\mathbb{Z}_p$ là bình phương theo @prop:padl-squares. Vậy $x_v\mathbb{Q}_v^{\times 2}$ mở, và nó chứa các số hữu tỉ. Theo @thm:labs-weak-approximation, có $x' \in \mathbb{Q}^\times$ với $x'/x_v \in \mathbb{Q}_v^{\times 2}$ với mọi $v \in S$. Đặt
$$ s'_{i,v} = s_{i,v} \cdot (a_i, x')_v . $$
Theo công thức tích, các dấu này thỏa mãn điều kiện 1 và 2. Chúng thỏa mãn điều kiện 3 với $x_vx'$. Với $v \in S$, ta có $(a_i, x')_v = (a_i, x_v)_v = s_{i,v}$, nên $s'_{i,v} = 1$. Đây là Trường hợp 1. Vậy có $y \in \mathbb{Q}^\times$ với $(a_i, y)_v = s'_{i,v}$ với mọi $i$ và $v$, và $x = yx'$ có các ký hiệu $s_{i,v}$.
:::

Trong Trường hợp 1, số nguyên tố $r$ là một số phụ trợ. Ta không trực tiếp điều khiển các ký hiệu tại $r$, nhưng công thức tích không để cho chúng lựa chọn nào.

::: example ex:lhmk-given-symbols (Số nguyên tố của Dirichlet trong thực hành)
Cho $m = 1$ và $a_1 = 3$. Ta tìm $x$ sao cho $(3, x)_v = -1$ khi và chỉ khi $v = 5$ hoặc $v = 7$. Các điều kiện đúng: có hai dấu $-1$, và $3$ không là bình phương modulo $5$ hay modulo $7$. Ở đây $S = \{\infty, 2, 3\}$ và $T = \{5, 7\}$ không có chỗ chung, $t = 35$ và $M = 24$.

Ý tưởng đầu tiên là $x = 35$. Nhưng khi đó $(3, 35)_2 = -1$ và $(3, 35)_3 = \left(\frac{35}3\right) = -1$. Có thêm hai chỗ mới với dấu $-1$. Chứng minh lấy một số nguyên tố $r \equiv 35 \equiv 11 \pmod{24}$. Ta lấy $r = 11$ và $x = 385$. Bây giờ $385 \equiv 1 \pmod{24}$, và $x$ là bình phương trong $\mathbb{Q}_2$ và $\mathbb{Q}_3$. Tại $11$, ký hiệu là $\left(\frac3{11}\right)$. Nó phải bằng $1$, và quả thật $5^2 = 25 \equiv 3$.

Vậy $3X^2 + 385Y^2 = Z^2$ có nghiệm trong mọi trường $\mathbb{Q}_v$, trừ $\mathbb{Q}_5$ và $\mathbb{Q}_7$.
:::

::: corollary cor:lhmk-even-sets (Mỗi tập có số phần tử chẵn đều xuất hiện) {lean="none: chứng minh cần định lý về các ký hiệu cho trước, mà thư viện này chưa phát biểu"}
Cho $B$ là một tập hữu hạn các chỗ của $\mathbb{Q}$ có số phần tử chẵn. Khi đó có một dạng hạng $3$ trên $\mathbb{Q}$ không có nghiệm trong $\mathbb{Q}_v$ với $v \in B$ và có nghiệm với mọi $v$ khác.
:::

::: proof
Với mỗi $v \in B$, chọn một phần tử của $\mathbb{Q}_v^\times$ không phải là bình phương. Bằng xấp xỉ yếu như trong chứng minh trên, ta được $a \in \mathbb{Q}^\times$ không là bình phương trong $\mathbb{Q}_v$ với mọi $v \in B$. Đặt $s_v = -1$ với $v \in B$ và $s_v = 1$ với $v \notin B$. Điều kiện 1 và 2 của định lý đúng với $m = 1$ và $a_1 = a$, vì $B$ hữu hạn và có số phần tử chẵn. Với $v \in B$, có $x_v$ với $(a, x_v)_v = -1$, theo @thm:lqfm-symbol hoặc, khi $v = \infty$, vì $a < 0$. Với $v \notin B$, lấy $x_v = 1$. Vậy có $x$ với $(a, x)_v = s_v$, và dạng $\langle a, x, -1 \rangle$ có tập các chỗ xấu là $B$.
:::

::: pitfall pit:lhmk-condition-three (Hai điều kiện có thể đúng khi điều kiện thứ ba sai)
Cho $a_1 = 5$. Ta muốn $(5, x)_v = -1$ khi và chỉ khi $v = 11$ hoặc $v = 3$. Điều kiện 1 và 2 đúng. Nhưng $5 \equiv 4^2 \pmod{11}$ là bình phương trong $\mathbb{Q}_{11}$, nên $(5, x)_{11} = 1$ với mọi $x$. Với nhiều số $a_i$ thì còn có các hệ thức: nếu $a_1a_2a_3$ là bình phương thì ba dấu tại mỗi chỗ phải có tích bằng $1$.
:::

::: check chk:lhmk-given-symbols
1. Tìm $x$ sao cho $(5, x)_v = -1$ khi và chỉ khi $v = 2$ hoặc $v = 3$.
2. Có hay không một số $x$ sao cho $(-1, x)_v = -1$ khi và chỉ khi $v = 3$ hoặc $v = \infty$? Còn với $v = 5$ và $v = 7$ thì sao?
3. Chứng minh dùng tính hữu hạn của $T$ ở đâu, và dùng tính lẻ của $\ell \in T$ ở đâu?
:::
