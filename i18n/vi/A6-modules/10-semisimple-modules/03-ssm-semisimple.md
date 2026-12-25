---
title: Môđun nửa đơn
source: content/A6-modules/10-semisimple-modules/03-ssm-semisimple.md
source_hash: "b356332e"
translator: agent
reviewed_by: ""
---

## Ba dạng của một tính chất

Một không gian vectơ là tổng trực tiếp của các đường thẳng sinh bởi một cơ sở. Mỗi không gian con có một phần bù, và mỗi không gian là một tổng các đường thẳng. Trên một vành bất kỳ, các môđun có những tính chất này là các môđun nửa đơn.

::: definition def:ssm-semisimple-module (Môđun nửa đơn)
Một $R$-môđun trái $M$ là một **môđun nửa đơn** khi nó là tổng của các môđun con đơn: có một họ $(S_i)_{i \in I}$ các môđun con đơn với $M = \sum_{i \in I} S_i$.
:::

::: lean def:ssm-semisimple-module
:::

Họ này có thể rỗng, nên $M = 0$ là nửa đơn. Tổng không nhất thiết là trực tiếp. Nhóm $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ là tổng của ba nhóm con cấp $2$ của nó, và tổng của hai nhóm con bất kỳ trong số đó đã là tổng trực tiếp và bằng cả nhóm.

Chứng minh của định lý chính dựa trên một bổ đề. Một tổng $N + \sum_{j \in J} S_j$ là trực tiếp khi mỗi phần tử có duy nhất một cách viết dưới dạng $n + \sum_j s_j$, với hữu hạn $s_j \neq 0$. Một cách tương đương, $0 = n + \sum_j s_j$ chỉ khi $n = 0$ và mọi $s_j = 0$.

::: lemma lem:ssm-complement (Một phần bù từ các hạng tử) {lean="none: thư viện này có một phần bù, nhưng không có phần bù là tổng của các thành viên của họ"}
Cho $M = \sum_{i \in I} S_i$ với các môđun con đơn $S_i$, và cho $N$ là một môđun con của $M$. Khi đó có một tập con $J \subseteq I$ với
$$ M = N \oplus \bigoplus_{j \in J} S_j . $$ {#eq:ssm-complement}
:::

::: proof
Gọi $P$ là tập các tập con $J \subseteq I$ sao cho tổng $N + \sum_{j \in J} S_j$ là trực tiếp, sắp thứ tự theo quan hệ bao hàm. Tập này chứa $\varnothing$. Cho $\mathcal{C}$ là một xích trong $P$ và $U$ là hợp của nó. Một hệ thức $0 = n + s_{j_1} + \dots + s_{j_r}$ với $j_1, \dots, j_r \in U$ chỉ liên quan tới hữu hạn chỉ số. Tất cả các chỉ số đó nằm trong cùng một phần tử của xích, nơi tổng là trực tiếp, nên mọi số hạng đều bằng $0$. Vậy $U \in P$, và nó là một cận trên của $\mathcal{C}$. Theo bổ đề Zorn (@thm:fld-zorn), $P$ có một phần tử tối đại $J$.

Đặt $Q = N \oplus \bigoplus_{j \in J} S_j$. Với $i \in I$, $S_i \cap Q$ là một môđun con của môđun đơn $S_i$, nên nó bằng $0$ hoặc $S_i$. Nếu nó bằng $0$ thì $i \notin J$, và tổng của $N$, các $S_j$ với $j \in J$, và $S_i$ là trực tiếp. Thật vậy, từ $0 = q + s_i$ với $q \in Q$ ta được $s_i = -q \in Q \cap S_i = 0$, nên $q = 0$, và khi đó mọi số hạng đều bằng $0$ vì tổng $Q$ là trực tiếp. Khi đó $J \cup \{i\} \in P$, mâu thuẫn với cách chọn $J$. Vậy $S_i \subseteq Q$ với mỗi $i$, và $Q = M$.
:::

@fig:ssm-complement minh họa chứng minh này trong mặt phẳng $k^2$, một môđun nửa đơn trên trường $k$ có các môđun con đơn là các đường thẳng.

::: figure fig:ssm-complement {fig=a6-ssm-complement width=0.95}
Chứng minh của @lem:ssm-complement trong $M = k^2 = S_1 + S_2 + S_3$, với $N$ là một đường thẳng. Trái: $N$ và ba đường thẳng $S_i$. Giữa: $N \cap S_1 = 0$, nên $S_1$ được thêm vào và $N \oplus S_1$ là cả mặt phẳng. Phải: $S_2$ và $S_3$ đã nằm trong $N \oplus S_1$, nên $J = \{1\}$ là tối đại và $S_1$ là một phần bù của $N$.
:::

::: theorem thm:ssm-equivalent (Ba dạng của tính nửa đơn)
Với một $R$-môđun trái $M$, các điều sau là tương đương.

1. $M$ là tổng của các môđun con đơn.
2. $M$ là tổng trực tiếp của các môđun con đơn.
3. Mỗi môđun con $N$ của $M$ có một phần bù: một môđun con $N'$ với $M = N \oplus N'$.
:::

::: proof
1 kéo theo 2. Dùng @lem:ssm-complement với $N = 0$.

2 kéo theo 1. Một tổng trực tiếp là một tổng.

1 kéo theo 3. Theo @lem:ssm-complement, $N' = \bigoplus_{j \in J} S_j$ là một phần bù.

3 kéo theo 1. Thứ nhất, tính chất 3 truyền sang mỗi môđun con $L$ của $M$. Cho $K \subseteq L$ là một môđun con, và $M = K \oplus C$. Mỗi $x \in L$ có dạng $x = a + c$ với $a \in K$, $c \in C$, và $c = x - a \in L$. Vậy $L = K \oplus (L \cap C)$.

Thứ hai, nếu $L \neq 0$ thỏa 3 thì $L$ có một môđun con đơn. Lấy $x \in L$ khác không. Theo @cor:ssm-simple-quotient, $Rx$ có một môđun con $K$ với $Rx/K$ đơn. Theo bước thứ nhất, $Rx = K \oplus K'$, và $K' \cong Rx/K$ là một môđun con đơn của $L$.

Bây giờ cho $N$ là tổng của mọi môđun con đơn của $M$, và $M = N \oplus N'$. Nếu $N' \neq 0$ thì theo bước thứ hai nó có một môđun con đơn. Môđun con này nằm trong $N$ và trong $N'$, mà hai môđun này giao nhau bằng $0$. Điều này không thể xảy ra, nên $N' = 0$ và $M = N$.
:::

::: lean thm:ssm-equivalent
:::

Với một không gian vectơ $V$ trên một vành chia $D$, các đường thẳng $Dv$ là đơn và $V$ là tổng của chúng. Vậy định lý cho một cơ sở của $V$, gồm một vectơ khác không trên mỗi đường thẳng của một tổng trực tiếp. Lấy $N$ là bao tuyến tính của một họ độc lập, @lem:ssm-complement mở rộng họ này thành một cơ sở. Đây là lập luận của @thm:fld-basis-exists, giờ trên một vành chia.

## Ví dụ và tính ổn định

Nhóm $\mathbb{Z}/6 = \mathbb{Z}/2 \oplus \mathbb{Z}/3$ là nửa đơn. Nhóm $\mathbb{Z}/4$ thì không: môđun con đơn duy nhất của nó là $2\mathbb{Z}/4$ (@fig:ssm-simple), nên tổng các môđun con đơn của nó không phải là toàn bộ $\mathbb{Z}/4$. Theo dạng thứ ba, môđun con $2\mathbb{Z}/4$ không có phần bù. Nhóm $\mathbb{Z}$ không nửa đơn, vì nó không có môđun con đơn nào (@pit:ssm-no-simple-quotient).

::: example ex:ssm-infinite-sum (Một tổng và một tích trên mọi số nguyên tố)
Cho $M = \bigoplus_p \mathbb{Z}/p$, trên mọi số nguyên tố $p$, và $P = \prod_p \mathbb{Z}/p$. Tổng $M$ là nửa đơn theo định nghĩa, và nó không hữu hạn sinh. Tích $P$ chứa $M$ dưới dạng các dãy chỉ có hữu hạn số hạng khác không. Phần tử $u = (1, 1, 1, \dots)$ của $P$ có cấp vô hạn, vì $nu$ khác $0$ tại vị trí của một số nguyên tố $p > n$. Vậy $\mathbb{Z}u \cong \mathbb{Z}$ nằm trong $P$. Một môđun con của một môđun nửa đơn là nửa đơn (@prop:ssm-sub-quotient dưới đây), còn $\mathbb{Z}$ thì không, nên $P$ không nửa đơn. Ở đây các môđun con đơn của $P$ là các $\mathbb{Z}/p$ tại các vị trí của chúng, và tổng của chúng là $M$, không phải $P$.
:::

::: proposition prop:ssm-sub-quotient (Môđun con, môđun thương và tổng)
Các môđun con, môđun thương và tổng trực tiếp của các môđun nửa đơn là nửa đơn.
:::

::: proof
Cho $M = \sum_i S_i$ nửa đơn và $f : M \to M'$ là một đồng cấu toàn ánh. Khi đó $M' = \sum_i f(S_i)$. Hạt nhân của $f$ trên $S_i$ là $0$ hoặc $S_i$, nên $f(S_i)$ là đơn hoặc bằng $0$. Vậy $M'$ là tổng của các môđun con đơn. Điều này xử lý các môđun thương. Một môđun con $N$ có một phần bù $N'$ theo @thm:ssm-equivalent, và $N \cong M/N'$ là một môđun thương. Một tổng trực tiếp của các tổng môđun con đơn là một tổng các môđun con đơn.
:::

::: lean prop:ssm-sub-quotient
:::

::: check chk:ssm-semisimple
1. $\mathbb{Z}/30$ có nửa đơn không? Còn $\mathbb{Z}/12$ thì sao?
2. Tìm hai phần bù khác nhau của $\mathbb{Z}/2 \oplus 0$ trong $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
3. $\mathbb{Q}$ có là một $\mathbb{Z}$-môđun nửa đơn không?
:::
