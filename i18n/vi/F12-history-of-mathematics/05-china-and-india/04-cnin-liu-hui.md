---
title: Liu Hui và hình tròn
source: content/F12-history-of-mathematics/05-china-and-india/04-cnin-liu-hui.md
source_hash: "b924ef00"
translator: agent
reviewed_by: ""
---

Chương thứ nhất của Cửu chương toán thuật cho bốn quy tắc tính diện tích hình tròn. Tất cả đều lấy chu vi bằng 3 lần đường kính [@mikami1913, p. 11]. Liu Hui, người “năm 263 đã viết các lời chú giải của ông cho ‘Số học trong chín phần’” (p. 47), đã kiểm tra điều này bằng các đa giác. Hai thế kỷ sau, Zu Chongzhi đưa ra các cận và hai phân số.

## Các con số của Liu Hui

Liu Hui bắt đầu từ hình lục giác trong một hình tròn bán kính 10, và tìm mỗi cạnh mới từ cạnh trước bằng các tam giác vuông (pp. 48-49). Đa giác 96 cạnh có diện tích $313\tfrac{584}{625}$ và đa giác 192 cạnh có diện tích $314\tfrac{64}{625}$. Hai lần hiệu của chúng, $\tfrac{210}{625}$, là diện tích của 96 hình chữ nhật dựng trên các cạnh của đa giác 96 cạnh, với các mũi tên (đoạn từ trung điểm của cạnh tới cung) làm chiều cao. Rồi (p. 49):

> “Nếu ta cộng tổng này vào diện tích của đa giác 96 cạnh, kết quả lớn hơn diện tích hình tròn.”

Sau đó Liu Hui lấy 314 làm diện tích hình tròn, và điều này cho tỉ số $157/50$. Ông thêm rằng giá trị này quá nhỏ (p. 49).

Gọi $S_n$ là diện tích của đa giác đều $n$ cạnh nội tiếp trong một hình tròn có diện tích $A$. Hai bước trên nói rằng $S_{192} < A < S_{96} + 2(S_{192} - S_{96})$. @fig:cnin-liu-hui cho thấy vì sao bất đẳng thức thứ hai đúng.

::: figure fig:cnin-liu-hui {fig=f12-cnin-liu-hui width=0.5}
Một cạnh $AB$ của đa giác $n$ cạnh nội tiếp, và trung điểm $C$ của cung $AB$. Hình chữ nhật $ABEF$ dựng trên $AB$ có cạnh đối diện tiếp xúc với đường tròn tại $C$. Hình viên phân trên $AB$ nằm trong hình chữ nhật, và tam giác $ABC$ bằng một nửa hình chữ nhật. Vẽ với $n = 6$ từ các điểm đã tính; chương trình kiểm tra cả hai sự kiện.
:::

::: theorem thm:cnin-liu-hui (Bất đẳng thức của Liu Hui) {lean="none: the proof compares the area of a circular segment with a rectangle, and the area of a disc in Mathlib is a measure, which needs a separate argument about sets"}
Với mọi $n \ge 3$,
$$ S_{2n} < A < S_{2n} + (S_{2n} - S_n). $$ {#eq:cnin-liu-hui}
:::

::: proof
Đa giác $2n$ cạnh nằm trong hình tròn và không chứa các hình viên phân mở giữa các cạnh của nó và đường tròn, nên $S_{2n} < A$.

Với cận trên, lấy một cạnh $AB$ của đa giác $n$ cạnh, và gọi $C$ là trung điểm của cung $AB$, như trong @fig:cnin-liu-hui. Đa giác $2n$ cạnh là đa giác $n$ cạnh thêm $n$ tam giác giống như $ABC$. Vậy tam giác $ABC$ có diện tích $(S_{2n} - S_n)/n$. Gọi $EF$ là cạnh của hình chữ nhật trên $AB$ tiếp xúc với đường tròn tại $C$. Tam giác $ABC$ có đáy $AB$ và chiều cao bằng chiều cao của hình chữ nhật, nên hình chữ nhật có diện tích $2(S_{2n} - S_n)/n$.

Hình viên phân giữa $AB$ và cung nằm trong hình chữ nhật. Đặt tâm tại gốc tọa độ với $C = (0, r)$. Cung là tập các điểm $(r \sin \varphi, r \cos \varphi)$ với $|\varphi| \le \pi/n$. Vì $\pi/n < \pi/2$, tọa độ thứ nhất có giá trị tuyệt đối không quá $r \sin(\pi/n)$, tức là một nửa của $AB$. Tọa độ thứ hai nằm giữa tọa độ thứ hai của $AB$ và $r$. Mỗi điểm của hình viên phân nằm trên một dây thẳng đứng giữa $AB$ và cung, nên hình viên phân cũng nằm trong hình chữ nhật. Nó không phải là toàn bộ hình chữ nhật, nên diện tích của nó nhỏ hơn.

Cộng trên $n$ cạnh: $A - S_n < 2(S_{2n} - S_n)$. Đây chính là $A < S_{2n} + (S_{2n} - S_n)$.
:::

Với $A = 100\pi$ và các diện tích của Liu Hui, @eq:cnin-liu-hui cho
$$ 314\tfrac{64}{625} < 100\pi < 314\tfrac{169}{625}, \qquad\text{nên}\qquad 3.141024 < \pi < 3.142704. $$
Các diện tích chính xác là $S_{96} = 313.93502\ldots$ và $S_{192} = 314.10319\ldots$, và Liu Hui đã cắt chúng xuống thành bội của 1/625. Việc cắt làm cận trên giảm ít hơn $0.001$, và cận vẫn lớn hơn $100\pi$ quá $0.1$.

Phép nhân đôi của Liu Hui làm công việc của phép nhân đôi của Archimedes (@prop:arch-doubling).

## Các giá trị của Zu Chongzhi

Sử của triều Sui, *Suishu*, kể về Zu Chongzhi (theo Mikami là Tsu Ch'ung-chih). Zu đã tìm ra “các giới hạn trên và dưới, 3·1415927 và 3·1415926”, và hai phân số, “được gọi là giá trị chính xác và giá trị không chính xác. Đó là 355/113 và 22/7” (p. 50). Zu mất năm 501, thọ 71 tuổi (p. 52). Tác giả của *Suishu*, Wei Zheng (theo Mikami là Wei Chih), mất năm 643 (p. 50), nên lời kể này muộn hơn Zu hơn một thế kỷ.

Vì $355/113 = 3.14159292\ldots$, giá trị chính xác nằm *trên* giới hạn trên của Zu. Vậy Zu không lấy nó từ các cận của mình, và *Suishu* không nói ông đã tìm ra nó như thế nào. @fig:cnin-pi-values đặt các giá trị của chương này bên cạnh sai số của chúng.

::: figure fig:cnin-pi-values {fig=f12-cnin-pi-values width=0.8}
Các giá trị của $\pi$ trong chương này, mỗi giá trị đặt tại số đối của lôgarit khoảng cách từ nó tới $\pi$. Đó là 3, $157/50$, $22/7$, $62832/20000$ của Aryabhata, $355/113$, và hai giới hạn của Zu. Chương trình tính mỗi khoảng cách từ một khoảng chứa $\pi$ đã được kiểm chứng.
:::

$355/113$ tốt đến mức nào? Sai số của nó là $2.67 \cdot 10^{-7}$. Mệnh đề tiếp theo nói rằng không phân số nào có mẫu số nhỏ hơn 16604 làm tốt hơn. Ta dùng $3.1415926535 < \pi < 3.1415926536$, và đặt
$$ \varepsilon_1 = 355 - 113\pi, \qquad \varepsilon_2 = 106\pi - 333. $$
Các cận này cho $3.0143 \cdot 10^{-5} < \varepsilon_1 < 3.0155 \cdot 10^{-5}$ và $8.8212 \cdot 10^{-3} < \varepsilon_2 < 8.8213 \cdot 10^{-3}$, nên $\varepsilon_2/\varepsilon_1 > 292.5$.

::: proposition prop:cnin-355-113 (Giá trị chính xác) {lean="none: the proof needs two decimal bounds on pi to ten places and a case split on integer coordinates, which the text does by hand"}
Nếu $a$ và $b$ là các số nguyên với $1 \le b \le 16603$ và $a/b \ne 355/113$, thì
$$ \left| \pi - \frac{a}{b} \right| > \left| \pi - \frac{355}{113} \right|. $$
Cận 16603 là tốt nhất: $|\pi - 52163/16604| < |\pi - 355/113|$.
:::

::: proof
Vì $355 \cdot 106 - 333 \cdot 113 = 1$, mọi cặp số nguyên $(a, b)$ đều bằng $u(355, 113) + v(333, 106)$ với các số nguyên $u = 106a - 333b$ và $v = 355b - 113a$. Khi đó
$$ b\pi - a = v\varepsilon_2 - u\varepsilon_1, $$
và ta phải chỉ ra rằng $|b\pi - a| > b\varepsilon_1/113$. Vì $b \le 16603$, ta có $b\varepsilon_1/113 < 147\varepsilon_1$. Có bốn trường hợp.

1. Nếu $v = 0$, thì $a/b = 355/113$, trường hợp này bị loại.
2. Nếu $u = 0$, hoặc nếu $u$ và $v$ trái dấu, thì $v\varepsilon_2$ và $-u\varepsilon_1$ không trái dấu, và $|v| \ge 1$. Vậy $|b\pi - a| \ge \varepsilon_2 > 292\varepsilon_1 > 147\varepsilon_1$.
3. Nếu không, $u$ và $v$ cùng dấu, và $b = 113u + 106v > 0$ làm cho cả hai đều dương. Giả sử $a/b \ge \pi$, nên $u\varepsilon_1 \ge v\varepsilon_2 \ge \varepsilon_2$. Khi đó $u > 292$, và $b \ge 113 \cdot 293 + 106 > 16603$, trái với giả thiết.
4. Cuối cùng, cho $u, v \ge 1$ và $a/b < \pi$, và giả sử $|b\pi - a| \le b\varepsilon_1/113$. Điều này nói rằng $v\varepsilon_2 - u\varepsilon_1 \le (113u + 106v)\varepsilon_1/113$, tức là $2u \ge v(\varepsilon_2/\varepsilon_1 - 106/113)$. Vì $\varepsilon_2/\varepsilon_1 > 292.5$, ta được $u > 145.7v \ge 145.7$. Vậy $u \ge 146$, và $b \ge 113 \cdot 146 + 106 = 16604$, trái với giả thiết.

Về tính tốt nhất, $u = 146$ và $v = 1$ cho $52163/16604$. Sai số của nó là $v\varepsilon_2 - u\varepsilon_1$ chia cho $b$, tức là $2.662 \cdot 10^{-7}$, nhỏ hơn $\varepsilon_1/113 = 2.668 \cdot 10^{-7}$.
:::

Các phân số 333/106 và 355/113 là hai phân số hội tụ liên tiếp của $\pi = [3; 7, 15, 1, 292, \ldots]$, và số hạng lớn 292 làm cho $355/113$ tốt đến thế. Liên phân số thuộc về T1.

*Phát biểu lại mất đi những gì.* @prop:cnin-355-113 nói phân số này tốt đến mức nào, nhưng không nói Zu đã tìm ra nó như thế nào. Các tên “chính xác” và “không chính xác” đánh giá cách dùng, không đánh giá sai số. Định lý nói về diện tích, nhưng Liu Hui làm việc với các số đã cắt xuống thành bội của 1/625. Ông dừng ở $157/50$, một giá trị để dùng mà ông biết là quá nhỏ.

::: check chk:cnin-liu-hui

1. Kiểm tra rằng $2 \cdot 314\tfrac{64}{625} - 313\tfrac{584}{625} = 314\tfrac{169}{625}$.
2. Dùng @eq:cnin-liu-hui với $n = 6$ và $r = 1$ để được các cận cho $\pi$. Bạn cần $S_6 = 3\sqrt{3}/2$ và $S_{12} = 3$.
3. Tìm $u$ và $v$ cho phân số $22/7$, và nói nó thuộc trường hợp nào của chứng minh.

:::
