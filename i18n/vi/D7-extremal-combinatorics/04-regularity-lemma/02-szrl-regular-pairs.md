---
title: "Các cặp chính quy"
source: content/D7-extremal-combinatorics/04-regularity-lemma/02-szrl-regular-pairs.md
source_hash: "e5afdd4e"
translator: agent
reviewed_by: ""
---

## Mật độ của một cặp

::: definition def:szrl-density (Mật độ cạnh)
Cho $A$ và $B$ là các tập đỉnh khác rỗng của một đồ thị $G$. Ta viết $e(A, B)$ cho số cặp $(a, b)$ với $a \in A$, $b \in B$ sao cho $ab$ là một cạnh. **Mật độ cạnh** của cặp $(A, B)$ là
$$ d(A, B) = \frac{e(A, B)}{\lvert A \rvert \, \lvert B \rvert} . $$
:::

Với hai tập rời nhau, $e(A, B)$ là số cạnh giữa $A$ và $B$. Định nghĩa cũng cho phép các tập có phần chung. Khi đó một cạnh có cả hai đầu mút trong $A \cap B$ được đếm hai lần, mỗi thứ tự một lần. Nói riêng, $e(V, V) = 2m$ với một đồ thị có $m$ cạnh, theo @thm:handshake. Trong ma trận, $e(A, B)$ là số ô đen của khối có các hàng của $A$ và các cột của $B$. Vậy $0 \le d(A, B) \le 1$ và $d(A, B) = d(B, A)$.

Ta sẽ dùng đi dùng lại một điều đơn giản. Nếu $A$ được chia thành các phần $A_1, \dots, A_r$ và $B$ được chia thành các phần $B_1, \dots, B_s$ thì $e(A, B) = \sum_{i, j} e(A_i, B_j)$, do đó
$$ d(A, B) = \sum_{i=1}^r \sum_{j=1}^s \frac{\lvert A_i \rvert \, \lvert B_j \rvert}{\lvert A \rvert \, \lvert B \rvert} \, d(A_i, B_j) . $$ {#eq:szrl-density-mean}
Mật độ của một khối là trung bình có trọng số của các mật độ của các phần của nó.

## Màu xám đều

::: definition def:szrl-regular-pair (Cặp chính quy)
Cho $\varepsilon > 0$, và cho $A$ và $B$ là các tập đỉnh khác rỗng của một đồ thị $G$. Cặp $(A, B)$ là một **cặp ε-chính quy** nếu
$$ \lvert d(X, Y) - d(A, B) \rvert \le \varepsilon $$
với mọi tập $X \subseteq A$ và $Y \subseteq B$ có $\lvert X \rvert \ge \varepsilon \lvert A \rvert$ và $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. Nếu cặp đó không $\varepsilon$-chính quy thì hai tập $X$ và $Y$ có kích thước như trên mà $\lvert d(X, Y) - d(A, B) \rvert > \varepsilon$ được gọi là một *nhân chứng*.
:::

Số $\varepsilon$ có hai nhiệm vụ: nó là sai số cho phép, và nó cho biết những tập nào đủ lớn để được xét. Vì vậy một cặp $\varepsilon$-chính quy cũng $\varepsilon'$-chính quy với mỗi $\varepsilon' \ge \varepsilon$. Với $\varepsilon \ge 1$, mọi cặp đều $\varepsilon$-chính quy, vì các mật độ nằm trong $[0, 1]$. @fig:szrl-regular-pair so sánh hai cặp có mật độ khoảng $\frac{1}{2}$.

::: figure fig:szrl-regular-pair {fig=d7-szrl-regular-pair width=0.95}
Hai cặp $(A, B)$ với 32 và 32 đỉnh, vẽ dưới dạng các khối của một ma trận. Các hàng là $A$, các cột là $B$. (a) Mỗi ô là đen với xác suất $\frac{1}{2}$. Trong 1024 ô có 517 ô đen, nên mật độ là 0.505. Khung cho thấy $X$ và $Y$, mỗi tập 12 đỉnh, với mật độ 0.528. (b) Hai góc phần tư là đen, nên mật độ là $\frac{1}{2}$. Khung cho thấy $X$ và $Y$, mỗi tập 12 đỉnh, với mật độ 1.
:::

Một cặp không có cạnh nào ở giữa, một cặp có đủ mọi cạnh, và một cặp gồm hai đỉnh đơn lẻ đều $\varepsilon$-chính quy với mỗi $\varepsilon > 0$. Cặp thứ hai của hình không $\varepsilon$-chính quy với bất kỳ $\varepsilon < \frac{1}{2}$ nào, vì hai tập của một góc phần tư màu đen là một nhân chứng. Với một cặp ngẫu nhiên, mọi cặp tập lớn đều có mật độ xấp xỉ như nhau.

::: example ex:szrl-random (Một cặp ngẫu nhiên)
Cho $A$ và $B$ có $k$ đỉnh mỗi tập, và nối mỗi $a \in A$ với mỗi $b \in B$ với xác suất $\frac{1}{2}$, mọi lựa chọn đều độc lập với nhau. Với $X$ và $Y$ cố định có từ $\varepsilon k$ đỉnh trở lên, mật độ $d(X, Y)$ là trung bình của ít nhất $\varepsilon^2 k^2$ lựa chọn độc lập. Theo @thm:hoeffding, nó lệch khỏi $\frac{1}{2}$ nhiều hơn $\frac{\varepsilon}{2}$ với xác suất không quá $2 e^{-\varepsilon^4 k^2/2}$. Có không quá $4^k$ cặp $(X, Y)$, và $4^k$ tăng chậm hơn $e^{\varepsilon^4 k^2/2}$ rất nhiều. Vậy với $\varepsilon$ cố định và $k$ lớn, cặp này $\varepsilon$-chính quy với xác suất gần 1. @exr:szrl-random-pair yêu cầu các chi tiết.
:::

## Các phần lớn của một cặp chính quy

Một phần lớn của một cặp chính quy lại là một cặp chính quy, với một tham số kém hơn một chút. Việc này được gọi là cắt lát.

::: lemma lem:szrl-slicing (Cắt lát)
Cho $0 < \varepsilon \le \alpha \le 1$, và cho $(A, B)$ là một cặp $\varepsilon$-chính quy. Cho $A' \subseteq A$ và $B' \subseteq B$ với $\lvert A' \rvert \ge \alpha \lvert A \rvert$ và $\lvert B' \rvert \ge \alpha \lvert B \rvert$. Khi đó $\lvert d(A', B') - d(A, B) \rvert \le \varepsilon$, và cặp $(A', B')$ là $\varepsilon'$-chính quy với $\varepsilon' = \max \left( \frac{\varepsilon}{\alpha}, 2 \varepsilon \right)$.
:::

::: proof
Khẳng định thứ nhất chính là định nghĩa, vì $\alpha \ge \varepsilon$. Với khẳng định thứ hai, cho $X \subseteq A'$ và $Y \subseteq B'$ với $\lvert X \rvert \ge \varepsilon' \lvert A' \rvert$ và $\lvert Y \rvert \ge \varepsilon' \lvert B' \rvert$. Khi đó $\lvert X \rvert \ge \frac{\varepsilon}{\alpha} \cdot \alpha \lvert A \rvert = \varepsilon \lvert A \rvert$, và tương tự $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. Vậy $\lvert d(X, Y) - d(A, B) \rvert \le \varepsilon$. Cùng với khẳng định thứ nhất, hiệu giữa $d(X, Y)$ và $d(A', B')$ không quá $2 \varepsilon \le \varepsilon'$.
:::

Chẳng hạn, cho $(A, B)$ là một cặp 0.01-chính quy. Một nửa của $A$ và một nửa của $B$ tạo thành một cặp 0.02-chính quy. Các phần chứa một phần mười số đỉnh tạo thành một cặp 0.1-chính quy, và mật độ của nó vẫn khác $d(A, B)$ không quá 0.01. Về các phần nhỏ hơn $\varepsilon \lvert A \rvert$, ta không biết gì.

## Hầu hết các bậc đều điển hình

Trong một cặp có mật độ $d$, trung bình một đỉnh của $A$ có $d \lvert B \rvert$ đỉnh kề trong $B$. Trong một cặp chính quy, hầu hết các đỉnh có số đỉnh kề gần với con số này, và điều đó cũng đúng với số đỉnh kề trong một tập con lớn của $B$. Với một đỉnh $v$, gọi $N(v)$ là tập các đỉnh kề của nó.

::: lemma lem:szrl-degrees (Các bậc điển hình)
Cho $(A, B)$ là một cặp $\varepsilon$-chính quy có mật độ $d$, và cho $Y \subseteq B$ với $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. Khi đó có ít hơn $\varepsilon \lvert A \rvert$ đỉnh $a \in A$ thỏa mãn $\lvert N(a) \cap Y \rvert < (d - \varepsilon) \lvert Y \rvert$, và có ít hơn $\varepsilon \lvert A \rvert$ đỉnh $a \in A$ thỏa mãn $\lvert N(a) \cap Y \rvert > (d + \varepsilon) \lvert Y \rvert$.
:::

::: proof
Gọi $X$ là tập các đỉnh có tính chất thứ nhất. Nếu $X$ khác rỗng thì $e(X, Y) = \sum_{a \in X} \lvert N(a) \cap Y \rvert < (d - \varepsilon) \lvert X \rvert \, \lvert Y \rvert$, nên $d(X, Y) < d - \varepsilon$. Theo định nghĩa của cặp chính quy, $\lvert X \rvert < \varepsilon \lvert A \rvert$. Khẳng định thứ hai có cùng chứng minh.
:::

Phần lớn các ứng dụng bắt đầu bằng bổ đề này. Chương 5 dùng nó cho bổ đề đếm.

::: pitfall pit:szrl-small-sets (Từng đỉnh đơn lẻ có thể xấu)
Một cặp chính quy không cho biết gì về các tập nhỏ, và không cho biết gì về một đỉnh đơn lẻ. Lấy một cặp đầy đủ với 100 và 100 đỉnh, rồi xóa cả 100 cạnh tại một đỉnh $a$. Cặp mới có mật độ 0.99. Nó 0.1-chính quy, vì $a$ chiếm không quá một phần mười của một tập $X$ có ít nhất 10 đỉnh, do đó $d(X, Y) \ge 0.9$ với mỗi $Y$. Nhưng $a$ không có đỉnh kề nào cả. Một lập luận với các cặp chính quy trước hết phải bỏ đi các đỉnh có bậc xấu.
:::

::: check chk:szrl-regular-pairs
1. Cho $A$ và $B$ có 4 đỉnh mỗi tập, và cho các cạnh giữa chúng tạo thành một cặp ghép hoàn hảo. Tìm $d(A, B)$, và tìm một nhân chứng cho thấy cặp này không $\frac{1}{4}$-chính quy.
2. Chứng minh @eq:szrl-density-mean từ định nghĩa của mật độ.
3. Cặp $(A, B)$ là 0.05-chính quy với mật độ 0.6 và $\lvert A \rvert = \lvert B \rvert = 1000$. Cho $Y \subseteq B$ có 200 đỉnh. Bạn có thể nói gì về số đỉnh trong $A$ có ít hơn 110 đỉnh kề trong $Y$? Nếu $Y$ có 40 đỉnh thì sao?
:::
