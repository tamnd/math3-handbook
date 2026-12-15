---
title: Lời giải
source: content/P1-probability/02-conditional-probability/solutions.md
source_hash: "a4b571d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cp-conditioning
1. Tổng 8 có năm kết cục: $(2,6), (3,5), (4,4), (5,3), (6,2)$. Chỉ có $(4,4)$ cho hai số giống nhau, nên đáp số là $1/5$.
2. Điều kiện là $\{\mathrm{GB}, \mathrm{GG}\}$, có xác suất $1/2$, và biến cố “cả hai đều là con gái” bên trong nó là $\{\mathrm{GG}\}$. Đáp số là $(1/4)/(1/2) = 1/2$.
3. Theo @thm:conditional-is-probability, $\mathbb{P}(\cdot \mid B)$ là một độ đo xác suất, và mọi độ đo xác suất gán cho mỗi biến cố một giá trị không vượt quá $\mathbb{P}(\Omega) = 1$. Một chứng minh trực tiếp: $A \cap B \subseteq B$, nên $\mathbb{P}(A \cap B) \le \mathbb{P}(B)$.
:::

::: answer chk:cp-total-bayes
1. Gọi $U_1$ và $U_2$ là hai hộp và $R$ là biến cố “quả cầu màu đỏ”. Khi đó $\mathbb{P}(R) = \frac{2}{5} \cdot \frac{1}{2} + \frac{4}{5} \cdot \frac{1}{2} = \frac{3}{5}$.
2. $\mathbb{P}(U_2 \mid R) = \frac{(4/5)(1/2)}{3/5} = \frac{2}{3}$.
3. $\mathbb{P}(D \mid T) = \frac{0.95 \cdot 0.5}{0.95 \cdot 0.5 + 0.05 \cdot 0.5} = 0.95$. Cùng một xét nghiệm nhưng bây giờ cho câu trả lời đáng tin hơn nhiều, vì xác suất tiên nghiệm là $0.5$ chứ không phải $0.02$. Kết quả xét nghiệm chỉ có thể cập nhật xác suất tiên nghiệm; nó không thay thế xác suất tiên nghiệm.
:::

::: answer chk:cp-independence
1. $\mathbb{P}(A \cap B) = 0.4 + 0.5 - 0.7 = 0.2 = 0.4 \cdot 0.5$, nên chúng độc lập.
2. $A$ độc lập với chính nó khi $\mathbb{P}(A \cap A) = \mathbb{P}(A)^2$, tức là $\mathbb{P}(A) = \mathbb{P}(A)^2$. Các nghiệm của $x = x^2$ là $0$ và $1$.
3. Không. $B \cap C = \{\mathrm{HH}\}$ có xác suất $1/4$, và $A \cap (B \cap C) = \{\mathrm{HH}\}$ cũng có xác suất $1/4$, nhưng $\mathbb{P}(A) \, \mathbb{P}(B \cap C) = 1/8$. Nếu họ độc lập toàn phần thì $A$ sẽ độc lập với $B \cap C$.
:::

::: answer chk:cp-trials
1. Ba lần tung đầu ra mặt sấp và lần thứ tư ra mặt ngửa: $(1/2)^4 = 1/16$.
2. Cần hơn 6 lần gieo khi và chỉ khi 6 lần gieo đầu không ra mặt 6: $(5/6)^6 \approx 0.335$.
3. Thay $p = 1/6$ vào $1/(2 - p)$: người chơi thứ nhất thắng với xác suất $6/11 \approx 0.545$.
:::

::: answer chk:cp-borel-cantelli
1. Không. Chuỗi $\sum n^{-3/2}$ hội tụ (chuỗi p của N1, @prop:p-series), nên theo bổ đề thứ nhất, với xác suất 1 chỉ có hữu hạn biến cố xảy ra. Ở đây không cần tính độc lập.
2. Có, nếu các biến cố độc lập: $\sum 1/\sqrt{n} = \infty$ theo @prop:p-series, nên bổ đề thứ hai áp dụng được. Nếu không có tính độc lập, câu trả lời có thể là không. Lấy $U$ đều trên $[0, 1]$ và $A_n = \{U < 1/\sqrt{n}\}$. Khi đó $\mathbb{P}(A_n) = 1/\sqrt{n}$, nhưng một điểm $U > 0$ chỉ nằm trong $A_n$ khi $n < 1/U^2$, nên chỉ có hữu hạn biến cố $A_n$ xảy ra.
3. $\bigcup_{m=1}^{\infty} \bigcap_{n=m}^{\infty} A_n$: kể từ một chỉ số $m$ nào đó trở đi, mọi biến cố $A_n$ đều xảy ra.
:::

::: answer chk:cp-puzzles
1. $2/3$. Trường hợp này giống @ex:cp-monty-hall, chỉ đổi tên các cửa: cửa bạn chọn có xe phía sau với xác suất $1/3$, và người dẫn chương trình không bao giờ làm thay đổi điều đó.
2. $1/3$. Đây là câu chuyện thứ nhất của @ex:cp-two-children, với con gái thay cho con trai.
3. Bây giờ $N = 100000$ và $Nq = 1$, nên $\mathbb{P}(\text{có tội} \mid \text{khớp}) = 1/(1 + 1) = 1/2$.
:::

## Bài tập

::: solution exr:cp-urn-draws
Gọi $R_1$ và $R_2$ là các biến cố “quả thứ nhất màu đỏ” và “quả thứ hai màu đỏ”.

1. Sau khi rút ra một quả đỏ, hộp còn 3 quả đỏ và 6 quả xanh, nên $\mathbb{P}(R_2 \mid R_1) = 3/9 = 1/3$.
2. Theo quy tắc nhân, $\mathbb{P}(R_1 \cap R_2) = \frac{4}{10} \cdot \frac{3}{9} = \frac{2}{15}$.
3. $\mathbb{P}(R_2) = \mathbb{P}(R_2 \mid R_1) \, \mathbb{P}(R_1) + \mathbb{P}(R_2 \mid R_1^c) \, \mathbb{P}(R_1^c) = \frac{3}{9} \cdot \frac{4}{10} + \frac{4}{9} \cdot \frac{6}{10} = \frac{36}{90} = \frac{2}{5}$. Số này bằng $\mathbb{P}(R_1)$: trước khi bạn nhìn, quả thứ hai có cùng khả năng màu đỏ như quả thứ nhất.
4. $\mathbb{P}(R_1 \mid R_2) = \frac{2/15}{2/5} = \frac{1}{3}$, bằng đáp số của phần 1. Hai lần rút đóng vai trò đối xứng.
:::

::: solution exr:cp-cards-given
Có $\binom{52}{2} = 1326$ cặp lá bài đồng khả năng. Trong số đó, $\binom{48}{2} = 1128$ cặp không có lá át nào và $\binom{4}{2} = 6$ cặp có hai lá át.

1. Ít nhất một lá át: $1326 - 1128 = 198$ cặp. Đáp số là $6/198 = 1/33$.
2. Biết rằng lá thứ nhất là át bích, lá thứ hai là một trong 51 lá còn lại, mỗi lá với cùng một xác suất, và 3 lá trong số đó là át. Đáp số là $3/51 = 1/17$.

Hai điều kiện là hai biến cố khác nhau. “Ít nhất một lá át” đúng với nhiều cặp gồm một lá át và một lá khác, và các cặp này làm loãng các cặp có hai lá át. “Lá thứ nhất là át bích” cố định một lá và để lá kia tự do. Đây chính là sự khác biệt giữa hai câu chuyện đầu tiên của @ex:cp-two-children.
:::

::: solution exr:cp-dice-sum
Tổng 8 có năm kết cục $(2,6), (3,5), (4,4), (5,3), (6,2)$, và hai kết cục trong số đó có mặt 6. Vậy đáp số thứ nhất là $2/5$. Biến cố có ít nhất một mặt 6 gồm $36 - 25 = 11$ kết cục, và hai kết cục trong số đó có tổng bằng 8. Vậy đáp số thứ hai là $2/11$.
:::

::: solution exr:cp-independent-check
$\mathbb{P}(A \cap B) = 0.3 + 0.5 - 0.65 = 0.15 = 0.3 \cdot 0.5$, nên $A$ và $B$ độc lập. Theo @prop:cp-independent-complements, $A$ và $B^c$ cũng độc lập, nên $\mathbb{P}(A \mid B^c) = \mathbb{P}(A) = 0.3$. Tính trực tiếp: $\mathbb{P}(A \cap B^c) = 0.3 - 0.15 = 0.15$ và $\mathbb{P}(B^c) = 0.5$.
:::

::: solution exr:cp-disjoint-not-independent
1. $\mathbb{P}(A \cap B) = \mathbb{P}(\emptyset) = 0$, nhưng $\mathbb{P}(A) \, \mathbb{P}(B) > 0$. Các biến cố rời nhau có xác suất dương loại trừ nhau, nên việc biết $A$ đã xảy ra cho ta biết $B$ không xảy ra.
2. Nếu $\mathbb{P}(A) = 0$ thì từ $A \cap B \subseteq A$ ta có $0 \le \mathbb{P}(A \cap B) \le 0$, nên $\mathbb{P}(A \cap B) = 0 = \mathbb{P}(A) \, \mathbb{P}(B)$. Nếu $\mathbb{P}(A) = 1$ thì $\mathbb{P}(A^c) = 0$, nên $A^c$ độc lập với $B$ theo trường hợp thứ nhất, và $A$ độc lập với $B$ theo @prop:cp-independent-complements.
:::

::: solution exr:cp-test-bayes
Gọi $D$ là biến cố “người đó mắc bệnh”, và $T_1$, $T_2$ là hai kết quả dương tính.

1. $\mathbb{P}(D \mid T_1) = \frac{0.98 \cdot 0.005}{0.98 \cdot 0.005 + 0.03 \cdot 0.995} = \frac{0.0049}{0.0049 + 0.02985} = \frac{0.0049}{0.03475} \approx 0.141$.
2. Khi biết $D$, hai kết quả độc lập, nên $\mathbb{P}(T_1 \cap T_2 \mid D) = 0.98^2$, và tương tự $\mathbb{P}(T_1 \cap T_2 \mid D^c) = 0.03^2$. Khi đó
$$\mathbb{P}(D \mid T_1 \cap T_2) = \frac{0.98^2 \cdot 0.005}{0.98^2 \cdot 0.005 + 0.03^2 \cdot 0.995} = \frac{0.004802}{0.004802 + 0.0008955} \approx 0.843.$$
3. Dùng $\mathbb{P}(\cdot \mid T_1)$ làm độ đo xác suất mới (@thm:conditional-is-probability). Trong độ đo này, $D$ có xác suất $0.141$, và khi biết $D$ hoặc $D^c$, xét nghiệm thứ hai hoạt động như trước. Công thức Bayes với xác suất tiên nghiệm $0.0049/0.03475$ cho $\frac{0.98 \cdot 0.0049}{0.98 \cdot 0.0049 + 0.03 \cdot 0.02985}$, cũng là số $0.843$.
:::

::: solution exr:cp-gambler
1. Gọi $H_n$ là biến cố “lần tung thứ $n$ ra mặt ngửa”, và $C = H_1 \cap \dots \cap H_4$. Theo @prop:cp-independent-complements, các biến cố $H_1, \dots, H_4, H_5^c$ độc lập toàn phần, nên $\mathbb{P}(C \cap H_5^c) = \mathbb{P}(C) \, \mathbb{P}(H_5^c)$. Chia cho $\mathbb{P}(C)$: đáp số là $\mathbb{P}(H_5^c) = 1/2$.
2. Phần bù là “năm mặt ngửa”, có xác suất $1/32$, nên đáp số là $31/32$.
3. Anh ta đã tính xác suất có một mặt sấp trong năm lần tung, nhìn từ thời điểm trước lần tung đầu tiên. Còn câu anh ta hỏi là về lần tung thứ năm sau bốn mặt ngửa. Bốn mặt ngửa đã xảy ra rồi, và chúng không làm thay đổi đồng xu.
:::

::: solution exr:cp-alternate
1. Mỗi vòng gồm lần gieo của Ann rồi đến lần gieo của Ben. Ann thắng ở vòng thứ nhất với xác suất $1/6$, và trò chơi sang vòng tiếp theo với xác suất $\frac{5}{6} \cdot \frac{2}{3} = \frac{5}{9}$. Các vòng độc lập, nên
$$\mathbb{P}(\text{Ann thắng}) = \sum_{j=0}^{\infty} \left(\frac{5}{9}\right)^j \frac{1}{6} = \frac{1/6}{1 - 5/9} = \frac{3}{8}.$$
2. Ben phải gieo trượt lần đầu, với xác suất $2/3$, và sau đó trò chơi chính là trò chơi của phần 1. Vậy Ann thắng với xác suất $\frac{2}{3} \cdot \frac{3}{8} = \frac{1}{4}$.
3. Trò chơi kéo dài hơn $j$ vòng với xác suất $(5/9)^j$. Biến cố trò chơi không bao giờ kết thúc nằm trong mỗi biến cố đó, nên xác suất của nó không vượt quá $(5/9)^j$ với mọi $j$, và do đó bằng $0$.
:::

::: solution exr:cp-three-cards
Có sáu mặt thẻ, và mỗi mặt là mặt bạn nhìn thấy với xác suất $1/6$. Ba trong sáu mặt màu đỏ: hai mặt của thẻ đỏ và một mặt của thẻ hai màu. Biết rằng bạn thấy một mặt đỏ, ba mặt này đồng khả năng, và với hai trong số đó, mặt kia màu đỏ. Vậy đáp số là $2/3$. Đáp số $1/2$ đến từ lập luận “thẻ đó là thẻ đỏ hoặc thẻ hai màu, nên mỗi thẻ có xác suất $1/2$”. Lập luận này quên rằng thẻ đỏ cho thấy màu đỏ với xác suất 1, còn thẻ hai màu chỉ với xác suất $1/2$. Theo công thức Bayes, $\mathbb{P}(\text{thẻ đỏ} \mid \text{mặt đỏ}) = \frac{1 \cdot \frac{1}{3}}{1 \cdot \frac{1}{3} + \frac{1}{2} \cdot \frac{1}{3} + 0 \cdot \frac{1}{3}} = \frac{2}{3}$.
:::

::: solution exr:cp-birthdays
1. Gọi $A_k$ là biến cố “người thứ $k$ có ngày sinh khác với ngày sinh của những người $1, \dots, k - 1$”. Khi biết $A_1 \cap \dots \cap A_k$, $k$ ngày sinh đầu tiên là $k$ ngày khác nhau, và người thứ $k + 1$ tránh được các ngày đó với xác suất $1 - k/365$. Quy tắc nhân cho ra tích cần tìm.
2. Tích xấp xỉ $0.524$ với $n = 22$ và xấp xỉ $0.493$ với $n = 23$. Vậy $n = 23$ là số nhỏ nhất sao cho xác suất có hai người trùng ngày sinh lớn hơn $1/2$.
3. Mỗi thừa số không vượt quá $e^{-k/365}$, nên tích không vượt quá $e^{-(1 + 2 + \dots + (n-1))/365} = e^{-n(n-1)/730}$.
:::

::: solution exr:cp-bayes-lean
Trong Mathlib, `cond_eq_inv_mul_cond_mul hms hmt μ` chứng minh `μ[t | s] = (μ s)⁻¹ * μ[s | t] * μ t`. Ở đây $t$ là $A$ và $s$ là $B$, nên chứng minh tính đo được của $B$ đứng trước:

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
    (A B : Set Ω) (hA : MeasurableSet A) (hB : MeasurableSet B) :
    μ[A | B] = (μ B)⁻¹ * μ[B | A] * μ A := by
  exact cond_eq_inv_mul_cond_mul hB hA μ
```

Phát biểu này giữ $\mu(B)$ ở mẫu số. @thm:bayes đi thêm một bước: nó viết $\mathbb{P}(B)$ theo công thức xác suất toàn phần, dưới dạng $\mathbb{P}(B \mid A) \, \mathbb{P}(A) + \mathbb{P}(B \mid A^c) \, \mathbb{P}(A^c)$. Phát biểu Lean cũng không cần giả thiết $\mu(B) > 0$: khi $\mu(B) = 0$, độ đo có điều kiện là độ đo không, và cả hai vế đều bằng $0$.
:::

::: solution exr:cp-secretary-sim
Chương trình dưới đây sinh một thứ tự ngẫu nhiên bằng gói Go `math/rand/v2` rồi áp dụng quy tắc. Hạng $n - 1$ ứng với ứng viên giỏi nhất. Hàm trả về tỉ lệ các thứ tự mà ở đó quy tắc nhận được ứng viên giỏi nhất.

```go file=examples/P1/secretary/secretary.go region=simulate
wins := 0
perm := make([]int, n)
for t := 0; t < trials; t++ {
    for i := range perm {
        perm[i] = i // the ranks 0, ..., n-1; n-1 is the best candidate
    }
    rng.Shuffle(n, func(i, j int) { perm[i], perm[j] = perm[j], perm[i] })
    best := -1 // the best rank among the first r candidates
    for i := 0; i < r; i++ {
        best = max(best, perm[i])
    }
    for i := r; i < n; i++ {
        if perm[i] > best { // the first candidate better than each earlier one
            if perm[i] == n-1 {
                wins++
            }
            break
        }
    }
}
return float64(wins) / float64(trials)
```

Với $n = 100$ và $10^6$ thứ tự cho mỗi $r$, các ước lượng với $r = 10, 20, \dots, 90$ xấp xỉ $0.23$, $0.33$, $0.36$, $0.37$, $0.35$, $0.31$, $0.25$, $0.18$ và $0.10$. Giá trị tốt nhất trong số này là $r = 40$, gần $r = 37$. Công thức chính xác của @exr:cp-secretary cho $P_{100}(37) \approx 0.3710$, giá trị lớn nhất trên mọi $r$, và $P_{100}(40) \approx 0.3695$. Với $10^6$ thứ tự, sai số của một ước lượng vào khoảng $0.0005$, nên mô phỏng không phân biệt được $r = 36$, $37$ và $38$: các giá trị chính xác của chúng chênh nhau chưa đến $0.0003$.
:::

::: hint exr:cp-blocks
1. Lấy hữu hạn chỉ số $k_1 < \dots < k_m$. Giao $F_{k_1} \cap \dots \cap F_{k_m}$ là giao của các $E_i$ với $i$ chạy trên hợp của các tập $I_{k_j}$. Hợp này là hợp rời nhau, nên quy tắc tích cho các $E_i$ tách thành một tích cho mỗi $k_j$, và mỗi tích đó bằng $\mathbb{P}(F_{k_j})$.
2. Theo mô hình, các biến cố $\{\text{lần gõ } i = c\}$ với các lần gõ khác nhau độc lập toàn phần. Mỗi $A_k$ là $F_k$ với khối $I_k = \{4k - 3, \dots, 4k\}$.
3. Tung hai đồng xu cân đối, gọi $E_i$ là biến cố “đồng xu $i$ ra mặt ngửa”, và lấy $I_1 = \{1\}$ và $I_2 = \{1, 2\}$. Khi đó $F_2 \subseteq F_1$, và $\mathbb{P}(F_1 \cap F_2) = 1/4 \ne 1/8$.
:::

::: hint exr:cp-runs
1. Cắt dãy lần tung thành các khối rời nhau gồm 10 lần tung. Theo @exr:cp-blocks, các biến cố “khối thứ $k$ toàn mặt ngửa” độc lập toàn phần, mỗi biến cố có xác suất $2^{-10}$, và tổng của chúng là vô hạn.
2. $\mathbb{P}(B_n) = 2^{-n}$, một chuỗi hình học hội tụ. Hãy dùng bổ đề thứ nhất. Không cần tính độc lập.
3. Có. Các khối rời nhau, vì $n^2 + \log_2 n < (n + 1)^2$. Ngoài ra $\mathbb{P}(C_n) = 2^{-\lfloor \log_2 n \rfloor} \ge 1/n$, nên tổng phân kỳ khi so sánh với chuỗi điều hòa.
:::

::: hint exr:cp-triple-product
1. Thử $A = \{1, 2, 3, 4\}$, $B = \{1, 2, 3, 5\}$ và $C = \{1, 6, 7, 8\}$.
2. Với chiều “nếu”, cố định một họ con, rồi lấy tổng quy tắc tích theo các cách chọn $A_i$ hoặc $A_i^c$ cho các chỉ số nằm ngoài họ con đó. Mỗi tổng các tích như vậy phân tích được thành tích, và mỗi thừa số $\mathbb{P}(A_i) + \mathbb{P}(A_i^c)$ bằng 1. Với chiều “chỉ khi”, hãy dùng @prop:cp-independent-complements.
:::

::: hint exr:cp-conditional-independence
1. Theo công thức xác suất toàn phần, $\mathbb{P}(H_1) = \mathbb{P}(H_2) = (p + q)/2$ và $\mathbb{P}(H_1 \cap H_2) = (p^2 + q^2)/2$.
2. $\frac{p^2 + q^2}{2} - \left(\frac{p + q}{2}\right)^2 = \left(\frac{p - q}{2}\right)^2$.
3. $\mathbb{P}(H_2 \mid H_1) = 0.53/0.7 \approx 0.757$, lớn hơn $0.7$. Một mặt ngửa là bằng chứng nghiêng về đồng xu ra mặt ngửa nhiều hơn.
:::

::: hint exr:cp-limsup-bounds
1. $\omega$ nằm trong $\bigcap_{k \ge n} A_k$ khi nó nằm trong mọi $A_k$ kể từ $n$ trở đi. Với phần bù, hãy dùng các luật De Morgan hai lần.
2. $\bigcap_{k \ge n} A_k \subseteq A_n$, và các tập $\bigcap_{k \ge n} A_k$ tăng tới $\liminf A_n$. Dùng tính liên tục từ dưới cho bất đẳng thức thứ nhất, và chuyển sang phần bù cho bất đẳng thức cuối.
3. Với $U$ đều trên $[0, 1]$, đặt $A_n = \{U \le 1/2\}$ với $n$ chẵn và $A_n = \{U \ge 1/4\}$ với $n$ lẻ. Bốn số khi đó là $1/4$, $1/2$, $3/4$ và $1$.
:::

::: hint exr:cp-secretary
1. Quy tắc nhận ứng viên đầu tiên sau vị trí $r$ giỏi hơn mọi ứng viên trước đó. Nếu ứng viên giỏi nhất ở vị trí $i > r$, quy tắc chỉ đi đến vị trí $i$ khi không có ứng viên nào ở các vị trí $r + 1$ đến $i - 1$ giỏi hơn mọi người đứng trước. Điều này đúng khi và chỉ khi người giỏi nhất trong $i - 1$ người đầu tiên nằm trong $r$ người đầu tiên.
2. Ứng viên giỏi nhất ở vị trí $i$ với xác suất $1/n$. Khi biết điều này, người giỏi nhất trong $i - 1$ người đầu tiên ở mỗi vị trí trong $i - 1$ vị trí đó với cùng một xác suất, nên người đó nằm trong $r$ người đầu tiên với xác suất $r/(i-1)$.
3. $P_4(1) = \frac{1}{4}(1 + \frac{1}{2} + \frac{1}{3}) = \frac{11}{24}$, $P_4(2) = \frac{10}{24}$, $P_4(3) = \frac{6}{24}$, và quy tắc với $r = 0$ thắng với xác suất $\frac{6}{24}$.
4. Tổng $\sum_{i=r+1}^{n} \frac{1}{i-1}$ là một tổng Riemann của $\int_{x}^{1} \frac{dt}{t} = -\ln x$. Đạo hàm của $-x \ln x$ là $-\ln x - 1$, bằng không tại $x = 1/e$, và giá trị tại đó là $1/e$.
5. Bài tổng quan của Ferguson [@ferguson1989] trình bày lập luận này bằng quy nạp lùi.
:::
