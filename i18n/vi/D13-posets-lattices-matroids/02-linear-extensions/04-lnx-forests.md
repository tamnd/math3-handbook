---
title: "Rừng"
source: content/D13-posets-lattices-matroids/02-linear-extensions/04-lnx-forests.md
source_hash: "466331f7"
translator: agent
reviewed_by: ""
---

Với một số tập sắp thứ tự, $e(P)$ có một công thức đóng. Mục này chứng minh một công thức như vậy cho các tập sắp thứ tự có biểu đồ Hasse là hợp của các cây với gốc ở trên cùng. Cùng thương số đó là một cận dưới của $e(P)$ cho mọi tập sắp thứ tự hữu hạn.

Với một phần tử $x$ của một tập sắp thứ tự $P$, *tập dưới chính* của $x$ là $\mathord{\downarrow} x = \{y \in P : y \le x\}$. Nó chứa $x$, nên $\lvert \mathord{\downarrow} x \rvert \ge 1$. Nhắc lại từ Chương 1 rằng $y$ phủ $x$, viết là $x \lessdot y$, khi $x < y$ và không có phần tử nào nằm ngặt giữa chúng. Trong mục này, một tập sắp thứ tự hữu hạn $P$ là một *rừng* khi mỗi phần tử bị nhiều nhất một phần tử phủ. Khi đó biểu đồ Hasse của nó là hợp của các [[rooted-tree|cây có gốc]], với gốc của mỗi cây ở trên cùng. Với một tập sắp thứ tự hữu hạn $P$ có $n$ phần tử, đặt
$$ F(P) = \frac{n!}{\prod_{x \in P} \lvert \mathord{\downarrow} x \rvert} . $$ {#eq:lnx-forest-quotient}

::: lemma lem:lnx-forest-up (Phía trên một phần tử của rừng) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một rừng hữu hạn và $x \in P$. Khi đó các phần tử nằm trên $x$ lập thành một xích. Do đó mỗi phần tử của $P$ nằm dưới đúng một phần tử tối đại, và các tập $\mathord{\downarrow} m$, với $m$ chạy qua các phần tử tối đại, lập thành một phân hoạch của $P$.
:::

::: proof
Ta dùng phép quy nạp theo số phần tử nằm trên $x$. Nếu không có phần tử nào nằm trên $x$, khẳng định đúng. Trong trường hợp ngược lại, $x$ bị một phần tử nào đó phủ, vì $P$ hữu hạn, và bị đúng một phần tử phủ, gọi phần tử đó là $x'$. Cho $y > x$. Có một xích các quan hệ phủ $x \lessdot z_1 \lessdot \dots \lessdot y$ từ $x$ đến $y$, vì $P$ hữu hạn. Phần tử đầu tiên $z_1$ của nó phủ $x$, nên $z_1 = x'$ và $x' \le y$. Vậy các phần tử nằm trên $x$ là $x'$ và các phần tử nằm trên $x'$. Theo giả thiết quy nạp, các phần tử nằm trên $x'$ lập thành một xích, và $x'$ nằm dưới tất cả các phần tử đó. Vậy các phần tử nằm trên $x$ lập thành một xích.

Xích gồm các phần tử nằm trên $x$, cùng với chính $x$, có một phần tử lớn nhất $m$, và $m$ là tối đại trong $P$. Mỗi phần tử tối đại lớn hơn hoặc bằng $x$ đều nằm trong xích này, nên nó là $m$. Vậy $x$ nằm trong $\mathord{\downarrow} m$ với đúng một phần tử tối đại $m$.
:::

::: theorem thm:lnx-forest (Mở rộng tuyến tính của một rừng) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một rừng hữu hạn có $n$ phần tử. Khi đó $e(P) = F(P)$:
$$ e(P) = \frac{n!}{\prod_{x \in P} \lvert \mathord{\downarrow} x \rvert} . $$
:::

::: proposition prop:lnx-lower-bound (Một cận dưới cho mọi tập sắp thứ tự) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Khi đó $e(P) \ge F(P)$.
:::

Một phép quy nạp chứng minh cả hai phát biểu. Bước quy nạp của nó so sánh $F(P)$ với $F(P \setminus \{m\})$ cho một phần tử tối đại $m$.

::: proof
Ta dùng phép quy nạp theo $n$. Với $n = 0$, cả hai vế đều bằng $1$. Cho $n \ge 1$, và cho $m$ là một phần tử tối đại của $P$. Không có phần tử $x \ne m$ nào thỏa mãn $m \in \mathord{\downarrow} x$, vì $m$ là tối đại. Vậy các tập dưới $\mathord{\downarrow} x$ với $x \ne m$ trong $P$ và trong $P \setminus \{m\}$ là như nhau, và
$$ F(P \setminus \{m\}) = \frac{(n - 1)!}{\prod_{x \ne m} \lvert \mathord{\downarrow} x \rvert} = F(P) \, \frac{\lvert \mathord{\downarrow} m \rvert}{n} . $$
Theo @prop:lnx-last và giả thiết quy nạp,
$$ e(P) = \sum_{m \text{ tối đại}} e(P \setminus \{m\}) \ge \sum_{m \text{ tối đại}} F(P \setminus \{m\}) = \frac{F(P)}{n} \sum_{m \text{ tối đại}} \lvert \mathord{\downarrow} m \rvert . $$
Mỗi phần tử nằm dưới một phần tử tối đại nào đó, vì $P$ hữu hạn. Vậy các tập $\mathord{\downarrow} m$, với $m$ chạy qua các phần tử tối đại, phủ $P$, và tổng cuối cùng ít nhất là $n$. Điều này cho $e(P) \ge F(P)$, và chứng minh @prop:lnx-lower-bound.

Bây giờ cho $P$ là một rừng. Khi đó $P \setminus \{m\}$ cũng là một rừng, vì việc bỏ một phần tử tối đại không cho phần tử nào một phần tử phủ trên mới. Vậy theo giả thiết quy nạp, bất đẳng thức ở giữa là một đẳng thức. Theo @lem:lnx-forest-up, các tập $\mathord{\downarrow} m$ lập thành một phân hoạch của $P$, nên tổng cuối cùng đúng bằng $n$. Điều này cho $e(P) = F(P)$, và chứng minh @thm:lnx-forest.
:::

::: example ex:lnx-binary-tree (Một cây nhị phân có bảy nút)
Cho $P$ là cây nhị phân đầy đủ có bảy nút, với gốc ở trên cùng, như trong @fig:lnx-forest. Gốc phủ hai nút, và mỗi nút này phủ hai lá. Các tập dưới chính có $7$ phần tử với gốc, $3$ phần tử với mỗi nút con của gốc và $1$ phần tử với mỗi lá trong bốn lá. Vậy
$$ e(P) = \frac{7!}{7 \cdot 3 \cdot 3 \cdot 1 \cdot 1 \cdot 1 \cdot 1} = \frac{5040}{63} = 80 . $$
Bảng của @alg:lnx-count cho cùng số đó.
:::

::: figure fig:lnx-forest {fig=d13-lnx-forest width=0.6}
Cây nhị phân đầy đủ có bảy nút, xem như một tập sắp thứ tự, với gốc ở trên cùng. Số trong mỗi nút là kích thước của tập dưới chính của nút đó. Thương của $7!$ cho tích các kích thước này là $e(P) = 80$.
:::

Thương số @eq:lnx-forest-quotient có một ý nghĩa xác suất. Chọn một danh sách gồm cả $n$ phần tử một cách ngẫu nhiên đều. Với mỗi $x$, biến cố “$x$ đứng cuối cùng trong các phần tử của $\mathord{\downarrow} x$” có xác suất $1 / \lvert \mathord{\downarrow} x \rvert$. Danh sách là một mở rộng tuyến tính khi và chỉ khi mọi biến cố này đều xảy ra. Với một rừng, định lý nói rằng xác suất của điều này bằng tích của các xác suất riêng lẻ.

::: pitfall pit:lnx-forest-direction (Gốc ở trên cùng)
Định lý cần mỗi phần tử bị nhiều nhất một phần tử phủ, để các gốc nằm ở trên cùng. Nếu thay vào đó mỗi phần tử phủ nhiều nhất một phần tử, với các gốc ở dưới cùng, thì hãy dùng các tập trên $\{y : y \ge x\}$ thay cho các tập dưới. Lý do là @exr:lnx-dual: đảo ngược thứ tự của tập sắp thứ tự thì đảo ngược mỗi mở rộng tuyến tính. Với các tập sai, thương số nói chung không bằng $e(P)$. Với tập sắp thứ tự $a < b$, $a < c$, các tập dưới cho $3! / (1 \cdot 2 \cdot 2) = 3/2$, nhưng các tập trên cho $3! / (3 \cdot 1 \cdot 1) = 2$, và đó là $e(P)$.
:::

Với một tập sắp thứ tự không phải là rừng, cận của @prop:lnx-lower-bound có thể cách xa $e(P)$, và $F(P)$ không nhất thiết là một số nguyên. Với $B_2$, các tập dưới chính có $1$, $2$, $2$ và $4$ phần tử, nên $F(B_2) = 24 / 16 = 3/2$, trong khi $e(B_2) = 2$.

::: check chk:lnx-forests

1. Cho $P$ có một phần tử lớn nhất $t$ và ba phần tử $x, y, z$ nằm dưới nó, và không có quan hệ nào khác. Tìm $e(P)$ bằng @thm:lnx-forest và bằng cách đếm trực tiếp.
2. @thm:lnx-forest nói gì cho một xích có $n$ phần tử, và cho một phản xích có $n$ phần tử?
3. Cho $P$ chỉ có các quan hệ $a < c$, $b < c$ và $b < d$. $P$ có phải là một rừng không? Tính $F(P)$ và so sánh nó với $e(P) = 5$.
:::
