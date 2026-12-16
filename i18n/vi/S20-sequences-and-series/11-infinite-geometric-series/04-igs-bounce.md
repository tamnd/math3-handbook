---
title: "Quả bóng nảy và các liều thuốc lặp lại"
source: content/S20-sequences-and-series/11-infinite-geometric-series/04-igs-bounce.md
source_hash: "91ce5381"
translator: agent
reviewed_by: ""
---

Ở Chương 4, một quả bóng rơi từ độ cao 2 m, và sau mỗi lần nảy, nó lên tới $\frac34$ độ cao mà nó đã rơi xuống. Trong mô hình, nó nảy mãi mãi. Nó có đi một quãng đường vô tận không? Nó có nảy trong một thời gian vô tận không?

## Quãng đường của quả bóng

::: example ex:igs-ball (14 mét)
Quả bóng rơi 2 m. Rồi nó lên 1,5 m và rơi 1,5 m, lên 1,125 m và rơi 1,125 m, và cứ thế. Mỗi độ cao sau lần rơi đầu tiên được tính hai lần. Các độ cao $1.5, 1.125, \dots$ tạo thành một chuỗi cấp số nhân với $a = 1.5$ và $r = \frac34$, nên tổng quãng đường là (@fig:igs-bounce)
$$ 2 + 2\left(1.5 + 1.125 + \dots\right) = 2 + 2 \cdot \frac{1.5}{1 - \frac34} = 2 + 2 \cdot 6 = 14 \text{ m}. $$
:::

::: figure fig:igs-bounce {fig=s20-igs-bounce width=0.95}
Độ cao của quả bóng theo thời gian, với tám lần nảy đầu tiên. Mỗi vòng cung cao bằng $\frac34$ vòng cung trước đó và dài khoảng $0.87$ lần vòng cung trước đó. Quả bóng đi tổng cộng 14 m, và các lần nảy kết thúc sau khoảng $8.9$ s.
:::

Lần rơi đầu tiên không được tính hai lần, nên đừng đặt $a = 2$ vào công thức cho cả quãng đường. Một cách an toàn là viết vài quãng đường đầu tiên, $2 + 1.5 + 1.5 + 1.125 + 1.125 + \dots$, và tìm chuỗi cấp số nhân trong đó.

## Thời gian của các lần nảy

Theo vật lý, một quả bóng rơi $h$ mét từ trạng thái đứng yên cần $\sqrt{2h/g}$ giây, với $g \approx 9.8$ m/s², nếu ta bỏ qua không khí. Nó cần cùng thời gian đó để lên cao $h$ mét sau một lần nảy. Các độ cao giảm theo hệ số $\frac34$, nên các thời gian giảm theo hệ số $q = \sqrt{3/4} \approx 0.866$.

::: example ex:igs-ball-time (Các lần nảy kết thúc)
Lần rơi đầu tiên mất $t_0 = \sqrt{4/9.8} \approx 0.639$ s. Mỗi lần nảy sau đó mất gấp đôi thời gian của một lần rơi, và các lần nảy mất $2t_0q$, $2t_0q^2$, và cứ thế. Tổng thời gian là
$$ t_0 + 2t_0\left(q + q^2 + \dots\right) = t_0\left(1 + \frac{2q}{1 - q}\right) \approx 0.639 \cdot 13.93 \approx 8.9 \text{ s}. $$
:::

Vậy trong mô hình, quả bóng nảy vô số lần trong chưa tới 9 s, rồi nằm yên. Công bội $q \approx 0.866$ gần với 1, nên chuỗi các thời gian cộng lại chậm, nhưng nó có tổng vì $q < 1$. Một quả bóng thật dừng lại sớm hơn, vì mô hình không còn đúng với các lần nảy rất nhỏ.

## Các liều thuốc lặp lại

Một loại thuốc rời khỏi cơ thể một cách chậm chạp. Giả sử một bệnh nhân uống 80 mg mỗi sáng, và trong một ngày, cơ thể loại bỏ một nửa lượng thuốc có trong nó. Sau liều thứ nhất, có 80 mg. Sau liều thứ hai, có $40 + 80 = 120$ mg, sau liều thứ ba có $60 + 80 = 140$ mg, và cứ thế (@fig:igs-dose).

::: figure fig:igs-dose {fig=s20-igs-dose width=0.95}
Khối lượng thuốc trong cơ thể trong mười ngày, với 80 mg mỗi sáng và một nửa được loại bỏ trong một ngày. Mỗi bước nhảy là một liều. Các đỉnh $80, 120, 140, \dots$ tiến tới đường nét đứt tại 160 mg, và các điểm thấp ngay trước mỗi liều tiến tới 80 mg.
:::

Ngay sau liều của ngày $n$, cơ thể chứa liều mới, một nửa của liều trước, một phần tư của liều trước nữa, và cứ thế lùi lại tới liều đầu tiên. Vậy cơ thể chứa $80\left(1 + \frac12 + \dots + \frac{1}{2^{n-1}}\right)$ mg. Đây là các tổng riêng của một chuỗi cấp số nhân có tổng $\frac{80}{1 - \frac12} = 160$.

::: proposition prop:igs-dose (Mức của các liều lặp lại)
Một liều $D$ được dùng sau những khoảng thời gian bằng nhau, và trong một khoảng, cơ thể giữ lại phần $f$ của lượng thuốc, với $0 < f < 1$. Khi đó, ngay sau liều thứ $n$, cơ thể chứa $D \cdot \frac{1 - f^n}{1 - f}$. Các lượng này tăng và nằm dưới $\frac{D}{1 - f}$, và chúng tới gần số đó bao nhiêu cũng được. Ngay trước mỗi liều, cơ thể chứa $f$ lần lượng thuốc ngay sau liều trước đó.
:::

::: proof
Ngay sau liều $n$, liều $n$ còn nguyên vẹn. Liều $n - 1$ đã được giữ trong một khoảng, nên còn lại $fD$ của nó, và liều $n - k$ đã được giữ trong $k$ khoảng, nên còn lại $f^kD$. Tổng là $D\left(1 + f + \dots + f^{n-1}\right) = D \cdot \frac{1 - f^n}{1 - f}$ theo @thm:gsm-sum. Vì $0 < f^n < 1$ và $f^n$ giảm khi $n$ tăng, các lượng này tăng và nằm dưới $\frac{D}{1 - f}$. Khoảng cách $\frac{Df^n}{1 - f}$ trở nên nhỏ hơn mọi số dương theo @thm:gsq-size.
:::

Chương 7 đã tìm ra cùng mức này theo một cách khác. Lượng thuốc sau mỗi liều tuân theo quy tắc $a_{n+1} = fa_n + D$, và giá trị cố định của nó là $p = \frac{D}{1 - f}$ (@prop:rcs-linear). Công thức truy hồi nhìn từng ngày một. Chuỗi nhìn từng liều và theo dõi liều đó qua các ngày.

::: example ex:igs-loading (Một liều đầu tiên lớn hơn)
Một bác sĩ muốn mức thuốc là 300 mg ngay sau mỗi liều, và cơ thể giữ lại $f = 0.4$ lượng thuốc trong một khoảng giữa hai liều. Liều phải là $D = 300(1 - 0.4) = 180$ mg. Với 180 mg ngay từ đầu, mức thuốc chỉ đạt tới 300 mg một cách chậm chạp: 180; 252; 280,8; .... Một liều đầu tiên 300 mg cho mức đó ngay lập tức: sau một khoảng, còn lại $0.4 \cdot 300 = 120$ mg, và $120 + 180 = 300$ mg một lần nữa.
:::

::: check chk:igs-bounce
1. Một quả bóng rơi từ độ cao 3 m và lên tới 60 % của mỗi lần rơi. Tìm tổng quãng đường.
2. Trong mô hình liều thuốc, 50 mg được uống sau mỗi 8 giờ, và 70 % lượng thuốc còn lại sau 8 giờ. Các lượng thuốc ngay sau mỗi liều tiến tới mức nào? Các lượng thuốc ngay trước mỗi liều tiến tới mức nào?
:::
