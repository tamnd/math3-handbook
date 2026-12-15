---
title: "Khoảng cách và hình"
source: content/S10-integers-and-rational-numbers/11-coordinate-plane/04-distances-and-shapes.md
source_hash: "c34e382f"
translator: agent
reviewed_by: ""
---

Trên bản đồ thị trấn, công viên ở $(-3, 2)$ và trường học ở $(3, 2)$. Cả hai đều cách tòa thị chính 2 cột mốc về phía bắc, trên cùng một con phố chạy từ đông sang tây. Đi bộ từ công viên tới trường học dọc theo con phố đó thì xa bao nhiêu? Công viên cách con đường bắc nam 3 cột mốc về phía tây, và trường học cách con đường đó 3 cột mốc về phía đông. Vậy quãng đường đi bộ là $3 + 3 = 6$ cột mốc, tức là 600 mét. Chương 4 đã cho một quy tắc về khoảng cách như vậy trên trục số: [[distance-between-numbers|khoảng cách giữa hai số]] $a$ và $c$ là $|a - c|$. Quy tắc này cũng đúng trong mặt phẳng, dọc theo một đường nằm ngang hoặc thẳng đứng.

::: proposition prop:quad-distance (Khoảng cách dọc theo một đường lưới)
1. Hai điểm $(a, b)$ và $(c, b)$ có cùng tọa độ thứ hai nằm trên một đường nằm ngang. Khoảng cách giữa chúng là $|a - c|$.
2. Hai điểm $(a, b)$ và $(a, d)$ có cùng tọa độ thứ nhất nằm trên một đường thẳng đứng. Khoảng cách giữa chúng là $|b - d|$.
:::

::: proof
Đường nằm ngang đi qua hai điểm ở độ cao $b$. Dời đường này xuống $b$ đơn vị, hoặc lên nếu $b$ là số âm, để nó nằm trên trục $x$. Hai điểm dời tới các số $a$ và $c$ trên trục $x$, và khoảng cách giữa chúng không thay đổi. Trên trục $x$, vốn là một trục số, khoảng cách giữa $a$ và $c$ là $|a - c|$ theo Chương 4. Với đường thẳng đứng, ta dời nó theo chiều ngang tới trục $y$ theo cách tương tự. Các điểm đi tới $b$ và $d$, nên khoảng cách là $|b - d|$.
:::

Thứ tự của hai điểm không quan trọng, vì $|a - c| = |c - a|$. Giá trị tuyệt đối làm cho khoảng cách là số dương, kể cả khi điểm thứ nhất nằm bên phải điểm thứ hai.

::: example ex:quad-distance (Khoảng cách dọc theo các đường lưới)
1. Từ $(-3, 2)$ đến $(3, 2)$: các tọa độ thứ hai bằng nhau, nên khoảng cách là $|-3 - 3| = |-6| = 6$.
2. Từ $(4, -5)$ đến $(4, 1)$: các tọa độ thứ nhất bằng nhau, nên khoảng cách là $|-5 - 1| = |-6| = 6$.
3. Từ $(-7, 0)$ đến $(-2, 0)$: khoảng cách là $|-7 - (-2)| = |-5| = 5$.
4. Từ $(1.5, -2)$ đến $(1.5, -4.5)$: khoảng cách là $|-2 - (-4.5)| = |2.5| = 2.5$.
:::

::: example ex:quad-distance-non (Một ví dụ sai)
Ben tính khoảng cách từ $(-3, 2)$ đến $(3, 2)$ là $3 - 3 = 0$. Bạn ấy bỏ mất dấu âm của $-3$. Khoảng cách bằng 0 có nghĩa là hai điểm trùng nhau, nhưng chúng nằm ở hai phía của trục $y$. Hiệu của các tọa độ thứ nhất là $-3 - 3 = -6$, và khoảng cách là giá trị tuyệt đối của nó, 6.
:::

Quy tắc này chỉ dành cho hai điểm nằm trên cùng một đường nằm ngang hoặc cùng một đường thẳng đứng. Các điểm $(0, 0)$ và $(3, 4)$ không nằm trên đường nào như vậy, và khoảng cách của chúng không phải là $|0 - 3|$ hay $|0 - 4|$. Khoảng cách của chúng là 5, nhưng quy tắc để tính nó đến cùng với định lý Pythagoras ở S12.

## Hình chữ nhật trên mặt phẳng

Một hình chữ nhật có các cạnh nằm dọc theo các đường lưới có bốn đỉnh tại bốn điểm như $(-3, -2)$, $(4, -2)$, $(4, 1)$ và $(-3, 1)$. @fig:quad-rectangle cho thấy hình chữ nhật đó. Các cạnh của nó đi từ góc phần tư này sang góc phần tư khác, nhưng quy tắc khoảng cách vẫn cho độ dài của chúng.

::: figure fig:quad-rectangle {fig=s10-quad-rectangle width=0.7}
Hình chữ nhật có các đỉnh $(-3, -2)$, $(4, -2)$, $(4, 1)$ và $(-3, 1)$. Cạnh dưới có độ dài $|-3 - 4| = 7$ và cạnh bên phải có độ dài $|-2 - 1| = 3$.
:::

::: example ex:quad-method-rectangle (Diện tích và chu vi từng bước)
Tìm diện tích và chu vi của hình chữ nhật có các đỉnh $(-3, -2)$, $(4, -2)$, $(4, 1)$ và $(-3, 1)$.

Bước 1. Lấy cạnh dưới, từ $(-3, -2)$ đến $(4, -2)$. Các tọa độ thứ hai bằng nhau, nên cạnh này nằm ngang. Độ dài của nó là $|-3 - 4| = 7$ đơn vị.

Bước 2. Lấy cạnh bên phải, từ $(4, -2)$ đến $(4, 1)$. Các tọa độ thứ nhất bằng nhau, nên cạnh này thẳng đứng. Độ dài của nó là $|-2 - 1| = 3$ đơn vị.

Bước 3. Diện tích là $7 \times 3 = 21$ đơn vị vuông. Kiểm tra bằng cách đếm: hình chữ nhật phủ 7 cột và 3 hàng ô vuông đơn vị.

Bước 4. Chu vi là $2 \times (7 + 3) = 20$ đơn vị.
:::

## Đồ thị dưới 0

Mặt phẳng cũng cho thấy một số đo thay đổi như thế nào. Một trạm khí tượng đo nhiệt độ cứ 3 giờ một lần trong một ngày mùa đông. Lúc 0 giờ, tức là nửa đêm, nhiệt độ là $-4$ °C. Lúc 3 giờ là $-6$ °C, lúc 6 giờ là $-5$ °C và lúc 9 giờ là $-1$ °C. Lúc 12 giờ là 3 °C, lúc 15 giờ là 4 °C, lúc 18 giờ là 1 °C và lúc 21 giờ là $-2$ °C. Mỗi lần đo cho một điểm: thời gian theo chiều ngang, nhiệt độ theo chiều dọc. Vậy điểm thứ nhất là $(0, -4)$ và điểm thứ hai là $(3, -6)$. @fig:quad-temperature cho thấy tám điểm, được nối bằng các đoạn thẳng.

::: figure fig:quad-temperature {fig=s10-quad-temperature width=0.85}
Nhiệt độ trong một ngày mùa đông, đo cứ 3 giờ một lần. Thời gian tính bằng giờ theo chiều ngang và nhiệt độ tính bằng °C theo chiều dọc. Các điểm phía dưới trục thời gian là các thời điểm nhiệt độ dưới 0.
:::

Đồ thị chỉ dùng góc phần tư I, góc phần tư IV và các trục, vì thời gian không bao giờ âm. Điểm thấp nhất, $(3, -6)$, cho thấy lần đo lạnh nhất. Giữa 9 giờ và 12 giờ, đường gấp khúc cắt trục thời gian: nhiệt độ tăng qua 0. Mức tăng từ 3 giờ đến 15 giờ là $4 - (-6) = 10$ độ.

::: pitfall pit:quad-scale (Hãy đọc thang chia của mỗi trục)
Trên đồ thị nhiệt độ, một đơn vị theo chiều ngang là 3 giờ, nhưng một đơn vị theo chiều dọc là 1 độ. Hai trục của một đồ thị có thể có thang chia khác nhau. Luôn đọc các số trên các trục trước khi đọc một điểm. Trên mặt phẳng của ba mục đầu, cả hai trục có cùng một đơn vị, để có thể so sánh khoảng cách theo chiều ngang và theo chiều dọc.
:::

::: check chk:quad-distances-and-shapes
1. Tìm khoảng cách từ $(-6, 3)$ đến $(2, 3)$, và từ $(-1, -8)$ đến $(-1, -2)$.
2. Một hình chữ nhật có các đỉnh $(-2, -1)$, $(3, -1)$, $(3, 4)$ và $(-2, 4)$. Tìm diện tích và chu vi của nó.
3. Trên đồ thị nhiệt độ, vào những thời điểm đo nào thì nhiệt độ dưới 0?
4. Quy tắc của mục này có cho khoảng cách từ $(1, 1)$ đến $(2, 3)$ được không? Giải thích vì sao.
:::
