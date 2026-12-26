---
title: "Bài tập"
source: content/P5-information-theory/05-source-coding/exercises.md
source_hash: "c5e8c3ca"
translator: agent
reviewed_by: ""
---

::: exercise exr:srcd-read {level=1}
Đọc 0011001111110 với mã A và 01101110010 với mã B của @sec:srcd-opening. Sau đó đổi bit đầu tiên của văn bản thứ hai từ 0 thành 1 và đọc lại. Điều gì xảy ra với các chữ cái?
:::

::: exercise exr:srcd-lists {level=1}
Những danh sách độ dài nào thuộc về một mã giải mã được duy nhất với hai chữ số? Đưa ra một mã tiền tố nếu có.

1. Danh sách 1, 3, 3, 3, 3
2. Danh sách 2, 2, 2, 3, 3, 3
3. Danh sách 1, 3, 3, 4, 4, 4, 4
:::

::: exercise exr:srcd-horses {level=1}
Tìm mã Huffman cho tám con ngựa của @sec:entr-opening, với các xác suất $\frac12, \frac14, \frac18, \frac1{16}$ và bốn lần $\frac1{64}$. So sánh độ dài trung bình của mã này với entropy và với mã Shannon.
:::

::: exercise exr:srcd-equality {level=1}
1. Tìm một phân phối trên năm chữ cái và một mã với ba chữ số sao cho $L = H_3(X)$. Tính $H(X)$ bằng bit.
2. Với những $m$ nào, phân phối đều trên $m$ chữ cái có một mã với hai chữ số và $L = H(X)$?
:::

::: exercise exr:srcd-uniform {level=2}
Cho $m \ge 2$, đặt $k = \lfloor \log m \rfloor$, và cho $X$ có phân phối đều trên $m$ chữ cái.

1. Chỉ ra rằng mã Huffman với hai chữ số có $2^{k+1} - m$ từ có độ dài $k$ và $2(m - 2^k)$ từ có độ dài $k + 1$.
2. Chỉ ra rằng $L = k + 2 - 2^{k+1}/m$. Tính $L - H$ với $m = 3$, $5$ và $6$.
:::

::: exercise exr:srcd-delay {level=2}
Cho $a, b, c$ có các từ 0, 01, 11.

1. Mô tả cách đọc một văn bản từ đầu. Chỉ ra rằng không có cận nào cho thời gian chờ: với mỗi $k$, tìm hai văn bản có chữ cái đầu tiên khác nhau mà các từ mã của chúng trùng nhau ở $k$ bit đầu tiên.
2. Tìm các phần dư của mã $\{0, 001, 11\}$. Có cận nào cho thời gian chờ không?
:::

::: exercise exr:srcd-places {level=2}
Một mã cho $X^n$ được tạo từ các mã cho từng vị trí: với mỗi quá khứ $x^{i-1}$ có xác suất dương, có một mã tiền tố với hai chữ số cho chữ cái tiếp theo. Từ của $x^n$ là danh sách gồm $n$ từ thuộc về $x_1$, về $x_2$ sau $x_1$, và cứ tiếp tục như vậy.

1. Chỉ ra rằng đây là một mã tiền tố cho các văn bản có độ dài $n$.
2. Chỉ ra rằng độ dài trung bình của mã này ít nhất là $H(X^n)$ và ít nhất là $n$. Khi nào độ dài trung bình bằng $H(X^n)$?
:::

::: exercise exr:srcd-near-one {level=2}
1. Chỉ ra rằng với mỗi $\varepsilon > 0$ có một phân phối sao cho mã tối ưu với hai chữ số có $L > H + 1 - \varepsilon$.
2. Một mã tối ưu có $L - H \ge 0.9$. Từ @eq:srcd-gallager ta biết gì về xác suất lớn nhất?
:::

::: exercise exr:srcd-fibonacci {level=2}
Các chữ cái của một tệp có các số đếm $n_x \ge 1$ với tổng $N$. Cho cây của mã Huffman với hai chữ số có độ sâu $k$. Các số Fibonacci là $F_1 = F_2 = 1$ và $F_{i+2} = F_{i+1} + F_i$.

1. Chỉ ra rằng số đếm của các chữ cái mới không bao giờ giảm từ lần gộp này sang lần gộp tiếp theo.
2. Đi theo đường từ một lá sâu nhất đến gốc. Gọi $w_i$ là số đếm của nút trên đường này sau $i$ lần gộp. Chỉ ra rằng $w_{i+1} \ge w_i + w_{i-1}$ và $N \ge F_{k+2}$.
3. Tìm các số đếm với $N = F_{k+2}$. Những tệp nào có thể có một từ mã dài hơn 32 bit?
:::

::: exercise exr:srcd-order {level=2}
Một mã giữ thứ tự nếu $x < y$ kéo theo $c(x)$ đứng trước $c(y)$ trong thứ tự từ điển. Cho các chữ cái $a < b < c$ có các xác suất $\varepsilon, 1 - 2\varepsilon, \varepsilon$. Chỉ ra rằng mỗi mã tiền tố với hai chữ số mà giữ thứ tự có $L \ge 2 - 2\varepsilon$. Từ đó suy ra rằng 2 là hằng số $C$ nhỏ nhất sao cho với mỗi phân phối, có thể đạt $L < H + C$ bằng một mã giữ thứ tự.
:::

::: exercise exr:srcd-inner {level=2}
Cho một mã tiền tố được vẽ như một cây. Xác suất của một nút trong là tổng các xác suất của các lá bên dưới nó. Chỉ ra rằng $L$ là tổng các xác suất của mọi nút trong, kể cả gốc. Kiểm tra điều này với mã B của @sec:srcd-opening.
:::

::: exercise exr:srcd-markov {level=2}
Một xích Markov trên $\{a, b\}$ bắt đầu với các xác suất 0.8 và 0.2. Sau $a$, chữ cái tiếp theo là $a$ với xác suất 0.9. Sau $b$, chữ cái tiếp theo là $a$ với xác suất 0.4.

1. Tìm khoảng và từ mã của $abb$ đối với mã số học dùng mô hình này.
2. Chặn độ dài trung bình của mã cho 1000 chữ cái. So sánh với một mã viết mỗi chữ cái bằng ít nhất một bit.
:::

::: exercise exr:srcd-two-fifths {level=3}
Gọi $p_1$ là xác suất lớn nhất.

1. Chỉ ra rằng nếu $p_1 > \frac25$, thì thuật toán Huffman với hai chữ số gán một từ có độ dài 1 cho một chữ cái có xác suất $p_1$, dù ta chọn thế nào khi có các xác suất bằng nhau.
2. Dùng phần mở đầu của chương, chỉ ra rằng không thể thay $\frac25$ bằng một số nhỏ hơn.
3. Chỉ ra rằng nếu $p_1 < \frac13$, thì không chữ cái nào có từ có độ dài 1.
:::

::: exercise exr:srcd-rare {level=3}
Một đồng xu cho 1 với xác suất $p$, và $L_n(p)$ là độ dài trung bình của một mã tối ưu cho các khối gồm $n$ lần tung.

1. Cố định $n$. Chỉ ra rằng $L_n(p) \to 1$ khi $p \to 0$. Vậy thương của chi phí cho mỗi lần tung và entropy dần tới vô cùng.
2. Cho $n$ phụ thuộc vào $p$. Chỉ ra rằng, khi $p \to 0$, ta có $\frac{L_n(p)}{n h(p)} \to 1$ khi và chỉ khi $n h(p) \to \infty$.
3. Đưa ra một độ dài khối $n$ cho $p = 0.001$ sao cho chi phí thêm không vượt quá 1 phần trăm.
:::

::: exercise exr:srcd-carry {level=3}
1. Cho đầu mút trái $S$ có phân phối đều trên $[0, 1)$, và cộng thêm $\theta \, 2^{-s}$ vào nó, trong đó $0 < \theta < 1$ là cố định. Chỉ ra rằng với xác suất $\theta \, 2^{-k}$, một số nhớ đi tới chữ số ở vị trí $s$ và gặp ít nhất $k$ chữ số 1 ở các vị trí $s, s - 1, \ldots, s - k + 1$, với $0 \le k < s$.
2. Tính trung bình, một số nhớ như vậy thay đổi bao nhiêu chữ số, khi $s$ lớn?
3. Cho ba chữ cái $a, b, c$, mỗi chữ cái có xác suất $\frac13$. Chỉ ra rằng văn bản $b^k c$ trong số học chính xác tạo ra một số nhớ đi qua một dãy gồm khoảng $k \log 3$ chữ số 1 liên tiếp.
:::

::: exercise exr:srcd-morse {level=4 source=shannon1948}
Các từ được tạo từ các dấu chấm và dấu gạch. Một dấu chấm cần 1 giây và một dấu gạch cần 2 giây. Gọi $t(u)$ là thời gian của từ $u$, và gọi $r = \frac{\sqrt5 - 1}2$ là nghiệm dương của $r + r^2 = 1$.

1. Chỉ ra rằng $\sum_x r^{t(c(x))} \le 1$ với mỗi mã tiền tố.
2. Từ đó suy ra rằng thời gian trung bình của một từ mã ít nhất là $H(X)/\log \frac1r = 1.440 \, H(X)$.
3. Cắt $[0, 1)$ thành một phần bên trái có độ dài $r$ cho dấu chấm và một phần bên phải có độ dài $r^2$ cho dấu gạch, và cứ tiếp tục như vậy. Chỉ ra rằng với mỗi phân phối có các xác suất dương trên một bảng chữ cái hữu hạn, có một mã tiền tố với thời gian trung bình nhỏ hơn $\frac{H(X) + 1}{\log(1/r)} + 2$.
:::

::: exercise exr:srcd-file {level=2 compute=true}
Lấy một tệp văn bản dài. Với $k = 0, 1, 2$, đếm xem mỗi byte đứng sau mỗi khối gồm $k$ byte bao nhiêu lần.

1. Tính entropy của một byte khi biết $k$ byte đứng trước nó, với các tần suất này.
2. Nén tệp bằng một bộ mã hóa số học dùng số nguyên. Mô hình bậc $k$ của bộ mã hóa này bắt đầu với số đếm 1 cho mỗi byte sau mỗi khối và học từ các byte đứng trước. So sánh các kích thước với các entropy, và giải thích sự khác biệt.
3. Điều gì xảy ra với $k = 3$?
:::

::: exercise exr:srcd-lean-kraft {level=2 lean=true}
Mathlib phát biểu bất đẳng thức Kraft cho một tập từ. Chứng minh bất đẳng thức này trong Lean cho các độ dài của một mã, tức là cho một ánh xạ từ các chữ cái đến các từ.

```lean
import Mathlib.InformationTheory.Coding.Kraft
import Mathlib.Tactic

theorem kraft_lengths {ι : Type*} [Fintype ι] {D : ℕ} (hD : 0 < D)
    (c : ι → List (Fin D)) (hc : ∀ i j, c i <+: c j → i = j) :
    ∑ i, (1 / (D : ℝ)) ^ (c i).length ≤ 1 := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Dùng khoảng đơn vị để giải thích vì sao một từ mã ngắn thì đắt. Để bạn cùng lớp tìm một mã có các độ dài 1, 2, 3, 4, 4.
- **Thảo luận.** Một công ty bán một chương trình làm cho mọi tệp nhỏ đi. Bất đẳng thức McMillan nói gì về chương trình này? Vì sao các chương trình thực tế vẫn hoạt động tốt?
- **Dự án.** Viết một bộ mã hóa số học cho các bức ảnh gồm các điểm đen và trắng. Mô hình dùng màu của các điểm ở phía trên và ở bên trái. Kích thước thay đổi như thế nào theo số lượng các điểm này?
