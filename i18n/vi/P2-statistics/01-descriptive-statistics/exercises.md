---
title: Bài tập
source: content/P2-statistics/01-descriptive-statistics/exercises.md
source_hash: "e1e71f34"
translator: agent
reviewed_by: ""
---

::: exercise exr:desc-apples {level=1}
Lan cân tám quả táo từ cùng một cây, tính bằng gam: 152, 160, 148, 171, 155, 163, 149, 158. Tìm trung bình, trung vị, phương sai mẫu $s^2$, độ lệch chuẩn mẫu $s$, các tứ phân vị theo quy tắc của S13, và khoảng tứ phân vị.
:::

::: exercise exr:desc-sleep-box {level=1}
Vẽ biểu đồ hộp của dữ liệu giấc ngủ ở @ex:desc-sleep-data. Nêu bản tóm tắt năm số, hai rào và các đầu mút của râu. Sau đó vẽ biểu đồ hộp của cột thứ nhất ở @ex:desc-sleep-pairs, và so sánh hai biểu đồ.
:::

::: exercise exr:desc-horse-ecdf {level=1}
Với dữ liệu ngựa đá ở @ex:desc-horse-kicks, tìm $F_{200}(0)$, $F_{200}(1.5)$ và $F_{200}(3)$. Tìm các phân vị mẫu bậc $0.5$, $0.9$ và $0.99$.
:::

::: exercise exr:desc-median-pairs {level=2}
Bài tập này cho một chứng minh thứ hai của @prop:desc-median-minimizes.

1. Chứng minh rằng $\lvert a - c \rvert + \lvert b - c \rvert \ge b - a$ với $a \le b$, với dấu bằng khi và chỉ khi $a \le c \le b$.
2. Ghép $x_{(1)}$ với $x_{(n)}$, $x_{(2)}$ với $x_{(n-1)}$, và cứ thế. Dùng phần 1 cho mỗi cặp để tìm giá trị nhỏ nhất của $\sum_i \lvert x_i - c \rvert$ và tập các điểm đạt giá trị đó.
:::

::: exercise exr:desc-maximum {level=2}
Cho $X_1, \ldots, X_n$ là các thời gian chờ độc lập cùng phân phối với tham số 1, nên $F(x) = 1 - e^{-x}$ với $x \ge 0$.

1. Tìm hàm phân phối của $X_{(n)}$ và trung vị của nó với $n = 5$.
2. Chứng minh rằng giá trị nhỏ nhất $X_{(1)}$ là một thời gian chờ với tham số $n$.
3. Chứng minh rằng $\mathbb{P}(X_{(n)} - \ln n \le x) \to \exp(-e^{-x})$ với mọi số thực $x$ khi $n \to \infty$.
:::

::: exercise exr:desc-ecdf-covariance {level=2}
Cho $X_1, \ldots, X_n$ là một mẫu độc lập cùng phân phối từ $F$, và cho $x \le y$.

1. Chứng minh rằng $\operatorname{Cov}(F_n(x), F_n(y)) = \frac{F(x) (1 - F(y))}{n}$.
2. Tìm hệ số tương quan của $F_n(x)$ và $F_n(y)$ khi $F(x) = 0.2$ và $F(y) = 0.8$.
3. Giải thích bằng lời vì sao các sai số của $F_n$ tại hai điểm gần nhau tương quan mạnh.
:::

::: exercise exr:desc-variance-of-s2 {level=2}
Cho $X_1, \ldots, X_n$ là một mẫu độc lập cùng phân phối với kỳ vọng $\mu$, phương sai $\sigma^2$ và mômen trung tâm bậc bốn $\mu_4 = \mathbb{E}[(X - \mu)^4] < \infty$. Lấy $\mu = 0$, điều này không làm thay đổi gì.

1. Viết $(n - 1) S_n^2 = \sum_i X_i^2 - n \overline{X}_n^2$, và chứng minh rằng $\mathbb{E}[(\sum_i X_i^2)^2] = n \mu_4 + n(n-1) \sigma^4$.
2. Tìm $\mathbb{E}[\overline{X}_n^4]$ và $\mathbb{E}[\overline{X}_n^2 \sum_i X_i^2]$ theo cùng cách đó.
3. Suy ra rằng $\operatorname{Var}(S_n^2) = \frac1n \bigl( \mu_4 - \frac{n-3}{n-1} \sigma^4 \bigr)$, và rằng $\operatorname{Var}(S_n^2) = \frac{2\sigma^4}{n - 1}$ với một mẫu chuẩn.
:::

::: exercise exr:desc-reaction-times {level=2}
Tom đo thời gian phản xạ của mình mười lần, tính bằng mili giây: 212, 198, 225, 240, 205, 219, 2000, 231, 208, 222. Trong một lần thử, cậu nhìn đi chỗ khác.

1. Tìm trung bình, trung vị và các trung bình cắt tỉa ở $\alpha = 0.1$ và $\alpha = 0.2$.
2. Tìm $s$ và $1.4826 \cdot \operatorname{MAD}$.
3. Bỏ giá trị 2000 và tìm cùng các số tóm tắt đó cho chín giá trị còn lại. Những số tóm tắt nào thay đổi ít nhất?
:::

::: exercise exr:desc-kde-moments {level=2}
Cho $\hat{f}_h$ là ước lượng hạt nhân của dữ liệu $x_1, \ldots, x_n$ với hạt nhân chuẩn.

1. Chứng minh rằng $\hat{f}_h$ là hàm mật độ của $X^* + hZ$, trong đó $X^*$ là một giá trị được chọn ngẫu nhiên từ dữ liệu, $Z$ có phân phối chuẩn tắc, và $X^*$ và $Z$ độc lập.
2. Suy ra rằng phân phối có hàm mật độ $\hat{f}_h$ có kỳ vọng $\bar{x}$ và phương sai $\hat{\sigma}_n^2 + h^2$.
:::

::: exercise exr:desc-welford-run {level=2 compute=true}
Bài tập này dùng gói `examples/P2/describe`.

1. Rút $10^5$ giá trị $10^9 + Z$ với $Z$ có phân phối chuẩn tắc và một hạt giống cố định. Tính phương sai bằng `OnePass`, bằng `TwoPass` và bằng `Welford`. Để làm giá trị tham chiếu, trừ $10^9$ khỏi mỗi giá trị và dùng `TwoPass`.
2. Các số float64 gần $10^{23}$ cách nhau $2^{24}$. Dùng điều này để giải thích độ lớn của sai số của `OnePass`.
3. Trừ giá trị đầu tiên $x_1$ khỏi mọi giá trị trước khi dùng `OnePass`. Giải thích vì sao phương sai không thay đổi trong số học chính xác, và kiểm tra rằng sai số biến mất.
:::

::: exercise exr:desc-gc-continuous {level=3}
Cho $F$ liên tục.

1. Chứng minh rằng các điểm $t_j = F^{-1}(\frac{j}{k})$ thỏa mãn $F(t_j) = \frac{j}{k}$, và viết chứng minh của @thm:desc-glivenko-cantelli chỉ với $F_n(t_j)$.
2. Cho $F$ liên tục và tăng ngặt tại $q = F^{-1}(p)$, sao cho $F(q - \delta) < p < F(q + \delta)$ với mọi $\delta > 0$. Dùng định lý để chứng minh rằng phân vị mẫu bậc $p$ hội tụ hầu chắc chắn về $q$.
:::

::: exercise exr:desc-kde-consistent {level=3}
Cho $f$ là một hàm mật độ liên tục và bị chặn, và cho $K$ là hạt nhân chuẩn.

1. Dùng @prop:desc-kde-density và định lý hội tụ bị chặn để chứng minh rằng $\mathbb{E}[\hat{f}_h(x)] \to f(x)$ khi $h \to 0$.
2. Chứng minh rằng $\operatorname{Var}(\hat{f}_h(x)) \le \frac{\sup f}{nh} \int K^2$.
3. Suy ra rằng $\hat{f}_{h_n}(x) \to f(x)$ theo xác suất khi $h_n \to 0$ và $n h_n \to \infty$.
:::

::: exercise exr:desc-breakdown {level=3}
Điểm sụp đổ của một số tóm tắt là phần nhỏ nhất của $n$ giá trị mà khi thay đổi có thể dịch chuyển số tóm tắt đi xa tùy ý. Hãy tìm nó, như một hàm của $n$, cho trung bình, trung vị, trung bình cắt tỉa ở mức $\alpha$, độ lệch chuẩn mẫu, khoảng tứ phân vị của S13 và MAD. Những cách đo độ phân tán nào có thể bị làm thành 0 bằng cách thay đổi khoảng một nửa số giá trị?
:::

::: exercise exr:desc-dkw-hundred {level=3}
Cho $n = 100$.

1. Tìm nửa độ rộng của dải DKW ở $\alpha = 0.05$.
2. Bất đẳng thức Chebyshev và @prop:desc-ecdf-moments cho một nửa độ rộng $\varepsilon$ tại một điểm cố định $x$ với $\mathbb{P}(\lvert F_n(x) - F(x) \rvert > \varepsilon) \le 0.05$. Hãy tìm nó, và so sánh.
3. Tìm nửa độ rộng của dải cho mười hiệu số giờ ngủ. Dải có ích gì không với $n = 10$?
:::

::: exercise exr:desc-glivenko-free {level=4 source=glivenko1933}
Glivenko chứng minh @thm:desc-glivenko-cantelli cho một $F$ liên tục năm 1933. Bài tập này đi theo một con đường qua phân phối đều. Cho $G_n$ là hàm phân phối thực nghiệm của $n$ giá trị độc lập cùng phân phối đều trên $(0, 1)$.

1. Dùng lưới $u_j = \frac{j}{k}$ và tính đơn điệu của $G_n$ để chứng minh rằng $\sup_u \lvert G_n(u) - u \rvert \le \max_j \lvert G_n(u_j) - u_j \rvert + \frac1k$.
2. Suy ra rằng $\sup_u \lvert G_n(u) - u \rvert \to 0$ hầu chắc chắn.
3. Cho $F$ liên tục và $U_i = F(X_i)$. Chứng minh rằng các $U_i$ độc lập cùng phân phối đều, và rằng $F_n(x) = G_n(F(x))$ với mọi $x$ bên ngoài một biến cố xác suất 0, trong đó bây giờ $G_n$ thuộc về các $U_i$. Kết luận rằng $D_n \to 0$ hầu chắc chắn.
:::

::: exercise exr:desc-cantelli-any {level=4 source=cantelli1933}
Cantelli mở rộng định lý cho mọi $F$ trong cùng năm đó. Đây là một con đường ngắn qua trường hợp đều. Cho $U_1, U_2, \ldots$ độc lập cùng phân phối đều trên $(0, 1)$, và cho $X_i = F^{-1}(U_i)$ với một hàm phân phối $F$ bất kỳ.

1. Chứng minh rằng $X_1, X_2, \ldots$ độc lập cùng phân phối từ $F$, và rằng $\{X_i \le x\} = \{U_i \le F(x)\}$.
2. Suy ra $F_n(x) = G_n(F(x))$, trong đó $G_n$ là hàm phân phối thực nghiệm của các $U_i$, và $D_n \le \sup_u \lvert G_n(u) - u \rvert$.
3. Kết luận rằng định lý cho phân phối đều kéo theo định lý cho mọi $F$. Vì sao điều này chứng minh định lý cho mọi mẫu độc lập cùng phân phối từ $F$, chứ không chỉ cho các mẫu được tạo từ các giá trị đều?
:::

::: exercise exr:desc-dkw-consequences {level=4 source=massart1990}
Dùng @thm:desc-dkw với hằng số của Massart.

1. Chứng minh rằng $\sum_n \mathbb{P}(D_n > \varepsilon) < \infty$ với mọi $\varepsilon > 0$, và suy ra @thm:desc-glivenko-cantelli từ bổ đề thứ nhất của Borel và Cantelli, @thm:borel-cantelli-first.
2. Chứng minh rằng $\mathbb{E}[D_n] \le \sqrt{\frac{\pi}{2n}}$.
3. Chứng minh rằng với mọi $t > 0$, $\mathbb{P}(\sqrt{n} D_n > t) \le 2e^{-2t^2}$, nên $\sqrt{n} D_n$ bị chặn theo xác suất.
:::

## Cùng trao đổi

- Một người bạn nói: “Với một mẫu lớn, trung bình và trung vị trùng nhau, nên trung vị là vô dụng.” Khi nào điều này đúng, và khi nào nó sai?
- Vì sao biểu đồ hộp đánh dấu các giá trị nằm ngoài các rào, chứ không phải các giá trị cách trung bình quá hai độ lệch chuẩn?
- Định lý Glivenko-Cantelli không cần giả định nào về $F$. Nó không cho một nhà khoa học có 30 giá trị biết điều gì?
- Một chương trình vẽ một biểu đồ tần số ghép nhóm với 10 khoảng chia và một biểu đồ khác với 50 khoảng chia từ cùng dữ liệu, và chúng trông khác nhau. Biểu đồ nào đúng?
- Khi nào một hệ số tương quan 0.8 giữa hai biến là lý do để nghĩ rằng biến này gây ra biến kia?
