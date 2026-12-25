---
title: "Thứ tự trội"
source: content/A8-representations-of-finite-groups/08-symmetric-group/03-symr-dominance.md
source_hash: "71c2d4da"
translator: agent
reviewed_by: ""
---

$\xi^\lambda$ có thể có những thành phần nào? Câu trả lời dùng một thứ tự bộ phận trên các phân hoạch. Một phân hoạch là lớn theo thứ tự này khi biểu đồ của nó có các hàng trên cùng dài.

::: definition def:symr-dominance (Thứ tự trội)
Cho $\lambda$ và $\mu$ là các phân hoạch của $n$. Khi đó $\mu$ trội hơn $\lambda$, viết là $\mu \trianglerighteq \lambda$, nếu
$$ \mu_1 + \dots + \mu_i \ge \lambda_1 + \dots + \lambda_i \qquad \text{for all } i \ge 1 . $$
Quan hệ này là **thứ tự trội**. Ta viết $\mu \triangleright \lambda$ khi $\mu \trianglerighteq \lambda$ và $\mu \ne \lambda$.
:::

::: lean def:symr-dominance
:::

Quan hệ này có tính phản xạ và bắc cầu. Nó phản đối xứng, vì các tổng riêng xác định các phần. Vậy nó là một thứ tự bộ phận. Phân hoạch $(n)$ trội hơn mọi phân hoạch khác, và mọi phân hoạch khác trội hơn $(1^n)$. Với $n \le 5$ hai phân hoạch bất kỳ đều so sánh được, nhưng với $n = 6$ các tổng riêng của $(4, 1, 1)$ là $4, 5, 6$ và các tổng riêng của $(3, 3)$ là $3, 6, 6$. Không phân hoạch nào trội hơn phân hoạch kia. Điều tương tự đúng với $(4, 1^{n - 4})$ và $(3, 3, 1^{n - 6})$, nên thứ tự này không toàn phần với $n \ge 6$. @fig:symr-dominance vẽ thứ tự này trên $11$ phân hoạch của $6$.

::: figure fig:symr-dominance {fig=a8-symr-dominance width=0.95}
Biểu đồ Hasse của thứ tự trội trên các phân hoạch của $6$, với $(6)$ ở bên trái và $(1^6)$ ở bên phải. Một cạnh nối $\mu$ bên trái với $\lambda$ bên phải khi $\mu \triangleright \lambda$ và không có gì ở giữa chúng. Các cặp $(4, 1, 1)$, $(3, 3)$ và $(3, 1^3)$, $(2^3)$ nằm trên dưới nhau, vì chúng không so sánh được. Phép liên hợp lật hình từ trái sang phải.
:::

Thứ tự từ điển mở rộng thứ tự trội. Thật vậy, cho $\mu \triangleright \lambda$, và cho $i$ là chỉ số đầu tiên với $\mu_i \ne \lambda_i$. Các tổng riêng trùng nhau trước $i$, và $\mu_1 + \dots + \mu_i \ge \lambda_1 + \dots + \lambda_i$, nên $\mu_i > \lambda_i$. Tính đối xứng của @fig:symr-dominance là kết quả tiếp theo.

::: proposition prop:symr-dominance-transpose (Thứ tự trội và phép liên hợp) {lean="none: phát biểu là một sự kiện tổ hợp về các phân hoạch và các cách điền số, chứng minh của nó dài và được để lại cho một lượt sau"}
Cho $\lambda$ và $\mu$ là các phân hoạch của $n$. Khi đó $\mu \trianglerighteq \lambda$ đúng khi $\lambda' \trianglerighteq \mu'$.
:::

::: proof
Đếm các ô của biểu đồ của $\lambda$ nằm trong $j$ cột đầu tiên theo từng hàng. Ta được $\lambda'_1 + \dots + \lambda'_j = \sum_i \min(\lambda_i, j)$. Vì $\min(a, j) = a - \max(a - j, 0)$ và tổng các $\lambda_i$ bằng $n$,
$$ \lambda'_1 + \dots + \lambda'_j = n - \sum_i \max(\lambda_i - j, 0) . $$
Các số $\lambda_i - j$ giảm theo $i$, nên tổng các phần dương của chúng là tổng riêng lớn nhất trong các tổng riêng $\sum_{i \le r}(\lambda_i - j)$ với $r \ge 0$. Viết $\Lambda_r$ và $M_r$ cho tổng của $r$ phần đầu tiên của $\lambda$ và của $\mu$. Khi đó
$$ \sum_i \max(\lambda_i - j, 0) = \max_{r \ge 0}(\Lambda_r - rj) , $$
và điều tương tự đúng với $\mu$. Nếu $\mu \trianglerighteq \lambda$, thì $\Lambda_r \le M_r$ với mọi $r$, nên giá trị lớn nhất cho $\lambda$ không vượt quá giá trị lớn nhất cho $\mu$. Do đó $\lambda'_1 + \dots + \lambda'_j \ge \mu'_1 + \dots + \mu'_j$ với mọi $j$, tức là $\lambda' \trianglerighteq \mu'$. Với chiều ngược lại, áp dụng điều này cho $\lambda'$ và $\mu'$, và dùng $\lambda'' = \lambda$ và $\mu'' = \mu$.
:::

Bổ đề dẫn dắt cả chương so sánh hai cách điền. @fig:symr-row-column vẽ trường hợp mà nó áp dụng được.

::: lemma lem:symr-row-column (Hàng đối với cột) {lean="none: phát biểu là một sự kiện tổ hợp về các phân hoạch và các cách điền số, chứng minh của nó dài và được để lại cho một lượt sau"}
Cho $t$ là một cách điền của $\lambda$ và $s$ là một cách điền của $\mu$, cả hai bằng các số $1, \dots, n$. Giả sử rằng hai số cùng một hàng của $t$ không bao giờ nằm cùng một cột của $s$.

1. Khi đó $\mu \trianglerighteq \lambda$.
2. Nếu $\mu = \lambda$, thì với mỗi $i$, các số trong hàng $i$ của $t$ nằm đúng trong các cột $1, \dots, \lambda_i$ của $s$, mỗi cột một số.
:::

::: figure fig:symr-row-column {fig=a8-symr-row-column width=0.95}
Một cách điền $t$ của $(3, 2, 1)$ ở bên trái và một cách điền $s$ của $(3, 2, 1)$ ở bên phải, với các hàng của $t$ có ba màu. Mỗi cột của $s$ chứa nhiều nhất một số của mỗi màu. Đúng như phần 2 của bổ đề nói, các số của hàng $i$ của $t$ nằm trong $\lambda_i$ cột đầu tiên của $s$, mỗi cột một số.
:::

::: proof
Cố định $i$. Khi đó $i$ hàng đầu tiên của $t$ chứa $\lambda_1 + \dots + \lambda_i$ số. Cột $c$ của $s$ chứa nhiều nhất một số từ mỗi hàng của $t$, nên nhiều nhất $i$ số trong các số này. Nó cũng chứa tổng cộng nhiều nhất $\mu'_c$ số. Đếm các ô trong $i$ hàng đầu tiên của $\mu$ theo từng cột cho $\sum_c \min(\mu'_c, i) = \mu_1 + \dots + \mu_i$. Vậy
$$ \lambda_1 + \dots + \lambda_i \le \sum_c \min(\mu'_c, i) = \mu_1 + \dots + \mu_i . $$ {#eq:symr-row-column}
Điều này chứng minh phần 1. Bây giờ cho $\mu = \lambda$. Khi đó hai đầu của @eq:symr-row-column bằng nhau với mỗi $i$. Vậy với mỗi $i$, cột $c$ của $s$ chứa đúng $\min(\lambda'_c, i)$ số từ $i$ hàng đầu tiên của $t$. Trừ đi trường hợp $i - 1$: cột $c$ chứa một số từ hàng $i$ của $t$ đúng khi $\min(\lambda'_c, i) - \min(\lambda'_c, i - 1) = 1$, tức là khi $i \le \lambda'_c$. Điều này đúng khi và chỉ khi $c \le \lambda_i$.
:::

::: check chk:symr-dominance
1. Có $(3, 3) \trianglerighteq (4, 1, 1)'$ không? Hãy tính $(4, 1, 1)'$ trước.
2. Tìm một cách điền $s$ của $(2, 2)$ và một cách điền $t$ của $(3, 1)$ sao cho không có hai số nào của một hàng của $t$ nằm trong một cột của $s$, hoặc chứng tỏ rằng không có cách điền như vậy.
3. Chứng tỏ rằng $(n - 1, 1)$ trội hơn mọi phân hoạch của $n$ khác $(n)$.
:::
