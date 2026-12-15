---
title: Rút về một, rồi tìm nhiều
source: content/S9-ratio-and-rate/03-unit-rates/04-unitary-method.md
source_hash: "47d32e50"
translator: agent
reviewed_by: ""
---

Chị của Mai phụ việc ở một tiệm bánh. Chị làm 5 giờ vào thứ Bảy và được trả 60. Vào Chủ nhật chị làm 8 giờ với cùng mức tiền công mỗi giờ. Chị được trả bao nhiêu vào Chủ nhật? Tiền công cho 8 giờ không có trong câu chuyện. Nhưng tiền công cho 1 giờ nối hai ngày với nhau. @fig:urt-to-one cho thấy số giờ và tiền công trên hai trục số, trục này đặt trên trục kia.

::: figure fig:urt-to-one {fig=s9-urt-to-one width=1}
Số giờ và tiền công trên một trục số kép. Tiền công là 60 cho 5 giờ. Quay về 1 giờ thì tiền công là 12. Rồi đi tiếp tới 8 giờ thì tiền công là 96.
:::

Từ 5 giờ được 60, chia cho 5: 1 giờ được 12. Từ 1 giờ được 12, nhân với 8: 8 giờ được 96. Chị của Mai được trả 96 vào Chủ nhật. Chương 5 dùng trục số kép một cách đầy đủ. Ở đây ta chỉ dùng chúng để cho thấy đường đi qua 1.

## Phương pháp

::: definition def:urt-unitary-method (Phương pháp rút về đơn vị) {lean="none: school language for a way to solve a problem with a steady rate, not a statement"}
**Phương pháp rút về đơn vị** giải một bài toán có một tỉ suất đều theo hai bước. Trước hết tìm lượng ứng với 1 đơn vị, bằng phép chia. Sau đó tìm lượng ứng với số đơn vị mà bạn muốn, bằng phép nhân.
:::

Bước thứ nhất tìm tỉ suất đơn vị, như ở @sec:unit-rate. Bước thứ hai dùng @prop:urt-times-amount. Vậy phương pháp đúng với mọi tỉ suất đều.

::: proposition prop:urt-unitary (Phương pháp rút về đơn vị cho ra lượng đúng)
Một tỉ suất đều có $a$ đơn vị của đại lượng thứ nhất trên $b$ đơn vị của đại lượng thứ hai. Khi đó $n$ đơn vị của đại lượng thứ hai đi cùng $(a \div b) \times n$ đơn vị của đại lượng thứ nhất.
:::

::: proof
Cắt $b$ đơn vị thành $b$ phần, mỗi phần 1 đơn vị. Theo @prop:urt-steady, mỗi phần 1 đơn vị đi cùng $a \div b$ đơn vị của đại lượng thứ nhất. Đây là tỉ suất đơn vị. Bây giờ $n$ đơn vị của đại lượng thứ hai là $n$ nhóm 1 đơn vị. Theo @prop:urt-times-amount, chúng đi cùng $n$ nhóm $a \div b$, tức là $(a \div b) \times n$.
:::

## Phương pháp trong một bảng

Một bảng tỉ số cho thấy hai bước theo thứ tự. Viết tỉ suất ở cột thứ nhất, tỉ suất đơn vị ở cột thứ hai, và đáp số ở cột thứ ba. @fig:urt-paint-table cho thấy một bảng cho sơn.

::: figure fig:urt-paint-table {fig=s9-urt-paint-table width=1}
4 L sơn phủ được 30 m$^2$ tường. Chia cho 4: 1 L phủ được 7.5 m$^2$. Rồi nhân với 10: 10 L phủ được 75 m$^2$.
:::

::: example ex:urt-paint (Sơn cho một bức tường)
4 L sơn phủ được 30 m$^2$ tường. 10 L phủ được diện tích bao nhiêu?

Bước 1. Viết tỉ suất vào bảng, như ở @fig:urt-paint-table: 4 L và 30 m$^2$.

Bước 2. Rút về một. Chia cả hai số cho 4: 1 L phủ được $30 \div 4 = 7.5$ m$^2$.

Bước 3. Tìm nhiều. Nhân cả hai số với 10: 10 L phủ được $7.5 \times 10 = 75$ m$^2$.

Bước 4. Kiểm tra: 10 L gấp 2.5 lần 4 L, và $30 \times 2.5 = 75$. Đáp số là 75 m$^2$.
:::

Không phải lúc nào bạn cũng phải rút về đúng 1. Một lượng thuận tiện bất kỳ đều có thể là bước giữa. Một ô tô dùng 6 L xăng cho mỗi 100 km. Nó dùng bao nhiêu xăng cho 350 km? Các số 100 và 350 đều chia hết cho 50, nên trước hết hãy rút về 50 km, như ở @fig:urt-fuel.

::: figure fig:urt-fuel {fig=s9-urt-fuel width=1}
Một ô tô dùng 6 L cho mỗi 100 km. Chia cho 2: 3 L cho 50 km. Rồi nhân với 7: 21 L cho 350 km.
:::

Từ 100 km dùng 6 L, chia cho 2: 50 km dùng 3 L. Từ 50 km dùng 3 L, nhân với 7: 350 km dùng 21 L. Ô tô dùng 21 L. Nếu thay vào đó bạn rút về 1 km, bạn được $6 \div 100 = 0.06$ L mỗi km và $0.06 \times 350 = 21$ L. Đáp số như nhau, nhưng số ở giữa là một số thập phân nhỏ. Một bước giữa thuận tiện làm cho phép tính dễ hơn.

## Tỉ suất trong đời sống

Phương pháp rút về đơn vị dùng được với mọi tỉ suất đều. Đây là những tỉ suất mà bạn có thể gặp hằng ngày.

::: example ex:urt-daily (Tỉ suất trong đời sống)
- Tiền công mỗi giờ. Một người thợ được trả 15 mỗi giờ. Với 6 giờ tiền công là $6 \times 15 = 90$.
- Lượng xăng dùng. Một xe buýt dùng 30 L cho mỗi 100 km. Với 250 km nó dùng $30 \div 100 \times 250 = 75$ L.
- Tốc độ gõ phím. Leo gõ 32 chữ mỗi phút. Trong 5 phút bạn ấy gõ $5 \times 32 = 160$ chữ.
- Nhịp tim. Một trái tim đập 18 lần trong 15 giây. Đó là $18 \div 15 = 1.2$ nhịp mỗi giây, vậy $60 \times 1.2 = 72$ nhịp mỗi phút.
- Dòng chảy. Một vòi tưới cho 12 L mỗi phút. Một bể bơi 900 L đầy sau $900 \div 12 = 75$ phút.
:::

Một vận tốc, như 60 km mỗi giờ, cũng là một tỉ suất loại này. Chương 4 nói về vận tốc, quãng đường và thời gian, và nó dùng cùng hai bước đó.

## Khi phương pháp không dùng được

Phương pháp cần một tỉ suất đều. Một số giá tiền không đều: chúng có một phần cố định và một phần tăng lên. @fig:urt-taxi cho thấy giá của một chuyến taxi.

::: figure fig:urt-taxi {fig=s9-urt-taxi width=1}
Một chiếc taxi có phí mở cửa là 3 và sau đó giá 2 cho mỗi ki-lô-mét. Một chuyến 3 km giá 9, nhưng một chuyến 6 km giá 15, không phải $2 \times 9 = 18$.
:::

::: pitfall pit:urt-not-steady (Một tỉ suất không đều)
Một chuyến taxi 3 km giá 9. Leo nói rằng một chuyến 6 km giá $2 \times 9 = 18$. Nhưng taxi có phí mở cửa là 3, và sau đó giá 2 cho mỗi ki-lô-mét, như ở @fig:urt-taxi. Một chuyến 6 km giá $3 + 6 \times 2 = 15$. Giá taxi không phải là một tỉ suất đều: gấp đôi quãng đường không cho gấp đôi giá tiền. Trước khi dùng phương pháp rút về đơn vị, hãy hỏi: mỗi đơn vị có đi cùng một lượng như nhau không?
:::

Những câu chuyện khác cũng sai theo cùng cách. Một hộp 10 cây bút có thể rẻ hơn 10 cây bút mua lẻ. Một gói cước điện thoại có thể có một khoản phí cố định mỗi tháng. Trong mỗi trường hợp, hãy tìm phần cố định trước, hoặc không dùng tỉ suất.

::: check chk:urt-unitary
1. 6 m vải giá 48. Dùng phương pháp rút về đơn vị để tìm giá của 11 m.
2. Một máy rót đầy 450 chai trong 9 phút. Nó rót đầy bao nhiêu chai trong 20 phút?
3. Một ô tô dùng 8 L cho mỗi 100 km. Nó dùng bao nhiêu xăng cho 225 km?
4. Một phòng tập thu 20 phí gia nhập và 5 cho mỗi lần tập. Bạn có thể dùng phương pháp rút về đơn vị để tìm giá của 10 lần tập từ giá của 2 lần tập không?
:::
