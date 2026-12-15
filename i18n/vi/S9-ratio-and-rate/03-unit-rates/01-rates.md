---
title: Tỉ suất
source: content/S9-ratio-and-rate/03-unit-rates/01-rates.md
source_hash: "2073960c"
translator: agent
reviewed_by: ""
---

Mai đổ đầy một cái bể trong vườn từ một vòi nước. Sau 3 phút bể chứa 12 lít nước. @fig:urt-tap cho thấy cái bể vào cuối mỗi phút. Trong mỗi phút nước dâng lên cùng một lượng, 4 lít.

::: figure fig:urt-tap {fig=s9-urt-tap width=1}
Một vòi nước đổ đầy một cái bể. Sau 0, 1, 2 và 3 phút bể chứa 0, 4, 8 và 12 lít. Mỗi phút thêm cùng 4 lít.
:::

Lượng nước và thời gian theo một tỉ số: 12 lít cho mỗi 3 phút. Nhưng tỉ số này không giống các tỉ số của Chương 1. Ở đó bạn có thể viết hai độ dài theo một đơn vị, như $50 : 200$ tính bằng xăng-ti-mét. Ở đây một đại lượng là dung tích tính bằng lít và đại lượng kia là thời gian tính bằng phút. Không có đơn vị nào đo được cả hai. Vậy bạn phải giữ cả hai đơn vị trong lời nói: 12 lít trong 3 phút.

## Tỉ suất là gì

::: definition def:urt-rate (Tỉ suất) {lean="none: school language for a ratio of two quantities of different kinds; the hidden layer states the facts about the numbers"}
Một **tỉ suất** là một tỉ số của hai đại lượng khác loại, mỗi đại lượng có đơn vị riêng. Ta viết một tỉ suất kèm cả hai đơn vị, như “12 lít trên 3 phút”.
:::

Chữ “trên” ở đây có nghĩa là “cho mỗi” hay “trong mỗi”. Vậy “4 lít trên phút” nghĩa là “4 lít trong mỗi phút”, và ta thường nói gọn là “4 lít mỗi phút”. Dấu gạch chéo là cách viết tắt của “trên”: 4 L/phút là 4 lít mỗi phút, và 60 km/h là 60 ki-lô-mét mỗi giờ. Khi số thứ hai của một tỉ suất là 1, ta bỏ nó đi: ta nói “4 lít mỗi phút”, chứ không nói “4 lít trên 1 phút”.

::: example ex:urt-rates (Tỉ suất trong đời sống)
- Một ô tô đi 150 km trong 2 giờ. Tỉ suất là 150 km trên 2 giờ. Chương 4 gọi tỉ suất của quãng đường với thời gian là vận tốc.
- Một cửa hàng bán 3 kg táo giá 12. Tỉ suất là giá 12 trên 3 kg.
- Leo gõ 180 chữ trong 4 phút. Tỉ suất là 180 chữ trên 4 phút.
- Một ô tô dùng 6 lít xăng cho mỗi 100 km. Tỉ suất là 6 L trên 100 km.
- Một trái tim đập 18 lần trong 15 giây. Tỉ suất là 18 nhịp trên 15 giây.
:::

Mỗi tỉ suất trong danh sách so sánh hai đại lượng khác loại: một quãng đường và một thời gian, một giá tiền và một khối lượng, một số chữ và một thời gian. Một tỉ số của hai độ dài, như cây gậy 50 cm với sợi dây 2 m, không phải là một tỉ suất: cả hai đại lượng đều là độ dài, và bạn có thể viết chúng theo một đơn vị.

::: example ex:urt-not-rate (Hai số không phải là một tỉ suất)
Mai 12 tuổi và cao 150 cm. “150 cm trên 12 năm” có phải là một tỉ suất không? Hai đại lượng là khác loại. Nhưng chúng không cùng tăng theo các nhóm. Mai không cao thêm $150 \div 12 = 12.5$ cm mỗi năm trong đời: bạn ấy cao thêm nhiều hơn hẳn trong năm đầu tiên so với năm thứ mười hai. Một tỉ suất chỉ có ích khi các đại lượng cùng tăng, theo những nhóm lặp lại. Vậy cặp số này không phải là một tỉ suất có ích.
:::

## Tỉ suất đều

Vòi nước của @fig:urt-tap đổ đầy bể theo một tỉ suất đều. Điều này nghĩa là trong những khoảng thời gian bằng nhau vòi cho những lượng nước bằng nhau: 4 lít trong mỗi phút, 2 lít trong mỗi nửa phút, và cứ thế. Hầu hết các tỉ suất của cuốn sách này là đều, hoặc ta coi chúng là đều. Một ô tô không đi đúng một vận tốc trong suốt 2 giờ, và giá táo không thay đổi theo từng quả. Nhưng một tỉ suất đều là một mô hình tốt cho nhiều câu chuyện, và nó giúp ta tính toán được.

Với một tỉ suất đều, bạn có thể cắt đại lượng thứ hai thành những phần bằng nhau, và đại lượng thứ nhất được cắt thành cùng số phần bằng nhau.

::: proposition prop:urt-steady (Cắt một tỉ suất đều)
Một tỉ suất đều là $a$ đơn vị của đại lượng thứ nhất trên $b$ đơn vị của đại lượng thứ hai. Cắt $b$ đơn vị thành $n$ phần bằng nhau. Khi đó mỗi phần đi cùng $a \div n$ đơn vị của đại lượng thứ nhất.
:::

::: proof
$n$ phần của đại lượng thứ hai bằng nhau. Tỉ suất là đều, nên những phần bằng nhau của đại lượng thứ hai đi cùng những lượng bằng nhau của đại lượng thứ nhất. $n$ lượng bằng nhau này gộp lại thành cả $a$ đơn vị. Vậy mỗi lượng là $a$ cắt thành $n$ phần bằng nhau, tức là $a \div n$ đơn vị.
:::

Với vòi nước, 3 phút là 3 phần bằng nhau, mỗi phần 1 phút. Vậy mỗi phút đi cùng $12 \div 3 = 4$ lít. Đây là điều mà @fig:urt-tap cho thấy. Mệnh đề này là lý do vì sao mục sau có thể đi từ 12 lít trong 3 phút đến 4 lít trong 1 phút.

## Viết một tỉ suất

Để viết một tỉ suất từ một câu chuyện, hãy gọi tên hai đại lượng, tìm đơn vị của chúng, và giữ thứ tự của câu chuyện.

::: example ex:urt-write-rate (Một máy in)
Một máy in in 90 trang trong 3 phút. Hãy viết tỉ suất, và số trang in được trong 1 phút.

Bước 1. Gọi tên các đại lượng và đơn vị của chúng. Đại lượng thứ nhất là số trang. Đại lượng thứ hai là thời gian, tính bằng phút.

Bước 2. Viết tỉ suất theo thứ tự của câu chuyện: 90 trang trên 3 phút.

Bước 3. Cắt thời gian thành những phần 1 phút. 3 phút là 3 phần bằng nhau, nên theo @prop:urt-steady mỗi phút đi cùng $90 \div 3 = 30$ trang.

Bước 4. Trả lời kèm đơn vị. Máy in in 30 trang mỗi phút, hay 30 trang/phút.
:::

Đôi khi một thời gian được cho bằng hai đơn vị, như 1 giờ 30 phút. Trước khi viết một tỉ suất, hãy viết thời gian theo một đơn vị.

::: pitfall pit:urt-hours-minutes (1 giờ 30 phút không phải là 1.3 giờ)
Một đoàn tàu đi 120 km trong 1 giờ 30 phút. Leo viết thời gian là 1.3 giờ. Điều này sai, vì một giờ có 60 phút, không phải 100. 30 phút là $\tfrac{30}{60} = \tfrac{1}{2}$ giờ, nên thời gian là 1.5 giờ, hay 90 phút. Tỉ suất là 120 km trên 1.5 giờ, hay 120 km trên 90 phút. Trước khi viết một thời gian dưới dạng số thập phân, hãy đổi số phút thành một phân số của giờ.
:::

::: check chk:urt-rates
1. Cái nào sau đây là tỉ suất? (a) 3 cốc bột mì cho mỗi 2 quả trứng. (b) Một cây gậy 40 cm và một sợi dây 3 m. (c) 25 lít nước trong 5 phút.
2. Một máy bơm chuyển 600 lít trong 4 phút theo một tỉ suất đều. Máy bơm chuyển bao nhiêu lít trong 1 phút?
3. Viết 2 giờ 15 phút theo giờ, dưới dạng số thập phân.
4. Một cửa hàng bán 5 kg khoai tây giá 20. Viết tỉ suất này với chữ “trên”.
:::
