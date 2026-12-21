---
title: Tập mở như các tiên đề
source: content/G1-topology/01-spaces-and-bases/01-tsp-axioms.md
source_hash: "39aa6452"
translator: agent
reviewed_by: ""
---

::: definition def:tsp-topology (Tôpô)
Cho $X$ là một tập. Một **tôpô** trên $X$ là một họ $\mathcal{T}$ các tập con của $X$ có ba tính chất.

1. $\varnothing \in \mathcal{T}$ và $X \in \mathcal{T}$.
2. Hợp của một họ bất kỳ các phần tử của $\mathcal{T}$ thuộc $\mathcal{T}$.
3. Giao của hai phần tử của $\mathcal{T}$ thuộc $\mathcal{T}$.

Một **không gian tôpô** là một cặp $(X, \mathcal{T})$, và các phần tử của $\mathcal{T}$ là các **tập mở** của nó.
:::

::: lean def:tsp-topology
:::

Bằng quy nạp, tính chất 3 cho giao của hữu hạn tập mở. Ta viết $X$ cho không gian khi tôpô đã rõ. Theo @thm:mtop-open-set-algebra, các tập mở của một không gian mêtric tạo thành một tôpô, tôpô của mêtric đó. Trong $\mathbb{R}$, đây là tôpô chuẩn. Tính chất 3 không mở rộng được cho các họ vô hạn: trong $\mathbb{R}$, giao của các khoảng mở $(-1/n, 1/n)$ là $\{0\}$, và tập này không mở.

::: example ex:tsp-five (Năm tôpô)
Cho $X$ là một tập.

1. Tập lũy thừa của $X$ là một tôpô, **tôpô rời rạc**. Mỗi tập đều mở.
2. Họ $\{\varnothing, X\}$ là một tôpô, **tôpô thô**.
3. **Tôpô đối hữu hạn** có các tập mở là $\varnothing$ và các tập $U$ với $X \setminus U$ hữu hạn.
4. **Tôpô đối đếm được** có các tập mở là $\varnothing$ và các tập $U$ với $X \setminus U$ đếm được.
5. Trên $X = \{0, 1\}$, họ $\{\varnothing, \{1\}, X\}$ là một tôpô. Không gian này là **không gian Sierpiński**.
:::

Phần 1, 2 và 5 là các phép kiểm tra trực tiếp. Với phần 3, cho các $U_i$ mở với phần bù $F_i$. Theo De Morgan (@prop:sets-de-morgan-families), phần bù của hợp các $U_i$ là giao của các $F_i$. Nếu có một $U_i$ khác rỗng, giao này nằm trong tập hữu hạn $F_i$. Phần bù của $U_1 \cap U_2$ là $F_1 \cup F_2$, một tập hữu hạn. Phần 4 có cùng chứng minh, vì hợp của hai tập đếm được là đếm được.

Trên một tập hữu hạn, tôpô đối hữu hạn là rời rạc. Trên một tập vô hạn, hai tập mở khác rỗng $U$ và $V$ của tôpô đối hữu hạn luôn gặp nhau: $U \cap V$ có phần bù hữu hạn, nên nó vô hạn.

Trên tập $\{a, b, c\}$ có $2^8 = 256$ họ tập con, và 29 trong số chúng là tôpô. @fig:tsp-opening cho thấy chúng, sai khác một phép đổi tên. @sec:tsp-bases đếm các tôpô trên các tập hữu hạn lớn hơn bằng một chương trình.

## Không gian khả mêtric

Một không gian tôpô $(X, \mathcal{T})$ là khả mêtric khi có một mêtric trên $X$ nhận $\mathcal{T}$ làm họ các tập mở của nó. Tôpô rời rạc là khả mêtric: với mêtric rời rạc, mỗi hình cầu $B(x, 1)$ là $\{x\}$, nên mỗi tập là một hợp của các hình cầu. Nhiều tôpô không khả mêtric.

::: example ex:tsp-not-metrizable (Một tôpô không đến từ mêtric nào)
Cho $X = \{a, b\}$ với tôpô thô. Cho $d$ là một mêtric trên $X$ và $r = d(a, b) > 0$. Khi đó $B(a, r) = \{a\}$ mở theo $d$, nhưng $\{a\}$ không mở trong tôpô thô. Vậy không có mêtric nào cho tôpô này.
:::

Cùng ý tưởng đó dùng được mỗi khi hai điểm không thể đặt vào hai tập mở rời nhau. Trong một không gian mêtric, các hình cầu $B(x, r/2)$ và $B(y, r/2)$ với $r = d(x, y)$ là rời nhau. Vậy không gian Sierpiński và tôpô đối hữu hạn trên một tập vô hạn không khả mêtric. Chương 6 nghiên cứu tính chất tách này.

::: check chk:tsp-axioms
1. $\{\varnothing, \{a\}, \{b\}, \{a, b, c\}\}$ có phải là một tôpô trên $\{a, b, c\}$ không?
2. Trong tôpô đối hữu hạn trên $\mathbb{N}$, tập các số chẵn có mở không?
3. Chứng tỏ rằng không gian Sierpiński không khả mêtric.
:::
