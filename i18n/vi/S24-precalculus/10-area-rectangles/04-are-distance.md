---
title: "Quãng đường từ vận tốc"
source: content/S24-precalculus/10-area-rectangles/04-are-distance.md
source_hash: "d5920cf9"
translator: agent
reviewed_by: ""
---

Đồng hồ tốc độ của một chiếc ô tô chỉ tốc độ ở mỗi thời điểm, và đồng hồ đo quãng đường cộng dồn quãng đường. Làm sao đồng hồ đo biết được quãng đường từ các tốc độ? Trong S9, một vật chuyển động với tốc độ không đổi $v$ trong thời gian $t$ đi được quãng đường $vt$. Trên đồ thị tốc độ theo thời gian, $vt$ là diện tích của một hình chữ nhật có chiều cao $v$ và độ rộng $t$. Mục này chỉ ra rằng điều đó vẫn đúng khi tốc độ thay đổi: quãng đường là diện tích dưới đồ thị của tốc độ.

## Những khúc không đổi

Một tốc độ thực không nhảy vọt. Nó thay đổi liên tục. Nhưng trong một khoảng thời gian ngắn nó thay đổi ít, và khi đó nó gần như không đổi. Nếu trong thời gian $\Delta t$ tốc độ ít nhất là $m$ và nhiều nhất là $M$ thì quãng đường đi được nằm giữa $m\,\Delta t$ và $M\,\Delta t$. Đây là sự kiện duy nhất về chuyển động mà ta dùng.

::: example ex:are-car (Một chiếc ô tô tăng tốc)
Một chiếc ô tô xuất phát từ trạng thái đứng yên, và một hành khách đọc đồng hồ tốc độ cứ mỗi 10 giây:

| $t$ (s) | 0 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $v$ (m/s) | 0 | 8 | 14 | 19 | 23 | 26 | 28 |

Tốc độ tăng suốt, nên trong mỗi khoảng 10 giây nó nằm giữa hai số đọc ở hai đầu. Do đó quãng đường trong phút đầu tiên nằm giữa tổng trái và tổng phải:
$$ L_6 = 10(0 + 8 + 14 + 19 + 23 + 26) = 900, \qquad R_6 = 10(8 + 14 + 19 + 23 + 26 + 28) = 1180. $$
Tổng hình thang $T_6 = \frac{900 + 1180}{2} = 1040$ là một ước lượng tốt hơn: chiếc ô tô đã đi khoảng một kilômét. Khoảng cách $R_6 - L_6 = 10 \cdot 28 = 280$ chính là cái cột duy nhất của @fig:are-slivers. Muốn thu hẹp nó, hành khách phải đọc đồng hồ tốc độ thường xuyên hơn.
:::

Lập luận của ví dụ là chứng minh của @prop:are-between, với lời lẽ về chuyển động thay cho lời lẽ về diện tích. Nó cho quy tắc tổng quát.

::: proposition prop:are-distance (Quãng đường là diện tích dưới tốc độ)
Cho một vật chuyển động trên một đường thẳng với tốc độ $v(t) \ge 0$ đồng biến hoặc nghịch biến trên khoảng thời gian $[a, b]$. Khi đó quãng đường nó đi được từ thời điểm $a$ đến thời điểm $b$ nằm giữa tổng trái và tổng phải của $v$ với mọi $n$. Vậy quãng đường bằng diện tích dưới đồ thị của $v$ từ $a$ đến $b$.
:::

::: proof
Cho $v$ đồng biến, và cắt $[a, b]$ thành $n$ khoảng có độ dài $\Delta t$. Trong khoảng thứ $k$, tốc độ nằm giữa $v(t_{k-1})$ và $v(t_k)$, nên quãng đường đi được trong khoảng đó nằm giữa $v(t_{k-1})\,\Delta t$ và $v(t_k)\,\Delta t$. Cộng lại trên $n$ khoảng, quãng đường $D$ thỏa mãn $L_n \le D \le R_n$. Diện tích $A$ dưới $v$ thỏa mãn cùng các bất đẳng thức đó theo @prop:are-between. Vậy $|D - A| \le R_n - L_n = \frac{(v(b) - v(a))(b - a)}{n}$ với mọi $n$. Vế phải dần tới 0, nên $|D - A|$ nhỏ hơn mọi số dương, và $D = A$. Với một tốc độ nghịch biến, đổi chỗ $L_n$ và $R_n$.
:::

::: example ex:are-galileo (Một hòn đá rơi)
Một hòn đá thả rơi từ trạng thái đứng yên rơi với tốc độ $v(t) = 9.8\,t$ mét trên giây sau $t$ giây, nếu ta bỏ qua không khí. Đồ thị của $v$ là một đường thẳng qua gốc tọa độ, và miền dưới nó từ 0 đến $t$ là một tam giác có đáy $t$ và chiều cao $9.8\,t$. Vậy trong $t$ giây hòn đá rơi được
$$ \frac12 \cdot t \cdot 9.8\,t = 4.9\,t^2 \ \text{mét}. $$
Trong 1, 2 và 3 giây nó rơi được 4.9, 19.6 và 44.1 mét. Quãng đường tăng như bình phương của thời gian, đúng như Galileo đã phát hiện khi lăn các quả cầu xuống một mặt dốc.
:::

## Vận tốc và diện tích có dấu

Một tốc độ không bao giờ âm. Nhưng một vật trên một đường thẳng có thể tiến hoặc lùi, và *vận tốc* ghi lại điều đó bằng một dấu: dương khi vật tiến, âm khi vật lùi. Một quả bóng ném lên có vận tốc dương khi đi lên và vận tốc âm khi rơi xuống. Độ thay đổi vị trí là quãng đường tiến trừ đi quãng đường lùi.

Tổng trái và tổng phải tự làm phép trừ này. Nếu $v(t_k) < 0$ thì số hạng $v(t_k)\,\Delta t$ âm, và nó tính chuyển động lùi với một dấu trừ. Các hình chữ nhật của những số hạng như thế treo dưới trục. Điều này dẫn đến định nghĩa sau.

::: definition def:are-signed (Diện tích có dấu)
Cho $f$ là một hàm số trên $[a, b]$ có đồ thị nằm một phần trên và một phần dưới trục $x$. **Diện tích có dấu** giữa đồ thị của $f$ và trục $x$ từ $a$ đến $b$ là diện tích của các phần nằm trên trục trừ đi diện tích của các phần nằm dưới trục.
:::

Với $f \ge 0$, diện tích có dấu là diện tích dưới $f$. Với $f \le 0$, nó là số đối của diện tích giữa đồ thị và trục. Tổng trái, tổng phải, tổng điểm giữa và tổng hình thang, với các số hạng âm ở chỗ $f$ âm, dần tới diện tích có dấu. Các chứng minh của những mục trước áp dụng được cho từng khúc mà trên đó $f$ giữ nguyên dấu.

@fig:are-velocity thể hiện một vận tốc đổi dấu.

::: figure fig:are-velocity {fig=s24-are-velocity width=0.48}
Vận tốc $v(t) = 6 - 2t$ tính bằng mét trên giây với $0 \le t \le 5$. Tam giác ở trên trục có diện tích 9: vật tiến 9 m. Tam giác ở dưới có diện tích 4 và được tính là $-4$: vật lùi 4 m. Diện tích có dấu là 5.
:::

::: example ex:are-back-and-forth (Tiến rồi lùi)
Một vật chuyển động với vận tốc $v(t) = 6 - 2t$ với $0 \le t \le 5$. Vận tốc dương cho đến $t = 3$ và âm sau đó. Từ $t = 0$ đến $3$, vật tiến một quãng bằng diện tích tam giác trên, $\frac12 \cdot 3 \cdot 6 = 9$ mét. Từ $t = 3$ đến $5$, nó lùi một quãng bằng diện tích tam giác dưới, $\frac12 \cdot 2 \cdot 4 = 4$ mét. Vậy:

1. vị trí của nó thay đổi một lượng bằng diện tích có dấu $9 - 4 = 5$ mét, và nó kết thúc ở chỗ cách điểm xuất phát 5 mét về phía trước;
2. quãng đường nó đi được, như một đồng hồ đo quãng đường sẽ đếm, là tổng diện tích $9 + 4 = 13$ mét.

Các tổng khớp với điều đó. Với $n = 5$ dải, mỗi dải 1 giây, $L_5 = 6 + 4 + 2 + 0 - 2 = 10$ và $R_5 = 4 + 2 + 0 - 2 - 4 = 0$. Tổng hình thang là $T_5 = 5$, chính xác theo @prop:are-lines.
:::

::: proposition prop:are-net (Độ thay đổi vị trí và quãng đường đi được)
Với một vật chuyển động trên một đường thẳng với vận tốc $v(t)$ từ thời điểm $a$ đến thời điểm $b$:

1. độ thay đổi vị trí là diện tích có dấu giữa đồ thị của $v$ và trục $t$;
2. quãng đường đi được là diện tích giữa đồ thị của $v$ và trục, mọi phần đều tính là dương, tức là diện tích dưới tốc độ $|v(t)|$.
:::

Mệnh đề suy ra từ @prop:are-distance, áp dụng cho từng khoảng mà trên đó vật chỉ tiến hoặc chỉ lùi.

::: pitfall pit:are-net-total (Diện tích có dấu không phải là tổng quãng đường)
Một vận động viên chạy 200 mét dọc theo một đường chạy thẳng rồi chạy 200 mét trở lại chỗ xuất phát thì đã thay đổi vị trí một lượng bằng 0 và đã chạy 400 mét. Diện tích có dấu dưới vận tốc của cô là 0, còn diện tích dưới tốc độ của cô là 400. Trước khi tính một diện tích, hãy hỏi câu hỏi muốn diện tích nào. Trong một tổng, hãy tìm các số hạng mang dấu trừ: chúng triệt tiêu một phần các số hạng dương trong diện tích có dấu, và chúng cộng thêm vào tổng quãng đường.
:::

## Những tốc độ khác

Cùng cách lập luận ấy dùng được mỗi khi một đại lượng tăng với một tốc độ đã biết. Nếu nước chảy vào một bể với $r(t)$ lít mỗi phút thì thể tích chảy vào từ thời điểm $a$ đến thời điểm $b$ là diện tích dưới đồ thị của $r$. Nếu một ngôi nhà dùng công suất điện $P(t)$ tính bằng kilôoát thì điện năng nó dùng, tính bằng kilôoát giờ, là diện tích dưới đồ thị của $P$ theo thời gian tính bằng giờ.

::: check chk:are-distance
1. Một chiếc ô tô chạy với tốc độ 20 m/s trong 30 s rồi với tốc độ 25 m/s trong 40 s. Nó đi được bao xa? Vẽ đồ thị tốc độ của nó.
2. Tốc độ của một chiếc xe đạp tăng dần, với các số đọc $v = 2, 3, 5, 6$ m/s tại $t = 0, 5, 10, 15$ s. Cho một cận dưới và một cận trên của quãng đường từ $t = 0$ đến $t = 15$.
3. Một vật chuyển động với vận tốc $v(t) = t - 2$ với $0 \le t \le 6$. Tìm độ thay đổi vị trí của nó và quãng đường nó đi được.
4. Một quả bóng được ném lên với vận tốc $v(t) = 20 - 10t$ m/s. Nó lên cao bao nhiêu, và nó ở đâu tại $t = 4$?
:::
