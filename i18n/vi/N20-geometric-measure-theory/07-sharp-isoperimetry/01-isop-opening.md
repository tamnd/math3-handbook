---
title: "Hình nào chứa được nhiều nhất?"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/01-isop-opening.md
source_hash: "444a84f0"
translator: agent
reviewed_by: ""
---

Đặt một sợi dây khép kín có độ dài $L$ lên sàn nhà. Hình dạng nào bao quanh diện tích $A$ lớn nhất? Số $\frac{4 \pi A}{L^2}$ không đổi khi ta phóng to hay thu nhỏ hình, và nó bằng $1$ với một đường tròn: $4\pi \cdot \pi r^2 = (2\pi r)^2$. Vậy câu hỏi là có hình nào khác cho số lớn hơn không.

::: example ex:isop-quotients (Bốn đa giác)
Một đa giác đều có $k$ cạnh với đường tròn nội tiếp bán kính $\rho$ gồm $2k$ tam giác vuông có góc $\frac\pi k$ ở tâm. Vậy $L = 2k \rho \tan \frac\pi k$ và $A = \frac12 \rho L$. Thương này là
$$ \frac{4\pi A}{L^2} = \frac{2 \pi \rho}{L} = \frac{\pi}{k \tan(\pi / k)} . $$ {#eq:isop-quotient}

| $k$ | $3$ | $4$ | $6$ | $12$ | hình tròn |
| --- | --- | --- | --- | --- | --- |
| $4\pi A / L^2$ | $0.605$ | $0.785$ | $0.907$ | $0.977$ | $1$ |
| diện tích với $L = 2\pi$ | $1.899$ | $2.467$ | $2.849$ | $3.069$ | $3.142$ |

Vì $\tan x > x$ với $0 < x < \frac\pi2$, mọi thương này đều nhỏ hơn $1$. Chúng tiến tới $1$ khi $k \to \infty$.
:::

## Lập luận của Steiner

Jakob Steiner đưa ra các chứng minh hình học vào khoảng năm 1838 [@steiner1838]. Chúng có dạng sau. Nếu một hình không phải là hình tròn thì ta có thể biến nó thành một hình có cùng diện tích với biên ngắn hơn. Phép biến đổi này là một phép đối xứng hóa, và Mục 7.2 nghiên cứu nó. Vậy không hình nào khác hình tròn có thể là hình tốt nhất.

Đây có phải là một chứng minh không? Hãy so sánh nó với lập luận sau. Nếu một số nguyên $k \ge 1$ khác $1$ thì $k^2 > k$, nên $k$ không phải là số nguyên lớn nhất. Do đó $1$ là số nguyên lớn nhất. Câu thứ nhất đúng, còn kết luận thì sai. Điều còn thiếu là một chứng minh rằng có một số lớn nhất. Cũng như vậy, lập luận của Steiner chứng tỏ rằng hình tốt nhất phải là hình tròn, nếu có một hình tốt nhất.

Với các hình lồi trong mặt phẳng, các kết quả của Chương 6 lấp chỗ hổng này. Một hình lồi có biên dài $L$ thì có đường kính không quá $\frac L2$, vì biên của nó đi từ một trong hai điểm đến điểm kia rồi quay lại. Vậy sau các phép tịnh tiến, mọi hình này nằm trong cùng một hình tròn. Lấy một dãy các hình như vậy có diện tích tiến tới cận trên đúng $A_0$ của mọi diện tích. Theo phần 3 của @thm:fper-compactness, một dãy con hội tụ đến một tập $E$ với $|E| = A_0$ và $P(E) \le L$.

Trong $\mathbb{R}^n$ và với các tập không lồi có một vấn đề mới: các phần của các tập có thể chạy ra vô cực, và khi đó giới hạn mất thể tích. Ta đi một con đường khác. Mục 7.3 so sánh trực tiếp mỗi tập với hình cầu, nên nó không cần định lý tồn tại nào. Phép đối xứng hóa trở lại khi ta hỏi những tập nào cho dấu bằng.

## Bất đẳng thức mà ta muốn có

Cho $E \subset \mathbb{R}^n$ có thể tích của một hình cầu bán kính $r$, tức là $|E| = \omega_n r^n$. Ta khẳng định rằng $P(E) \ge n \omega_n r^{n-1}$. Viết không có bán kính, khẳng định này là
$$ P(E) \ge n \omega_n^{1/n} \, |E|^{(n-1)/n} . $$ {#eq:isop-goal}
Với $n = 2$, đó là $P(E)^2 \ge 4\pi |E|$. Theo @cor:fper-isoperimetric, ta có bất đẳng thức này với hằng số nhỏ hơn $2 \sqrt n$ thay cho $n \omega_n^{1/n}$. Với $n = 2$, hai hằng số là $2.828$ và $3.545$, và với $n = 3$ chúng là $3.464$ và $4.836$.

::: check chk:isop-opening
1. Hai hình có cùng hình dạng và khác kích thước. So sánh các thương $4 \pi A / L^2$ của chúng.
2. Lập luận của Steiner chứng minh phát biểu nào, và nó còn cần thêm phát biểu nào?
3. Vì sao đường kính của một tập trong $\mathbb{R}^3$ không bị chặn theo chu vi của nó, ngay cả với các tập lồi?
:::
