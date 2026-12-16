---
title: "So sánh hai tỉ lệ"
source: content/S22-statistics/09-confidence-intervals/06-cfi-difference.md
source_hash: "e16633af"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi so sánh hai nhóm. Năm nay có nhiều người đi xe buýt hơn năm ngoái không? Có nhiều bạn nữ chơi nhạc cụ hơn bạn nam không? Mỗi nhóm cho một tỉ lệ mẫu, và mỗi tỉ lệ mẫu có sai số ngẫu nhiên riêng của nó. Trong mục này, ta tìm sai số chuẩn của hiệu và xây dựng một khoảng cho hiệu của hai tỉ lệ.

## Độ phân tán của một hiệu

Lấy hai tổng thể với các tỉ lệ $p_1$ và $p_2$. Lấy một mẫu ngẫu nhiên cỡ $n_1$ từ tổng thể thứ nhất và một mẫu ngẫu nhiên độc lập cỡ $n_2$ từ tổng thể thứ hai. Gọi $\hat{p}_1$ và $\hat{p}_2$ là hai tỉ lệ mẫu. Tham số mà ta muốn là $p_1 - p_2$, và ước lượng tự nhiên là $\hat{p}_1 - \hat{p}_2$.

::: theorem thm:cfi-difference (Độ phân tán của một hiệu)
Với các mẫu ngẫu nhiên độc lập, rút có hoàn lại,
$$ E(\hat{p}_1 - \hat{p}_2) = p_1 - p_2 \quad \text{và} \quad \operatorname{SE}(\hat{p}_1 - \hat{p}_2) = \sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}} . $$
:::

::: proof
Theo tính tuyến tính của kỳ vọng và @thm:sdi-proportion, $E(\hat{p}_1 - \hat{p}_2) = E(\hat{p}_1) - E(\hat{p}_2) = p_1 - p_2$. Vậy $\hat{p}_1 - \hat{p}_2$ là một ước lượng không chệch của $p_1 - p_2$.

Với độ phân tán, đặt $Y = -\hat{p}_2$. Khi đó $E(Y) = -p_2$ và $Y - E(Y) = -(\hat{p}_2 - p_2)$. Bình phương của nó là $(\hat{p}_2 - p_2)^2$, nên $\operatorname{Var}(Y) = \operatorname{Var}(\hat{p}_2)$. Các mẫu độc lập, nên $\hat{p}_1$ và $Y$ độc lập. @thm:sdi-variance-sum với hai số hạng cho
$$ \operatorname{Var}(\hat{p}_1 - \hat{p}_2) = \operatorname{Var}(\hat{p}_1) + \operatorname{Var}(\hat{p}_2) = \frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2} , $$
theo @thm:sdi-proportion. Sai số chuẩn là căn bậc hai của phương sai.
:::

Các phương sai cộng lại, kể cả với một hiệu. Các sai số chuẩn thì không cộng lại: sai số chuẩn của hiệu nhỏ hơn $\operatorname{SE}(\hat{p}_1) + \operatorname{SE}(\hat{p}_2)$. Đây là định lý Pythagore cho các sai số ngẫu nhiên. Hai sai số giống như hai cạnh góc vuông của một tam giác vuông, và sai số của hiệu giống như cạnh huyền.

Hiệu có gần với phân phối chuẩn không? Khi hai mẫu có cùng cỡ $n$, hãy ghép lần rút thứ nhất của mẫu 1 với lần rút thứ nhất của mẫu 2, và cứ thế. Mỗi cặp cho giá trị $D_i = X_i - Y_i$, bằng $1$, $0$ hoặc $-1$. Khi đó
$$ \hat{p}_1 - \hat{p}_2 = \frac{D_1 + D_2 + \cdots + D_n}{n} $$
là trung bình của $n$ lần rút độc lập cùng một loại. Tổng thể là danh sách tất cả các cặp, gồm một phần tử của tổng thể 1 và một phần tử của tổng thể 2. Vậy định lý giới hạn trung tâm của Chương 8 áp dụng được, và $\hat{p}_1 - \hat{p}_2$ gần với phân phối chuẩn khi $n$ lớn. Khi các cỡ mẫu khác nhau, hiệu cũng gần với phân phối chuẩn với các mẫu lớn, nhưng cuốn sách này không chứng minh trường hợp đó.

## Khoảng cho một hiệu

Như ở Mục 2, ta đặt $\hat{p}_1$ và $\hat{p}_2$ vào chỗ của $p_1$ và $p_2$ trong sai số chuẩn.

::: definition def:cfi-difference-interval (Khoảng cho hiệu của hai tỉ lệ)
Với các mẫu ngẫu nhiên độc lập cỡ $n_1$ và $n_2$, khoảng tin cậy 95% cho $p_1 - p_2$ là
$$ (\hat{p}_1 - \hat{p}_2) \pm 1.96\sqrt{\frac{\hat{p}_1(1 - \hat{p}_1)}{n_1} + \frac{\hat{p}_2(1 - \hat{p}_2)}{n_2}} . $$
:::

Hãy dùng khoảng này khi mỗi mẫu trong hai mẫu có ít nhất 10 lần thành công và 10 lần thất bại. Với các mức khác, hãy đặt giá trị tới hạn $z^{*}$ của Mục 3 vào chỗ của 1.96.

::: example ex:cfi-bus (Xe buýt)
Một thành phố hỏi một mẫu ngẫu nhiên 500 người lớn xem họ có đi xe buýt mỗi tuần không. Ở năm 1, 52% trả lời có. Ở năm 2, một mẫu ngẫu nhiên độc lập 500 người lớn cho 60%. Hai sai số chuẩn là
$$ \sqrt{\frac{0.52 \cdot 0.48}{500}} \approx 0.0223 \quad \text{và} \quad \sqrt{\frac{0.60 \cdot 0.40}{500}} \approx 0.0219 . $$
Sai số chuẩn của hiệu là $\sqrt{0.0223^2 + 0.0219^2} \approx 0.0313$, và biên sai số là $1.96 \cdot 0.0313 \approx 0.061$. Khoảng 95% cho $p_2 - p_1$ là từ $0.08 - 0.061 = 0.019$ đến $0.08 + 0.061 = 0.141$. Cả khoảng nằm trên 0, nên số liệu cho thấy việc đi xe buýt đã tăng. Mức tăng nằm giữa khoảng 2 và 14 điểm phần trăm.
:::

@fig:cfi-two cho thấy cùng số liệu đó theo hai cách. Bên trái là các khoảng 95% cho hai năm. Bên phải là khoảng 95% cho hiệu.

::: figure fig:cfi-two {fig=s22-cfi-two width=1}
Các cuộc thăm dò về xe buýt của @ex:cfi-bus. (a) Khoảng 95% cho năm 1 là từ 0.476 đến 0.564, và cho năm 2 là từ 0.557 đến 0.643; chúng chồng lên nhau ở dải màu xám. (b) Khoảng 95% cho hiệu là từ 0.019 đến 0.141 và không chứa 0.
:::

::: pitfall
Đừng so sánh hai tỉ lệ bằng cách kiểm tra xem các khoảng của chúng có chồng lên nhau không. Trong @fig:cfi-two, hai khoảng chồng lên nhau, nhưng khoảng cho hiệu không chứa 0. Biên của hiệu vào khoảng 0.061, còn tổng hai biên vào khoảng 0.087. Việc hai khoảng chồng lên nhau không chứng tỏ rằng hai tỉ lệ có thể bằng nhau.
:::

Phương pháp này cần hai mẫu độc lập. Nếu cùng 500 người lớn trả lời trong cả hai năm, hai tỉ lệ không độc lập, và không áp dụng được @thm:cfi-difference.

::: check chk:cfi-difference
1. Một mẫu ngẫu nhiên 400 bạn nữ có 30% chơi một nhạc cụ, và một mẫu ngẫu nhiên độc lập 400 bạn nam có 20%. Tìm khoảng 95% cho hiệu.
2. Khoảng ở câu 1 có chứa 0 không? Điều đó cho bạn biết gì?
3. Vì sao sai số chuẩn của hiệu không bằng tổng của hai sai số chuẩn?
:::
