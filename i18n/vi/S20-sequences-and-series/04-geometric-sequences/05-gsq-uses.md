---
title: "Giấy, âm nhạc và tiền"
source: content/S20-sequences-and-series/04-geometric-sequences/05-gsq-uses.md
source_hash: "119863bc"
translator: agent
reviewed_by: ""
---

Cấp số nhân xuất hiện mỗi khi mỗi bước nhân với cùng một số. Sau đây là ba ví dụ.

## Khổ giấy

Gấp đôi một tờ giấy A4 theo chiều ngang cạnh dài của nó, và bạn được khổ A5. Gấp đôi tờ đó, và bạn được khổ A6. Mọi tờ giấy của dãy khổ A đều có cùng hình dạng, và chỉ có một hình dạng hình chữ nhật cho phép điều này.

::: proposition prop:gsq-paper (Nửa tờ giấy có cùng hình dạng)
Cho một hình chữ nhật có cạnh ngắn $w$ và cạnh dài $l$. Cắt đôi nó theo chiều ngang cạnh dài. Hai nửa có cùng hình dạng với cả hình chữ nhật khi và chỉ khi $\frac{l}{w} = \sqrt2$.
:::

::: proof
Mỗi nửa có các cạnh $w$ và $\frac{l}{2}$. Nếu $\frac{l}{2} > w$ thì cạnh dài của nửa là $\frac{l}{2}$, và tỉ số $\frac{l/2}{w} = \frac{l}{2w}$ của nó nhỏ hơn $\frac{l}{w}$. Vậy các hình dạng khác nhau. Trong trường hợp còn lại, cạnh dài của nửa là $w$, và các hình dạng trùng nhau khi và chỉ khi $\frac{w}{l/2} = \frac{l}{w}$, tức là khi $l^2 = 2w^2$. Điều này nghĩa là $\frac{l}{w} = \sqrt2$. Trong trường hợp này $\frac{l}{2} = \frac{w}{\sqrt2} < w$, đúng như ta đã giả sử.
:::

Trong dãy khổ A, tờ A0 có diện tích $1 \text{ m}^2$ và các cạnh có tỉ số $\sqrt2$ [@kuhn2025]. Mỗi khổ tiếp theo bằng một nửa khổ trước nó, như @fig:gsq-paper cho thấy.

::: figure fig:gsq-paper {fig=s20-gsq-paper width=0.5}
Một tờ A0 cắt thành A1, A2, A3, A4, A5 và A6. Mỗi lần cắt chia đôi tờ giấy theo chiều ngang cạnh dài, và mỗi mảnh có cùng hình dạng với A0.
:::

::: example ex:gsq-paper (Các cạnh của khổ A4)
Tính các cạnh của khổ A0 và A4.

Với A0, $w \cdot l = 1$ và $l = \sqrt2 \, w$, nên $\sqrt2 \, w^2 = 1$ và $w = 2^{-1/4} \approx 0.841$ m, $l = 2^{1/4} \approx 1.189$ m. Cạnh dài của mỗi khổ là cạnh ngắn của khổ trước nó, nên các cạnh ngắn của A0, A1, A2, $\dots$ lập thành một cấp số nhân với công bội $\frac{1}{\sqrt2}$. Xuống bốn bước, cạnh ngắn của A4 là $2^{-1/4} \cdot \left(\frac{1}{\sqrt2}\right)^4 = 2^{-9/4} \approx 0.2102$ m và cạnh dài là $2^{-7/4} \approx 0.2973$ m. Làm tròn đến milimét, A0 là 841 nhân 1189 và A4 là 210 nhân 297, đúng các kích thước của tiêu chuẩn [@kuhn2025].
:::

## Thang âm có các bước bằng nhau

Một nốt nhạc cao hơn một nốt khác một quãng tám thì có tần số gấp đôi. Một thang âm có các bước bằng nhau chia quãng tám thành 12 bước, gọi là các nửa cung, và mỗi bước nhân tần số với cùng một thừa số $r$. Mười hai bước làm tần số gấp đôi, nên $r^{12} = 2$ và
$$ r = 2^{1/12} \approx 1.0595. $$
13 tần số từ một nốt $f$ đến quãng tám $2f$ của nó lập thành một cấp số nhân: theo ngôn ngữ của @prop:gsq-insert, các nốt ở giữa là 11 trung bình nhân của $f$ và $2f$.

::: example ex:gsq-scale (Mười ba nốt)
Giả sử một dây đàn phát ra âm 220 Hz. Tìm tần số của 13 nốt từ nó đến quãng tám của nó, và so sánh nốt thứ 8 với $\frac32 \cdot 220$.

Nốt cao hơn $k$ bước có tần số $220 \cdot 2^{k/12}$ Hz, với $k = 0, 1, \dots, 12$: 220; 233,1; 246,9 và cứ thế đến 440. Nốt thứ 8, cao hơn 7 bước, có tần số $220 \cdot 2^{7/12} \approx 329.6$ Hz. Tỉ số $\frac32$ sẽ cho 330 Hz. Hai số này gần nhau, nhưng không bằng nhau, vì $2^{7/12}$ không phải là một phân số: $2^{7/12} = \frac{p}{q}$ sẽ cho $2^7 q^{12} = p^{12}$, và điều này sai. Số thừa số 2 trong $p^{12}$ là một bội của 12, nhưng trong $2^7 q^{12}$ nó bằng một bội của 12 cộng thêm 7.
:::

@fig:gsq-scale biểu diễn 13 tần số. Các khoảng cách lớn dần, vì mỗi khoảng cách là một phần trăm cố định của một số lớn hơn.

::: figure fig:gsq-scale {fig=s20-gsq-scale width=0.85}
13 tần số $220 \cdot 2^{k/12}$ với $k = 0$ đến 12, biểu diễn bằng các chấm trên một đường thẳng từ 200 Hz đến 450 Hz. Các khoảng cách tăng từ 13,1 Hz đến 24,7 Hz. Vạch tại 330 Hz là $\frac32 \cdot 220$, nằm hơi lệch về bên phải chấm ứng với $k = 7$.
:::

## Tiết kiệm: lãi đơn và lãi kép

Lan và Minh mỗi người gửi 1000 vào một tài khoản tiết kiệm với lãi suất 5 % một năm. Lan nhận [[simple-interest|lãi đơn]]: mỗi năm thêm 5 % của 1000 ban đầu, tức là 50. Minh nhận [[compound-interest|lãi kép]]: mỗi năm thêm 5 % của số tiền đang có trong tài khoản, nên số tiền được nhân với 1,05.

Sau $n$ năm, Lan có $L_n = 1000 + 50n$ và Minh có $M_n = 1000 \cdot 1.05^n$. Các số tiền của Lan lập thành một cấp số cộng với công sai 50, và các số tiền của Minh lập thành một cấp số nhân với công bội 1,05. Bảng và @fig:gsq-interest so sánh chúng.

| năm | 0 | 10 | 20 | 30 |
|---|---|---|---|---|
| Lan | 1000 | 1500 | 2000 | 2500 |
| Minh | 1000 | 1628,89 | 2653,30 | 4321,94 |

::: figure fig:gsq-interest {fig=s20-gsq-interest width=0.62}
Số tiền của Lan (chấm rỗng, lãi đơn) và của Minh (chấm đặc, lãi kép) sau mỗi 5 năm trong 30 năm. Các chấm của Lan nằm trên một đường thẳng. Các chấm của Minh cong lên trên và ngày càng cách xa.
:::

Sau một năm, cả hai đều có 1050. Sau đó Minh luôn hơn. Với $n \ge 2$, @prop:dbl-bernoulli cho $1.05^{n-1} \ge 1 + 0.05(n - 1)$. Nhân với 1,05: $1.05^n \ge 1 + 0.05n + 0.0025(n - 1) > 1 + 0.05n$. Vậy $M_n > L_n$. Khoảng cách lớn dần: sau 30 năm, Minh có nhiều hơn Lan 1821,94. Đây là cuộc đua giữa bước và thừa số của @sec:gsq-ratio-sign, với tiền thật.

::: example ex:gsq-double (Khi nào số tiền gấp đôi?)
Minh cần bao nhiêu năm để số tiền gấp đôi? Còn Lan?

Minh cần $1.05^n \ge 2$, tức là $n \ge \frac{\log 2}{\log 1.05} \approx 14.2$. Vậy Minh có hơn 2000 sau 15 năm. Lan cần $1000 + 50n \ge 2000$, tức là $n \ge 20$.
:::

::: check chk:gsq-uses
1. Diện tích của một tờ giấy A3 là bao nhiêu? Làm tròn đến milimét, các cạnh của nó là bao nhiêu?
2. Trong thang âm có các bước bằng nhau, nốt có tần số gấp khoảng $1.26$ lần cao hơn bao nhiêu nửa cung? Dùng $2^{1/3} \approx 1.26$.
3. Một thị trấn có 50 000 dân, và số dân tăng 2 % mỗi năm. Viết số dân sau $n$ năm. Đó là một cấp số cộng hay một cấp số nhân?
4. Trong ví dụ về Lan và Minh, mỗi người có bao nhiêu tiền sau 40 năm?
:::
