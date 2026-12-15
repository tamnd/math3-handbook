---
title: "Đổi đơn vị"
source: content/S9-ratio-and-rate/05-double-number-lines/03-converting-units.md
source_hash: "86e8edbc"
translator: agent
reviewed_by: ""
---

Một biển báo trên đường cho biết thị trấn tiếp theo cách 2.4 km. Đó là bao nhiêu mét? Một người chạy hoàn thành một cuộc đua trong 2.4 giờ. Đó có phải là 2 giờ 40 phút không? Một trục số kép trả lời cả hai câu hỏi, vì hai đơn vị của cùng một đại lượng theo một tỉ số cố định.

## Hệ số đổi đơn vị

1 km có 1000 m. Vậy một độ dài tính bằng mét và cùng độ dài đó tính bằng ki-lô-mét theo tỉ số $1000 : 1$, dù độ dài đó là bao nhiêu. @fig:dnl-km-m cho thấy hai đơn vị trên một trục số kép.

::: figure fig:dnl-km-m {fig=s9-dnl-km-m width=1}
Ki-lô-mét trên trục trên và mét trên trục dưới. Vạch ở 1 km nằm trên 1000 m. Cùng hình đó cho thấy 2.4 km là 2400 m và 650 m là 0.65 km.
:::

Mỗi cặp trên hình là một độ dài, được viết theo hai đơn vị. Cặp 1 km trên 1000 m cho thừa số giữa hai trục: số trên trục dưới gấp 1000 lần số trên trục trên. Vậy 2.4 km là $2.4 \times 1000 = 2400$ m, và 650 m là $650 \div 1000 = 0.65$ km.

::: definition def:dnl-conversion-factor (Hệ số đổi đơn vị) {lean="none: the name of a number in a computation; the proposition of this section states the fact"}
Hai đơn vị đo cùng một loại đại lượng, và 1 đơn vị thứ nhất bằng $f$ đơn vị thứ hai. Số $f$ là **hệ số đổi đơn vị** từ đơn vị thứ nhất sang đơn vị thứ hai.
:::

Hệ số đổi đơn vị từ ki-lô-mét sang mét là 1000. Hệ số đổi đơn vị từ giờ sang phút là 60. Hệ số đổi đơn vị từ mét sang ki-lô-mét là $\tfrac{1}{1000} = 0.001$, vì 1 m là 0.001 km.

::: proposition prop:dnl-convert (Đổi đơn vị bằng hệ số đổi đơn vị)
Hệ số đổi đơn vị từ đơn vị A sang đơn vị B là $f$. Khi đó một đại lượng $x$ đơn vị A là $f \times x$ đơn vị B. Một đại lượng $y$ đơn vị B là $y \div f$ đơn vị A. Hệ số đổi đơn vị từ B sang A là $\tfrac{1}{f}$.
:::

::: proof
Vẽ một trục số kép với đơn vị A trên trục trên và đơn vị B trên trục dưới. Một cặp trên đó là một đại lượng được đo theo hai đơn vị, nên 0 nằm trên 0, và 1 trên $f$ là cặp đã biết. Theo @prop:dnl-same-ratio với $a = 1$ và $b = f$, giá trị đi cặp với $x$ trên trục dưới là $\tfrac{f}{1} \times x = f \times x$. Với khẳng định thứ hai, giá trị $x$ đi cặp với $y$ có $y = f \times x$, nên $x = y \div f$. Nói riêng, $1$ đơn vị B là $1 \div f = \tfrac{1}{f}$ đơn vị A, và đó là hệ số đổi đơn vị từ B sang A.
:::

Một phép thử ngắn cho bạn biết phải nhân hay phải chia. Một đơn vị lớn chứa nhiều đơn vị nhỏ. Vậy một đại lượng tính theo đơn vị nhỏ có số lớn hơn. 2.4 km là 2400 m: con số lớn lên khi bạn đổi sang đơn vị nhỏ hơn. 650 m là 0.65 km: con số nhỏ đi khi bạn đổi sang đơn vị lớn hơn.

## Giờ và phút

Thời gian là đơn vị gây ra nhiều lỗi nhất, vì một giờ có 60 phút chứ không phải 100 phút. @fig:dnl-hours cho thấy giờ và phút trên một trục số kép.

::: figure fig:dnl-hours {fig=s9-dnl-hours width=1}
Giờ trên trục trên và phút trên trục dưới, với 1 h trên 60 phút. Một phần tư giờ, 0.25 h, nằm trên 15 phút. Thời gian 0.4 h nằm trên 24 phút, và 2.4 h nằm trên 144 phút.
:::

Người chạy mất 2.4 giờ. Hệ số đổi đơn vị từ giờ sang phút là 60, nên 2.4 h là $2.4 \times 60 = 144$ phút. Đó là 120 phút và thêm 24 phút, tức là 2 giờ 24 phút. Câu trả lời cho câu hỏi ở đầu mục này là không.

::: pitfall pit:dnl-decimal-hours (Các chữ số sau dấu chấm không phải là số phút)
Thời gian 2.4 h không phải là 2 giờ 40 phút. Chữ số 4 sau dấu chấm có nghĩa là 4 phần mười giờ, và một phần mười giờ là $60 \div 10 = 6$ phút. Vậy 0.4 h là $4 \times 6 = 24$ phút. Tương tự, 1.5 h là 1 giờ 30 phút, không phải 1 giờ 50 phút. Để kiểm tra một thời gian tính bằng giờ, hãy tìm số phút bằng hệ số 60.
:::

Chiều ngược lại cũng làm như vậy. Để viết 45 phút theo giờ, hãy chia cho hệ số: $45 \div 60 = 0.75$ h. Bạn cũng có thể đọc nó từ hình: 45 phút là 3 bước 15 phút, và mỗi bước là 0.25 h.

## Đơn vị của một tỉ suất

Một [[speed]] có hai đơn vị, một cho quãng đường và một cho thời gian. Một chiếc ô tô với vận tốc 36 km/h đi được 36 km trong mỗi giờ. Trong mỗi giây xe đi được bao nhiêu mét? Hãy đổi từng đơn vị một.

- 36 km là $36 \times 1000 = 36{,}000$ m.
- 1 h là $60 \times 60 = 3600$ s.
- Vậy xe đi được $36{,}000$ m trong 3600 s, tức là $36{,}000 \div 3600 = 10$ m trong mỗi giây.

Vậy 36 km/h là 10 m/s. @fig:dnl-speed cho thấy thêm các cặp của hai đơn vị.

::: figure fig:dnl-speed {fig=s9-dnl-speed width=1}
Vận tốc theo km/h trên trục trên và theo m/s trên trục dưới. 36 km/h nằm trên 10 m/s, và mỗi bước 18 km/h nằm trên một bước 5 m/s. Vậy 72 km/h là 20 m/s và 90 km/h là 25 m/s.
:::

Các bước cho thấy 18 km/h là 5 m/s. Mọi vận tốc theo km/h đều gấp $18 \div 5 = 3.6$ lần giá trị của nó theo m/s. Vậy hệ số đổi đơn vị từ m/s sang km/h là 3.6, và hệ số đổi đơn vị từ km/h sang m/s là $\tfrac{1}{3.6}$.

::: example ex:dnl-sprinter (Một vận động viên chạy nước rút)
Một vận động viên chạy nước rút chạy 100 m trong 10 s. Vận tốc của cô ấy theo km/h là bao nhiêu?

Vận tốc của cô ấy là $100 \div 10 = 10$ m/s. Hệ số đổi đơn vị từ m/s sang km/h là 3.6, nên vận tốc của cô ấy là $10 \times 3.6 = 36$ km/h. Kiểm tra bằng các đơn vị: trong 1 giờ cô ấy sẽ chạy được $10 \times 3600 = 36{,}000$ m, tức là 36 km.
:::

::: example ex:dnl-fabric (Giá cho mỗi mét)
Một cửa hàng bán vải với giá 6 cho mỗi mét. Mai cần 350 cm vải. Mai trả bao nhiêu?

Giá tiền tính theo mét, nên hãy viết độ dài theo mét. Hệ số đổi đơn vị từ xăng-ti-mét sang mét là $\tfrac{1}{100}$, nên 350 cm là $350 \div 100 = 3.5$ m. Mai trả $3.5 \times 6 = 21$.
:::

::: check chk:dnl-units
1. Hãy viết 3.75 km theo mét, và 420 m theo ki-lô-mét.
2. Hãy viết 0.2 h theo phút, và 50 phút theo giờ dưới dạng phân số.
3. Một đoàn tàu đi với vận tốc 30 m/s. Vận tốc của nó theo km/h là bao nhiêu?
4. Hệ số đổi đơn vị từ gam sang ki-lô-gam là bao nhiêu?
:::
