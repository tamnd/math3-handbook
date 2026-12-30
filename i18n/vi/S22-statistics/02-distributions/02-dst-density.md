---
title: "Biểu đồ tần số ghép nhóm theo thang mật độ"
source: content/S22-statistics/02-distributions/02-dst-density.md
source_hash: "aaad9829"
translator: agent
reviewed_by: ""
---

Từ tháng 5 đến tháng 9 năm 1973, một trạm ở New York đo lượng ozone trong không khí vào mỗi buổi chiều, tính theo phần tỉ (ppb). Ta có số đo của 116 ngày [@chambers1983]. Phần lớn số đo thấp, nhưng một vài số đo cao hơn nhiều. Vì vậy sẽ tự nhiên nếu ta nhóm chúng thành các lớp hẹp ở chỗ dữ liệu dày và các lớp rộng ở chỗ dữ liệu thưa. Bảng dùng các lớp 0 đến 20, 20 đến 40, 40 đến 60, 60 đến 100 và 100 đến 170.

| Ozone (ppb) | 0 đến 20 | 20 đến 40 | 40 đến 60 | 60 đến 100 | 100 đến 170 |
| --- | --- | --- | --- | --- | --- |
| Tần số | 33 | 37 | 15 | 24 | 7 |
| Phần trăm | 28.4 | 31.9 | 12.9 | 20.7 | 6.0 |

## Rắc rối với các lớp không đều

Nếu ta vẽ các tần số này thành chiều cao của các cột, ta được @fig:dst-unequal (a). Cột từ 60 đến 100 trông lớn hơn mỗi cột trong hai cột đầu, và cột từ 100 đến 170 trông lớn hơn cột từ 40 đến 60. Nhưng chỉ có 7 ngày trên 100, còn 15 ngày nằm từ 40 đến 60. Mắt ta đánh giá một cột qua diện tích của nó, và một lớp rộng có diện tích lớn ngay cả khi các giá trị của nó rải thưa. Ở S13 mọi lớp có cùng độ rộng, nên diện tích của mỗi cột tỉ lệ với tần số của nó (@prop:dph-area). Với các độ rộng không bằng nhau, điều này không còn đúng.

::: figure fig:dst-unequal {fig=s22-dst-unequal width=1}
Số đo ozone của 116 ngày ở New York năm 1973 [@chambers1983]. (a) Vẽ số lần đếm thành chiều cao làm các lớp rộng trông quá lớn. (b) Theo thang mật độ, diện tích của mỗi cột là phần trăm của nó. Phần được tô, từ 30 đến 50 ppb, chiếm khoảng 22% tổng diện tích.
:::

## Thang mật độ

Cách chữa là chọn chiều cao sao cho diện tích đúng.

::: definition def:dst-density (Thang mật độ)
Trong một biểu đồ tần số ghép nhóm theo **thang mật độ**, chiều cao của cột trên một lớp là tần số tương đối của lớp chia cho độ rộng của lớp. Chiều cao này được gọi là mật độ của lớp.
:::

Khi tần số tương đối tính theo phần trăm, đơn vị của chiều cao là “phần trăm trên một đơn vị của biến”. Với ozone, lớp từ 60 đến 100 có 20.7% số ngày và độ rộng 40 ppb, nên chiều cao của nó là $20.7 \div 40 \approx 0.52$ phần trăm trên một ppb. Lớp từ 0 đến 20 có chiều cao $28.4 \div 20 = 1.42$ phần trăm trên một ppb. @fig:dst-unequal (b) cho thấy cả năm cột.

::: proposition prop:dst-area (Diện tích là phần trăm)
Theo thang mật độ, diện tích của mỗi cột là tần số tương đối của lớp của nó, và diện tích của tất cả các cột có tổng bằng 1. Tính theo phần trăm, các diện tích là phần trăm của các lớp, và chúng có tổng bằng 100%.
:::

::: proof
Một cột trên một lớp có độ rộng $w_j$ với tần số tương đối $p_j$ là một hình chữ nhật có đáy $w_j$ và chiều cao $\frac{p_j}{w_j}$. Diện tích của nó là $w_j \cdot \frac{p_j}{w_j} = p_j$. Tổng diện tích là $\sum_j p_j$, bằng 1 theo @prop:dst-relative-sum.
:::

Vậy thang mật độ cho mắt đúng thứ mà mắt đánh giá. Trục đứng của một biểu đồ như thế không biểu thị tần số hay phần trăm. Nó biểu thị dữ liệu dày đặc đến mức nào: số phần trăm trên mỗi đơn vị dọc theo trục. Những phần dữ liệu dày đứng cao, và những phần thưa nằm thấp, bất kể độ rộng của các lớp.

::: pitfall pit:dst-height (Chiều cao không phải là phần trăm)
Theo thang mật độ, chiều cao 1.42 không có nghĩa là 1.42% số ngày thuộc lớp từ 0 đến 20. Lớp đó có 28.4% số ngày. Hãy nhân chiều cao với độ rộng để được phần trăm.
:::

## Đọc phần trăm dưới dạng diện tích

Một biểu đồ tần số ghép nhóm theo thang mật độ cũng cho phép ta ước lượng phần trăm dữ liệu nằm giữa hai giá trị bất kỳ. Ta giả sử các giá trị rải đều trong mỗi lớp. Khi đó phần của một cột nằm trên một phần của lớp sẽ có phần phần trăm tương ứng.

::: example ex:dst-between (Ozone từ 30 đến 50)
Bao nhiêu phần trăm số ngày có ozone từ 30 đến 50 ppb? Khoảng này phủ nửa bên phải của lớp từ 20 đến 40 và nửa bên trái của lớp từ 40 đến 60. Ước lượng là phần diện tích được tô trong @fig:dst-unequal (b):
$$ \tfrac12 \cdot 31.9\% + \tfrac12 \cdot 12.9\% = 22.4\% . $$
Chính dãy số liệu có 26 số đo từ 30 đến dưới 50, tức là cũng $\frac{26}{116} \approx 22.4\%$. Sự trùng khớp này là may mắn. Ước lượng có thể sai khi các giá trị dồn về một đầu của lớp.
:::

Khi dữ liệu đến từ một phép đo, nhiều sách chỉ vẽ biểu đồ tần số ghép nhóm mà không đưa ra bảng. Khi đó diện tích là tất cả những gì ta có. Chương 4 thay các cột bằng một đường cong trơn, và diện tích dưới đường cong đó sẽ đóng cùng vai trò.

::: check chk:dst-density
1. Một lớp từ 10 đến 25 chứa 30% dữ liệu. Chiều cao của nó theo thang mật độ là bao nhiêu?
2. Theo thang mật độ, một cột trên lớp từ 4 đến 6 có chiều cao 7.5 phần trăm trên một đơn vị. Bao nhiêu phần trăm dữ liệu thuộc lớp đó?
3. Hãy dùng bảng ozone để ước lượng phần trăm số ngày có trên 80 ppb.
:::
