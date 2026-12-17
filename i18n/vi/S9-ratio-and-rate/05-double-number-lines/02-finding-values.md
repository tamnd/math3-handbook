---
title: "Tìm giá trị trên các trục"
source: content/S9-ratio-and-rate/05-double-number-lines/02-finding-values.md
source_hash: "7b440c65"
translator: agent
reviewed_by: ""
---

Một vòi nước chảy vào bể với tỉ suất đều: 12 L nước trong 8 phút. Trong 5 phút vòi chảy ra bao nhiêu nước? Số 5 không phải là ước của 8, nên lấy cặp (8 phút, 12 L) một số tự nhiên lần không bao giờ cho 5 phút. Một trục số kép cho bạn đi tới 5 phút bằng các bước nhỏ mà bạn tin được.

## Bốn bước đi

Bạn bắt đầu từ một cặp mà bạn biết và tạo ra các cặp mới. Mỗi bước đi làm cùng một việc trên cả hai trục, và @prop:dnl-same-ratio cho bạn biết cặp mới nằm trên cùng trục số kép đó.

- Nhân. Đi xa gấp 2, gấp 3 lần hay hơn nữa trên cả hai trục. Từ 8 phút và 12 L bạn được 16 phút và 24 L.
- Chia đôi, hay chia cho một số khác. Đi xa bằng một nửa trên cả hai trục. Từ 8 phút và 12 L bạn được 4 phút và 6 L.
- Rút về một. Chia cả hai giá trị cho giá trị trên trục trên. Từ 8 phút và 12 L bạn được 1 phút và $12 \div 8 = 1.5$ L.
- Cộng các phần. Đặt hai cặp đã biết nối tiếp nhau. Từ 4 phút và 6 L và từ 1 phút và 1.5 L bạn được 5 phút và 7.5 L.

@fig:dnl-strategies cho thấy ba bước đi trả lời câu hỏi về vòi nước.

::: figure fig:dnl-strategies {fig=s9-dnl-strategies width=1}
Ba bước đi trên một trục số kép của phút và lít. Trên cùng: chia đôi 8 phút và 12 L để được 4 phút và 6 L. Ở giữa: chia cho 8 để được 1 phút và 1.5 L. Dưới cùng: cộng các cặp cho 4 phút và cho 1 phút để được 5 phút và 7.5 L.
:::

Vậy vòi nước chảy ra 7.5 L trong 5 phút. Bạn có thể đến cùng đáp số đó theo những cách khác. Cặp cho 1 phút là 1 phút và 1.5 L, và 5 phút là 5 bản sao của cặp đó, nên chúng cho $5 \times 1.5 = 7.5$ L. Hai cách đi đến cùng một đáp số là một cách kiểm tra tốt.

Bước đi “cộng các phần” cần một lý do, vì nó không phải là một phép nhân. Mệnh đề dưới đây cho lý do đó.

::: proposition prop:dnl-add (Cộng hai cặp)
Hai cặp $x_1$ trên $y_1$ và $x_2$ trên $y_2$ nằm trên cùng một trục số kép. Khi đó cặp $x_1 + x_2$ trên $y_1 + y_2$ cũng nằm trên trục đó. Cặp $x_1 - x_2$ trên $y_1 - y_2$ cũng vậy khi $x_1$ lớn hơn $x_2$.
:::

::: proof
Gọi cặp đã biết của trục là $a$ trên $b$, và đặt $k = \tfrac{b}{a}$. Theo @prop:dnl-same-ratio, $y_1 = k \times x_1$ và $y_2 = k \times x_2$. Cộng hai đẳng thức: $y_1 + y_2 = k \times x_1 + k \times x_2 = k \times (x_1 + x_2)$. Đây là quy tắc của @prop:dnl-same-ratio cho giá trị trên trục trên $x_1 + x_2$, nên cặp của nó trên trục dưới là $y_1 + y_2$. Trừ hai đẳng thức thay vì cộng chúng, ta được khẳng định thứ hai.
:::

Chứng minh dùng tính chất phân phối: $k \times x_1 + k \times x_2 = k \times (x_1 + x_2)$. Trên hình, đặt một bước $x_1$ và một bước $x_2$ nối tiếp nhau trên trục trên. Chúng nằm trên một bước $y_1$ và một bước $y_2$ trên trục dưới.

## Các giá trị nằm giữa hai vạch

Một chiếc ô tô dùng nhiên liệu với tỉ suất đều: 6 L cho mỗi 100 km. Xe dùng bao nhiêu nhiên liệu cho một chuyến đi 250 km? @fig:dnl-part-step cho thấy trục số kép.

::: figure fig:dnl-part-step {fig=s9-dnl-part-step width=1}
Một chiếc ô tô dùng 6 L nhiên liệu cho mỗi 100 km. Các vạch cách nhau những bước 100 km và 6 L. Chuyến đi 250 km nằm giữa 200 km và 300 km, nên nhiên liệu của nó nằm giữa 12 L và 18 L.
:::

Giá trị 250 km nằm chính giữa hai vạch 200 km và 300 km. Trục dưới cũng có các bước bằng nhau, nên nhiên liệu nằm chính giữa 12 L và 18 L, tức là 15 L. Theo ngôn ngữ của bốn bước đi: 200 km là 2 bước, nên chúng dùng 12 L. 50 km là nửa bước, nên chúng dùng 3 L. Cộng các phần: $12 + 3 = 15$ L.

::: example ex:dnl-pencils (Bút chì trong hộp)
Một hộp 4 bút chì có giá 10. 6 bút chì có giá bao nhiêu? 14 bút chì có giá bao nhiêu?

Nếu bạn rút về một, giá của 1 bút chì là $10 \div 4$, mà số này không phải là số tự nhiên. Vậy hãy rút về hai thay vì về một: chia đôi cặp đã biết để được 2 bút chì giá 5. Sáu bút chì là 4 bút chì và 2 bút chì, nên chúng có giá $10 + 5 = 15$. Mười bốn bút chì là 7 bước 2 bút chì, nên chúng có giá $7 \times 5 = 35$. Kiểm tra bằng một đường khác: 14 bút chì là $3 \times 4 + 2$ bút chì, nên chúng có giá $3 \times 10 + 5 = 35$.
:::

::: example ex:dnl-flour (Bột làm bánh mì)
Một người thợ làm bánh dùng 750 g bột cho 2 ổ bánh mì. Cô ấy dùng bao nhiêu bột cho 5 ổ bánh? Cô ấy làm được bao nhiêu ổ bánh từ 6 kg bột?

Vẽ số ổ bánh trên trục trên và số gam trên trục dưới, và đánh dấu 2 trên 750. Chia đôi để được 1 ổ bánh trên 375 g. Khi đó 5 ổ bánh là 2 ổ, 2 ổ và 1 ổ, nên chúng dùng $750 + 750 + 375 = 1875$ g. Với câu hỏi thứ hai, viết 6 kg thành 6000 g, để cả hai giá trị trên trục dưới có cùng một đơn vị. Đếm số bước 750 g trong 6000 g: $6000 \div 750 = 8$ bước. Mỗi bước là 2 ổ bánh trên trục trên, nên 6 kg bột cho $8 \times 2 = 16$ ổ bánh.
:::

Câu hỏi thứ hai của @ex:dnl-flour đi từ trục dưới lên trục trên. Một trục số kép dùng được theo cả hai chiều. Bạn có thể bắt đầu từ một giá trị trên trục nào cũng được.

::: pitfall pit:dnl-add-same (Đừng cộng cùng một số vào cả hai trục)
Vòi nước chảy ra 12 L trong 8 phút. Leo nói: “10 phút nhiều hơn 8 phút là 2 phút, nên vòi chảy ra $12 + 2 = 14$ L.” Điều này sai. Một bước 2 phút trên trục trên không đi với một bước 2 L trên trục dưới. Nó đi với một bước $2 \times 1.5 = 3$ L, nên vòi chảy ra $12 + 3 = 15$ L trong 10 phút. Hai trục có thang đo khác nhau. Một bước đi trên trục trên đi với một bước đi theo cùng thừa số trên trục dưới, chứ không theo cùng một lượng.
:::

::: check chk:dnl-finding
1. Một máy in in được 45 trang trong 3 phút. Hãy dùng một trục số kép để tìm số trang trong 1 phút, trong 4 phút và trong 7 phút.
2. 8 m dây thừng có khối lượng 2 kg. Hãy tìm khối lượng của 12 m dây thừng bằng cách cộng các phần.
3. Một cái cây lớn thêm 6 cm trong 4 tuần với tỉ suất đều. Leo nói rằng trong 6 tuần cây lớn thêm 8 cm. Hãy tìm độ dài đúng và nói Leo đã làm sai ở đâu.
:::
