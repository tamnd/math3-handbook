---
title: "Một phòng trưng bày"
source: content/G13-schemes/02-spectrum-of-a-ring/06-aff-gallery.md
source_hash: "6aaa2084"
translator: agent
reviewed_by: ""
---

## Tám lược đồ afin

Trong @fig:aff-gallery có tám phổ, và bảng dưới đây cho biết các điểm của chúng. Trong bảng, $R$ là một [[discrete-valuation-ring|vành định giá rời rạc]] với trường các thương $K$ và trường thặng dư $k_R$, chẳng hạn $\mathbb{Z}_{(p)}$, còn $k$ là một trường.

::: figure fig:aff-gallery {fig=g13-aff-gallery width=0.95}
Tám phổ. Một chấm đặc là một điểm đóng, và một chấm rỗng là một điểm không đóng. Một thanh rộng tại một điểm có nghĩa là thớ của bó cấu trúc tại đó có các phần tử lũy linh khác không. Trong hình cuối, các đoạn nối đi từ một điểm đến các điểm đặc biệt hóa của nó. Các điểm ở đó là điểm tổng quát của mặt phẳng, ba trong số vô hạn đường cong qua gốc tọa độ, và gốc tọa độ.
:::

| vành | các điểm | các trường thặng dư | các hàm lũy linh |
| --- | --- | --- | --- |
| $k$ | một | $k$ | chỉ $0$ |
| $k[\varepsilon]$ | một | $k$ | mọi $b\varepsilon$ |
| $R$ | một đóng, một mở | $k_R$ và $K$ | chỉ $0$ |
| $\mathbb{Z}$ | $(p)$ và $(0)$ | $\mathbb{F}_p$ và $\mathbb{Q}$ | chỉ $0$ |
| $\mathbb{Z}[i]$ | $(\pi)$ và $(0)$ | các trường hữu hạn và $\mathbb{Q}(i)$ | chỉ $0$ |
| $\mathbb{Z}/12$ | hai, cả hai vừa mở vừa đóng | $\mathbb{F}_2$ và $\mathbb{F}_3$ | $0$ và $6$ |
| $k[x] \times k$ | một đường thẳng và thêm một điểm | các trường của đường thẳng, và $k$ | chỉ $0$ |
| $k[x, y]_{(x, y)}$ | gốc tọa độ, các đường cong, điểm tổng quát | $k$, các trường hàm của các đường cong, $k(x, y)$ | chỉ $0$ |

*Một vành định giá rời rạc.* Các iđêan nguyên tố là iđêan tối đại và $(0)$. Các tập mở là $\varnothing$, $\{\eta\}$ và cả không gian, với các vành $0$, $K$ và $R$. Không gian này là một mảnh nhỏ của một đường cong trơn: một điểm $s$ và điểm tổng quát.

*Các số nguyên và các số nguyên Gauss.* Cả hai vành đều là miền iđêan chính, và các số nguyên tố Gauss $\pi$ được liệt kê trong @thm:ufd-gaussian-primes. Một tập mở khác rỗng chỉ bỏ đi hữu hạn điểm đóng. Thớ của bó cấu trúc của $\operatorname{Spec}\mathbb{Z}$ tại $(p)$ là $\mathbb{Z}_{(p)}$, và tại $(0)$ nó là $\mathbb{Q}$.

*Một vành Artin.* Theo @thm:rcrt-crt ta có $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$. Phổ là hai điểm, và mỗi điểm trong đó là mở. Các vành của chúng là các thớ $\mathbb{Z}/4$ và $\mathbb{Z}/3$ của bó cấu trúc (@prop:lclz-z12). Nói chung, một vành Artin là một tích hữu hạn của các vành địa phương Artin (@thm:nart-structure). Vậy phổ của nó là một tập hữu hạn với tôpô rời rạc, và mỗi điểm mang vành địa phương của điểm ấy.

*Một tích.* Phần tử $e = (1, 0)$ của $k[x] \times k$ là lũy đẳng, nên không gian không liên thông (@prop:lrs-idempotents). Nó là hợp rời của một đường thẳng và một điểm, như bạn chứng minh trong @exr:aff-product cho hai vành bất kỳ. Với vô hạn lược đồ afin khác rỗng, hợp rời không phải là afin, vì nó không tựa compact.

*Một mặt phẳng ở gần một điểm.* Các iđêan nguyên tố của $A = k[x, y]_{(x, y)}$ là các iđêan nguyên tố của $k[x, y]$ nằm trong $(x, y)$ (@thm:lclz-prime-correspondence). Chúng là $(0)$, các iđêan nguyên tố $(f)$ với $f$ bất khả quy và $f(0, 0) = 0$, và $(x, y)$. Vậy không gian này có một điểm đóng, và mọi tập đóng khác rỗng đều chứa nó. Các đường cong qua gốc tọa độ có mặt ở đó, nhưng không có điểm đóng nào khác của chúng.

## Một tập mở không phải là afin

Mỗi tập mở cơ bản $D(f)$ là một lược đồ afin. Trên đường thẳng trên $k$, mọi tập mở là một $D(f)$ nào đó, vì mọi iđêan đều là iđêan chính. Bây giờ cho $U$ là mặt phẳng bỏ đi gốc tọa độ. Nó là hợp của $D(x)$ và $D(y)$, vì chỉ gốc tọa độ chứa cả $x$ và $y$ (@fig:aff-punctured). Một hàm hữu tỉ có các cực điểm dọc theo cả một đường cong, và một đường cong không thể nằm gọn trong gốc tọa độ. Vậy ta chờ đợi rằng mọi hàm trên $U$ là đa thức.

::: figure fig:aff-punctured {fig=g13-aff-punctured width=0.95}
Mặt phẳng bỏ đi gốc tọa độ như hợp của hai tập mở cơ bản. Trên $D(x)$ các hàm có thể có mẫu số là một lũy thừa của $x$, và trên $D(y)$ là một lũy thừa của $y$. Một hàm trên hợp nằm trong cả hai vành, và khi đó nó không có mẫu số.
:::

::: proposition prop:aff-punctured (Mặt phẳng bỏ đi một điểm không phải là afin) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ là một trường, cho $X = \operatorname{Spec} k[x, y]$, cho $o$ là điểm $(x, y)$, và cho $U = X \setminus \{o\}$ với bó $\mathcal{O}_U = \mathcal{O}_X|_U$.

1. Phép thu hẹp $k[x, y] = \Gamma(X, \mathcal{O}_X) \to \Gamma(U, \mathcal{O}_U)$ là một đẳng cấu.
2. Không gian $U$ không phải là một lược đồ afin.
:::

::: proof
Một iđêan nguyên tố chứa $x$ và $y$ là iđêan tối đại $(x, y)$. Vậy tập đóng $\{o\}$ là $V(x, y)$, và $U = D(x) \cup D(y)$.

1. Theo điều kiện của bó, một hàm trên $U$ là một cặp gồm một hàm $g$ trên $D(x)$ và một hàm $h$ trên $D(y)$ có cùng thu hẹp lên $D(xy)$. Vành $k[x, y]_{xy}$ có một cơ sở trên $k$ gồm các đơn thức $x^iy^j$ với $i, j \in \mathbb{Z}$. Vành con $k[x, y]_x$ được sinh bởi các đơn thức với $j \ge 0$ như một không gian vectơ, và $k[x, y]_y$ bởi các đơn thức với $i \ge 0$. Vậy $g = h$ trong $k[x, y]_{xy}$ nằm trong không gian sinh bởi các đơn thức với $i \ge 0$ và $j \ge 0$, và đó là $k[x, y]$. Do đó mỗi hàm trên $U$ là thu hẹp của một đa thức. Hai đa thức có cùng thu hẹp thì bằng nhau trong $k[x, y]_{xy}$, vành này chứa $k[x, y]$, nên chúng bằng nhau.

2. Giả sử $U$ là một lược đồ afin. Phép bao hàm $j : U \to X$ là một cấu xạ giữa các lược đồ afin, và trên các hàm toàn cục nó là phép thu hẹp trong phần 1, một đẳng cấu. Theo @cor:aff-duality, $j$ là một đẳng cấu, và khi đó nó là một song ánh trên các điểm. Nhưng $o$ không nằm trong $U$. Đây là một mâu thuẫn.
:::

Vành các hàm của $U$ là vành của cả mặt phẳng, và phổ $\operatorname{Spec}$ của vành này đặt gốc tọa độ trở lại: ánh xạ chính tắc $u_U$ của @cor:aff-canonical-map là phép bao hàm $U \to X$. Trong G7, cùng lập luận đó cho thấy mặt phẳng bỏ đi một điểm không phải là một đa tạp afin (@prop:mrat-punctured). Trong @exr:aff-punctured-ring bạn làm điều tương tự trên một vành $A$ bất kỳ.

Trên một lược đồ afin, các hàm không có không điểm chung thì sinh ra iđêan đơn vị. Trên $U$ các hàm $x$ và $y$ không có không điểm chung, nhưng $1 = cx + dy$ không có nghiệm với $c, d \in k[x, y]$. G14 đo sự thất bại này bằng các nhóm đối đồng điều.

::: check chk:aff-gallery
1. Tìm các điểm và các tập mở của $\operatorname{Spec}\mathbb{Z}/30$ và của $\operatorname{Spec} k[x]/(x^2(x - 1))$. Các hàm lũy linh khác không nằm ở đâu?
2. Chứng tỏ rằng $\operatorname{Spec} k[x, y]$ bỏ đi tập đóng $V(xy)$ là afin, và tìm vành của nó.
3. Bạn được vành nào nếu lặp lại phần 1 của @prop:aff-punctured cho đường thẳng, tức là cho $D(x) \subseteq \operatorname{Spec} k[x]$?
4. Hợp của $D(2)$ và $D(3)$ trong $\operatorname{Spec}\mathbb{Z}[x]$ có phải là một lược đồ afin không?
:::
