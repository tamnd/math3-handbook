---
title: "Kiểu, cờ và mật độ"
source: content/D7-extremal-combinatorics/10-flag-algebras/02-flga-flags.md
source_hash: "0572afd4"
translator: agent
reviewed_by: ""
---

## Đồ thị có các đỉnh được đánh dấu

Trong toàn bộ chương này, ta cố định một lớp $\mathcal{G}$ các đồ thị. Lớp đó có thể là lớp mọi đồ thị, hoặc lớp mọi đồ thị không chứa $H$ với một đồ thị $H$ nào đó. Ta cần ba tính chất. Mọi đồ thị đẳng cấu với một thành viên của lớp đều là thành viên. Mọi đồ thị con cảm sinh của một thành viên đều là thành viên. Với mọi $n \ge 0$, có một thành viên có $n$ đỉnh. Với các đồ thị không chứa $H$, cả ba tính chất đều đúng nếu $H$ có ít nhất một cạnh, vì các đồ thị không có cạnh là thành viên. Bây giờ ta đánh dấu $k$ đỉnh và đánh số cho các đỉnh đó.

::: definition def:flga-type (Kiểu)
Một *kiểu* cỡ $k \ge 0$ là một đồ thị $\sigma \in \mathcal{G}$ có tập đỉnh $[k]$. Kiểu duy nhất có cỡ 0 là kiểu rỗng, ký hiệu là $\emptyset$.
:::

Các kiểu đẳng cấu với nhau nhưng được đánh số khác nhau được coi là khác nhau. Kiểu có các đỉnh 1, 2, 3 và cạnh $12$ không phải là kiểu có cạnh $13$. Kiểu duy nhất có cỡ 1 được ký hiệu là $1$.

::: definition def:flga-flag (Cờ)
Cho $\sigma$ là một kiểu cỡ $k$. Một **cờ của một kiểu** $\sigma$, hay *cờ kiểu $\sigma$*, là một cặp $F = (M, \theta)$ gồm một đồ thị $M \in \mathcal{G}$ và một đơn ánh $\theta \colon [k] \to V(M)$. Điều kiện là $i$ và $j$ kề nhau trong $\sigma$ đúng khi $\theta(i)$ và $\theta(j)$ kề nhau trong $M$. Các đỉnh $\theta(1), \dots, \theta(k)$ là các *đỉnh gốc*. *Cỡ* của $F$ là số tất cả các đỉnh của $M$, kể cả các đỉnh gốc.

Một phép đẳng cấu giữa hai cờ kiểu $\sigma$, cờ $(M, \theta)$ và cờ $(M', \theta')$, là một song ánh $\alpha \colon V(M) \to V(M')$ giữ nguyên các cạnh và các cạnh thiếu, đồng thời thỏa mãn $\alpha(\theta(i)) = \theta'(i)$ với mọi $i \in [k]$.
:::

Với mỗi $\ell \ge k$, gọi $\mathcal{F}^\sigma_\ell$ là tập các cờ kiểu $\sigma$ cỡ $\ell$, trong đó các cờ đẳng cấu được tính là một. Với $\sigma = \emptyset$, một cờ là một đồ thị, và $\mathcal{F}^\emptyset_\ell$ là danh sách các đồ thị trong $\mathcal{G}$ trên $\ell$ đỉnh, sai khác đẳng cấu.

Cờ kiểu $\sigma$ nhỏ nhất là chính $\sigma$, với ánh xạ đồng nhất là $\theta$. Đây là cờ duy nhất có cỡ $k$, và ta ký hiệu cờ này là $1_\sigma$. @fig:flga-flags cho thấy các cờ cỡ 3 của một kiểu cỡ 2.

::: figure fig:flga-flags {fig=d7-flga-flags width=1}
Kiểu có hai đỉnh kề nhau, ở bên trái, và bốn cờ cỡ 3 của kiểu đó trong lớp mọi đồ thị. Các đỉnh gốc được vẽ thành hình vuông kèm theo số của chúng, còn đỉnh thứ ba được vẽ thành hình tròn. Hai cờ ở giữa là khác nhau, vì một phép đẳng cấu phải biến đỉnh gốc 1 thành đỉnh gốc 1.
:::

::: example ex:flga-one-root (Các cờ có một đỉnh gốc)
Cho $\mathcal{G}$ là lớp mọi đồ thị, và $\sigma = 1$. Có hai cờ cỡ 2: trong $e$, đỉnh gốc và đỉnh còn lại kề nhau, còn trong $\bar e$ thì không. Có sáu cờ cỡ 3. Gọi $r$ là đỉnh gốc và $x, y$ là các đỉnh còn lại. Ta dùng các tên này trong toàn bộ chương.

| Cờ | $\alpha_0$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ |
|---|---|---|---|---|---|---|
| Cạnh | không có | $rx$ | $xy$ | $rx$, $ry$ | $rx$, $xy$ | $rx$, $ry$, $xy$ |

Trong lớp các đồ thị không chứa tam giác, cờ $\alpha_5$ không có mặt, và còn lại năm cờ.
:::

## Mật độ

::: definition def:flga-density (Mật độ của một cờ)
Cho $\sigma$ là một kiểu cỡ $k$, cho $F$ là một cờ kiểu $\sigma$ cỡ $\ell$, và cho $(G, \theta)$ là một cờ kiểu $\sigma$ cỡ $n \ge \ell$. Chọn một tập $S$ gồm $\ell - k$ đỉnh của $G$ không phải đỉnh gốc, với xác suất như nhau cho mọi tập như vậy. Ta định nghĩa **mật độ cờ** $p(F; (G, \theta))$ là xác suất để $S$ và các đỉnh gốc sinh ra một cờ đẳng cấu với $F$.
:::

Chính xác hơn, cờ đó là $(G[S \cup \theta([k])], \theta)$. Ta viết $p(F; G)$ nếu các đỉnh gốc của $G$ đã rõ. Với $\sigma = \emptyset$, mật độ cờ là xác suất để $\ell$ đỉnh ngẫu nhiên của $G$ sinh ra một bản sao cảm sinh của $F$. Với $\sigma = 1$ và đỉnh gốc $v$, ta có $p(e; (G, v)) = \frac{d(v)}{n-1} = x_v$. Trong mọi trường hợp, ta có $p(1_\sigma; G) = 1$.

Với hai cờ $F_1, F_2$ kiểu $\sigma$ có cỡ $\ell_1, \ell_2$ và với $n \ge \ell_1 + \ell_2 - k$, ta chọn một cặp $(S_1, S_2)$ gồm hai tập *rời nhau* các đỉnh không phải đỉnh gốc, có $\ell_1 - k$ và $\ell_2 - k$ phần tử, với xác suất như nhau cho mọi cặp như vậy. Gọi $p(F_1, F_2; G)$ là xác suất để $S_1$ và các đỉnh gốc sinh ra một bản sao của $F_1$, đồng thời $S_2$ và các đỉnh gốc sinh ra một bản sao của $F_2$. Các cạnh giữa $S_1$ và $S_2$ là tùy ý.

::: lemma lem:flga-chain (Quy tắc dây chuyền)
Cho $\sigma$ là một kiểu cỡ $k$.

1. Cho $F$ là một cờ kiểu $\sigma$ cỡ $\ell$, giả sử $\ell \le m \le n$, và cho $G$ là một cờ kiểu $\sigma$ cỡ $n$. Khi đó
$$ p(F; G) = \sum_{M \in \mathcal{F}^\sigma_m} p(F; M) \, p(M; G) . $$ {#eq:flga-chain}
2. Cho $F_1, F_2$ là các cờ kiểu $\sigma$ có cỡ $\ell_1, \ell_2$, giả sử $\ell_1 + \ell_2 - k \le m \le n$, và cho $G$ là một cờ kiểu $\sigma$ cỡ $n$. Khi đó
$$ p(F_1, F_2; G) = \sum_{M \in \mathcal{F}^\sigma_m} p(F_1, F_2; M) \, p(M; G) . $$ {#eq:flga-chain-pairs}
:::

::: proof
Chọn một tập ngẫu nhiên $T$ gồm $m - k$ đỉnh không phải đỉnh gốc của $G$, rồi chọn một tập ngẫu nhiên $S \subseteq T$ có $\ell - k$ phần tử. Trong cách chọn này, mọi đỉnh không phải đỉnh gốc của $G$ có vai trò như nhau, nên mọi tập $S$ có kích thước này có cùng xác suất. Do đó $p(F; G)$ là xác suất để $S$ và các đỉnh gốc sinh ra $F$. Tập $T$ và các đỉnh gốc sinh ra đúng một cờ $M \in \mathcal{F}^\sigma_m$, sai khác đẳng cấu, và ở bước này ta dùng việc $\mathcal{G}$ chứa các đồ thị con cảm sinh của $G$. Cờ đó là $M$ với xác suất $p(M; G)$. Với điều kiện này, tập $S$ cho $F$ với xác suất $p(F; M)$. Lấy tổng theo $M$, ta được @eq:flga-chain.

Với phần thứ hai, trước hết chọn $T$, rồi chọn một cặp ngẫu nhiên gồm hai tập rời nhau trong $T$. Vì $m - k \ge (\ell_1 - k) + (\ell_2 - k)$, nên có đủ chỗ cho cả hai tập. Một lần nữa, mọi cặp tập rời nhau trong $G$ có cùng xác suất, và tổng tương tự cho ta @eq:flga-chain-pairs.
:::

@fig:flga-chain cho thấy hai bước này. Công thức @eq:flga-edge-density chính là quy tắc dây chuyền cho một cạnh, với $\ell = 2$, $m = 3$ và không có đỉnh gốc.

::: figure fig:flga-chain {fig=d7-flga-chain width=0.8}
Quy tắc dây chuyền với một đỉnh gốc. Đỉnh gốc $r$ là hình vuông. Hình tròn lớn là $G$. Đỉnh gốc và tập ngẫu nhiên $T$ trong hình tròn ở giữa sinh ra một cờ $M$ cỡ 5. Hai đỉnh được tô là tập ngẫu nhiên $S \subseteq T$, và đỉnh gốc cùng với $S$ sinh ra một cờ $F$ cỡ 3.
:::

## Tích của hai mật độ

Trong một đồ thị lớn, hai tập ngẫu nhiên có kích thước cố định là rời nhau, trừ khi xảy ra một biến cố có xác suất cấp $\frac1n$.

::: lemma lem:flga-product (Tích của các mật độ)
Cho $F_1, F_2$ là các cờ kiểu $\sigma$ có cỡ $\ell_1, \ell_2$, trong đó kiểu $\sigma$ có cỡ $k$. Cho $G$ là một cờ kiểu $\sigma$ cỡ $n$ với $n > k$ và $n \ge \ell_1 + \ell_2 - k$. Khi đó
$$ \bigl\lvert p(F_1; G) \, p(F_2; G) - p(F_1, F_2; G) \bigr\rvert \le \frac{(\ell_1 - k)(\ell_2 - k)}{n - k} . $$
:::

::: proof
Chọn $S_1$ và $S_2$ một cách độc lập, mỗi tập như trong @def:flga-density. Gọi $A$ là biến cố tập $S_1$ cho $F_1$ và tập $S_2$ cho $F_2$. Do tính độc lập, ta có $\mathbb{P}(A) = p(F_1; G)\, p(F_2; G)$. Gọi $D$ là biến cố $S_1 \cap S_2 = \emptyset$. Biến cố này có xác suất dương, vì $n \ge \ell_1 + \ell_2 - k$. Với điều kiện $D$, mọi cặp tập rời nhau đều đồng khả năng, nên $\mathbb{P}(A \mid D) = p(F_1, F_2; G)$.

Viết $\mathbb{P}(A) = \mathbb{P}(A \cap D) + \mathbb{P}(A \cap \overline{D})$, trong đó $\overline D$ là biến cố đối. Khi đó
$$ \mathbb{P}(A) - \mathbb{P}(A \mid D) = \mathbb{P}(A \cap \overline{D}) - \mathbb{P}(\overline{D}) \, \mathbb{P}(A \mid D) . $$
Cả hai số ở vế phải đều nằm giữa 0 và $\mathbb{P}(\overline{D})$, nên vế trái có giá trị tuyệt đối không vượt quá $\mathbb{P}(\overline D)$. Mỗi đỉnh trong $n - k$ đỉnh không phải đỉnh gốc thuộc $S_1$ với xác suất $\frac{\ell_1 - k}{n - k}$ và thuộc $S_2$ với xác suất $\frac{\ell_2 - k}{n - k}$, và hai biến cố này độc lập. Do đó giá trị trung bình của số phần tử chung là $(n - k) \cdot \frac{(\ell_1 - k)(\ell_2 - k)}{(n-k)^2}$. Xác suất để có ít nhất một phần tử chung không lớn hơn giá trị trung bình này.
:::

::: example ex:flga-products (Tích của hai cờ nhỏ nhất)
Lấy $\sigma = 1$, $F_1, F_2 \in \{e, \bar e\}$ và $m = 3$ trong lớp mọi đồ thị. Ta tính $p(F_1, F_2; M)$ cho sáu cờ $M$ của @ex:flga-one-root. Hai đỉnh không phải đỉnh gốc của $M$ là $S_1$ và $S_2$, theo một trong hai thứ tự.

| | $\alpha_0$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ |
|---|---|---|---|---|---|---|
| $p(e, e; M)$ | 0 | 0 | 0 | 1 | 0 | 1 |
| $p(e, \bar e; M)$ | 0 | $\frac12$ | 0 | 0 | $\frac12$ | 0 |
| $p(\bar e, \bar e; M)$ | 1 | 0 | 1 | 0 | 0 | 0 |

Chẳng hạn, trong $\alpha_4$, đỉnh gốc kề với $x$ và không kề với $y$. Chỉ có thứ tự $S_1 = \{x\}$, $S_2 = \{y\}$ cho cặp $(e, \bar e)$, và thứ tự này có xác suất $\frac12$. Theo @eq:flga-chain-pairs, mật độ của cặp gồm hai đỉnh kề với đỉnh gốc là $p(\alpha_3; G) + p(\alpha_5; G)$, và sai khác một sai số cấp $\frac1n$, mật độ này bằng $x_v^2$.
:::

::: check chk:flga-flags
1. Trong lớp mọi đồ thị, kiểu có hai đỉnh không kề nhau có bao nhiêu cờ cỡ 3?
2. Quy tắc dây chuyền nói gì khi $\ell = k$, tức là khi $F = 1_\sigma$?
3. Cho $G$ là một cờ kiểu $\sigma$ cỡ $k + 1$, trong đó kiểu $\sigma$ có cỡ $k$, và giả sử $\ell_1 = \ell_2 = k + 1$. Tại sao $p(F_1, F_2; G)$ không được định nghĩa?
:::
