---
title: "Cắt một tập"
source: content/P8-high-dimensional-probability/12-generic-chaining/04-gnc-partition.md
source_hash: "a6dabf3b"
translator: agent
reviewed_by: ""
---

Trong mục này, $T$ là một tập có một khoảng cách $d$ và có đường kính hữu hạn $\Delta = \Delta(T)$, còn $F$ là một phiếm hàm thỏa mãn điều kiện tăng trưởng với các hằng số $c_0$ và $r$. Ta xây dựng các phân hoạch có tổng @eq:gnc-partitions không vượt quá một hằng số nhân với $F(T) + \Delta$. Ở đây không có biến ngẫu nhiên nào.

Kế hoạch gồm ba bước.

1. *Một lần cắt.* Từ một tập $A$, ta lấy ra $2^{2^n} - 1$ hình cầu bán kính $a$, mỗi lần chọn hình cầu mà $F$ lớn nhất ở gần tâm. Theo điều kiện tăng trưởng, khi đó $F$ nhỏ hơn $F(A)$ một lượng cỡ $a 2^{n/2}$ ở gần mỗi điểm của phần còn lại.
2. *Mọi lần cắt.* Ở mỗi mức, ta cắt mỗi phần theo cách này. Một điểm trong một hình cầu nhận được một phần nhỏ hơn nhiều. Với một điểm trong phần còn lại, $F$ đã giảm.
3. *Một nhánh.* Ta đi theo các phần chứa một điểm $t$. Các đường kính được trả bằng một chuỗi hình học hoặc bằng sự giảm của $F$.

## Một lần cắt

::: lemma lem:gnc-cut (Một phép cắt tham lam) {lean="none: một bước của thm:gnc-partition"}
Cho $F(T) < \infty$, cho $A \subseteq T$ khác rỗng, $a > 0$, $n \ge 0$ và $N = 2^{2^n}$. Khi đó $A$ là hợp của nhiều nhất $N$ tập khác rỗng, rời nhau, thuộc hai loại sau.

1. Nhiều nhất $N - 1$ *mảnh*. Mỗi mảnh nằm trong một hình cầu mở bán kính $a$ có tâm thuộc mảnh đó.
2. Có thể có một *phần còn lại* $D$. Với mỗi $t \in D$
$$ F\big( D \cap B(t, a/r) \big) \le F(A) - \tfrac12 c_0 \, a \, 2^{n/2} . $$ {#eq:gnc-cut}
:::

::: proof
Đặt $D_0 = A$ và $\eta = \frac12 c_0 a 2^{n/2}$. Nếu $D_{l-1} \ne \emptyset$ và $l \le N - 1$ thì chọn $t_l \in D_{l-1}$ với
$$ F\big( D_{l-1} \cap B(t_l, a/r) \big) \ge \sup_{t \in D_{l-1}} F\big( D_{l-1} \cap B(t, a/r) \big) - \eta . $$ {#eq:gnc-greedy}
Có thể chọn như vậy, vì cận trên đúng không vượt quá $F(A) \le F(T) < \infty$. Tập $D_{l-1} \cap B(t_l, a)$ là một mảnh, và $D_l = D_{l-1} \setminus B(t_l, a)$. Nếu có một $D_l$ rỗng thì không có phần còn lại. Trong trường hợp ngược lại, phần còn lại là $D = D_{N-1}$.

Cho $t \in D$ và đặt $t_N = t$. Mỗi $t_m$ không thuộc hình cầu của các điểm trước đó, nên $d(t_l, t_m) \ge a$ với $l < m \le N$. Đặt $H_l = D_{l-1} \cap B(t_l, a/r)$ với $l < N$ và $H_N = D \cap B(t, a/r)$. Vì $t \in D \subseteq D_{l-1}$, cách chọn @eq:gnc-greedy cho $F(H_l) \ge F( D_{l-1} \cap B(t, a/r) ) - \eta \ge F(H_N) - \eta$. Mọi $H_l$ nằm trong $A$. Theo @eq:gnc-growth-condition, $F(A) \ge 2 \eta + \min_l F(H_l) \ge \eta + F(H_N)$, và đây là @eq:gnc-cut.
:::

@fig:gnc-cut cho thấy một phép cắt như vậy. Phần còn lại có thể lớn, và @eq:gnc-cut chỉ nói về các hình cầu nhỏ trong phần này. Vì vậy, phần lợi chỉ thấy được sau hai tỉ lệ nữa.

::: figure fig:gnc-cut {fig=p8-gnc-cut width=0.72}
Một phép cắt tham lam của một tập $A$ gồm $900$ điểm trong mặt phẳng với $N = 4$. Các mảnh 1, 2, 3 gồm các điểm trong những đường tròn bán kính $a$ mà không thuộc đường tròn nào trước đó. Các điểm nằm ngoài các đường tròn tạo thành phần còn lại, và $14$ điểm trong số này nằm ngoài hình vẽ. Khi chọn các tâm, $F(H)$ là số điểm của $H$; hình chỉ cho thấy dạng của phép cắt.
:::

## Các phân hoạch

::: theorem thm:gnc-partition (Phân hoạch từ điều kiện tăng trưởng) {lean="none: có thể có một liên kết về sau; phát biểu không chứa xác suất"}
Cho $\Delta(T) < \infty$, và cho $F$ thỏa mãn điều kiện tăng trưởng với các hằng số $c_0$ và $r$ và với $F(T) < \infty$. Khi đó $T$ có một dãy phân hoạch chấp nhận được với
$$ \sup_{t \in T} \sum_{n=0}^\infty 2^{n/2} \Delta(A_n(t)) \le \frac{120 \, r}{c_0} F(T) + 6 \, \Delta(T) . $$ {#eq:gnc-partition}
:::

::: proof
Nếu $\Delta = 0$ thì lấy $\mathcal{A}_n = \{T\}$ với mọi $n$. Cho $\Delta > 0$ và đặt $s = 2r \ge 4$.

*Cách xây dựng.* Mỗi phần nhận một chỉ số $k \in \{0, 1, 2, \ldots\}$, và
$$ \text{một phần có chỉ số } k \ge 1 \text{ nằm trong một hình cầu mở bán kính } \tfrac12 \Delta s^{-k} . $$ {#eq:gnc-index}
Vậy đường kính của phần đó không vượt quá $\Delta s^{-k}$, và điều này cũng đúng với $k = 0$. Cho $\mathcal{A}_0 = \{T\}$, trong đó $T$ có chỉ số $0$. Khi đã có $\mathcal{A}_n$, ta cắt mỗi phần $A$ có chỉ số $k$ theo @lem:gnc-cut với $a = \frac12 \Delta s^{-k-1}$ và $N = 2^{2^n}$. Các mảnh nhận chỉ số $k + 1$, còn phần còn lại giữ chỉ số $k$. Tất cả các tập này tạo thành $\mathcal{A}_{n+1}$. Khi đó @eq:gnc-index lại đúng, và $\lvert \mathcal{A}_{n+1} \rvert \le 2^{2^n} \cdot 2^{2^n} = 2^{2^{n+1}}$.

*Các chặng của một nhánh.* Cố định $t \in T$ và viết $A_n = A_n(t)$. Từ một mức sang mức tiếp theo, chỉ số của $A_n$ giữ nguyên hoặc tăng thêm $1$. Cho $n_k, n_k + 1, \ldots, m_k$ là các mức có chỉ số bằng $k$. Ta gọi các mức này là chặng $k$. Vậy $n_0 = 0$ và $n_{k+1} = m_k + 1$. Nếu $n_k < m_k$ thì $A_{m_k}$ là phần còn lại trong một phép cắt của $A_{m_k - 1}$ với $a = \frac12 \Delta s^{-k-1}$, và @eq:gnc-cut cho
$$ F\big( A_{m_k} \cap B(t, a/r) \big) \le F(A_{m_k - 1}) - \tfrac14 c_0 \, \Delta s^{-k-1} \, 2^{(m_k - 1)/2} . $$ {#eq:gnc-run}
Một chặng không thể kéo dài vô hạn. Nếu không, cùng bất đẳng thức đó sẽ đúng với mỗi $m$ lớn thay cho $m_k$, và khi đó $F(T) \ge \frac14 c_0 \Delta s^{-k-1} 2^{(m-1)/2}$ với mọi $m$ lớn.

Đặt $b_k = \Delta s^{-k} \, 2^{m_k/2}$. Các mức của chặng $k$ góp nhiều nhất
$$ \Delta s^{-k} \sum_{n \le m_k} 2^{n/2} \le (2 + \sqrt2) \, b_k $$ {#eq:gnc-run-sum}
vào tổng trong @eq:gnc-partition. Vậy ta phải chặn $\sum_k b_k$.

*Các chặng dài.* Cho $n_k < m_k$. Trong @eq:gnc-run, bán kính là $a/r = \frac{1}{2r} \Delta s^{-k-1} = \Delta s^{-k-2}$. Phần $A_{n_{k+2}}$ có chỉ số $k + 2$. Theo @eq:gnc-index, mỗi điểm của phần này có khoảng cách nhỏ hơn $\Delta s^{-k-2}$ đến $t$. Vậy $A_{n_{k+2}} \subseteq A_{m_k} \cap B(t, a/r)$, và
$$ F(A_{m_k - 1}) - F(A_{n_{k+2}}) \ge \frac{c_0}{4s} \, \Delta s^{-k} \, 2^{(m_k - 1)/2} = \frac{c_0}{8 \sqrt2 \, r} \, b_k . $$ {#eq:gnc-long}
Cho $k$ và $k'$ là hai chặng dài có cùng tính chẵn lẻ với $k < k'$. Khi đó $n_{k+2} \le n_{k'} \le m_{k'} - 1$. Vậy, khi chỉ xét các chặng dài có cùng tính chẵn lẻ, các khoảng từ $m_k - 1$ đến $n_{k+2}$ không chồng lên nhau. Vì $F(A_n)$ giảm theo $n$ và không nhỏ hơn $0$, với mỗi tính chẵn lẻ, tổng các vế trái của @eq:gnc-long không vượt quá $F(T)$. Do đó tổng các số $b_k$ của các chặng dài không vượt quá $16 \sqrt2 \, r F(T)/c_0$.

*Các chặng ngắn.* Cho $n_k = m_k$. Nếu $k = 0$ thì $b_0 = \Delta$. Nếu $k \ge 1$ thì $m_k = m_{k-1} + 1$, nên $b_k = \frac{\sqrt2}{s} b_{k-1} \le \frac{\sqrt2}{4} b_{k-1}$.

*Tổng.* Với mỗi $M$
$$ \sum_{k \le M} b_k \le \frac{16 \sqrt2 \, r}{c_0} F(T) + \Delta + \frac{\sqrt2}{4} \sum_{k \le M} b_k . $$
Giải ra tổng này, cho $M \to \infty$ rồi nhân với $2 + \sqrt2$ trong @eq:gnc-run-sum. Nhân tử của $r F(T)/c_0$ là $(2 + \sqrt2) \, 16 \sqrt2 / (1 - \sqrt2/4) < 120$, và nhân tử của $\Delta$ là $(2 + \sqrt2)/(1 - \sqrt2/4) < 6$.
:::

@fig:gnc-tree cho thấy một nhánh. Trong một chặng ngắn, các đường kính giảm nhanh hơn mức tăng của các trọng số $2^{n/2}$. Trong một chặng dài, trọng số tăng trong khi đường kính cố định, và $F$ phải trả cho số hạng cuối cùng.

::: figure fig:gnc-tree {fig=p8-gnc-tree width=0.95}
Năm mức đầu tiên của một cây phân hoạch. Tại mỗi nút có các đường đi xuống, đường cuối cùng bên phải dẫn đến phần còn lại. Các đường khác dẫn đến các mảnh, và hình chỉ vẽ một số phần. Nhánh của một điểm $t$ được tô màu, và số ghi tại một nút là chỉ số của nút đó. Nhánh này có các chặng $0$ (các mức từ $0$ đến $2$), $1$ (mức $3$) và $2$ (từ mức $4$).
:::

::: check chk:gnc-partition
1. Vì sao cách chọn tham lam lấy giá trị lớn nhất của $F$ trước? Chứng minh không còn đúng ở chỗ nào nếu chọn $t_l$ tùy ý?
2. Cho $T$ hữu hạn. Các phần có dạng như thế nào khi $n$ lớn, và vì sao tổng trong @eq:gnc-partition hữu hạn?
:::
