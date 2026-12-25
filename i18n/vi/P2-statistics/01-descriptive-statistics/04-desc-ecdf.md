---
title: Hàm phân phối thực nghiệm
source: content/P2-statistics/01-descriptive-statistics/04-desc-ecdf.md
source_hash: "cb639586"
translator: agent
reviewed_by: ""
---

Mỗi số tóm tắt của hai mục trước giữ lại một phần của dữ liệu. Một hàm giữ lại toàn bộ dữ liệu, chỉ trừ thứ tự: với mỗi $x$, tỉ lệ của mẫu nằm tại hoặc dưới $x$. P1 Chương 3 đã vẽ nó cho 20 khoảng thời gian chờ mô phỏng. Ở đây nó trở thành ước lượng chính của $F$.

## Định nghĩa

::: definition def:desc-ecdf (Hàm phân phối thực nghiệm)
Cho $X_1, \ldots, X_n$ là một mẫu. **Hàm phân phối thực nghiệm** của nó là
$$ F_n(x) = \frac1n \sum_{i=1}^n \mathbf{1}\{X_i \le x\} , \qquad x \in \mathbb{R} . $$
:::

::: lean def:desc-ecdf
:::

Với mỗi kết cục $\omega$, $x \mapsto F_n(x)$ là một hàm bậc thang. Nó bằng 0 bên trái $X_{(1)}$, bằng 1 từ $X_{(n)}$ trở đi, và nhảy một lượng $\frac{m}{n}$ tại một giá trị xuất hiện $m$ lần trong mẫu. Nó không giảm, liên tục bên phải, và có các giới hạn 0 và 1. Vậy nó là một [[distribution-function|hàm phân phối]]. Nó là hàm phân phối của một giá trị được chọn ngẫu nhiên từ dữ liệu, mỗi vị trí trong $n$ vị trí có xác suất $\frac1n$. Ta gọi phân phối này là phân phối thực nghiệm của mẫu. @fig:desc-ecdf-steps vẽ $F_{10}$ cho dữ liệu giấc ngủ.

::: figure fig:desc-ecdf-steps {fig=p2-desc-ecdf-steps width=1}
Hàm phân phối thực nghiệm của dữ liệu giấc ngủ. Nó nhảy $\frac{1}{10}$ tại mỗi giá trị và nhảy $\frac{2}{10}$ tại 1.3, giá trị xuất hiện hai lần. Mỗi bậc đóng ở bên trái và mở ở bên phải. Các đường nét đứt cho ta đọc $F_{10}(1) = 0.3$ và phân vị mẫu bậc $0.5$, tức là 1.3.
:::

::: example ex:desc-ecdf-three-points (Ba giá trị của hàm giấc ngủ)
Với dữ liệu giấc ngủ của @fig:desc-ecdf-steps, có ba giá trị nằm tại hoặc dưới 1: 0.0, 0.8 và 1.0. Vậy $F_{10}(1) = 0.3$. Có sáu giá trị nằm tại hoặc dưới 1.3, nên $F_{10}(1.3) = 0.6$, trong khi $F_{10}(1.29) = 0.4$. Có chín giá trị nằm tại hoặc dưới 2.4, nên $F_{10}(3) = 0.9$.
:::

Các số tóm tắt của Mục 2 và 3 là các số tóm tắt của phân phối thực nghiệm. Kỳ vọng của nó là $\int x \, dF_n(x) = \frac1n \sum_i X_i = \overline{X}_n$, và phương sai của nó là $\hat{\sigma}_n^2$. Hàm phân vị của nó là phân vị mẫu.

::: proposition prop:desc-ecdf-quantile (Phân vị mẫu là một phân vị của phân phối thực nghiệm)
Với $0 < p \le 1$ và $k = \lceil np \rceil$, $\inf \{ x : F_n(x) \ge p \} = X_{(k)}$.
:::

::: proof
Số $n F_n(x)$ các giá trị của mẫu không quá $x$ là một số tự nhiên. Vậy $F_n(x) \ge p$ khi và chỉ khi $n F_n(x) \ge \lceil np \rceil = k$, và điều này đúng khi và chỉ khi $X_{(k)} \le x$. Vậy tập $\{ x : F_n(x) \ge p \}$ là $[X_{(k)}, \infty)$, và điểm nhỏ nhất của nó là $X_{(k)}$.
:::

::: lean prop:desc-ecdf-quantile
:::

Điều này cho một quy tắc chung để xây dựng các ước lượng. Nếu một số $T(F)$ mô tả phân phối, như kỳ vọng của nó, một phân vị hay $\mathbb{P}(X > 3)$, thì $T(F_n)$ ước lượng số đó. Quy tắc này được gọi là nguyên lý thế vào. Chương 9 áp dụng nó lần thứ hai, cho phân phối của một ước lượng, và gọi kết quả là bootstrap.

## Từng điểm một

Cố định một điểm $x$. Khi đó $n F_n(x)$ là số lần thành công trong $n$ phép thử độc lập, mỗi phép thử có xác suất $F(x)$. Đó là tất cả những gì ta cần cho các kết quả đầu tiên.

::: proposition prop:desc-ecdf-moments (Kỳ vọng và phương sai của hàm phân phối thực nghiệm)
Cho $X_1, \ldots, X_n$ là một mẫu độc lập cùng phân phối từ $F$, và cố định $x$. Khi đó $n F_n(x)$ có phân phối nhị thức với các tham số $n$ và $F(x)$. Vậy
$$ \mathbb{E}[F_n(x)] = F(x), \qquad \operatorname{Var}(F_n(x)) = \frac{F(x) \bigl(1 - F(x)\bigr)}{n} \le \frac{1}{4n} . $$
:::

::: proof
Các biến chỉ thị $\mathbf{1}\{X_i \le x\}$ độc lập, vì chúng là hàm của các biến độc lập, và mỗi biến bằng 1 với xác suất $F(x)$. Tổng của chúng có phân phối nhị thức với các tham số $n$ và $F(x)$, với kỳ vọng $nF(x)$ và phương sai $nF(x)(1 - F(x))$. Chia kỳ vọng cho $n$ và phương sai cho $n^2$. Cận trên đúng vì $t(1 - t) \le \frac14$ với mọi $t$.
:::

::: lean prop:desc-ecdf-moments
:::

Vậy trung bình $F_n(x)$ đúng, và độ lệch chuẩn của nó không quá $\frac{1}{2\sqrt n}$. Với 100 giá trị, $F_n(x)$ thường cách $F(x)$ không quá 0.05, và với 10000 giá trị thì không quá 0.005. Sai số lớn nhất ở chỗ $F(x)$ gần $\frac12$ và nhỏ nhất ở các đuôi, nơi cả $F$ lẫn $1 - F$ đều nhỏ.

::: theorem thm:desc-ecdf-pointwise (Hội tụ tại mỗi điểm)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với hàm phân phối $F$, và cố định $x$. Khi đó $F_n(x) \to F(x)$ hầu chắc chắn, và $F_n(x^-) \to F(x^-)$ hầu chắc chắn, trong đó $G(x^-)$ là giới hạn bên trái của $G$ tại $x$.
:::

::: proof
Các biến chỉ thị $\mathbf{1}\{X_i \le x\}$ độc lập cùng phân phối, bị chặn, và có kỳ vọng $F(x)$. Theo luật mạnh số lớn, @thm:strong-law, trung bình $F_n(x)$ của chúng hội tụ hầu chắc chắn về $F(x)$. Đây là @cor:lln-frequency cho biến cố $\{X \le x\}$. Với khẳng định thứ hai, dùng các biến chỉ thị $\mathbf{1}\{X_i < x\}$, với kỳ vọng $\mathbb{P}(X_1 < x) = F(x^-)$. Trung bình của chúng là $F_n(x^-)$, giới hạn bên trái của hàm bậc thang tại $x$.
:::

::: lean thm:desc-ecdf-pointwise
:::

@fig:desc-ecdf-converge cho thấy định lý hoạt động với các mẫu chuẩn cỡ 10, 100 và 1000. Hàm bậc thang tiến gần đường cong của $\Phi$ tại mọi điểm, không chỉ tại một điểm. Định lý như đã phát biểu yếu hơn bức hình. Nó cho một biến cố xác suất 1 với mỗi $x$, và có không đếm được các điểm. Một họ đếm được các điểm thì không có vấn đề gì: giao của đếm được các biến cố xác suất 1 có xác suất 1. Vậy $F_n(q) \to F(q)$ đồng thời với mọi $q$ hữu tỉ, hầu chắc chắn. Bước đi từ một tập đếm được đến toàn bộ đường thẳng, với một khoảng cách đều, là chủ đề của Mục 5.

::: figure fig:desc-ecdf-converge {fig=p2-desc-ecdf-converge width=1}
Các hàm phân phối thực nghiệm của các mẫu chuẩn tắc mô phỏng cỡ 10, 100 và 1000, với đường cong $\Phi$ vẽ nét đứt. Một đoạn ngắn màu đậm đánh dấu khoảng cách theo chiều dọc lớn nhất $D_n$ giữa các bậc và đường cong. Nó vào khoảng 0.15, 0.06 và 0.03.
:::

::: pitfall pit:desc-ecdf-not-density (Các bậc thang không phải là một mật độ)
Các bước nhảy của $F_n$ nằm tại dữ liệu, nên $F_n$ không có mật độ, ngay cả khi $F$ có. Đạo hàm của nó bằng 0 giữa các giá trị dữ liệu. Để ước lượng một mật độ, ta phải làm trơn, và Mục 6 chỉ ra cách làm. Hàm $F_n$ ước lượng $F$ tốt mà không cần làm trơn gì cả.
:::

::: check chk:desc-ecdf
1. Với dữ liệu 3, 1, 4, 1, 5, tìm $F_5(0)$, $F_5(1)$, $F_5(3.5)$ và $F_5(5)$.
2. Một mẫu 400 giá trị đến từ một phân phối có $F(2) = 0.3$. Tìm kỳ vọng và độ lệch chuẩn của $F_{400}(2)$.
3. Giải thích vì sao $\frac1n \sum_i \mathbf{1}\{X_i > x\} = 1 - F_n(x)$ hội tụ hầu chắc chắn về $1 - F(x)$.
:::
