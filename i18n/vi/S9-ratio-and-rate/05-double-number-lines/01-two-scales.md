---
title: "Hai thang đo trên một hình"
source: content/S9-ratio-and-rate/05-double-number-lines/01-two-scales.md
source_hash: "23a11c5d"
translator: agent
reviewed_by: ""
---

Một người đi xe đạp đạp xe với nhịp đều. Cô ấy đi 10 km trong mỗi 2 giờ. Một bảng tỉ số liệt kê các cặp: 2 h và 10 km, 4 h và 20 km, 6 h và 30 km. Một trục số kép cho thấy cùng các cặp đó dưới dạng các vạch trên hai trục, trục này dưới trục kia.

## Hai trục với 0 dưới 0

::: definition def:dnl-double-number-line (Trục số kép) {lean="none: the name of a picture; the proposition of this section states the fact about the numbers"}
Một **trục số kép** là một hình vẽ của hai đại lượng theo một tỉ số. Nó có hai trục số song song, mỗi trục cho một đại lượng, với 0 trên trục trên nằm ngay trên 0 của trục dưới. Mỗi vạch trên trục trên nằm ngay trên vạch của giá trị tương ứng trên trục dưới. Mỗi trục có thang đo riêng, và trên mỗi trục các vạch được đặt cách nhau tỉ lệ với giá trị của chúng.
:::

Câu cuối là quy tắc làm cho hình vẽ dùng được. Trên trục trên của người đi xe đạp, 4 h cách 0 xa gấp đôi 2 h. Vậy trên trục dưới, 20 km phải cách 0 xa gấp đôi 10 km. Hình (a) của @fig:dnl-uneven giữ quy tắc này. Hình (b) phá vỡ nó.

::: figure fig:dnl-uneven {fig=s9-dnl-uneven width=1}
(a) Một trục số kép cho 10 km trong mỗi 2 giờ. Mỗi bước 2 h trên trục trên nằm trên một bước 10 km trên trục dưới, và 4 h nằm trên 20 km. (b) Cùng các số đó được vẽ sai. Số 0 của ki-lô-mét không nằm dưới số 0 của giờ, và các bước không bằng nhau, nên hình vẽ không cho thấy tỉ số nào.
:::

Trong hình (b), số 10 nằm hơi lệch sang phải của 2, và số 20 nằm lệch sang trái của 4. Không có gì trong hình cho bạn biết 4 giờ đi với 20 km. Một người đọc thẳng xuống từ 4 h sẽ thấy một số nằm giữa 20 và 30, và số đó sai. Một trục số kép phải được vẽ cẩn thận, nếu không nó cho các đáp số sai.

## Cách vẽ một trục số kép

@fig:dnl-build cho thấy ba bước cho một câu chuyện: 6 m vải có giá 9.

::: figure fig:dnl-build {fig=s9-dnl-build width=1}
Ba bước vẽ một trục số kép cho 6 m vải có giá 9. (1) Vẽ hai trục và đặt 0 dưới 0. (2) Đánh dấu cặp mà bạn biết: 6 m trên 9. (3) Chia đoạn từ 0 đến 6 m thành các bước bằng nhau, và chia đoạn từ 0 đến 9 tại cùng các chỗ đó.
:::

1. Vẽ hai trục dài bằng nhau, trục này dưới trục kia. Viết tên của mỗi đại lượng ở đầu bên trái của trục của nó. Đặt 0 ở đầu bên trái của cả hai trục.
2. Đánh dấu cặp mà bạn biết. Ở đây 6 m đi với giá tiền 9, nên đặt 6 trên trục trên và 9 trên trục dưới, tại cùng một chỗ.
3. Chia đoạn từ 0 đến cặp đã biết thành các bước bằng nhau. Mỗi vạch bạn vẽ nằm trên cả hai trục. Trong @fig:dnl-build có 3 bước bằng nhau, nên mỗi bước là $6 \div 3 = 2$ m trên trục trên và $9 \div 3 = 3$ trên trục dưới.

Sau bước 3 bạn đọc được các cặp mới: 2 m có giá 3 và 4 m có giá 6. Bạn chọn 3 bước vì 6 và 9 đều là bội của 3. Với 2 bước bằng nhau, giá tiền dưới 3 m là một nửa của 9, mà số này không phải là số tự nhiên. Vậy 3 bước hợp với câu chuyện này hơn.

::: example ex:dnl-juice (Nước cam)
Mười quả cam cho 750 mL nước ép. Hãy vẽ một trục số kép, và tìm lượng nước ép từ 2, 4 và 6 quả cam.

Đặt 0 dưới 0. Đánh dấu 10 quả cam trên 750 mL. Chia đoạn đó thành 5 bước bằng nhau, vì 10 là 5 bước 2 quả cam. Một bước trên trục dưới là $750 \div 5 = 150$ mL. Vậy 2 quả cam cho 150 mL, 4 quả cam cho 300 mL và 6 quả cam cho 450 mL. Kiểm tra: $6 \times 75 = 450$, và $10 \times 75 = 750$, nên mỗi quả cam cho 75 mL trong cả hai cặp.
:::

## Vì sao các cặp theo một tỉ số

@fig:dnl-steps cho thấy số gạo ở phần mở đầu chương trên một trục số kép dài hơn. Bước từ 0 đến 3 kg trên trục trên đi với bước từ 0 đến 8 trên trục dưới.

::: figure fig:dnl-steps {fig=s9-dnl-steps width=1}
Các bước bằng nhau trên cả hai trục. Mỗi bước 3 kg trên trục trên nằm trên một bước 8 trên trục dưới, nên 6 kg nằm trên 16 và 9 kg nằm trên 24. Nửa bước là 1.5 kg trên 4.
:::

Mỗi bước nhảy 3 kg trên trục trên ứng với một bước nhảy 8 trên trục dưới. Sau 2 bước nhảy bạn ở 6 kg và 16. Sau 3 bước nhảy bạn ở 9 kg và 24. Nửa bước nhảy là 1.5 kg và 4. Mọi cặp bạn đọc được đều gồm các bước nhảy trọn và các nửa bước nhảy, nên mọi cặp đều theo tỉ số $3 : 8$.

::: proposition prop:dnl-same-ratio (Các cặp của một trục số kép)
Trên một trục số kép, cặp đã biết là $a$ trên $b$, với $a$ và $b$ lớn hơn 0. Khi đó mọi cặp $x$ trên $y$ trên hình đều theo cùng tỉ số $a : b$: $y = \tfrac{b}{a} \times x$.
:::

::: proof
Gọi độ dài từ 0 đến $a$ trên trục trên là $L$, để $a$ nằm ở vị trí $L$. Các vạch trên trục trên được đặt cách nhau tỉ lệ với giá trị của chúng, nên giá trị $x$ nằm ở vị trí $\tfrac{x}{a} \times L$. Trên trục dưới giá trị $b$ nằm ở cùng vị trí $L$, nên giá trị $y$ nằm ở vị trí $\tfrac{y}{b} \times L$. Một cặp là hai giá trị ở cùng một vị trí, nên $\tfrac{x}{a} \times L = \tfrac{y}{b} \times L$. Chia cả hai vế cho $L$, ta được $\tfrac{x}{a} = \tfrac{y}{b}$. Rồi nhân cả hai vế với $b$, ta được $y = \tfrac{b}{a} \times x$. Số $\tfrac{x}{a}$ là số bản sao của cặp đã biết mà ta cần để được $x$, và cùng số bản sao đó của $b$ cho $y$.
:::

Chứng minh dùng cả hai quy tắc của định nghĩa: 0 dưới 0, và các vạch được đặt cách nhau tỉ lệ với giá trị. Nếu một quy tắc không được giữ, như trong hình (b) của @fig:dnl-uneven, thì chứng minh không còn đúng và các cặp không theo một tỉ số.

Số $\tfrac{b}{a}$ là lượng trên trục dưới ứng với 1 đơn vị trên trục trên. Với người đi xe đạp của @fig:dnl-uneven, số đó là $\tfrac{10}{2} = 5$, nên cô ấy đi 5 km trong mỗi giờ. Trên hình, đó là giá trị nằm dưới vạch ở 1 trên trục trên.

::: pitfall pit:dnl-not-zero (Một trục số kép bắt đầu ở 0 trên cả hai trục)
Mai vẽ một trục số kép cho một chiếc taxi. Giá cước là 5 khi lên xe, rồi 2 cho mỗi ki-lô-mét. Mai đặt 0 km trên 0 và 4 km trên 13. Rồi Mai đọc ra 8 km trên 26. Giá cước thật cho 8 km là $5 + 8 \times 2 = 21$. Hình vẽ của Mai sai vì 0 km không có giá 0: giá cước cho 0 km là 5. Giá cước và quãng đường không theo một tỉ số, nên không có trục số kép nào hợp với chúng. Trước khi vẽ một trục số kép, hãy hỏi: 0 của đại lượng thứ nhất có đi với 0 của đại lượng thứ hai không, và gấp đôi đại lượng thứ nhất có đi với gấp đôi đại lượng thứ hai không?
:::

::: check chk:dnl-two-scales
1. Một công thức nấu ăn dùng 4 cốc sữa cho mỗi 6 quả trứng. Hãy vẽ một trục số kép với 0, 2 và 4 cốc trên trục trên. Những số trứng nào nằm dưới các vạch?
2. Leo vẽ 0 km trên 0 phút, 5 km trên 20 phút và 10 km trên 30 phút cho một người đi bộ với nhịp đều. Hình vẽ sai ở đâu?
3. Một vòi nước chảy ra 18 L trong 3 phút. Hãy dùng một trục số kép để tìm lượng nước trong 1 phút.
:::
