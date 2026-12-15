---
title: Bảng nguyên hàm
source: content/N1-calculus/12-techniques/01-tech-table.md
source_hash: "26679a89"
translator: agent
reviewed_by: ""
---

Theo dạng thứ hai của định lý cơ bản (@thm:ftc-second), $\int_a^b f = [G]_a^b$ khi $f$ khả tích trên $[a, b]$ và $G$ là một nguyên hàm của $f$ trên một khoảng chứa $[a, b]$. Vậy một bảng nguyên hàm là một bảng tích phân. Ở phổ thông, một bảng như vậy là một danh sách các quy tắc phải học thuộc. Ở đây mỗi dòng là một khẳng định về một đạo hàm, và ta chứng minh nó. Bảng dùng các hàm từ Chương 16: hàm mũ $e^x = \exp x$ (@def:exp), lôgarit tự nhiên $\ln$ (@def:log), sin và côsin (@def:sin, @def:cos), tang và arctang (@def:tan, @def:arctan).

| $f(x)$ | một nguyên hàm $G(x)$ | khoảng | lý do |
| --- | --- | --- | --- |
| $x^n$, $n \ge 0$ nguyên | $\dfrac{x^{n+1}}{n+1}$ | $\mathbb{R}$ | @prop:power-rule |
| $x^n$, $n \le -2$ nguyên | $\dfrac{x^{n+1}}{n+1}$ | $(0, \infty)$ hoặc $(-\infty, 0)$ | @prop:power-rule |
| $x^r$, $r \ne -1$ thực | $\dfrac{x^{r+1}}{r+1}$ | $(0, \infty)$ | @eq:elem-xr-derivative |
| $\dfrac1x$ | $\ln \lvert x \rvert$ | $(0, \infty)$ hoặc $(-\infty, 0)$ | @thm:elem-log-derivative |
| $e^{ax}$, $a \ne 0$ | $\dfrac{e^{ax}}{a}$ | $\mathbb{R}$ | @thm:exp-derivative |
| $\sin x$ | $-\cos x$ | $\mathbb{R}$ | @thm:sin-cos-derivatives |
| $\cos x$ | $\sin x$ | $\mathbb{R}$ | @thm:sin-cos-derivatives |
| $\dfrac{1}{\cos^2 x}$ | $\tan x$ | $(-\pi/2, \pi/2)$ | @eq:elem-tan-derivative |
| $\dfrac{1}{1 + x^2}$ | $\arctan x$ | $\mathbb{R}$ | @eq:elem-arctan-derivative |
| $\dfrac{1}{\sqrt{1 - x^2}}$ | $\arcsin x$ | $(-1, 1)$ | @exr:elem-arcsin |
| $\ln x$ | $x \ln x - x$ | $(0, \infty)$ | quy tắc tích |

::: proposition prop:tech-table (Bảng nguyên hàm)
Trong mỗi dòng của bảng trên, hàm $G$ là một nguyên hàm của $f$ trên mỗi khoảng của dòng đó.
:::

::: proof
Ta lấy đạo hàm $G$ trong từng dòng. Quy tắc lũy thừa (@prop:power-rule) cho $(x^{n+1})' = (n + 1) x^n$ với mọi số nguyên $n$, trên $\mathbb{R}$ khi $n \ge 0$ và ở ngoài 0 khi $n \le -2$. Ta chia cho $n + 1 \ne 0$. Với $r$ thực, @eq:elem-xr-derivative cho $(x^{r+1})' = (r + 1) x^r$ trên $(0, \infty)$. Trên $(0, \infty)$ ta có $\ln' x = 1/x$ theo @thm:elem-log-derivative. Trên $(-\infty, 0)$, quy tắc dây chuyền (@thm:chain-rule) cho $\big(\ln(-x)\big)' = \frac{1}{-x} \cdot (-1) = \frac1x$. Theo @thm:exp-derivative và quy tắc dây chuyền, $(e^{ax})' = a e^{ax}$. Các dòng của sin và côsin là @thm:sin-cos-derivatives: $(-\cos)' = \sin$ và $\sin' = \cos$. Các dòng của tang và arctang là @eq:elem-tan-derivative và @eq:elem-arctan-derivative. Dòng của arcsin là phần 2 của @exr:elem-arcsin. Ở dòng cuối, quy tắc tích (@thm:derivative-rules) cho $(x \ln x - x)' = \ln x + x \cdot \frac1x - 1 = \ln x$.
:::

::: lean prop:tech-table
:::

## Ba quy tắc mở rộng bảng

Quy tắc dây chuyền biến mỗi dòng thành một họ các dòng.

1. Nếu $G$ là một nguyên hàm của $f$ trên một khoảng và $a \ne 0$ thì $\frac1a G(ax + b)$ là một nguyên hàm của $f(ax + b)$, trên tập các $x$ có $ax + b$ thuộc khoảng đó.
2. Nếu $g$ khả vi và không có không điểm trên một khoảng thì $\ln \lvert g \rvert$ là một nguyên hàm của $g'/g$ trên khoảng đó. Lý do là dòng của $1/x$ và quy tắc dây chuyền.
3. Nếu $g$ khả vi trên một khoảng và $r \ne -1$ thì $g^{r+1}/(r + 1)$ là một nguyên hàm của $g^r g'$, trong đó $g > 0$ khi $r$ không phải là số nguyên.

Quy tắc thứ ba là phép đổi biến (@thm:substitution) đọc theo chiều ngược lại, và hai quy tắc kia cũng vậy. Tích phân từng phần (@thm:integration-by-parts) cho thêm một dòng: với $\ln x = 1 \cdot \ln x$, lấy $g' = 1$. Khi đó
$$ \int_1^x \ln t \, dt = \big[ t \ln t \big]_1^x - \int_1^x t \cdot \frac1t \, dt = x \ln x - x + 1 , $$
và đây là cách tìm dòng cuối của bảng nếu bạn chưa biết nó.

::: example ex:tech-table (Các tích phân từ bảng)
1. Theo quy tắc 1 với $a = 2$, $\int_0^1 e^{2x} \, dx = \big[ \tfrac12 e^{2x} \big]_0^1 = \tfrac12 (e^2 - 1) \approx 3.1945$.
2. Theo quy tắc 1 với $a = 2$ và dòng của arctang, $\int_0^{1/2} \frac{dx}{1 + 4x^2} = \big[ \tfrac12 \arctan(2x) \big]_0^{1/2} = \tfrac12 \arctan 1 = \frac\pi8$, vì $\arctan 1 = \pi/4$ theo Chương 16.
3. Theo quy tắc 2 với $g(x) = 1 + x^2$, $\int_0^1 \frac{x}{1 + x^2} \, dx = \tfrac12 \big[ \ln(1 + x^2) \big]_0^1 = \tfrac12 \ln 2 \approx 0.3466$.
4. Theo quy tắc 2 với $g = \cos$, dương trên $(-\pi/2, \pi/2)$, hàm $-\ln(\cos x)$ là một nguyên hàm của $\tan x = \sin x / \cos x$ trên khoảng đó. Vậy $\int_0^{\pi/4} \tan x \, dx = -\ln \cos(\pi/4) = \ln \sqrt 2 = \tfrac12 \ln 2$, với $\cos(\pi/4) = 1/\sqrt 2$ theo Chương 16.
5. Theo quy tắc 3 với $g(x) = 1 + x^3$ và $r = \tfrac12$, $\int_0^2 x^2 \sqrt{1 + x^3} \, dx = \tfrac13 \cdot \tfrac23 \big[ (1 + x^3)^{3/2} \big]_0^2 = \tfrac29 (27 - 1) = \tfrac{52}{9}$.
:::

::: pitfall pit:tech-different-forms
Hai cách làm có thể cho các nguyên hàm trông khác nhau. Với $2 \sin x \cos x$, quy tắc 3 với $g = \sin$ cho $\sin^2 x$, và quy tắc 3 với $g = \cos$ cho $-\cos^2 x$. Cả hai đều đúng. Chúng sai khác nhau hằng số $\sin^2 x + \cos^2 x = 1$ (@prop:sin-sq-add-cos-sq), đúng như @prop:antiderivatives-differ-by-constant nói. Trước khi tìm lỗi, hãy kiểm tra xem hai đáp số có sai khác nhau một hằng số không.
:::

## Các hàm không có công thức cho nguyên hàm

Mỗi hàm liên tục đều có một nguyên hàm, đó là hàm tích phân của nó (@cor:ftc-antiderivative-exists). Nhưng nguyên hàm đó không nhất thiết là một công thức được xây dựng từ các hàm trong bảng. Vào những năm 1830, Joseph Liouville chứng minh rằng $e^{-x^2}$, $\sin x / x$ và $1/\ln x$ không có nguyên hàm nào được xây dựng từ các hàm hữu tỉ, $\exp$, $\ln$, các hàm lượng giác và các hàm ngược của chúng bằng tổng, tích, thương và phép hợp. Ta không chứng minh điều này. Nó có nghĩa là các phương pháp của chương này có giới hạn. Với những hàm như vậy, ta tính các tích phân cụ thể bằng cách khác, như trong @sec:tech-gaussian với $e^{-x^2}$ trên toàn đường thẳng. Chương 13 tính các tích phân còn lại bằng phương pháp số.

::: check chk:tech-table
1. Tính $\int_0^1 \frac{dx}{2x + 1}$ và $\int_0^{\pi/2} \cos(2x) \, dx$.
2. Tìm một nguyên hàm của $\frac{e^x}{1 + e^x}$ trên $\mathbb{R}$.
3. Vì sao $\ln \lvert x \rvert$ không phải là một nguyên hàm của $1/x$ trên $[-1, 1]$?
:::
