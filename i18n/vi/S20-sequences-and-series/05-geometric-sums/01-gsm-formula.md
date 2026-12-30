---
title: "Tổng của một cấp số nhân"
source: content/S20-sequences-and-series/05-geometric-sums/01-gsm-formula.md
source_hash: "9932b28a"
translator: agent
reviewed_by: ""
---

Một tổng cổ của một cấp số nhân là Bài toán 79 của cuộn giấy cói Rhind. Người chép sách Ai Cập Ahmose đã chép lại cuộn bài toán này vào khoảng năm 1650 TCN, từ các văn bản cũ hơn [@chace1927, p. 1]. Bài toán 79 liệt kê năm từ cùng năm số trong một cột: nhà 7, mèo 49, chuột 343, lúa mì spelt 2401, hekat 16807. Sau đó nó cộng chúng lại, và tổng là 19607 [@chace1927, p. 112]. @fig:gsm-rhind cho thấy một cách hiểu các từ này.

::: figure fig:gsm-rhind {fig=s20-gsm-rhind width=0.95}
Một cách hiểu Bài toán 79. Có 7 ngôi nhà, mỗi nhà có 7 con mèo, mỗi con mèo ăn 7 con chuột, mỗi con chuột sẽ ăn 7 bông lúa mì spelt, và mỗi bông cho 7 đấu (hekat) hạt. Hình vẽ đi theo một ngôi nhà, một con mèo và một con chuột. Mỗi tầng có số lượng gấp 7 lần tầng trước nó.
:::

Mỗi số trong danh sách bằng 7 lần số đứng trước nó, nên danh sách là một [[geometric-sequence|cấp số nhân]] với số hạng đầu 7 và [[common-ratio|công bội]] 7. Chace giải thích các từ bằng cách hiểu này, nhưng người chép sách cộng nhà, mèo và hạt lại với nhau. Ông quan tâm đến các con số. Trong mục này ta tìm một công thức ngắn gọn cho một tổng như vậy.

## Công thức

::: definition def:gsm-geometric-series (Tổng của cấp số nhân)
**Tổng của cấp số nhân** là tổng $n$ số hạng đầu của một cấp số nhân:
$$ S_n = a + ar + ar^2 + \dots + ar^{n-1}. $$
Số hạng đầu là $a$, công bội là $r$, và số hạng cuối là $ar^{n-1}$. Số mũ của số hạng cuối là $n - 1$, nhỏ hơn số số hạng 1 đơn vị.
:::

Trong S18, bạn đã chứng minh tổng $1 + m + m^2 + \dots + m^{n-1} = \frac{m^n - 1}{m - 1}$ với $m \ne 1$ (@prop:cmpd-sum). Một tổng của cấp số nhân bằng $a$ nhân với một tổng như vậy.

::: theorem thm:gsm-sum (Tổng của một cấp số nhân)
Cho $a$ và $r$ là các số và cho $n \ge 1$ là một số tự nhiên. Nếu $r \ne 1$ thì
$$ a + ar + \dots + ar^{n-1} = a \cdot \frac{r^n - 1}{r - 1} = a \cdot \frac{1 - r^n}{1 - r}. $$
Nếu $r = 1$ thì tổng bằng $na$.
:::

::: proof
Đưa $a$ ra khỏi mỗi số hạng: $S_n = a\left(1 + r + \dots + r^{n-1}\right)$. Với $r \ne 1$, @prop:cmpd-sum với $m = r$ cho dạng thứ nhất. Nhân cả tử và mẫu của phân số với $-1$ để được dạng thứ hai. Với $r = 1$, cả $n$ số hạng đều bằng $a$, nên tổng bằng $na$.
:::

Chứng minh trong S18 nhân tổng với công bội rồi trừ đi. @fig:gsm-shift cho thấy vì sao cách này có hiệu quả. Các số hạng của $rS_n$ là các số hạng của $S_n$ dời sang phải một vị trí. Mọi số hạng đều triệt tiêu, trừ số hạng cuối của $rS_n$ và số hạng đầu của $S_n$, nên $rS_n - S_n = ar^n - a$.

::: figure fig:gsm-shift {fig=s20-gsm-shift width=0.95}
Tổng $S_5 = 3 + 6 + 12 + 24 + 48$ ở hàng trên, và $2S_5$ ở hàng dưới. Mỗi số hạng của $2S_5$ là số hạng tiếp theo của $S_5$, nên hai hàng có chung bốn số hạng. Khi trừ, chỉ còn lại $96$ và $3$, và $2S_5 - S_5 = 96 - 3 = 93$.
:::

Nói bằng lời: tổng bằng số hạng đầu nhân với hiệu của công bội lũy thừa số số hạng và 1, chia cho hiệu của công bội và 1. Dùng dạng có $r^n - 1$ khi $r > 1$, và dạng có $1 - r^n$ khi $r < 1$. Khi đó cả tử và mẫu đều dương.

::: example ex:gsm-rhind (Các con số của người chép sách)
Với Bài toán 79, $a = 7$, $r = 7$ và $n = 5$. Vậy tổng là $7 \cdot \frac{7^5 - 1}{6} = 7 \cdot \frac{16\,806}{6} = 7 \cdot 2801 = 19\,607$.

Cuộn giấy cói cũng tìm tổng dưới dạng $2801 \cdot 7$ [@chace1927, p. 112]. Thừa số 2801 là tổng $1 + 7 + 49 + 343 + 2401$, và bảy lần tổng này là tổng của bài toán. Ta không biết người chép sách đã tìm ra 2801 bằng cách nào.
:::

## Đếm số số hạng trước

Công thức cần số số hạng $n$. Số hạng cuối $ar^{n-1}$ cho bạn biết $n$: tìm số mũ của $r$ trong nó, rồi cộng thêm 1.

::: example ex:gsm-count (Tổng $3 + 6 + 12 + \dots + 1536$)
Công bội là 2 và $\frac{1536}{3} = 512 = 2^9$. Vậy số hạng cuối là $3 \cdot 2^9$, và có $9 + 1 = 10$ số hạng. Tổng là
$$ 3 \cdot \frac{2^{10} - 1}{2 - 1} = 3 \cdot 1023 = 3069. $$
:::

::: pitfall pit:gsm-count (Số mũ không phải là số số hạng)
Tom thấy $1536 = 3 \cdot 2^9$ và thay $n = 9$ vào công thức. Bạn ấy được $3(2^9 - 1) = 1533$, tức là bỏ sót số hạng cuối 1536. Số hạng đầu là $3 \cdot 2^0$, nên các số mũ chạy từ 0 đến 9, và có 10 số mũ. Hãy thử quy tắc trên một tổng ngắn: $3 + 6 = 9$ có số hạng cuối $3 \cdot 2^1$ và hai số hạng, và $3(2^2 - 1) = 9$.
:::

## Các tổng tăng như thế nào

Các tổng $S_1, S_2, S_3, \dots$ của một cấp số nhân tạo thành một dãy số mới. @fig:gsm-sums so sánh hai trường hợp. Với $r = 2$, các tổng là $1, 3, 7, 15, \dots$ Mỗi tổng bằng hai lần tổng đứng trước cộng 1, nên các tổng tăng mãi không dừng. Với $r = \frac12$, các tổng $1, 1.5, 1.75, 1.875, \dots$ cũng tăng, nhưng chúng luôn nhỏ hơn 2. Công thức cho thấy lý do: $S_n = 2\left(1 - \frac{1}{2^n}\right)$, và biểu thức trong ngoặc nhỏ hơn 1. Chương 11 hỏi điều gì xảy ra khi ta cộng tất cả các số hạng của một dãy số như vậy.

::: figure fig:gsm-sums {fig=s20-gsm-sums width=0.9}
Các tổng $S_n$ với $n = 1$ đến 6. (a) Dãy số $1, 2, 4, \dots$ với công bội 2: các tổng $2^n - 1$ tăng ngày càng nhanh. (b) Dãy số $1, \frac12, \frac14, \dots$ với công bội $\frac12$: các tổng $2 - \frac{1}{2^{n-1}}$ nhích dần lên tới đường nét đứt tại 2 và luôn nằm dưới đường đó.
:::

Với một cấp số cộng, các tổng tuân theo một quy tắc bậc hai (@prop:gau-quadratic). Với một cấp số nhân, chúng tuân theo một quy tắc có lũy thừa.

::: proposition prop:gsm-sums-rule (Các tổng của một cấp số nhân)
Cho $r \ne 0$ và $r \ne 1$.

1. Các tổng của cấp số nhân có số hạng đầu $a$ và công bội $r$ là $S_n = c\left(r^n - 1\right)$, với $c = \frac{a}{r - 1}$.
2. Ngược lại, cho $c \ne 0$. Nếu các tổng của một dãy số là $S_n = c\left(r^n - 1\right)$ với mọi $n \ge 1$ thì dãy số đó là cấp số nhân, với số hạng đầu $c(r - 1)$ và công bội $r$.
:::

::: proof
Phần 1 là @thm:gsm-sum. Với phần 2, số hạng đầu là $a_1 = S_1 = c(r - 1)$. Với $n \ge 2$, ta được mỗi số hạng từ hai tổng, như ở Chương 3:
$$ a_n = S_n - S_{n-1} = c\left(r^n - r^{n-1}\right) = c(r - 1)r^{n-1}. $$
Đẳng thức này cũng đúng với $n = 1$. Vậy $a_n = a_1 r^{n-1}$ với $a_1 = c(r - 1) \ne 0$, và dãy số là cấp số nhân với công bội $r$.
:::

Chẳng hạn, nếu $S_n = 5\left(3^n - 1\right)$ thì $a_1 = 10$ và $r = 3$, và dãy số là $10, 30, 90, \dots$. Kiểm tra: $S_2 = 5 \cdot 8 = 40 = 10 + 30$.

::: check chk:gsm-formula
1. Tính $2 + 10 + 50 + \dots + 2 \cdot 5^7$. Có bao nhiêu số hạng?
2. Một tổng của cấp số nhân có $a = 4$, $r = 3$ và $S_n = 4372$. Tìm $n$.
3. Các tổng của một dãy số là $S_n = 2^{n+1} - 2$. Tìm $a_1$ và công bội.
:::
