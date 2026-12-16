---
title: Đêxiben
source: content/S18-exponentials-and-logarithms/11-log-scales/02-lsc-decibels.md
source_hash: "3b8a471b"
translator: agent
reviewed_by: ""
---

Cường độ của một âm thanh là công suất mà nó mang qua một mét vuông, tính bằng oát trên mét vuông ($\mathrm{W/m^2}$). Tai nghe được các cường độ từ khoảng $10^{-12}$ đến khoảng $10\ \mathrm{W/m^2}$, mức mà âm thanh bắt đầu gây đau. Đó là một khoảng trải dài 13 bậc độ lớn. Tai không đánh giá hiệu của hai cường độ. Nó đánh giá tỉ số của chúng: một bước từ $10^{-6}$ đến $10^{-5}$ nghe lớn gần bằng một bước từ $10^{-5}$ đến $10^{-4}$. Vì vậy các kỹ sư đo âm thanh trên một thang lôgarit.

## Đêxiben

::: definition def:lsc-decibel (Đêxiben)
Cho $P_1 > 0$ và $P_2 > 0$ là hai công suất, hoặc hai cường độ. Công suất $P_1$ cao hơn $P_2$
$$ L = 10 \log \frac{P_1}{P_2} $$
**đêxiben**. Ta viết $L\ \mathrm{dB}$. Mức âm của một âm thanh có cường độ $I$ là mức của nó so với mức chuẩn $I_0 = 10^{-12}\ \mathrm{W/m^2}$:
$$ L = 10 \log \frac{I}{I_0}\ \mathrm{dB}. $$
:::

Mức chuẩn $I_0$ gần với âm thanh 1000 héc nhỏ nhất mà tai của một người trẻ nghe được, nên âm thanh này có mức $10 \log 1 = 0$ dB. Tiếng nói chuyện ở khoảng cách một mét có khoảng $10^{-6}\ \mathrm{W/m^2}$, nên mức âm của nó là $10 \log \frac{10^{-6}}{10^{-12}} = 10 \log 10^6 = 60$ dB. Một mức dưới 0 dB là có thể: nó có nghĩa là một cường độ nhỏ hơn $I_0$.

Đơn vị đầu tiên là ben, $\log \frac{P_1}{P_2}$, đặt theo tên Alexander Graham Bell. Đơn vị này quá lớn để dùng hằng ngày, nên các kỹ sư lấy một phần mười của nó, tức là đêxiben. Mười lần lôgarit cũng là mười đêxiben cho mỗi thừa số 10. Để đi ngược từ đêxiben về tỉ số, ta khử lôgarit (@prop:logd-cancel):
$$ \frac{P_1}{P_2} = 10^{L/10}. $$

## Các quy tắc cho đêxiben

@fig:lsc-db-ruler cho thấy các tỉ số và giá trị đêxiben của chúng trên cùng một thang. Một thừa số 10 là 10 dB, một thừa số 100 là 20 dB, và một thừa số 2 là khoảng 3 dB.

::: figure fig:lsc-db-ruler {fig=s18-lsc-db-ruler width=1}
Các tỉ số công suất (phía trên) và giá trị của chúng tính bằng đêxiben (phía dưới). Mỗi thừa số 10 cộng thêm 10 dB, và mỗi thừa số 2 cộng thêm khoảng 3 dB. Một tỉ số nhỏ hơn 1 có giá trị âm tính bằng đêxiben.
:::

::: proposition prop:lsc-db-rules (Các quy tắc cho đêxiben)
1. Một tỉ số $10^m$ là $10m$ dB, với mọi số thực $m$.
2. Nếu tỉ số $r$ là tích $r_1 r_2$ của hai tỉ số, thì số đêxiben của $r$ là tổng số đêxiben của $r_1$ và $r_2$.
3. Một thừa số 2 là $10 \log 2 \approx 3.01$ dB, và một thừa số $\frac12$ là khoảng $-3.01$ dB.
:::

::: proof
1. $10 \log 10^m = 10m$, theo @prop:logd-cancel.
2. $10 \log(r_1 r_2) = 10 \log r_1 + 10 \log r_2$, theo quy tắc tích (@thm:logl-product).
3. $\log 2 \approx 0.30103$, và $10 \log \frac12 = -10 \log 2$ theo @prop:logl-reciprocal.
:::

Vậy $20 = 2 \cdot 10$ là $3 + 10 = 13$ dB, và $4 = 2 \cdot 2$ là khoảng $3 + 3 = 6$ dB. Với các quy tắc này, nhiều tỉ số không cần đến máy tính.

::: example ex:lsc-street (Từ tiếng nói chuyện đến một con phố đông xe)
Tiếng nói chuyện có 60 dB và một con phố đông xe có 80 dB. Cường độ của con phố gấp bao nhiêu lần cường độ của tiếng nói chuyện?

Hiệu là 20 dB, nên tỉ số là $10^{20/10} = 100$. Con phố mang tới mỗi mét vuông của tai công suất gấp 100 lần tiếng nói chuyện.
:::

## Hai nguồn cùng phát

Hai nguồn âm gửi công suất của chúng tới tai, và các công suất cộng lại. Các mức tính bằng đêxiben thì không cộng lại.

::: example ex:lsc-two-equal (Hai nguồn bằng nhau)
Một cái máy cho 60 dB tại chỗ của một người công nhân. Một cái máy thứ hai cùng loại được bật lên. Mức âm bây giờ là bao nhiêu?

Một cái máy cho $I = 10^{-12} \cdot 10^{6} = 10^{-6}\ \mathrm{W/m^2}$. Hai cái máy cho $2 \cdot 10^{-6}\ \mathrm{W/m^2}$. Mức âm là
$$ 10 \log \frac{2 \cdot 10^{-6}}{10^{-12}} = 10 \log 2 + 10 \log 10^6 \approx 3 + 60 = 63\ \mathrm{dB}. $$
:::

Tương tự, $n$ nguồn bằng nhau cho nhiều hơn một nguồn $10 \log n$ dB. Mười cái máy bằng nhau cho $60 + 10 = 70$ dB.

::: pitfall pit:lsc-db-sum
Một học sinh nói: “Hai cái máy 60 dB cho 120 dB.” Nhưng 120 dB là một thừa số $10^{6}$ trên 60 dB, tức là một triệu cái máy, không phải hai. Đêxiben cộng lại khi các tỉ số nhân với nhau. Khi hai công suất cộng lại, hãy đổi các mức sang cường độ, cộng các cường độ, rồi đổi ngược lại.
:::

::: example ex:lsc-unequal (Một nguồn to và một nguồn nhỏ)
Một nguồn 70 dB và một nguồn 60 dB cùng phát. Tìm mức âm.

Các cường độ là $10^{-5}$ và $10^{-6}\ \mathrm{W/m^2}$. Tổng là $1.1 \cdot 10^{-5}$, và mức âm của nó là $10 \log(1.1 \cdot 10^{7}) = 70 + 10 \log 1.1 \approx 70.4$ dB.
:::

Nguồn to hơn quyết định gần như tất cả. @fig:lsc-two-sources cho thấy mức âm tổng của một nguồn 60 dB và một nguồn thứ hai có mức $L$. Tổng không bao giờ cao hơn nguồn to hơn quá 3 dB, và nó gần với nguồn to hơn khi hai mức chênh nhau từ 10 dB trở lên.

::: figure fig:lsc-two-sources {fig=s18-lsc-two-sources width=0.85}
Mức âm tổng $T = 10 \log(10^6 + 10^{L/10})$ của một nguồn 60 dB và một nguồn $L$ dB. Đường nét đứt là nguồn to hơn trong hai nguồn. Khoảng chênh lớn nhất, khoảng 3 dB, khi hai mức bằng nhau.
:::

## Khoảng cách và an toàn

Ở xa một nguồn nhỏ, công suất của nó trải ra trên một mặt cầu. Diện tích của một mặt cầu tăng theo bình phương bán kính $r$ của nó, nên cường độ tỉ lệ với $\frac{1}{r^2}$. Nếu ta tăng khoảng cách lên gấp đôi, cường độ giảm đi 4 lần, và mức âm giảm $10 \log 4 \approx 6$ dB. Nếu ta đi xa gấp 10 lần, mức âm giảm $10 \log 100 = 20$ dB.

Một âm thanh 85 dB nghe 8 giờ một ngày trong nhiều năm có thể làm hại tai. Viện Quốc gia về An toàn và Sức khỏe Nghề nghiệp của Hoa Kỳ khuyến nghị giới hạn này cho người lao động [@niosh1998]. Mỗi 3 dB thêm vào làm cường độ tăng gấp đôi, nên thời gian an toàn giảm một nửa. @fig:lsc-safe-time cho thấy các thời gian đó. Ở 100 dB, mức của tai nghe mở to hoặc một câu lạc bộ, thời gian an toàn là khoảng 15 phút một ngày.

::: figure fig:lsc-safe-time {fig=s18-lsc-safe-time width=0.75}
Thời gian nghe an toàn mỗi ngày: 8 giờ ở 85 dB, và một nửa thời gian cho mỗi 3 dB thêm vào. Các bước bằng nhau tính bằng đêxiben cho các thừa số bằng nhau về thời gian.
:::

::: check chk:lsc-decibels
1. Đổi các tỉ số 1000; 50 và 0,001 sang đêxiben.
2. Một âm thanh có 45 dB. Cường độ của nó là bao nhiêu?
3. Ba cái quạt bằng nhau cùng cho 55 dB. Một cái quạt cho bao nhiêu?
4. Một cái loa cho 90 dB ở 1 m. Mức âm ở 4 m là bao nhiêu?
:::
