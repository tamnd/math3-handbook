---
title: Các phương trình như 2x + 3y = 6
source: content/S14-linear-functions/03-slope-intercept/03-yeq-two-variables.md
source_hash: "e8c3a3a8"
translator: agent
reviewed_by: ""
---

Một cửa hàng bán bút với giá 2 một chiếc và vở với giá 3 một quyển. Mai tiêu đúng 12. Bạn ấy có thể mua bao nhiêu chiếc bút và bao nhiêu quyển vở? Gọi $x$ là số bút và $y$ là số vở. Khi đó
$$2x + 3y = 12.$$
Phương trình này có hai ẩn. Nó có nhiều hơn một đáp án: 6 chiếc bút và không quyển vở nào, 3 chiếc bút và 2 quyển vở, hoặc không chiếc bút nào và 4 quyển vở. Trong mặt phẳng, các đáp án này là các điểm $(6, 0)$, $(3, 2)$ và $(0, 4)$. Chúng nằm trên một đường thẳng. Trong mục này, ta xem vì sao.

## Phương trình bậc nhất hai ẩn

::: definition def:yeq-two-var (Phương trình bậc nhất hai ẩn) {lean="none: the school name for an equation p x + q y = r in the unknowns x and y, with the numbers p and q not both 0"}
Cho $p$, $q$ và $r$ là các số, trong đó $p$ và $q$ không đồng thời bằng 0. Phương trình $px + qy = r$ với các ẩn $x$ và $y$ là một **phương trình bậc nhất hai ẩn**. Một [[solution|nghiệm]] của nó là một cặp số $(x, y)$ làm cho phương trình đúng.
:::

Ở đây ta dùng các chữ $p$, $q$ và $r$ để chúng không trùng với hệ số góc $m$ và tung độ gốc $b$. Những cuốn sách khác viết $ax + by = c$.

Một số ví dụ: $2x + 3y = 12$ với $p = 2$, $q = 3$, $r = 12$; $x - y = 0$ với $p = 1$, $q = -1$, $r = 0$; $y = 5$, tức là $0x + 1y = 5$; và $x = -2$, tức là $1x + 0y = -2$. Phương trình $y = mx + b$ cũng thuộc loại này, vì nó giống như $-mx + y = b$.

Các phương trình $xy = 6$ và $x^{2} + y = 3$ không phải là phương trình bậc nhất. Trong phương trình thứ nhất, $x$ nhân với $y$. Trong phương trình thứ hai, $x$ được bình phương. Đồ thị của chúng là các đường cong, không phải các đường thẳng.

Một nghiệm là một cặp số, và một cặp số là một điểm của mặt phẳng. Vậy các nghiệm của một phương trình hai ẩn tạo thành một hình: tập hợp mọi điểm $(x, y)$ làm cho phương trình đúng. Ta gọi nó là đồ thị của phương trình, như với một quy tắc.

## Đồ thị là một đường thẳng

::: theorem thm:yeq-two-var-line (Đồ thị của px + qy = r)
Cho $px + qy = r$ là một phương trình bậc nhất hai ẩn.

1. Nếu $q \neq 0$, các nghiệm của nó là các điểm của đường thẳng $y = -\tfrac{p}{q}x + \tfrac{r}{q}$, với hệ số góc $-\tfrac{p}{q}$ và tung độ gốc $\tfrac{r}{q}$.
2. Nếu $q = 0$, các nghiệm của nó là các điểm của đường thẳng đứng $x = \tfrac{r}{p}$.
:::

::: proof
1. Cho $q \neq 0$. Ta biến đổi phương trình bằng các bước của S11, như khi ta [[change-the-subject|đổi biến chính]] của một công thức. Trừ $px$ ở cả hai vế: $qy = -px + r$. Chia mọi hạng tử cho $q$, một số khác 0: $y = -\tfrac{p}{q}x + \tfrac{r}{q}$. Mỗi bước đều có thể làm ngược lại, bằng một phép nhân với $q$ và một phép cộng $px$. Vậy một cặp $(x, y)$ làm cho phương trình đầu đúng khi và chỉ khi nó làm cho phương trình cuối đúng. Hai phương trình có cùng các nghiệm. Theo Chương 2, các nghiệm của phương trình cuối là các điểm của một đường thẳng có hệ số góc $-\tfrac{p}{q}$.
2. Cho $q = 0$. Khi đó $p \neq 0$, và phương trình là $px = r$. Các nghiệm của nó là các cặp có $x = \tfrac{r}{p}$ và $y$ bất kỳ. Đó là các điểm của đường thẳng đứng đi qua $(\tfrac{r}{p}, 0)$.
:::

Vậy mọi phương trình bậc nhất hai ẩn đều có đồ thị là một đường thẳng. Điều ngược lại cũng đúng. Một đường thẳng đứng $x = k$ là đồ thị của $1x + 0y = k$. Một đường thẳng không thẳng đứng là đồ thị của một phương trình $y = mx + b$ nào đó, theo @thm:yeq-unique, và đó là phương trình $-mx + 1y = b$. Vậy các đường thẳng của mặt phẳng và các phương trình bậc nhất hai ẩn tương ứng với nhau.

Trở lại cửa hàng. Phương trình $2x + 3y = 12$ cho $3y = -2x + 12$ và $y = -\tfrac{2}{3}x + 4$. Đồ thị của nó là đường thẳng có hệ số góc $-\tfrac{2}{3}$ và tung độ gốc 4. Mỗi chiếc bút thêm nghĩa là bớt $\tfrac{2}{3}$ quyển vở. Trong câu chuyện, chỉ các số tự nhiên mới có nghĩa, nên Mai có ba lựa chọn $(0, 4)$, $(3, 2)$ và $(6, 0)$ trên đường thẳng.

## Vẽ bằng tung độ gốc và hoành độ giao điểm với trục hoành

Với một phương trình $px + qy = r$, tung độ gốc và hoành độ giao điểm với trục hoành rất dễ tìm. Cho $x = 0$ để tìm tung độ gốc, và cho $y = 0$ để tìm hoành độ giao điểm với trục hoành.

::: example ex:yeq-intercept-method (Vẽ 2x + 3y = 6)
Vẽ đường thẳng $2x + 3y = 6$, như trong @fig:yeq-two-intercepts.

Bước 1. Cho $x = 0$: $3y = 6$, nên $y = 2$. Đường thẳng đi qua $(0, 2)$.

Bước 2. Cho $y = 0$: $2x = 6$, nên $x = 3$. Đường thẳng đi qua $(3, 0)$.

Bước 3. Vẽ đường thẳng qua $(0, 2)$ và $(3, 0)$.

Bước 4. Kiểm tra bằng một nghiệm thứ ba. Với $x = 6$: $12 + 3y = 6$, nên $3y = -6$ và $y = -2$. Điểm $(6, -2)$ nằm trên đường thẳng trong hình vẽ.
:::

::: figure fig:yeq-two-intercepts {fig=s14-yeq-two-intercepts width=0.55}
Đường thẳng $2x + 3y = 6$ đi qua hai điểm cắt trục, $(0, 2)$ và $(3, 0)$. Một nghiệm thứ ba, $(6, -2)$, cũng nằm trên nó. Hệ số góc là $-\tfrac{2}{3}$.
:::

Cách này nhanh khi tung độ gốc và hoành độ giao điểm với trục hoành là các số nguyên. Nó không dùng được với một đường thẳng đi qua gốc tọa độ, như $x - y = 0$, vì hai số này cho cùng một điểm $(0, 0)$. Khi đó ta cần một điểm thứ hai, như $(1, 1)$.

## Đường thẳng nằm ngang và đường thẳng đứng

Hai trường hợp đặc biệt có phương trình ngắn.

- Đường thẳng nằm ngang qua $(a, k)$ là $y = k$. Mọi điểm trên nó có tọa độ thứ hai là $k$, dù tọa độ thứ nhất là bao nhiêu. Hệ số góc của nó là 0.
- Đường thẳng đứng qua $(k, a)$ là $x = k$. Mọi điểm trên nó có tọa độ thứ nhất là $k$. Nó không có hệ số góc, và nó không phải là đồ thị của một hàm số, nhưng nó là đồ thị của phương trình $x = k$.

Ví dụ, trục nằm ngang là đường thẳng $y = 0$, và trục thẳng đứng là đường thẳng $x = 0$.

::: example ex:yeq-rewrite (Viết lại ở dạng hệ số góc và tung độ gốc)
Viết $4x - 2y = 10$ ở dạng hệ số góc và tung độ gốc, và cho biết hệ số góc và tung độ gốc.

Bước 1. Trừ $4x$ ở cả hai vế: $-2y = -4x + 10$.

Bước 2. Chia mọi hạng tử cho $-2$: $y = 2x - 5$.

Bước 3. Hệ số góc là 2, và tung độ gốc là $-5$.

Bước 4. Kiểm tra bằng một điểm. Với $x = 0$, $y = -5$, và $4 \times 0 - 2 \times (-5) = 10$. Kết quả khớp.
:::

::: pitfall pit:yeq-divide-all (Chia mọi hạng tử)
Leo giải $3y = -2x + 6$ để tìm $y$ và viết $y = -2x + 2$. Bạn ấy chia 6 cho 3, nhưng không chia $-2x$. Khi chia một vế của phương trình cho 3, ta phải chia cả vế, tức là mọi hạng tử: $y = -\tfrac{2}{3}x + 2$. Một phép kiểm tra tìm ra lỗi: đường thẳng của Leo đi qua $(1, 0)$, nhưng $2 \times 1 + 3 \times 0 = 2$, không phải 6.
:::

::: check chk:yeq-two-var
1. Phương trình nào sau đây là phương trình bậc nhất hai ẩn: $3x - y = 7$, $xy = 4$, $y = 9$, $x^{2} - y = 1$?
2. Viết $x + 2y = 8$ ở dạng hệ số góc và tung độ gốc. Cho biết hệ số góc, tung độ gốc và hoành độ giao điểm với trục hoành.
3. Vẽ đường thẳng $3x - 4y = 12$ bằng tung độ gốc và hoành độ giao điểm với trục hoành của nó.
4. Viết phương trình của đường thẳng nằm ngang và của đường thẳng đứng qua $(-3, 5)$.
:::
