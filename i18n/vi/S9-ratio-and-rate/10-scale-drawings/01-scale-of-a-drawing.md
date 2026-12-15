---
title: "Tỉ lệ của một hình vẽ"
source: content/S9-ratio-and-rate/10-scale-drawings/01-scale-of-a-drawing.md
source_hash: "4b21f9e7"
translator: agent
reviewed_by: ""
---

Ảnh một con mèo trên điện thoại thì nhỏ, nhưng con mèo trong ảnh có cùng hình dạng với con mèo thật. Mọi độ dài trong ảnh bằng độ dài thật chia cho cùng một số. Một hình vẽ được làm theo cách này có một cái tên.

## Hình vẽ theo tỉ lệ và tỉ lệ

::: definition def:scl-drawing (Hình vẽ theo tỉ lệ) {lean="none: the name of a kind of picture; the propositions of this chapter state the facts about the lengths"}
Một **hình vẽ theo tỉ lệ** là một hình vẽ của một vật, trong đó mọi độ dài bằng độ dài thật nhân với cùng một số. Bản đồ, sơ đồ căn phòng và mô hình tàu thủy là các hình vẽ theo tỉ lệ.
:::

::: definition def:scl-scale (Tỉ lệ) {lean="none: school name for the ratio of two lengths; the propositions state the facts"}
**Tỉ lệ** của một hình vẽ theo tỉ lệ là tỉ số của một độ dài trên hình vẽ với độ dài thật, với hai độ dài cùng một đơn vị. Nó thường được viết dưới dạng $1 : n$: 1 đơn vị trên hình vẽ ứng với $n$ đơn vị ngoài thực tế.
:::

Sơ đồ của Mai có tỉ lệ $1 : 50$. Vì hai độ dài cùng một đơn vị, tỉ lệ không có đơn vị. 1 cm trên sơ đồ là 50 cm trong căn phòng, 1 mm trên sơ đồ là 50 mm trong căn phòng, và 1 m trên sơ đồ sẽ là 50 m. Một tỉ lệ cũng có thể được nói bằng lời với hai đơn vị: “1 cm ứng với 50 cm”, hay “2 cm ứng với 1 m”. Để viết nó dưới dạng một tỉ số, trước hết hãy đổi để hai đơn vị giống nhau.

::: example ex:scl-words-to-ratio (Từ lời sang tỉ số)
Một sơ đồ ghi “1 cm ứng với 2 m”. Hãy viết tỉ lệ dưới dạng một tỉ số.

2 m là 200 cm. Vậy 1 cm trên sơ đồ là 200 cm ngoài thực tế, và tỉ lệ là $1 : 200$.
:::

::: example ex:scl-ratio-to-words (Từ tỉ số sang lời)
Một bản đồ có tỉ lệ $1 : 25{,}000$. 1 cm trên bản đồ là độ dài bao nhiêu trên mặt đất?

1 cm trên bản đồ là $25{,}000$ cm trên mặt đất. $25{,}000$ cm là 250 m. Vậy 1 cm trên bản đồ là 250 m trên mặt đất.
:::

## Từ hình vẽ đến vật thật

Mọi độ dài của hình vẽ có cùng tỉ số $1 : n$ với độ dài thật. Vậy các độ dài thật tỉ lệ thuận với các độ dài trên hình vẽ, với hệ số $n$. @fig:scl-lines cho thấy sơ đồ của Mai trên một trục số kép.

::: figure fig:scl-lines {fig=s9-scl-lines width=1}
Tỉ lệ $1 : 50$ trên một trục số kép. Trục trên là độ dài trên sơ đồ tính bằng xăng-ti-mét, và trục dưới là độ dài thật tính bằng xăng-ti-mét. 1 cm nằm trên 50 cm, 4 cm nằm trên 200 cm, và 8 cm nằm trên 400 cm.
:::

::: proposition prop:scl-lengths (Độ dài theo một tỉ lệ)
Một hình vẽ theo tỉ lệ có tỉ lệ $1 : n$. Một độ dài $d$ trên hình vẽ và độ dài thật $r$ mà nó biểu diễn, cùng một đơn vị, thỏa mãn $r = n \times d$ và $d = r \div n$.
:::

::: proof
Theo định nghĩa của tỉ lệ, $d : r$ bằng $1 : n$. Theo @prop:eqr-values, giá trị của chúng bằng nhau: $\tfrac{r}{d} = \tfrac{n}{1} = n$. Nhân cả hai vế với $d$: $r = n \times d$. Chia cả hai vế của đẳng thức này cho $n$: $d = r \div n$.
:::

Vậy “nhân với $n$” đi từ hình vẽ ra thực tế, và “chia cho $n$” đi ngược lại. Kết quả có đơn vị của độ dài mà bạn bắt đầu. Hãy đổi nó sang một đơn vị hợp với kích thước: một căn phòng tính bằng mét, một con đường tính bằng ki-lô-mét.

::: example ex:scl-table (Một cái bàn trên sơ đồ)
Cái bàn của Mai dài 2.4 cm trên sơ đồ tỉ lệ $1 : 50$ của bạn ấy. Cái bàn thật dài bao nhiêu? Bàn học của bạn ấy dài 90 cm. Nó dài bao nhiêu trên sơ đồ?

Cái bàn thật dài $50 \times 2.4 = 120$ cm, tức là 1.2 m. Bàn học trên sơ đồ dài $90 \div 50 = 1.8$ cm.
:::

::: example ex:scl-find-scale (Tìm tỉ lệ)
Một bức tường dài 6 m. Trên một sơ đồ nó dài 12 cm. Tỉ lệ của sơ đồ là bao nhiêu?

6 m là 600 cm. Tỉ lệ là $12 : 600$. Chia cả hai số hạng cho 12: $1 : 50$.
:::

::: pitfall pit:scl-mixed-units (Cùng đơn vị cho một tỉ lệ)
Một bức tường 6 m dài 12 cm trên một sơ đồ. Leo viết tỉ lệ là $12 : 6$, tức là $2 : 1$. Tỉ lệ đó nói rằng sơ đồ lớn gấp đôi bức tường. Bạn ấy đã dùng xăng-ti-mét cho một độ dài và mét cho độ dài kia. Hãy đổi cả hai sang xăng-ti-mét trước: $12 : 600$, tức là $1 : 50$.
:::

::: check chk:scl-scale
1. Một sơ đồ có tỉ lệ “1 cm ứng với 5 m”. Hãy viết nó dưới dạng một tỉ số $1 : n$.
2. Một sơ đồ có tỉ lệ $1 : 200$. Một căn phòng dài 3.5 cm trên sơ đồ. Căn phòng thật dài bao nhiêu mét?
3. Một khu vườn dài 15 m có độ dài 30 cm trên một hình vẽ. Tỉ lệ của hình vẽ là bao nhiêu?
:::
