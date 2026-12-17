---
title: "Ước lượng lôgarit bằng tay"
source: content/S18-exponentials-and-logarithms/07-logarithms/05-logd-estimate.md
source_hash: "3d2063ed"
translator: agent
reviewed_by: ""
---

Trước khi có máy tính bỏ túi, người ta tìm lôgarit bằng cách so sánh các lũy thừa. Cách làm này vẫn là cách nhanh nhất để kiểm tra một chiếc máy tính, và nó dẫn tới một chứng minh rằng một số lôgarit không phải là phân số.

## Kẹp một lôgarit giữa hai phân số

::: proposition prop:logd-estimate (Một lôgarit và một phân số)
Cho $b > 1$ và $y > 0$, và cho $p$ và $q$ là các số nguyên với $q \ge 1$. Khi đó $\frac{p}{q} < \log_b y$ khi và chỉ khi $b^p < y^q$. Điều tương tự đúng khi thay $<$ bằng $>$ hoặc $=$.
:::

::: proof
Hàm số lôgarit với cơ số $b > 1$ đồng biến (@thm:logd-inverse), và hàm số $x \mapsto b^x$ cũng vậy. Vậy $\frac{p}{q} < \log_b y$ khi và chỉ khi $b^{p/q} < b^{\log_b y} = y$. Theo @prop:logd-compare, điều này đúng khi và chỉ khi $b^p < y^q$. Các bước tương tự dùng được cho $>$ và $=$.
:::

Vậy mỗi phép so sánh hai lũy thừa nguyên cho một cận của một lôgarit. Ta chỉ cần phép nhân.

::: example ex:logd-log2-3
Kẹp $\log_2 3$ giữa hai phân số.

(a) $3^2 = 9 > 8 = 2^3$. Với $p = 3$ và $q = 2$, @prop:logd-estimate cho $\log_2 3 > \frac{3}{2}$.

(b) $3^5 = 243 < 256 = 2^8$. Với $p = 8$ và $q = 5$, mệnh đề cho $\log_2 3 < \frac{8}{5}$.

Vậy $1.5 < \log_2 3 < 1.6$. Các cận tốt hơn cần những lũy thừa lớn hơn: $3^{12} = 531\,441 > 524\,288 = 2^{19}$ cho $\log_2 3 > \frac{19}{12} \approx 1.5833$. Máy tính bỏ túi cho $\log_2 3 = 1.58496\ldots$
:::

::: example ex:logd-log2
Kẹp $\log 2$ giữa hai phân số. Ở đây $b = 10$ và $y = 2$, nên ta so sánh các lũy thừa của 10 với các lũy thừa của 2. Vì $10^3 = 1000 < 1024 = 2^{10}$, ta được $\log 2 > \frac{3}{10}$. Vì $10^4 = 10\,000 > 8192 = 2^{13}$, ta được $\log 2 < \frac{4}{13} \approx 0.3077$. Vậy $0.3 < \log 2 < 0.308$.
:::

@fig:logd-squeeze cho thấy các cận của $\log_2 3$ trên một trục số. Mỗi cặp lũy thừa gần nhau cho một phân số gần với lôgarit.

::: figure fig:logd-squeeze {fig=s18-logd-squeeze width=1}
Các phân số quanh $\log_2 3 = 1.58496\ldots$ (a) Các cận đầu tiên: $\frac{3}{2}$ từ $3^2 > 2^3$ và $\frac{8}{5}$ từ $3^5 < 2^8$. (b) Phóng to một đoạn dài $0.005$: $\frac{19}{12}$ từ $3^{12} > 2^{19}$ và $\frac{65}{41}$ từ $3^{41} < 2^{65}$.
:::

## Một lôgarit không phải là phân số

Các cận của $\log_2 3$ ngày càng gần nhau, nhưng không phân số nào bằng nó.

::: proposition prop:logd-irrational (log cơ số 2 của 3 là số vô tỉ)
Số $\log_2 3$ không phải là một phân số.
:::

::: proof
Giả sử $\log_2 3 = \frac{p}{q}$ với $p$ và $q \ge 1$ là các số tự nhiên. Vì $2 < 3$, @prop:logd-estimate cho $\log_2 3 > 1$, nên $p > q \ge 1$. Theo @prop:logd-estimate với dấu $=$, ta được $2^p = 3^q$. Vế trái là số chẵn, vì $p \ge 1$. Vế phải là số lẻ, vì nó là tích của các số lẻ. Một số chẵn không bao giờ bằng một số lẻ. Vậy giả sử là sai, và $\log_2 3$ không phải là một phân số.
:::

Cùng chứng minh đó dùng được cho nhiều lôgarit. Chẳng hạn, $\log 2$ không phải là một phân số: $\log 2 = \frac{p}{q}$ sẽ cho $10^p = 2^q$ với $p \ge 1$, và 5 chia hết vế trái nhưng không chia hết vế phải (@exr:logd-irrational-log2).

::: pitfall pit:logd-calculator-fraction
Một học sinh nói: “Máy tính của em hiện $\log_2 3 = 1.584962501$. Đó là phân số $\frac{1\,584\,962\,501}{1\,000\,000\,000}$, nên $\log_2 3$ là một phân số.” Màn hình cho một giá trị đã được làm tròn. Số thật sự có vô hạn chữ số thập phân không bao giờ lặp lại, theo @prop:logd-irrational. Phân số trên màn hình gần với $\log_2 3$, nhưng không bằng nó.
:::

## Quãng năm và quãng tám

Trong âm nhạc, hai nốt cách nhau một quãng tám có tần số theo tỉ số $2 : 1$. Hai nốt cách nhau một quãng năm có tần số theo tỉ số $3 : 2$. Bắt đầu từ một nốt và đi lên theo các quãng năm. Sau 12 quãng năm, tần số đã được nhân với $\left(\frac{3}{2}\right)^{12} \approx 129.7$. Số này gần với $2^7 = 128$, tức bảy quãng tám, nhưng không bằng nó.

Với quãng năm thứ $m$, gọi $t_m$ là số mũ với $2^{t_m} = \left(\frac{3}{2}\right)^m$. Khi đó $t_m$ đếm số quãng tám mà $m$ quãng năm trải qua. @fig:logd-fifths cho thấy $t_0, t_1, \ldots, t_{12}$ trên một trục số. Điểm $t_{12} \approx 7.02$ nằm hơi quá 7 một chút.

::: figure fig:logd-fifths {fig=s18-logd-fifths width=1}
Mười hai quãng năm và bảy quãng tám. Các vạch phía trên đường thẳng cho các số mũ $t_m$ với $2^{t_m} = \left(\frac{3}{2}\right)^m$, với $m = 0, 1, \ldots, 12$, cách nhau khoảng $0.585$. Các vạch phía dưới đường thẳng cho các quãng tám $0, 1, \ldots, 7$. Quãng năm thứ mười hai rơi vào khoảng $7.02$, hơi quá quãng tám thứ bảy một chút.
:::

Liệu một số $m \ge 1$ quãng năm có thể trải qua đúng một số tự nhiên $n$ quãng tám không? Khi đó $\left(\frac{3}{2}\right)^m = 2^n$, nên $3^m = 2^{m + n}$. Một lần nữa vế trái là số lẻ và vế phải là số chẵn. Vậy không chuỗi quãng năm nào khép lại một cách chính xác. Đàn piano chia quãng tám thành 12 bước bằng nhau với tỉ số $2^{1/12}$, và dùng 7 bước, $2^{7/12} \approx 1.4983$, thay cho quãng năm $1.5$. Sai số nhỏ đó là cái giá của một vòng khép kín gồm 12 nốt.

::: check chk:logd-estimate
1. Dùng $5^2 = 25 < 32 = 2^5$ để cho một cận của $\log_2 5$. Đó là cận dưới hay cận trên?
2. Dùng $3^4 = 81 < 100 = 10^2$ để cho một cận của $\log 3$.
3. Vì sao $\log_2 8$ là một phân số, còn $\log_2 3$ thì không?
4. $\left(\frac{3}{2}\right)^{12}$ lớn hơn hay nhỏ hơn $2^7$? Hãy so sánh $3^{12}$ với $2^{19}$.
:::
