---
title: "Những phương trình mà đại số không giải được"
source: content/S24-precalculus/12-ready-for-calculus/02-rfc-equations.md
source_hash: "f27ce699"
translator: agent
reviewed_by: ""
---

Một lôgarit giải được $2^x = 8$, nhưng không có cách biến đổi nào giải được $2^x = x + 2$: ẩn số nằm cùng lúc trong một số mũ và trong một tổng. Điều tương tự cũng đúng với $\cos x = x$ và $x e^x = 1$. Ta tìm các nghiệm của chúng với bao nhiêu chữ số thập phân tùy thích bằng hai công cụ: một đồ thị cho thấy chúng nằm ở đâu, và một sự đổi dấu bẫy được từng nghiệm.

## Đếm số nghiệm bằng đồ thị

Viết phương trình dưới dạng $f(x) = g(x)$, vẽ cả hai đồ thị, và đếm số giao điểm. @fig:rfc-crossings thể hiện ba phương trình của ta.

::: figure fig:rfc-crossings {fig=s24-rfc-crossings width=1}
(a) Đường thẳng $y = x$ cắt $y = \cos x$ một lần, gần $x = 0.74$. (b) Đường thẳng $y = x + 2$ cắt $y = 2^x$ hai lần, gần $x = -1.69$ và tại $x = 2$. (c) Với $x > 0$, $y = e^x$ cắt $y = \frac{1}{x}$ một lần, gần $x = 0.57$.
:::

Khung của một bản phác họa biến hình vẽ thành một chứng minh cho số nghiệm.

::: example ex:rfc-count (Có bao nhiêu nghiệm?)
*$\cos x = x$.* Với $x > 1$, $\cos x \le 1 < x$. Với $x < -1$, $\cos x \ge -1 > x$. Vậy mọi nghiệm đều nằm trong $[-1, 1]$. Trên $[-1, 0]$, côsin dương còn $x$ thì không, nên không có nghiệm nào ở đó. Trên $[0, 1]$, $\cos x$ giảm còn $x$ tăng, nên hiệu $\cos x - x$ giảm và bằng 0 nhiều nhất một lần. Có đúng một nghiệm, nếu có nghiệm.

*$x e^x = 1$.* Với $x \le 0$, vế trái nhiều nhất là 0. Với $x > 0$, cả hai thừa số đều tăng, nên vế trái tăng và nhận giá trị 1 nhiều nhất một lần.

*$2^x = x + 2$.* Ở đây $x = 2$ là một nghiệm: $4 = 4$. Ở bên trái, tại $x = -2$ đường cong nằm trên đường thẳng ($\frac14 > 0$), và tại $x = -1$ nó nằm dưới ($\frac12 < 1$). Vậy hai đồ thị cắt nhau giữa $-2$ và $-1$.
:::

Lập luận cuối cùng là công cụ thứ hai: hiệu $2^x - x - 2$ đổi dấu giữa $-2$ và $-1$.

## Định lý đổi dấu

S17 đã dùng @thm:pgr-ivt cho các đa thức: một đa thức đổi dấu thì có một nghiệm ở giữa. Điều tương tự đúng với mọi hàm số có đồ thị không bị đứt, theo nghĩa sau. Một hàm số $f$ *liên tục* trên $[a, b]$ nếu mỗi khi một dãy $x_n$ trong $[a, b]$ dần tới $c$ thì các giá trị $f(x_n)$ dần tới $f(c)$. Lấy các hàm số cơ bản của Chương 1, trừ hàm phần nguyên. Mọi hàm số dựng từ chúng bằng tổng, tích, thương và phép hợp đều có tính chất này tại mọi điểm của tập xác định của nó. Hàm phần nguyên thì không có: $\lfloor x \rfloor$ nhảy tại mỗi số nguyên.

::: theorem thm:rfc-sign-change (Một sự đổi dấu bẫy được một nghiệm)
Cho $f$ liên tục trên $[a, b]$ với $f(a)$ và $f(b)$ trái dấu. Khi đó $f(c) = 0$ với một $c$ nào đó thỏa mãn $a < c < b$.
:::

::: proof
Ta dựng nghiệm bằng cách chia đôi. Đặt $a_0 = a$ và $b_0 = b$. Cho $[a_n, b_n]$ có một sự đổi dấu, lấy trung điểm $m$ của nó. Nếu $f(m) = 0$ thì ta xong. Nếu không, $f(m)$ trái dấu với $f(a_n)$ hoặc với $f(b_n)$. Giữ lại nửa đoạn trên đó dấu thay đổi, và gọi nó là $[a_{n+1}, b_{n+1}]$.

Nếu quá trình không bao giờ dừng, các đầu mút trái $a_n$ không bao giờ giảm và không vượt quá $b$, nên theo @thm:sql-monotone chúng dần tới một số $c$ nào đó. Các độ dài là $b_n - a_n = \frac{b - a}{2^n}$, dần tới 0, nên $b_n$ cũng dần tới $c$. Các giá trị $f(a_n)$ đều cùng một dấu và các giá trị $f(b_n)$ đều mang dấu kia. Theo tính liên tục, cả $f(a_n)$ và $f(b_n)$ đều dần tới $f(c)$. Giới hạn của các số đều lớn hơn hoặc bằng 0 thì lớn hơn hoặc bằng 0, và giới hạn của các số đều nhỏ hơn hoặc bằng 0 thì nhỏ hơn hoặc bằng 0. Vậy $f(c) = 0$, và $c$ không phải là $a$ cũng không phải là $b$, nơi $f$ khác 0. N1 làm rõ ý nghĩa của tính liên tục và kiểm tra khẳng định về các hàm số cơ bản.
:::

Chứng minh này cũng là một công thức tính, và nó chỉ cần dấu của $f$ tại một điểm.

::: definition def:rfc-bisection (Phương pháp chia đôi)
Cho $f$ liên tục trên $[a, b]$ và có một sự đổi dấu. **Phương pháp chia đôi** lặp lại một bước: lấy trung điểm $m$ của đoạn hiện tại, tính dấu của $f(m)$, và giữ lại nửa đoạn trên đó dấu thay đổi. Sau $n$ bước, nó cho kết quả là trung điểm của đoạn cuối cùng.
:::

::: proposition prop:rfc-halving (Cận chia đôi)
Sau $n$ bước của phương pháp chia đôi trên $[a, b]$, đoạn có độ dài $\frac{b - a}{2^n}$ và chứa một nghiệm $c$ của $f$. Trung điểm $m_n$ của nó thỏa mãn
$$ |m_n - c| \le \frac{b - a}{2^{n+1}}. $$
:::

::: proof
Mỗi bước chia đôi độ dài, nên sau $n$ bước độ dài là $\frac{b - a}{2^n}$. Mỗi đoạn được giữ lại đều có một sự đổi dấu, nên theo @thm:rfc-sign-change nó chứa một nghiệm $c$. Một điểm của một đoạn cách trung điểm nhiều nhất một nửa độ dài của đoạn.
:::

Cận này không phụ thuộc vào $f$, nên ta biết trước cần bao nhiêu bước. Sáu chữ số thập phân trên $[0, 1]$ cần $\frac{1}{2^{n+1}} < 0.000\,000\,5$, tức là $2^{n+1} > 2\,000\,000$. Vì $2^{21} = 2\,097\,152$ nên hai mươi bước là đủ.

::: example ex:rfc-bisect (Chia đôi cho x nhân e mũ x bằng 1)
Cho $f(x) = x e^x - 1$. Khi đó $f(0) = -1$ và $f(1) = e - 1 = 1.718$, nên có một nghiệm trong $[0, 1]$, và theo @ex:rfc-count đó là nghiệm duy nhất. @fig:rfc-bisection thể hiện các bước đầu tiên.

| bước | đoạn | trung điểm $m$ | $f(m)$ | giữ lại |
|---|---|---|---|---|
| 1 | $[0, 1]$ | 0.5 | $-0.176$ | nửa phải |
| 2 | $[0.5, 1]$ | 0.75 | $+0.588$ | nửa trái |
| 3 | $[0.5, 0.75]$ | 0.625 | $+0.168$ | nửa trái |
| 4 | $[0.5, 0.625]$ | 0.5625 | $-0.013$ | nửa phải |
| 5 | $[0.5625, 0.625]$ | 0.59375 | $+0.075$ | nửa trái |
| 6 | $[0.5625, 0.59375]$ | 0.578125 | $+0.031$ | nửa trái |

Sau sáu bước, nghiệm nằm trong $[0.5625, 0.578125]$, có độ dài $\frac{1}{64}$. Thêm hai bước nữa cho $[0.5664, 0.5703]$, nên $x = 0.57$ với hai chữ số thập phân. Hai mươi bước cho $x = 0.567\,143$.
:::

::: figure fig:rfc-bisection {fig=s24-rfc-bisection width=0.65}
Đồ thị của $y = x e^x - 1$ trên $[0, 1]$ và năm đoạn đầu tiên của phương pháp chia đôi, đánh số từ 0. Mỗi thanh dài bằng một nửa thanh phía trên nó, và mọi thanh đều chứa nghiệm gần $0.567$, được đánh dấu bằng đường nét đứt.
:::

Hai mươi bước với $\cos x - x$ trên $[0, 1]$ cho $0.739\,085$, con số của nút côsin trong @prop:sql-cos. Với $2^x = x + 2$ trên $[-2, -1]$, chúng cho $-1.690\,093$.

## Lặp, một lần nữa

Chương 8 đã gặp một phương pháp thứ hai. Để giải $x = g(x)$, lặp lại $x_{n+1} = g(x_n)$ từ một giá trị đoán $x_0$. Nếu các số hạng dần tới $L$ và $g$ liên tục thì $L = g(L)$ là một [[fixed-point-of-function|điểm bất động]], như hình mạng nhện của @def:sql-cobweb cho thấy.

::: example ex:rfc-iterate (Một phương trình, hai cách biến đổi)
Phương trình $2^x = x + 2$ có thể viết thành $x = 2^x - 2$ hoặc, với $x > -2$, thành $x = \log_2(x + 2)$.

Với $g(x) = 2^x - 2$ và $x_0 = 0$, các số hạng là
$$ 0, \quad -1, \quad -1.5, \quad -1.646, \quad -1.681, \quad -1.688, \quad -1.690, \ldots $$
Chúng tiến sát về nghiệm bên trái $-1.690$. Từ $x_0 = 2.1$ chúng chạy ra xa: $2.287$, $2.881$, $5.365$, $39.2$. Nghiệm còn lại, 2, đẩy chúng ra xa.

Với $g(x) = \log_2(x + 2)$ và $x_0 = 1$, các số hạng là $1.585$, $1.842$, $1.942$, $1.979$, $1.992$. Chúng tiến sát về 2, nghiệm mà cách biến đổi thứ nhất không thể đạt tới.
:::

Tại giao điểm ở 2, đồ thị của $2^x - 2$ dốc hơn đường thẳng $y = x$, và hình mạng nhện đi ra xa. Đồ thị của $\log_2(x + 2)$ thoải hơn ở đó, và hình mạng nhện tiến sát vào. N1 chứng minh rằng phép lặp hội tụ ở gần một điểm bất động mà tại đó hệ số góc của $g$ có độ lớn nhỏ hơn 1. Phép chia đôi chỉ cần một sự đổi dấu và không bao giờ thất bại, nhưng nó chỉ thu thêm một chữ số nhị phân sau mỗi bước.

::: pitfall pit:rfc-false-change (Đổi dấu qua một chỗ hổng, hoặc không đổi dấu tại một điểm tiếp xúc)
Hàm số $\frac{1}{x}$ bằng $-1$ tại $-1$ và bằng $1$ tại $1$, vậy mà nó không có nghiệm: nó không xác định tại 0, và phép chia đôi tiến sát vào chỗ hổng đó. Hãy kiểm tra tập xác định trước khi tin vào một sự đổi dấu. Theo chiều ngược lại, $(x - 1)^2 e^x = 0$ có một nghiệm tại nơi đồ thị chạm trục mà không cắt qua nó. Không có sự đổi dấu nào, và phép chia đôi không thể tìm ra nghiệm đó.
:::

::: check chk:rfc-equations
1. Chứng tỏ rằng $x^3 + x = 1$ có một nghiệm trong $[0, 1]$, và thực hiện hai bước của phương pháp chia đôi.
2. Bao nhiêu bước chia đôi trên $[2, 3]$ bảo đảm sai số nhỏ hơn $0.001$?
3. Hàm số $\tan x$ âm tại $x = 2$ và dương tại $x = 4$. Phương trình $\tan x = 0$ có nghiệm trong $(2, 4)$ không? Sự đổi dấu có chứng minh được điều đó không?
4. Dùng một đồ thị để đếm số nghiệm của $\ln x = x - 2$.
:::
