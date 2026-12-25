---
title: Kiểm định hoán vị
source: content/P2-statistics/08-rank-permutation-tests/05-perm-permutation.md
source_hash: "f339194f"
translator: agent
reviewed_by: ""
---

Các hạng cho những kiểm định có phân phối dưới giả thuyết không có thể lập bảng một lần cho mọi dữ liệu. Một kiểm định hoán vị giữ nguyên chính các giá trị và tính phân phối dưới giả thuyết không từ dữ liệu đang có. Có thể dùng bất kỳ thống kê nào, và mức vẫn chính xác. Mục này chứng minh điều đó và sau đó cho thấy một mẫu ngẫu nhiên các hoán vị cũng giữ được mức chính xác.

## Kiểm định chính xác

Cho $Z = (Z_1, \dots, Z_N)$ là dữ liệu và $T$ là một thống kê mà giá trị lớn của nó là bằng chứng chống lại $H_0$. Trong bài toán hai mẫu, $Z$ liệt kê $m$ giá trị của nhóm thứ nhất rồi đến $n$ giá trị của nhóm thứ hai, và $T(Z)$ có thể là $|\bar X - \bar Y|$.

::: definition def:perm-permutation-test (Kiểm định hoán vị)
[[p-value|Giá trị p]] hoán vị của dữ liệu $z$ là tỉ lệ các hoán vị cho $T$ một giá trị ít nhất bằng giá trị quan sát được:
$$ p(z) = \frac{1}{N!} \, \#\{\pi : T(z \circ \pi) \ge T(z)\} . $$
**Kiểm định hoán vị** ở mức $\alpha$ bác bỏ $H_0$ khi $p(z) \le \alpha$.
:::

::: lean def:perm-permutation-test
:::

Khi $T$ chỉ phụ thuộc vào việc giá trị nào rơi vào nhóm nào, mỗi cách trong $\binom{N}{m}$ cách chia đến từ $m! \, n!$ hoán vị, và $p(z)$ là một tỉ lệ của các cách chia. Giá trị p là đuôi trên của phân phối hoán vị của $T$ (@def:perm-permutation-distribution) tại giá trị quan sát được của nó. Mức của kiểm định dựa trên một sự kiện đếm.

::: lemma lem:perm-count (Ít giá trị nằm trong một đuôi trên mỏng)
Cho $t_1, \dots, t_M$ là các số thực, $q_k = \frac1M \#\{j : t_j \ge t_k\}$, và $\alpha \in (0, 1)$. Khi đó $\#\{k : q_k \le \alpha\} \le \alpha M$.
:::

::: proof
Nếu không có $q_k$ nào không vượt quá $\alpha$, không có gì phải chứng minh. Nếu không, trong các $k$ có $q_k \le \alpha$, chọn $k^*$ có $t_k$ nhỏ nhất. Mọi $k$ như vậy có $t_k \ge t_{k^*}$, nên nó nằm trong tập $\{j : t_j \ge t_{k^*}\}$, tập này có $M q_{k^*} \le \alpha M$ phần tử.
:::

::: lean lem:perm-count
:::

::: theorem thm:perm-exact-level (Kiểm định hoán vị đạt mức của nó)
Nếu $Z$ hoán đổi được dưới $H_0$, thì $P_{H_0}(p(Z) \le \alpha) \le \alpha$ với mọi $\alpha \in (0, 1)$ và mọi thống kê $T$.
:::

::: proof
Cho $\Sigma$ là một hoán vị ngẫu nhiên đều, độc lập với $Z$. Với mọi biến cố $A$, tính hoán đổi được cho $P(Z \circ \Sigma \in A) = \frac{1}{N!} \sum_\sigma P(Z \circ \sigma \in A) = P(Z \in A)$, nên $Z \circ \Sigma$ có phân phối của $Z$. Do đó
$$ P(p(Z) \le \alpha) = P(p(Z \circ \Sigma) \le \alpha) . $$
Cố định một giá trị $z$ của $Z$ và viết $t_\sigma = T(z \circ \sigma)$. Khi $\pi$ chạy qua mọi hoán vị, $\sigma \circ \pi$ cũng vậy, nên $p(z \circ \sigma) = \frac{1}{N!} \#\{\pi : t_\pi \ge t_\sigma\}$. Theo @lem:perm-count với $M = N!$, có nhiều nhất $\alpha N!$ hoán vị $\sigma$ có $p(z \circ \sigma) \le \alpha$, và $\Sigma$ rơi vào một trong số chúng với xác suất không vượt quá $\alpha$. Lấy trung bình theo phân phối của $Z$ cho khẳng định.
:::

::: lean thm:perm-exact-level
:::

Các giá trị $T$ được phép bằng nhau, và không có mô hình nào của dữ liệu tham gia vào chứng minh. Cái giá là giả thuyết: tính hoán đổi được của cả $N$ giá trị dưới $H_0$.

::: example ex:perm-beans (Các cây đậu của Sara)
Sara trồng 8 cây đậu và chọn ngẫu nhiên 4 cây để bón phân. Sau ba tuần, chiều cao tính bằng centimét là 31, 32, 30, 28 với các cây được bón phân và 24, 22, 25, 29 với các cây còn lại (các chiều cao được mô phỏng, với hạt giống 7). Hiệu hai trung bình là $30.25 - 25 = 5.25$. @fig:perm-opening liệt kê cả 70 cách chia 8 chiều cao thành hai nhóm 4 cây. Hai trong số đó cho hiệu từ 5.25 trở lên: cách chia quan sát được, và cách chia đổi chỗ 28 và 29, cho 5.75. Giá trị p một phía là $\frac{2}{70} = 0.029$, và giá trị p hai phía, với $|\bar x - \bar y|$, là $\frac{4}{70} = 0.057$.
:::

Với thời gian chờ xe buýt của @ex:perm-bus-rank-sum, $T = |\bar X - \bar Y| = 0.949$. Có $\binom{27}{12} = 17\,383\,860$ cách chia. Một chương trình đếm các cách chia theo tổng của nhóm thứ nhất, với một bảng được đánh chỉ số theo tổng tính bằng phần trăm, tìm được 1 295 982 cách chia có $T \ge 0.949$. Giá trị p chính xác là 0.075, lớn hơn 0.041 của kiểm định tổng hạng. Hiệu hai trung bình đặt trọng số lên một vài lần chờ lâu, và vị trí của chúng trong các nhóm là chuyện ngẫu nhiên. Chương 9 thay vào đó hoán vị hiệu số chuẩn hóa Student của @ex:boot-two-sample và được 0.050, nên việc chọn thống kê là quan trọng, và nó phải được chọn trước khi xem dữ liệu.

## Kiểm định Monte Carlo

Với phần lớn dữ liệu, $N!$ quá lớn để liệt kê. Thay vào đó, hãy rút $B$ hoán vị ngẫu nhiên.

::: algorithm alg:perm-monte-carlo (Một kiểm định hoán vị Monte Carlo)
1. Tính $t = T(z)$.
2. Với $b = 1, \dots, B$, rút một hoán vị ngẫu nhiên đều $\Pi_b$ bằng một [[pseudorandom-generator|bộ sinh]] có hạt giống, và tính $T_b = T(z \circ \Pi_b)$.
3. Trả về $\hat p = \frac{1 + \#\{b : T_b \ge t\}}{1 + B}$.
:::

```go file=examples/P2/rank/perm.go region=monte-carlo
t := stat(x, y)
z := slices.Concat(x, y)
m := len(x)
count := 0
for range B {
    rng.Shuffle(len(z), func(i, j int) { z[i], z[j] = z[j], z[i] })
    if stat(z[:m], z[m:]) >= t {
        count++
    }
}
return float64(1+count) / float64(1+B)
```

Giá trị p $\hat p$ là một [[monte-carlo-estimator|ước lượng Monte Carlo]] của $p(z)$, với độ lệch chuẩn $\sqrt{p(1-p)/B}$ gần $p$ (@thm:monte-carlo-error). Số 1 ở tử số và mẫu số không chỉ để tránh $\hat p = 0$: nó giữ cho mức chính xác.

::: proposition prop:perm-monte-carlo-valid (Giá trị p Monte Carlo là hợp lệ)
Nếu $Z$ hoán đổi được dưới $H_0$ và $\Pi_1, \dots, \Pi_B$ là các hoán vị đều độc lập, độc lập với $Z$, thì $P_{H_0}(\hat p \le \alpha) \le \alpha$ với mọi $\alpha \in (0, 1)$ và mọi $B$.
:::

::: proof
Cho $\Sigma$ là một hoán vị đều khác, độc lập với phần còn lại. Ánh xạ $(\sigma, \pi_1, \dots, \pi_B) \mapsto (\sigma, \sigma \circ \pi_1, \dots, \sigma \circ \pi_B)$ là một song ánh của các bộ $(B+1)$ hoán vị. Vậy $\Sigma, \Sigma \circ \Pi_1, \dots, \Sigma \circ \Pi_B$ độc lập và có phân phối đều. Khi biết $Z$, các giá trị $T(Z \circ \Sigma), T(Z \circ \Sigma \circ \Pi_1), \dots, T(Z \circ \Sigma \circ \Pi_B)$ khi đó là i.i.d., do đó hoán đổi được. Như trong chứng minh của @thm:perm-exact-level, $(Z \circ \Sigma, \Pi_1, \dots, \Pi_B)$ có phân phối đồng thời của $(Z, \Pi_1, \dots, \Pi_B)$. Vậy $T_0 = T(Z), T_1, \dots, T_B$ hoán đổi được.

Bây giờ $\hat p = \frac{1}{B+1} \#\{k : T_k \ge T_0\}$, với $k$ từ 0 đến $B$. Viết $q_k$ cho cùng tỉ lệ đó với $T_k$ thay cho $T_0$. Theo tính hoán đổi được, $P(q_0 \le \alpha) = P(q_k \le \alpha)$ với mỗi $k$, nên
$$ P(\hat p \le \alpha) = \frac{1}{B+1} E \, \#\{k : q_k \le \alpha\} \le \alpha $$
theo @lem:perm-count với $M = B + 1$.
:::

::: lean prop:perm-monte-carlo-valid
:::

Chương 9 đã chứng minh cùng cận này cho các bản lặp hoán đổi được không có giá trị bằng nhau (@prop:boot-test-level). Ở đây các giá trị bằng nhau được cho phép, và các bản lặp đến từ các hoán vị của dữ liệu. Với thời gian chờ xe buýt, $B = 999$ cách chia ngẫu nhiên (bộ sinh của numpy, hạt giống 80) cho 67 giá trị có $T_b \ge 0.949$ và $\hat p = \frac{68}{1000} = 0.068$. @fig:perm-mc-pvalue cho thấy $\hat p$ ổn định gần giá trị chính xác 0.075 khi $B$ tăng.

::: figure fig:perm-mc-pvalue {fig=p2-perm-mc-pvalue width=0.68}
Giá trị p Monte Carlo của dữ liệu xe buýt theo số $B$ cách chia ngẫu nhiên, trên thang lôgarit, từ một lần chạy 20 000 cách chia (hạt giống 80). Dải là giá trị p chính xác 0.0746 cộng và trừ hai độ lệch chuẩn $\sqrt{p(1-p)/B}$.
:::

::: pitfall pit:perm-unequal-spread (Trung bình bằng nhau không phải là tính hoán đổi được)
Kiểm định hoán vị của $|\bar X - \bar Y|$ là chính xác khi hai phân phối bằng nhau dưới $H_0$. Nếu câu hỏi là các trung bình có bằng nhau không và độ phân tán có thể khác nhau, thì các giá trị không hoán đổi được dưới $H_0$. Khi đó mức có thể ở xa $\alpha$, cao hơn khi nhóm nhỏ hơn có độ phân tán lớn hơn. Với câu hỏi đó, hãy dùng một kiểm định được xây dựng cho độ phân tán không bằng nhau. [[welch-test|Kiểm định Welch]] của Chương 6 là một, và kiểm định bootstrap của Chương 9 là một kiểm định khác.
:::

::: check chk:perm-permutation
1. Các mẫu $x = (5, 7)$ và $y = (1, 2)$. Liệt kê 6 cách chia và tìm giá trị p hoán vị một phía của $\bar x - \bar y$.
2. Với $B = 19$, giá trị $\hat p$ nhỏ nhất có thể là bao nhiêu?
3. Một kiểm định Monte Carlo với $B = 999$ cho $\hat p = 0.04$. Tìm độ lệch chuẩn của $\hat p$ như một ước lượng của $p(z)$.
:::
