---
title: FFT trong dấu phẩy động
source: content/C1-numerical-analysis/05-trigonometric-fft/07-tgi-rounding.md
source_hash: "687d7fd4"
translator: agent
reviewed_by: ""
---

FFT làm ít phép toán hơn tổng trực tiếp rất nhiều. Liệu nó có phải trả giá cho tốc độ bằng độ chính xác không? Mỗi đầu ra của FFT đi qua $\log_2 N$ phép toán cánh bướm, trong khi mỗi đầu ra của tổng trực tiếp là một tổng của $N$ tích. Chương 1 đã chỉ ra rằng sai số của phép lấy tổng đệ quy có thể tăng theo số số hạng (@thm:flp-recursive-sum). Vậy ta dự đoán FFT là phương pháp chính xác hơn trong hai phương pháp, và đúng là như vậy.

## Cận sai số

Mỗi giai đoạn của FFT cơ số 2 áp dụng $N/2$ phép toán cánh bướm. Viết dưới dạng ma trận, một phép toán cánh bướm với $\lvert w \rvert = 1$ bằng $\sqrt{2}$ lần một ánh xạ unita của $\mathbb{C}^{2}$, nên mỗi giai đoạn bằng $\sqrt{2}$ lần một ma trận unita, và nó không khuếch đại sai số tương đối theo chuẩn 2. Trong mô hình chuẩn của @def:flp-standard-model, một phép toán cánh bướm được tính có sai số tương đối vài đơn vị $u$, cùng với sai số $\mu$ của hệ số xoay được tính. Qua $\log_2 N$ giai đoạn, các sai số tương đối này cộng lại. Higham [@higham2002] làm cho điều này chính xác. Nếu các hệ số xoay được tính có sai số không quá $\mu$ thì biến đổi được tính $\hat{y}$ của $x$ thỏa mãn
$$ \frac{\lVert \hat{y} - y \rVert_2}{\lVert y \rVert_2} \le \frac{\eta \log_2 N}{1 - \eta \log_2 N}, \qquad \eta = \mu + \gamma_4 (\sqrt{2} + \mu), \qquad \gamma_4 = \frac{4u}{1 - 4u} . $$ {#eq:tgi-fft-error}
Với các hệ số xoay chính xác, $\mu$ là một bội nhỏ của $u$, và cận vào khoảng $10 u \log_2 N$. Với $N = 2^{20}$, giá trị này là $200 u \approx 2 \cdot 10^{-14}$. Phép thử của gói Go kiểm tra phép biến đổi đi rồi về so với $10 u \log_2 N$.

Với tổng trực tiếp, @thm:flp-recursive-sum chặn sai số của mỗi đầu ra bởi khoảng $N u \sum_j \lvert x_j \rvert \le N^{3/2} u \lVert x \rVert_2$. Cộng các bình phương trên $N$ đầu ra và chia cho $\lVert y \rVert_2 = \sqrt{N} \lVert x \rVert_2$, đẳng thức đúng theo @prop:cip-dft-unitary, ta được một cận tương đối cỡ $N^{3/2} u$. Vậy cận trong trường hợp xấu nhất của tổng trực tiếp tăng như một lũy thừa của $N$, còn cận của FFT tăng như $\log N$.

## Một phép đo

Các cận loại này là bi quan, vì các sai số làm tròn có dấu ngẫu nhiên và triệt tiêu nhau một phần. @fig:tgi-rounding đo sai số của một phép biến đổi theo sau bởi biến đổi ngược của nó với các vectơ phức ngẫu nhiên.

::: figure fig:tgi-rounding {fig=c1-tgi-rounding width=0.95}
Sai số tương đối $\lVert x' - x \rVert_2/\lVert x \rVert_2$, theo đơn vị $u$, của một phép biến đổi theo sau bởi biến đổi ngược của nó với một vectơ phức ngẫu nhiên $x$ độ dài $N$, trên các thang lũy thừa của mười. FFT (màu nhấn, $N = 4, \dots, 2^{16}$) có sai số từ $0.8u$ đến $4.4u$, tăng như $\log N$. Tổng trực tiếp (màu đen, $N$ đến $2^{12}$) đạt $13.9u$ tại $N = 4096$, tăng như $\sqrt{N}$.
:::

Sai số đo được của FFT thấp hơn cận @eq:tgi-fft-error rất nhiều và tăng chậm gần như $\log_2 N$: nó là $2.1u$ tại $N = 64$ và $4.4u$ tại $N = 65536$. Tổng trực tiếp tăng như $\sqrt{N}$, mức tăng điển hình của một tổng $N$ số hạng với các sai số làm tròn ngẫu nhiên, và tại $N = 4096$, nó đã tệ hơn FFT 4 lần. Tốc độ và độ chính xác đi cùng nhau.

Cận này là theo chuẩn. Một phản ví dụ cho thấy rằng nó không nói gì về các phần tử nhỏ. Trong @fig:tgi-coefficients, các hệ số của $e^{\sin x}$ với $k \ge 16$ nhỏ hơn $10^{-18}$ trong số học chính xác, nhưng các hệ số được tính phân tán gần $10^{-16}$. Sai số tương đối của chúng là 100 phần trăm hoặc hơn, trong khi sai số của cả vectơ, đo so với các phần tử lớn nhất của nó, là vài đơn vị $u$. Tương tự, đạo hàm phổ được tính của @sec:tgi-spectral không thể xuống dưới $10^{-14}$, và sau đó sai số tăng chậm theo $N$, như @fig:tgi-spectral cho thấy.

## Các hệ số xoay

Hàm Go tính mỗi hệ số $e^{-2\pi i k/m}$ từ một côsin và một sin, điều này cho $\mu$ cỡ $u$ trong @eq:tgi-fft-error. Một lối tắt hấp dẫn là dùng hệ thức truy hồi $w^{k + 1} = w \cdot w^{k}$.

::: pitfall pit:tgi-twiddle-recurrence
Đừng tính các hệ số xoay bằng phép nhân lặp. Sai số của $w^{k}$ tính bằng hệ thức truy hồi tăng như $k u$. Đo trên $k < N/2$, nó đạt $1.8 \cdot 10^{-14}$ với $N = 2^{10}$, $6.8 \cdot 10^{-13}$ với $N = 2^{16}$ và $2.3 \cdot 10^{-11}$ với $N = 2^{20}$, khoảng $2 \cdot 10^{5} u$. Khi đó $\mu$ chiếm ưu thế trong @eq:tgi-fft-error và FFT mất độ chính xác. Hãy tính trực tiếp từng hệ số, hoặc dùng một hệ thức truy hồi khởi động lại từ một giá trị trực tiếp sau mỗi vài bước.
:::

::: check chk:tgi-rounding
1. Tính cận $10 u \log_2 N$ với $N = 2^{30}$ trong độ chính xác kép.
2. Vì sao một giai đoạn gồm $N/2$ phép toán cánh bướm không khuếch đại sai số tương đối theo chuẩn 2?
3. Một biến đổi có các phần tử $F_0 = 10^{3}$ và $F_5 = 10^{-12}$. Bạn có thể kỳ vọng khoảng bao nhiêu chữ số đúng trong $F_5$ được tính?
:::
