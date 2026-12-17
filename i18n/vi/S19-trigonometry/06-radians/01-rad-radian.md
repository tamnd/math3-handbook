---
title: "Đo góc bằng cung"
source: content/S19-trigonometry/06-radians/01-rad-radian.md
source_hash: "cc7a1633"
translator: agent
reviewed_by: ""
---

Một góc ở tâm của một đường tròn chắn trên đường tròn một cung. Góc lớn hơn chắn một cung dài hơn, và cùng một góc trong một đường tròn lớn hơn cũng chắn một cung dài hơn. Trong mục này, ta tìm quy tắc chính xác, và dùng nó để đo góc bằng cung.

## Cung và góc

::: proposition prop:rad-arc-degrees (Cung của một góc tính bằng độ)
Trong một đường tròn bán kính $r$, một góc ở tâm có số đo $a$ độ, với $0 < a \le 360$, chắn một cung có độ dài
$$ s = \frac{a}{360} \cdot 2\pi r = \frac{\pi a}{180}\, r . $$
:::

::: proof
Chứng minh này là chứng minh của @prop:disc-sector, với cung thay cho diện tích. Nếu $n$ bản sao của góc lấp đầy một vòng quay trọn, thì $n$ bản sao của cung lấp đầy đường tròn, không có khe hở và không chồng lên nhau. Các bản sao có độ dài bằng nhau, vì một phép quay quanh tâm biến bản sao này thành bản sao kế tiếp và bảo toàn độ dài. Vậy mỗi cung bằng $\frac1n$ chu vi $2\pi r$ của @prop:circum-formula, và $\frac1n = \frac{a}{360}$. Với các góc khác, hãy chia đường tròn thành 360 cung bằng nhau, mỗi cung $1^\circ$, và lấy $a$ cung trong số đó. Nếu $a$ không phải là số tự nhiên, hãy dùng các cung $0.1^\circ$, $0.01^\circ$, và cứ thế tiếp tục.
:::

Công thức này có một hệ quả bất ngờ. Chia cả hai vế cho $r$:
$$ \frac{s}{r} = \frac{\pi a}{180} . $$
Vế phải không phụ thuộc vào đường tròn. Vậy tỉ số giữa cung và bán kính chỉ phụ thuộc vào góc. Trong một đường tròn bán kính 1, cung của góc chính là tỉ số này. Điều này cho ta một cách mới để đo góc.

## Radian

::: definition def:rad-radian (Radian)
Cho một góc ở vị trí chuẩn, và cho một điểm xuất phát từ $(1, 0)$ quay quanh $O$ cùng với cạnh cuối. Số đo radian của góc là quãng đường mà điểm đó đi được dọc theo đường tròn đơn vị, mang dấu cộng nếu quay ngược chiều kim đồng hồ và dấu trừ nếu quay theo chiều kim đồng hồ. Một góc một **radian** là góc có số đo radian bằng 1.
:::

Với một góc nằm giữa $0^\circ$ và $360^\circ$, số đo radian là độ dài của cung mà góc chắn trên đường tròn đơn vị. Theo @prop:rad-arc-degrees, nó cũng bằng $\frac{s}{r}$ với một cung $s$ trên một đường tròn bán kính $r$ bất kỳ có tâm tại đỉnh góc. Một góc 1 radian chắn một cung dài bằng bán kính, như @fig:rad-one-radian cho thấy. Một vòng quay trọn đưa điểm đi một vòng quanh đường tròn đơn vị, một quãng đường $2\pi$. Vậy một vòng quay trọn là $2\pi$ radian, và hai vòng quay trọn là $4\pi$ radian.

::: figure fig:rad-one-radian {fig=s19-rad-one-radian width=0.42}
Một góc 1 radian tại tâm $O$ chắn một cung có độ dài $r$ bằng bán kính.
:::

::: proposition prop:rad-convert (Độ và radian)
Một góc $a$ độ có số đo radian $\frac{\pi a}{180}$. Một góc có số đo radian $x$ có $\frac{180 x}{\pi}$ độ. Nói gọn,
$$ 180^\circ = \pi \text{ radian}, \qquad 1 \text{ radian} = \frac{180^\circ}{\pi} \approx 57.30^\circ . $$
:::

::: proof
Với $0 < a \le 360$, theo @prop:rad-arc-degrees với $r = 1$, cung trên đường tròn đơn vị có độ dài $\frac{\pi a}{180}$. Mỗi vòng quay trọn thêm vào cộng $360^\circ$ và $2\pi$ vào hai số đo, và $2\pi = \frac{\pi \cdot 360}{180}$. Một phép quay theo chiều kim đồng hồ đổi dấu cả hai số đo. Vậy quy tắc đúng với mọi góc. Quy tắc thứ hai là quy tắc thứ nhất giải theo $a$.
:::

Để đổi độ sang radian, hãy nhân với $\frac{\pi}{180}$. Để đổi radian sang độ, hãy nhân với $\frac{180}{\pi}$. Các góc của Chương 2 có số đo radian ngắn gọn, như trong bảng và trong @fig:rad-special.

| Độ | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $180^\circ$ | $270^\circ$ | $360^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Radian | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\frac{2\pi}{3}$ | $\frac{3\pi}{4}$ | $\frac{5\pi}{6}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |

::: figure fig:rad-special {fig=s19-rad-special width=0.55}
Các điểm của đường tròn đơn vị ứng với các bội của $\frac{\pi}{6}$ và của $\frac{\pi}{4}$, được ghi bằng số đo radian của chúng.
:::

Sẽ dễ hơn nếu bạn nghĩ $\pi$ là nửa vòng quay. Khi đó $\frac{\pi}{2}$ là một phần tư vòng, $\frac{\pi}{3}$ là một phần ba của nửa vòng, và $\frac{5\pi}{6}$ là năm phần sáu của nửa vòng.

::: example ex:rad-convert (Đổi đơn vị)
(a) $210^\circ = 210 \cdot \frac{\pi}{180} = \frac{7\pi}{6}$. (b) $-45^\circ = -\frac{\pi}{4}$. (c) $\frac{5\pi}{3} = \frac{5\pi}{3} \cdot \frac{180^\circ}{\pi} = 300^\circ$. (d) $2.5 = 2.5 \cdot \frac{180^\circ}{\pi} \approx 143.24^\circ$. (e) $1^\circ = \frac{\pi}{180} \approx 0.01745$.
:::

Từ nay, ta viết số đo radian không kèm đơn vị. Góc $\frac{\pi}{2}$ là góc $\frac{\pi}{2}$ radian, và $\sin 2$ là sin của góc 2 radian. Một góc tính bằng độ luôn có ký hiệu $^\circ$. Vậy $\sin 30^\circ = \frac12$, nhưng $\sin 30$ là sin của góc 30 radian, xấp xỉ $-0.988$.

Hai góc có cùng cạnh cuối khi chúng hơn kém nhau một số nguyên vòng quay trọn. Tính bằng radian, đó là một bội của $2\pi$. Chẳng hạn, $\frac{13\pi}{6} = \frac{\pi}{6} + 2\pi$, nên $\frac{13\pi}{6}$ và $\frac{\pi}{6}$ là hai góc cùng cạnh cuối.

::: example ex:rad-coterminal (Góc 10)
Cạnh cuối của góc 10 nằm ở đâu? Ta có $\frac{10}{2\pi} \approx 1.59$, nên góc này là một vòng quay trọn cộng thêm $10 - 2\pi \approx 3.717$. Số này lớn hơn $\pi \approx 3.142$ và nhỏ hơn $\frac{3\pi}{2} \approx 4.712$. Vậy cạnh cuối nằm trong góc phần tư thứ ba. Tính bằng độ, $10 \approx 572.96^\circ$, cùng cạnh cuối với khoảng $212.96^\circ$.
:::

::: pitfall pit:rad-mode (Chế độ của máy tính)
Máy tính có chế độ độ và chế độ radian, thường được hiển thị là DEG và RAD. Ở sai chế độ, máy cho đáp số sai mà không có cảnh báo nào. Hãy kiểm tra chế độ bằng một giá trị bạn đã biết. Ở chế độ độ, $\sin 90 = 1$. Ở chế độ radian, $\sin 90 \approx 0.894$ và $\sin\frac{\pi}{2} = 1$.
:::

::: check chk:rad-radian
1. Đổi sang radian: $40^\circ$, $225^\circ$, $-120^\circ$, $720^\circ$.
2. Đổi sang độ: $\frac{3\pi}{4}$, $\frac{7\pi}{6}$, $-\frac{\pi}{12}$, $3$.
3. Góc $5$ nằm trong góc phần tư nào? Còn góc $-2$?
:::
