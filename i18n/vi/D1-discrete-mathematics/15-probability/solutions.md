---
title: Lời giải
source: content/D1-discrete-mathematics/15-probability/solutions.md
source_hash: "3b0aff5a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dp-spaces
1. Hai số bằng nhau ở 6 trong 36 kết cục, nên chúng khác nhau với xác suất $30/36 = 5/6$. Các tổng 2, 3 và 4 đến từ $1 + 2 + 3 = 6$ kết cục, với xác suất $1/6$.
2. $p(c) = 1 - 1/2 - 1/3 = 1/6$, và $\mathbb{P}(\{a, c\}) = 1/2 + 1/6 = 2/3$.
3. Theo phần 5 của @prop:dp-rules, $\mathbb{P}(A \cap B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cup B) \ge 0.6 + 0.7 - 1 = 0.3$.
:::

::: answer chk:dp-conditional
1. Tổng 8 đến từ 5 kết cục $(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)$, nên câu trả lời là $1/5$.
2. $\mathbb{P}(\text{đỏ}_1 \mid \text{đỏ}_2) = (6/20) / (3/5) = 1/2$.
3. $\mathbb{P}(I \mid T) = 0.095 / (0.095 + 0.045) \approx 0.679$.
:::

::: answer chk:dp-independence
1. Có: $\mathbb{P}(\text{cơ}) = 1/4$, $\mathbb{P}(\text{át}) = 1/13$, và lá át cơ có xác suất $1/52 = \frac{1}{4} \cdot \frac{1}{13}$.
2. $0 \le \mathbb{P}(A \cap B) \le \mathbb{P}(A) = 0$, nên $\mathbb{P}(A \cap B) = 0 = \mathbb{P}(A) \, \mathbb{P}(B)$.
3. Không. $\mathbb{P}(A \cap B) = 0$, nhưng $\mathbb{P}(A) \, \mathbb{P}(B) > 0$.
:::

::: answer chk:dp-expectation
1. $0 \cdot \frac14 + 1 \cdot \frac12 + 2 \cdot \frac14 = 1$.
2. Theo tính tuyến tính, $10 \cdot \frac16 = \frac53$.
3. $\mathbb{E}[X^2] = (1 + 4 + 9 + 16 + 25 + 36)/6 = 91/6 \approx 15.17$, và $\mathbb{E}[X]^2 = 49/4 = 12.25$. Chúng khác nhau; hiệu của chúng là phương sai.
:::

::: answer chk:dp-variance
1. $100 \cdot \frac12 \cdot \frac12 = 25$.
2. $\mathbb{P}(X \ge 10) \le 2/10 = 1/5$.
3. Ta cần $1/(4T \cdot 0.005^2) \le 0.05$, nên $T \ge 200\,000$.
:::

::: answer chk:dp-trials
1. $\binom{6}{3}/2^6 = 20/64 = 5/16$, và $1 - 2^{-6} = 63/64$.
2. Ta cần $\binom{n}{2} \ge 365$, nên $n(n - 1) \ge 730$. Vì $27 \cdot 26 = 702$ và $28 \cdot 27 = 756$, câu trả lời là $n = 28$.
3. $4 H_4 = 4 \cdot \frac{25}{12} = \frac{25}{3} \approx 8.33$.
:::

::: answer chk:dp-method
1. $K_4$ có 6 cạnh, nên có một lát cắt với ít nhất 3 cạnh. Tập $S$ gồm hai đỉnh cho một lát cắt với 4 cạnh.
2. $\binom{4}{4} \, 2^{1 - 6} = 1/32$.
3. Nếu mọi giá trị đều không quá 2, thì theo @def:expectation-finite, trung bình sẽ không quá 2.
:::

## Bài tập

::: solution exr:dp-counting
1. Các kết cục là $6^3 = 216$ bộ ba. Ba số khác nhau xuất hiện ở $6 \cdot 5 \cdot 4 = 120$ bộ trong số đó, nên xác suất là $5/9$.
2. Các kết cục là $\binom{52}{5}$ tay bài. Chọn 2 trong 4 lá át và 3 trong 48 lá còn lại: $\binom{4}{2} \binom{48}{3} / \binom{52}{5} = 103\,776 / 2\,598\,960 \approx 0.040$.
3. Các kết cục là $3^6 = 729$ từ. Theo @thm:multinomial-count, có $6!/(2!\,2!\,2!) = 90$ từ dùng mỗi chữ cái hai lần, nên xác suất là $90/729 = 10/81$.
4. Đổi chỗ hai giá trị 1 và 2 là một song ánh giữa các hoán vị có 1 đứng trước 2 và các hoán vị có 2 đứng trước 1. Vậy xác suất là $1/2$.
:::

::: solution exr:dp-dice-events
1. $\mathbb{P}(A) = \mathbb{P}(B) = 1/2$. Các tổng 10, 11, 12 đến từ $3 + 2 + 1 = 6$ kết cục, nên $\mathbb{P}(C) = 1/6$. Biến cố $A \cap C$ là $\{(4, 6), (6, 4), (6, 5), (6, 6)\}$, nên $\mathbb{P}(C \mid A) = (4/36)/(1/2) = 2/9$ và $\mathbb{P}(A \mid C) = 4/6 = 2/3$.
2. $A \cap B$ là “cả hai xúc xắc ra số chẵn”, với $9/36 = 1/4 = \mathbb{P}(A) \, \mathbb{P}(B)$: độc lập. $\mathbb{P}(A \cap C) = 4/36$, nhưng tích là $3/36$: không độc lập. $B \cap C$ là “tổng bằng 10 hoặc 12”, với xác suất $4/36$, so với tích $3/36$: không độc lập.
3. Mỗi biến cố $A \cap B$, $A \cap D$ và $B \cap D$ đều là “cả hai xúc xắc ra số chẵn”, với xác suất $1/4$, nên ba biến cố độc lập từng đôi. $A \cap B \cap D$ cũng là “cả hai xúc xắc ra số chẵn”, với $1/4 \ne 1/8$, nên chúng không độc lập.
:::

::: solution exr:dp-expectation-small
1. Số lần tung $N$ có $\mathbb{P}(N = 1) = 1/2$, $\mathbb{P}(N = 2) = 1/4$ và $\mathbb{P}(N = 3) = 1/4$, vì lần tung thứ ba xảy ra sau hai lần ra mặt sấp, bất kể nó ra mặt nào. Vậy $\mathbb{E}[N] = 1/2 + 2/4 + 3/4 = 7/4$.
2. $M \le k$ khi cả hai xúc xắc đều ra không quá $k$, nên $\mathbb{P}(M \le k) = k^2/36$. Theo @prop:dp-tail-sum, $\mathbb{E}[M] = \sum_{k=0}^{5} (1 - k^2/36) = 6 - 55/36 = 161/36 \approx 4.47$.
3. Hai con xúc xắc độc lập, mỗi con có phương sai $35/12$, nên theo @prop:dp-variance-rules, tổng có phương sai $35/6$.
:::

::: solution exr:dp-binomial-small
1. Số câu trả lời đúng $X$ có phân phối nhị thức với $n = 10$ và $q = 1/4$. Vậy $\mathbb{P}(X \ge 8) = \bigl(\binom{10}{8} 3^2 + \binom{10}{9} 3 + 1\bigr)/4^{10} = 436/1\,048\,576 \approx 0.00042$.
2. Trung bình là $10/4 = 2.5$ và phương sai là $10 \cdot \frac14 \cdot \frac34 = 1.875$.
3. $X \ge 8$ kéo theo $\lvert X - 2.5 \rvert \ge 5.5$, nên bất đẳng thức Chebyshev cho $\mathbb{P}(X \ge 8) \le 1.875/5.5^2 \approx 0.062$. Cận này đúng, nhưng lớn gấp khoảng 150 lần.
:::

::: solution exr:dp-bayes-tests
1. Khi biết tình trạng sức khỏe, hai kết quả độc lập, nên $\mathbb{P}(TT \mid I) = 0.95^2$ và $\mathbb{P}(TT \mid I^c) = 0.05^2$. Theo @thm:bayes-finite, $\mathbb{P}(I \mid TT) = 0.009025/(0.009025 + 0.002475) \approx 0.785$.
2. Với tiên nghiệm $0.161$, công thức Bayes lại cho $0.95 \cdot 0.161 / (0.95 \cdot 0.161 + 0.05 \cdot 0.839) \approx 0.785$.
3. Chia công thức Bayes cho $I$ cho công thức Bayes cho $I^c$. Tỉ số cược $\mathbb{P}(I \mid \cdot)/\mathbb{P}(I^c \mid \cdot)$ bắt đầu từ $1/99$, và mỗi kết quả dương tính nhân nó với $0.95/0.05 = 19$. Xác suất vượt $0.99$ khi tỉ số cược vượt 99, tức là khi $19^k > 9801$. Vì $19^3 = 6859$ và $19^4 = 130\,321$, cần bốn kết quả dương tính.
:::

::: solution exr:dp-monty-random
Giả sử bạn chọn cửa 1. Mỗi cặp trong sáu cặp (vị trí của xe, cửa được mở) với cửa được mở là cửa 2 hoặc cửa 3 có xác suất $\frac13 \cdot \frac12 = \frac16$. Người dẫn chương trình cho thấy một con dê trong bốn cặp: xe sau cửa 1 (hai trường hợp), sau cửa 2 với cửa 3 được mở, và sau cửa 3 với cửa 2 được mở. Đổi cửa thắng trong hai trường hợp cuối. Vậy câu trả lời là $(2/6)/(4/6) = 1/2$. Trong @fig:monty-hall, người dẫn chương trình không bao giờ mở cửa có xe, nên lựa chọn của ông ấy mang thông tin. Ở đây người dẫn chương trình có thể đã để lộ chiếc xe. Con dê sau cửa của ông ấy loại đi hai trường hợp mà ông ấy đã để lộ xe, và trong cả hai trường hợp đó, xe không nằm sau cửa của bạn.
:::

::: solution exr:dp-fixed-points
1. Gọi $A_i$ là biến cố $\sigma(i) = i$. Có $(n - 1)!$ hoán vị giữ cố định $i$, nên $\mathbb{P}(A_i) = 1/n$. Theo @eq:dp-count-mean, trung bình là $n \cdot \frac1n = 1$.
2. Đặt $X = \sum_i \chi_{A_i}$. Khi đó $X^2 = \sum_i \chi_{A_i} + \sum_{i \ne j} \chi_{A_i \cap A_j}$, vì $\chi_{A_i}^2 = \chi_{A_i}$. Với $i \ne j$, có $(n - 2)!$ hoán vị giữ cố định $i$ và $j$, nên $\mathbb{E}[X^2] = 1 + n(n - 1) \cdot \frac{(n-2)!}{n!} = 2$. Theo @prop:dp-variance-rules, $\operatorname{Var}(X) = 2 - 1 = 1$.
3. $X \ge 4$ kéo theo $\lvert X - 1 \rvert \ge 3$, và theo @thm:chebyshev-finite, điều này có xác suất không quá $1/3^2 = 1/9$.
4. Có. Một biến ngẫu nhiên có trung bình 1 và phương sai 1 có thể bằng 0 với xác suất gần $0.37$; các giá trị của $X$ từ 2 trở lên cân bằng lại các số 0.
:::

::: solution exr:dp-chebyshev-dice
1. Theo tính tuyến tính, $\mathbb{E}[S] = 100 \cdot \frac72 = 350$. Các con xúc xắc độc lập, nên $\operatorname{Var}(S) = 100 \cdot \frac{35}{12} \approx 291.7$.
2. $\mathbb{P}(\lvert S - 350 \rvert \ge 50) \le 291.7/2500 \approx 0.117$.
3. Theo @prop:dp-variance-rules, $S/n$ có trung bình $7/2$ và phương sai $\frac{1}{n^2} \cdot n \cdot \frac{35}{12} = \frac{35}{12 n}$. Áp dụng @thm:chebyshev-finite với $t = \varepsilon$.
:::

::: solution exr:dp-simulate
Một lần chạy với hạt giống 1 cho các số sau; các số của bạn sẽ hơi khác.

1. Với $n = 10, 20, 23, 30, 40, 50$, các ước lượng là $0.1168$, $0.4117$, $0.5078$, $0.7058$, $0.8909$ và $0.9700$. Các giá trị chính xác từ @eq:dp-birthday là $0.1169$, $0.4114$, $0.5073$, $0.7063$, $0.8912$ và $0.9704$.
2. Với 10000 lần chạy cho mỗi trường hợp, các trung bình là $29.37$, $224.61$ và $518.04$, so với $n H_n = 29.29$, $224.96$ và $518.74$.
3. Ước lượng có phương sai $p(1 - p)/T \le 1/(4T)$, nên độ lệch chuẩn của nó không quá $0.0016$ với $T = 100\,000$. Bất đẳng thức Chebyshev nói rằng một sai số từ $0.007$ trở lên có xác suất không quá $0.052$. Mọi sai số trong phần 1 đều dưới $0.001$.
:::

::: solution exr:dp-lean-linearity
1. Mở định nghĩa, phân phối tích qua tổng và tách tổng:

```lean
theorem expect_add {Ω : Type} [Fintype Ω] (p : Ω → ℚ) (X Y : Ω → ℚ) :
    expect p (X + Y) = expect p X + expect p Y := by
  simp [expect, mul_add, Finset.sum_add_distrib]
```

2. Đưa hằng số ra khỏi tổng bằng `Finset.mul_sum` và so sánh các số hạng:

```lean
theorem expect_smul {Ω : Type} [Fintype Ω] (p : Ω → ℚ) (c : ℚ) (X : Ω → ℚ) :
    expect p (fun ω => c * X ω) = c * expect p X := by
  unfold expect
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro ω _
  ring
```

3. Số hạng $p(\omega) \cdot 1$ được giữ lại trên $A$ và số hạng $p(\omega) \cdot 0$ biến mất ngoài $A$:

```lean
theorem expect_indicator {Ω : Type} [Fintype Ω] [DecidableEq Ω] (p : Ω → ℚ) (A : Finset Ω) :
    expect p (fun ω => if ω ∈ A then 1 else 0) = ∑ ω ∈ A, p ω := by
  unfold expect
  simp only [mul_ite, mul_one, mul_zero]
  rw [Finset.sum_ite_mem, Finset.univ_inter]
```

4. Không chứng minh nào cả. Tính tuyến tính là một sự kiện về các tổng hữu hạn, và nó đúng với mọi hàm trọng số. Các điều kiện $p \ge 0$ và $\sum p = 1$ có ý nghĩa cho $\mathbb{P}(\Omega) = 1$ và cho các bất đẳng thức như @prop:dp-markov.
:::

::: hint exr:dp-coupon-tail
Mỗi hộp trượt loại $i$ với xác suất $1 - 1/n$, một cách độc lập, và $1 - x \le e^{-x}$. Với phần 2, cộng $n$ cận lại: $n e^{-t/n} \le n e^{-\ln n - c} = e^{-c}$. Với phần 3, lấy $c = \ln 100$, cho $t = \lceil 200 \ln 100 \rceil = 922$ hộp, gần gấp đôi trung bình.
:::

::: hint exr:dp-cut-greedy
Mỗi lần chuyển thêm ít nhất một cạnh vào lát cắt, và lát cắt có nhiều nhất $m$ cạnh, nên quá trình dừng. Khi kết thúc, mỗi đỉnh có ít nhất một nửa số cạnh của nó nằm trong lát cắt. Cộng trên mọi đỉnh: tổng đếm mỗi cạnh của lát cắt hai lần và cho $2 \lvert \text{lát cắt} \rvert \ge \sum_v d(v)/2 = m$. Với phần 3, một tập $S$ gồm $s$ đỉnh của $K_{2k}$ cho một lát cắt với $s(2k - s) \le k^2$ cạnh.
:::

::: hint exr:dp-independent-order
Nếu $u$ và $v$ kề nhau và cả hai đều nằm trong $I$, thì mỗi đỉnh đứng trước đỉnh kia. Với phần 2, trong số $v$ và $d(v)$ láng giềng của nó, mỗi đỉnh đứng đầu với cùng một xác suất. Sau đó dùng @eq:dp-count-mean và phần 1 của @prop:dp-first-moment.
:::

::: hint exr:dp-quicksort
Cho đến khi một chốt từ $\{z_i, \dots, z_j\}$ được chọn, các số này nằm chung trong một danh sách. Nếu chốt đầu tiên như vậy nằm hẳn giữa $z_i$ và $z_j$, nó tách chúng ra mãi mãi. Mỗi số trong $j - i + 1$ số có khả năng như nhau để là chốt đầu tiên này. Với phần 3, nhóm các cặp theo $d = j - i + 1$: có $n - d + 1$ cặp với một $d$ cho trước, và $\sum_{d=2}^{n} (n + 1 - d) \cdot \frac{2}{d} = 2(n + 1)(H_n - 1) - 2(n - 1)$. Một lần chạy `QuickCompares` với 2000 lần thử cho $n = 1000$ cho trung bình $10\,987.0$, so với $2 \cdot 1001 \cdot H_{1000} - 4000 \approx 10\,985.9$.
:::
