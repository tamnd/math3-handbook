---
title: Nguyên lý mômen bậc nhất
source: content/D4-probabilistic-method/01-first-moment/02-fmm-principle.md
source_hash: "abee6462"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:fmm-erdos-tournament có một khuôn mẫu mà cuốn sách này dùng đi dùng lại. Ta chọn một đối tượng ngẫu nhiên, đếm các đặc điểm xấu của nó, và chứng minh rằng số đếm trung bình nhỏ hơn 1.

## Số đếm và trung bình của chúng

Cho $A_1, \dots, A_m$ là các biến cố trong một không gian xác suất, và cho $X = \mathbf{1}_{A_1} + \dots + \mathbf{1}_{A_m}$ là số biến cố xảy ra trong chúng. Mỗi [[indicator-variable|biến chỉ thị]] có trung bình $\mathbb{E}\,\mathbf{1}_{A_i} = \mathbb{P}(A_i)$. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation, và @thm:linearity-expectation-finite trên một không gian hữu hạn),
$$
\mathbb{E} X = \mathbb{P}(A_1) + \dots + \mathbb{P}(A_m).
$$ {#eq:fmm-mean-count}
Đẳng thức này đúng với mọi biến cố, độc lập hay không, và ta không bao giờ cần đến phân phối của $X$.

Một biến ngẫu nhiên trên một không gian hữu hạn nhận một giá trị ít nhất bằng trung bình của nó và một giá trị nhiều nhất bằng trung bình của nó (@prop:dp-first-moment). Điều này cũng đúng trên mọi không gian xác suất mà ở đó $\mathbb{E} X$ tồn tại. Với một số đếm, ta có một dạng mạnh hơn. Một số đếm nhận giá trị trong $\{0, 1, 2, \dots\}$, nên $X > 0$ nghĩa là $X \ge 1$, và bất đẳng thức Markov (@thm:markov-inequality) cho
$$
\mathbb{P}(X > 0) = \mathbb{P}(X \ge 1) \le \mathbb{E} X.
$$ {#eq:fmm-first-moment}
Vậy nếu $\mathbb{E} X < 1$ thì $\mathbb{P}(X = 0) > 0$, và có một kết cục không chứa biến cố $A_i$ nào. Cận hợp (@thm:union-bound) chính là @eq:fmm-first-moment cho số đếm các biến cố xảy ra.

::: remark rem:fmm-method
**Phương pháp mômen bậc nhất** chứng minh sự tồn tại của một đối tượng có một tính chất qua bốn bước. Thứ nhất, chọn một không gian xác suất gồm các đối tượng. Thứ hai, viết số đặc điểm xấu của một đối tượng ngẫu nhiên thành một tổng các biến chỉ thị $X$. Thứ ba, tính $\mathbb{E} X$ bằng @eq:fmm-mean-count. Thứ tư, từ $\mathbb{E} X < 1$ suy ra có một đối tượng không có đặc điểm xấu nào, hoặc từ $\mathbb{E} X \ge t$ suy ra có một đối tượng có ít nhất $t$ đặc điểm tốt. Chữ “bậc nhất” chỉ mômen bậc nhất $\mathbb{E} X$; Chương 3 dùng mômen bậc hai $\mathbb{E} X^2$.
:::

Lát cắt lớn của D1 dùng dạng thứ hai: một tập đỉnh ngẫu nhiên cắt mỗi cạnh với xác suất $1/2$, nên có một tập cắt ít nhất một nửa số cạnh (@prop:large-cut).

## Clique đơn sắc

Tô mỗi cạnh của đồ thị đầy đủ $K_n$ màu đỏ hoặc xanh bằng một đồng xu cân đối. Một tập 4 đỉnh sinh ra một $K_4$ đơn sắc khi 6 cạnh của nó cùng một màu, với xác suất $2 \cdot 2^{-6} = 1/32$. Cho $X$ là số $K_4$ đơn sắc. Theo @eq:fmm-mean-count,
$$
\mathbb{E} X = \binom{n}{4} \frac{1}{32}.
$$
Với $n = 17$, giá trị này là $2380/32 = 74.375$. Vậy có một cách tô màu $K_{17}$ có nhiều nhất 74 $K_4$ đơn sắc, và có một cách tô có ít nhất 75. @fig:fmm-mean so sánh trung bình này với thực tế.

::: figure fig:fmm-mean {fig=d4-fmm-mean width=0.95}
Số $X$ các $K_4$ đơn sắc trong các cách tô màu $K_{17}$. (a) Cách tô Paley, với các đỉnh $0, \dots, 16$: cạnh $\{i, j\}$ màu đỏ khi $i - j$ là một số chính phương khác không modulo 17, và màu xanh trong trường hợp còn lại. Nó không có $K_4$ đơn sắc nào. (b) Phân phối của $X$ trong 2000 cách tô ngẫu nhiên (numpy, hạt giống 2), với trung bình $\mathbb{E} X = 74.375$ vẽ nét đứt. Mẫu này không có cách tô nào với $X = 0$.
:::

Khoảng cách này lớn. Vì $R(4,4) = 18$ nên cách tô Paley tồn tại, nhưng trong mẫu gồm 2000 cách tô (numpy, hạt giống 2), số $K_4$ đơn sắc ít nhất là 31. Để chứng minh $X$ có thể bằng không, ta cần một trung bình dưới 1, mà ở đây trung bình lớn hơn 1 với mọi $n \ge 7$.

## Số Ramsey

[[ramsey-number|Số Ramsey]] $R(k,k)$ là số $n$ nhỏ nhất sao cho mọi cách tô các cạnh của $K_n$ bằng hai màu đỏ và xanh đều có một $K_k$ đơn sắc. Erdős chứng minh $R(k,k) > 2^{k/2}$ với $k \ge 3$ bằng cách đếm các cách tô màu (@thm:erdos-lower-bound), và D1 đã trình bày cùng chứng minh đó với một đồ thị ngẫu nhiên (@prop:dp-random-graph). Đó chính là phương pháp mômen bậc nhất: số trung bình các tập $k$ đỉnh đơn sắc trong một cách tô ngẫu nhiên của $K_n$ là
$$
\mathbb{E} X = \binom{n}{k} 2^{1 - \binom{k}{2}},
$$ {#eq:fmm-ramsey-mean}
và $\mathbb{E} X < 1$ cho một cách tô không có $K_k$ đơn sắc nào, nên $R(k,k) > n$. D1 chặn $\binom{n}{k}$ bởi $n^k/k!$ rồi bỏ đi thừa số $k!$. Một cận tốt hơn cho $k!$ cho kết quả mạnh hơn.

::: proposition prop:fmm-ramsey-sharper (Một cận Ramsey chặt hơn) {lean="none: an asymptotic bound from Stirling-type estimates of `C(n, k)`; the proof is long, and Ramsey numbers are not in Mathlib"}
Cho $k \ge 2$. Khi đó $R(k,k) > n$ với mọi số nguyên $n$ thỏa
$$
n \le 2^{-1/k} \frac{k \, 2^{k/2}}{e \sqrt{2}}.
$$
Do đó $R(k,k) > (1 + o(1)) \, k \, 2^{k/2} / (e \sqrt{2})$ khi $k \to \infty$.
:::

::: proof
Trước hết, $k! > (k/e)^k$ với $k \ge 1$, vì $e^k = \sum_{j \ge 0} k^j/j!$ lớn hơn số hạng $k^k/k!$ của nó.

Nếu $n < k$ thì $K_n$ không chứa $K_k$ và $R(k,k) > n$. Cho $n \ge k$. Trong một cách tô ngẫu nhiên của $K_n$, số trung bình các tập $k$ đỉnh đơn sắc là @eq:fmm-ramsey-mean. Với $\binom{n}{k} \le n^k/k!$ và $k! > (k/e)^k$,
$$
\binom{n}{k} 2^{1 - \binom{k}{2}} < 2 \left(\frac{e n}{k}\right)^k 2^{-k(k-1)/2} = 2 \left(\frac{e n \, 2^{-(k-1)/2}}{k}\right)^k.
$$
Cận của $n$ nói rằng $e n \, 2^{-(k-1)/2}/k \le 2^{-1/k}$, nên vế phải nhiều nhất là $2 \cdot 2^{-1} = 1$. Vậy trung bình nhỏ hơn 1, và theo @eq:fmm-first-moment, có một cách tô $K_n$ không có $K_k$ đơn sắc nào. Do đó $R(k,k) > n$.

Số $n$ lớn nhất như vậy là phần nguyên của $2^{-1/k} k 2^{k/2}/(e\sqrt 2)$, nên nó ít nhất bằng số này trừ 1. Vì $2^{-1/k} \to 1$, ta được $R(k,k) > (1 + o(1)) k 2^{k/2}/(e\sqrt 2)$.
:::

Đường cong $k 2^{k/2}/(e\sqrt 2)$ lớn hơn $2^{k/2}$ một thừa số $k/(e\sqrt 2) \approx 0.26 k$, nên đường cong này nằm trên $2^{k/2}$ với $k \ge 4$, và mệnh đề vượt cận của Erdős từ $k = 5$ trở đi. @fig:fmm-ramsey so sánh các cận. Trung bình chính xác @eq:fmm-ramsey-mean cho kết quả tốt hơn mệnh đề một chút: số $n$ lớn nhất với $\mathbb{E} X < 1$ là $6$, $11$, $17$ và $27$ với $k = 4, 5, 6, 7$, và $5817$ với $k = 20$.

::: figure fig:fmm-ramsey {fig=d4-fmm-ramsey width=0.85}
Các cận của $R(k,k)$ trên thang lôgarit cơ số 2, với $k = 3, \dots, 20$. Các chấm là số $n$ lớn nhất với $\binom{n}{k} 2^{1 - \binom{k}{2}} < 1$. Chúng bám theo đường cong $k 2^{k/2}/(e\sqrt 2)$ của @prop:fmm-ramsey-sharper và nằm trên đường cong nét đứt $2^{k/2}$. Đường cong phía trên là cận $\binom{2k-2}{k-1}$ của @thm:ramsey-upper-bound. Các chấm rỗng là $R(k,k) - 1$ với $k = 3, 4$, và khoảng giá trị đã biết với $k = 5$.
:::

Các giá trị đã biết là $R(3,3) = 6$ và $R(4,4) = 18$, và $43 \le R(5,5) \le 46$. Chương 2 thu thêm một thừa số $\sqrt 2$ bằng cách xóa các clique xấu, và Chương 5 thu thêm một thừa số 2 nhờ bổ đề địa phương [@spencer1977].

::: check chk:fmm-principle
1. Cho $X$ đếm số điểm bất động của một hoán vị ngẫu nhiên của $\{1, \dots, n\}$. $\mathbb{E} X$ bằng bao nhiêu?
2. Một số đếm $X$ có $\mathbb{E} X = 0.3$. @eq:fmm-first-moment nói gì về $\mathbb{P}(X = 0)$?
3. Số trung bình các tam giác đơn sắc trong một cách tô ngẫu nhiên của $K_5$ là bao nhiêu? Nó có chứng minh được $R(3,3) > 5$ không?
:::
