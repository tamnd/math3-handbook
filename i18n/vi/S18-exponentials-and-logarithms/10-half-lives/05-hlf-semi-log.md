---
title: Đồ thị nửa lôgarit
source: content/S18-exponentials-and-logarithms/10-half-lives/05-hlf-semi-log.md
source_hash: "e9f922b7"
translator: agent
reviewed_by: ""
---

Một số phép đo có tuân theo một mô hình hàm mũ không? Trên một đồ thị thông thường các điểm nằm trên một đường cong, và nhiều đường cong trông giống nhau. Lôgarit biến đường cong của một mô hình hàm mũ thành một đường thẳng, thứ dễ nhận ra và dễ đo.

## Dữ liệu hàm mũ trên một đường thẳng

::: proposition prop:hlf-straight (Lôgarit của một mô hình hàm mũ)
Cho $Q(t) = a \cdot b^t$ với $a > 0$ và $b > 0$. Khi đó với mọi $t$,
$$ \log Q(t) = \log a + t \log b, $$
nên các điểm $(t, \log Q(t))$ nằm trên đường thẳng có hệ số góc $m = \log b$ và tung độ gốc $c = \log a$. Ngược lại, nếu $\log Q(t) = m t + c$ với mọi $t$, thì $Q(t) = 10^c \cdot \left(10^m\right)^t$.
:::

::: proof
Theo quy tắc tích và quy tắc lũy thừa (@thm:logl-product, @thm:logl-power), $\log\left(a \, b^t\right) = \log a + \log b^t = \log a + t \log b$. Ngược lại, nếu $\log Q(t) = mt + c$, thì theo định nghĩa của [[common-logarithm|lôgarit thập phân]], $Q(t) = 10^{mt + c} = 10^c \cdot 10^{mt} = 10^c \cdot \left(10^m\right)^t$, theo các quy tắc lũy thừa (@thm:rexp-laws).
:::

@fig:hlf-semilog-pair cho thấy mô hình $Q(t) = 50 \cdot 1.5^t$ hai lần. Bên trái trục dọc mang $Q$, và đồ thị là một đường cong. Bên phải nó mang $\log Q$, và đồ thị là một đường thẳng có hệ số góc $\log 1.5 \approx 0.176$.

::: figure fig:hlf-semilog-pair {fig=s18-hlf-semilog-pair width=0.9}
(a) Các điểm của $Q(t) = 50 \cdot 1.5^t$ với $t = 0, 1, \ldots, 8$ trên một đồ thị thông thường. (b) Cũng các điểm đó với chiều cao $\log Q$. Chúng nằm trên đường thẳng $y = 1.699 + 0.176\,t$.
:::

## Giấy nửa lôgarit

Giấy có một thang dọc đặc biệt giúp ta khỏi phải tính từng $\log Q$.

::: definition def:hlf-semi-log-graph (Đồ thị nửa lôgarit)
Một **đồ thị nửa lôgarit** đặt điểm có giá trị $Q$ ở chiều cao $\log Q$, nhưng ghi trên trục giá trị $Q$. Trục ngang có thang thông thường. Giấy có lưới này được gọi là giấy nửa lôgarit.
:::

Trên một đồ thị nửa lôgarit, các vạch 1, 10, 100 và 1000 cách đều nhau, vì lôgarit của chúng là 0, 1, 2 và 3 (@fig:hlf-semilog-paper). Mỗi bước có cùng độ dài nhân với 10, và mỗi bước có độ dài $\log 2 \approx 0.301$ nhân với 2.

::: figure fig:hlf-semilog-paper {fig=s18-hlf-semilog-paper width=0.65}
Giấy nửa lôgarit cho các giá trị từ 1 đến 1000. Các đường lưới nằm ở $1, 2, \ldots, 9, 10, 20, \ldots$, và các đường có ghi số 1, 10, 100 và 1000 cách đều nhau. Các chấm là một đám vi khuẩn nuôi cấy nhân đôi mỗi giờ, từ 3 tế bào đến 768 tế bào. Chúng nằm trên một đường thẳng đi lên $\log 2$ mỗi giờ.
:::

Theo @prop:hlf-straight, hệ số góc của đường thẳng trên một đồ thị nửa lôgarit cho hệ số tăng $b = 10^m$. Một lượng tăng $\log 2$ là một lần nhân đôi, nên ta đọc được thời gian nhân đôi và chu kỳ bán rã từ hệ số góc:
$$ T = \frac{\log 2}{m} \ \text{ nếu } m > 0, \qquad H = \frac{\log 2}{-m} \ \text{ nếu } m < 0. $$

::: pitfall pit:hlf-no-zero (Trục nửa lôgarit không có số 0)
Một trục nửa lôgarit không có vạch cho 0 và không có vạch cho các số âm. Chúng không có lôgarit. Nếu một số đo bằng 0, ta không thể vẽ nó trên giấy nửa lôgarit, và một mô hình hàm mũ không khớp với nó.
:::

## Tìm một mô hình khớp với dữ liệu

Dữ liệu thật không nằm đúng trên một đường thẳng. Ta vẽ một [[trend-line|đường xu hướng]] qua các điểm trên đồ thị nửa lôgarit, rồi đọc mô hình từ đường thẳng đó.

::: example ex:hlf-dice (Một chu kỳ bán rã với xúc xắc)
Một lớp học gieo 200 con xúc xắc. Sau mỗi lần gieo các bạn bỏ ra những con xúc xắc hiện mặt 6, và gieo lại phần còn lại. Các số đếm sau các lần gieo $n = 0, 1, \ldots, 12$ là 200, 166, 141, 118, 99, 80, 69, 57, 45, 38, 33, 26 và 21. Tìm một mô hình và chu kỳ bán rã.

@fig:hlf-dice cho thấy các số đếm trên một đồ thị nửa lôgarit. Các điểm nằm gần một đường thẳng, nên một mô hình hàm mũ khớp. Hai điểm của đường thẳng vẽ bằng mắt là $(0, \log 200) = (0, 2.30)$ và $(12, 1.33)$. Hệ số góc là $m = \frac{1.33 - 2.30}{12} \approx -0.081$, nên $b = 10^{-0.081} \approx 0.830$ và $N(n) \approx 200 \cdot 0.830^n$. Chu kỳ bán rã là $H = \frac{0.301}{0.081} \approx 3.7$ lần gieo.
:::

::: figure fig:hlf-dice {fig=s18-hlf-dice width=0.7}
Các số đếm xúc xắc trong @ex:hlf-dice trên một đồ thị nửa lôgarit, với đường xu hướng vẽ bằng mắt. Đường thẳng đi xuống $\log 2$ trong khoảng 3,7 lần gieo, nên số xúc xắc giảm một nửa sau mỗi 3,7 lần gieo.
:::

Mỗi con xúc xắc hiện mặt 6 với xác suất $\frac16$, nên ta chờ đợi $\frac56$ số xúc xắc ở lại sau mỗi lần gieo. Lý thuyết cho $b = \frac56 \approx 0.833$ và $H = \frac{\log 2}{\log 1.2} \approx 3.80$ lần gieo, gần với các giá trị đo được.

::: remark rem:hlf-not-straight (Khi các điểm uốn cong)
Nếu các điểm trên một đồ thị nửa lôgarit uốn cong, mô hình không phải là hàm mũ. Sự tăng trưởng tuyến tính $Q = 10 + 5t$ cho một đường cong uốn xuống trên đồ thị nửa lôgarit, vì mỗi bước 5 nhân với một hệ số nhỏ dần. Chương 11 đặt cả trục ngang trên một thang lôgarit.
:::

::: check chk:hlf-semi-log
1. Trên giấy nửa lôgarit, đường 3 nằm cao hơn đường 1 bao xa, tính theo các bước thừa số 10? Còn đường 30?
2. Một đường thẳng trên một đồ thị nửa lôgarit đi qua $(0, 40)$ và $(5, 640)$, theo các giá trị của $Q$. Tìm mô hình và thời gian nhân đôi.
3. Các điểm $(t, \log Q)$ của một bộ dữ liệu nằm trên đường thẳng $y = 3 - 0.15\,t$. Tìm mô hình và chu kỳ bán rã.
4. Vì sao đường cong $Q = 2^t + 100$ không cho một đường thẳng trên đồ thị nửa lôgarit?
:::
