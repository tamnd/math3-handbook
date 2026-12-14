---
title: Tốc độ và chuyển động
source: content/S11-expressions-and-equations/09-word-problems/04-rates-and-motion.md
source_hash: "b97e5361"
translator: agent
reviewed_by: ""
---

Một ô tô chạy với tốc độ không đổi 60 km/h. Nó đi được 60 km trong 1 giờ, 120 km trong 2 giờ, và $60 \cdot 2.5 = 150$ km trong 2.5 giờ. Quãng đường bằng tốc độ nhân với thời gian:

$$
\text{quãng đường} = \text{tốc độ} \cdot \text{thời gian}, \qquad d = v \cdot t.
$$

Các đơn vị phải khớp nhau. Tốc độ tính bằng km/h nhân với thời gian tính bằng giờ cho quãng đường tính bằng km. Quy tắc này cho ta phương trình trong nhiều bài toán về chuyển động.

## Hai người đi xe đạp gặp nhau

Hai thị trấn cách nhau 60 km. Lúc 12 giờ trưa, người đi xe đạp A rời thị trấn thứ nhất với tốc độ 18 km/h, và người đi xe đạp B rời thị trấn thứ hai với tốc độ 12 km/h. Họ đi ngược chiều về phía nhau trên cùng một con đường. Họ gặp nhau lúc nào và ở đâu? @fig:wor-cyclists vẽ con đường sau 0, 1 và 2 giờ.

::: figure fig:wor-cyclists {fig=s11-wor-cyclists width=0.9}
Con đường vẽ thành một trục số theo km, tính từ thị trấn thứ nhất. A là hình tròn và B là hình vuông. (a) Lúc xuất phát, họ cách nhau 60 km. (b) Sau 1 giờ, họ cách nhau 30 km. (c) Sau 2 giờ, họ ở cùng một chỗ, cách thị trấn thứ nhất 36 km.
:::

::: example ex:wor-cyclists (Hai người đi xe đạp gặp nhau lúc nào?)
Bước 1. Gọi $t$ là thời gian kể từ 12 giờ trưa, tính bằng giờ.

Bước 2. Trong $t$ giờ, A đi được $18t$ km và B đi được $12t$ km. Khi họ gặp nhau, hai quãng đường cộng lại bằng cả con đường, nên $18t + 12t = 60$.

Bước 3. Thu gọn: $30t = 60$. Chia cho 30: $t = 2$.

Bước 4. Họ gặp nhau lúc 2 giờ chiều. Khi đó A đã đi được $18 \cdot 2 = 36$ km, nên họ gặp nhau ở chỗ cách thị trấn thứ nhất 36 km. Thử lại: B đã đi được $12 \cdot 2 = 24$ km, và $36 + 24 = 60$.
:::

Trên hình, khoảng cách giữa A và B giảm 30 km mỗi giờ. Đó là tổng của hai tốc độ. Lý lẽ này đúng với mọi quãng đường và mọi cặp tốc độ.

::: proposition prop:wor-meet (Thời gian gặp nhau)
Hai người xuất phát cùng lúc, cách nhau một quãng $d$, và đi về phía nhau với các tốc độ không đổi $v$ và $w$, trong đó $v + w > 0$. Khi đó họ gặp nhau sau thời gian $t = \frac{d}{v + w}$.
:::

::: proof
Sau thời gian $t$, người thứ nhất đi được $vt$ và người thứ hai đi được $wt$. Họ gặp nhau khi hai quãng đường này cộng lại bằng cả quãng $d$, tức là khi $vt + wt = d$. Theo [[distributive-law|tính chất phân phối]], vế trái là $(v + w)t$. Chia hai vế cho $v + w$, là số khác không: $t = \frac{d}{v + w}$. Với hai người đi xe đạp, $t = \frac{60}{18 + 12} = 2$ giờ.
:::

::: lean prop:wor-meet
:::

## Đồ thị của các vị trí

Ta cũng có thể vẽ vị trí của mỗi người đi xe đạp theo thời gian. Đo vị trí bằng km tính từ thị trấn thứ nhất. Sau $t$ giờ, A ở vị trí $18t$, còn B ở vị trí $60 - 12t$, vì B xuất phát ở 60 và mỗi giờ tiến gần thị trấn thứ nhất thêm 12 km. @fig:wor-meet-graph vẽ hai đường thẳng.

::: figure fig:wor-meet-graph {fig=s11-wor-meet-graph width=0.7}
Vị trí của hai người đi xe đạp, tính bằng km, theo thời gian tính bằng giờ. Hai đường thẳng cắt nhau tại $t = 2$ và 36 km, nơi hai người gặp nhau.
:::

Hai người gặp nhau khi họ ở cùng một chỗ, tức là khi $18t = 60 - 12t$. Đây là một mô hình thứ hai của cùng câu chuyện. Cộng $12t$ vào hai vế: $30t = 60$, nên $t = 2$, như trước. Giao điểm của hai đường thẳng cho cùng đáp số, như ở Chương 7.

Phương trình $18t = 12t$ không phải là mô hình của lần gặp nhau. Nó nói rằng A và B đã đi được cùng một quãng đường. Nghiệm duy nhất của nó là $t = 0$, lúc xuất phát, khi chưa ai di chuyển.

::: pitfall pit:wor-units (Dùng một đơn vị thời gian)
Sam đạp xe trong 20 phút với tốc độ 12 km/h. Tích $12 \cdot 20 = 240$ là sai, vì tốc độ tính bằng km mỗi giờ còn thời gian tính bằng phút. Hãy đổi thời gian ra giờ trước: 20 phút là $\frac{20}{60} = \frac{1}{3}$ giờ. Vậy Sam đi được $12 \cdot \frac{1}{3} = 4$ km. Trước khi viết một mô hình, hãy đổi mọi thời gian về cùng một đơn vị và mọi độ dài về cùng một đơn vị.
:::

::: check chk:wor-rates
1. Một đoàn tàu chạy với tốc độ 90 km/h trong 40 phút. Nó đi được bao xa?
2. Hai người đi bộ cách nhau 15 km. Họ đi về phía nhau với tốc độ 4 km/h và 6 km/h. Sau bao lâu thì họ gặp nhau?
3. Một người chạy được 10 km trong 50 phút. Tốc độ của người đó là bao nhiêu km/h?
:::
