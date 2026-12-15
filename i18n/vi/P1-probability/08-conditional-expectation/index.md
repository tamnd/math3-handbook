---
title: Phân phối có điều kiện và kỳ vọng có điều kiện
source: content/P1-probability/08-conditional-expectation/index.md
source_hash: "e6acf942"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc cân đối, rồi tung một đồng xu cân đối số lần bằng số con xúc xắc chỉ. Cho $N$ là số trên con xúc xắc và $H$ là số lần ra mặt ngửa. Trung bình bạn được bao nhiêu lần mặt ngửa? Bạn có thể tìm phân phối của $H$ trước. Với mỗi $h$ bạn phải cộng trên sáu mặt, $\mathbb{P}(H = h) = \frac16 \sum_{n=1}^{6} \binom{n}{h} 2^{-n}$, rồi tính $\sum_h h \, \mathbb{P}(H = h)$. Đó là cả một trang phân số.

Có một cách ngắn hơn. Giả sử bạn đã biết con xúc xắc. Nếu nó chỉ $n$, bạn tung $n$ lần, và số lần mặt ngửa trung bình là $\frac{n}{2}$. Vậy trung bình là $\frac12$ trong nhóm các ván mà con xúc xắc chỉ 1, là 1 trong nhóm mà con xúc xắc chỉ 2, và cứ thế đến 3. Mỗi nhóm có trọng số $\frac16$, nên trung bình của mọi ván là trung bình của các trung bình nhóm:
$$ \mathbb{E}[H] = \frac16 \Big( \frac12 + 1 + \frac32 + 2 + \frac52 + 3 \Big) = \frac{21}{12} = \frac74 . $$
@fig:ce-tower cho thấy hai bước. Trước hết ta lấy trung bình trong mỗi nhóm, rồi lấy trung bình các trung bình nhóm.

::: figure fig:ce-tower {fig=p1-tower width=1}
Lấy trung bình theo hai bước. (a) Với mỗi mặt $n$ của con xúc xắc, phân phối của số lần mặt ngửa trong $n$ lần tung, với kỳ vọng $\frac{n}{2}$ được đánh dấu bằng một tam giác. (b) Sáu trung bình nhóm, mỗi trung bình có trọng số $\frac16$. Trung bình của chúng là $\frac74$, số lần mặt ngửa trung bình.
:::

Trung bình nhóm $\frac{n}{2}$ là kỳ vọng có điều kiện của $H$ khi biết $N = n$. Nó là một hàm của $n$. Khi ta đặt $N$ ngẫu nhiên vào chỗ của $n$, ta được biến ngẫu nhiên $\frac{N}{2}$, kỳ vọng có điều kiện của $H$ khi biết $N$. Phép tính ở trên nói rằng kỳ vọng của biến ngẫu nhiên này là kỳ vọng của $H$. Đây là quy tắc tháp, và nó là công cụ được dùng nhiều nhất trong chương này.

Chương này xây dựng các ý tưởng đó theo thứ tự. Mục 1 và 2 định nghĩa phân phối của $Y$ khi biết $X = x$, trước hết khi $X$ rời rạc, rồi khi $(X, Y)$ có mật độ. Mục 3 biến $\mathbb{E}[Y \mid X = x]$ thành biến ngẫu nhiên $\mathbb{E}[Y \mid X]$ và chứng minh quy tắc tháp. Mục 4 tách một phương sai thành độ phân tán bên trong các nhóm và độ phân tán giữa các nhóm. Mục 5 cho thấy $\mathbb{E}[Y \mid X]$ là dự đoán tốt nhất của $Y$ từ $X$, và nó là một phép chiếu trực giao, như trong đại số tuyến tính. Mục 6 nêu định nghĩa tổng quát và giải thích vì sao lấy điều kiện theo một biến cố có xác suất 0 cần cẩn thận. Mục 7 áp dụng tất cả những điều này cho các tổng có số số hạng ngẫu nhiên, chẳng hạn $H$ ở trên.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính một hàm khối xác suất có điều kiện từ một bảng, và một mật độ có điều kiện từ một mật độ đồng thời, và dùng chúng trong công thức xác suất toàn phần và công thức Bayes;
- tính $\mathbb{E}[Y \mid X = x]$ như một hàm của $x$, và giải thích vì sao $\mathbb{E}[Y \mid X]$ là một biến ngẫu nhiên;
- chứng minh và dùng quy tắc tháp $\mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y]$, và giải bài toán bằng cách lấy điều kiện theo bước đầu tiên;
- tách một phương sai bằng công thức phương sai có điều kiện $\operatorname{Var}(Y) = \mathbb{E}[\operatorname{Var}(Y \mid X)] + \operatorname{Var}(\mathbb{E}[Y \mid X])$;
- giải thích vì sao $\mathbb{E}[Y \mid X]$ là dự đoán tốt nhất của $Y$ theo bình phương trung bình, và vẽ nó như một phép chiếu;
- phát biểu định nghĩa tổng quát của kỳ vọng có điều kiện, và giải thích nghịch lý Borel và Kolmogorov;
- tính kỳ vọng và phương sai của một tổng có số số hạng ngẫu nhiên bằng đẳng thức Wald.

## Kiến thức cần có

Từ Chương 2, bạn cần xác suất có điều kiện, công thức xác suất toàn phần và công thức Bayes (@def:conditional-probability, @thm:total-probability, @thm:bayes). Từ Chương 3 và 4, bạn cần hàm khối xác suất, mật độ, kỳ vọng, luật của nhà thống kê vô thức và phương sai (@def:pmf, @def:density, @def:expectation-discrete, @def:expectation-density, @thm:lotus, @def:variance). Từ Chương 7, bạn cần hàm khối xác suất đồng thời và mật độ đồng thời, phân phối biên, tính độc lập của các biến ngẫu nhiên, hiệp phương sai và phân phối chuẩn hai chiều (@def:joint-density, @def:marginal, @def:independent-random-variables, @def:covariance, @def:bivariate-normal). Mục 5 dùng tích trong và phép chiếu trực giao từ A1, Chương 10 (@def:inner-product-space, @def:orthogonal-projection, @thm:best-approximation), nhưng nó giải thích những gì nó cần.
