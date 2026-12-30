---
title: "Có bao nhiêu giá trị nằm xa trung bình?"
source: content/S22-statistics/03-standard-deviation/04-sdv-chebyshev.md
source_hash: "00bfe9c7"
translator: agent
reviewed_by: ""
---

Độ lệch chuẩn hữu ích vì nó cho biết bao nhiêu phần của một dãy nằm gần trung bình. Với một dãy có biểu đồ tần số ghép nhóm theo một đường cong chuẩn, khoảng 68% các giá trị nằm trong phạm vi một độ lệch chuẩn quanh trung bình và khoảng 95% nằm trong phạm vi hai độ lệch chuẩn (@cor:nor-rule). Nhiều dãy không theo một đường cong chuẩn. Các thời gian chờ của mạch nước phun có hai đỉnh, và các số đo ozone bị lệch. Có một cận nào đúng với mọi dãy không?

## Bất đẳng thức Chebyshev

::: theorem thm:sdv-chebyshev (Bất đẳng thức Chebyshev cho một dãy)
Cho một dãy $n$ giá trị có trung bình $\bar{x}$ và độ lệch chuẩn $\sigma > 0$, và cho $k > 0$. Khi đó có nhiều nhất là phần $\frac{1}{k^2}$ các giá trị thỏa mãn $|x_i - \bar{x}| \geq k\sigma$.
:::

::: proof
Cho $m$ là số các giá trị có $|x_i - \bar{x}| \geq k\sigma$. Gọi chúng là các giá trị xa. Theo định nghĩa của $\sigma$,
$$ n\sigma^2 = \sum_{i=1}^{n} (x_i - \bar{x})^2 \geq \sum_{\text{xa } i} (x_i - \bar{x})^2 \geq m \cdot k^2 \sigma^2 . $$
Bất đẳng thức thứ nhất bỏ đi các số hạng của các giá trị không xa, và các số hạng này không âm. Bất đẳng thức thứ hai đúng vì mỗi giá trị xa có $(x_i - \bar{x})^2 \geq k^2 \sigma^2$. Chia cho $n k^2 \sigma^2 > 0$: $\frac{m}{n} \leq \frac{1}{k^2}$.
:::

Với $k = 2$, nhiều nhất $\frac14$ của mỗi dãy nằm cách trung bình từ 2 độ lệch chuẩn trở lên. Vậy ít nhất 75% nằm trong phạm vi 2 độ lệch chuẩn. Với $k = 3$, ít nhất $1 - \frac19 \approx 88.9$% nằm trong phạm vi 3 độ lệch chuẩn. Với $k \leq 1$, cận bằng 1 hoặc lớn hơn, và nó không cho biết gì.

::: example ex:sdv-ozone (Các số đo ozone)
116 số đo ozone có trung bình 42.13 ppb và độ lệch chuẩn 32.85 ppb. Trung bình trừ 2 độ lệch chuẩn là một số âm, và không số đo nào âm. Trung bình cộng 2 độ lệch chuẩn là 107.8 ppb. Chỉ có 7 ngày, tức 6.0%, có 107.8 ppb trở lên (@fig:sdv-chebyshev). Định lý cho phép đến 25%.
:::

::: figure fig:sdv-chebyshev {fig=s22-sdv-chebyshev width=1}
Các số đo ozone của 116 ngày ở New York năm 1973 [@chambers1983]. Các cột đậm hơn nằm vượt quá trung bình cộng 2 độ lệch chuẩn. Chúng chứa 6.0% số ngày.
:::

@fig:sdv-bound so sánh cận với hai dãy thật cho một số giá trị của $k$. Các phần trăm thật nằm thấp hơn cận rất nhiều. Cận phải đúng với mọi dãy, kể cả những dãy kỳ lạ, nên nó thận trọng.

::: figure fig:sdv-bound {fig=s22-sdv-bound width=0.85}
Phần trăm các giá trị cách trung bình ít nhất $k$ độ lệch chuẩn, với các thời gian chờ của mạch nước phun và các số đo ozone, và cận $\frac{100}{k^2}$ của Chebyshev.
:::

## Không thể cải thiện cận

Có những dãy đạt đúng cận. Lấy 8 giá trị $-2$, 0, 0, 0, 0, 0, 0, 2. Trung bình là 0, và phương sai là $\frac{4 + 4}{8} = 1$, nên $\sigma = 1$. Hai giá trị $\pm 2$ nằm cách trung bình đúng 2 độ lệch chuẩn, và chúng chiếm $\frac28 = \frac14$ của dãy. Vậy với $k = 2$, không có cận nào tốt hơn $\frac{1}{k^2}$ đúng với mọi dãy.

::: pitfall pit:sdv-normal-rule (Quy tắc 68-95 không phải là một định lý về mọi dãy)
Các phần trăm 68% và 95% đúng với các dãy theo một đường cong chuẩn. Với các dãy khác, hãy dùng định lý Chebyshev. Chẳng hạn, chỉ 59.5% các thời gian chờ của mạch nước phun nằm trong phạm vi một độ lệch chuẩn quanh trung bình, vì biểu đồ tần số ghép nhóm có hai đỉnh.
:::

::: check chk:sdv-chebyshev
1. Một dãy có trung bình 50 và độ lệch chuẩn 10. Ít nhất bao nhiêu phần trăm của nó nằm thực sự giữa 30 và 70?
2. Cho một dãy 18 giá trị đạt cận Chebyshev với $k = 3$.
3. Có thể có 30% của một dãy nằm cách trung bình của nó từ 2 độ lệch chuẩn trở lên không?
:::
