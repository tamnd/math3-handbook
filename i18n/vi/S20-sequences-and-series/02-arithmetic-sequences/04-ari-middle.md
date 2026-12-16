---
title: "Mỗi số hạng là trung bình cộng của hai số hạng kề nó"
source: content/S20-sequences-and-series/02-arithmetic-sequences/04-ari-middle.md
source_hash: "4a8919dc"
translator: agent
reviewed_by: ""
---

Lấy ba số hạng liền nhau của một cấp số cộng, chẳng hạn $11, 15, 19$. Số hạng ở giữa nằm chính giữa hai số kia: $15 = \frac{11 + 19}{2}$. Điều này đúng trong mọi cấp số cộng, và nó cho ta một phép thử thứ hai.

## Số hạng ở giữa

::: proposition prop:ari-mean (Số hạng ở giữa)
Ba số $a, b, c$ là ba số hạng liền nhau của một cấp số cộng, theo thứ tự này, khi và chỉ khi
$$ b = \frac{a + c}{2}. $$
:::

::: proof
Các số $a, b, c$ là ba số hạng liền nhau của một cấp số cộng khi và chỉ khi hai bước bằng nhau, $b - a = c - b$. Cộng $a + b$ vào hai vế: điều này tương đương với $2b = a + c$, và do đó tương đương với $b = \frac{a + c}{2}$.
:::

Vậy số hạng ở giữa là [[mean|số trung bình cộng]] của hai số hạng kề nó. Tên của dãy số cũng từ đây mà ra: mỗi số hạng là trung bình cộng của hai số hạng bên cạnh. Trên trục số, $b$ là trung điểm của $a$ và $c$, như trong @fig:ari-mean (a).

::: figure fig:ari-mean {fig=s20-ari-mean width=1}
(a) Ba số hạng liền nhau $a, b, c$ trên trục số: $b$ là trung điểm, với một bước $d$ ở mỗi bên. (b) Các số hạng $2, 3.5, 5, 6.5, 8, 9.5$ ghép thành cặp từ hai đầu. Mỗi cặp chồng lên nhau được cùng một chiều cao 11,5.
:::

Từ @prop:ari-mean ta có một phép thử cho cả một dãy số: một dãy số là cấp số cộng khi và chỉ khi mỗi số hạng từ số hạng thứ hai trở đi là trung bình cộng của hai số hạng kề nó. Thật vậy, $a_n = \frac{a_{n-1} + a_{n+1}}{2}$ có nghĩa là $a_n - a_{n-1} = a_{n+1} - a_n$, nên mọi hiệu đều bằng nhau.

::: example ex:ari-three-numbers (Ba số)
Ba số lập thành một cấp số cộng. Tổng của chúng là 27 và tích của chúng là 585. Tìm ba số đó.

Gọi số ở giữa là $a$ và bước là $d$, nên ba số là $a - d, a, a + d$. Cách chọn này làm cho tổng dễ tính: $(a - d) + a + (a + d) = 3a = 27$, nên $a = 9$. Tích là $(9 - d) \cdot 9 \cdot (9 + d) = 9(81 - d^2) = 585$. Vậy $81 - d^2 = 65$, $d^2 = 16$, và $d = 4$ hoặc $d = -4$. Cả hai đều cho các số $5, 9, 13$, theo thứ tự này hoặc thứ tự ngược lại.
:::

## Các cặp từ hai đầu

Trong @fig:ari-mean (b), số hạng đầu và số hạng cuối có tổng là 11,5, số hạng thứ hai và thứ năm cũng vậy, số hạng thứ ba và thứ tư cũng vậy. Dịch vào một vị trí từ mỗi đầu thì cộng thêm $d$ ở một bên và bớt đi $d$ ở bên kia, nên tổng không đổi.

::: proposition prop:ari-pairs (Các cặp có cùng tổng)
Trong một cấp số cộng, nếu $m + n = k + l$ thì $a_m + a_n = a_k + a_l$. Đặc biệt, $a_{n-j} + a_{n+j} = 2a_n$ với $1 \le j < n$.
:::

::: proof
Theo @prop:ari-nth,
$$ a_m + a_n = 2a_1 + (m - 1)d + (n - 1)d = 2a_1 + (m + n - 2)d. $$
Vế phải chỉ phụ thuộc vào $m + n$. Vậy $a_k + a_l = 2a_1 + (k + l - 2)d$ là cùng một số khi $k + l = m + n$. Với khẳng định thứ hai, chú ý rằng hai chỉ số $n - j$ và $n + j$ có tổng là $n + n$.
:::

Trong một danh sách $a_1, a_2, \dots, a_N$, các cặp $a_1 + a_N$, $a_2 + a_{N-1}$, $a_3 + a_{N-2}$, và cứ thế, đều có cùng tổng, vì các chỉ số của chúng có tổng là $N + 1$. Chương 3 biến sự kiện này thành một cách nhanh để cộng cả một danh sách.

## Các số ở giữa

Đôi khi ta biết hai đầu và muốn có các bước bằng nhau giữa chúng. Giả sử ta đặt $k$ số vào giữa $a$ và $b$ sao cho $k + 2$ số này lập thành một cấp số cộng. Khi đó từ $a$ đến $b$ có $k + 1$ bước, nên theo @prop:ari-two-terms,
$$ d = \frac{b - a}{k + 1}. $$
Ví dụ, để đặt 4 số vào giữa 3 và 18, ta lấy $d = \frac{18 - 3}{5} = 3$. Các số đó là $6, 9, 12, 15$. Với $k = 1$, ta được $d = \frac{b - a}{2}$, và số duy nhất ở giữa là $a + \frac{b - a}{2} = \frac{a + b}{2}$, số trung bình cộng của @prop:ari-mean.

::: example ex:ari-stairs (Các bậc bằng nhau)
Các sàn của một ngôi nhà cách nhau 315 cm. Một người thợ muốn làm một cầu thang 18 bậc, mọi bậc cao bằng nhau. Mỗi bậc cao bao nhiêu, và mặt trên của bậc 10 cao hơn sàn dưới bao nhiêu?

Độ cao của mặt trên các bậc lập thành một cấp số cộng từ 0 (sàn dưới) đến 315 (sàn trên), với 18 bước giữa chúng. Vậy mỗi bậc cao $\frac{315}{18} = 17.5$ cm (@fig:ari-stairs). Mặt trên của bậc $n$ cao hơn sàn $17.5n$ cm, và mặt trên của bậc 10 cao hơn sàn 175 cm.
:::

::: figure fig:ari-stairs {fig=s20-ari-stairs width=0.55}
Một cầu thang 18 bậc bằng nhau từ một sàn lên sàn tiếp theo, cao hơn 315 cm. Mỗi bậc cao 17,5 cm, và độ cao của mặt trên các bậc lập thành một cấp số cộng.
:::

::: check chk:ari-middle
1. Tìm $x$ để $7, x, 21$ là một phần của một cấp số cộng.
2. $\frac13, \frac12, \frac23$ có phải là ba số hạng liền nhau của một cấp số cộng không?
3. Trong một cấp số cộng, $a_3 + a_{15} = 50$. Tìm $a_9$ và $a_7 + a_{11}$.
4. Đặt 3 số vào giữa $-2$ và 10 để được một cấp số cộng.
:::
