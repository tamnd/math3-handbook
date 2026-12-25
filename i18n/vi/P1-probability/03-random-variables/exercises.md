---
title: Bài tập
source: content/P1-probability/03-random-variables/exercises.md
source_hash: "600de234"
translator: agent
reviewed_by: ""
---

::: exercise exr:rv-cdf-die {level=1}
Cho $X$ là số chấm xuất hiện khi gieo một con xúc xắc cân đối.

1. Tìm $F_X(x)$ với mọi số thực $x$ và phác họa đồ thị của nó.
2. Dùng $F_X$ để tìm $\mathbb{P}(2 < X \le 4)$, $\mathbb{P}(X < 3.5)$ và $\mathbb{P}(X \ge 5)$.
3. Tìm hàm khối xác suất và hàm phân phối của $Y = \lvert X - 3 \rvert$.
:::

::: exercise exr:rv-density-constant {level=1}
Cho $f(x) = c x^2$ với $0 \le x \le 2$ và $f(x) = 0$ ở ngoài.

1. Tìm hằng số $c$ để $f$ là một mật độ.
2. Tìm hàm phân phối $F$ của một biến ngẫu nhiên $X$ có mật độ này.
3. Tìm $\mathbb{P}(X > 1)$, $\mathbb{P}(X = 1)$ và trung vị của $X$.
:::

::: exercise exr:rv-events-preimage {level=1}
Gieo một con xúc xắc cân đối, khi đó $\Omega = \{1, 2, \ldots, 6\}$ với xác suất đều, và đặt $X(\omega) = (\omega - 3)^2$.

1. Liệt kê các giá trị của $X$ và tìm hàm khối xác suất của nó.
2. Viết các biến cố $\{X \le 1\}$, $\{X = 4\}$ và $\{X \in (0.5, 5)\}$ thành các tập con của $\Omega$, và tìm xác suất của chúng.
3. Tìm một tập Borel $B$ với $\{X \in B\} = \{1, 5\}$. Có tập Borel $B$ nào với $\{X \in B\} = \{1\}$ không?
:::

::: exercise exr:rv-cdf-check {level=1}
Những hàm nào sau đây là hàm phân phối? Với mỗi hàm là hàm phân phối, hãy tìm các bước nhảy, và cho biết nó có mật độ hay không.

1. $F(x) = \frac{1}{1 + e^{-x}}$.
2. $F(x) = 0$ với $x \le 0$ và $F(x) = 1$ với $x > 0$.
3. $F(x) = \frac12 + \frac{1}{\pi} \arctan x$.
4. $F(x) = 0$ với $x < 0$, $F(x) = \frac{1 + x}{4}$ với $0 \le x < 1$, và $F(x) = 1$ với $x \ge 1$.
5. $F(x) = e^{-e^{-x}}$.
:::

::: exercise exr:rv-pmf-constant {level=1}
Cho $p(k) = \frac{c}{k(k + 1)}$ với $k = 1, 2, 3, \ldots$.

1. Tìm $c$ để $p$ là một hàm khối xác suất. Hãy dùng $\frac{1}{k(k+1)} = \frac1k - \frac{1}{k+1}$.
2. Với một biến ngẫu nhiên $X$ có hàm khối xác suất $p$, tìm $\mathbb{P}(X \ge n)$ với mỗi $n \ge 1$.
3. Tìm $n$ nhỏ nhất sao cho $\mathbb{P}(X \le n) \ge 0.99$.
:::

::: exercise exr:rv-linear-density {level=2}
Cho $X$ có hàm phân phối $F_X$, và đặt $Y = aX + b$ với $a < 0$.

1. Chứng minh rằng $F_Y(y) = 1 - \mathbb{P}\big(X < \frac{y - b}{a}\big)$, và viết biểu thức này qua $F_X$ và một giới hạn bên trái.
2. Cho $X$ có một mật độ liên tục $f_X$. Chứng minh rằng $f_Y(y) = \frac{1}{\lvert a \rvert} f_X\big(\frac{y - b}{a}\big)$ là một mật độ của $Y$, với mọi $a \ne 0$.
3. Một mật độ $f$ được gọi là đối xứng nếu $f(-x) = f(x)$ với mọi $x$. Chứng minh rằng khi đó $X$ và $-X$ có cùng phân phối.
:::

::: exercise exr:rv-square-density {level=2}
Cho $X$ có một mật độ $f_X$ liên tục trên $\mathbb{R}$, và đặt $Y = X^2$.

1. Chứng minh rằng $F_Y(y) = F_X(\sqrt y) - F_X(-\sqrt y)$ với $y \ge 0$.
2. Chứng minh rằng $Y$ có mật độ
$$ f_Y(y) = \frac{f_X(\sqrt y) + f_X(-\sqrt y)}{2 \sqrt y} \quad \text{với } y > 0 , $$
và $f_Y(y) = 0$ với $y \le 0$. Kiểm tra rằng công thức này cho lại @ex:rv-square.
3. Tìm mật độ của $T^2$, trong đó $T$ có phân phối mũ với cường độ 1. Ở đây $f_T$ có một bước nhảy tại 0; hãy giải thích vì sao công thức của phần 2 vẫn đúng với $y > 0$.
:::

::: exercise exr:rv-max-uniforms {level=2}
Cho $U_1, \ldots, U_n$ là các biến ngẫu nhiên độc lập, mỗi biến đều trên $[0, 1]$, và đặt $M = \max(U_1, \ldots, U_n)$ và $L = \min(U_1, \ldots, U_n)$.

1. Chứng minh rằng $\{M \le x\} = \{U_1 \le x\} \cap \cdots \cap \{U_n \le x\}$, và tìm $F_M$ cùng một mật độ của $M$.
2. Tìm $F_L$ và một mật độ của $L$. Hãy dùng $\{L > x\}$.
3. Với $n = 10$, tìm $\mathbb{P}(M > 0.9)$ và $\mathbb{P}(L > 0.1)$.
4. Phác họa các mật độ của $M$ với $n = 1, 2, 5$. Khi $n$ tăng, xác suất dịch chuyển về đâu?
:::

::: exercise exr:rv-products {level=2}
Cho $X$ và $Y$ là các biến ngẫu nhiên trên cùng một không gian xác suất.

1. Chứng minh rằng $X^2$ là một biến ngẫu nhiên, bằng cách viết $\{X^2 \le y\}$ qua các biến cố dạng $\{X \le x\}$ và $\{X < x\}$.
2. Chứng minh rằng $XY$ là một biến ngẫu nhiên. Hãy dùng $XY = \frac14 \big( (X + Y)^2 - (X - Y)^2 \big)$ và @prop:rv-sums.
3. Giả sử $Y(\omega) \ne 0$ với mọi $\omega$. Chứng minh rằng $X / Y$ là một biến ngẫu nhiên.
:::

::: exercise exr:rv-broken-stick {level=2}
Một que dài 1 bị gãy tại một điểm $U$ đều trên $[0, 1]$. Gọi $S$ là độ dài của mảnh ngắn hơn và $L = 1 - S$ là độ dài của mảnh dài hơn.

1. Chứng minh rằng $S$ đều trên $[0, \frac12]$ và $L$ đều trên $[\frac12, 1]$.
2. Tìm hàm phân phối và một mật độ của tỉ số $R = S / L$.
3. Tìm trung vị của $R$. Nó có bằng tỉ số các trung vị của $S$ và $L$ không?
:::

::: exercise exr:rv-lean-cdf-limits {level=2 lean=true}
Trong Mathlib, một xác suất trên $\mathbb{R}$ là một độ đo `μ : Measure ℝ` với instance `IsProbabilityMeasure μ`, và `ProbabilityTheory.cdf μ` là hàm phân phối của nó. Hãy chứng minh hai mệnh đề dưới đây. Mệnh đề thứ nhất là phần 3 của @thm:cdf-properties; hãy tra cứu `ProbabilityTheory.tendsto_cdf_atTop` và `ProbabilityTheory.tendsto_cdf_atBot`. Với mệnh đề thứ hai, hãy dùng giới hạn thứ nhất với một lân cận của 1.

```lean
open MeasureTheory ProbabilityTheory Filter Topology

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    Tendsto (cdf μ) atTop (𝓝 1) ∧ Tendsto (cdf μ) atBot (𝓝 0) := by
  sorry

example (μ : Measure ℝ) [IsProbabilityMeasure μ] :
    ∃ x : ℝ, 1 / 2 < cdf μ x := by
  sorry
```

Định lý nào của chương này nói rằng điểm $x$ của mệnh đề thứ hai cho một cận trên của trung vị $F^{-1}(\frac12)$?
:::

::: lean exr:rv-lean-cdf-limits
:::

::: exercise exr:rv-ecdf-compute {level=2 compute=true}
Viết một chương trình rút $n$ thời gian chờ có hàm phân phối $F(x) = 1 - e^{-x}$ bằng phép biến đổi phân vị, và tính khoảng cách $D_n = \sup_x \lvert F_n(x) - F(x) \rvert$ từ hàm phân phối thực nghiệm của chúng đến $F$.

1. Tính $D_n$ và $\sqrt{n} \, D_n$ với $n = 10, 100, \ldots, 10^5$. So sánh với bảng ở @sec:rv-quantiles.
2. Cố ý làm sai: dùng $-\frac12 \ln(1 - u)$ thay cho $-\ln(1 - u)$. Điều gì xảy ra với $D_n$ khi $n$ tăng? Tìm giới hạn của nó bằng tay.
3. Giải thích vì sao chỉ cần tính $F_n - F$ tại các điểm của mẫu và ngay bên trái chúng.
:::

::: exercise exr:rv-cdf-determines {level=3}
Cho $X$ và $Y$ có cùng hàm phân phối $F$.

1. Chứng minh rằng $\mu_X(I) = \mu_Y(I)$ với mọi khoảng $I$, bị chặn hay không, mở, đóng hay nửa mở. Hãy dùng các công thức cho khoảng ở @sec:rv-distribution-functions.
2. Chứng minh rằng $\mu_X(A) = \mu_Y(A)$ với mọi hợp hữu hạn $A$ của các khoảng.
3. Dùng tính liên tục của xác suất để chứng minh rằng $\mu_X(O) = \mu_Y(O)$ với mọi tập mở $O \subseteq \mathbb{R}$.
:::

::: exercise exr:rv-probability-integral {level=3}
Cho $X$ có hàm phân phối liên tục $F$.

1. Chứng minh rằng $\mathbb{P}(F(X) \le u) = u$ với mọi $u \in (0, 1)$. Gợi ý: gọi $x$ là điểm lớn nhất với $F(x) = u$.
2. Suy ra $F(X)$ đều trên $[0, 1]$.
3. Cho $X$ là số mặt ngửa trong một lần tung một đồng xu cân đối, với $X = 1$ khi ra mặt ngửa và $X = 0$ khi ra mặt sấp. Tìm phân phối của $F(X)$, và chứng minh rằng nó không phải là phân phối đều.
:::

::: exercise exr:rv-jumps-countable {level=3}
Cho $F$ là một hàm phân phối.

1. Chứng minh rằng với mỗi $n \ge 1$, $F$ có nhiều nhất $n$ bước nhảy có độ lớn lớn hơn $\frac1n$.
2. Suy ra tập các điểm mà tại đó $F$ không liên tục là hữu hạn hoặc đếm được.
3. Hãy nêu một hàm phân phối có các bước nhảy nằm tại mọi số hữu tỉ.
:::

::: exercise exr:rv-halflines-other {level=3}
Cho $(\Omega, \mathcal{F})$ là một không gian đo được và $X : \Omega \to \mathbb{R}$ là một hàm.

1. Chứng minh rằng $X$ đo được khi và chỉ khi $\{X < x\} \in \mathcal{F}$ với mọi $x \in \mathbb{R}$.
2. Chứng minh điều tương tự với $\{X > x\}$ thay cho $\{X < x\}$.
3. Chứng minh rằng chỉ cần biết $\{X \le q\} \in \mathcal{F}$ với mọi số hữu tỉ $q$.
:::

::: exercise exr:rv-quantile-properties {level=3}
Cho $F$ là một hàm phân phối với hàm phân vị $F^{-1}$.

1. Chứng minh rằng $F^{-1}$ không giảm và liên tục bên trái.
2. Chứng minh rằng $F^{-1}(F(x)) \le x$ với mọi $x$ mà $0 < F(x) < 1$, và tìm một ví dụ trong đó bất đẳng thức là ngặt.
3. Chứng minh rằng $F(F^{-1}(u)) = u$ với mọi $u \in (0, 1)$ khi và chỉ khi $F$ liên tục.
4. Cho $X$ có hàm phân phối $F$. Chứng minh rằng $\mathbb{P}(F^{-1}(F(X)) = X) = 1$.
:::

::: exercise exr:rv-cantor {level=4 source=cantor1884}
Tung một đồng xu cân đối vô hạn lần, như ở @thm:cp-coin-tossing. Đặt $B_k = 1$ nếu lần tung thứ $k$ ra mặt ngửa và $B_k = 0$ trong trường hợp ngược lại, và đặt
$$ X = \sum_{k=1}^{\infty} \frac{2 B_k}{3^k} . $$
Trong cơ số 3, điểm $X$ có các chữ số 0 và 2, do đồng xu chọn.

1. Chứng minh rằng $X$ là một biến ngẫu nhiên với các giá trị trong $[0, 1]$.
2. Gọi $C_n$ là hợp của $2^n$ khoảng đóng có độ dài $3^{-n}$ còn lại sau $n$ bước bỏ đi các đoạn một phần ba ở giữa từ $[0, 1]$. Chứng minh rằng $\mathbb{P}(X \in C_n) = 1$ với mọi $n$.
3. Chứng minh rằng $\mathbb{P}(X = x) = 0$ với mọi $x$, do đó $F_X$ liên tục.
4. Chứng minh rằng $X$ không có mật độ. Gợi ý: nếu $f$ là một mật độ, hãy so sánh $\int_{C_n} f$ với tổng độ dài $(\frac23)^n$ của $C_n$.
5. Chứng minh rằng $F_X$ là hàm của @fig:rv-cantor: với $x = \sum_k 2 b_k 3^{-k}$, trong đó $b_k \in \{0, 1\}$, ta có $F_X(x) = \sum_k b_k 2^{-k}$.
:::

## Cùng trao đổi

- Một biến ngẫu nhiên không ngẫu nhiên, cũng không phải là một biến. Hãy giải thích cái tên này cho một người bạn đã biết về hàm, và cho biết điều gì ở nó là ngẫu nhiên.
- Hai sinh viên trả lời câu hỏi “phân phối của tổng hai con xúc xắc là gì?”. Một người lập một bảng gồm 11 xác suất, người kia vẽ một hàm bậc thang. Cả hai câu trả lời có đầy đủ không? Bạn sẽ dùng câu trả lời nào để tìm $\mathbb{P}(S \le 7)$, và câu trả lời nào để tìm $\mathbb{P}(S = 7)$?
- Phân phối Cantor liên tục nhưng không có mật độ. Việc tồn tại những phân phối như vậy có quan trọng đối với các ứng dụng không? Hãy nghĩ đến một phép đo mà máy tính lưu với hữu hạn chữ số.
- Phép biến đổi phân vị biến một số đều thành một số có phân phối bất kỳ. Vì sao các chương trình vẫn dùng các phương pháp khác cho một số phân phối? Hãy nghĩ đến các phân phối mà hàm phân vị không có công thức.
