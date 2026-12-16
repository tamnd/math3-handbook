---
title: "Kiểm tra các giả định"
source: content/P2-statistics/11-analysis-of-variance/07-anova-assumptions.md
source_hash: "b2c3802b"
translator: agent
reviewed_by: ""
---

Kiểm định $F$ giả định rằng các sai số độc lập, có phân phối chuẩn và có cùng một phương sai $\sigma^2$. Dữ liệu có thể kiểm tra hai giả định sau, nhưng không kiểm tra được giả định đầu. Mục này chỉ cách xem xét chúng, những vi phạm nào là quan trọng, và hai kiểm định cần ít giả định hơn.

## Phần dư

Các phần dư của mô hình một nhân tố là $e_{ij} = Y_{ij} - \overline{Y}_{i\cdot}$, tức dữ liệu trừ đi các trung bình nhóm được khớp. Hai biểu đồ kiểm tra chúng (@fig:anova-residuals). Một biểu đồ của $e_{ij}$ theo giá trị khớp $\overline{Y}_{i\cdot}$ cho thấy độ phân tán của mỗi nhóm: các độ phân tán nên tương tự nhau. Một [[quantile-quantile-plot|biểu đồ phân vị chuẩn]] của các phần dư gộp nên gần một đường thẳng. Với dữ liệu của Lan, bốn nhóm có các phương sai 2.5, 2.5, 2.5 và 4.5, và các phần dư trông có dạng chuẩn.

::: figure fig:anova-residuals {fig=p2-anova-residuals width=1}
Phần dư theo giá trị khớp với hai thiết kế mô phỏng gồm bốn nhóm 15 đơn vị (hạt giống 5). Bên trái: một phương sai, bốn dải tương tự nhau. Bên phải: độ lệch chuẩn tăng theo trung bình, và các dải mở ra như một cái phễu.
:::

Một biểu đồ có thể được hỗ trợ bằng một kiểm định. Kiểm định Levene là phân tích phương sai một nhân tố của các phần dư tuyệt đối $|e_{ij}|$. Nếu một nhóm có độ phân tán lớn hơn, các phần dư tuyệt đối của nó có trung bình lớn hơn, và $F$ lớn. Kiểm định không cần lý thuyết mới, và phân phối $F$ của thống kê của nó chỉ là xấp xỉ, vì các $|e_{ij}|$ không có phân phối chuẩn.

::: example ex:anova-levene (Kiểm định Levene trên hai khung hình)
Trong khung bên trái của @fig:anova-residuals, các trung bình phần dư tuyệt đối của bốn nhóm là 0.80, 0.58, 0.74 và 0.86, và $F = 0.76$ với 3 và 56 bậc tự do, với $p = 0.52$. Trong khung bên phải chúng là 0.40, 0.58, 1.11 và 1.71, và $F = 8.08$, với $p = 0.0001$. Kiểm định đồng ý với mắt nhìn. Với dữ liệu của Lan, các trung bình là 1.2, 1.2, 1.2 và 1.6, và $F = 0.24$ với $p = 0.87$: không có dấu hiệu nào của các độ phân tán khác nhau.
:::

Một cái phễu, như ở bên phải của @fig:anova-residuals, thường đi kèm với dữ liệu dương có độ phân tán tăng theo mức. Lấy lôgarit hoặc căn bậc hai của dữ liệu có thể làm các độ phân tán bằng nhau. Gần trung bình $\mu_i$ của một nhóm, $\log y \approx \log\mu_i + \frac{y - \mu_i}{\mu_i}$, nên $\log Y$ có độ lệch chuẩn khoảng $\frac{\sigma_i}{\mu_i}$, như trong phương pháp delta của @prop:sdist-delta-method. Nếu $\sigma_i$ tỉ lệ với $\mu_i$, lôgarit làm các độ phân tán gần bằng nhau.

::: example ex:anova-log (Lôgarit loại bỏ cái phễu)
Trong khung bên phải của @fig:anova-residuals, các độ lệch chuẩn nhóm là 0.49, 0.74, 1.32 và 2.25, với giá trị lớn nhất gấp 4.6 lần giá trị nhỏ nhất. Sau khi lấy lôgarit chúng là 0.243, 0.221, 0.258 và 0.293, chênh nhau không quá 1.3 lần. Phân tích phương sai của $\log Y$ so sánh các tỉ số của các trung bình nhóm, không phải các hiệu của chúng.
:::

## Những vi phạm nào là quan trọng

*Tính chuẩn.* Các trung bình nhóm gần chuẩn khi $n_i$ vừa phải theo định lý giới hạn trung tâm, và kiểm định $F$ giữ kích thước gần $\alpha$ với hầu hết các phân phối không có đuôi nặng.

*Các phương sai bằng nhau.* Kiểm định phụ thuộc nhiều hơn vào giả định này, và nhiều nhất khi các nhóm có cỡ khác nhau. Bảng cho kích thước của kiểm định $F$ 5 phần trăm với ba nhóm có các độ lệch chuẩn 1, 2 và 4, bằng mô phỏng (hạt giống 7, 20000 lần chạy).

| cỡ các nhóm | 10, 10, 10 | 20, 10, 5 | 5, 10, 20 |
|---|---|---|---|
| kích thước | 0.071 | 0.256 | 0.010 |

Với các cỡ bằng nhau, kích thước gần 0.05. Khi nhóm nhỏ có phương sai lớn, $\operatorname{MSW}$ quá nhỏ và kiểm định bác bỏ thường gấp năm lần mức cần thiết. Khi nhóm lớn có phương sai lớn, kiểm định quá thận trọng. Với hai nhóm, khoảng Welch của @prop:cint-welch không giả định các phương sai bằng nhau, và có các phiên bản của nó cho $k$ nhóm.

*Tính độc lập.* Không có gì trong các biểu đồ phần dư có thể cho thấy một nguyên nhân chung làm các đơn vị của một nhóm cùng dịch chuyển. Ngẫu nhiên hóa là sự bảo vệ, như trong @sec:anova-blocks.

## Các kiểm định cần ít giả định hơn

[[kruskal-wallis-test|Kiểm định Kruskal-Wallis]] của @def:perm-kruskal-wallis thay dữ liệu bằng các hạng của chúng trong mẫu gộp. Phân phối dưới giả thuyết không của nó như nhau với mọi phân phối liên tục. Một [[permutation-test|kiểm định hoán vị]] giữ thống kê $F$ và tìm phân phối dưới giả thuyết không của nó từ dữ liệu: dưới $H_0$ các đơn vị [[exchangeable|hoán đổi được]], nên có thể xáo trộn các nhãn nhóm. Theo @thm:perm-exact-level, kiểm định có mức đúng bằng $\alpha$ dưới giả thuyết này.

::: example ex:anova-lan-ranks (Dữ liệu của Lan theo hạng)
Hai mươi sản lượng có các hạng trung bình từ 1 đến 20. Các hạng trung bình của bốn nhóm là 4.7, 14.3, 7.0 và 16.0 (@fig:anova-ranks). Thống kê Kruskal-Wallis là $H = 12.94$, và phân phối $\chi^2(3)$ cho $p = 0.005$. Kiểm định hoán vị của $F$ với $10\,000$ lần xáo trộn ngẫu nhiên (hạt giống 1) cho $p = 0.0014$, gần với $0.0008$ của kiểm định $F$. Cả ba kiểm định đều tìm ra một khác biệt.
:::

::: figure fig:anova-ranks {fig=p2-anova-ranks width=1}
Sản lượng của Lan (bên trái) và các hạng trung bình của chúng trong mẫu gộp (bên phải), theo loại phân bón. Các vạch là các trung bình nhóm và các hạng trung bình, và các đường nét đứt là trung bình chung 23.5 và hạng trung bình chung 10.5.
:::

Với dữ liệu chuẩn, kiểm định hạng mất ít lực so với kiểm định $F$. Với đuôi nặng, nó có thể thắng. Kiểm định hoán vị giữ thống kê $F$, nên nó có lực của kiểm định $F$ với dữ liệu chuẩn và có mức chính xác với mọi dữ liệu hoán đổi được.

::: check chk:anova-assumptions
1. Các độ lệch chuẩn nhóm là 2, 2, 2 và 8 với các cỡ 20, 20, 20 và 5. Kiểm định $F$ nhiều khả năng quá dễ dãi hay quá thận trọng?
2. Vì sao một kiểm định hoán vị của $F$ không cần sai số chuẩn?
3. Nêu một vi phạm giả định mà không biểu đồ phần dư nào có thể phát hiện.
:::
