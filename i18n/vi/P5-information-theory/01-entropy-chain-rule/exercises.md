---
title: "Bài tập"
source: content/P5-information-theory/01-entropy-chain-rule/exercises.md
source_hash: "2623d262"
translator: agent
reviewed_by: ""
---

::: exercise exr:entr-loaded-die {level=1}
Một con xúc xắc lệch ra mặt 6 với xác suất $\frac12$, và ra mỗi mặt khác với xác suất $\frac1{10}$. Tính entropy của con xúc xắc này, trước hết theo định nghĩa rồi bằng quy tắc nhóm. Entropy này nhỏ hơn $\log 6$ bao nhiêu?
:::

::: exercise exr:entr-heads {level=1}
Gọi $K$ là số mặt ngửa trong hai lần tung một đồng xu cân đối. Tính $H(K)$. Làm tương tự với ba lần tung. Giải thích vì sao các kết quả nhỏ hơn 2 và 3.
:::

::: exercise exr:entr-function-equality {level=1}
Cho $X$ có phân phối đều trên $\{-2, -1, 0, 1, 2\}$. Tính $H(X^3)$, $H(X^2)$ và $H(X \mid X^2)$. Sau đó mô tả mọi phân phối trên tập này thỏa mãn $H(X^2) = H(X)$.
:::

::: exercise exr:entr-sum-pair {level=1}
Cho $X$ và $Y$ độc lập, nhận giá trị trong các tập hữu hạn gồm các số. Chỉ ra rằng $H(X, X + Y) = H(X) + H(Y)$. Với hai con xúc xắc cân đối, hãy suy ra giá trị của $H(X \mid X + Y)$.
:::

::: exercise exr:entr-submodular {level=2}
Dùng quy tắc dây chuyền, chứng minh rằng $H(X, Y, Z) + H(Y) \le H(X, Y) + H(Y, Z)$. Khi nào dấu bằng xảy ra?
:::

::: exercise exr:entr-twelve-coins {level=2}
Một trong mười hai đồng xu là giả, và đồng xu giả nhẹ hơn hoặc nặng hơn các đồng xu khác. Một cái cân so sánh hai nhóm đồng xu. Kết quả của cân là “bên trái nặng hơn”, “bên phải nặng hơn” hoặc “bằng nhau”. Ta không biết độ chênh lệch khối lượng, và độ chênh lệch này có thể nhỏ tùy ý. Một phương pháp phải nêu tên đồng xu giả và nói đồng xu đó nhẹ hay nặng.

1. Cả 24 trường hợp có xác suất bằng nhau. Chỉ ra rằng hai lần cân không bao giờ đủ.
2. Có một phương pháp mà ba lần cân là đủ. Chỉ ra rằng lần cân đầu tiên của một phương pháp như vậy phải so sánh bốn đồng xu với bốn đồng xu.
3. Tìm một phương pháp với ba lần cân được cố định từ trước.
:::

::: exercise exr:entr-given-mean {level=2}
Cho $X$ nhận giá trị trong $\{0, 1, 2, \ldots\}$ và có trung bình $\mu > 0$. Chỉ ra rằng $H(X) \le (\mu + 1) \log (\mu + 1) - \mu \log \mu$, và tìm phân phối duy nhất làm cho dấu bằng xảy ra.
:::

::: exercise exr:entr-sum {level=2}
Cho $X$ và $Y$ độc lập, nhận giá trị trong các tập hữu hạn gồm các số. Chứng minh rằng $H(X + Y) \ge \max(H(X), H(Y))$. Nêu một cặp không độc lập có $H(X) = H(Y) = 1$ và $H(X + Y) = 0$.
:::

::: exercise exr:entr-determined {level=2}
Cho $X$, $Y$ và $Z$ chỉ nhận hữu hạn giá trị.

1. Chỉ ra rằng $H(Y \mid X) = 0$ khi và chỉ khi có một hàm $f$ với $\mathbb{P}(Y = f(X)) = 1$.
2. Chứng minh rằng $H(X \mid Z) \le H(X \mid Y) + H(Y \mid Z)$.
3. Phần 1 và phần 2 nói gì nếu $H(X \mid Y) = H(Y \mid Z) = 0$?
:::

::: exercise exr:entr-transpositions {level=2}
Một bộ bài có $n \ge 2$ lá. Trong một bước, ta chọn một cặp vị trí trong $\binom n2$ cặp với xác suất bằng nhau, và đổi chỗ hai lá bài ở hai vị trí này. Các bước độc lập với nhau. Gọi $\Pi_t$ là thứ tự của bộ bài sau $t$ bước, xuất phát từ một thứ tự ban đầu cố định.

1. Chỉ ra rằng $H(\Pi_t) \le t \log \binom n2$, và $H(\Pi_t) \le \log (n!/2)$ với mỗi $t \ge 1$.
2. Với $n = 52$, cần ít nhất bao nhiêu bước để $H(\Pi_t)$ có thể lớn hơn $\log(n!/2) - 1$?
3. Bây giờ, với $i = 1, 2, \ldots, n - 1$, ta đổi chỗ lá bài ở vị trí $i$ với lá bài ở một vị trí ngẫu nhiên có phân phối đều trong $\{i, \ldots, n\}$, độc lập với các lựa chọn trước đó. Chỉ ra rằng thứ tự cuối cùng có phân phối đều, và so sánh entropy của các lựa chọn với $\log n!$.
:::

::: exercise exr:entr-doubly-stochastic {level=2}
Cho $M$ là một ma trận ngẫu nhiên kép trên tập hữu hạn $\mathcal{X}$, và cho $p$ là một phân phối trên $\mathcal{X}$.

1. Chứng minh rằng $H(pM) \ge H(p)$.
2. Giả sử $H(pM) = H(p)$ với mỗi phân phối $p$. Chỉ ra rằng $M$ có đúng một phần tử bằng 1 trong mỗi hàng và trong mỗi cột.
:::

::: exercise exr:entr-largest-atom {level=2}
Cho $X$ nhận giá trị trong một bảng chữ cái hữu hạn, và gọi $P = \max_x p(x)$ là xác suất lớn nhất để đoán đúng $X$.

1. Chứng minh rằng $H(X) \ge \log(1/P)$, và tìm các trường hợp xảy ra dấu bằng.
2. Vậy cách đoán tốt nhất đúng với xác suất ít nhất là $2^{-H(X)}$. Chỉ ra rằng xác suất này có thể lớn hơn nhiều: với mỗi số $B$, tìm một phân phối có $P = \frac12$ và $H(X) \ge B$.
:::

::: exercise exr:entr-log-moment {level=3}
Cho $X$ nhận giá trị trong $\{1, 2, 3, \ldots\}$ và có phân phối $p$.

1. Chỉ ra rằng $H(X) \le 1 + 2 \, \mathbb{E}[\log X]$. Vậy entropy hữu hạn nếu $\mathbb{E}[\log X]$ hữu hạn.
2. Tìm một phân phối có $H(X) = \infty$ và $\mathbb{E}[(\log X)^s] < \infty$ với mỗi $s$ thỏa mãn $0 < s < 1$.
3. Cho $p(1) \ge p(2) \ge \cdots$. Chỉ ra rằng $\mathbb{E}[\log X] \le H(X)$. Dùng một ví dụ để chỉ ra rằng điều kiện đặt trên $p$ là cần thiết.
:::

::: exercise exr:entr-two-letters {level=3}
Cho $F$ gán một số thực cho mỗi danh sách $(p_1, \ldots, p_m)$, $m \ge 2$, gồm các số $p_i \ge 0$ có tổng bằng 1. Giả sử: giá trị của $F$ không phụ thuộc vào thứ tự của danh sách; $F(t, 1 - t)$ là một hàm liên tục của $t \in [0, 1]$; $F(\frac12, \frac12) = 1$; và với $m \ge 3$ và $s = p_1 + p_2 > 0$,
$$ F(p_1, p_2, p_3, \ldots, p_m) = F(s, p_3, \ldots, p_m) + s \, F\Big( \frac{p_1}s, \frac{p_2}s \Big) . $$
Ta không đòi hỏi rằng $F$ tăng theo số chữ cái trên các phân phối đều. Chứng minh rằng $F = H$ trong năm bước. Gọi $A(m)$ là giá trị tại phân phối đều trên $m$ chữ cái, với $A(1) = 0$.

1. Chỉ ra rằng $F(1, 0) = 0$, rằng có thể bỏ các chữ cái có xác suất 0, và rằng quy tắc nhóm đúng với mỗi cách chia thành các nhóm. Suy ra $A(mn) = A(m) + A(n)$.
2. Đặt $\delta_n = F(\frac1n, 1 - \frac1n)$. Chỉ ra rằng $n A(n) = \sum_{k=2}^n k \delta_k$, và suy ra rằng $A(n) - A(n - 1) \to 0$.
3. Đặt $g(n) = A(n) - \log n$. Chỉ ra rằng $g(n)/\log n \to 0$. *Gợi ý:* so sánh $g(n)$ với $g(\lfloor n/2 \rfloor)$.
4. Suy ra $A(n) = \log n$ với mỗi $n$.
5. Hoàn thành chứng minh.
:::

::: exercise exr:entr-optimal-tree {level=3}
Cho một cây tạo ra phân phối $p$, và gọi $c_k(x)$ là số lá của cây mang chữ cái $x$ ở độ sâu $k$.

1. Chỉ ra rằng chữ cái $x$ đóng góp $\sum_{j \ge 0} t_j(x)$ vào số lần tung trung bình, trong đó $t_j(x) = \sum_{k > j} c_k(x) 2^{-k}$.
2. Chỉ ra rằng $t_j(x) \ge p(x) - 2^{-j} \lfloor 2^j p(x) \rfloor$, và dấu bằng xảy ra với cây của các chữ số.
3. Suy ra rằng không có cây nào cho $p$ có số lần tung trung bình nhỏ hơn cây của các chữ số. Nếu trung bình của cây này hữu hạn, thì những cây nào đạt được trung bình đó?
:::

::: exercise exr:entr-unknown-bias {level=4 source=elias1972}
Một đồng xu ra mặt ngửa với xác suất $p$ chưa biết, trong đó $0 < p < 1$, và các lần tung độc lập. Mọi phương pháp dưới đây phải dùng được với mỗi $p$ mà không cần thay đổi gì.

1. (John von Neumann [@vonneumann1951]) Tung hai lần. Nếu ra ngửa rồi sấp thì viết 0, nếu ra sấp rồi ngửa thì viết 1, còn trong các trường hợp khác thì lại tung hai lần nữa. Chỉ ra rằng chữ cái nhận được là một bit cân đối, và số lần tung trung bình là $\frac1{p(1-p)}$.
2. Cho $n \ge 2$. Mô tả một phương pháp kết thúc với xác suất 1 và cho một chữ cái có phân phối đều trên một bảng chữ cái có $n$ chữ cái.
3. Tung $N$ lần, và gọi $K$ là số mặt ngửa. Khi biết $K = k$, tất cả $\binom Nk$ từ có xác suất bằng nhau. Viết $\binom Nk$ thành tổng các lũy thừa khác nhau của 2, chia các từ thành các khối có số phần tử là các lũy thừa đó, và viết ra $j$ bit nếu từ nằm trong khối có $2^j$ phần tử. Chỉ ra rằng khi biết số bit $J$, các bit là cân đối và độc lập.
4. Chứng minh rằng $N h(p) - \log (N + 1) - 2 \le \mathbb{E}[J] \le N h(p)$. Vậy phương pháp này thu được gần $h(p)$ bit cân đối từ mỗi lần tung khi $N$ lớn. *Gợi ý:* entropy của $J$ khi biết $K = k$ không vượt quá 2, và $H(K) \le \log(N + 1)$.
:::

::: exercise exr:entr-text {level=2 compute=true}
Tệp `examples/P5/entropy/entropy.go` chứa Diễn văn Gettysburg, một văn bản tiếng Anh thuộc phạm vi công cộng. Chỉ đếm các chữ cái của văn bản, không phân biệt chữ hoa và chữ thường. Gọi $p$ là phân phối gồm 26 tần suất trong toàn văn bản.

1. Tính $H(p)$. Sau đó tính entropy của các tần suất trong 25, 100 và 400 chữ cái đầu tiên.
2. Lấy ngẫu nhiên $n$ chữ cái độc lập theo $p$, và tính entropy của các tần suất của chúng. Lặp lại việc này nhiều lần với $n = 25$, 100, 400 và 1600. Sai số trung bình là bao nhiêu?
3. Chứng minh rằng trung bình của ước lượng này không vượt quá $H(p)$, với mỗi phân phối $p$ và mỗi $n$.
:::

::: exercise exr:entr-lean-bound {level=2 lean=true}
Chứng minh trong Lean cận trên của @thm:entr-bounds với lôgarit tự nhiên. Các tên hữu ích là `Real.log_le_sub_one_of_pos` và `Finset.sum_le_sum`. Hàm `Real.negMulLog` là $-x \ln x$.

```lean
example (n : ℕ) (p : Fin n → ℝ) (h0 : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    ∑ i, Real.negMulLog (p i) ≤ Real.log n := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Dùng tám con ngựa để giải thích vì sao một con ngựa có xác suất thắng lớn nên có một danh sách câu hỏi ngắn. Sau đó để bạn ấy tìm một cuộc đua mà phương pháp A là phương pháp tốt nhất.
- **Thảo luận.** Một bản tin dài nhưng chỉ nói điều mà mọi người đều chờ đợi. Một thông điệp gồm một từ có thể thay đổi cuộc đời bạn. Trong hai thứ đó, thứ nào có entropy lớn hơn, và entropy bỏ qua điều gì?
- **Dự án.** Chơi trò hai mươi câu hỏi với mười người bạn, và ghi lại số lần mỗi đồ vật được chọn. Ước lượng entropy của lựa chọn. Theo @exr:entr-text, ước lượng của bạn quá nhỏ hay quá lớn?
