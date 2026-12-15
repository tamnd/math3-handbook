---
title: "Mẫu số chung nhỏ nhất"
source: content/S5-fractions/06-different-denominators/04-least-common-denominator.md
source_hash: "cf6da54d"
translator: agent
reviewed_by: ""
---

Tích của hai mẫu số luôn dùng được. Nhưng nó có thể tạo ra các phần nhỏ. Lấy ví dụ $\frac{1}{4} + \frac{1}{6}$. Tích là $4 \times 6 = 24$, nên ta có thể đếm theo phần hai mươi bốn: $\frac{6}{24} + \frac{4}{24} = \frac{10}{24}$. Kết quả đó đúng, nhưng các phần hai mươi bốn thì nhỏ, và các số thì lớn. Có một phần lớn hơn vừa khớp với cả phần tư và phần sáu không? Ở Chương 4 bạn đã gặp một mẫu số chung nhỏ hơn như vậy. Bây giờ ta đặt tên cho nó.

## Bội của các mẫu số

Một phần khớp với các phần tư khi mẫu số của nó là bội của 4. Nó khớp với các phần sáu khi mẫu số của nó là bội của 6. Vậy ta tìm các số vừa là bội của 4 vừa là bội của 6. Ở S4, Chương 8, bạn đã liệt kê các bội bằng các bước nhảy trên trục số. @fig:common-multiples cho thấy các bước nhảy 4 và các bước nhảy 6.

::: figure fig:common-multiples {fig=s5-common-multiples width=0.95}
Một trục số từ 0 đến 24. Các bước nhảy 4 ở phía trên trục đáp xuống ở 4, 8, 12, 16, 20, 24. Các bước nhảy 6 ở phía dưới trục đáp xuống ở 6, 12, 18, 24. Cả hai cùng đáp xuống ở 12 và 24.
:::

- Các bội của 4: 4, 8, **12**, 16, 20, **24**, ...
- Các bội của 6: 6, **12**, 18, **24**, ...

Cả hai loại bước nhảy đều đáp xuống ở 12 và ở 24. Chỗ đầu tiên chúng gặp nhau là 12. Vậy các phần mười hai khớp với các phần tư và với các phần sáu, và 12 là số nhỏ nhất làm được điều này. Ta gọi 12 là **mẫu số chung nhỏ nhất** của $\frac{1}{4}$ và $\frac{1}{6}$. Đó là bội chung nhỏ nhất của hai mẫu số.

::: definition def:common-least (Mẫu số chung nhỏ nhất)
Mẫu số chung nhỏ nhất của hai phân số là số nhỏ nhất vừa là bội của mẫu số này vừa là bội của mẫu số kia.
:::

Bây giờ ta cộng theo phần mười hai. Bốn phần tư là 12 phần mười hai, nên mỗi phần tư là 3 phần mười hai. Mỗi phần sáu là 2 phần mười hai. @fig:common-quarters-sixths cho thấy điều này bằng các dải giấy.

$$\frac{1}{4} + \frac{1}{6} = \frac{3}{12} + \frac{2}{12} = \frac{5}{12}$$

::: figure fig:common-quarters-sixths {fig=s5-common-quarters-sixths width=0.95}
Ba dải giấy có cùng độ dài. Trên: một phần tư, tức là 3 phần mười hai. Giữa: một phần sáu, tức là 2 phần mười hai. Dưới: một dải giấy chia theo phần mười hai, với 3 phần được tô màu và 2 phần được gạch chéo, là năm phần mười hai.
:::

Tổng $\frac{10}{24}$ tính bằng tích là cùng một lượng với $\frac{5}{12}$: cắt mỗi phần mười hai thành 2 phần bằng nhau, và 5 phần mười hai trở thành 10 phần hai mươi bốn. Cả hai kết quả đều đúng. Với mẫu số chung nhỏ nhất, các số nhỏ hơn, và ta thường không cần rút gọn ở cuối.

## Cách tìm

1. Lấy mẫu số lớn hơn.
2. Nó có phải là bội của mẫu số nhỏ hơn không? Nếu có, nó là mẫu số chung nhỏ nhất.
3. Nếu không, lấy bội tiếp theo của mẫu số lớn hơn, và hỏi lại.

Đây là một cách ngắn để lập hai danh sách. Bạn chỉ liệt kê các bội của số lớn hơn, và bạn thử từng bội.

::: example ex:common-sixths-eighths (Phần sáu và phần tám)
Hãy tính $\frac{5}{6} + \frac{3}{8}$. Mẫu số lớn hơn là 8. 8 có phải là bội của 6 không? Không. 16 thì sao? Không. 24 thì sao? Có, $6 \times 4 = 24$. Vậy mẫu số chung nhỏ nhất là 24. Khi đó $\frac{5}{6} = \frac{5 \times 4}{6 \times 4} = \frac{20}{24}$ và $\frac{3}{8} = \frac{3 \times 3}{8 \times 3} = \frac{9}{24}$. Tổng là $\frac{29}{24}$, lớn hơn 1. Tích của hai mẫu số là 48, nên nếu tính theo phần bốn mươi tám thì các số sẽ lớn gấp đôi.
:::

::: example ex:common-three-nine (Khi một mẫu số là bội của mẫu số kia)
Hãy tính $\frac{2}{3} + \frac{2}{9}$. Mẫu số lớn hơn là 9, và 9 là bội của 3. Vậy 9 là mẫu số chung nhỏ nhất, như ở @sec:rename-one. $\frac{2}{3} = \frac{6}{9}$, và tổng là $\frac{8}{9}$.
:::

::: example ex:common-no-shared (Khi tích là mẫu số chung nhỏ nhất)
Hãy tính $\frac{1}{3} + \frac{1}{4}$. Các bội của 4: 4, 8, 12. Bội đầu tiên cũng là bội của 3 là 12, tức là $3 \times 4$. Vậy ở đây mẫu số chung nhỏ nhất là tích. $\frac{1}{3} + \frac{1}{4} = \frac{4}{12} + \frac{3}{12} = \frac{7}{12}$.
:::

::: pitfall pit:common-any-common (Mẫu số chung nào cũng cho kết quả đúng)
Một số người đọc nghĩ rằng tích của hai mẫu số cho kết quả sai. Không phải vậy. Mẫu số chung nào cũng cho đúng lượng. Mẫu số chung nhỏ nhất giữ cho các số nhỏ. Nếu bạn dùng một mẫu số chung lớn hơn, bạn có thể rút gọn kết quả ở cuối, như ở Chương 3.
:::

::: check chk:least-common-denominator
1. Hãy liệt kê năm bội đầu tiên của 6 và của 9. Mẫu số chung nhỏ nhất của $\frac{1}{6}$ và $\frac{1}{9}$ là bao nhiêu?
2. Hãy tính $\frac{1}{6} + \frac{2}{9}$.
3. Hãy tính $\frac{3}{10} + \frac{1}{4}$ bằng mẫu số chung nhỏ nhất.
:::
