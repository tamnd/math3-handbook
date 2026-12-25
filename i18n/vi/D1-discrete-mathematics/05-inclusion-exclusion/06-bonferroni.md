---
title: Bất đẳng thức Bonferroni
source: content/D1-discrete-mathematics/05-inclusion-exclusion/06-bonferroni.md
source_hash: "067e3a72"
translator: agent
reviewed_by: ""
---

Tổng của @thm:inclusion-exclusion có $2^n$ số hạng. Với hai mươi tính chất, đó là hơn một triệu giao cần đếm, và thường thì phần lớn các giao đó khó đếm. Mục này chỉ ra rằng ta có thể dừng tổng sớm mà vẫn được một câu trả lời hữu ích: mỗi tổng riêng phần là một cận trên hoặc một cận dưới, và các dấu cho biết đó là loại nào.

## Các tổng riêng phần

Giữ các ký hiệu của Mục 2, và nhóm các số hạng của @eq:ie-general theo kích thước của tập chỉ số. Với $0 \le j \le n$, đặt
$$ S_j = \sum_{J \subseteq [n], \; \lvert J \rvert = j} \lvert A_J \rvert , $$
khi đó $S_0 = \lvert U \rvert$, $S_1 = \lvert A_1 \rvert + \dots + \lvert A_n \rvert$, và $S_2$ là tổng số phần tử của các giao từng cặp. Gọi $N_0$ là số phần tử không có tính chất nào. Khi đó @thm:inclusion-exclusion trở thành
$$ N_0 = S_0 - S_1 + S_2 - \dots + (-1)^n S_n . $$
Điều gì xảy ra nếu ta dừng sau số hạng $(-1)^t S_t$? Câu trả lời dựa trên một đẳng thức về hệ số nhị thức.

::: lemma lem:ie-partial-binomial (Các tổng đan dấu riêng phần)
Cho $m \ge 1$ và $t \ge 0$ là các số nguyên. Khi đó
$$ \sum_{j=0}^{t} (-1)^j \binom{m}{j} = (-1)^t \binom{m - 1}{t} . $$
:::

::: proof
Quy nạp theo $t$. Với $t = 0$, cả hai vế đều bằng 1. Giả sử đẳng thức đúng với $t$. Quy tắc Pascal cho $\binom{m}{t+1} = \binom{m-1}{t+1} + \binom{m-1}{t}$, nên
$$ \sum_{j=0}^{t+1} (-1)^j \binom{m}{j} = (-1)^t \binom{m-1}{t} + (-1)^{t+1} \binom{m-1}{t+1} + (-1)^{t+1} \binom{m-1}{t} = (-1)^{t+1} \binom{m-1}{t+1} . $$
Với $t \ge m$, vế phải bằng 0, đúng như tổng đầy đủ $(1-1)^m$ phải bằng.
:::

::: lean lem:ie-partial-binomial
:::

::: theorem thm:bonferroni (Bất đẳng thức Bonferroni)
Cho $A_1, \dots, A_n$ là các tập con của một tập hữu hạn $U$, và cho $0 \le t \le n$. Khi đó
$$ N_0 \le \sum_{j=0}^{t} (-1)^j S_j \quad \text{nếu $t$ chẵn,} \qquad N_0 \ge \sum_{j=0}^{t} (-1)^j S_j \quad \text{nếu $t$ lẻ.} $$
:::

::: proof
Như trong chứng minh của @thm:inclusion-exclusion, ta đếm xem tổng riêng phần đếm mỗi phần tử $x$ bao nhiêu lần. Gọi $m$ là số tính chất của $x$. Khi đó $x$ thuộc $\binom{m}{j}$ tập trong số các tập $A_J$ với $\lvert J \rvert = j$, nên nó đóng góp $\sum_{j=0}^{t} (-1)^j \binom{m}{j}$ vào tổng riêng phần. Nếu $m = 0$, đóng góp này bằng 1, bằng đúng đóng góp của nó vào $N_0$. Nếu $m \ge 1$, đóng góp này bằng $(-1)^t \binom{m-1}{t}$ theo @lem:ie-partial-binomial, trong khi $x$ đóng góp 0 vào $N_0$. Vậy
$$ \sum_{j=0}^{t} (-1)^j S_j - N_0 = (-1)^t \sum_{x \,:\, m(x) \ge 1} \binom{m(x) - 1}{t} , $$
trong đó $m(x)$ là số tính chất của $x$. Tổng ở vế phải lớn hơn hoặc bằng 0, nên hiệu có cùng dấu với $(-1)^t$ hoặc bằng 0.
:::

::: lean thm:bonferroni
:::

Chứng minh cho ta nhiều hơn các bất đẳng thức: nó cho cả sai số. Sai số nhỏ khi có ít phần tử có nhiều hơn $t$ tính chất, vì $\binom{m-1}{t} = 0$ với $m \le t$.

## Các ví dụ

Với $t = 1$, định lý nói rằng $N_0 \ge \lvert U \rvert - \sum_i \lvert A_i \rvert$. Viết theo hợp, điều này là
$$ \lvert A_1 \cup \dots \cup A_n \rvert \le \lvert A_1 \rvert + \dots + \lvert A_n \rvert , $$
tức là cận hợp. Đây là ước lượng đầu tiên nên thử khi một hợp khó đếm, và P1 dùng nó dưới dạng xác suất. Với $t = 2$, định lý cho một cận dưới của hợp: $\lvert A_1 \cup \dots \cup A_n \rvert \ge S_1 - S_2$.

::: example ex:ie-bonferroni-primes (Không chia hết cho số nào trong 2, 3, 5, 7)
Đếm các số trong $[1000]$ không chia hết cho số nào trong các số 2, 3, 5 và 7. Bốn số nguyên tố này cho
$$ S_0 = 1000, \quad S_1 = 500 + 333 + 200 + 142 = 1175, \quad S_2 = 166 + 100 + 71 + 66 + 47 + 28 = 478 , $$
$$ S_3 = 33 + 23 + 14 + 9 = 79, \quad S_4 = 4 . $$
Các tổng riêng phần là $1000$, $-175$, $303$, $224$ và $228$, và tổng cuối cùng chính là số đếm chính xác. @fig:ie-bonferroni biểu diễn các tổng này: chúng lần lượt nằm trên rồi dưới giá trị đúng, như @thm:bonferroni khẳng định.
:::

::: figure fig:ie-bonferroni {fig=d1-bonferroni-bounds width=0.8}
Các tổng riêng phần $\sum_{j \le t} (-1)^j S_j$ cho các số trong $[1000]$ không chia hết cho số nào trong 2, 3, 5, 7. Các tổng với $t$ chẵn (chấm đặc) là cận trên, còn các tổng với $t$ lẻ (chấm rỗng) là cận dưới của số đếm đúng 228, ứng với đường nét đứt.
:::

Các cận đầu tiên của ví dụ rất kém: $-175$ đúng là một cận dưới nhưng không cho biết gì. Các tổng riêng phần hữu ích khi các số hạng $S_j$ trở nên nhỏ, như với các hoán vị không điểm bất động. Ở đó $S_j = \binom{n}{j} (n - j)! = n!/j!$, nên các cận nói rằng $D_n / n!$ nằm giữa hai tổng riêng phần liên tiếp bất kỳ của $\sum_k (-1)^k / k!$. Dừng ở $t = 2$ cho thấy nhiều nhất một nửa số hoán vị của $[n]$ là hoán vị không điểm bất động, và dừng ở $t = 3$ cho thấy ít nhất một phần ba là như vậy, với mọi $n \ge 3$.

::: example ex:ie-birthdays (Trùng ngày sinh, một cận thô)
Mỗi người trong 23 người viết ra một trong 365 ngày. Trong $365^{23}$ danh sách, có bao nhiêu danh sách có ít nhất một cặp người viết cùng một ngày? Gọi $B_{ab}$ là tập các danh sách trong đó hai người $a$ và $b$ viết cùng một ngày, với mỗi cặp trong $\binom{23}{2} = 253$ cặp. Mỗi $B_{ab}$ có $365^{22}$ danh sách, nên cận hợp cho nhiều nhất $253 \cdot 365^{22}$ danh sách, tức là $253/365 \approx 0.69$ tổng số danh sách. Tỉ lệ chính xác, mà P1 sẽ tính, vào khoảng $0.51$.
:::

::: check chk:ie-bonferroni
1. Tính các cận với $t = 1$ và $t = 2$ trong @ex:ie-none-of-three, và kiểm tra rằng chúng nằm đúng phía so với 26.
2. Dùng @thm:bonferroni với $t = 2$ và $t = 3$ để chặn $D_5 / 5!$, và so sánh với $44/120$.
3. Với những $t$ nào thì tổng riêng phần bằng $N_0$ khi không có phần tử nào có nhiều hơn hai tính chất?
:::
