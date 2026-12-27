---
title: "Ký hiệu có không điểm và bước nhảy"
source: content/N24-integral-equations/10-toeplitz-szego/09-tplz-singular.md
source_hash: "cb213a26"
translator: agent
reviewed_by: ""
---

Định lý giới hạn mạnh cần một lôgarit $b = \log a$ với $\sum_k |k| \, |b_k|^2 < \infty$. Nếu $a$ có một không điểm hoặc một bước nhảy trên đường tròn, thì điều kiện này không thỏa mãn. Với một ký hiệu $a \ge 0$ như vậy, định lý giới hạn thứ nhất vẫn đúng, nhưng $D_n / G^n$ không có giới hạn hữu hạn khác 0. Trong các trường hợp đơn giản, thương này tăng hoặc giảm như một lũy thừa của $n$.

## Một không điểm

::: proposition prop:tplz-singular-example (Một không điểm bậc hai) {lean="none: thư viện không có định thức Toeplitz của một ký hiệu; định thức của ma trận này là một bài tập của chương trong Lean"}
Với $a = |1 - z|^2 = 2 - z - \frac1z$, ta có $G(a) = 1$ và $D_n(a) = n + 1$ với mỗi $n \ge 0$.
:::

::: proof
Theo @ex:tplz-one-minus-z, trung bình của $\log a = 2 \log |1 - z|$ bằng 0, nên $G(a) = 1$. Ma trận $T_n(a)$ có số 2 trên đường chéo và $-1$ trên hai đường chéo bên cạnh. Như trong @eq:tplz-recursion, khai triển theo hàng đầu tiên cho $D_n = 2 D_{n-1} - D_{n-2}$ với $n \ge 2$. Vậy các hiệu $D_n - D_{n-1}$ đều bằng $D_1 - D_0 = 2 - 1 = 1$, và $D_n = n + 1$.
:::

Các giá trị nhỏ nhất trong @ex:tplz-first-opening là một chứng minh thứ hai. Ta cũng có thể thấy vì sao một lũy thừa của $n$ xuất hiện. Với ký hiệu này, $b = 2 \operatorname{Re} \log(1 - z)$ có các hệ số $b_k = - \frac{1}{|k|}$ với $k \ne 0$. Vậy tổng trong định lý giới hạn mạnh là $\sum_{k \ge 1} \frac1k = \infty$. Một ma trận cỡ $n$ chỉ chứa các hệ số với $|k| < n$. Nếu ta dừng tổng ở $n$, ta được $e^{1 + 1/2 + \dots + 1/n}$, và số này là $n$ nhân với một nhân tử hội tụ. Đây không phải là một chứng minh, nhưng nó cho lũy thừa đúng.

## Một không điểm và một bước nhảy tại cùng một điểm

Có hai loại điểm kỳ dị quan trọng. Một không điểm hoặc một cực điểm có dạng $|1 - z|^{2\alpha}$. Một bước nhảy có dạng $e^{i\beta(\theta - \pi)}$ với $0 < \theta < 2\pi$, nhận giá trị $e^{-i\pi\beta}$ ở một phía của $z = 1$ và $e^{i\pi\beta}$ ở phía kia. Gộp lại, chúng là
$$ \omega_{\alpha, \beta}(e^{i\theta}) = |1 - e^{i\theta}|^{2\alpha} \, e^{i\beta(\theta - \pi)} , \qquad 0 < \theta < 2\pi , $$ {#eq:tplz-pure}
với các số phức $\alpha$ và $\beta$. Với $\operatorname{Re} \alpha > - \frac12$, hàm này khả tích.

Ta lặp lại phép tính với tổng ở trên. Lôgarit của nhân tử thứ nhất có các hệ số $- \frac{\alpha}{|k|}$. Theo @ex:tplz-hilbert, hàm $i(\pi - \theta)$ có các hệ số $\frac1k$, nên lôgarit của nhân tử thứ hai có các hệ số $- \frac{\beta}{k}$. Do đó
$$ k \, b_k \, b_{-k} = k \Big( - \frac{\alpha}{k} - \frac{\beta}{k} \Big) \Big( - \frac{\alpha}{k} + \frac{\beta}{k} \Big) = \frac{\alpha^2 - \beta^2}{k} \qquad (k \ge 1) . $$ {#eq:tplz-exponent}
Tổng đến $n$ gần với $(\alpha^2 - \beta^2) \log n$. Vì vậy ta dự đoán rằng $D_n / G^n$ có dáng điệu như $n^{\alpha^2 - \beta^2}$. Một không điểm làm cho các định thức tăng, và một bước nhảy với $\beta$ thực làm cho chúng giảm. Hai tác động này có thể triệt tiêu nhau. Hàm $1 - z$ là $\omega_{1/2, 1/2}$, nên số mũ bằng 0, và quả thật $D_n(1 - z) = 1$ với mọi $n$.

::: example ex:tplz-jump (Một bước nhảy)
Cho $\alpha = 0$ và $\beta = \frac12$. Ký hiệu $e^{i(\theta - \pi)/2}$ chạy qua một nửa đường tròn đơn vị rồi nhảy từ $i$ về $-i$ tại $z = 1$. Các hệ số của nó là $a_k = \frac{1}{\pi (1/2 - k)}$, và $G = e^{b_0} = 1$. Chương trình cho các định thức, và hàng cuối so sánh chúng với lũy thừa dự đoán $n^{-1/4}$.

| $n$ | 4 | 8 | 16 | 32 | 64 | 128 |
| --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 0.45565 | 0.38343 | 0.32248 | 0.27119 | 0.22804 | 0.19176 |
| $n^{1/4} D_n$ | 0.64438 | 0.64485 | 0.64496 | 0.64499 | 0.64500 | 0.64500 |

Vậy $D_n$ gần với $0.645 \, n^{-1/4}$. @exr:tplz-jump-power chứng minh lũy thừa $n^{-\beta^2}$ với mỗi $\beta$ không nguyên.
:::

::: algorithm alg:tplz-power (Lũy thừa của n)
Đầu vào: một hàm `a` trả về các hệ số Fourier của một ký hiệu có $G = 1$, và một cỡ $n$. Đầu ra: hệ số góc của $\log |D_n|$ theo $\log n$, tính từ hai cỡ $n$ và $2n$. Đây là hàm `Power` của gói `examples/N24/toeplitz`.

```go file=examples/N24/toeplitz/toeplitz.go region=power
d, e := cmplx.Abs(Det(a, n)), cmplx.Abs(Det(a, 2*n))
return math.Log(e/d) / math.Ln2
```
:::

Với bước nhảy, các hệ số góc là $-0.24896$, $-0.24993$ và $-0.25000$ khi $n = 4$, $16$ và $64$. Với không điểm bậc hai, chúng là $0.848$, $0.957$ và $0.989$. Chúng tiến tới 1 chậm hơn, vì $D_n = n + 1$ không đúng bằng một bội của $n$. @fig:tplz-growth cho thấy ba kiểu tăng.

::: figure fig:tplz-growth {fig=n24-tplz-growth width=0.8}
Các số $D_n / G^n$ với thang lôgarit trên cả hai trục. Từ trên xuống dưới: một ký hiệu có không điểm bậc hai, $|1 - z|^2$; một ký hiệu không có không điểm và không có bước nhảy, $\frac52 - z - \frac1z$; một ký hiệu có bước nhảy, $e^{i(\theta - \pi)/2}$. Khi $n$ lớn, các hệ số góc là 1, 0 và $-\frac14$.
:::

## Khẳng định tổng quát

Michael Fisher và Robert Hartwig nghiên cứu các ký hiệu như vậy cho những câu hỏi của vật lý, và năm 1968 họ đã nêu dự đoán về lũy thừa của $n$ [@fisherhartwig1969]. Một ký hiệu có thể có nhiều điểm kỳ dị $z_1, \dots, z_R$ trên đường tròn.

::: definition def:tplz-fisher-hartwig (Ký hiệu Fisher-Hartwig)
Một **ký hiệu Fisher-Hartwig** là một hàm có dạng
$$ a(z) = e^{V(z)} \prod_{j=1}^{R} \omega_{\alpha_j, \beta_j} \Big( \frac{z}{z_j} \Big) , $$ {#eq:tplz-fisher-hartwig}
trong đó $V$ là một hàm trên $\mathbb{T}$ có đạo hàm mọi cấp, $z_1, \dots, z_R$ là các điểm khác nhau của đường tròn, và $\alpha_j, \beta_j \in \mathbb{C}$ với $\operatorname{Re} \alpha_j > - \frac12$.
:::

Định lý sau là của Torsten Ehrhardt. Percy Deift, Alexander Its và Igor Krasovsky đã đưa ra một chứng minh thứ hai. Ta phát biểu định lý theo dạng trong [@deiftitskrasovsky2011, Định lý 1.1].

::: theorem thm:tplz-fisher-hartwig (Định thức của các ký hiệu Fisher-Hartwig) {lean="none: thư viện không có định thức Toeplitz của một ký hiệu, và cuốn sách phát biểu định lý này mà không chứng minh"}
Cho $a$ là ký hiệu @eq:tplz-fisher-hartwig. Giả sử $|\operatorname{Re} \beta_j - \operatorname{Re} \beta_k| < 1$ với mọi $j, k$, và giả sử không có số nào trong các số $\alpha_j + \beta_j$ và $\alpha_j - \beta_j$ là số nguyên âm. Khi đó có một số $E \ne 0$ với
$$ \lim_{n \to \infty} \frac{D_n(a)}{G^n \, n^{\delta}} = E , \qquad G = e^{V_0} , \qquad \delta = \sum_{j=1}^{R} (\alpha_j^2 - \beta_j^2) . $$ {#eq:tplz-power-law}
:::

Nguồn này cũng cho $E$ bằng một công thức. Với $V = 0$ và một điểm có $\alpha = 1$ và $\beta = 0$, ta có $E = 1$ theo @prop:tplz-singular-example. Nếu mọi $\alpha_j$ và $\beta_j$ đều bằng 0, thì khẳng định này là định lý giới hạn mạnh cho các ký hiệu trơn.

Điều kiện về các số $\beta_j$ có lý do của nó. Một ký hiệu có thể có nhiều dạng @eq:tplz-fisher-hartwig khác nhau. Ta có thể cộng 1 vào một $\beta_j$ và trừ 1 khỏi một $\beta_j$ khác, và khi đó hàm chỉ thay đổi một nhân tử hằng. Nói chung số mũ $\delta$ thay đổi, nên không phải dạng nào cũng cho lũy thừa đúng. Nếu phần thực của các $\beta_j$ khác nhau ít hơn 1, thì dạng ấy cho phần thực lớn nhất của $\delta$ trong tất cả các dạng. Trong trường hợp còn lại, trước hết ta chuyển sang một dạng có $\operatorname{Re} \delta$ lớn nhất. Nếu phần thực của các $\beta_j$ trong dạng này khác nhau ít hơn 1, ta có thể dùng định lý cho dạng này. Nếu hai trong số các phần thực khác nhau đúng 1, thì có nhiều dạng cùng đạt giá trị lớn nhất. Estelle Basor và Craig Tracy đã nêu dự đoán cho trường hợp này, và [@deiftitskrasovsky2011] chứng minh điều đó. Số mũ khi ấy là số mũ lớn nhất, và hằng số là một tổng gồm một số hạng cho mỗi dạng đạt số mũ đó, với các nhân tử phụ thuộc vào $n$.

Các định lý này không bao quát mọi ký hiệu thuộc loại này. Theo dạng mà [@deiftitskrasovsky2011] phát biểu (đọc vào tháng 12 năm 2026), chúng bỏ qua trường hợp có vô hạn điểm kỳ dị, và các điểm mà tại đó $\alpha_j + \beta_j$ hoặc $\alpha_j - \beta_j$ là một số nguyên âm.

::: pitfall pit:tplz-sign (Dấu và không điểm)
Hãy đọc các quy ước về dấu trước khi bạn dùng một công thức từ một cuốn sách khác. Có tác giả viết $\alpha$ thay cho $2\alpha$ của ta, hoặc $-\beta$ thay cho $\beta$ của ta. Số mũ $\alpha^2 - \beta^2$ không phân biệt dấu của $\beta$, nhưng hằng số $E$ có thể phụ thuộc vào dấu này khi có nhiều điểm. Một không điểm của $a$ trên đường tròn không làm cho $D_n$ nhỏ. Với $|1 - z|^2$, các định thức tăng, mặc dù trung bình nhân bằng 1.
:::

::: check chk:tplz-singular
1. Lũy thừa nào của $n$ ứng với $|1 - z|^4$, và lũy thừa nào ứng với $|1 - z|^{-1/2}$?
2. Cho $a = |1 - z^2|^2 = 2 - z^2 - z^{-2}$. Tìm các điểm kỳ dị, $\alpha_j$, $\beta_j$ và $\delta$. So sánh với $D_n = \big( \frac n2 + 1 \big)^2$ khi $n$ chẵn.
3. Với $a(z) = z$, các định thức bằng 0. Viết $z$ dưới dạng @eq:tplz-pure với một nhân tử hằng. Giả thiết nào của @thm:tplz-fisher-hartwig không thỏa mãn?
:::
