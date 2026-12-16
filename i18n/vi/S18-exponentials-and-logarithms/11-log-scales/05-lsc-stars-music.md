---
title: Các ngôi sao và âm nhạc
source: content/S18-exponentials-and-logarithms/11-log-scales/05-lsc-stars-music.md
source_hash: "9689d913"
translator: agent
reviewed_by: ""
---

Có hai thang đo theo phép nhân khác ra đời sớm hơn đêxiben rất nhiều. Các nhà thiên văn đã xếp các ngôi sao theo độ sáng trong khoảng hai nghìn năm, và các nhạc sĩ đã xây dựng các thang âm của họ từ tỉ số của các tần số. Cả hai đều dùng lôgarit, và cả hai cho thấy rằng cơ số của lôgarit và chiều của thang đo là những lựa chọn.

## Cấp sao của các ngôi sao

Các nhà thiên văn thời cổ xếp các ngôi sao mà mắt thường thấy được thành sáu hạng. Những ngôi sao sáng nhất thuộc cấp sao thứ nhất, và những ngôi sao mờ nhất thuộc cấp sao thứ sáu. Mắt đánh giá độ sáng theo tỉ số, như tai đánh giá âm thanh, nên các bước cấp sao bằng nhau xấp xỉ là các thừa số độ sáng bằng nhau. Năm 1856 Norman Pogson đo các ngôi sao bằng dụng cụ và đề xuất một quy tắc chính xác: năm bước cấp sao là một thừa số 100 về độ sáng [@pogson1856].

Cho $F_1$ và $F_2$ là độ sáng của hai ngôi sao, đo bằng công suất ánh sáng của chúng tới được một mét vuông trên Trái Đất, và cho $m_1$ và $m_2$ là cấp sao của chúng. Quy tắc của Pogson là
$$ m_1 - m_2 = -2.5 \log \frac{F_1}{F_2}, \qquad \frac{F_1}{F_2} = 10^{-0.4 (m_1 - m_2)}. $$
Dấu trừ làm thang đo chạy ngược: một ngôi sao sáng hơn có cấp sao nhỏ hơn. Với $m_1 - m_2 = -5$ tỉ số là $10^{2} = 100$, đúng như Pogson muốn.

::: proposition prop:lsc-pogson (Tỉ số Pogson)
Một ngôi sao sáng hơn một ngôi sao khác một cấp sao thì gửi tới lượng ánh sáng gấp $100^{1/5} = 10^{0.4} \approx 2.512$ lần.
:::

::: proof
Thay $m_1 - m_2 = -1$ vào quy tắc: $\frac{F_1}{F_2} = 10^{0.4} = (10^2)^{1/5} = 100^{1/5}$, theo các quy tắc lũy thừa. Máy tính cho $10^{0.4} \approx 2.512$.
:::

Vậy dãy từ cấp sao thứ sáu đến cấp sao thứ nhất là $1, 2.51, 6.31, 15.8, 39.8, 100$. Thang đo cũng vượt ra ngoài hai đầu cổ xưa của nó. Những vật sáng nhất trên bầu trời có cấp sao âm, như @fig:lsc-stars cho thấy.

::: figure fig:lsc-stars {fig=s18-lsc-stars width=1}
Cấp sao đã làm tròn của một số vật trên bầu trời, nhìn từ Trái Đất. Các vật sáng hơn nằm bên trái. Những ngôi sao mờ nhất thấy được bằng mắt thường trong một đêm tối có cấp sao khoảng 6.
:::

::: example ex:lsc-sun-moon (Mặt Trời và Mặt Trăng tròn)
Mặt Trời có cấp sao $-26.7$ và Mặt Trăng tròn có $-12.7$. Mặt Trời sáng gấp bao nhiêu lần Mặt Trăng tròn?

Hiệu là $m_1 - m_2 = -26.7 - (-12.7) = -14$. Tỉ số là $10^{0.4 \cdot 14} = 10^{5.6} \approx 400\,000$.
:::

::: pitfall pit:lsc-backwards
Trên thang cấp sao, một số lớn hơn có nghĩa là một ngôi sao mờ hơn. Sirius, với $-1.5$, sáng hơn Polaris, với $2.0$, gấp $10^{0.4 \cdot 3.5} \approx 25$ lần. Nếu bạn quên dấu trừ, bạn được thừa số $\frac{1}{25}$, và Polaris có vẻ là ngôi sao sáng hơn.
:::

## Nửa cung và xen

Một nốt nhạc là một dao động có tần số $f$, tính bằng héc (số dao động mỗi giây). Dàn nhạc lên dây theo nốt A4 có tần số 440 Hz. Nốt cao hơn một quãng tám, A5, có tần số gấp đôi, 880 Hz. Những cây đàn piano ngày nay chia quãng tám thành 12 nửa cung bằng nhau. Bằng nhau có nghĩa là tỉ số bằng nhau, vì tai đánh giá tỉ số của các tần số: mỗi nửa cung nhân tần số với $2^{1/12} \approx 1.0595$. @fig:lsc-semitones cho thấy 13 nốt từ A4 đến A5. Các bước của chúng tính bằng héc tăng từ khoảng 26 đến khoảng 49, nhưng chúng nghe như bằng nhau.

::: figure fig:lsc-semitones {fig=s18-lsc-semitones width=0.85}
Tần số $f = 440 \cdot 2^{n/12}$ Hz của nốt cao hơn A4 $n$ nửa cung. Các bước bằng nhau của $n$ nhân $f$ với $2^{1/12}$.
:::

Vậy số nửa cung từ một tần số $f_1$ lên một tần số $f_2$ là
$$ n = 12 \log_2 \frac{f_2}{f_1} = 12 \, \frac{\log(f_2/f_1)}{\log 2}, $$
theo [[change-of-base|công thức đổi cơ số]]. Các nhạc sĩ chia mỗi nửa cung thành 100 xen, nên quãng tám có 1200 xen và quãng từ $f_1$ đến $f_2$ có $1200 \log_2 \frac{f_2}{f_1}$ xen. Đây là một thang đo giống như đêxiben với cơ số 2: một thừa số 2 là 12 nửa cung, như một thừa số 10 là 10 dB.

::: example ex:lsc-piano (Âm vực của đàn piano)
Nốt thấp nhất của đàn piano có 27,5 Hz và nốt cao nhất có khoảng 4186 Hz. Giữa chúng có bao nhiêu nửa cung và bao nhiêu quãng tám?

Ta tính $12 \log_2 \frac{4186}{27.5} = 12 \cdot \frac{\log 152.2}{\log 2} \approx 12 \cdot 7.25 = 87$. Vậy âm vực là 87 nửa cung, hay khoảng 7,25 quãng tám. Đàn piano có $87 + 1 = 88$ nốt.
:::

Trong Chương 7 ta đã chứng minh rằng $\log_2 3$ là số vô tỉ (@prop:logd-irrational), nên không có số nửa cung bằng nhau nào cho đúng quãng năm thuần $\frac32$. Tính bằng xen, quãng năm thuần là $1200 \log_2 1.5 \approx 701.96$, còn quãng năm của đàn piano là 700. Khoảng chênh khoảng 2 xen là quá nhỏ để phần lớn người nghe nhận ra.

## Một khuôn mẫu chung

Mọi thang đo của chương này đo một tỉ số bằng lôgarit của nó. Trong mỗi thang, cộng thêm một số cố định là nhân đại lượng với một thừa số cố định. Một bước 10 dB là một thừa số 10 về công suất, và một bước pH là một thừa số $\frac{1}{10}$ về nồng độ. Một bước độ lớn động đất là một thừa số 10 về biên độ. Một cấp sao là một thừa số $\frac{1}{2.512}$ về độ sáng, và một nửa cung là một thừa số $2^{1/12}$ về tần số. Số 0 của mỗi thang là một mức chuẩn được chọn.

::: check chk:lsc-stars-music
1. Vega có cấp sao 0 và một ngôi sao có cấp sao 5. Ngôi sao nào sáng hơn, và sáng hơn bao nhiêu lần?
2. Sao Kim có thể đạt tới $-4.6$. So sánh nó với Sirius ở $-1.5$.
3. Từ 440 Hz đến 660 Hz có bao nhiêu nửa cung?
4. Tần số nào cao hơn 440 Hz 3 nửa cung?
:::
