---
title: Chứng minh bằng điểm nguyên
source: content/T1-elementary-number-theory/04-reciprocity/03-rcp-lattice.md
source_hash: "ef4f6ab2"
translator: agent
reviewed_by: ""
---

Bổ đề Eisenstein viết cả $\left(\frac{q}{p}\right)$ và $\left(\frac{p}{q}\right)$ dưới dạng dấu của các số đếm điểm nguyên. Hai số đếm lấp đầy một hình chữ nhật, và điều này chứng minh luật.

::: proposition prop:rcp-lattice-count (Hai số đếm lấp đầy một hình chữ nhật)
Cho $p$ và $q$ là hai số nguyên tố lẻ khác nhau, $h = (p - 1)/2$ và $k = (q - 1)/2$. Khi đó
$$
\sum_{x=1}^{h} \left\lfloor \frac{qx}{p} \right\rfloor + \sum_{y=1}^{k} \left\lfloor \frac{py}{q} \right\rfloor = hk.
$$
:::

::: proof
Đếm $hk$ điểm nguyên $(x, y)$ của hình chữ nhật $1 \leq x \leq h$, $1 \leq y \leq k$. Không điểm nào nằm trên đường chéo $py = qx$, vì $p \mid qx$ sẽ buộc $p \mid x$, mà $0 < x < p$. Một điểm nằm dưới đường chéo khi $y < qx/p$. Với một $x$ cố định, đó là các $y$ với $1 \leq y \leq \lfloor qx/p \rfloor$, và tất cả đều nằm trong hình chữ nhật, vì $qx/p < q/2$ cho $\lfloor qx/p \rfloor \leq k$. Vậy tổng thứ nhất đếm các điểm dưới đường chéo. Tương tự, với vai trò của $x$ và $y$ đổi cho nhau, tổng thứ hai đếm các điểm trên đường chéo.
:::

::: lean prop:rcp-lattice-count
:::

@fig:rcp-lattice-counts cho thấy phép đếm với $p = 5$ và $q = 7$: 3 điểm bên dưới, 3 điểm bên trên, và tổng cộng $2 \cdot 3 = 6$ điểm.

::: figure fig:rcp-lattice-counts {fig=t1-rcp-lattice-counts width=0.5}
Hình chữ nhật với $p = 5$ và $q = 7$. Đường chéo $5y = 7x$ tách các điểm $(1, 1)$, $(2, 1)$, $(2, 2)$ bên dưới nó khỏi $(1, 2)$, $(1, 3)$, $(2, 3)$ bên trên nó. Cả hai số đếm đều là 3, nên $\left(\frac{7}{5}\right) = \left(\frac{5}{7}\right) = -1$.
:::

## Chứng minh

Bây giờ ta có thể chứng minh @thm:rcp-reciprocity.

::: proof (Chứng minh luật thuận nghịch bậc hai)
Cả $p$ và $q$ đều lẻ. Theo bổ đề Eisenstein, $\left(\frac{q}{p}\right) = (-1)^{T_1}$ và $\left(\frac{p}{q}\right) = (-1)^{T_2}$, trong đó $T_1$ và $T_2$ là hai tổng của @prop:rcp-lattice-count. Vậy
$$
\left(\frac{q}{p}\right) \left(\frac{p}{q}\right) = (-1)^{T_1 + T_2} = (-1)^{hk} = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}.
$$
:::

Toàn bộ chứng minh có ba bước: bổ đề Gauss (@thm:qres-gauss-lemma), bổ đề Eisenstein (@thm:rcp-eisenstein) và phép đếm hình chữ nhật. Mỗi bước chỉ dùng số dư và tính chẵn lẻ. Chứng minh giải thích dấu: đó là tính chẵn lẻ của số điểm của một hình chữ nhật. Hình chữ nhật có một số lẻ điểm khi và chỉ khi cả hai cạnh $h$ và $k$ của nó đều lẻ.

Chứng minh thứ ba của Gauss năm 1808 đếm theo cùng cách, nhưng không có hình vẽ. Eisenstein vẽ các điểm nguyên năm 1844 [@eisenstein1844], trong một bài viết ba trang, khi ông còn là sinh viên ở Berlin.

::: check chk:rcp-lattice
1. Với $p = 3$ và $q = 7$, hãy vẽ hình chữ nhật và đếm các điểm dưới và trên đường chéo.
2. Hãy kiểm tra @prop:rcp-lattice-count với $p = 11$ và $q = 13$, và suy ra $\left(\frac{11}{13}\right) \left(\frac{13}{11}\right)$.
:::
