---
title: "Lời giải"
source: content/D5-coding-theory/01-codes-channel/solutions.md
source_hash: "49791f3e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chan-opening
1. Các nhóm $110$, $000$, $101$ và $111$ có đa số là 1, 0, 1 và 1, nên bên nhận trả về $1011$.
2. $0000000$ và $1110000$ khác nhau ở ba vị trí, còn $0000000$ và $1101001$ khác nhau ở bốn vị trí.
3. Cộng một từ cố định $a$ vào mọi từ của tập. Hai từ $u + a$ và $v + a$ khác nhau đúng ở những chỗ mà $u$ và $v$ khác nhau. Với $a$ bằng một từ của tập, từ đó trở thành $000000$, và tập mới có cùng kích thước và cùng các khoảng cách.
:::

::: answer chk:chan-distance
1. $1101001 + 0101010 = 1000011$, có trọng số 3, và hai từ khác nhau ở các vị trí 1, 6 và 7. Vậy cả hai số đều bằng 3, như @prop:chan-weight-distance nói.
2. $00$, $10$, $20$, $01$ và $02$. Công thức cho $1 + \binom{2}{1} \cdot 2 = 5$.
3. Lấy $n = 1$, $x = z = 0$ và $y = 1$. Khi đó $D(x, z)$ rỗng, và $D(x, y) \cup D(y, z) = \{1\}$.
:::

::: answer chk:chan-codes
1. $R = (\log_2 8)/6 = 1/2$, $d = 3$ và $\delta = 1/2$.
2. Ta cần $2t + e \le 6$: $t = 1$ với $e \le 4$, $t = 2$ với $e \le 2$, và $t = 3$ với $e = 0$.
3. Cho $c$ và $c'$ khác nhau ở bốn vị trí. Đổi hai vị trí trong đó của $c$ thành các chữ cái của $c'$. Từ $y$ thu được ở khoảng cách 2 tính từ cả hai, nên hai lỗi từ $c$ cho một từ gần $c'$ ngang với gần $c$.
:::

::: answer chk:chan-channel
1. $d(x, y) = 2$, nên $\mathbb{P}(y \mid x) = 0.2^2 \cdot 0.8^3 = 0.02048$.
2. Từ $10110$ có ba chữ số 1. Với $p = 0.1$, từ mã gần nhất là $11111$, nên bộ giải mã trả về 1. Với $p = 0.9$, từ mã có khả năng nhất là từ mã xa nhất, $00000$, nên nó trả về 0.
3. Với hai lỗi, $d(y, c) = 2$. Các quả cầu bán kính 1 quanh 16 từ mã chứa cả 128 từ, nên $y$ cách một từ mã không quá 1, và từ mã đó không phải là $c$. Bộ giải mã trả về từ mã đó.
:::

::: answer chk:chan-entropy
1. $h(1/4) = 0.811$ và $h_3(1/3) = \frac{1}{3} \log_3 2 + \frac{1}{3} \log_3 3 + \frac{2}{3} \log_3 \frac{3}{2} = 0.790$.
2. Ở đây $x = 1/2$ và $h(1/2) = 1$, nên các cận là $16/5 = 3.2$ và $16$, và $V_2(4, 2) = 1 + 4 + 6 = 11$ nằm giữa chúng.
3. Nó cần $x/((q - 1)(1 - x)) \le 1$, để các lũy thừa của số này giảm khi $i$ tăng. Nếu không có điều kiện đó thì cận sai: với $q = 2$ và $r = n$, quả cầu có $2^n$ từ, nhưng $2^{h(1) n} = 1$.
:::

::: answer chk:chan-shannon
1. $1 - h(0.05) = 0.714$. Tốc độ $0.8$ lớn hơn số này. Theo @prop:chan-shannon-converse, xác suất thất bại ít nhất là $1 - 0.714/0.8 - 1/(0.8 n)$, dần tới $0.11$, nên câu trả lời là không.
2. Bước cuối cùng xóa đến một nửa số từ. Bắt đầu với $2^{k+1}$ từ thì còn lại $2^k$ từ, nên tốc độ vẫn ít nhất là $R$.
3. Nó cần $r/n \le 1/2$ để áp dụng @thm:chan-ball-entropy với $q = 2$ và để dùng việc $h$ tăng trên $[0, 1/2]$, sao cho $h(r/n) \le h(p + \gamma)$.
:::

::: answer chk:chan-limits
1. Mã chẵn lẻ ở $(0.67, 0.67)$ và các mã lặp ở $(1, 1/n)$ nằm phía trên đường thẳng $R = 1 - \delta$. Mã $(6, 8, 3)$ và mã Hamming độ dài 7 nằm trên đường thẳng đó. Mã Hamming độ dài $2^r - 1$ có $R - (1 - \delta) = (3 - r)/n$, nên với $r \ge 4$ nó nằm phía dưới.
2. $d \ge 2 \cdot 10 + 1 = 21$.
3. Hội chứng $Hr$ của nó là vị trí của lỗi viết trong hệ cơ số hai. Tính hội chứng cần 21 phép nhân bit, không cần so sánh với cả 16 từ mã.
:::

## Bài tập

::: solution exr:chan-distances-five
Viết $a = 10110$, $b = 01101$, $c = 11000$ và $e = 00011$. Khi đó $d(a, b) = 4$, $d(a, c) = 3$, $d(a, e) = 3$, $d(b, c) = 3$, $d(b, e) = 3$ và $d(c, e) = 4$. Các trọng số là 3, 3, 2 và 2. Vậy $d(C) = 3$, $R = (\log_2 4)/5 = 0.4$ và $\delta = 0.6$, và $C$ sửa được một lỗi theo @thm:chan-correct-detect. Một mã $(5, 5, 3)$ cần 5 quả cầu rời nhau, mỗi quả cầu có $V_2(5, 1) = 6$ từ, tức là 30 từ trong 32 từ, và phép đếm cho phép điều này. Phép tìm kiếm chỉ ra rằng mã lớn nhất như vậy có 4 từ, nên phép đếm không phải lúc nào cũng chặt.
:::

::: solution exr:chan-ball-small
$B(0000000, 1)$ chứa $0000000$ và 7 từ có đúng một chữ số 1. $B(0000, 1)$ chứa $0000$ và 8 từ có một chữ cái là 1 hoặc 2 và ba chữ cái 0. Công thức cho $1 + 7 = 8$, $1 + 4 \cdot 2 = 9$ và $1 + 10 + 45 = 56$. Khi đó $16 \cdot 8 = 128 = 2^7$ và $9 \cdot 9 = 81 = 3^4$. Chương 3 chỉ ra rằng cả hai tích mô tả các mã hoàn hảo.
:::

::: solution exr:chan-six
Theo @thm:chan-correct-detect, nó phát hiện được $s = 5$ lỗi và sửa được $t = 2$ lỗi, vì $6 \ge 5 + 1$ và $6 \ge 2 \cdot 2 + 1$. Nếu có nhiều nhất 2 lỗi xảy ra thì $d(y, c) \le 2$, và mọi từ mã khác $c'$ có $d(y, c') \ge 6 - 2 = 4$, nên bộ giải mã trả về $c$. Nếu có đúng 3 lỗi xảy ra thì $d(y, c) = 3$ và $d(y, c') \ge 6 - 3 = 3$ với mọi $c' \ne c$. Vậy không từ mã nào cách $y$ không quá 2, và bộ giải mã báo lỗi.
:::

::: solution exr:chan-entropy-values
$h(0.01) = 0.081$, $h(0.1) = 0.469$ và $h(0.25) = 0.811$, nên $1 - h(0.01) = 0.919$ và $1 - h(0.1) = 0.531$. Hai số hạng của $h(1 - x)$ là hai số hạng của $h(x)$ theo thứ tự ngược lại. Vì $h$ tăng trên $[0, 1/2]$, phép chia đôi tìm được $p$ duy nhất với $h(p) = 1/2$: $p = 0.11$, vì $h(0.11) = 0.4999$.
:::

::: solution exr:chan-metric-equality
Giả sử $y_i \in \{x_i, z_i\}$ với mọi $i$. Một vị trí trong $D(x, y) \cap D(y, z)$ sẽ có $y_i \ne x_i$ và $y_i \ne z_i$, nên hai tập này rời nhau. Nếu $i \in D(x, y)$ thì $y_i = z_i$, nên $x_i \ne z_i$ và $i \in D(x, z)$. Tương tự, $D(y, z) \subseteq D(x, z)$. Cùng với bao hàm thức trong chứng minh của @prop:chan-metric, $D(x, z)$ là hợp rời của $D(x, y)$ và $D(y, z)$, và điều này cho dấu bằng. Ngược lại, nếu có dấu bằng thì cả hai bất đẳng thức của chứng minh đó là đẳng thức, nên $D(x, y)$ và $D(y, z)$ rời nhau, và không có $i$ nào với $y_i \notin \{x_i, z_i\}$. Để đếm, $y_i = x_i$ là bắt buộc ở chỗ $x_i = z_i$, và $y_i$ có 2 lựa chọn ở mỗi vị trí trong $d(x, z)$ vị trí còn lại. Trong $Q_n$, các $y$ này là các đỉnh trên các đường đi ngắn nhất từ $x$ đến $z$: một đường đi như vậy lật mỗi vị trí của $D(x, z)$ đúng một lần, theo một thứ tự nào đó.
:::

::: solution exr:chan-ml-qary
Một vị trí có $y_i = x_i$ có xác suất $1 - p$, và một vị trí có $y_i \ne x_i$ có xác suất $p/(q - 1)$. Vậy
$$ \mathbb{P}(y \mid x) = (1 - p)^{n - d} \Bigl( \frac{p}{q - 1} \Bigr)^{d} = (1 - p)^n \lambda^d , \quad \lambda = \frac{p}{(q - 1)(1 - p)} , $$
với $d = d(x, y)$. Với $0 < p < 1$ ta có $\lambda > 0$, và $\lambda < 1$ khi và chỉ khi $p < (q - 1)(1 - p)$, tức là $p < 1 - 1/q$. Vậy chứng minh của @prop:chan-ml-nearest vẫn đúng. Với $p = 1 - 1/q$, mỗi chữ cái đầu ra có xác suất $1/q$, với mọi đầu vào. Đầu ra có phân phối đều và không nói lên điều gì về đầu vào.
:::

::: solution exr:chan-correct-sharp
Đổi $c$ ở $d$ vị trí mà nó khác $c'$ cho $c'$. $d$ lỗi này tạo ra một từ mã, nên chúng không bị phát hiện. Với khẳng định thứ hai, cho $y$ là $c$ với $\lceil d/2 \rceil$ vị trí trong đó được đổi thành các chữ cái của $c'$. Khi đó $d(y, c) = \lceil d/2 \rceil \le t$, và $d(y, c') = \lfloor d/2 \rfloor \le d(y, c)$. Vậy $c'$ gần $y$ ít nhất ngang với $c$.
:::

::: solution exr:chan-hamming-fail
Với $p = 0.01$ xác suất là $0.002031$, và với $p = 0.001$ nó là $0.0000209$. Thất bại là biến cố có ít nhất 2 lỗi, nên xác suất của nó là $\sum_{i \ge 2} \binom{7}{i} p^i (1 - p)^{7 - i} = 21 p^2 (1 - p)^5 + O(p^3) = 21 p^2 + O(p^3)$. Số $21 = \binom{7}{2}$ đếm các cặp vị trí có thể cùng bị lật. Khi không dùng mã, 4 bit thất bại với xác suất $0.0394$ và $0.0040$. Mã chia xác suất thất bại cho khoảng $4/(21 p)$, bằng 19 khi $p = 0.01$ và 190 khi $p = 0.001$.
:::

::: solution exr:chan-weight-parity
Một vị trí đóng góp 1 vào $\operatorname{wt}(x + y)$ khi đúng một trong hai số $x_i$ và $y_i$ bằng 1. Nó đóng góp 1 vào $\operatorname{wt}(x) + \operatorname{wt}(y)$ trong trường hợp đó, và đóng góp 2 khi cả hai bằng 1, đúng phần mà $2 \operatorname{wt}(x \wedge y)$ loại bỏ. Vậy $d(x, y) = \operatorname{wt}(x + y)$ có cùng tính chẵn lẻ với $\operatorname{wt}(x) + \operatorname{wt}(y)$, và tổng này chẵn khi cả hai trọng số chẵn. Trong mã mới độ dài 8, mọi trọng số đều chẵn, nên mọi khoảng cách đều chẵn. Thêm một bit không làm giảm khoảng cách, nên mọi khoảng cách ít nhất là 3, do đó ít nhất là 4. Các từ mã $0000000$ và $1110000$ trở thành $00000000$ và $11100001$, ở khoảng cách 4. Vậy mã này là một mã $(8, 16, 4)$.
:::

::: solution exr:chan-repetition-bound
$P_5 = 10 p^3 (1 - p)^2 + 5 p^4 (1 - p) + p^5 = 0.0081 + 0.00045 + 0.00001 = 0.00856$, và cận là $0.1 \cdot 0.36^2 = 0.01296$. Máy tính cho $P_{21} = 1.35 \cdot 10^{-6}$ và $P_{23} = 4.7 \cdot 10^{-7}$, nên $n = 23$, với tốc độ $1/23 = 0.043$.
:::

::: solution exr:chan-compute-bsc
Với hạt giống 1, các số lần thất bại như sau, với dự đoán và độ lệch chuẩn $\sqrt{10^5 P (1 - P)}$ của nó trong ngoặc. Với $p = 0.01$: mã lặp 107 (119.1, độ lệch chuẩn 10.9), mã Hamming 212 (203.1, độ lệch chuẩn 14.2). Với $p = 0.05$: mã lặp 2799 (2868.6, độ lệch chuẩn 52.8), mã Hamming 4399 (4438.1, độ lệch chuẩn 65.1). Với $p = 0.2$: mã lặp 35471 (35548.6, độ lệch chuẩn 151.4), mã Hamming 42402 (42328.3, độ lệch chuẩn 156.2). Mọi số đếm đều cách dự đoán không quá 1.4 độ lệch chuẩn.

Câu trả lời cho câu hỏi cuối là không. Cách lặp thành công với xác suất $(1 - 3p^2 + 2p^3)^4 = (1 - p)^8 (1 + 2p)^4$, và cách Hamming thành công với xác suất $(1 - p)^7 + 7p(1 - p)^6 = (1 - p)^6 (1 + 6p)$. Chia cả hai cho $(1 - p)^6$ rồi trừ:
$$ (1 - p)^2 (1 + 2p)^4 - (1 + 6p) = p^2 (9 - 8p - 24p^2 + 16p^4) . $$
Thừa số trong ngoặc có đạo hàm $-8 - 48p + 64p^3 < 0$ trên $[0, 1/2]$, và nó bằng 0 tại $p = 1/2$. Vậy nó dương với $0 < p < 1/2$, và ở đó cách lặp thất bại ít thường xuyên hơn. Tại $p = 1/2$, cả hai thất bại với xác suất $15/16$. Cách lặp phải trả giá bằng 12 bit thay vì 7 bit.
:::

::: solution exr:chan-lean-triangle
```lean
import Mathlib.Data.ZMod.Defs
import Mathlib.InformationTheory.Hamming

/-- The Hamming distance is symmetric. -/
example {n : ℕ} (x y : Fin n → ZMod 2) : hammingDist x y = hammingDist y x :=
  hammingDist_comm x y

/-- The triangle inequality of the Hamming distance. -/
example {n : ℕ} (x y z : Fin n → ZMod 2) :
    hammingDist x z ≤ hammingDist x y + hammingDist y z :=
  hammingDist_triangle x y z

/-- The distance is the weight of the difference. -/
example {n : ℕ} (x y : Fin n → ZMod 2) : hammingDist x y = hammingNorm (x - y) := by
  rw [hammingDist_comm, hammingDist_eq_hammingNorm, neg_add_eq_sub]

/-- The distance is zero exactly for equal words. -/
example {n : ℕ} (x y : Fin n → ZMod 2) : hammingDist x y = 0 ↔ x = y :=
  hammingDist_eq_zero

/-- The words 10110 and 00101 differ in three places. -/
example : hammingDist (![1, 0, 1, 1, 0] : Fin 5 → ZMod 2) ![0, 0, 1, 0, 1] = 3 := by
  decide
```
:::

::: solution exr:chan-ball-entropy-limit
Đặt $r = \lfloor xn \rfloor$ và $x_n = r/n$. Khi đó $x_n \le x \le 1 - 1/q$, nên @thm:chan-ball-entropy áp dụng được với $x_n$ và cho
$$ h_q(x_n) - \frac{\log_q (n + 1)}{n} \le \frac{1}{n} \log_q V_q(n, r) \le h_q(x_n) . $$
Vì $x - 1/n < x_n \le x$, ta có $x_n \to x$, và $h_q(x_n) \to h_q(x)$ do $h_q$ liên tục. Ngoài ra $\log_q(n + 1)/n \to 0$. Cả hai vế dần tới $h_q(x)$. Với $x > 1 - 1/q$, quả cầu bán kính $\lfloor xn \rfloor$ chứa quả cầu bán kính $\lfloor (1 - 1/q) n \rfloor$ và nằm trong $A^n$. Vậy đại lượng này nằm giữa giá trị ứng với $1 - 1/q$, dần tới $h_q(1 - 1/q) = 1$, và $\frac{1}{n} \log_q q^n = 1$.
:::

::: hint exr:chan-shannon-bec
Theo chứng minh của @thm:chan-shannon-bsc. Chọn $\gamma > 0$ với $\eta = 1 - p - \gamma - R > 0$. Theo bất đẳng thức Chebyshev, số ký hiệu bị xóa vượt quá $(p + \gamma) n$ với xác suất không quá $p(1 - p)/(\gamma^2 n)$. Trong trường hợp ngược lại, ít nhất $(1 - p - \gamma) n$ bit đến nơi, và một từ $x_j$ phân phối đều trùng với $x_i$ trên các bit đó với xác suất không quá $2^{-(1 - p - \gamma) n}$. Số trung bình các $j$ như vậy trong $2^{k+1}$ từ không vượt quá $4 \cdot 2^{-\eta n}$. Sau đó xóa nửa tệ hơn.
:::

::: solution exr:chan-bec-linear
Gọi $\bar{E}$ là phần bù của $E$, và gọi $H_E$ và $H_{\bar{E}}$ là các ma trận gồm các cột của $H$ có chỉ số trong $E$ và trong $\bar{E}$. Một từ $c$ với $c_i = y_i$ khi $i \in \bar{E}$ thuộc $C$ khi $H c = H_E c_E + H_{\bar{E}} y_{\bar{E}} = 0$, tức là khi $H_E c_E = H_{\bar{E}} y_{\bar{E}}$ trên $\mathbb{F}_2$. Từ mã đã gửi cho một nghiệm, nên các nghiệm là nghiệm đó cộng với không gian null của $H_E$. Có đúng một nghiệm khi và chỉ khi không gian null đó là $\{0\}$, tức là khi các cột của $H_E$ độc lập tuyến tính. Các cột của ma trận Hamming là 7 vectơ khác 0 của $\mathbb{F}_2^3$. Hai cột bất kỳ độc lập, vì chúng khác nhau và khác 0, nên mọi 2 ký hiệu bị xóa đều được sửa. Các cột 1, 2 và 3 phụ thuộc, vì $001 + 010 = 011$, nên $E = \{1, 2, 3\}$ không sửa được. Các cột 1, 2 và 4 là $001$, $010$ và $100$, chúng độc lập, nên $E = \{1, 2, 4\}$ sửa được.
:::

::: hint exr:chan-shannon-words
1. Shannon trừ đi độ bất định còn lại về một bit đã gửi khi biết bit nhận được. Khi cứ 100 bit có một bit sai, độ bất định này là $h(0.01) = 0.081$ bit cho mỗi bit được gửi, nên là 81 bit mỗi giây, và $1000 - 81 = 919$.
2. Dùng bất đẳng thức Markov trên một chỉ số phân phối đều, như trong bước cuối của chứng minh. Ngược lại, một mã mà mỗi từ mã thất bại với xác suất nhỏ hơn $\varepsilon$ có xác suất thất bại trung bình nhỏ hơn $\varepsilon$.
3. Tốc độ $0.9$ nhỏ hơn $0.919$. Lấy mã của @thm:chan-shannon-bsc với $R = 0.9$, $\varepsilon = 10^{-9}$ và một độ dài lớn $n$. Gom $\lceil 0.9 n \rceil$ bit của nguồn, gửi chúng thành một từ mã gồm $n$ bit trong $n/1000$ giây, rồi giải mã. Độ trễ khoảng $n/1000$ giây.
:::
