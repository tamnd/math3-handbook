---
title: "Tích phân tập trung ở đâu?"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/01-sdpt-opening.md
source_hash: "c680b12c"
translator: agent
reviewed_by: ""
---

## Một đỉnh

Đặt
$$ I_n = \int_{-1}^{1} (1 - t^2)^n \, dt , \qquad n = 1, 2, 3, \dots $$ {#eq:sdpt-peak}
Hàm dưới dấu tích phân bằng 1 tại $t = 0$, và nhỏ hơn 1 ở mọi chỗ khác. Khi $n$ lớn, hàm này gần như bằng 0 trừ ở gần $t = 0$, như @fig:sdpt-peak cho thấy. Đỉnh rộng bao nhiêu? Với $t$ nhỏ, ta có $(1 - t^2)^n \approx e^{-nt^2}$, nên thang độ dài của $t$ là $\frac{1}{\sqrt n}$. Ta đặt $t = \frac{s}{\sqrt n}$:
$$ \sqrt n \, I_n = \int_{-\sqrt n}^{\sqrt n} \Big( 1 - \frac{s^2}{n} \Big)^n \, ds . $$
Với $s$ cố định, hàm dưới dấu tích phân tiến tới $e^{-s^2}$. Vì $1 - u \le e^{-u}$, hàm này không vượt quá $e^{-s^2}$. Theo định lý hội tụ bị trội (@thm:mct-dominated) và @thm:gaussian-integral, ta được
$$ \sqrt n \, I_n \to \int_{-\infty}^{\infty} e^{-s^2} \, ds = \sqrt \pi , \qquad I_n \sim \sqrt{\frac{\pi}{n}} . $$ {#eq:sdpt-peak-limit}

| $n$ | $I_n$ | $\sqrt{\pi/n}$ | Phần của $I_n$ từ $\lvert t \rvert \le 2/\sqrt n$ |
| --- | --- | --- | --- |
| $10$ | $0.540520$ | $0.560499$ | $99.91\%$ |
| $100$ | $0.176584$ | $0.177245$ | $99.59\%$ |
| $1000$ | $0.0560289$ | $0.0560499$ | $99.54\%$ |

Cột cuối cùng tiến tới $\operatorname{erf}(2) = 0.99532$ (@def:gmfn-erf). Vậy tích phân tập trung trong một vùng có bề rộng cỡ $\frac{1}{\sqrt n}$ quanh điểm cực đại. Trong vùng này, ta thay số mũ bằng các số hạng đầu tiên của nó. Ở ngoài vùng này, ta chỉ cần một cận. Đây là ý tưởng của cả chương.

## Ba loại số mũ

Ta viết $(1 - t^2)^n = e^{-n \varphi(t)}$ với $\varphi(t) = -\ln(1 - t^2)$. Các tích phân của chương này có dạng $\int g \, e^{xf}$ với một số thực $x$ lớn. Có ba trường hợp.

1. *Số mũ là thực:* $f = -\varphi$ với một hàm thực $\varphi$. Tích phân tập trung ở gần điểm cực tiểu của $\varphi$. Đây là phương pháp Laplace (@sec:sdpt-laplace).
2. *Số mũ là thuần ảo:* $f = i\varphi$. Khi đó $|e^{ix\varphi}| = 1$ ở mọi nơi, và không điểm nào cho giá trị lớn hơn điểm khác. Nhưng ở những chỗ $\varphi$ thay đổi nhanh, các phần dương và các phần âm của sóng triệt tiêu nhau. Phần còn lại đến từ các điểm có $\varphi' = 0$ và từ các đầu mút (@sec:sdpt-stationary).
3. *Số mũ là phức và chỉnh hình.* Khi đó định lý Cauchy cho phép ta dời đường lấy tích phân. Một đường tốt đưa bài toán về dạng giống trường hợp thứ nhất (@sec:sdpt-paths).

::: example ex:sdpt-shift (Một đường tốt và một đường xấu)
Cho $x > 0$ và $K(x) = \int_{-\infty}^{\infty} e^{x(-t^2/2 + it)} \, dt$. Trên đường thẳng thực, môđun của hàm dưới dấu tích phân là $e^{-xt^2/2}$, nên môđun này bằng 1 tại $t = 0$. Nhưng ta có $-\frac{t^2}2 + it = -\frac12 (t - i)^2 - \frac12$. Ta dời đường lấy tích phân đến đường thẳng $t = s + i$ với $s$ thực. Mỗi cạnh đứng của hình chữ nhật, với phần thực $\pm R$, đóng góp không quá $e^{-xR^2/2 + x/2} \to 0$, vì ở đó $-\operatorname{Re} \frac{t^2}{2} - \operatorname{Im} t \le \frac{1 - R^2}{2}$. Vậy
$$ K(x) = e^{-x/2} \int_{-\infty}^{\infty} e^{-xs^2/2} \, ds = \sqrt{\frac{2\pi}{x}} \; e^{-x/2} . $$
Với $x = 20$, giá trị này là $2.54 \cdot 10^{-5}$. Trên đường thẳng thực, những số cỡ 1 triệt tiêu nhau và chỉ để lại phần nhỏ này, nên một tổng các giá trị với 5 chữ số không cho kết quả nào dùng được. Trên đường thẳng đi qua $i$, hàm dưới dấu tích phân dương, sai khác một hằng số nhân, và không có gì triệt tiêu. Điểm $t = i$ là không điểm của đạo hàm của $-\frac{t^2}2 + it$.
:::

::: check chk:sdpt-opening
1. Bạn cần phần nào của $(1 - t^2)^{10000}$ để tính tích phân trên $[-1, 1]$ với sai số tương đối dưới $1\%$?
2. Hàm $(1 - t^4)^n$ cũng có điểm cực đại tại $t = 0$. Đỉnh của hàm này rộng bao nhiêu?
3. Tích phân $\int_0^1 \cos(xt^2) \, dt$ thuộc trường hợp nào trong ba trường hợp trên?
:::
