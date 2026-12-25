---
title: Biến ngẫu nhiên rời rạc
source: content/P1-probability/03-random-variables/04-rv-discrete.md
source_hash: "9b140dca"
translator: agent
reviewed_by: ""
---

Số lần ra mặt ngửa trong ba lần tung nhận bốn giá trị, và bốn số mô tả phân phối của nó. Thứ tự $T$ của lần tung ra mặt ngửa đầu tiên nhận vô hạn giá trị $1, 2, 3, \ldots$, nhưng các giá trị đó liệt kê được, và danh sách các xác suất $(1 - p)^{n-1} p$ mô tả phân phối của $T$. Trong cả hai trường hợp, mỗi xác suất $\mathbb{P}(X \in B)$ là một tổng trên các giá trị thuộc $B$. Mục này làm cho ý tưởng đó chính xác.

## Hàm khối xác suất

::: definition def:rv-discrete (Biến ngẫu nhiên rời rạc)
Một biến ngẫu nhiên $X$ là một **biến ngẫu nhiên rời rạc** nếu có một tập đếm được $S \subseteq \mathbb{R}$ với $\mathbb{P}(X \in S) = 1$.
:::

::: lean def:rv-discrete
:::

Tập $S$ có thể hữu hạn hoặc vô hạn đếm được. Một tập đếm được là một tập Borel, vì nó là hợp đếm được của các điểm, và mỗi điểm $\{x\} = [x, x]$ là một khoảng đóng. Vậy $\mathbb{P}(X \in S)$ có nghĩa.

::: definition def:pmf (Hàm khối xác suất)
**Hàm khối xác suất** (pmf) của một biến ngẫu nhiên $X$ là hàm $p_X : \mathbb{R} \to [0, 1]$ cho bởi $p_X(x) = \mathbb{P}(X = x)$.
:::

::: lean def:pmf
:::

Theo phần 4 của @thm:cdf-properties, $p_X(x)$ là bước nhảy của $F_X$ tại $x$. Kết quả sau nói rằng với một biến ngẫu nhiên rời rạc, hàm khối xác suất xác định mọi xác suất.

::: proposition prop:pmf-sums-to-one (Tổng của hàm khối xác suất bằng 1)
Cho $X$ là một biến ngẫu nhiên rời rạc với $\mathbb{P}(X \in S) = 1$, trong đó $S$ là một tập đếm được. Khi đó $p_X(x) = 0$ với $x \notin S$,
$$ \sum_{x \in S} p_X(x) = 1, \qquad \text{và} \qquad \mathbb{P}(X \in B) = \sum_{x \in B \cap S} p_X(x) \quad \text{với mọi tập Borel } B . $$
Ngược lại, cho $S$ là một tập đếm được và $p : S \to [0, 1]$ là một hàm với $\sum_{x \in S} p(x) = 1$. Khi đó có một biến ngẫu nhiên rời rạc $X$ với $p_X(x) = p(x)$ với mọi $x \in S$.
:::

::: proof
Với $x \notin S$, biến cố $\{X = x\}$ nằm trong $\{X \notin S\}$, một biến cố có xác suất 0. Vậy $p_X(x) = 0$.

Cho $B$ là một tập Borel. Tập $B \cap S$ đếm được, và biến cố $\{X \in B \cap S\}$ là hợp rời nhau của các biến cố $\{X = x\}$ với $x \in B \cap S$. Tính cộng tính đếm được cho $\mathbb{P}(X \in B \cap S) = \sum_{x \in B \cap S} p_X(x)$. Các số hạng không âm, nên tổng không phụ thuộc vào thứ tự các số hạng (N1, Chương 4). Ngoài ra $\mathbb{P}(X \in B \setminus S) \le \mathbb{P}(X \notin S) = 0$, nên $\mathbb{P}(X \in B) = \mathbb{P}(X \in B \cap S)$. Với $B = \mathbb{R}$, ta được $\sum_{x \in S} p_X(x) = \mathbb{P}(X \in S) = 1$.

Với chiều ngược lại, @def:discrete-probability-space của Chương 1 cho một không gian xác suất $(S, \mathcal{P}(S), \mathbb{P})$ với $\mathbb{P}(\{x\}) = p(x)$. Trên không gian đó, đặt $X(\omega) = \omega$. Trên một không gian đếm được mà mọi tập con đều là biến cố, mọi hàm đều là biến ngẫu nhiên, $\mathbb{P}(X \in S) = 1$, và $\mathbb{P}(X = x) = \mathbb{P}(\{x\}) = p(x)$.
:::

::: lean prop:pmf-sums-to-one
:::

Hàm phân phối của một biến ngẫu nhiên rời rạc là một tổng các bước nhảy:
$$ F_X(x) = \sum_{s \in S, \, s \le x} p_X(s) . $$
Khi các giá trị có thể liệt kê theo thứ tự tăng dần, như với xúc xắc, $F_X$ là một bậc thang, như ở @fig:rv-cdf-discrete.

## Các ví dụ

Phần lớn các phân phối rời rạc của giáo trình này đến từ đồng xu và xúc xắc. Chương 5 nghiên cứu chúng chi tiết. Dưới đây là bốn phân phối, ta đặt tên cho chúng ngay bây giờ và sẽ thường xuyên gặp lại chúng.

::: example ex:rv-pmf-examples (Bốn phân phối rời rạc)
1. Một lần tung với xác suất ra mặt ngửa $p$, với $X = 1$ khi ra mặt ngửa và $X = 0$ khi ra mặt sấp: $p_X(1) = p$ và $p_X(0) = 1 - p$. Đây là phân phối Bernoulli với tham số $p$.
2. Số lần ra mặt ngửa $X$ trong $n$ lần tung độc lập, mỗi lần có xác suất ra mặt ngửa $p$. Mỗi dãy có $k$ mặt ngửa có xác suất $p^k (1 - p)^{n-k}$, và có $\binom{n}{k}$ dãy như vậy, nên
$$ p_X(k) = \binom{n}{k} p^k (1 - p)^{n-k}, \qquad k = 0, 1, \ldots, n . $$
Định lý nhị thức cho $\sum_k p_X(k) = (p + (1 - p))^n = 1$. Đây là phân phối nhị thức. @fig:rv-pmf-bars (a) vẽ nó với $n = 4$ và $p = \frac12$.
3. Thứ tự $T$ của lần tung ra mặt ngửa đầu tiên, với $p_T(n) = (1 - p)^{n-1} p$ khi $n \ge 1$. Chuỗi hình học cho $\sum_{n \ge 1} (1 - p)^{n-1} p = \frac{p}{1 - (1 - p)} = 1$. Đây là phân phối hình học. @fig:rv-pmf-bars (b) vẽ nó với $p = \frac12$.
4. Với $\lambda > 0$, hàm $p(k) = e^{-\lambda} \frac{\lambda^k}{k!}$ trên $\{0, 1, 2, \ldots\}$ là một hàm khối xác suất, vì $\sum_k \frac{\lambda^k}{k!} = e^{\lambda}$. Đây là phân phối Poisson. Nó đếm các biến cố hiếm, chẳng hạn các lỗi đánh máy trên một trang sách, và Chương 5 giải thích vì sao.
:::

::: figure fig:rv-pmf-bars {fig=p1-pmf-bars width=1.0}
Hai hàm khối xác suất dưới dạng các cột. (a) Số lần ra mặt ngửa trong bốn lần tung một đồng xu cân đối, với $p(k) = \binom{4}{k} / 16$. (b) Lần tung ra mặt ngửa đầu tiên với một đồng xu cân đối, với $p(n) = 2^{-n}$: vô hạn cột, mỗi cột cao bằng một nửa cột trước, với tổng chiều cao bằng 1.
:::

Một biến ngẫu nhiên rời rạc có thể có tập giá trị trù mật. Liệt kê các số hữu tỉ của $[0, 1]$ thành $q_1, q_2, q_3, \ldots$ và cho $X$ nhận giá trị $q_n$ với xác suất $2^{-n}$. Khi đó $X$ rời rạc, và hàm phân phối của nó nhảy tại mọi số hữu tỉ của $[0, 1]$. Vậy $F_X$ không là hằng trên bất kỳ khoảng con nào của $[0, 1]$, dù ngắn đến đâu. Vậy “rời rạc” nghĩa là tập giá trị đếm được, chứ không phải các giá trị nằm cách xa nhau.

Điểm đều trên $[0, 1]$ không rời rạc. Mỗi giá trị có xác suất 0, nên với mọi tập đếm được $S$, tính cộng tính đếm được cho $\mathbb{P}(X \in S) = \sum_{x \in S} 0 = 0$, chứ không phải 1. Thời gian chờ $W$ ở đèn giao thông của @sec:rv-distribution-functions cũng không rời rạc: nó nhận giá trị 0 với xác suất $\frac13$, và phần xác suất còn lại trải trên $(0, 2]$ mà không có thêm bước nhảy nào.

::: example ex:rv-two-dice-pmf (Ví dụ mẫu: các hàm của hai con xúc xắc)
Gieo hai con xúc xắc. Tìm hàm khối xác suất của hiệu $D = \lvert X_1 - X_2 \rvert$, và xác suất để $D$ ít nhất bằng 3.

Giá trị $D = 0$ đến từ sáu cặp $(k, k)$. Với $d = 1, \ldots, 5$, các cặp có $X_1 - X_2 = d$ là $(d + 1, 1), \ldots, (6, 6 - d)$, tức là $6 - d$ cặp, và các cặp có $X_2 - X_1 = d$ cho thêm $6 - d$ cặp nữa. Vậy
$$ p_D(0) = \frac{6}{36}, \qquad p_D(d) = \frac{2(6 - d)}{36} \quad (d = 1, \ldots, 5) . $$
Tổng bằng $\frac{6 + 10 + 8 + 6 + 4 + 2}{36} = 1$. Theo @prop:pmf-sums-to-one, $\mathbb{P}(D \ge 3) = p_D(3) + p_D(4) + p_D(5) = \frac{6 + 4 + 2}{36} = \frac13$.
:::

::: pitfall pit:rv-pmf-cdf (Hàm khối xác suất không phải là hàm phân phối)
Hàm khối xác suất $p_X(x) = \mathbb{P}(X = x)$ và hàm phân phối $F_X(x) = \mathbb{P}(X \le x)$ là hai hàm khác nhau. Hàm khối xác suất của một con xúc xắc bằng $\frac16$ tại mỗi số từ 1 đến 6, còn $F_X(3) = \frac12$, không phải $\frac16$. Ngoài ra, một hàm khối xác suất bằng 0 tại mọi điểm trừ một tập đếm được các điểm. Với một biến ngẫu nhiên không rời rạc, chẳng hạn điểm đều, hàm khối xác suất bằng 0 ở mọi nơi và không cho bạn biết điều gì.
:::

::: check chk:rv-discrete
1. Tìm hằng số $c$ để $p(k) = c \cdot 3^{-k}$, $k = 0, 1, 2, \ldots$, là một hàm khối xác suất, và tìm $\mathbb{P}(X \ge 2)$ với một biến ngẫu nhiên có hàm khối xác suất đó.
2. Với số lần ra mặt ngửa $X$ trong bốn lần tung một đồng xu cân đối, tìm $\mathbb{P}(X \text{ là số chẵn})$.
3. Biến ngẫu nhiên $\max(X, \frac12)$ có rời rạc không khi $X$ đều trên $[0, 1]$? Còn $\lfloor 10 X \rfloor$ thì sao?
:::
