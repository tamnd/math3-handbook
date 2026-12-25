---
title: Bài tập
source: content/P1-probability/05-discrete-distributions/exercises.md
source_hash: "e82d1a11"
translator: agent
reviewed_by: ""
---

::: exercise exr:dl-classic {level=1}
Gọi tên phân phối trong mỗi phần, rồi tính xác suất.

1. Ít nhất 2 mặt ngửa trong 6 lần tung một đồng xu cân đối.
2. Đúng 4 mặt sáu trong 10 lần gieo một con xúc xắc cân đối.
3. Mặt sáu đầu tiên xuất hiện ở lần gieo thứ tư của một con xúc xắc cân đối.
4. $X \ge 3$, trong đó $X$ là số bàn thắng trong một trận bóng đá, được mô hình hóa bằng $\operatorname{Poisson}(1.5)$.
:::

::: exercise exr:dl-lotto-prizes {level=1}
Trong kỳ xổ số của @ex:dl-lotto, một người chơi trúng giải khi đúng ít nhất 3 số.

1. Tìm xác suất đúng chính xác 4 số và đúng chính xác 5 số.
2. Tìm xác suất trúng giải.
3. Tìm kỳ vọng của số con số đúng, bằng @prop:dl-hypergeometric-mean-variance.
:::

::: exercise exr:dl-which-law {level=1}
Cho biết phân phối và các tham số của nó cho mỗi biến ngẫu nhiên, hoặc giải thích vì sao không phân phối nào trong sáu phân phối phù hợp.

1. Số lá đỏ trong 8 lá bài chia từ một bộ 52 lá.
2. Số lần tung một đồng xu cho đến mặt ngửa thứ năm.
3. Số người thuận tay trái trong 40 người chọn ngẫu nhiên từ một thành phố lớn, nơi 10% dân số thuận tay trái.
4. Số thiên thạch nặng hơn 1 kg rơi xuống một quốc gia trong một năm.
5. Số lần tung một đồng xu cho đến lần thứ hai xuất hiện hai mặt ngửa liên tiếp.
6. Hàm chỉ thị của biến cố một bóng đèn chọn ngẫu nhiên từ hộp của @ex:dl-lotto bị hỏng.
:::

::: exercise exr:dl-typos-book {level=1}
Một cuốn sách có 300 trang. Số lỗi in trên mỗi trang có phân phối $\operatorname{Poisson}(0.4)$, và các trang độc lập với nhau.

1. Tìm xác suất một trang không có lỗi in nào.
2. Tìm phân phối và kỳ vọng của số trang không có lỗi in nào.
3. Tìm xác suất một trang có ít nhất 2 lỗi in.
:::

::: exercise exr:dl-binomial-indicators {level=2}
Cho $X = I_1 + \cdots + I_n$ là số lần thành công trong $n$ phép thử độc lập, trong đó $I_i$ là hàm chỉ thị của biến cố thành công ở phép thử $i$, và $\mathbb{P}(I_i = 1) = p$.

1. Dùng @thm:linearity-expectation để chứng minh $\mathbb{E}[X] = np$.
2. Chứng minh rằng $\mathbb{E}[I_i I_j] = p^2$ với $i \ne j$ và $\mathbb{E}[I_i^2] = p$.
3. Khai triển $X^2$ và chứng minh $\operatorname{Var}(X) = np(1-p)$. So sánh với chứng minh của @thm:binomial-mean-variance.
:::

::: exercise exr:dl-memoryless-characterization {level=2}
Cho $N$ là một biến ngẫu nhiên nhận giá trị trong $\{1, 2, 3, \ldots\}$ với $\mathbb{P}(N > 1) < 1$. Giả sử $N$ không nhớ: $\mathbb{P}(N > m + n \mid N > m) = \mathbb{P}(N > n)$ với mọi $m, n \ge 0$ thỏa $\mathbb{P}(N > m) > 0$.

1. Đặt $q = \mathbb{P}(N > 1)$. Chứng minh rằng $\mathbb{P}(N > n) = q^n$ với mọi $n \ge 0$.
2. Kết luận rằng $N \sim \operatorname{Geom}(1 - q)$, với trường hợp $q = 0$ là $N = 1$.
3. Chứng minh rằng một biến nhận giá trị trong $\{0, 1, 2, \ldots\}$ với $\mathbb{P}(N = 0) > 0$ không thể có tính chất này, trừ khi nó là hằng số 0.
:::

::: exercise exr:dl-poisson-mode {level=2}
1. Cho $X \sim \operatorname{Bin}(n, p)$. Tính tỉ số $\mathbb{P}(X = k) / \mathbb{P}(X = k - 1)$, và dùng nó để chứng minh lại @prop:dl-binomial-mode.
2. Cho $X \sim \operatorname{Poisson}(\lambda)$. Tìm giá trị của $\lambda$ làm cho $\mathbb{P}(X = k)$ lớn nhất, với $k \ge 1$ cố định.
3. Một số đếm có phân phối $\operatorname{Poisson}(\lambda)$, và ta quan sát được giá trị 3. Giá trị $\lambda$ nào làm cho quan sát này có khả năng xảy ra cao nhất?
:::

::: exercise exr:dl-geometric-variance {level=2}
Cho $N \sim \operatorname{Geom}(p)$.

1. Tìm $\mathbb{E}[N(N-1)]$ bằng cách lấy đạo hàm hai lần chuỗi hình học, và suy ra $\operatorname{Var}(N)$.
2. Tìm lại $\mathbb{E}[N^2]$ bằng công thức $\mathbb{E}[N^2] = \sum_{n \ge 1} (2n - 1) \mathbb{P}(N \ge n)$ của @exr:exp-tail-moments.
3. Với $p$ nào thì độ lệch chuẩn của $N$ lớn hơn kỳ vọng của nó?
:::

::: exercise exr:dl-hypergeometric-symmetry {level=2}
1. Chứng minh rằng $\operatorname{Hyp}(N, K, n)$ và $\operatorname{Hyp}(N, n, K)$ là cùng một phân phối, bằng một phép tính với các hệ số nhị thức.
2. Giải thích đẳng thức đó mà không tính toán: tô đỏ $K$ trong $N$ quả bóng, và đánh dấu $n$ quả trong số đó là đã được rút.
3. Kiểm tra rằng công thức của phương sai trong @prop:dl-hypergeometric-mean-variance đối xứng theo $K$ và $n$.
:::

::: exercise exr:dl-lean-poisson-limit {level=2 lean=true}
Mathlib phát biểu giới hạn Poisson cho các số thực $p_n$ với $n p_n \to r$ dưới dạng định lý `ProbabilityTheory.tendsto_choose_mul_pow_of_tendsto_mul_atTop`. Định lý này nhận $k$ làm một đối số tường minh. Hãy hoàn thành chứng minh, và so sánh phát biểu với @thm:poisson-limit. Giả thiết nào của sách bị thiếu?

```lean
open Filter Topology ProbabilityTheory

example (p : ℕ → ℝ) (r : ℝ) (k : ℕ)
    (hr : Tendsto (fun n : ℕ => (n : ℝ) * p n) atTop (𝓝 r)) :
    Tendsto (fun n : ℕ => (n.choose k : ℝ) * p n ^ k * (1 - p n) ^ (n - k)) atTop
      (𝓝 (Real.exp (-r) * r ^ k / k.factorial)) := by
  sorry
```
:::

::: lean exr:dl-lean-poisson-limit
:::

::: exercise exr:dl-horsekick-compute {level=2 compute=true}
Bài tập này dùng gói `examples/P1/horsekick`.

1. Chạy `Fit` và `Expected` trên bảng `Deaths`, và kiểm tra các con số của @sec:dl-rare-events.
2. Viết một hàm tính tổng của $(\text{quan sát} - \text{dự đoán})^2 / \text{dự đoán}$ trên các ô $0$, $1$, $2$ và “3 trở lên”.
3. Mô phỏng 10000 bảng gồm 200 quân đoàn-năm từ $\operatorname{Poisson}(0.61)$, khớp lại từng bảng, và tính tổng của nó. Bao nhiêu phần các tổng có giá trị ít nhất bằng giá trị 0.32 của dữ liệu thật? Tỉ lệ này nói gì về phép khớp?
:::

::: exercise exr:dl-poisson-sum {level=3}
Cho $X \sim \operatorname{Poisson}(\lambda)$ và $Y \sim \operatorname{Poisson}(\mu)$ độc lập.

1. Chứng minh rằng $X + Y \sim \operatorname{Poisson}(\lambda + \mu)$. Dùng $\mathbb{P}(X + Y = n) = \sum_{k=0}^{n} \mathbb{P}(X = k) \mathbb{P}(Y = n - k)$ và định lý nhị thức.
2. Chứng minh rằng phân phối có điều kiện của $X$ khi biết $X + Y = n$ là $\operatorname{Bin}\big(n, \frac{\lambda}{\lambda + \mu}\big)$.
3. Giải thích phần 1 bằng mô hình khe của @sec:dl-rare-events.
:::

::: exercise exr:dl-poisson-thinning {level=3}
Số khách $N$ vào một cửa hàng trong một ngày có phân phối $\operatorname{Poisson}(\lambda)$. Mỗi khách mua hàng với xác suất $p$, độc lập với những khách khác và với $N$. Gọi $B$ là số người mua và $L = N - B$ là số người còn lại.

1. Chứng minh rằng $\mathbb{P}(B = b, L = l) = \mathbb{P}(N = b + l) \binom{b + l}{b} p^b (1 - p)^l$.
2. Chứng minh rằng $B \sim \operatorname{Poisson}(\lambda p)$, $L \sim \operatorname{Poisson}(\lambda (1 - p))$, và $B$ và $L$ độc lập.
3. Giải thích vì sao tính độc lập của $B$ và $L$ là điều bất ngờ. Nó có còn đúng khi $N$ là một số cố định không?
:::

::: exercise exr:dl-matchbox {level=3 source=feller1968}
Một người mang hai hộp diêm, mỗi túi một hộp, và lúc đầu mỗi hộp có $M$ que diêm. Mỗi lần cần một que diêm, ông chọn ngẫu nhiên một túi, mỗi túi với xác suất $\frac12$, độc lập với quá khứ. Một ngày, ông lấy ra một hộp và thấy nó rỗng [@feller1968].

1. Chứng minh rằng khi đó hộp kia có $r$ que diêm, với $r = 0, 1, \ldots, M$, với xác suất $u_r = \binom{2M - r}{M} 2^{-(2M - r)}$. Dùng phân phối nhị thức âm của các lần chọn một túi.
2. Tính $u_0$ với $M = 50$.
3. Chứng minh rằng $\sum_r u_r = 1$ mà không tính tổng, dựa vào ý nghĩa của các $u_r$.
:::

::: exercise exr:dl-binomial-parity {level=3}
Cho $X \sim \operatorname{Bin}(n, p)$.

1. Khai triển $(q + p)^n$ và $(q - p)^n$, với $q = 1 - p$, và chứng minh $\mathbb{P}(X \text{ là số chẵn}) = \frac12 \big(1 + (1 - 2p)^n\big)$.
2. Tìm giới hạn khi $n \to \infty$ với $p \in (0, 1)$ cố định. Điều gì xảy ra với $p = 1$?
3. Cho $X \sim \operatorname{Poisson}(\lambda)$. Tìm $\mathbb{P}(X \text{ là số chẵn})$ theo cùng cách đó, và so sánh với giới hạn của phần 1 với $p = \lambda / n$.
:::

::: exercise exr:dl-horse-kicks-corps {level=4 source=bortkiewicz1898}
Bortkiewicz gộp 10 quân đoàn trong 20 năm [@bortkiewicz1898]. Nếu các quân đoàn có rủi ro khác nhau, số đếm của một quân đoàn-năm sẽ là một hỗn hợp các phân phối Poisson.

1. Cho $\Lambda$ là một cường độ ngẫu nhiên với các giá trị $\lambda_1, \ldots, \lambda_m$ và các xác suất $w_1, \ldots, w_m$. Khi biết $\Lambda = \lambda_j$, cho $X$ có phân phối $\operatorname{Poisson}(\lambda_j)$. Chứng minh rằng $\mathbb{E}[X] = \mathbb{E}[\Lambda]$ và $\operatorname{Var}(X) = \mathbb{E}[\Lambda] + \operatorname{Var}(\Lambda)$.
2. Dữ liệu có trung bình mẫu 0.61 và phương sai mẫu 0.6079. Phần 1 gợi ý điều gì về độ phân tán của rủi ro giữa các quân đoàn?
3. Tìm bảng của Bortkiewicz theo từng quân đoàn và từng năm, trong cuốn sách hoặc trong một nghiên cứu sau này về nó. Khớp một phân phối Poisson cho từng quân đoàn, và thảo luận xem các quân đoàn có khác nhau không. Một câu trả lời đầy đủ cần một kiểm định từ giáo trình thống kê, nên bạn hãy trình bày lập luận của mình và các giới hạn của nó.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao số người chết do ngựa đá, một biến cố hiếm có nhiều nguyên nhân, lại có thể tuân theo một công thức đơn giản. Điều gì phải thay đổi để công thức không còn đúng?
- Thảo luận với một bạn cùng học: một kỳ xổ số trao giải khi có đúng 3 số trúng với xác suất khoảng 1 trên 57. Một vé giá 2 euro và trả 10 euro cho 3 số đúng có phải là một vụ cược tốt không? Bạn còn cần biết thêm điều gì?
- Tìm các số đếm của những biến cố hiếm trên báo chí: tai nạn, bàn thắng, động đất hay sự cố máy chủ. So sánh trung bình và phương sai của các số đếm, và quyết định xem một phân phối Poisson có thể khớp không.
- Giải thích cho một người không biết gì về xác suất vì sao khả năng mặt sáu đầu tiên xuất hiện ở lần gieo thứ mười không phụ thuộc vào chín lần gieo thất bại trước đó, và vì sao nhiều người chơi tin rằng có.
- Dự án nhỏ: đếm số lỗi in, hoặc số lần dùng một từ hiếm, trên 50 trang của một cuốn sách. Khớp một phân phối Poisson, và so sánh các số đếm quan sát được với các số đếm dự đoán trong một bảng.
