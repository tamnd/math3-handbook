---
title: Bài tập
source: content/D1-discrete-mathematics/15-probability/exercises.md
source_hash: "cc3c9436"
translator: agent
reviewed_by: ""
---

::: exercise exr:dp-counting {level=1}
Tìm mỗi xác suất sau bằng cách đếm trong một không gian đều. Hãy nói rõ các kết cục là gì.

1. Ba con xúc xắc cân đối ra ba số khác nhau.
2. Một tay bài 5 lá từ bộ bài 52 lá có đúng hai lá át.
3. Một từ ngẫu nhiên độ dài 6 trên $\{a, b, c\}$ dùng mỗi chữ cái hai lần.
4. Một hoán vị ngẫu nhiên của $1, \dots, 10$ đặt 1 trước 2.
:::

::: exercise exr:dp-dice-events {level=1}
Gieo hai con xúc xắc cân đối. Gọi $A$ là “xúc xắc đỏ ra số chẵn”, $B$ là “tổng là số chẵn” và $C$ là “tổng ít nhất bằng 10”.

1. Tìm $\mathbb{P}(A)$, $\mathbb{P}(B)$, $\mathbb{P}(C)$, $\mathbb{P}(C \mid A)$ và $\mathbb{P}(A \mid C)$.
2. Những cặp nào trong các cặp $A, B$ và $A, C$ và $B, C$ là độc lập?
3. Gọi $D$ là “xúc xắc xanh ra số chẵn”. $A$, $B$ và $D$ có độc lập từng đôi không? Chúng có độc lập không?
:::

::: exercise exr:dp-expectation-small {level=1}
1. Tung một đồng xu cân đối cho đến khi nó ra mặt ngửa hoặc cho đến khi đã tung 3 lần. Tìm phân phối và trung bình của số lần tung.
2. Gọi $M$ là số lớn hơn trong hai số trên hai con xúc xắc cân đối. Tìm $\mathbb{P}(M \le k)$ với $k = 1, \dots, 6$, rồi tìm $\mathbb{E}[M]$ bằng @prop:dp-tail-sum.
3. Tìm phương sai của tổng hai con xúc xắc cân đối.
:::

::: exercise exr:dp-binomial-small {level=1}
Một bài kiểm tra trắc nghiệm có 10 câu hỏi, mỗi câu có 4 đáp án trong đó có một đáp án đúng. Một học sinh đoán ngẫu nhiên mỗi câu trả lời.

1. Tìm xác suất có ít nhất 8 câu trả lời đúng.
2. Tìm trung bình và phương sai của số câu trả lời đúng.
3. Dùng bất đẳng thức Chebyshev để chặn xác suất có ít nhất 8 câu trả lời đúng, và so sánh với phần 1.
:::

::: exercise exr:dp-bayes-tests {level=2}
Trong @ex:dp-test, một người có kết quả dương tính làm xét nghiệm lần thứ hai, và hai kết quả độc lập với nhau khi biết tình trạng sức khỏe.

1. Tìm xác suất người đó bị bệnh, khi biết hai kết quả dương tính.
2. Hãy chỉ ra rằng xác suất bị bệnh sau kết quả dương tính đầu tiên là “tiên nghiệm” đúng cho lần xét nghiệm thứ hai: công thức Bayes với $\mathbb{P}(I \mid T) \approx 0.161$ thay cho $0.01$ cho câu trả lời của phần 1.
3. Cần bao nhiêu kết quả dương tính liên tiếp để xác suất bị bệnh vượt $0.99$?
:::

::: exercise exr:dp-monty-random {level=2}
Thay đổi trò chơi Monty Hall: người dẫn chương trình không biết xe ở đâu. Ông ấy mở ngẫu nhiên một trong hai cửa mà bạn không chọn, mỗi cửa với xác suất $1/2$. Biết rằng ông ấy mở một cửa có dê, tìm xác suất đổi cửa thì thắng. Giải thích sự khác biệt so với @fig:monty-hall.
:::

::: exercise exr:dp-fixed-points {level=2}
Một hoán vị $\sigma$ của $\{1, \dots, n\}$ được chọn ngẫu nhiên đều. Một điểm bất động là một $i$ với $\sigma(i) = i$.

1. Chứng minh rằng số điểm bất động kỳ vọng bằng 1 với mọi $n \ge 1$.
2. Chứng minh rằng phương sai của nó bằng 1 với $n \ge 2$. (Gợi ý: viết bình phương của một tổng các biến chỉ thị thành một tổng kép.)
3. Dùng bất đẳng thức Chebyshev để chỉ ra rằng xác suất có ít nhất 4 điểm bất động không quá $1/9$.
4. Theo @prop:ie-derangement-limit, xác suất không có điểm bất động nào tiến tới $1/e \approx 0.368$. Điều này có phù hợp với các phần 1 và 2 không?
:::

::: exercise exr:dp-chebyshev-dice {level=2}
Gọi $S$ là tổng của 100 con xúc xắc cân đối.

1. Tìm $\mathbb{E}[S]$ và $\operatorname{Var}(S)$.
2. Dùng bất đẳng thức Chebyshev để chặn $\mathbb{P}(\lvert S - 350 \rvert \ge 50)$.
3. Hãy chỉ ra rằng với $n$ con xúc xắc, xác suất để trung bình $S/n$ khác $7/2$ ít nhất $\varepsilon$ không quá $35/(12 n \varepsilon^2)$.
:::

::: exercise exr:dp-simulate {level=2 compute=true}
Dùng `examples/D1/simulate`, hoặc tự viết chương trình với một bộ sinh có hạt giống.

1. Ước lượng xác suất có một cặp trùng ngày sinh với $n = 10, 20, 23, 30, 40, 50$ người, mỗi trường hợp $T = 100\,000$ lần chạy, và so sánh với @eq:dp-birthday.
2. Ước lượng $\mathbb{E}[T]$ cho bài toán người sưu tầm phiếu với $n = 10, 50, 100$, và so sánh với $n H_n$.
3. Theo @eq:dp-simulation-error, bạn dự kiến sai số trong phần 1 lớn cỡ nào? Các ước lượng của bạn có khớp không?
:::

::: exercise exr:dp-lean-linearity {level=2 lean=true}
Mô hình hóa một không gian xác suất hữu hạn trong Lean bằng một kiểu `Ω` với `[Fintype Ω]` và một hàm trọng số `p : Ω → ℚ`, và định nghĩa

```lean
def expect {Ω : Type} [Fintype Ω] (p : Ω → ℚ) (X : Ω → ℚ) : ℚ := ∑ ω, p ω * X ω
```

1. Chứng minh `expect p (X + Y) = expect p X + expect p Y`. (Dùng `Finset.sum_add_distrib` và `mul_add`.)
2. Chứng minh `expect p (fun ω => c * X ω) = c * expect p X`. (Dùng `Finset.mul_sum`.)
3. Với `A : Finset Ω`, chứng minh rằng kỳ vọng của biến chỉ thị `fun ω => if ω ∈ A then 1 else 0` là `∑ ω ∈ A, p ω`.
4. Chứng minh nào trong ba chứng minh dùng các điều kiện $p \ge 0$ và $\sum p = 1$?
:::

::: lean exr:dp-lean-linearity
:::

::: exercise exr:dp-coupon-tail {level=3}
Trong bài toán người sưu tầm phiếu với $n$ loại, đặt $t = \lceil n \ln n + c n \rceil$ với một số $c > 0$.

1. Hãy chỉ ra rằng xác suất loại $i$ còn thiếu sau $t$ hộp là $(1 - 1/n)^t \le e^{-t/n}$.
2. Dùng cận hợp để chỉ ra rằng xác suất có một loại nào đó còn thiếu sau $t$ hộp không quá $e^{-c}$.
3. Với $n = 100$, bao nhiêu hộp làm cho xác suất còn thiếu một loại không quá $0.01$? So sánh với $\mathbb{E}[T] = 100 H_{100} \approx 519$.
:::

::: exercise exr:dp-cut-greedy {level=3}
1. Bắt đầu với một tập $S$ bất kỳ gồm các đỉnh của một đồ thị $G$. Chừng nào còn một đỉnh có nhiều láng giềng ở phía của chính nó hơn ở phía bên kia, hãy chuyển nó sang phía bên kia. Chứng minh rằng quá trình này dừng, và nó kết thúc với một lát cắt chứa ít nhất một nửa số cạnh.
2. Suy ra rằng mọi đồ thị đều có một đồ thị con hai phía chứa ít nhất một nửa số cạnh của nó.
3. Chứng minh rằng $K_{2k}$ có một lát cắt với $k^2$ cạnh, và $k^2 / \binom{2k}{2} \to 1/2$. Vậy hằng số $1/2$ trong @prop:large-cut không thể cải thiện được.
:::

::: exercise exr:dp-independent-order {level=3}
Cho $G$ là một đồ thị trên $n$ đỉnh với các bậc $d(v)$. Sắp thứ tự các đỉnh một cách ngẫu nhiên đều, và gọi $I$ là tập các đỉnh đứng trước tất cả các láng giềng của chúng.

1. Chứng minh rằng $I$ là một tập độc lập.
2. Chứng minh rằng $\mathbb{P}(v \in I) = 1/(d(v) + 1)$, và suy ra rằng $G$ có một tập độc lập với ít nhất $\sum_v 1/(d(v) + 1)$ đỉnh.
3. Suy ra rằng một đồ thị có $n$ đỉnh và bậc trung bình $d$ có một tập độc lập với ít nhất $n/(d + 1)$ đỉnh. (Dùng $\sum_v 1/(d(v) + 1) \ge n^2 / \sum_v (d(v) + 1)$, một bất đẳng thức của Cauchy và Schwarz.)
:::

::: exercise exr:dp-quicksort {level=4}
Quicksort ngẫu nhiên sắp xếp $n$ số khác nhau $z_1 < z_2 < \dots < z_n$, cho theo thứ tự bất kỳ. Nó chọn một chốt ngẫu nhiên đều từ danh sách của nó, so sánh chốt với từng phần tử khác, rồi sắp xếp các phần tử nhỏ hơn và các phần tử lớn hơn theo cùng cách đó, với các chốt ngẫu nhiên mới. Gọi $C$ là số phép so sánh.

1. Giải thích vì sao $z_i$ và $z_j$, với $i < j$, được so sánh nhiều nhất một lần, và vì sao chúng được so sánh đúng khi chốt đầu tiên lấy từ $\{z_i, z_{i+1}, \dots, z_j\}$ là $z_i$ hoặc $z_j$.
2. Suy ra rằng $z_i$ và $z_j$ được so sánh với xác suất $2/(j - i + 1)$.
3. Chứng minh rằng $\mathbb{E}[C] = 2(n + 1) H_n - 4n$, và kiểm tra điều này với $n = 2$ và $n = 3$.
4. Suy ra rằng $\mathbb{E}[C] = 2n \ln n + O(n)$, với các cận cho $H_n$ của Chương 16, và so sánh với mô phỏng `QuickCompares` trong `examples/D1/simulate`.
:::

## Cùng trao đổi

- Một xét nghiệm có độ chính xác 95 phần trăm có thể cho một kết quả dương tính mà chỉ một trong sáu lần là có bệnh thật (@ex:dp-test). Hãy thảo luận xem một bác sĩ nên giải thích kết quả như vậy cho bệnh nhân thế nào, và bệnh nhân cần thêm thông tin gì.
- Phương pháp xác suất chứng minh rằng các đồ thị tốt tồn tại nhưng không chỉ ra một đồ thị nào. Hãy thảo luận xem một chứng minh tồn tại không kèm cách xây dựng có làm bạn thỏa mãn không, với @prop:dp-random-graph làm ví dụ.
- Một mô phỏng cho một con số có sai số, còn một công thức cho một con số chính xác. Hãy thảo luận khi nào mỗi cách hữu ích hơn, với bài toán ngày sinh và bài toán người sưu tầm phiếu làm ví dụ.
