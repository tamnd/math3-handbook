---
title: "Thứ tự trở lại"
source: content/A14-lattices-universal-algebra/04-priestley-duality/01-prd-opening.md
source_hash: "b93a5750"
translator: agent
reviewed_by: ""
---

Chương 3 mô tả một đại số Boole bằng các siêu lọc trên nó, cùng với một tôpô compact. Một dàn phân phối có các lọc nguyên tố thay cho các siêu lọc (@def:mdi-prime). Các lọc nguyên tố của nó, cùng với một tôpô, có mô tả được dàn không? Hai dàn có ba và bốn phần tử cho thấy là không.

Gọi $\mathbf{3}$ là xích $0 < a < 1$. Gọi $\mathbf{2} \times \mathbf{2}$ là dàn $\{0, b, c, 1\}$ với $b \wedge c = 0$ và $b \vee c = 1$. Cả hai dàn đều phân phối. Trong một dàn hữu hạn, mỗi lọc là $\mathord{\uparrow} m$ với một phần tử $m$. Chứng minh của @prop:mdi-finite-birkhoff cho thấy $\mathord{\uparrow} m$ là nguyên tố khi và chỉ khi $m$ bất khả quy đối với hội.

- Trong $\mathbf{3}$, các phần tử bất khả quy đối với hội là $a$ và $1$. Vậy các lọc nguyên tố là $\mathord{\uparrow} a = \{a, 1\}$ và $\mathord{\uparrow} 1 = \{1\}$, và $\mathord{\uparrow} 1 \subseteq \mathord{\uparrow} a$.
- Trong $\mathbf{2} \times \mathbf{2}$, các phần tử đó là $b$ và $c$. Hai lọc nguyên tố $\mathord{\uparrow} b = \{b, 1\}$ và $\mathord{\uparrow} c = \{c, 1\}$ không so sánh được.

Mỗi dàn có hai lọc nguyên tố. Với một tôpô Hausdorff như trong Chương 3, cả hai dàn đều cho không gian rời rạc có hai điểm, vì một không gian Hausdorff hữu hạn thì rời rạc. Các tập vừa mở vừa đóng của không gian này lập thành một đại số Boole có bốn phần tử. Điều đó đúng với $\mathbf{2} \times \mathbf{2}$ và sai với $\mathbf{3}$. Vậy riêng tôpô không phân biệt được hai dàn.

Quan hệ bao hàm giữa các lọc thì phân biệt được. Hãy sắp thứ tự các lọc nguyên tố theo quan hệ bao hàm, và chỉ giữ lại các tập vừa mở vừa đóng là tập trên. Với $\mathbf{3}$, các điểm là $x = \mathord{\uparrow} 1$ và $y = \mathord{\uparrow} a$, với $x < y$. Các tập trên là $\varnothing$, $\{y\}$ và $\{x, y\}$, một xích có ba phần tử. Phần tử $a$ ứng với $\{y\}$, tập các lọc nguyên tố chứa $a$. Với $\mathbf{2} \times \mathbf{2}$, hai điểm không so sánh được. Mỗi tập con trong bốn tập con đều là tập trên, và chúng cho lại $\mathbf{2} \times \mathbf{2}$. @fig:prd-opening vẽ cả hai trường hợp.

Chương này chứng minh rằng cách làm đó đúng với mỗi dàn phân phối bị chặn. Các lọc nguyên tố của dàn, với một tôpô compact và thứ tự bao hàm, lập thành một không gian. Các tập trên vừa mở vừa đóng của không gian này cho lại dàn.

::: check chk:prd-opening

1. Tìm các lọc nguyên tố của xích $0 < a < d < 1$, và các tập trên của thứ tự giữa chúng.
2. Cho $X = \{x, y\}$ với tôpô rời rạc và thứ tự $x < y$. Chứng minh rằng các tập trên vừa mở vừa đóng của nó không lập thành một đại số Boole.
:::
