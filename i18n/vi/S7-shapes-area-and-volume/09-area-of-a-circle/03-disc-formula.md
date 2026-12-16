---
title: "Dùng quy tắc"
source: content/S7-shapes-area-and-volume/09-area-of-a-circle/03-disc-formula.md
source_hash: "fd6b6cdf"
translator: agent
reviewed_by: ""
---


Trong mục này, bạn dùng quy tắc với bán kính, với đường kính và với số thập phân, và bạn gặp hai lỗi thường gặp nhất.

## Bốn bước

Để tìm diện tích của một hình tròn, hãy làm bốn bước sau:

1. Tìm bán kính. Nếu bạn biết đường kính, hãy chia đôi nó.
2. Nhân bán kính với chính nó: $r \times r$.
3. Nhân kết quả với 3.14.
4. Viết đơn vị. Nếu bán kính tính bằng xăng-ti-mét thì diện tích tính bằng xăng-ti-mét vuông.

::: example ex:disc-ten (Bán kính 10 cm)
Bán kính là 10 cm. Khi đó $r \times r = 10 \times 10 = 100$, và $3.14 \times 100 = 314$. Diện tích là $314\ \text{cm}^2$. Nên nhớ kết quả này: một hình tròn có bán kính 10 cm phủ hơn 3 hình vuông 10 cm nhân 10 cm một chút.
:::

::: example ex:disc-play-circle (Vòng tròn chơi)
Quay lại sân trường. Bán kính của vòng tròn chơi là 3 m. Khi đó $r \times r = 3 \times 3 = 9$, và $3.14 \times 9 = 28.26$. Diện tích là $28.26\ \text{m}^2$. Một thùng sơn được $5\ \text{m}^2$, và $28.26 \div 5 = 5.652$. Năm thùng là không đủ, nên cả lớp cần 6 thùng.
:::

Để nhân với 3.14, bạn có thể tách nó ra: $3.14 \times 9 = 3 \times 9 + 0.14 \times 9 = 27 + 1.26 = 28.26$. Hoặc bạn có thể nhân $314 \times 9 = 2826$ rồi đặt lại dấu thập phân, cách hai chữ số tính từ bên phải (S6).

## Từ một đường kính

Nhiều vật được đo theo bề ngang: một cái đĩa, một cái ống, một chiếc bánh pizza, một đồng xu. Khi đó bạn biết đường kính, chứ không biết bán kính. Hãy chia đôi đường kính trước.

::: example ex:disc-plate (Một cái đĩa)
Một cái đĩa có đường kính 24 cm. Bán kính của nó là $24 \div 2 = 12$ cm. Khi đó $12 \times 12 = 144$ và $3.14 \times 144 = 452.16$. Cái đĩa có diện tích khoảng $452\ \text{cm}^2$.
:::

::: pitfall pit:disc-diameter (Chia đôi đường kính trước)
Ben dùng đường kính của cái đĩa trong quy tắc: $3.14 \times 24 \times 24 = 1808.64\ \text{cm}^2$. Kết quả này lớn gấp 4 lần. Quy tắc cần bán kính. Khi một câu hỏi cho bạn đường kính, hãy viết “$r = \ldots$” trước khi bắt đầu.
:::

::: pitfall pit:disc-times-two (r nhân r không phải là r nhân 2)
Lan tìm diện tích của một hình tròn có bán kính 3 cm là $3.14 \times 3 \times 2 = 18.84\ \text{cm}^2$. Nhưng $r \times 2$ là đường kính, tức là một độ dài. Quy tắc cần $r \times r$, diện tích của hình vuông bán kính. Hãy nhìn @fig:disc-pitfall. Hình vuông bán kính có $3 \times 3 = 9$ ô vuông $1\ \text{cm}^2$, chứ không phải 6. Diện tích là $3.14 \times 9 = 28.26\ \text{cm}^2$.
:::

::: figure fig:disc-pitfall {fig=s7-disc-pitfall width=0.6}
(a) Một hình tròn bán kính 3 cm với hình vuông bán kính của nó, được cắt thành 9 ô vuông 1 xăng-ti-mét vuông. (b) Cùng hình tròn đó với đường kính của nó, $3 \times 2 = 6$ cm.
:::

Một phép thử nhanh bắt được cả hai lỗi. Theo @prop:disc-trap, diện tích phải nằm giữa $2 \times r \times r$ và $4 \times r \times r$. Với bán kính 3 cm, đó là giữa 18 và 36. Đáp số 18.84 của Lan quá gần 18, nên hãy kiểm tra lại. Đáp số 1808.64 của Ben cho cái đĩa lớn hơn $4 \times 12 \times 12 = 576$ rất nhiều.

## Số thập phân và các đơn vị khác

Quy tắc đúng với mọi bán kính, kể cả bán kính là số thập phân.

::: example ex:disc-decimal (Một tấm thảm tròn)
Một tấm thảm tròn có bán kính 1.5 m. Khi đó $1.5 \times 1.5 = 2.25$, và $3.14 \times 2.25 = 7.065$. Tấm thảm phủ khoảng $7.07\ \text{m}^2$, làm tròn tới hai chữ số thập phân.
:::

Hãy giữ mọi độ dài trong cùng một đơn vị. Nếu bán kính là 50 cm và bạn muốn diện tích tính bằng mét vuông, trước hết hãy viết bán kính là 0.5 m: $3.14 \times 0.5 \times 0.5 = 0.785\ \text{m}^2$. Tính bằng xăng-ti-mét vuông thì nó là $3.14 \times 50 \times 50 = 7850\ \text{cm}^2$. Cả hai đáp số đều đúng, vì $1\ \text{m}^2 = 10\,000\ \text{cm}^2$ (Chương 6).

## Một chiếc pizza lớn hay hai chiếc nhỏ?

Một cửa hàng bán pizza tròn với hai cỡ. Một chiếc pizza lớn có bề ngang 30 cm, và một chiếc nhỏ có bề ngang 20 cm. Hai chiếc pizza nhỏ có giá bằng một chiếc pizza lớn. Cách nào cho bạn nhiều pizza hơn? Hãy nhìn @fig:disc-pizzas.

::: figure fig:disc-pizzas {fig=s7-disc-pizzas width=0.7}
(a) Một chiếc pizza có đường kính 30 cm. (b) Hai chiếc pizza có đường kính 20 cm. Cả ba chiếc được vẽ theo cùng một tỉ lệ.
:::

::: example ex:disc-pizza (So sánh các chiếc pizza)
Chiếc pizza lớn có bán kính 15 cm. Diện tích của nó là $3.14 \times 15 \times 15 = 3.14 \times 225 = 706.5\ \text{cm}^2$. Một chiếc pizza nhỏ có bán kính 10 cm, nên diện tích của nó là $314\ \text{cm}^2$, và hai chiếc cho $628\ \text{cm}^2$. Một chiếc pizza lớn cho nhiều hơn $78.5\ \text{cm}^2$. Hai chiếc pizza nhỏ có nhiều phần vỏ bánh quanh mép hơn, nhưng ít pizza hơn.
:::

Nhiều người nghĩ rằng hai chiếc pizza 20 cm thì nhiều hơn, vì $20 + 20 = 40$ lớn hơn 30. Nhưng diện tích không cộng như độ dài. Mục 5 cho thấy vì sao.

## Từ diện tích quay lại bán kính

Đôi khi bạn biết diện tích và muốn tìm bán kính. Khi đó hãy làm các bước theo thứ tự ngược lại. Chia diện tích cho 3.14 để được $r \times r$. Rồi tìm số mà khi nhân với chính nó thì cho $r \times r$.

::: example ex:disc-back (Một cái ao)
Một cái ao tròn có diện tích $78.5\ \text{m}^2$. Khi đó $r \times r = 78.5 \div 3.14 = 25$. Số nhân với chính nó được 25 là 5, vì $5 \times 5 = 25$. Vậy bán kính là 5 m, và đường kính là 10 m.
:::

::: check chk:disc-formula
1. Tìm diện tích của một hình tròn có bán kính 4 cm.
2. Tìm diện tích của một đồng xu có đường kính 2 cm.
3. Một hình tròn có bán kính 0.1 m. Tìm diện tích của nó tính bằng mét vuông và bằng xăng-ti-mét vuông.
4. Một cái nắp tròn có diện tích $1256\ \text{cm}^2$. Tìm bán kính của nó.
:::
