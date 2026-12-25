---
title: Dãy hợp thành của môđun
source: content/A6-modules/09-length-krull-schmidt/03-flen-jordan-holder.md
source_hash: "fba4b725"
translator: agent
reviewed_by: ""
---

## Môđun đơn và dãy hợp thành

Một môđun $S$ là *đơn* khi $S \neq 0$ và các môđun con duy nhất của nó là $0$ và $S$. Các $\mathbb{Z}$-môđun đơn là các nhóm $\mathbb{Z}/p$ với $p$ nguyên tố, và trên một trường $k$ các môđun đơn là các đường thẳng $k$. Chương 10 nghiên cứu các môđun đơn. Ở đây ta cần một sự kiện: theo phép tương ứng của @thm:modh-isomorphism-theorems, $M/N$ là đơn đúng khi $N \neq M$ và không có môđun con nào nằm ngặt giữa $N$ và $M$. Khi đó $N$ là một *môđun con tối đại* của $M$.

::: definition def:flen-composition-series (Dãy hợp thành của một môđun)
Một [[composition-series|dãy hợp thành]] của một môđun $M$ là một dây chuyền các môđun con
$$ M = M_0 \supset M_1 \supset \dots \supset M_n = 0 $$
trong đó mỗi thương $M_{i-1}/M_i$ là đơn. Số $n$ là độ dài của nó, và các thương là các [[composition-factor|nhân tử hợp thành]]. Hai dãy hợp thành là [[equivalent-series|tương đương]] khi chúng có cùng độ dài và có một song ánh giữa các thương của chúng ghép mỗi thương với một thương đẳng cấu với nó.
:::

::: lean def:flen-composition-series
:::

Đây là @def:jh-composition-series với môđun con thay cho nhóm con. Với các $\mathbb{Z}$-môđun, hai định nghĩa trùng nhau, vì mỗi nhóm con của một nhóm abel đều chuẩn tắc. Một dãy hợp thành không thể làm dài thêm, vì không có môđun con nào nằm giữa $M_i$ và $M_{i-1}$. Môđun không có dãy $0$ với độ dài $0$.

::: example ex:flen-z60 (Hai dãy hợp thành của $\mathbb{Z}/60$)
Ký hiệu $(d)$ là nhóm con của $\mathbb{Z}/60$ sinh bởi $d$. Hai dãy hợp thành là
$$ \mathbb{Z}/60 \supset (2) \supset (4) \supset (12) \supset 0 , \qquad \mathbb{Z}/60 \supset (5) \supset (15) \supset (30) \supset 0 . $$
Dãy thứ nhất có các thương $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/5$, theo thứ tự này, và dãy thứ hai có các thương $\mathbb{Z}/5$, $\mathbb{Z}/3$, $\mathbb{Z}/2$, $\mathbb{Z}/2$. Vậy hai dãy là tương đương (@fig:flen-jordan-holder).
:::

::: figure fig:flen-jordan-holder {fig=a6-flen-jordan-holder width=0.9}
Hai dãy hợp thành của $\mathbb{Z}/60$, cùng với cấp của mỗi nhóm con. Mỗi bước được ghi nhãn bằng thương $\mathbb{Z}/p$ của nó. Các đường ở giữa ghép mỗi thương của dãy bên trái với một thương đẳng cấu của dãy bên phải.
:::

## Định lý Jordan-Hölder

A3 đã chứng minh định lý Jordan-Hölder cho các nhóm hữu hạn từ bổ đề Zassenhaus (@lem:jh-zassenhaus). Với môđun, cùng chứng minh đó vẫn đúng, với tổng các môđun con thay cho tích các nhóm con. Ta trình bày chứng minh đầy đủ, vì các môđun có thể vô hạn.

::: lemma lem:flen-zassenhaus (Bổ đề Zassenhaus cho môđun) {lean="none: Mathlib không có bổ đề con bướm Zassenhaus cho môđun"}
Cho $A' \subseteq A$ và $B' \subseteq B$ là các môđun con của $M$. Khi đó
$$ \frac{A' + (A \cap B)}{A' + (A \cap B')} \cong \frac{A \cap B}{(A' \cap B) + (A \cap B')} \cong \frac{B' + (A \cap B)}{B' + (A' \cap B)} . $$
:::

::: proof
Ánh xạ $A \cap B$ vào vế trái bởi $x \mapsto x + A' + (A \cap B')$. Mỗi phần tử của $A' + (A \cap B)$ có dạng $a + x$ với $a \in A'$ và $x \in A \cap B$, và $a$ được gửi tới $0$. Vậy ánh xạ này là toàn ánh. Hạt nhân của nó là tập các $x \in A \cap B$ có $x = a + y$ với $a \in A'$ và $y \in A \cap B'$ nào đó. Khi đó $a = x - y \in B$, nên $a \in A' \cap B$. Ngược lại, $(A' \cap B) + (A \cap B')$ nằm trong $A \cap B$ và trong $A' + (A \cap B')$. Vậy hạt nhân là $(A' \cap B) + (A \cap B')$, và định lý đẳng cấu thứ nhất cho dấu $\cong$ thứ nhất. Dấu $\cong$ thứ hai là dấu thứ nhất với $A$ và $B$ đổi chỗ cho nhau.
:::

::: theorem thm:flen-jordan-holder (Jordan-Hölder cho môđun)
Giả sử $M$ có một dãy hợp thành độ dài $n$.

1. Mỗi dãy hợp thành của $M$ đều tương đương với nó.
2. Mỗi dây chuyền ngặt $L_0 \supset L_1 \supset \dots \supset L_r$ các môđun con của $M$ có $r \leq n$, và ta có thể thêm các số hạng vào nó để được một dãy hợp thành.
:::

::: proof
Cho $M = M_0 \supset \dots \supset M_n = 0$ là một dãy hợp thành. Với phần 2, trước hết thêm $M$ ở đầu và $0$ ở cuối dây chuyền nếu chúng chưa có. Việc này không làm $r$ nhỏ đi. Vậy cho $M = L_0 \supset \dots \supset L_r = 0$ là một dây chuyền ngặt. Với $0 \leq i \leq n$ và $0 \leq j \leq r$, đặt
$$ M_{i,j} = M_{i+1} + (M_i \cap L_j) , \qquad L_{j,i} = L_{j+1} + (L_j \cap M_i) , $$
với $i < n$ trong công thức thứ nhất và $j < r$ trong công thức thứ hai. Khi đó $M_{i,0} = M_i$, $M_{i,r} = M_{i+1}$, $L_{j,0} = L_j$, $L_{j,n} = L_{j+1}$, và các số hạng giảm theo $j$ và theo $i$. Theo @lem:flen-zassenhaus với $A = M_i$, $A' = M_{i+1}$, $B = L_j$ và $B' = L_{j+1}$,
$$ M_{i,j}/M_{i,j+1} \cong L_{j,i}/L_{j,i+1} \qquad (0 \leq i < n,\ 0 \leq j < r) . $$ {#eq:flen-match}
Vậy dây chuyền các $M_{i,j}$, làm mịn dây chuyền các $M_i$, và dây chuyền các $L_{j,i}$, làm mịn dây chuyền các $L_j$, có cùng $nr$ thương, sai khác một đẳng cấu.

Vì $M_i/M_{i+1}$ là đơn, dây chuyền $M_i = M_{i,0} \supseteq \dots \supseteq M_{i,r} = M_{i+1}$ có đúng một bước với thương khác không, và thương đó là $M_i/M_{i+1}$. Vậy dây chuyền làm mịn thứ nhất có đúng $n$ thương khác không, chính là các nhân tử hợp thành. Theo @eq:flen-match, dây chuyền làm mịn thứ hai cũng có đúng $n$ thương khác không, và chúng chính là các thương trên, sai khác một đẳng cấu. Mỗi bước $L_j \supset L_{j+1}$ cho ít nhất một thương như vậy, nên $r \leq n$. Bỏ các số hạng lặp lại khỏi dây chuyền các $L_{j,i}$. Ta được một dây chuyền đi qua mọi $L_j$ với $n$ bước, có các thương đẳng cấu với các $M_i/M_{i+1}$, nên chúng là đơn. Đây là phần 2. Nếu các $L_j$ đã tạo thành một dãy hợp thành thì không có gì được thêm vào, nên $r = n$ và các thương khớp nhau. Đây là phần 1.
:::

::: lean thm:flen-jordan-holder
:::

## Độ dài

::: definition def:flen-length (Độ dài của một môđun)
Môđun $M$ được gọi là một **môđun có độ dài hữu hạn** khi nó có một dãy hợp thành. Khi đó **độ dài của môđun** $M$, ký hiệu $\ell(M)$, là độ dài của một dãy hợp thành. Nếu $M$ không có dãy hợp thành nào, đặt $\ell(M) = \infty$.
:::

::: lean def:flen-length
:::

Độ dài xác định tốt theo @thm:flen-jordan-holder, và các nhân tử hợp thành cùng với bội của chúng cũng vậy. Ví dụ $\ell(\mathbb{Z}/60) = 4$. Một môđun là đơn đúng khi độ dài của nó bằng $1$.

::: theorem thm:flen-finite-length (Độ dài hữu hạn nghĩa là thỏa cả hai điều kiện dây chuyền)
Một môđun có độ dài hữu hạn đúng khi nó vừa Noether vừa Artin.
:::

::: proof
Nếu $\ell(M) = n$, mỗi dây chuyền ngặt có nhiều nhất $n$ bước theo phần 2 của @thm:flen-jordan-holder. Vậy mỗi dây chuyền đều dừng, theo cả hai chiều.

Bây giờ cho $M$ vừa Noether vừa Artin, và $M \neq 0$. Tập các môđun con khác $M$ chứa $0$, nên nó có một phần tử tối đại $M_1$, và $M/M_1$ là đơn. Nếu $M_1 \neq 0$ thì $M_1$ là Noether theo @prop:flen-extension, và theo cùng cách đó nó có một môđun con tối đại $M_2$. Ta được một dây chuyền $M \supset M_1 \supset M_2 \supset \cdots$ với các thương đơn. Vì $M$ là Artin, dây chuyền này dừng, và nó chỉ có thể dừng tại $M_n = 0$. Đây là một dãy hợp thành.
:::

::: lean thm:flen-finite-length
:::

Vậy $\mathbb{Z}$, vốn không Artin, có độ dài vô hạn, và điều này lại cho ta @prop:jh-z-no-series. Nhóm $\mathbb{Z}(p^\infty)$, vốn không Noether, cũng có độ dài vô hạn.

::: check chk:flen-jordan-holder
1. Hãy viết ra mọi dãy hợp thành của $\mathbb{Z}/12$. Có bao nhiêu dãy?
2. Tìm một dãy hợp thành của $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, và các thương của nó.
3. Cho $V = k^2$ trên $k$, với $k$ vô hạn. $V$ có bao nhiêu dãy hợp thành?
:::
