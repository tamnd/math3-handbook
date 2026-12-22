---
title: Số Ramsey và cấp số cộng
source: content/D4-probabilistic-method/05-local-lemma/04-lll-ramsey.md
source_hash: "68c1d802"
translator: agent
reviewed_by: ""
---

Một cách tô ngẫu nhiên các cạnh của $K_n$ cho một biến cố ứng với mỗi tập $k$ đỉnh. Hai biến cố như vậy có chung một cạnh của $K_n$ chỉ khi hai tập $k$ đỉnh có chung hai đỉnh, và điều đó hiếm. J. Spencer dùng nhận xét này năm 1977 để cải thiện các cận dưới cho [[ramsey-number|các số Ramsey]] [@spencer1977].

## Các số Ramsey đường chéo

::: theorem thm:lll-ramsey (Cận của Spencer cho $R(k, k)$) {lean="none: rests on the local lemma, and Ramsey numbers are not in Mathlib"}
Cho $k \ge 3$ và $n \ge k$. Nếu
$$ e \Big( \binom{k}{2} \binom{n}{k - 2} + 1 \Big) 2^{1 - \binom{k}{2}} \le 1 , $$ {#eq:lll-ramsey}
thì $R(k, k) > n$. Do đó $R(k, k) \ge \big( \sqrt{2}/e + o(1) \big) \, k \, 2^{k/2}$ khi $k \to \infty$.
:::

::: proof
Tô mỗi cạnh của $K_n$ màu đỏ hoặc xanh, một cách độc lập và đều. Với một tập $S$ gồm $k$ đỉnh, cho $A_S$ là biến cố $\binom{k}{2}$ cạnh bên trong $S$ có cùng một màu. Khi đó $\mathbb{P}(A_S) = 2^{1 - \binom{k}{2}}$. Biến cố $A_S$ được xác định bởi màu của các cạnh bên trong $S$, và hai tập $S$ và $T$ có chung một cạnh khi và chỉ khi $|S \cap T| \ge 2$. Một tập $T \ne S$ với $|S \cap T| \ge 2$ chứa một cặp đỉnh của $S$ và $k - 2$ đỉnh khác, nên có không quá $\binom{k}{2} \binom{n}{k-2}$ tập như vậy. Theo @lem:lll-variables và @cor:lll-symmetric, @eq:lll-ramsey cho một cách tô $K_n$ không có $K_k$ đơn sắc, nên $R(k, k) > n$ theo @def:ramsey-number.

Với cận tiệm cận, cố định $c < \sqrt{2}/e$ và cho $n = \lfloor c \, k \, 2^{k/2} \rfloor$. Ta dùng $\binom{k}{2} \le k^2/2$, $\binom{n}{k-2} \le n^{k-2}/(k-2)!$ và $m! \ge (m/e)^m$. Khi đó $n^{k-2} \le c^{k-2} k^{k-2} 2^{k(k-2)/2}$, và tổng các số mũ của 2 là $k(k-2)/2 + 1 - k(k-1)/2 = 1 - k/2$. Vậy
$$ e \binom{k}{2} \binom{n}{k-2} 2^{1 - \binom{k}{2}} \le e \, k^2 \, (ce)^{k-2} \Big( \frac{k}{k-2} \Big)^{k-2} 2^{-k/2} \le \frac{e^3}{2} \, k^2 \Big( \frac{ce}{\sqrt{2}} \Big)^{k-2} , $$
vì $(1 + 2/(k-2))^{k-2} \le e^2$. Vì $ce/\sqrt{2} < 1$, vế phải dần tới 0. Số hạng $e \, 2^{1 - \binom{k}{2}}$ cũng dần tới 0. Vậy @eq:lll-ramsey đúng với mọi $k$ đủ lớn, và $R(k, k) > n \ge c \, k \, 2^{k/2} - 1$.
:::

Mômen bậc nhất cho $R(k, k) > (1 + o(1)) \, k \, 2^{k/2}/(e \sqrt{2})$ (@prop:fmm-ramsey-sharper), còn phép xóa cho $(1 + o(1)) \, k \, 2^{k/2}/e$ (@cor:altr-ramsey-asymptotic). Bổ đề địa phương được lợi một thừa số 2 so với cận thứ nhất và $\sqrt{2}$ so với cận thứ hai. Cận trên $\binom{2k-2}{k-1}$ của @thm:ramsey-upper-bound lớn hơn theo hàm mũ, nên thừa số này nhỏ so với khoảng cách giữa hai cận.

::: example ex:lll-ramsey-twenty (Các cận với $k = 20$)
Với $k = 20$, số chính xác các tập 20 đỉnh khác có chung ít nhất hai đỉnh với một tập cho trước là
$$ d = \sum_{i=2}^{19} \binom{20}{i} \binom{n - 20}{20 - i} . $$
Với $d$ này trong @eq:lll-symmetric, giá trị $n$ lớn nhất là 7753. Mômen bậc nhất @eq:fmm-ramsey-mean cho 5817, còn cận từ phép xóa @eq:altr-ramsey-deletion cho $R(20, 20) > 7446$. Với $k = 10$, bổ đề địa phương, mômen bậc nhất và phép xóa cho 104, 100 và 115, và phép xóa là tốt nhất. @fig:lll-ramsey cho thấy bổ đề địa phương cho cận tốt nhất khi $17 \le k \le 100$.
:::

::: figure fig:lll-ramsey {fig=d4-lll-ramsey width=1}
Ba cận dưới $n < R(k, k)$ với $4 \le k \le 100$, chia cho $k \, 2^{k/2}$: mômen bậc nhất (@eq:fmm-ramsey-mean), phép xóa (@eq:altr-ramsey-deletion) và bổ đề địa phương. Bổ đề địa phương dùng số chính xác $d$ các tập $k$ đỉnh khác có chung hai đỉnh trở lên với một tập cho trước. Các đường gạch là các giới hạn $1/(e\sqrt{2}) \approx 0.260$, $1/e \approx 0.368$ và $\sqrt{2}/e \approx 0.520$. Bổ đề địa phương cho cận lớn nhất khi $17 \le k \le 100$, và tại $k = 100$ các tỉ số là 0.267, 0.370 và 0.478.
:::

## Các số R(3, k)

Với $R(3, k)$, hai loại biến cố xấu có cỡ khác nhau: một tam giác có 3 cạnh, còn một tập $k$ đỉnh có $\binom{k}{2}$ cạnh. Bổ đề tổng quát cho chúng các trọng số khác nhau. Chương 2 đã chứng minh $R(3, k) > \frac{1}{300} (k/\ln k)^{3/2}$ bằng phép xóa (@prop:altr-r3k). Bổ đề địa phương nâng số mũ lên 2.

::: proposition prop:lll-r3k (Bổ đề địa phương cho $R(3, k)$) {lean="none: rests on the local lemma"}
Với mọi số nguyên $n \ge 3$, $R(3, \lceil 20 \sqrt{n} \ln n \rceil) > n$. Do đó $R(3, k) > k^2/(1700 \ln^2 k)$ với mọi $k \ge 2$ có $k^2/(1700 \ln^2 k) \ge 3$.
:::

::: proof
Cho $k = \lceil 20 \sqrt{n} \ln n \rceil$. Nếu $k \ge n$, tô một cạnh của $K_n$ màu đỏ và các cạnh còn lại màu xanh. Không có tam giác đỏ, và không có $K_k$ xanh, vì $k \ge n$ và có một cạnh đỏ. Vậy cho $k < n$.

Tô mỗi cạnh của $K_n$ màu đỏ với xác suất $p = 1/(5 \sqrt{n})$, một cách độc lập. Với một tập $T$ gồm 3 đỉnh, cho $A_T$ là biến cố $T$ sinh ra một tam giác đỏ. Với một tập $S$ gồm $k$ đỉnh, cho $B_S$ là biến cố mọi cạnh bên trong $S$ đều xanh. Khi đó
$$ \mathbb{P}(A_T) = p^3 , \qquad \mathbb{P}(B_S) = (1 - p)^{\binom{k}{2}} \le e^{-p \binom{k}{2}} . $$
Nối hai biến cố khi các tập của chúng có chung hai đỉnh trở lên; theo @lem:lll-variables, đây là một đồ thị phụ thuộc của các biến cố. Một biến cố $A_T$ có ít hơn $3n$ đỉnh kề dạng $A_{T'}$, và không quá $N = \binom{n}{k}$ đỉnh kề dạng $B_S$. Một tam giác có chung hai hoặc ba đỉnh với $S$ thì có hai đỉnh trong $S$ và đỉnh thứ ba ở ngoài, hoặc cả ba đỉnh trong $S$. Vậy một biến cố $B_S$ có không quá $\binom{k}{2}(n - k) + \binom{k}{3} \le \binom{k}{2} n < k^2 n/2$ đỉnh kề dạng $A_T$, và không quá $N$ đỉnh kề dạng $B_{S'}$.

Gán cho mỗi $A_T$ trọng số $y = 5p^3$ và cho mỗi $B_S$ trọng số $z = 1/N$. Vì $k < n$ nên $N \ge n \ge 3$, do đó $(1 - z)^N \ge 1/4$. Theo bất đẳng thức Bernoulli, $(1 - y)^{3n} \ge 1 - 15 p^3 n = 1 - \frac{3}{25 \sqrt{n}} \ge \frac{4}{5}$. Vậy điều kiện @eq:lll-general cho $A_T$ được thỏa mãn:
$$ y (1 - y)^{3n} (1 - z)^N \ge 5p^3 \cdot \frac{4}{5} \cdot \frac{1}{4} = p^3 . $$
Với $B_S$, ta dùng $1 - y \ge e^{-2y}$, đúng với $0 \le y \le 1/2$, và $N \le n^k$:
$$ z (1 - y)^{k^2 n/2} (1 - z)^N \ge \frac{1}{4} \, n^{-k} e^{-y k^2 n} = \frac{1}{4} \exp\Big( -k \ln n - \frac{k^2}{25 \sqrt{n}} \Big) . $$
Đại lượng này không nhỏ hơn $e^{-p \binom{k}{2}} = \exp\big( -k(k - 1)/(10 \sqrt{n}) \big)$ khi
$$ \frac{k(k - 1)}{10 \sqrt{n}} - \frac{k^2}{25 \sqrt{n}} \ge k \ln n + \ln 4 , \quad \text{tức là} \quad \frac{3k/50 - 1/10}{\sqrt{n}} \ge \ln n + \frac{\ln 4}{k} . $$
Vì $k \ge 20 \sqrt{n} \ln n$, số hạng $(3k/50)/\sqrt{n}$ không nhỏ hơn $1.2 \ln n$. Với $n \ge 3$, ta có $k \ge 39$ và $0.2 \ln n \ge 0.21 > 1/(10 \sqrt{n}) + \ln 4/k$. Vậy bất đẳng thức đúng, và @thm:lll-general cho một cách tô không có tam giác đỏ và không có $K_k$ xanh. Do đó $R(3, k) > n$.

Với hệ quả, cho $X = k^2/(1700 \ln^2 k) \ge 3$ và $n = \lfloor X \rfloor \ge 3$. Vì $X \le k^2$, ta có $\ln n \le 2 \ln k$, và
$$ 20 \sqrt{n} \ln n \le 20 \cdot \frac{k}{\sqrt{1700} \ln k} \cdot 2 \ln k = \frac{40 k}{\sqrt{1700}} < k . $$
Vậy $k' = \lceil 20 \sqrt{n} \ln n \rceil \le k$. Một cách tô không có $K_{k'}$ xanh thì không có $K_k$ xanh, nên $R(3, k) \ge R(3, k') > n$, và $R(3, k) \ge n + 1 > X$.
:::

Hằng số 1700 còn xa mức tốt nhất, và bậc thật sự của $R(3, k)$ là $k^2/\ln k$ [@alon2016]. Chứng minh cho thấy vì sao bổ đề tổng quát có ích: một cận đối xứng $p$ chung cho mọi biến cố sẽ phải bao cả các tam giác, mà các biến cố của chúng vừa nhiều vừa dễ xảy ra.

## Các số van der Waerden

Viết $W(k)$ cho số $n$ nhỏ nhất sao cho mọi cách tô $[n] = \{1, \dots, n\}$ bằng hai màu đều có một cấp số cộng $k$ số hạng đơn sắc. Số này tồn tại theo @thm:van-der-waerden.

::: proposition prop:lll-van-der-waerden (Một cận dưới cho $W(k)$) {lean="none: rests on the local lemma"}
Với mọi $k \ge 2$,
$$ W(k) > \Big\lfloor \frac{2^{k - 1} (k - 1)}{e k^2} \Big\rfloor . $$
:::

::: proof
Cho $n$ là số nguyên ở vế phải; nếu $n = 0$ thì không có gì phải chứng minh. Tô $[n]$ bằng hai màu, một cách độc lập và đều, và với mỗi cấp số cộng $k$ số hạng $P \subseteq [n]$, cho $A_P$ là biến cố $P$ đơn sắc, nên $\mathbb{P}(A_P) = 2^{1 - k}$. Một cấp số $a, a + r, \dots, a + (k - 1) r$ nằm trong $[n]$ có $r \le (n - 1)/(k - 1)$. Một số cố định $x$ là số hạng thứ $t$ của không quá một cấp số với mỗi $r$, nên $x$ nằm trong không quá $k(n - 1)/(k - 1)$ cấp số. $k$ số hạng của $P$ nằm trong không quá $k^2 (n - 1)/(k - 1)$ cấp số, kể cả chính $P$. Theo @lem:lll-variables, đồ thị nối các cấp số giao nhau là một đồ thị phụ thuộc của các biến cố, với $d + 1 < k^2 n/(k - 1)$. Khi đó
$$ e \, 2^{1 - k} (d + 1) < \frac{e k^2 n}{2^{k - 1} (k - 1)} \le 1 , $$
và @cor:lll-symmetric cho một cách tô $[n]$ không có cấp số cộng $k$ số hạng đơn sắc nào.
:::

Cận này tăng như $2^k/(2ek)$. Phương pháp mômen bậc nhất cho một cận cỡ $2^{k/2} \sqrt{k}$ (@chk:lll-ramsey). Với $k$ nhỏ, mômen bậc nhất tốt hơn: số $n$ lớn nhất mà trung bình có ít hơn một cấp số đơn sắc là 100 với $k = 10$, trong khi @prop:lll-van-der-waerden cho 16. Bổ đề địa phương thắng từ $k = 18$ trở đi; với $k = 20$, hai cận là 4473 và 9161. Với $k = 4$, mệnh đề cho 0, trong khi $W(4) = 35$ (@fig:lll-vdw).

::: figure fig:lll-vdw {fig=d4-lll-vdw width=1}
Một cách tô $[34]$ bằng hai màu không có cấp số cộng 4 số hạng đơn sắc, xếp thành hai hàng 17 số. Đó là cách tô đầu tiên mà một phép tìm kiếm quay lui tìm thấy khi nó gán cho 1 màu thứ nhất và thử màu thứ nhất trước màu thứ hai. Cùng phép tìm kiếm đó không tìm thấy cách tô nào như vậy cho $[35]$, nên $W(4) = 35$.
:::

::: check chk:lll-ramsey
1. Vì sao @thm:lll-ramsey không cho gì với $k = 4$?
2. Trong chứng minh của @prop:lll-r3k, vì sao trọng số của $B_S$ nhỏ hơn nhiều so với trọng số của $A_T$?
3. Chứng minh rằng số cấp số cộng $k$ số hạng trong $[n]$ nhỏ hơn $n^2/(2(k - 1))$, và suy ra từ mômen bậc nhất rằng $W(k) > \sqrt{(k - 1) \, 2^{k}}$.
:::
