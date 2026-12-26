---
title: Bao hàm và loại trừ như một phép đối hợp
source: content/D2-combinatorics/01-involutions/03-invol-inclusion-exclusion.md
source_hash: "1a792257"
translator: agent
reviewed_by: ""
---

D1 đã chứng minh nguyên lý bao hàm và loại trừ bằng cách đếm xem công thức đếm mỗi phần tử bao nhiêu lần, và định lý nhị thức lo phần triệt tiêu (@thm:inclusion-exclusion). Ở cuối chứng minh, D1 nhận xét rằng một cách ghép cặp các tập có thể thay cho định lý nhị thức. Mục này biến nhận xét đó thành một phép đối hợp đổi dấu duy nhất trên một tập có dấu duy nhất. Rồi cũng phép đối hợp đó đếm các hoán vị không điểm bất động và các toàn ánh, và chứng minh đẳng thức nằm sau phép nghịch đảo nhị thức.

## Một tập có dấu cho cả công thức

Cho $U$ là một tập hữu hạn và cho $A_1, \dots, A_n \subseteq U$, với $A_J = \bigcap_{i \in J} A_i$ và $A_\varnothing = U$ như trong D1. Với $x \in U$, đặt $P(x) = \{ i : x \in A_i \}$ là tập các tính chất của $x$.

::: proposition prop:invol-inclusion-exclusion (Bao hàm và loại trừ bằng một phép đối hợp) {lean="none: thư viện này chỉ có giá trị của tổng có dấu, chưa có phép đối hợp"}
Cho $\Omega$ là tập các cặp $(x, T)$ với $x \in U$ và $T \subseteq P(x)$, với dấu $(-1)^{\lvert T \rvert}$. Ánh xạ
$$ \iota(x, T) = \begin{cases} (x, T \triangle \{\min P(x)\}) & \text{nếu } P(x) \neq \varnothing , \\ (x, T) & \text{nếu } P(x) = \varnothing \end{cases} $$
là một phép đối hợp đổi dấu của $\Omega$. Các điểm bất động của nó là các cặp $(x, \varnothing)$ với $x$ không thuộc $A_i$ nào, và
$$ \Bigl\lvert U \setminus \bigcup_{i=1}^n A_i \Bigr\rvert = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \lvert A_J \rvert . $$
:::

::: proof
Cặp $(x, T)$ nằm trong $\Omega$ đúng khi $x \in A_T$. Vậy với mỗi $J \subseteq [n]$, các cặp với $T = J$ chính là các phần tử của $A_J$, và tổng có dấu của $\Omega$ là vế phải. Ánh xạ giữ nguyên $x$, nên nó giữ nguyên $P(x)$ và phần tử nhỏ nhất $i_0$ của nó. Tập $T \triangle \{i_0\}$ lại là một tập con của $P(x)$. Bật tắt $i_0$ hai lần cho lại $T$, nên $\iota$ là một phép đối hợp, và ở ngoài các điểm bất động nó thay đổi $\lvert T \rvert$ đi một. Nếu $P(x) \neq \varnothing$, thì $(x, T)$ không bất động. Nếu $P(x) = \varnothing$, thì $T = \varnothing$ là lựa chọn duy nhất. Vậy các điểm bất động là các cặp $(x, \varnothing)$ với $P(x) = \varnothing$, tất cả đều dương, và @thm:invol-signed-sum cho công thức.
:::

Chứng minh dùng khuôn mẫu của @sec:invol-signed-sets. Phần tử $x$ xác định một vị trí, tức là tính chất nhỏ nhất của nó, và phép đối hợp thay đổi $T$ tại vị trí đó. Việc thay đổi $T$ không làm dịch chuyển vị trí, vì vị trí chỉ phụ thuộc vào $x$. @fig:invol-toggle cho thấy các cặp với ba phần tử.

::: figure fig:invol-toggle {fig=d2-invol-toggle width=0.95}
Các cặp $(x, T)$ cho một phần tử $x$, vẽ thành các tập con $T$ của $P(x)$ sắp theo quan hệ bao hàm. Bên trái: $x$ không có tính chất nào, và $(x, \varnothing)$ là một điểm bất động. Ở giữa: $P(x) = \{2, 3\}$, và phép bật tắt 2 ghép bốn tập dọc theo các cạnh tô màu. Bên phải: $P(x) = \{1, 2, 3\}$, và phép bật tắt 1 ghép tám tập dọc theo bốn cạnh tô màu của hình lập phương.
:::

Hãy so sánh chứng minh này với chứng minh của D1. D1 lấy tổng theo $x$ trước và tính mỗi tổng bên trong $\sum_{T \subseteq P(x)} (-1)^{\lvert T \rvert} = (1 - 1)^{\lvert P(x) \rvert}$. Phép đối hợp làm việc trên toàn bộ $\Omega$ cùng một lúc, và nó không cần tính toán gì. Nó cũng cho dạng [có trọng]{.idx} mà không tốn công. Gán cho mỗi $x$ một trọng số $w(x)$ và cho mỗi cặp $(x, T)$ trọng số $w(x)$. Phép đối hợp giữ nguyên $x$, nên nó giữ nguyên trọng số, và
$$ \sum_{x \in U,\ P(x) = \varnothing} y^{w(x)} = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \sum_{x \in A_J} y^{w(x)} . $$ {#eq:invol-weighted-ie}

## Lại nói về hoán vị không điểm bất động và toàn ánh

Trong phần lớn các ứng dụng, chính các phần tử $x$ là những cấu trúc, và $T$ là một tập các vị trí được đánh dấu, nơi cấu trúc là xấu. Một [[derangement|hoán vị không điểm bất động]] của $[n]$ là một hoán vị không có điểm bất động nào. Số $D_n$ của chúng được cho bởi @eq:ie-derangements.

::: proposition prop:invol-derangement-involution (Hoán vị không điểm bất động bằng một phép đối hợp) {lean="none: thư viện này chỉ có công thức cho số hoán vị không có điểm bất động, chưa có phép đối hợp"}
Cho $\Omega_n$ là tập các cặp $(\sigma, T)$ trong đó $\sigma$ là một hoán vị của $[n]$ và $T$ là một tập các điểm bất động của $\sigma$, với dấu $(-1)^{\lvert T \rvert}$. Bật tắt điểm bất động nhỏ nhất của $\sigma$ trong $T$ là một phép đối hợp đổi dấu, có các điểm bất động là các cặp $(\sigma, \varnothing)$ với $\sigma$ là một hoán vị không điểm bất động. Vậy
$$ D_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)! . $$
:::

::: proof
Đây là @prop:invol-inclusion-exclusion với $U$ là các hoán vị của $[n]$ và $A_i$ là các hoán vị giữ cố định $i$. Để đếm các cặp với $\lvert T \rvert = k$, hãy chọn tập $T$ theo $\binom{n}{k}$ cách rồi chọn một hoán vị giữ cố định mỗi điểm của $T$, tức là một hoán vị của $n - k$ điểm còn lại.
:::

Với $n = 3$ tổng có dấu là $6 - 3 \cdot 2 + 3 \cdot 1 - 1 = 2$, và hai hoán vị không điểm bất động là $231$ và $312$. Trong 16 cặp của $\Omega_3$, phép đối hợp ghép 14 cặp thành bảy đôi. Chẳng hạn, phép đồng nhất có các điểm bất động $1, 2, 3$, và phép đối hợp ghép $(123, T)$ với $(123, T \triangle \{1\})$ với mỗi $T$.

[[surjection-count|Toàn ánh]] cũng được xử lý theo cách đó. Cho $\Omega$ là tập các cặp $(f, T)$ trong đó $f: [n] \to [k]$ là một ánh xạ và $T$ là một tập các giá trị mà $f$ bỏ sót. Bật tắt giá trị bị bỏ sót nhỏ nhất là một phép đối hợp đổi dấu có các điểm bất động là các toàn ánh. Có $\binom{k}{j}(k - j)^n$ cặp với $\lvert T \rvert = j$, và điều này cho @eq:ie-surjections.

## Đẳng thức nằm sau phép nghịch đảo nhị thức

Một phép đối hợp duy nhất cũng có thể chứng minh một đẳng thức ma trận.

::: example
Với $0 \le m \le n$,
$$ \sum_{k=m}^{n} (-1)^{k - m} \binom{n}{k} \binom{k}{m} = [m = n] , $$ {#eq:invol-binomial-inverse}
trong đó $[m = n]$ bằng 1 nếu $m = n$ và bằng 0 trong các trường hợp khác. Vế trái là tổng có dấu của các cặp $(K, M)$ với $M \subseteq K \subseteq [n]$ và $\lvert M \rvert = m$, với dấu $(-1)^{\lvert K \rvert - m}$. Nếu $M \neq [n]$, gọi $i$ là phần tử nhỏ nhất của $[n] \setminus M$ và bật tắt $i$ trong $K$. Tập $M$ không đổi, nên $i$ không đổi, và dấu bị đảo. Điểm bất động duy nhất có thể có là $K = M = [n]$, và nó tồn tại đúng khi $m = n$.
:::

Ở dạng ma trận, @eq:invol-binomial-inverse nói rằng các ma trận tam giác dưới $\bigl(\binom{n}{k}\bigr)$ và $\bigl((-1)^{n-k}\binom{n}{k}\bigr)$, với các hàng và cột $0, 1, \dots, N$, là nghịch đảo của nhau. Vậy nếu $b_n = \sum_k \binom{n}{k} a_k$ với mọi $n$, thì $a_n = \sum_k (-1)^{n-k} \binom{n}{k} b_k$. Đây là [phép nghịch đảo nhị thức]{.idx}. Chẳng hạn, $n! = \sum_k \binom{n}{k} D_k$, vì một hoán vị là một tập các điểm bất động cùng một hoán vị không điểm bất động của phần còn lại. Phép nghịch đảo nhị thức biến đẳng thức này thành lại công thức của @prop:invol-derangement-involution. Chương 9 mở rộng phép nghịch đảo này từ các tập con của $[n]$ sang mọi tập sắp thứ tự bộ phận hữu hạn.

::: check chk:invol-inclusion-exclusion
1. Liệt kê các cặp $(\sigma, T)$ của $\Omega_3$ với $\sigma = 132$, và tìm đối tác của mỗi cặp dưới phép đối hợp của @prop:invol-derangement-involution.
2. Kiểm tra @eq:invol-binomial-inverse với $n = 3$ và $m = 1$ bằng cách tính tổng.
:::
