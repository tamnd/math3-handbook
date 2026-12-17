---
title: "Hai loại lôgarit trên máy tính bỏ túi"
source: content/S18-exponentials-and-logarithms/07-logarithms/03-logd-common-natural.md
source_hash: "8b94d984"
translator: agent
reviewed_by: ""
---

Mọi cơ số $b > 0$ với $b \ne 1$ đều cho một lôgarit. Có hai cơ số đặc biệt. Cơ số 10 khớp với cách ta viết số, và cơ số $e$ của Chương 6 khớp với giải tích. Mỗi cơ số có một nút riêng trên máy tính bỏ túi.

## Lôgarit thập phân

::: definition def:logd-common (Lôgarit thập phân)
**Lôgarit thập phân** của một số $y > 0$ là lôgarit cơ số 10 của nó. Ta viết nó là $\log y$, không ghi cơ số:
$$\log y = \log_{10} y.$$
:::

Lôgarit thập phân của các lũy thừa của 10 là các số nguyên: $\log 10^k = k$, theo @prop:logd-cancel. Vậy $\log 1000 = 3$, $\log 1 = 0$ và $\log 0.01 = -2$. Giữa hai lũy thừa của 10, lôgarit thập phân nằm giữa hai số nguyên. Chẳng hạn, $10 < 50 < 100$, nên $1 < \log 50 < 2$. Máy tính bỏ túi cho $\log 50 \approx 1.699$.

@fig:logd-common cho thấy lôgarit thập phân dưới dạng một thang số. Các số $1, 10, 100, 1000$ nằm cách đều nhau. Các số ở giữa chúng dồn lại về phía đầu bên phải của mỗi bậc.

::: figure fig:logd-common {fig=s18-logd-common width=1}
Một thang lôgarit thập phân. Mỗi số $y$ nằm ở khoảng cách $\log y$ tính từ đầu bên trái. Các lũy thừa $1, 10, 100, 1000$ nằm ở $0, 1, 2, 3$. Các số $2, 3, \ldots, 9$ nằm ở $\log 2 \approx 0.301$, $\log 3 \approx 0.477$, và cứ thế, ngày càng sát nhau hơn.
:::

Giá trị $\log 2 \approx 0.301$ có thể tìm được mà không cần máy tính. Vì $2^{10} = 1024$ lớn hơn $10^3 = 1000$ một chút, lũy thừa $2^{10}$ gần với $10^3$, và do đó $2$ gần với $10^{0.3}$. Thật ra $10^{0.3} < 2$, vì $10^3 < 2^{10}$ (@prop:logd-compare). Vậy $\log 2$ lớn hơn $0.3$ một chút.

## Số chữ số

Ký hiệu khoa học (S15) viết một số dương dưới dạng $a \cdot 10^k$ với $1 \le a < 10$ và $k$ là một số nguyên. Lôgarit thập phân đọc ra số mũ $k$, và do đó nó đếm số chữ số của một số tự nhiên.

::: proposition prop:logd-digits (Số chữ số)
Cho $n \ge 1$ là một số tự nhiên, và cho $k$ là số tự nhiên với $k \le \log n < k + 1$. Khi đó $n$ có đúng $k + 1$ chữ số.
:::

::: proof
Một số tự nhiên $n$ có đúng $k + 1$ chữ số khi $10^k \le n < 10^{k+1}$. Số nhỏ nhất có $k + 1$ chữ số là $10^k$, chữ số 1 theo sau là $k$ chữ số 0, và số lớn nhất là $10^{k+1} - 1$. Vậy ta chứng minh rằng $k \le \log n < k + 1$ kéo theo $10^k \le n < 10^{k+1}$.

Theo @prop:logd-cancel, $n = 10^{\log n}$. Quy tắc thứ tự với cơ số 10 (@prop:rexp-order-real) biến $k \le \log n$ thành $10^k \le 10^{\log n} = n$, và biến $\log n < k + 1$ thành $n < 10^{k+1}$.
:::

Nói bằng lời: số chữ số của $n$ bằng phần nguyên của $\log n$, cộng 1. Chẳng hạn, $\log 365 \approx 2.56$, và 365 có 3 chữ số. @fig:logd-digits cho thấy quy tắc này dưới dạng một bậc thang.

::: figure fig:logd-digits {fig=s18-logd-digits width=0.85}
Số chữ số của $n$ theo $\log n$. Số đếm nhảy lên 1 mỗi khi $\log n$ vượt qua một số tự nhiên, tại $n = 10$, $100$, $1000$ và $10\,000$. Giữa các bước nhảy, số đếm giữ nguyên.
:::

::: example ex:logd-power-digits
$2^{100}$ có bao nhiêu chữ số? Vì $2 = 10^{\log 2}$, quy tắc lũy thừa của lũy thừa cho $2^{100} = 10^{100 \log 2}$. Vậy $\log 2^{100} = 100 \log 2$, theo @prop:logd-cancel. Với $\log 2 = 0.30103\ldots$ ta được $\log 2^{100} = 30.103\ldots$ Phần nguyên là 30, nên $2^{100}$ có 31 chữ số. Thật vậy, $2^{100} = 1\,267\,650\,600\,228\,229\,401\,496\,703\,205\,376$.
:::

Các bước như trên cũng đếm được số chữ số của những số quá lớn để hiện trên bất kỳ màn hình nào. Năm 2024, số nguyên tố lớn nhất được biết là $2^{136\,279\,841} - 1$. Lôgarit thập phân của nó nhỏ hơn $136\,279\,841 \cdot \log 2 \approx 41\,024\,319.95$ một chút, và phần nguyên của nó là $41\,024\,319$. Vậy số nguyên tố này có $41\,024\,320$ chữ số.

::: pitfall pit:logd-digits-round
Một học sinh nói: “$\log 2^{100} \approx 30.1$, nên $2^{100}$ có 30 chữ số.” Số chữ số bằng phần nguyên của lôgarit cộng 1, không phải lôgarit được làm tròn. Chính số 10 có $\log 10 = 1$ và có 2 chữ số. Hãy đếm các trường hợp nhỏ để kiểm tra quy tắc.
:::

## Lôgarit tự nhiên

::: definition def:logd-natural (Lôgarit tự nhiên)
**Lôgarit tự nhiên** của một số $y > 0$ là lôgarit cơ số $e$ của nó. Ta viết nó là $\ln y$:
$$\ln y = \log_e y.$$
:::

Vậy $\ln y = x$ nghĩa là $e^x = y$. Đặc biệt, $\ln 1 = 0$, $\ln e = 1$ và $\ln e^x = x$ với mọi số thực $x$, theo @prop:logd-cancel. Hàm mũ tự nhiên của Chương 6, cũng được viết là $\exp x$, và lôgarit tự nhiên triệt tiêu nhau. Máy tính bỏ túi cho $\ln 2 \approx 0.693$, $\ln 3 \approx 1.099$ và $\ln 10 \approx 2.303$. Các chữ “ln” là viết tắt của các từ Latinh *logarithmus naturalis*, lôgarit tự nhiên.

## Hệ số góc của 2 mũ x

Chương 6 đã tìm hệ số góc của $y = e^x$ tại điểm $(0, 1)$: nó bằng 1. Với cơ số 2, các dây cung từ $(0, 1)$ đến $(h, 2^h)$ có hệ số góc tiến gần đến $0.693$.

| $h$ | 1 | 0,5 | 0,1 | 0,01 | 0,001 |
|---|---|---|---|---|---|
| $\frac{2^h - 1}{h}$ | 1 | 0,828 | 0,718 | 0,696 | 0,6934 |

Lôgarit tự nhiên giải thích con số này. Vì $2 = e^{\ln 2}$, mọi lũy thừa của 2 là một lũy thừa của $e$: $2^h = \left(e^{\ln 2}\right)^h = e^{h \ln 2}$. Vậy đồ thị của $2^x$ là đồ thị của $e^x$ với trục $x$ được giãn ra, và hệ số góc của nó tại $(0, 1)$ bằng $\ln 2$ lần hệ số góc của $e^x$. Mệnh đề sau làm điều này trở nên chính xác cho một dãy dây cung.

::: proposition prop:logd-slope (Các dây cung của b mũ x tại (0, 1))
Cho $b > 1$ và $c = \ln b$. Với mọi số tự nhiên $k \ge 2$, đặt $h = \frac{1}{kc}$. Khi đó
$$c < \frac{b^h - 1}{h} < c \cdot \frac{k}{k - 1}.$$
:::

::: proof
Theo @prop:logd-cancel, $b = e^c$. Nếu $c \le 0$, quy tắc thứ tự sẽ cho $b = e^c \le e^0 = 1$. Vậy $c > 0$ và $h > 0$. Quy tắc lũy thừa của lũy thừa cho $b^h = e^{ch} = e^{1/k}$. Theo @prop:enum-chord với bước $\frac{1}{k}$,
$$1 + \frac{1}{k} < e^{1/k} < \frac{k}{k - 1}.$$
Trừ đi 1: $\frac{1}{k} < b^h - 1 < \frac{1}{k - 1}$. Chia cho $h = \frac{1}{kc}$, tức là nhân với $kc$: $c < \frac{b^h - 1}{h} < \frac{kc}{k - 1}$.
:::

Khi $k$ tăng, thừa số $\frac{k}{k-1}$ tiến gần đến 1, và cả hai cận tiến gần đến $\ln b$. Vậy hệ số góc của $y = b^x$ tại $(0, 1)$ là $\ln b$: khoảng $0.693$ với cơ số 2 và khoảng $1.099$ với cơ số 3, như Chương 6 đã hứa. @fig:logd-slope cho thấy các dây cung. N1 Giải tích chứng minh rằng mọi dây cung, không chỉ dãy này, đều cho cùng một giới hạn.

::: figure fig:logd-slope {fig=s18-logd-slope width=0.85}
Các dây cung của $y = 2^x$ từ $(0, 1)$ đến các điểm ứng với $h = 1$, $\frac{1}{2}$ và $\frac{1}{4}$, với hệ số góc $1$, $0.83$ và $0.76$. Đường nét đứt qua $(0, 1)$ có hệ số góc $\ln 2 \approx 0.693$. Nó tiếp xúc với đường cong tại $(0, 1)$.
:::

::: check chk:logd-common-natural
1. Tính $\log 100\,000$, $\log 0.001$, $\ln e^5$ và $\ln 1$.
2. $\log 4321$ nằm giữa hai số tự nhiên nào? 4321 có bao nhiêu chữ số?
3. Cho $\log 3 \approx 0.4771$, $3^{50}$ có bao nhiêu chữ số?
4. $\ln 10$ lớn hơn hay nhỏ hơn $\log 10$? Hãy giải thích.
:::
