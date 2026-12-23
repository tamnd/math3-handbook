---
title: Bài tập
source: content/C5-data-analysis/03-pca/exercises.md
source_hash: "2345b732"
translator: agent
reviewed_by: ""
---

::: exercise exr:eym-iris-share {level=1}
Ma trận hiệp phương sai của 150 bông hoa iris có các trị riêng 4.2282, 0.2427, 0.0782 và 0.0238. Hãy tìm tổng phương sai, tỉ lệ của mỗi thành phần và số thành phần ít nhất giữ được 95 phần trăm phương sai.
:::

::: exercise exr:eym-rank-one {level=1}
Cho $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$. Hãy tìm SVD của nó, xấp xỉ $A_1$ hạng 1 tốt nhất, và các sai số $\lVert A - A_1 \rVert_2$ và $\lVert A - A_1 \rVert_F$.
:::

::: exercise exr:eym-double-centre {level=1}
Ba điểm trên một đường thẳng nằm ở 0, 1 và 3. Hãy viết ma trận $D$ gồm các bình phương khoảng cách giữa chúng, và tính phép quy tâm kép $B$ của nó theo @eq:eym-double-centre. Hãy chứng tỏ $B$ có hạng 1, và tìm các điểm mà co giãn cổ điển cho trong chiều 1.
:::

::: exercise exr:eym-ky-fan-small {level=1 compute=true}
Cho $A = X_c$ là ma trận $150 \times 4$ đã quy tâm của các bông hoa iris. Hãy tìm các giá trị kỳ dị của nó từ các trị riêng của @exr:eym-iris-share và $\sigma_j^2 = (n - 1) \lambda_j$. Sau đó hãy tìm sai số nhỏ nhất của một xấp xỉ hạng 1 theo chuẩn 2, chuẩn Frobenius, chuẩn hạt nhân và chuẩn Ky Fan 2, và gọi tên ma trận đạt được cả bốn sai số đó.
:::

::: exercise exr:eym-gauge-monotone {level=2}
Hãy đưa ra một chứng minh thứ hai cho @prop:eym-gauge-monotone. Cho $0 \le x_i \le y_i$ với mọi $i$. Hãy chứng tỏ $x$ nằm trong bao lồi của $2^\nu$ vectơ $D y$, trong đó $D$ chạy qua các ma trận chéo có các phần tử $\pm 1$. Hãy dùng quy nạp theo $\nu$. Sau đó hãy suy ra $\Phi(x) \le \Phi(y)$ từ tính lồi của $\Phi$.
:::

::: exercise exr:eym-ui-gauge {level=2}
Bài tập này điền vào hai chi tiết của @prop:eym-ui-gauge.

1. Cho $m = 2$ và $n = 3$. Với phép đổi chỗ $P$ hai phần tử của $x \in \mathbb{R}^2$, hãy viết các ma trận trực giao $\tilde P$ và $\tilde P'$ sao cho $\operatorname{diag}(Px) = \tilde P \operatorname{diag}(x) \tilde P'^{\mathsf T}$.
2. Cho $\Phi(x) = \lvert x_1 \rvert + 2 \lvert x_2 \rvert$ trên $\mathbb{R}^2$, một chuẩn không đối xứng. Hãy chứng tỏ $N(A) = \Phi(\sigma(A))$ không phải là một chuẩn trên các ma trận $2 \times 2$, bằng cách dùng $\operatorname{diag}(1, 0)$ và $\operatorname{diag}(0, 1)$.
:::

::: exercise exr:eym-gram-trick {level=2}
Hãy chứng minh @prop:eym-gram-trick từ SVD rút gọn $X_c = U \Sigma V^{\mathsf T}$. Với $n = 100$ và $p = 20000$, hãy so sánh chi phí của các bài toán trị riêng của $G$ và của $S$ theo bậc dẫn đầu.
:::

::: exercise exr:eym-two-norm-unique {level=2}
Cho $A = \operatorname{diag}(2, 1)$ và $k = 1$. Hãy chứng tỏ mọi $B = \operatorname{diag}(b, 0)$ với $1 \le b \le 3$ đều là một xấp xỉ hạng 1 tốt nhất theo chuẩn 2. Ma trận nào trong số đó là tốt nhất theo chuẩn Frobenius? Hãy giải thích vì sao điều này không mâu thuẫn với @thm:eym-frobenius-unique.
:::

::: exercise exr:eym-standardize {level=2 compute=true}
Cho $Z$ là dữ liệu chuẩn hóa của $X$, với ma trận tương quan $R = Z^{\mathsf T} Z / (n - 1)$. Hãy chứng tỏ các trị riêng của $R$ có tổng bằng $p$, nên quy tắc Kaiser giữ lại các thành phần có $\lambda_j > 1$. Hãy kiểm tra tổng này cho dữ liệu chim cánh cụt. Sau đó hãy tính các trị riêng của ma trận hiệp phương sai của dữ liệu chim cánh cụt thô, với các số đo mỏ và vây tính bằng mm và khối lượng cơ thể trước hết tính bằng g rồi tính bằng kg. Trong mỗi trường hợp, hãy tìm số thành phần mà quy tắc Kaiser giữ lại, tỉ lệ của thành phần thứ nhất và biến có vectơ tải lớn nhất trên thành phần đó. Điều này nói gì về các thành phần chính của ma trận hiệp phương sai?
:::

::: exercise exr:eym-schatten-direct {level=3}
Cho $1 \le p < \infty$ và $\operatorname{rank} B \le k$. Hãy chứng minh $\lVert A - B \rVert_{S_p}^p \ge \sum_{j > k} \sigma_j^p$ trực tiếp từ @eq:eym-weyl-shift, không dùng các hàm cỡ. Sau đó hãy chứng minh trường hợp chuẩn 2 của @thm:eym-mirsky-approximation theo cùng cách. Mỗi chứng minh này thay thế bước nào của chứng minh tổng quát?
:::

::: exercise exr:eym-frobenius-unique {level=3}
1. Cho $A = \operatorname{diag}(1, 1, 0)$ và $k = 1$. Hãy chứng tỏ $B = A w w^{\mathsf T}$ là một xấp xỉ hạng 1 tốt nhất theo chuẩn Frobenius với mọi vectơ đơn vị $w$ trong không gian sinh bởi $e_1$ và $e_2$. Vậy @thm:eym-frobenius-unique cần $\sigma_k > \sigma_{k+1}$.
2. Hãy chứng tỏ mọi xấp xỉ tốt nhất $B$ theo chuẩn Frobenius đều thỏa $B = PA$, trong đó $P$ là phép chiếu trực giao lên không gian cột của $B$.
:::

::: exercise exr:eym-torgerson {level=3}
1. Hãy chứng tỏ các điểm $Y = Q_r \Lambda_r^{1/2}$ của @thm:eym-torgerson có trung bình 0, tức là $\mathbf{1}^{\mathsf T} Y = 0$.
2. Bốn điểm tạo thành một chu trình, trong đó các điểm kề nhau cách nhau 1 và các điểm đối diện cách nhau 2. Hãy kiểm tra rằng đây là một mêtric. Hãy viết $D$, tính $B$ và các trị riêng của nó, và kết luận rằng không có các điểm nào trong bất kỳ $\mathbb{R}^k$ nào có các khoảng cách này.
:::

::: exercise exr:eym-direction-stability {level=3}
Hãy chứng minh khẳng định thứ hai của @thm:eym-direction-stability. Hãy dùng định lý Weyl (@cor:man-weyl) để chứng tỏ $\lambda_k(S) \ge \lambda_k(\Sigma) - \lVert S - \Sigma \rVert_2$, và suy ra $\delta \ge g / 2$ khi $\lVert S - \Sigma \rVert_2 \le g / 2$. Sau đó cho $p = 2$ và $\Sigma = \operatorname{diag}(1, 0)$. Với mỗi $\varepsilon > 0$, hãy tìm $S$ với $\lVert S - \Sigma \rVert_2 = \frac12 + \varepsilon$ mà hướng thứ nhất của nó vuông góc với hướng thứ nhất của $\Sigma$. Vậy điều kiện $\lVert S - \Sigma \rVert_2 \le g / 2$ không thể làm yếu đi được.
:::

::: exercise exr:eym-mirsky-gauge {level=4 source=mirsky1960}
Hãy chứng minh chiều đảo trong @prop:eym-ui-gauge, như Mirsky đã làm: với mọi hàm cỡ đối xứng $\Phi$, hàm $A \mapsto \Phi(\sigma(A))$ thỏa bất đẳng thức tam giác. Đặt $\Phi^D(y) = \max \{ x^{\mathsf T} y : \Phi(x) \le 1 \}$ là hàm cỡ đối ngẫu. Hãy chứng tỏ $\Phi^D$ là một hàm cỡ đối xứng và $\Phi(x) = \max \{ x^{\mathsf T} y : \Phi^D(y) \le 1 \}$. Sau đó hãy dùng bất đẳng thức vết von Neumann @eq:cond-trace-inequality để chứng tỏ
$$ \Phi(\sigma(A)) = \max \{ \operatorname{tr}(B^{\mathsf T} A) : \Phi^D(\sigma(B)) \le 1 \} , $$
một giá trị lớn nhất của các hàm tuyến tính theo $A$.
:::

::: exercise exr:eym-ppca {level=4 source=tipping1999}
Hãy suy ra @thm:eym-ppca, theo Tipping và Bishop. Hãy viết hàm log hợp lý của mô hình dưới dạng $\ell = -\frac n2 \bigl( p \log 2\pi + \log \det C + \operatorname{tr}(C^{-1} S_n) \bigr)$ sau khi thay $\hat \mu = \bar x$. Hãy chứng tỏ rằng tại một điểm dừng $S_n C^{-1} W = W$. Hãy viết SVD $W = U L R^{\mathsf T}$, và chứng tỏ mỗi cột của $U$ với $l_j > 0$ là một vectơ riêng của $S_n$, ứng với một trị riêng $\lambda$ thỏa $l_j^2 = \lambda - \sigma^2$. Sau đó hãy tìm $\hat \sigma^2$, và chứng tỏ giá trị lớn nhất đạt được khi lấy $q$ trị riêng lớn nhất.
:::

::: exercise exr:eym-digits-tails {level=2 compute=true}
Hãy dùng gói `examples/C5/pca` hoặc chương trình của riêng bạn trên dữ liệu chữ số.

1. Hãy tìm số thành phần ít nhất giữ được 80, 90 và 95 phần trăm phương sai.
2. Với $k = 1, \dots, 40$, hãy tính chuẩn 2, chuẩn Frobenius và chuẩn hạt nhân của $X_c - A_k$ từ các giá trị kỳ dị của ma trận này. Hãy so sánh chúng với các phần đuôi của các giá trị kỳ dị của $X_c$.
3. Tại $k = 13$, hãy so sánh ba sai số tương đối và sai số theo chuẩn Ky Fan 2.
:::

::: exercise exr:eym-cities-chord {level=2 compute=true}
Hãy dùng 20 thành phố của `cities.csv` và một mặt cầu bán kính 6371 km.

1. Hãy bình phương các khoảng cách theo đường tròn lớn, quy tâm kép, và đếm số trị riêng dương và âm của $B$.
2. Hãy làm như vậy với các khoảng cách dây cung $2 \cdot 6371 \sin(\theta_{ij} / 2)$, trong đó $\theta_{ij}$ là góc giữa hai thành phố nhìn từ tâm Trái Đất. Hãy chứng tỏ $B$ có hạng 3, và co giãn cổ điển trong chiều 3 cho lại đúng các khoảng cách dây cung.
3. Với các khoảng cách theo đường tròn lớn, hai chiều và ba chiều giữ được tỉ lệ bao nhiêu của các trị riêng dương?
:::

::: exercise exr:eym-lean-trace {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng vết của một ma trận đối xứng thực bằng tổng các trị riêng của nó. Áp dụng cho $S$, điều này nói rằng tổng phương sai $\operatorname{tr} S$ là tổng các phương sai $\lambda_j$ của các thành phần. Bổ đề `Matrix.IsHermitian.trace_eq_sum_eigenvalues` phát biểu điều này với một phép ép kiểu sang các vô hướng, và `simpa` loại bỏ phép ép kiểu đó.

```lean
import Mathlib.Analysis.Matrix.Spectrum

theorem eym_trace_eq_sum_eigenvalues {n : Type*} [Fintype n] [DecidableEq n]
    (S : Matrix n n ℝ) (hS : S.IsHermitian) :
    S.trace = ∑ i, hS.eigenvalues i := by
  sorry
```
:::

::: lean exr:eym-lean-trace
:::

## Cùng trao đổi

- Quy tắc Kaiser, phân tích song song và tỉ lệ phương sai cho 14, 9 và 13 thành phần đối với dữ liệu chữ số. Bạn sẽ báo cáo con số nào, và bạn sẽ nói gì về các con số kia?
- Bootstrap cho biết vectơ tải thứ nhất của dữ liệu chim cánh cụt là ổn định. Một vectơ tải ổn định có nghĩa là nó đo một điều gì đó có thật về những con chim không?
- Co giãn cổ điển ép London và Lagos vào gần như một điểm. Khi nào một bản đồ làm méo một số khoảng cách vẫn còn hữu ích?
