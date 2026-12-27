---
title: "Khoảng tin cậy sau khi chọn"
source: content/P7-mathematical-statistics/09-multiple-testing/09-mltp-intervals.md
source_hash: "28435b62"
translator: agent
reviewed_by: ""
---

Một bản báo cáo thường chỉ đưa ra khoảng tin cậy cho những tham số trông có vẻ đáng chú ý. Khi đó mức thật không giống như ta tưởng (@pit:cint-selected).

## Việc chọn gây ra điều gì

Cho $X \sim N(\theta, 1)$, và chỉ báo cáo khoảng $X \pm 1.96$ khi $\lvert X \rvert > 1.96$. Khi biết rằng ta báo cáo khoảng này, xác suất để nó chứa $\theta$ phụ thuộc vào $\theta$:

| $\theta$ | 0 | 0.5 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- |
| Xác suất | 0 | 0.596 | 0.844 | 0.951 | 0.971 | 0.970 |

Với $\theta = 0$, ta báo cáo khoảng này khi và chỉ khi nó sai. Ta không thể bảo đảm một mức cho từng khoảng khi biết rằng nó được chọn, nhưng ta có thể kiểm soát tỉ phần trung bình của các khoảng sai.

::: definition def:mltp-fcr (Tỉ lệ phủ sai)
Giả sử một quy tắc chọn $R$ trong $m$ tham số và đưa ra một khoảng cho mỗi tham số được chọn. Gọi $W$ là số tham số được chọn nằm ngoài khoảng của mình. **Tỉ lệ phủ sai** là $E \big[ \frac{W}{\max(R, 1)} \big]$.
:::

## Các khoảng rộng hơn cho những tham số được chọn

Gọi $T_i$ là ước lượng của $\theta_i$, và giả sử quy tắc chọn phụ thuộc vào $T_1, \ldots, T_m$. Với $0 \le a \le 1$, cho $C_i(T_i; a)$ là một khoảng có mức $1 - a$, tức là $P(\theta_i \notin C_i(T_i; a)) \le a$. Ta gọi quy tắc này là *đơn giản* nếu với mỗi $i$ và với các giá trị cố định của những ước lượng khác, số $R$ như nhau với mọi giá trị của $T_i$ mà tại đó $i$ được chọn.

::: theorem thm:mltp-fcr (Benjamini và Yekutieli, tỉ lệ phủ sai) {lean="none: không có trong Mathlib"}
Cho $T_1, \ldots, T_m$ độc lập, giả sử quy tắc chọn là đơn giản, và cho $0 < q \le 1$. Nếu có $R \ge 1$ tham số được chọn, hãy lấy cho mỗi tham số này khoảng $C_i(T_i; \frac{q R}{m})$. Khi đó tỉ lệ phủ sai không vượt quá $q$.
:::

::: proof
Cố định $i$ và các giá trị của những ước lượng khác. Gọi $R_i$ là giá trị của $R$ mỗi khi $i$ được chọn, và đặt $R_i = 1$ nếu $i$ không bao giờ được chọn. Phần đóng góp của $i$ vào tỉ lệ phủ sai là kỳ vọng của
$$ \frac1R \, \mathbf{1} \Big\{ i \text{ được chọn}, \ \theta_i \notin C_i \big( T_i; \tfrac{q R}{m} \big) \Big\} \le \frac{1}{R_i} \, \mathbf{1} \Big\{ \theta_i \notin C_i \big( T_i; \tfrac{q R_i}{m} \big) \Big\} . $$
Ước lượng $T_i$ độc lập với các ước lượng khác, và do đó độc lập với $R_i$. Khi biết các ước lượng khác, kỳ vọng của vế phải không vượt quá $\frac{1}{R_i} \cdot \frac{q R_i}{m} = \frac{q}{m}$. Tổng trên $m$ tham số không vượt quá $q$.
:::

Định lý này lấy từ [@benjaminiyekutieli2005]. Một ngưỡng cố định, như $\lvert T_i \rvert > 1.96$, là một quy tắc đơn giản (@fig:mltp-chosen-intervals): nếu $i$ được chọn thì $R$ bằng $1$ cộng với số các ước lượng khác vượt ngưỡng. @alg:mltp-bh với các giá trị p $p_i$ chỉ phụ thuộc vào $T_i$ cũng là một quy tắc đơn giản, theo @eq:mltp-leave-one. Quy tắc “chọn mọi ước lượng lớn hơn trung bình của tất cả các ước lượng” không đơn giản khi $m \ge 3$, vì $T_i$ làm trung bình thay đổi.

Cho $p_i$ là giá trị p của giả thuyết $\theta_i = 0$, và cho $C_i(T_i; a)$ là tập các giá trị mà kiểm định ở mức $a$ không bác bỏ (@thm:hyt-duality). Nếu @alg:mltp-bh chọn $i$ thì $p_i \le \frac{q R}{m}$, và khoảng của @thm:mltp-fcr không chứa $0$. Vậy các khoảng khớp với các kiểm định.

::: figure fig:mltp-chosen-intervals {fig=p7-mltp-chosen-intervals width=0.9 panels=2}
Hai mươi ước lượng có sai số chuẩn $1$. Ngưỡng cố định $\lvert T_i \rvert > 1.96$ chọn bảy ước lượng trong số đó (các khoảng màu, vẽ đậm). Các chấm là các giá trị thật, được tô đặc với các tham số được chọn. Hình (a) vẽ mọi khoảng ở mức $0.95$; hai khoảng được chọn ở vị trí $4$ và $9$ không chứa chấm của mình. Hình (b) vẽ các khoảng được chọn ở mức $0.9825$. Cả bảy khoảng đều chứa chấm của mình, nhưng hai khoảng ở vị trí $4$ và $16$ chứa $0$, điều không thể xảy ra với @alg:mltp-bh.
:::

::: example ex:mltp-chosen (Bảy và tám tham số được chọn)
Trong @fig:mltp-chosen-intervals, mức là $1 - \frac{0.05 \cdot 7}{20} = 0.9825$ và nửa độ rộng là $2.376$ thay vì $1.960$. Nếu một nghiên cứu có mười lăm ước lượng độc lập báo cáo tám ước lượng có $p_i \le 0.04$ thì mức là $1 - \frac{0.05 \cdot 8}{15} = 0.9733$. Các khoảng Bonferroni bảo vệ ta dưới mọi cách chọn (@prop:cint-bonferroni), với mức $0.9967$.
:::

::: check chk:mltp-intervals
1. Cả $m$ tham số đều được chọn. Các khoảng của @thm:mltp-fcr có mức nào?
2. Quy tắc “chọn $k$ ước lượng lớn nhất” với $k$ cố định có đơn giản không?
3. Trong bảng, xác suất ứng với $\theta = 3$ lớn hơn $0.95$. Vì sao?
:::
