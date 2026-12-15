---
title: "Bản đồ và thước tỉ lệ"
source: content/S9-ratio-and-rate/10-scale-drawings/02-maps-and-scale-bars.md
source_hash: "edc9fb43"
translator: agent
reviewed_by: ""
---

Một bản đồ là một hình vẽ theo tỉ lệ của mặt đất. Tỉ lệ của một bản đồ thì nhỏ: một bản đồ thị trấn có thể có tỉ lệ $1 : 10{,}000$, một bản đồ cho người đi bộ $1 : 25{,}000$, và một bản đồ đường bộ $1 : 250{,}000$. Số $n$ càng lớn, thì càng nhiều mặt đất vừa trên một tờ giấy, và bản đồ càng ít chi tiết.

## Khoảng cách trên bản đồ

@fig:scl-map cho thấy một phần của một bản đồ cho người đi bộ tỉ lệ $1 : 25{,}000$. Con đường từ ngôi làng đến hồ dài 6.4 cm trên bản đồ.

::: figure fig:scl-map {fig=s9-scl-map width=1}
Một phần của một bản đồ tỉ lệ $1 : 25{,}000$, với một ngôi làng, một cái hồ và một con đường thẳng giữa chúng. Con đường dài 6.4 cm trên bản đồ. Một thước tỉ lệ ở phía dưới ghi 0, 250 m, 500 m, 1 km và 1.5 km.
:::

Theo @prop:scl-lengths, con đường thật dài $25{,}000 \times 6.4 = 160{,}000$ cm. Đổi đơn vị: $160{,}000$ cm là 1600 m, tức là 1.6 km. Một cách nhanh hơn là dùng độ dài ứng với 1 cm trên bản đồ. 1 cm là $25{,}000$ cm, tức là 250 m. Vậy 6.4 cm là $6.4 \times 250 = 1600$ m.

::: example ex:scl-road-map (Một bản đồ đường bộ)
Trên một bản đồ đường bộ tỉ lệ $1 : 250{,}000$, hai thị trấn cách nhau 9 cm. Chúng cách nhau bao xa trên thực tế?

1 cm trên bản đồ là $250{,}000$ cm, tức là 2500 m, hay 2.5 km. Vậy 9 cm là $9 \times 2.5 = 22.5$ km. Đây là khoảng cách theo đường thẳng. Một con đường uốn cong thì dài hơn.
:::

::: example ex:scl-back-to-map (Từ mặt đất lên bản đồ)
Một cái hồ dài 1.2 km. Trên một bản đồ tỉ lệ $1 : 20{,}000$ nó dài bao nhiêu?

1.2 km là $120{,}000$ cm. Trên bản đồ nó dài $120{,}000 \div 20{,}000 = 6$ cm.
:::

## Thước tỉ lệ

Phần lớn bản đồ cũng cho thấy tỉ lệ dưới dạng một đoạn thẳng có các vạch.

::: definition def:scl-bar (Thước tỉ lệ) {lean="none: the name of a picture; the propositions of this chapter state the facts"}
Một **thước tỉ lệ** là một đoạn thẳng trên một bản đồ hoặc một sơ đồ, được ghi các độ dài thật mà các phần của nó biểu diễn.
:::

Một thước tỉ lệ là một trục số kép vẽ trên bản đồ. Các vạch là các độ dài thật, và độ dài các phần của đoạn thẳng là các độ dài trên bản đồ. Để dùng nó, hãy đo một độ dài trên bản đồ bằng một cái thước hoặc một dải giấy, rồi đặt nó dọc theo thước tỉ lệ. @fig:scl-bar cho thấy cách làm.

::: figure fig:scl-bar {fig=s9-scl-bar width=1}
Một thước tỉ lệ cho $1 : 25{,}000$. Mỗi 2 cm của thước là 500 m. Một dải giấy được đánh dấu độ dài của con đường, 6.4 cm, vượt quá vạch 1.5 km, đến 1.6 km.
:::

::: proposition prop:scl-bar-copy (Thước tỉ lệ vẫn đúng sau khi sao chụp)
Một bản đồ có thước tỉ lệ được sao chụp to hơn hoặc nhỏ hơn, với mọi độ dài được nhân với cùng một số. Khi đó thước tỉ lệ của bản sao vẫn cho các độ dài thật đúng, nhưng tỉ lệ viết bằng số $1 : n$ thì không còn đúng.
:::

::: proof
Giả sử bản sao nhân mọi độ dài với $c$, với $c$ lớn hơn 0. Một con đường dài $d$ trên bản đồ có độ dài $c \times d$ trên bản sao. Thước tỉ lệ cũng là một độ dài trên bản đồ, nên một phần của thước dài $b$ trở thành $c \times b$. Tỉ số của con đường với phần của thước là $c \times d : c \times b$, tỉ số này bằng $d : b$ theo @prop:eqr-same-mix. Vậy con đường phủ đúng các vạch của thước như trước, và thước cho cùng một độ dài thật. Nhưng con đường trên bản sao dài $c \times d$, và $n \times (c \times d)$ không bằng $n \times d$ khi $c$ khác 1. Vậy tỉ lệ viết bằng số cho một độ dài sai.
:::

@fig:scl-copy cho thấy một bản đồ được sao chụp với kích thước gấp đôi.

::: figure fig:scl-copy {fig=s9-scl-copy width=1}
Một bản đồ và một bản sao với kích thước gấp đôi. Trên bản sao, con đường dài gấp đôi, 6 cm thay vì 3 cm, nhưng thước tỉ lệ cũng dài gấp đôi. Trên cả hai, con đường đến cùng một vạch, 750 m.
:::

::: pitfall pit:scl-old-scale (Tỉ lệ của một bản đồ sao chụp)
Leo sao chụp một bản đồ tỉ lệ $1 : 25{,}000$ với kích thước gấp đôi. Trên bản sao bạn ấy đo được một con đường dài 4 cm, và bạn ấy nói rằng con đường dài $4 \times 250 = 1000$ m. Nhưng trên bản sao, 1 cm chỉ là 125 m, và tỉ lệ của bản sao là $1 : 12{,}500$. Con đường dài 500 m. Thước tỉ lệ đã có thể cho bạn ấy kết quả đúng.
:::

::: check chk:scl-map
1. Một bản đồ có tỉ lệ $1 : 50{,}000$. 1 cm trên bản đồ là bao nhiêu mét trên mặt đất? 7 cm trên bản đồ là bao xa?
2. Hai ngọn đồi cách nhau 3 km. Trên một bản đồ tỉ lệ $1 : 25{,}000$ chúng cách nhau bao nhiêu?
3. Một thước tỉ lệ có 4 cm được ghi là 1 km. Hãy viết tỉ lệ dưới dạng một tỉ số $1 : n$.
:::
