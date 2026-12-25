---
title: "Phương pháp Newton và IRLS"
source: content/C5-data-analysis/05-classification/05-clf-irls.md
source_hash: "2d9ec241"
translator: agent
reviewed_by: ""
---

Hàm log hợp lý @eq:clf-loglik không có điểm cực đại dưới dạng đóng. Ma trận Hesse của nó đã biết và xác định âm, nên phương pháp Newton là lựa chọn tự nhiên. Hóa ra mỗi bước Newton là một phép khớp bình phương tối thiểu có trọng số.

## Bước Newton như một bài toán bình phương tối thiểu

Cho $X$ có hạng cột đầy đủ, và cho $\beta$ là điểm hiện tại với $\eta_i = x_i^T \beta$, $p_i = \sigma(\eta_i)$ và $w_i = p_i (1 - p_i) > 0$. Biến đáp ứng làm việc là
$$ z_i = \eta_i + \frac{y_i - p_i}{w_i} . $$

::: theorem thm:clf-irls-newton (Bước Newton là một phép khớp bình phương tối thiểu có trọng số)
Bước Newton $\beta^+ = \beta - (\nabla^2 \ell(\beta))^{-1} \nabla \ell(\beta)$ cho hàm log hợp lý @eq:clf-loglik là điểm cực tiểu duy nhất của
$$ \sum_{i=1}^n w_i \big( z_i - x_i^T b \big)^2 , \qquad \text{that is} \qquad \beta^+ = (X^T W X)^{-1} X^T W z . $$
:::

::: proof
Theo @eq:clf-gradient, bước Newton là $\beta^+ = \beta + (X^T W X)^{-1} X^T (y - p)$. Vì $W z = W X \beta + (y - p)$, ta có $X^T W z = X^T W X \beta + X^T (y - p)$, và do đó $(X^T W X)^{-1} X^T W z = \beta^+$. Tổng bình phương có trọng số là một hàm bậc hai lồi ngặt theo $b$, vì $X^T W X$ xác định dương. Điểm cực tiểu của nó là nghiệm của hệ phương trình chuẩn $X^T W X \, b = X^T W z$, tức là $\beta^+$.
:::

::: lean thm:clf-irls-newton
:::

Vậy phương pháp Newton khớp lại một bài toán bình phương tối thiểu có trọng số ở mỗi bước, với các trọng số và các biến đáp ứng làm việc lấy từ phép khớp trước đó. Đây là [[iteratively-reweighted-least-squares|bình phương tối thiểu có trọng số lặp]] (IRLS). Chương 2 đã dùng cùng tên này trong @def:linm-irls, ở đó các trọng số đến từ các phần dư. Ở đây chúng đến từ phương sai $p_i (1 - p_i)$ của $Y_i$.

Ma trận Hesse $-X^T W X$ không phụ thuộc vào $y$, nên nó bằng giá trị kỳ vọng của chính nó, tức là thông tin Fisher đổi dấu. Khi đó phương pháp Newton trùng với [[fisher-scoring|phương pháp điểm Fisher]] (@prop:mle-fisher-scoring). Điều này cũng đúng với mọi họ mũ theo tham số tự nhiên của nó.

Ta cũng cho phép một số hạng phạt ridge, thứ mà phần cuối mục này cần đến. Cho $D$ là ma trận đường chéo với $D_{11} = 0$ và $D_{jj} = 1$ khi $j \ge 2$, để hệ số chặn không bị phạt, và đặt
$$ \ell_\lambda(\beta) = \ell(\beta) - \tfrac{\lambda}{2} \beta^T D \beta , \qquad \lambda \ge 0 . $$ {#eq:clf-ridge}
Cùng phép tính đó cho thấy bước Newton cho $\ell_\lambda$ là nghiệm của $(X^T W X + \lambda D) \beta^+ = X^T W z$.

::: algorithm alg:clf-irls (IRLS cho mô hình logistic)
Đầu vào: một ma trận $n \times q$ là $X$ với cột đầu bằng 1, các lớp $y_i \in \{0, 1\}$, một mức phạt $\lambda \ge 0$, một dung sai $\varepsilon$ và một giới hạn số bước.
1. Đặt $\beta = 0$.
2. Với mỗi $i$, tính $\eta_i = x_i^T \beta$, $p_i = \sigma(\eta_i)$, $w_i = p_i (1 - p_i)$ và $u_i = w_i z_i = w_i \eta_i + y_i - p_i$.
3. Lập $A = X^T W X + \lambda D$ và $b = X^T u$.
4. Giải $A \beta^+ = b$ bằng phân tích Cholesky, và đặt $\beta = \beta^+$.
5. Dừng khi $|\nabla \ell_\lambda(\beta)| < \varepsilon$ hoặc khi đạt giới hạn số bước. Nếu không thì quay lại bước 2.
:::

Mỗi bước tốn $O(n q^2)$ phép tính để lập $A$ và $O(q^3)$ để giải. Hàm `IRLS` thực hiện các bước 2 đến 4 như sau.

```go file=examples/C5/classify/logistic.go region=clf-irls
A := make([][]float64, q)
for a := range A {
    A[a] = make([]float64, q)
    if a > 0 {
        A[a][a] = lambda
    }
}
b := make([]float64, q)
for i, x := range D {
    eta := dot(beta, x)
    p := Sigmoid(eta)
    w := p * (1 - p)
    u := w*eta + float64(y[i]) - p // u_i = w_i z_i
    for a := 0; a < q; a++ {
        b[a] += x[a] * u
        for c := 0; c < q; c++ {
            A[a][c] += w * x[a] * x[c]
        }
    }
}
next, err := solve(A, b)
```

## Hội tụ bậc hai

Trên 10 số đo trung bình của 400 khối u huấn luyện, IRLS bắt đầu tại $\ell(0) = -400 \log 2 = -277.26$. Sau 10 bước nó đạt $\ell(\hat\beta) = -54.0822$ với gradient có chuẩn khoảng $10^{-13}$. Chuẩn của gradient ở các bước 6 đến 9 là $0.414$, $2.13 \times 10^{-2}$, $6.27 \times 10^{-5}$ và $5.17 \times 10^{-10}$. Mỗi số xấp xỉ 0.13 lần bình phương của số trước nó, đó là sự hội tụ bậc hai của @thm:qnwt-local-quadratic.

Phương pháp tăng theo gradient không cần ma trận Hesse. Vì $X^T W X \preceq \frac14 X^T X$, bước $4 / \lambda_{\max}(X^T X)$ là an toàn. Sai số $\ell(\hat\beta) - \ell$ của nó vẫn là 23.0 sau 10 bước, 5.81 sau 100 bước và 0.090 sau 100000 bước. Bán kính, chu vi và diện tích gần như cộng tuyến làm ma trận Hesse có điều kiện xấu, và các bước gradient bò chậm chạp theo hướng phẳng của nó. @fig:clf-newton so sánh hai phương pháp.

::: figure fig:clf-newton {fig=c5-clf-newton width=0.95}
Sai số $\ell(\hat\beta) - \ell$ sau $s$ bước theo $s + 1$, cả hai trên thang lôgarit, cho 10 số đo trung bình của các khối u huấn luyện. IRLS (các chấm đặc) giảm từ 223 xuống dưới $10^{-9}$ trong 8 bước. Phương pháp tăng theo gradient (đường liền) vẫn ở mức 0.090 sau 100000 bước.
:::

## Bước đầu tiên

Tại $\beta = 0$ mọi $p_i$ đều bằng $1/2$ và mọi $w_i$ đều bằng $1/4$, nên $z_i = 4 (y_i - \frac12)$. Các trọng số bằng nhau, và theo @thm:clf-irls-newton bước đầu tiên là một phép khớp bình phương tối thiểu thông thường của $z_i$ theo $X$. Phép khớp đó đã tìm ra hướng của LDA.

::: proposition prop:clf-first-step (Bước IRLS đầu tiên hướng theo LDA)
Giả sử có hai lớp với các trung bình $\hat\mu_0 \ne \hat\mu_1$, và ma trận trong lớp $S_W$ của @sec:clf-lda xác định dương. Khi đó các hệ số góc của bước IRLS đầu tiên từ $\beta = 0$, với $\lambda = 0$, là $c \, S_W^{-1} (\hat\mu_1 - \hat\mu_0)$ với một số $c > 0$.
:::

::: proof
Viết $x_i$ cho các số đo không kèm số 1 ở đầu, và đặt $d = \hat\mu_1 - \hat\mu_0$ và $m = n_0 n_1 / n$. Khi có hệ số chặn, các hệ số góc bình phương tối thiểu $\gamma$ cho một biến đáp ứng $r_i$ là nghiệm của $S \gamma = \sum_i (x_i - \bar x) r_i$, trong đó $S = \sum_i (x_i - \bar x)(x_i - \bar x)^T$. Viết $x_i - \bar x = (x_i - \hat\mu_{y_i}) + (\hat\mu_{y_i} - \bar x)$. Các số hạng chéo triệt tiêu, vì các độ lệch trong mỗi lớp có tổng bằng 0, nên $S = S_W + B$. Theo @prop:clf-fisher-lda, $B = m \, d d^T$, và $S$ xác định dương.

Với $r_i = 4 y_i - 2$, hằng số $-2$ biến mất vì $\sum_i (x_i - \bar x) = 0$. Khi đó vế phải là $4 n_1 (\hat\mu_1 - \bar x) = 4 m d$. Đặt $v = S_W^{-1} d$. Khi đó
$$ S v = S_W v + m \, d \, (d^T v) = (1 + m \, d^T S_W^{-1} d) \, d , $$
nên $\gamma = 4 m \, v / (1 + m \, d^T S_W^{-1} d)$. Vì $d^T S_W^{-1} d > 0$, hệ số $c$ dương.
:::

::: lean prop:clf-first-step
:::

Vậy bước đầu tiên là hướng Fisher của @sec:clf-lda kèm một hệ số chặn bình phương tối thiểu. Trên các khối u huấn luyện, nó nâng $\ell$ từ $-277.26$ lên $-117.40$. Hệ số chặn của nó khác ngưỡng của LDA, nhưng quy tắc của nó xếp mỗi khối u trong 569 khối u giống hệt LDA, với 29 lỗi huấn luyện và 9 lỗi kiểm tra. Các bước sau xoay hướng đó, và quy tắc hợp lý cực đại mắc 24 lỗi huấn luyện và 12 lỗi kiểm tra (@sec:clf-logistic). Khớp tốt hơn trên tập huấn luyện không hứa hẹn một sai số kiểm tra tốt hơn.

## Các lớp tách được và số hạng phạt ridge

Với cả 30 số đo, các lớp tách được (@sec:clf-logistic), và IRLS không thể hội tụ. Các bước lặp của nó đi ra xa theo một hướng tách. Hàm log hợp lý bằng $-0.64$ sau 10 bước, $-3.0 \times 10^{-5}$ sau 20 bước và $-1.3 \times 10^{-9}$ sau 30 bước, và mỗi bước nhân nó với khoảng $0.37 \approx e^{-1}$. Ở rất xa, $\ell$ hành xử như $-c \, e^{-a t}$ dọc theo hướng đó, và một bước Newton trên hàm này dịch $t$ một lượng $1/a$. Khi đó phép kiểm tra gradient dừng chương trình ở bước 32 với $|\beta| = 7378$. Ở đó gradient nhỏ không có nghĩa là đạt cực đại.

Một số hạng phạt ridge $\lambda > 0$, như trong hồi quy ridge của Chương 4 (@eq:rgl-ridge), chữa được điều này. Hàm có phạt $\ell_\lambda$ của @eq:clf-ridge lõm ngặt. Nó tiến tới $-\infty$ khi $|\beta| \to \infty$: số hạng phạt lo cho các hệ số góc, còn hai lớp lo cho hệ số chặn. Vậy $\ell_\lambda$ có một điểm cực đại duy nhất. Với $\lambda = 1$, IRLS trên 30 số đo dừng sau 9 bước với $|\beta| = 3.63$, và quy tắc đã khớp mắc 2 lỗi trên 169 khối u kiểm tra. Với $\lambda = 0.1$ và $\lambda = 10$ nó cũng mắc 2 lỗi. Đây là kết quả kiểm tra tốt nhất trong chương. Chương 4 đã chọn trọng số phạt của nó trên một tập kiểm tra (@sec:rgl-choose), còn chương sau chọn các trọng số như vậy bằng kiểm định chéo.

## Nhiều lớp

::: definition def:clf-softmax (Hàm softmax và mô hình logistic đa thức)
Ta gọi **hàm softmax** là ánh xạ đưa $\eta \in \mathbb{R}^K$ tới vectơ xác suất có các thành phần
$$ \operatorname{softmax}(\eta)_k = \frac{e^{\eta_k}}{\sum_{l=1}^K e^{\eta_l}} . $$
Với các lớp $y_i \in \{1, \dots, K\}$, **mô hình logistic đa thức** có các vectơ hệ số $\beta_1, \dots, \beta_K \in \mathbb{R}^q$, và khẳng định rằng các $Y_i$ độc lập với $P(Y_i = k) = p_{ik} = \operatorname{softmax}(\eta_i)_k$, trong đó $\eta_{ik} = x_i^T \beta_k$.
:::

::: lean def:clf-softmax
:::

Cộng cùng một vectơ vào mọi $\beta_k$ không làm thay đổi các xác suất, nên mô hình cần một ràng buộc hoặc một số hạng phạt. Ta dùng số hạng phạt $\frac{\lambda}{2} \sum_k |\beta_k|^2$ trên mọi hệ số, thứ chọn ra một nghiệm. Với $K = 2$ và $\beta_1 = 0$, lớp 2 đóng vai trò của $y = 1$ trong mô hình logistic. Hàm log hợp lý
$$ \ell(\beta_1, \dots, \beta_K) = \sum_{i=1}^n \Big( \eta_{i y_i} - \log \sum_{l=1}^K e^{\eta_{il}} \Big) $$
chứa hàm [[log-sum-exp|log-sum-exp]] của C4. Với số hạng phạt, ta cực đại hóa $\ell_\lambda = \ell - \frac{\lambda}{2} \sum_k |\beta_k|^2$, như trong @eq:clf-ridge nhưng các hệ số chặn cũng bị phạt.

::: proposition prop:clf-softmax-hessian (Ma trận Hesse của hàm log hợp lý đa thức) {lean="none: thư viện này có gradient và tính lõm, nhưng chưa có việc công thức cho đúng các đạo hàm cấp hai"}
Gradient của $\ell$ theo $\beta_k$ là $\sum_i (\mathbf{1}\{y_i = k\} - p_{ik}) \, x_i$. Khối $(k, l)$ của ma trận Hesse là
$$ \frac{\partial^2 \ell}{\partial \beta_k \, \partial \beta_l^T} = -\sum_{i=1}^n p_{ik} (\delta_{kl} - p_{il}) \, x_i x_i^T . $$
Ma trận Hesse nửa xác định âm, nên $\ell$ lõm.
:::

Chứng minh là @exr:clf-softmax-hessian. Với số hạng phạt, bước Newton giải một hệ tuyến tính với ma trận $H + \lambda I$, trong đó $-H$ là ma trận Hesse này.

::: algorithm alg:clf-softmax-newton (Phương pháp Newton cho mô hình logistic đa thức)
Đầu vào: một ma trận $n \times q$ là $X$ với cột đầu bằng 1, các lớp $y_i \in \{1, \dots, K\}$, một mức phạt $\lambda > 0$, một dung sai $\varepsilon$ và một giới hạn số bước.
1. Đặt mọi $\beta_k = 0$.
2. Với mỗi $i$, tính $\eta_{ik} = x_i^T \beta_k$, và tính $p_{ik}$ bằng softmax sau khi trừ $\max_k \eta_{ik}$ khỏi mỗi $\eta_{ik}$.
3. Lập gradient $g$ với các khối $g_k = \sum_i (\mathbf{1}\{y_i = k\} - p_{ik}) x_i - \lambda \beta_k$.
4. Lập ma trận $Kq \times Kq$ là $H + \lambda I$ với các khối của @prop:clf-softmax-hessian, bỏ dấu trừ của chúng.
5. Giải $(H + \lambda I) d = g$ bằng phân tích Cholesky, và cộng khối $d_k$ vào $\beta_k$ với mỗi $k$.
6. Dừng khi $|g| < \varepsilon$ hoặc khi đạt giới hạn số bước. Nếu không thì quay lại bước 2.
:::

Bước 4 tốn $O(n K^2 q^2)$ và bước 5 tốn $O(K^3 q^3)$. Việc trừ đi giá trị lớn nhất ở bước 2 giữ cho $e^{\eta}$ không bị tràn số.

Các chữ số viết tay là phép thử cho điều này. 1797 chữ số viết tay của Chương 1 có 64 điểm ảnh mỗi chữ số, mà ta chia cho 16. Một phép xáo trộn với hạt giống 20260505 đưa 597 chữ số vào tập kiểm tra và 1200 chữ số vào tập huấn luyện. Ở đây $K = 10$ và $q = 65$, nên hệ của bước 5 có 650 ẩn. Với $\lambda = 0.1$, phương pháp Newton nâng $\ell_\lambda$ từ $-1200 \log 10 = -2763.10$ lên $-85.07$ trong 8 bước, với gradient cuối cùng bằng $3.1 \times 10^{-9}$. Tại phép khớp, bản thân hàm log hợp lý $\ell$ bằng $-37.81$. Mô hình mắc 3 lỗi trên các chữ số huấn luyện và 23 lỗi trên 597 chữ số kiểm tra, được phân loại trong @fig:clf-digits-confusion.

::: figure fig:clf-digits-confusion {fig=c5-clf-digits-confusion width=0.95}
Ma trận nhầm lẫn của mô hình logistic đa thức ($\lambda = 0.1$) trên 597 chữ số kiểm tra: chữ số thật theo các hàng và chữ số dự đoán theo các cột. Đường chéo chứa 574 lần đoán đúng, và 23 chữ số nằm ngoài nó. Các lỗi lớn nhất là bốn chữ số năm bị đoán thành chín và ba chữ số tám bị đoán thành một.
:::

Với $\lambda = 0.01$ mô hình không mắc lỗi huấn luyện nào, nên các chữ số huấn luyện tách được, giống như các khối u. Khi đó ước lượng không phạt không tồn tại, và lại cần đến số hạng phạt.

::: check chk:clf-irls
1. Hãy tìm biến đáp ứng làm việc $z_i$ khi $\eta_i = 0$ và $y_i = 1$.
2. Vì sao phép kiểm tra gradient có thể dừng IRLS trên các lớp tách được, dù không tồn tại điểm cực đại nào?
3. Hãy chứng minh rằng $\operatorname{softmax}(\eta + c \mathbf{1}) = \operatorname{softmax}(\eta)$ với mọi số $c$.
:::
