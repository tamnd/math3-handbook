---
title: Những khai triển nổi tiếng khác
source: content/T1-elementary-number-theory/07-continued-fractions/06-cfr-famous.md
source_hash: "22ceb436"
translator: agent
reviewed_by: ""
---

Khai triển của các số vô tỉ bậc hai lặp lại. Các số khác có thể có một quy luật rõ ràng, không có quy luật nào đã biết, hoặc có quy luật của một số điển hình.

## Số $e$

Euler tìm ra khai triển của $e$ trong cùng bài báo năm 1737 mà ở đó ông nghiên cứu các khai triển tuần hoàn [@euler1744]:
$$
e = [2; 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, \dots] ,
$$
với các thương riêng $1, 2k, 1$ với $k = 1, 2, 3, \dots$. Ta phát biểu nó mà không chứng minh. Khai triển là vô hạn, nên $e$ vô tỉ. Nó không tuần hoàn, nên theo @prop:cfr-euler-periodic và @thm:cfr-lagrange-periodic, $e$ cũng không phải là một số vô tỉ bậc hai. Các phân số hội tụ $2, 3, \frac83, \frac{11}{4}, \frac{19}{7}, \frac{87}{32}, \dots$ của nó tiến nhanh đến $e = 2.71828\dots$.

## Số $\pi$

Không có quy luật nào đã biết trong $\pi = [3; 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, \dots]$. Các phép kiểm thử Go tính các số hạng này từ một giá trị 50 chữ số của $\pi$. Một giá trị với 50 chữ số đúng xác định vài chục thương riêng đầu tiên, vì sai số của $p_n/q_n$ giảm như $1/q_n^2$.

Chứng minh đầu tiên rằng $\pi$ vô tỉ cũng dùng liên phân số, dù không phải liên phân số đơn giản. Trong một bài báo gửi Viện Hàn lâm Berlin năm 1768, Lambert khai triển $\tan x$ thành một liên phân số. Từ đó ông chứng minh rằng $\tan x$ vô tỉ với mỗi số hữu tỉ $x \neq 0$ [@oconnor2004l]. Vì $\tan(\pi/4) = 1$ là số hữu tỉ, $\pi/4$ vô tỉ, và do đó $\pi$ cũng vậy. Niven đưa ra một chứng minh ngắn dài một trang vào năm 1947 (@exr:cfr-niven).

## Một số điển hình

Các thương riêng của một số điển hình trông như thế nào? @fig:cfr-gauss-kuzmin đếm chúng với 10 000 số chọn ngẫu nhiên, mỗi số 20 thương riêng. Khoảng 41 phần trăm bằng 1, khoảng 17 phần trăm bằng 2, và các giá trị lớn thì hiếm.

::: figure fig:cfr-gauss-kuzmin {fig=t1-cfr-gauss-kuzmin width=0.95}
Tỉ lệ các thương riêng bằng $k$ trong 20 thương riêng đầu tiên của 10 000 số ngẫu nhiên (các cột), và luật Gauss-Kuzmin $\log_2\bigl(1 + \frac{1}{k(k + 2)}\bigr)$ (các chấm), với $k = 1, \dots, 10$.
:::

Các cột tuân theo một luật mà Gauss tìm ra năm 1800. Ông phát biểu nó trong một lá thư gửi Laplace năm 1812 [@knuth1997], và Kuzmin chứng minh nó năm 1928 [@kuzmin1932].

::: proposition prop:cfr-gauss-kuzmin (Luật Gauss-Kuzmin)
Với một số ngẫu nhiên $x$ chọn đều từ $(0, 1)$, xác suất để $a_n = k$ tiến đến $\log_2\bigl(1 + \frac{1}{k(k + 2)}\bigr)$ khi $n \to \infty$.
:::

Các giá trị là $0.415$ với $k = 1$, $0.170$ với $k = 2$ và $0.093$ với $k = 3$. Tổng của chúng bằng 1, vì tổng theo $k \leq K$ là tổng lồng nhau và bằng $\log_2 \frac{2(K + 1)}{K + 2}$. Luật này đúng với hầu hết mọi $x$, nhưng không đúng với các số vô tỉ bậc hai, vì các thương riêng của chúng bị chặn, và cũng không đúng với $e$. Với $\pi$ thì chưa ai biết.

::: check chk:cfr-famous
1. Tính các phân số hội tụ của $e$ đến $\frac{87}{32}$ từ khai triển.
2. Vì sao khai triển của $e$ cho thấy $e$ không phải là nghiệm của $A x^2 + B x + C$ với các số nguyên $A, B, C$ không đồng thời bằng 0?
3. Kiểm tra rằng tổng các giá trị Gauss-Kuzmin với $k = 1, 2, 3$ bằng $\log_2 \frac{8}{5}$.
:::
