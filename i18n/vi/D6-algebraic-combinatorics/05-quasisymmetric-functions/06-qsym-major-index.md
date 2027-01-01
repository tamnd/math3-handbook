---
title: "Chỉ số chính của bảng Young chuẩn"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/06-qsym-major-index.md
source_hash: "f14ee3f1"
translator: agent
reviewed_by: ""
---

Phần mở đầu đếm các cách điền theo tổng các số trong ô, với một biến $q$. Trong mục này, ta đặt $x_i = q^{i-1}$ trong một hàm tựa đối xứng. Khi đó mỗi hàm $F_{n, D}$ trở thành một lũy thừa của $q$ chia cho một mẫu số cố định. Áp dụng cho các hàm Schur, điều này biến công thức móc của @cor:schf-stable-hook thành một khẳng định về các điểm giảm của bảng Young chuẩn.

## Phép đặc biệt hóa chính

Ta dùng ký hiệu $q$-Pochhammer $(q)_n = (q; q)_n = (1 - q)(1 - q^2) \cdots (1 - q^n)$ của @eq:ptid-q-pochhammer. Với $f \in \operatorname{QSym}$, ta viết $f(1, q, q^2, \dots)$ cho chuỗi lũy thừa nhận được từ $x_i = q^{i-1}$. Mỗi lũy thừa của $q$ đến từ hữu hạn đơn thức, vì $x_i$ với $i > m + 1$ chỉ cho các lũy thừa lớn hơn $q^m$. Ánh xạ $f \mapsto f(1, q, q^2, \dots)$ là một đồng cấu vành, vì nó thay các biến bằng các giá trị, như trong @def:symf-principal cho $\Lambda$.

::: proposition prop:qsym-principal (Phép đặc biệt hóa chính của F) {lean="none: Mathlib không có hàm tựa đối xứng"}
Cho $n \ge 0$ và $D \subseteq \{1, \dots, n - 1\}$. Trong $\mathbb{Z}[\![q]\!]$,

$$ F_{n, D}(1, q, q^2, \dots) = \frac{q^{\sum_{j \in D} (n - j)}}{(q)_n} . $$ {#eq:qsym-principal}
:::

::: proof
Một dãy $i_1 \le \dots \le i_n$ trong @eq:qsym-fundamental cho $q^{\sum_m (i_m - 1)}$. Đặt $g_0 = i_1 - 1$ và $g_j = i_{j+1} - i_j$ với $1 \le j \le n - 1$. Mọi $g_j$ đều $\ge 0$, và $g_j \ge 1$ với $j \in D$. Ngược lại, các số $g_0, \dots, g_{n-1}$ như vậy cho lại dãy theo công thức $i_m = 1 + g_0 + \dots + g_{m-1}$. Mỗi $g_j$ xuất hiện trong các số hạng $i_m - 1$ với $m > j$, tức là trong $n - j$ số hạng. Vậy

$$ \sum_{m=1}^{n} (i_m - 1) = \sum_{j=0}^{n-1} (n - j) \, g_j . $$

Các số $g_j$ được chọn độc lập, nên tổng theo các dãy là một tích các chuỗi hình học. Thừa số ứng với $j$ là $1/(1 - q^{n-j})$ nếu $j \notin D$, và là $q^{n-j}/(1 - q^{n-j})$ nếu $j \in D$. Các mẫu số gộp lại cho $(q)_n$, vì $n - j$ chạy qua $1, \dots, n$.
:::

Với một từ $w$ có độ dài $n$, ta đặt $\operatorname{comaj}(w) = \sum_{j \in \operatorname{Des}(w)} (n - j)$. Cùng với @eq:qsym-from-zero và @thm:qsym-fundamental-lemma, mệnh đề đếm các P-phân hoạch với các giá trị từ $0$:

$$ \sum_{\sigma \colon P \to \{0, 1, \dots\}} q^{\sum_t \sigma(t)} = \frac{1}{(q)_n} \sum_{w \in \mathcal{L}(P, \theta)} q^{\operatorname{comaj}(w)} . $$ {#eq:qsym-p-partition-q}

Với tập sắp thứ tự $V$ và cách gán nhãn tự nhiên, các từ là $123$ và $132$, với $\operatorname{comaj} = 0$ và $1$. Vậy tổng là $(1 + q)/(q)_3$, tức là @eq:qsym-opening-second. Bước ngặt duy nhất của từ $132$ nằm tại chỗ $2$, và nó cho thừa số $q^{3 - 2}$.

## Chỉ số chính của một bảng Young

Với $T \in \operatorname{SYT}(\lambda/\mu)$ có $n$ ô, chỉ số chính là $\operatorname{maj}(T) = \sum_{j \in \operatorname{Des}(T)} j$, như với các hoán vị trong @def:pst-major-index. Ta cũng đặt $\operatorname{comaj}(T) = \sum_{j \in \operatorname{Des}(T)} (n - j)$. Hai thống kê này khác nhau trên từng bảng Young riêng lẻ. Bảng Young với các hàng $1\,2 \mid 3$ có tập điểm giảm $\{2\}$, nên $\operatorname{maj} = 2$ và $\operatorname{comaj} = 1$. Bảng Young với các hàng $1\,3 \mid 2$ có $\operatorname{maj} = 1$ và $\operatorname{comaj} = 2$. Hai tổng theo hình dạng $(2, 1)$ bằng nhau, và cả hai đều là $q + q^2$. Định lý tiếp theo chỉ ra rằng điều này đúng với mọi hình dạng.

Ta viết $[m] = [m]_q$ cho $q$-số nguyên của @def:qan-q-integer và $[n]!$ cho $q$-giai thừa của @def:qan-q-factorial. Như trong @cor:schf-stable-hook, $h(c)$ là độ dài móc của ô $c$, và $n(\lambda) = \sum_i (i - 1) \lambda_i$.

::: theorem thm:qsym-major-hook (Chỉ số chính và các móc) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $\lambda$ là một phân hoạch của $n$. Khi đó

$$ \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{maj}(T)} = \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{comaj}(T)} = \frac{q^{n(\lambda)} \, [n]!}{\prod_{c \in \lambda} [h(c)]} . $$ {#eq:qsym-major-hook}
:::

::: proof
Chứng minh có bốn bước:

1. đặc biệt hóa @thm:qsym-schur bằng @prop:qsym-principal;
2. so sánh với @eq:schf-stable-hook, và điều này cho tổng các $q^{\operatorname{comaj}(T)}$;
3. đảo ngược thứ tự của các biến, và điều này biến mỗi điểm giảm $j$ thành $n - j$;
4. kết luận rằng tổng các $q^{\operatorname{maj}(T)}$ cũng như vậy.

Với $n = 0$, cả hai vế đều bằng $1$, nên giả sử $n \ge 1$.

Bước 1. Theo @eq:qsym-schur và @eq:qsym-principal,

$$ s_\lambda(1, q, q^2, \dots) = \frac{1}{(q)_n} \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{comaj}(T)} . $$

Bước 2. Theo @eq:schf-stable-hook, vế trái là $q^{n(\lambda)} / \prod_{c} (1 - q^{h(c)})$. Nhân với $(q)_n$. Ta có $1 - q^m = (1 - q)[m]$, nên $(q)_n = (1 - q)^n [n]!$. Hình dạng có $n$ ô, nên $\prod_c (1 - q^{h(c)}) = (1 - q)^n \prod_c [h(c)]$. Các thừa số $(1 - q)^n$ triệt tiêu, và tổng các $q^{\operatorname{comaj}(T)}$ là vế phải của @eq:qsym-major-hook.

Bước 3. Cố định $N \ge n$ và làm việc với các biến $x_1, \dots, x_N$. Với $D \subseteq \{1, \dots, n - 1\}$, đặt $n - D = \{n - j : j \in D\}$. Ánh xạ $x_i \mapsto x_{N+1-i}$ biến $F_{n, D}(x_1, \dots, x_N)$ thành $F_{n, n - D}(x_1, \dots, x_N)$. Thật vậy, một dãy $i_1 \le \dots \le i_n$ với các bước ngặt tại $D$ đi đến dãy $N + 1 - i_n \le \dots \le N + 1 - i_1$. Bước của dãy mới từ chỗ $n - j$ đến chỗ $n - j + 1$ là bước cũ từ $j$ đến $j + 1$, đọc theo chiều ngược. Vậy dãy mới có các bước ngặt tại $n - D$. Hàm $s_\lambda(x_1, \dots, x_N)$ là đối xứng, nên ánh xạ không thay đổi nó. Theo @eq:qsym-schur,

$$ \sum_{T} F_{n, \operatorname{Des}(T)}(x_1, \dots, x_N) = \sum_{T} F_{n, n - \operatorname{Des}(T)}(x_1, \dots, x_N) . $$

Các $F_{n, D}(x_1, \dots, x_N)$ độc lập tuyến tính. Thật vậy, với $\alpha \vDash n$ ta có $\ell(\alpha) \le n \le N$, nên $M_\alpha(x_1, \dots, x_N)$ chứa đơn thức $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$. Vậy các $M_\alpha$ này đều khác 0, và chúng độc lập, vì không có đơn thức nào nằm trong hai hàm trong số chúng. Phần 2 của @prop:qsym-bases cũng đúng với $N$ biến, và ma trận tam giác của nó khả nghịch. Do đó mỗi tập $D$ xuất hiện trong các tập $\operatorname{Des}(T)$ với số lần bằng số lần nó xuất hiện trong các tập $n - \operatorname{Des}(T)$.

Bước 4. Với mỗi $T$, $\operatorname{comaj}(T)$ là tổng các phần tử của $n - \operatorname{Des}(T)$. Theo bước 3, đa tập các tập này chính là đa tập các tập $\operatorname{Des}(T)$. Vậy tổng các $q^{\operatorname{comaj}(T)}$ bằng tổng các $q^{\operatorname{maj}(T)}$, và bước 2 kết thúc chứng minh.
:::

Hình dạng $(3, 2)$ có năm bảng Young chuẩn:

| $T$ | $\operatorname{Des}(T)$ | $\operatorname{maj}(T)$ |
| --- | --- | --- |
| $1\,2\,3 \mid 4\,5$ | $\{3\}$ | $3$ |
| $1\,2\,5 \mid 3\,4$ | $\{2\}$ | $2$ |
| $1\,2\,4 \mid 3\,5$ | $\{2, 4\}$ | $6$ |
| $1\,3\,5 \mid 2\,4$ | $\{1, 3\}$ | $4$ |
| $1\,3\,4 \mid 2\,5$ | $\{1, 4\}$ | $5$ |

Tổng là $q^2 + q^3 + q^4 + q^5 + q^6 = q^2 [5]$. Ở vế kia, $n(\lambda) = 2$ và các độ dài móc là $4, 3, 1$ trong hàng thứ nhất và $2, 1$ trong hàng thứ hai. Vậy vế phải của @eq:qsym-major-hook là $q^2 [5]! / ([4][3][2]) = q^2 [5]$. Tại $q = 1$, định lý là công thức độ dài móc $f^\lambda = n! / \prod_c h(c)$. Gói tính cả hai vế của @eq:qsym-major-hook dưới dạng đa thức cho mọi phân hoạch với $\lvert \lambda \rvert \le 9$, và hai vế bằng nhau.

::: check chk:qsym-major-index
1. Dùng @eq:qsym-principal để tìm $e_n(1, q, q^2, \dots)$ và $h_n(1, q, q^2, \dots)$.
2. Tìm tổng các $q^{\operatorname{maj}(T)}$ theo hai bảng Young chuẩn có hình dạng $(2, 2)$, và so sánh với @eq:qsym-major-hook.
3. Với tập sắp thứ tự $V$ và cách gán nhãn ngặt, dùng @eq:qsym-p-partition-q để đếm các ánh xạ $\sigma \colon V \to \{0, 1, \dots\}$ với $\sigma(a) < \sigma(b)$ và $\sigma(a) < \sigma(c)$ theo tổng của chúng.
:::
