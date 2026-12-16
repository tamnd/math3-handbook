---
title: "Công thức của số hạng thứ n"
source: content/S20-sequences-and-series/01-number-patterns/02-npt-formulas.md
source_hash: "4dca0cc2"
translator: agent
reviewed_by: ""
---

Lan có 5 đồng xu và mỗi tuần bỏ thêm 3 đồng. Quy tắc bước “bắt đầu từ 5 và cộng 3” cho 5, 8, 11, 14, ... Để tìm số hạng của tuần 100, quy tắc bước cần 99 phép cộng. Một công thức cho kết quả trong một dòng.

## Công thức

Một công thức cho số hạng $a_n$ từ chỉ số $n$ của nó là công thức của **số hạng thứ n**. Với các đồng xu của Lan, $a_n = 3n + 2$. Mỗi bước cộng thêm 3, và $3 \cdot 1 + 2 = 5$ là số hạng thứ nhất. Vậy $a_{100} = 302$, không cần các số hạng trước đó.

Một công thức là một [[general-rule]] của S8, viết với chỉ số $n$. Sau đây là một số công thức và các số hạng đầu của chúng.

| công thức | $a_1$ | $a_2$ | $a_3$ | $a_4$ | $a_5$ |
|---|---|---|---|---|---|
| $a_n = 2n - 1$ | 1 | 3 | 5 | 7 | 9 |
| $a_n = n^2$ | 1 | 4 | 9 | 16 | 25 |
| $a_n = \frac1n$ | 1 | $\frac12$ | $\frac13$ | $\frac14$ | $\frac15$ |
| $a_n = (-1)^n$ | $-1$ | 1 | $-1$ | 1 | $-1$ |
| $a_n = \frac{n}{n + 1}$ | $\frac12$ | $\frac23$ | $\frac34$ | $\frac45$ | $\frac56$ |

Lũy thừa $(-1)^n$ bằng 1 khi $n$ chẵn và bằng $-1$ khi $n$ lẻ. Nó là một công cụ có ích cho các dấu đổi ở mỗi bước.

::: example ex:npt-guess (Từ các số hạng tới một công thức)
Tìm một công thức của số hạng thứ $n$ của mỗi dãy số.

(a) $4, 7, 10, 13, \dots$ (b) $1, -\frac12, \frac13, -\frac14, \dots$ (c) $2, 6, 12, 20, 30, \dots$

(a) Mỗi số hạng lớn hơn số hạng đứng trước nó 3 đơn vị. Vậy $a_n$ là $3n$ cộng với một số cố định, và $a_1 = 4$ cho $a_n = 3n + 1$.

(b) Bỏ các dấu đi, các số hạng là $\frac1n$. Dấu là $+$ khi $n$ lẻ và $-$ khi $n$ chẵn, và $(-1)^{n+1}$ làm được điều này. Vậy $a_n = \frac{(-1)^{n+1}}{n}$.

(c) Các số hạng là $1 \cdot 2$, $2 \cdot 3$, $3 \cdot 4$, $4 \cdot 5$ và $5 \cdot 6$. Vậy $a_n = n(n + 1)$.
:::

Mỗi câu trả lời của @ex:npt-guess khớp với các số hạng mà ta thấy. Đó là một phỏng đoán tốt, nhưng không phải là quy tắc duy nhất có thể có. @sec:npt-many-rules sẽ quay lại câu hỏi này.

## Đồ thị của một dãy số

Một dãy số là một hàm số, nên nó có đồ thị. Đồ thị của $(a_n)$ là tập các điểm $(n, a_n)$. Với mỗi số nguyên dương $n$ có một điểm, nên đồ thị là một hàng các chấm rời nhau, không phải một đường thẳng hay một đường cong.

::: example ex:npt-dots
Vẽ dãy số $a_n = n^2 - 6n + 10$ với $n = 1, \dots, 7$.

Các số hạng là $a_1 = 1 - 6 + 10 = 5$, $a_2 = 2$, $a_3 = 1$, $a_4 = 2$, $a_5 = 5$, $a_6 = 10$ và $a_7 = 17$. @fig:npt-dots cho thấy bảy điểm đó.
:::

::: figure fig:npt-dots {fig=s20-npt-dots width=0.6}
Dãy số $a_n = n^2 - 6n + 10$ là bảy chấm. Đường parabol nét đứt $y = x^2 - 6x + 10$ đi qua chúng, nhưng chỉ các chấm thuộc về dãy số.
:::

Parabol ở S15 là đồ thị của một hàm số trên mọi số thực. Dãy số chỉ dùng các giá trị của nó tại $1, 2, 3, \dots$ Điểm $(2.5, 1.25)$ nằm trên parabol, nhưng không phải là một điểm của dãy số, vì 2,5 không phải là một vị trí.

## Một số có phải là số hạng không?

Một công thức cũng trả lời câu hỏi ngược lại: cho một số, nó có phải là một số hạng của dãy số không? Số $c$ là một số hạng khi phương trình $a_n = c$ có một nghiệm $n$ là một số nguyên dương $1, 2, 3, \dots$

::: example ex:npt-is-term-linear
100 và 101 có phải là số hạng của dãy số $a_n = 3n + 2$ không?

Phương trình $3n + 2 = 100$ cho $n = \frac{98}{3}$, không phải là một số nguyên dương. Vậy 100 không phải là một số hạng. Phương trình $3n + 2 = 101$ cho $n = 33$, nên $101 = a_{33}$. @fig:npt-term-test cho thấy các số hạng gần 100: số 100 nằm giữa $a_{32} = 98$ và $a_{33} = 101$.
:::

::: figure fig:npt-term-test {fig=s20-npt-term-test width=0.9}
Các số hạng $a_n = 3n + 2$ từ $a_{28} = 86$ đến $a_{34} = 104$ trên một trục số. Chúng cách nhau 3. Chấm rỗng tại 100 nằm giữa hai số hạng, nên 100 không phải là một số hạng.
:::

Với một công thức bậc hai, phương trình là một [[quadratic-equation]] ẩn $n$. Nó có thể có hai nghiệm, và chỉ một nghiệm là số nguyên dương $n \ge 1$ mới là một vị trí.

::: example ex:npt-is-term-quad
132 và 100 có phải là số hạng của dãy số $a_n = n^2 + n$ không?

Với 132 ta giải $n^2 + n - 132 = 0$. Phân tích thành nhân tử ta được $(n - 11)(n + 12) = 0$, nên $n = 11$ hoặc $n = -12$ (@thm:zp-zero-product). Chỉ $n = 11$ là một vị trí, nên $132 = a_{11}$.

Với 100 ta giải $n^2 + n - 100 = 0$. Công thức nghiệm cho $n = \frac{-1 \pm \sqrt{401}}{2}$ (@thm:qf-formula). Vì $20^2 = 400 < 401 < 441 = 21^2$, số $\sqrt{401}$ không phải là một số nguyên dương, và không nghiệm nào là số nguyên dương. Vậy 100 không phải là một số hạng. Ta cũng có thể thấy điều này từ các số hạng: $a_9 = 90$ và $a_{10} = 110$, và các số hạng tăng dần, nên không số hạng nào bằng 100.
:::

::: pitfall pit:npt-shift (Số hạng tiếp theo không phải là số hạng cộng 1)
Với $a_n = n^2$, Kenji viết $a_{n+1} = n^2 + 1$. Như vậy là sai. Ký hiệu $a_{n+1}$ có nghĩa là: thay $n$ bằng $n + 1$ trong công thức. Vậy $a_{n+1} = (n + 1)^2 = n^2 + 2n + 1$. Cũng vậy, $a_{2n} = (2n)^2 = 4n^2$, chứ không phải $2n^2$. Hãy đặt chỉ số mới trong ngoặc trước, rồi mới tính.
:::

::: check chk:npt-formulas
1. Viết bốn số hạng đầu của $a_n = 5n - 3$ và của $b_n = \frac{(-1)^n}{n^2}$.
2. Tìm một công thức của số hạng thứ $n$ của $6, 11, 16, 21, \dots$ và của $\frac12, \frac14, \frac18, \frac1{16}, \dots$
3. 200 có phải là một số hạng của $a_n = 4n - 3$ không? Còn 201 thì sao?
4. Cho $a_n = n^2 - n$. Viết $a_{n+1}$ và $a_{2n}$ thành các công thức theo $n$.
:::
