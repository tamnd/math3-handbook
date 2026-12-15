---
title: "Mọi bất phương trình bậc nhất, và điểm thử"
source: content/S14-linear-functions/11-half-planes/02-hpl-test.md
source_hash: "2ca23830"
translator: agent
reviewed_by: ""
---

Câu lạc bộ ở đầu chương cần $2x + 5y \leq 20$. Bất phương trình này không có dạng $y \leq mx + b$, nhưng ta có thể đưa nó về dạng đó, như khi ta giải các bất phương trình bậc nhất trong S11. Bớt $2x$ ở cả hai vế: $5y \leq 20 - 2x$. Chia cả hai vế cho số dương 5: $y \leq -\frac{2}{5}x + 4$. Vậy theo @thm:hpl-above, các nghiệm là các điểm nằm trên hoặc ở phía dưới đường thẳng $y = -\frac{2}{5}x + 4$, cũng chính là đường thẳng $2x + 5y = 20$.

## Mọi bất phương trình bậc nhất đều cho một nửa mặt phẳng

Các bước này dùng được cho mọi [[linear-inequality|bất phương trình bậc nhất]] hai ẩn. Chỉ có dấu của hệ số của $y$ là cần chú ý.

::: proposition prop:hpl-general (Các nghiệm của px + qy < r)
Cho $p$, $q$ và $r$ là các số, với $p$ và $q$ không đồng thời bằng 0.

1. Nếu $q > 0$, các nghiệm của $px + qy < r$ là các điểm ở phía dưới đường thẳng $px + qy = r$.
2. Nếu $q < 0$, chúng là các điểm ở phía trên đường thẳng này.
3. Nếu $q = 0$, đường thẳng là đường thẳng đứng $x = \frac{r}{p}$. Các nghiệm là các điểm ở bên trái nó khi $p > 0$, và ở bên phải nó khi $p < 0$.

Vậy các nghiệm luôn tạo thành một nửa mặt phẳng mở có đường biên $px + qy = r$. Với $\leq$, nửa mặt phẳng là đóng, và với $>$ và $\geq$, đó là nửa mặt phẳng còn lại.
:::

::: proof
Bớt $px$ ở cả hai vế: $qy < r - px$. Nếu $q > 0$, chia cho $q$ và giữ nguyên dấu: $y < -\frac{p}{q}x + \frac{r}{q}$. Theo @thm:hpl-above, các nghiệm ở phía dưới đường thẳng $y = -\frac{p}{q}x + \frac{r}{q}$, và đây chính là đường thẳng $px + qy = r$. Nếu $q < 0$, chia cho $q$ thì đổi chiều bất phương trình, như trong S11: $y > -\frac{p}{q}x + \frac{r}{q}$. Vậy các nghiệm ở phía trên đường thẳng. Nếu $q = 0$, thì $p \neq 0$, và bất phương trình là $px < r$. Với $p > 0$, nó nói $x < \frac{r}{p}$, tức các điểm ở bên trái đường thẳng đứng. Với $p < 0$, nó nói $x > \frac{r}{p}$, tức các điểm ở bên phải. Với $\leq$, các điểm của đường thẳng được thêm vào, còn $>$ và $\geq$ cho phía còn lại.
:::

Ví dụ, $x \geq 3$ là một nửa mặt phẳng đóng: các điểm nằm trên hoặc ở bên phải đường thẳng đứng $x = 3$.

## Điểm thử

Theo @prop:hpl-general, các nghiệm là tất cả các điểm ở một phía của đường biên, và không có điểm nào ở phía còn lại. Vậy một điểm là đủ để quyết định phía.

::: proposition prop:hpl-test (Một điểm thử là đủ để quyết định)
Cho $T$ là một điểm không nằm trên đường thẳng $px + qy = r$. Nếu $T$ là một nghiệm của $px + qy < r$, thì các nghiệm là các điểm ở cùng phía với $T$. Nếu $T$ không phải là một nghiệm, thì các nghiệm là các điểm ở phía còn lại.
:::

::: proof
Theo @prop:hpl-general, các nghiệm tạo thành một trong hai nửa mặt phẳng mở của đường thẳng. $T$ nằm trong một trong hai nửa mặt phẳng đó. Nếu $T$ là một nghiệm, các nghiệm tạo thành nửa mặt phẳng chứa $T$. Nếu không, chúng tạo thành nửa mặt phẳng còn lại.
:::

Điểm $(0, 0)$ là điểm thử dễ nhất, vì $p \times 0 + q \times 0 = 0$. Ta có thể dùng nó mỗi khi đường biên không đi qua nó. @fig:hpl-test cho thấy một lần thử.

::: figure fig:hpl-test {fig=s14-hpl-test width=0.6}
Các nghiệm của $3x - 2y > 6$. Đường biên $3x - 2y = 6$ là nét đứt, đi qua $(2, 0)$ và $(0, -3)$. Điểm thử $(0, 0)$ không phải là một nghiệm, nên các nghiệm là nửa mặt phẳng được tô màu ở phía còn lại, phía dưới đường thẳng.
:::

::: example ex:hpl-origin (Phép thử cho 3x − 2y > 6)
Đường biên $3x - 2y = 6$ đi qua $(2, 0)$ và $(0, -3)$, không đi qua $(0, 0)$. Thử $(0, 0)$: $3 \times 0 - 2 \times 0 = 0$, và $0 > 6$ là sai. Vậy các nghiệm ở phía của đường thẳng không chứa $(0, 0)$, phía dưới đường thẳng. Điều này khớp với @prop:hpl-general: bất phương trình có dấu $>$ và $q = -2 < 0$, nên các nghiệm là nửa mặt phẳng ở phía dưới đường thẳng.
:::

::: example ex:hpl-on-line (Một phản ví dụ: một điểm thử nằm trên đường thẳng)
Lan thử $x + y \leq 0$ bằng $(0, 0)$, và được $0 \leq 0$, là đúng. Bạn ấy tô màu phía chứa $(0, 0)$. Nhưng $(0, 0)$ nằm trên đường biên $x + y = 0$, nên nó không nằm ở phía nào cả, và phép thử không nói gì về các phía. Một điểm không nằm trên đường thẳng mới quyết định được: $(1, 0)$ cho $1 \leq 0$, là sai. Vậy các nghiệm ở phía không chứa $(1, 0)$, phía dưới và bên trái đường thẳng.
:::

::: example ex:hpl-budget (Ngân sách của câu lạc bộ)
Hãy vẽ các nghiệm của $2x + 5y \leq 20$.

Bước 1. Đường biên $2x + 5y = 20$ cắt các trục tại $(10, 0)$ và $(0, 4)$. Vẽ nó qua hai điểm này.

Bước 2. Bất phương trình có dấu $\leq$, nên đường thẳng là nét liền.

Bước 3. Thử $(0, 0)$: $0 \leq 20$ là đúng. Vậy tô màu phía chứa $(0, 0)$, phía dưới đường thẳng.

Bước 4. Trong câu chuyện, $x$ và $y$ đếm số bút và số vở, nên chúng là các số tự nhiên với $x \geq 0$ và $y \geq 0$. Câu lạc bộ có thể mua theo các điểm có tọa độ nguyên của hình tam giác có các đỉnh $(0, 0)$, $(10, 0)$ và $(0, 4)$. Với $y = 0, 1, 2, 3, 4$, có $11 + 8 + 6 + 3 + 1 = 29$ điểm như vậy.
:::

::: pitfall pit:hpl-flip (Một dấu không được đổi chiều)
Bao viết $3x - 2y > 6$ thành $-2y > 6 - 3x$, rồi thành $y > \frac{3}{2}x - 3$. Bạn ấy tô màu phía trên đường thẳng. Nhưng chia cho $-2$ thì đổi chiều bất phương trình: $y < \frac{3}{2}x - 3$. Một điểm thử phát hiện ra lỗi: $(0, 0)$ ở phía trên đường thẳng, và nó không phải là một nghiệm.
:::

::: check chk:hpl-test
1. Hãy dùng điểm thử $(0, 0)$ để chọn phía chứa các nghiệm của $x + 2y \geq 4$.
2. Hãy viết $4x + 2y < 8$ dưới dạng $y < mx + b$. Các nghiệm ở phía trên hay phía dưới đường biên?
3. Hãy mô tả các nghiệm của $x < -1$, và nói bạn vẽ đường biên như thế nào.
4. Các nghiệm của $-x + 3y \geq 6$ ở phía trên hay phía dưới đường biên? Hãy dùng @prop:hpl-general.
:::
