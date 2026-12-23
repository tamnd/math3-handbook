---
title: "Khi lasso tìm ra sự thật"
source: content/C5-data-analysis/04-ridge-lasso/07-rgl-recovery.md
source_hash: "b6d399d0"
translator: agent
reviewed_by: ""
---

Giả sử dữ liệu đến từ một mô hình tuyến tính có vectơ hệ số với ít phần tử khác không. Lasso gần nó đến mức nào, và khi nào nó tìm ra đúng các phần tử khác không? Mục này chứng minh một cận cho sai số của phép khớp, phát biểu hai kết quả sắc hơn, và kiểm tra chúng trên dữ liệu mô phỏng.

Cho $y = X\beta^* + \varepsilon$, trong đó $\beta^* \in \mathbb{R}^p$ chưa biết và $\varepsilon$ là nhiễu. Gọi $S$ là giá của $\beta^*$, tức tập các phần tử khác không của nó, và $k$ là cỡ của tập này. Số $p$ có thể lớn hơn $n$.

## Tốc độ chậm

::: theorem thm:rgl-slow-rate (Tốc độ chậm)
Cho $\hat\beta_\lambda$ cực tiểu hóa @eq:rgl-lasso, và giả sử $\lambda \ge 2 \lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$. Khi đó
$$ \frac{1}{n} \lVert X(\hat\beta_\lambda - \beta^*) \rVert^2 \le 3 \lambda \lVert \beta^* \rVert_1 . $$ {#eq:rgl-slow-rate}
:::

::: proof
Đặt $\Delta = \hat\beta_\lambda - \beta^*$. Khi đó $y - X\hat\beta_\lambda = \varepsilon - X\Delta$. Vì $\hat\beta_\lambda$ cực tiểu hóa $F$, ta có $F(\hat\beta_\lambda) \le F(\beta^*)$:
$$ \frac{1}{2n} \lVert \varepsilon - X\Delta \rVert^2 + \lambda \lVert \hat\beta_\lambda \rVert_1 \le \frac{1}{2n} \lVert \varepsilon \rVert^2 + \lambda \lVert \beta^* \rVert_1 . $$
Khai triển bình phương ở vế trái và giản ước $\lVert \varepsilon \rVert^2 / (2n)$. Ta được bất đẳng thức cơ bản
$$ \frac{1}{2n} \lVert X\Delta \rVert^2 \le \frac{1}{n} \varepsilon^{\mathsf T} X \Delta + \lambda \big( \lVert \beta^* \rVert_1 - \lVert \hat\beta_\lambda \rVert_1 \big) . $$ {#eq:rgl-basic}
Theo bất đẳng thức Hölder và giả thiết về $\lambda$,
$$ \frac{1}{n} \lvert \varepsilon^{\mathsf T} X \Delta \rvert \le \frac{1}{n} \lVert X^{\mathsf T} \varepsilon \rVert_\infty \lVert \Delta \rVert_1 \le \frac{\lambda}{2} \big( \lVert \hat\beta_\lambda \rVert_1 + \lVert \beta^* \rVert_1 \big) . $$
Thay điều này vào @eq:rgl-basic. Vế phải trở thành $\frac{3\lambda}{2} \lVert \beta^* \rVert_1 - \frac{\lambda}{2} \lVert \hat\beta_\lambda \rVert_1 \le \frac{3\lambda}{2} \lVert \beta^* \rVert_1$. Nhân với 2.
:::

::: lean thm:rgl-slow-rate
:::

Định lý không cần điều kiện nào về $X$. Vậy $\lambda$ phải lớn đến đâu? Cho $X$ cố định với $\lVert x_j \rVert^2 \le n$ với mỗi $j$, và cho $\varepsilon \sim N(0, \sigma^2 I)$. Khi đó $x_j^{\mathsf T} \varepsilon / n$ có phân phối chuẩn với trung bình 0 và phương sai không quá $\sigma^2/n$. Cận Chernoff (@thm:chernoff-bound) cùng với hàm sinh mômen của phân phối chuẩn (@prop:mgf-normal) cho $P(\lvert x_j^{\mathsf T} \varepsilon / n \rvert \ge s) \le 2 e^{-ns^2/(2\sigma^2)}$. Khi đó cận hợp trên $p$ cột cho
$$ P\Big( \frac{1}{n} \lVert X^{\mathsf T} \varepsilon \rVert_\infty \ge s \Big) \le 2p \, e^{-ns^2/(2\sigma^2)} . $$
Với $s = \sigma \sqrt{2 \ln(2p/\delta)/n}$ vế phải bằng $\delta$. Vậy $\lambda = 2s$ thỏa mãn điều kiện của @thm:rgl-slow-rate với xác suất ít nhất $1 - \delta$. Khi đó sai số của phép khớp không quá $3\lambda \lVert \beta^* \rVert_1$, có bậc $\sigma \lVert \beta^* \rVert_1 \sqrt{\ln p / n}$. Sai số này tiến về 0 khi $\lVert \beta^* \rVert_1 \sqrt{\ln p / n}$ tiến về 0, ngay cả khi $p$ lớn hơn $n$ rất nhiều.

## Tốc độ nhanh

Tốc độ chậm tăng theo $\lVert \beta^* \rVert_1$ và giảm như $n^{-1/2}$. Một điều kiện về $X$ cho một tốc độ tốt hơn.

::: definition def:rgl-restricted-eigenvalue (Điều kiện giá trị riêng hạn chế)
Cho $S \subseteq \{1, \dots, p\}$ và $\kappa > 0$. Ma trận $X$ thỏa mãn **điều kiện giá trị riêng hạn chế** trên $S$ với hằng số $\kappa$ khi
$$ \frac{1}{n} \lVert X\Delta \rVert^2 \ge \kappa \lVert \Delta \rVert^2 \quad \text{for all } \Delta \text{ with } \sum_{j \notin S} \lvert \Delta_j \rvert \le 3 \sum_{j \in S} \lvert \Delta_j \rvert . $$
:::

::: lean def:rgl-restricted-eigenvalue
:::

Nếu $X^{\mathsf T} X / n$ xác định dương, trị riêng nhỏ nhất của nó là một $\kappa$ như vậy. Khi $p > n$, $X$ có một không gian null, và điều kiện này chỉ đòi hỏi không gian null đó tránh một nón quanh các tọa độ của $S$.

::: proposition prop:rgl-fast-rate (Tốc độ nhanh)
Cho $X$ thỏa mãn điều kiện giá trị riêng hạn chế trên giá $S$ của $\beta^*$, có cỡ $k$, với hằng số $\kappa$. Nếu $\lambda \ge 2 \lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$, thì
$$ \frac{1}{n} \lVert X(\hat\beta_\lambda - \beta^*) \rVert^2 \le \frac{9 k \lambda^2}{\kappa} , \qquad \lVert \hat\beta_\lambda - \beta^* \rVert \le \frac{3 \sqrt{k} \, \lambda}{\kappa} . $$
:::

::: lean prop:rgl-fast-rate
:::

P. Bickel, Y. Ritov và A. Tsybakov đã chứng minh các cận dạng này [@bickel2009]. Với $\lambda$ có bậc $\sigma \sqrt{\ln p / n}$, sai số khớp có bậc $\sigma^2 k \ln p / n$. Sai khác một thừa số $\ln p$, đây là sai số của bình phương tối thiểu trên $k$ cột của $S$, như thể ta đã biết $S$. @exr:rgl-fast-rate chứng minh mệnh đề này từ @eq:rgl-basic.

## Tìm giá

Một sai số nhỏ không có nghĩa là đúng các phần tử khác không. Để có điều đó, các cột ngoài $S$ không được giải thích tốt bởi các cột trong $S$.

::: definition def:rgl-irrepresentable (Điều kiện không biểu diễn được)
Cho $X_S$ có các cột độc lập, và cho $\gamma \in (0, 1]$. Ma trận $X$ thỏa mãn **điều kiện không biểu diễn được** trên $S$ với hằng số $\gamma$ khi
$$ \max_{j \notin S} \big\lVert (X_S^{\mathsf T} X_S)^{-1} X_S^{\mathsf T} x_j \big\rVert_1 \le 1 - \gamma . $$
:::

::: lean def:rgl-irrepresentable
:::

Vectơ $(X_S^{\mathsf T} X_S)^{-1} X_S^{\mathsf T} x_j$ chứa các hệ số bình phương tối thiểu của cột $j$ theo các cột của $S$. Điều kiện này đòi hỏi mỗi vectơ như vậy có chuẩn 1 nhỏ hơn 1.

::: theorem thm:rgl-support (Khôi phục giá) {lean="none: Mathlib có các đuôi dưới Gauss, nhưng không có lasso, điều kiện tối ưu của nó hay lập luận nhân chứng gốc-đối ngẫu của chứng minh"}
Cho $y = X\beta^* + \varepsilon$ với $\varepsilon \sim N(0, \sigma^2 I)$ và $\lVert x_j \rVert^2 \le n$ với mỗi $j$. Cho trị riêng nhỏ nhất của $X_S^{\mathsf T} X_S / n$ ít nhất bằng $c > 0$, và cho $X$ thỏa mãn điều kiện không biểu diễn được trên $S$ với hằng số $\gamma$. Cho $\lambda \ge (8\sigma/\gamma) \sqrt{\ln p / n}$. Có các hằng số $c_1, c_2 > 0$ sao cho, với xác suất ít nhất $1 - c_1 e^{-c_2 n \lambda^2}$, lasso có điểm cực tiểu duy nhất, giá của điểm cực tiểu đó nằm trong $S$, và
$$ \max_{j \in S} \lvert \hat\beta_{\lambda, j} - \beta^*_j \rvert \le \lambda \Big( \frac{4\sigma}{\sqrt{c}} + \big\lVert (X_S^{\mathsf T} X_S / n)^{-1} \big\rVert_\infty \Big) . $$
Nếu mọi $\lvert \beta^*_j \rvert$ với $j \in S$ đều lớn hơn cận này, thì giá của $\hat\beta_\lambda$ là $S$, với các dấu của $\beta^*$.
:::

P. Zhao và B. Yu đã chỉ ra rằng điều kiện không biểu diễn được gần như là điều kiện cần để lasso tìm ra giá [@zhao2006]. M. Wainwright đưa ra dạng ở trên, và ông chỉ ra rằng với một ma trận $X$ có các phần tử độc lập theo phân phối chuẩn tắc, lasso tìm ra giá khi $n$ vượt quá khoảng $2k \ln(p - k)$ và thất bại khi dưới ngưỡng đó [@wainwright2009]. Ở đây $\lVert \cdot \rVert_\infty$ của một ma trận là tổng giá trị tuyệt đối lớn nhất theo hàng của nó.

## Một mô phỏng

@fig:rgl-recovery kiểm tra các kết quả này trên dữ liệu mô phỏng, không phải trên các mẫu rượu vang. Lấy $p = 200$, $\sigma = 0.5$, và $\beta^* = (1, -1, 1, -1, \dots)$ trên $k$ tọa độ đầu tiên và bằng 0 ở các tọa độ khác, với $k = 5$ và $k = 10$. Với mỗi $n = 20, 40, \dots, 300$ ta chạy 100 lần thử. Lần thử $t$, với $t = 0, \dots, 99$, với $n$ hàng dùng bộ sinh SplitMix64 của `examples/C5/cluster` với hạt giống $1000n + t$. Nó sinh $X$ theo từng hàng với các phần tử độc lập theo phân phối chuẩn tắc, rồi sinh nhiễu. Mỗi số chuẩn đến từ phương pháp cực của @ex:sim-polar-method, phương pháp này giữ số thứ nhất của mỗi cặp. Lasso dùng $\lambda = 2\sigma\sqrt{2 \ln p / n}$ và hạ theo tọa độ từ 0 đến dung sai $10^{-10}$. Một lần thử thành công khi các hệ số khác không đúng là $k$ hệ số đầu tiên.

::: figure fig:rgl-recovery {fig=c5-rgl-recovery width=0.85}
Dữ liệu mô phỏng với $p = 200$ cột: tỉ lệ trong 100 lần thử mà lasso tìm ra chính xác giá thật, theo số hàng $n$, với $k = 5$ (nét liền) và $k = 10$ (nét đứt) hệ số thật. Các vạch trên trục đánh dấu $2k \ln(p - k)$, 53 và 105.
:::

Với $k = 5$ tỉ lệ này bằng 0 tại $n = 20$, 0.48 tại $n = 60$ và 0.94 tại $n = 100$, và bằng 1 kể từ $n = 160$. Với $k = 10$ nó bằng 0 cho đến $n = 60$, 0.42 tại $n = 100$ và 0.99 tại $n = 200$. Mỗi đường cong vượt qua mức một nửa gần ngưỡng của Wainwright. Với $n < 200$ bình phương tối thiểu thậm chí không được xác định duy nhất, vậy mà lasso tìm ra năm hay mười cột thật trong số hai trăm cột.

$\lambda$ của ta nhỏ hơn mức lý thuyết đòi hỏi, nên biến cố $\lambda \ge 2\lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$ xảy ra trong 78 phần trăm số lần thử. Trong mỗi lần thử mà biến cố này xảy ra, sai số của phép khớp không quá 0.29 lần cận $3\lambda k$ của @thm:rgl-slow-rate, vì $\lVert \beta^* \rVert_1 = k$. Tốc độ chậm là một cận an toàn, không phải một cận sắc.

## Lưới đàn hồi và xa hơn

Lasso có hai điểm yếu. Khi hai cột gần bằng nhau, nó có xu hướng giữ một cột và bỏ cột kia, và cột nào được giữ phụ thuộc vào những thay đổi nhỏ trong dữ liệu. Khi $p > n$, có một điểm cực tiểu có không quá $n$ hệ số khác không, nên lasso không thể giữ nhiều hơn $n$ cột. H. Zou và T. Hastie trộn thêm một số hạng phạt ridge [@zou2005].

::: definition def:rgl-elastic-net (Lưới đàn hồi)
Cho $\lambda > 0$ và $\alpha \in [0, 1]$. **Lưới đàn hồi** cực tiểu hóa
$$ \frac{1}{2n} \lVert y - Xb \rVert^2 + \lambda \Big( \alpha \lVert b \rVert_1 + \frac{1 - \alpha}{2} \lVert b \rVert^2 \Big) . $$ {#eq:rgl-elastic-net}
:::

::: lean def:rgl-elastic-net
:::

Với $\alpha = 1$ nó là lasso, và với $\alpha = 0$ nó là hồi quy ridge với trọng số $n\lambda$. Với $\alpha < 1$ hàm mục tiêu lồi ngặt, nên điểm cực tiểu là duy nhất, và các cột bằng nhau nhận các hệ số bằng nhau. @fig:rgl-elastic cho thấy quả cầu của nó: quả cầu này giữ các góc của quả cầu chuẩn 1, vốn cho các số 0, và các cạnh của nó phình ra ngoài như các cạnh của quả cầu tròn. Hạ theo tọa độ chỉ cần một thay đổi, trong @exr:rgl-elastic-update.

::: figure fig:rgl-elastic {fig=c5-rgl-elastic width=0.55}
Ba quả cầu đi qua các điểm $(\pm 1, 0)$ và $(0, \pm 1)$: quả cầu chuẩn 1 (nét liền), quả cầu lưới đàn hồi với $\alpha = \frac12$ (nét đứt), và quả cầu tròn (chấm chấm). Quả cầu lưới đàn hồi cắt đường chéo tại $(0.581, 0.581)$.
:::

Các cột có thể đi theo nhóm, chẳng hạn các cột chỉ báo của một biến phân loại. Khi đó lasso nhóm phạt tổng các chuẩn của các nhóm, và nó giữ hoặc bỏ mỗi nhóm như một khối. Chương này bỏ qua các khoảng tin cậy cho các hệ số mà lasso đã chọn, và các số hạng phạt không lồi làm giảm độ chệch của ngưỡng mềm. Chương này cũng bỏ qua lasso cho hồi quy logistic và các mô hình tuyến tính tổng quát khác, mà J. Friedman, T. Hastie và R. Tibshirani khớp bằng cùng phương pháp hạ theo tọa độ [@friedman2010].

::: check chk:rgl-recovery
1. Trong @thm:rgl-slow-rate, cận trở thành gì khi $\beta^* = 0$, và khi đó lasso làm gì?
2. Kiểm tra rằng điều kiện không biểu diễn được đúng với $\gamma = 1$ khi các cột ngoài $S$ trực giao với các cột trong $S$.
3. Với $p = 200$ và $k = 10$, ngưỡng của Wainwright đòi hỏi bao nhiêu hàng?
:::
