---
title: "Cộng và trừ các số hữu tỉ"
source: content/S10-integers-and-rational-numbers/09-rational-numbers/04-adding-rationals.md
source_hash: "3ef7df7d"
translator: agent
reviewed_by: ""
---

Sau một tuần mưa, mực nước của hồ ở trên vạch mốc $\tfrac{2}{3}$ mét. Sau đó nó giảm $\tfrac{3}{4}$ mét. Mực nước mới là bao nhiêu? Sự giảm là một sự thay đổi $-\tfrac{3}{4}$, nên mực nước mới là $\tfrac{2}{3} + (-\tfrac{3}{4}) = \tfrac{2}{3} - \tfrac{3}{4}$. @fig:rq-add cho thấy hai bước di chuyển trên một trục chia theo phần mười hai. Bước thứ nhất đi 8 phần mười hai sang phải, và bước thứ hai đi 9 phần mười hai sang trái. Vậy mực nước kết thúc ở dưới vạch mốc một phần mười hai: $\tfrac{2}{3} - \tfrac{3}{4} = -\tfrac{1}{12}$.

::: figure fig:rq-add {fig=s10-rq-add width=0.9}
Tổng $\tfrac{2}{3} + (-\tfrac{3}{4})$ dưới dạng hai bước di chuyển: $+\tfrac{8}{12}$ từ 0, rồi $-\tfrac{9}{12}$. Các bước di chuyển kết thúc tại $-\tfrac{1}{12}$.
:::

Các bước di chuyển là các bước di chuyển của Chương 3, với các bước một phần mười hai thay cho các bước 1. Vậy các quy tắc cho số nguyên lẽ ra phải dùng được lần nữa. Và chúng dùng được.

::: proposition prop:rq-add-rules (Các quy tắc cộng và trừ)
Các quy tắc của Chương 3 và Chương 4 đúng với mọi số hữu tỉ:

1. Để cộng hai số cùng dấu, hãy cộng các giá trị tuyệt đối của chúng, và giữ nguyên dấu.
2. Để cộng hai số khác dấu, hãy lấy giá trị tuyệt đối lớn hơn trừ giá trị tuyệt đối nhỏ hơn, và lấy dấu của số có giá trị tuyệt đối lớn hơn.
3. Để trừ một số, hãy cộng với số đối của nó: $p - q = p + (-q)$.
:::

::: proof
Ở Chương 3 và Chương 4, các quy tắc đến từ các tính chất của phép cộng, từ $q + (-q) = 0$, và từ ý nghĩa của phép trừ là tìm số còn thiếu. Chương 3 đã chỉ ra rằng các tính chất của phép cộng cũng đúng với phân số và số thập phân, bằng các bước di chuyển trên trục số. Các chứng minh không dùng gì khác. Chúng không dùng việc các số là số nguyên. Vậy cùng các chứng minh đó, từng chữ một, dùng được cho mọi số hữu tỉ.
:::

Với phân số còn có thêm một công cụ. Với một mẫu số chung dương $d$, các tử số là số nguyên, và
$$\frac{a}{d} + \frac{c}{d} = \frac{a + c}{d}.$$
Điều này đúng vì $\tfrac{a}{d}$ là $a$ bước $\tfrac{1}{d}$, và $\tfrac{c}{d}$ là $c$ bước $\tfrac{1}{d}$. Gộp lại, chúng tạo thành $a + c$ bước $\tfrac{1}{d}$. Vậy một tổng các phân số trở thành một tổng các số nguyên ở tử số.

::: example ex:rq-add (Tổng và hiệu)
1. $\tfrac{2}{3} - \tfrac{3}{4} = \tfrac{8}{12} - \tfrac{9}{12} = \tfrac{-1}{12} = -\tfrac{1}{12}$.
2. $\tfrac{3}{4} - \tfrac{5}{6} = \tfrac{9}{12} - \tfrac{10}{12} = -\tfrac{1}{12}$.
3. $-\tfrac{2}{5} + (-\tfrac{1}{10}) = \tfrac{-4}{10} + \tfrac{-1}{10} = \tfrac{-5}{10} = -\tfrac{1}{2}$.
4. $(-7) - (-3) = (-7) + 3 = -4$.
5. $-1.5 + 0.25 = -1.25$: hai số khác dấu, và $1.5 - 0.25 = 1.25$.
:::

::: example ex:rq-add-non (Một ví dụ sai)
Leo viết $(-\tfrac{1}{2}) + (-\tfrac{1}{3}) = -\tfrac{2}{5}$. Bạn ấy cộng các tử số và cộng các mẫu số. Nhưng hai số âm cho một tổng xa 0 hơn mỗi số, còn $-\tfrac{2}{5}$ lại nằm giữa $-\tfrac{1}{2}$ và $-\tfrac{1}{3}$. Với mẫu số chung 6, tổng là $\tfrac{-3}{6} + \tfrac{-2}{6} = \tfrac{-5}{6}$.
:::

## Cách làm: mọi tổng và hiệu

::: example ex:rq-method-add (Trừ một phân số âm)
Tính $-\tfrac{5}{6} - (-\tfrac{3}{8})$.

Bước 1. Đổi phép trừ thành phép cộng với số đối: $-\tfrac{5}{6} - (-\tfrac{3}{8}) = -\tfrac{5}{6} + \tfrac{3}{8}$.

Bước 2. Tìm một mẫu số chung. $\operatorname{lcm}(6, 8) = 24$, nên $-\tfrac{5}{6} = \tfrac{-20}{24}$ và $\tfrac{3}{8} = \tfrac{9}{24}$.

Bước 3. Cộng các tử số như cộng các số nguyên: $(-20) + 9 = -11$.

Bước 4. Vậy đáp số là $\tfrac{-11}{24} = -\tfrac{11}{24}$. Kiểm tra độ lớn: $-\tfrac{5}{6}$ khoảng $-0.83$, và $\tfrac{3}{8} = 0.375$. Tổng khoảng $-0.46$, và $-\tfrac{11}{24}$ khoảng $-0.46$.
:::

::: pitfall pit:rq-numerator-sign (Đưa dấu lên tử số trước)
Trong $-\tfrac{3}{4} + \tfrac{1}{6}$, hãy viết $-\tfrac{3}{4} = \tfrac{-9}{12}$ trước khi cộng. Khi đó $\tfrac{-9}{12} + \tfrac{2}{12} = \tfrac{-7}{12}$. Một lỗi hay gặp là tính $\tfrac{9}{12} + \tfrac{2}{12} = \tfrac{11}{12}$ rồi thêm dấu âm vào phía trước ở cuối, được $-\tfrac{11}{12}$. Hai số khác dấu, nên phải trừ các giá trị tuyệt đối của chúng, không phải cộng.
:::

::: check chk:rq-adding-rationals
1. Tính $\tfrac{1}{4} - \tfrac{2}{3}$ và $-\tfrac{1}{4} - \tfrac{2}{3}$.
2. Tính $-2\tfrac{1}{2} + 1\tfrac{3}{4}$.
3. Nhiệt độ là $-1.8$ độ và nó tăng 2.5 độ. Nhiệt độ mới là bao nhiêu?
4. Không cần tính, $-\tfrac{5}{7} + \tfrac{2}{3}$ là số dương hay số âm? Vì sao?
:::
