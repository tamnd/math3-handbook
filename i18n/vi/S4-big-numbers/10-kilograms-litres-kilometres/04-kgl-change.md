---
title: Đổi đơn vị
source: content/S4-big-numbers/10-kilograms-litres-kilometres/04-kgl-change.md
source_hash: "f10acbdf"
translator: agent
reviewed_by: ""
---

Bây giờ bạn đã biết ba cặp đơn vị có cùng một mối liên hệ: 1 km bằng 1000 m, 1 kg bằng 1000 g, và 1 L bằng 1000 mL. Vậy một quy tắc đổi được cả ba. @fig:kgl-ladder vẽ các cặp đó, và thêm một cặp nữa, cm và mm, với số 10.

::: figure fig:kgl-ladder {fig=s4-kgl-ladder width=1}
Bốn cặp đơn vị. Từ đơn vị lớn sang đơn vị nhỏ, hãy nhân: nhân với 1000 cho km và m, kg và g, L và mL, và nhân với 10 cho cm và mm. Từ đơn vị nhỏ trở lại đơn vị lớn, hãy chia cho cùng số đó.
:::

## Lớn sang nhỏ, nhỏ sang lớn

Một đơn vị lớn chứa nhiều đơn vị nhỏ. Vậy khi bạn đổi sang đơn vị nhỏ, bạn được nhiều đơn vị hơn, và con số lớn lên. Khi bạn đổi sang đơn vị lớn, bạn được ít đơn vị hơn, và con số nhỏ đi.

::: proposition prop:kgl-thousand (Đổi với một nghìn)
Với mọi số tự nhiên $n$: $n$ km bằng $n \times 1000$ m, $n$ kg bằng $n \times 1000$ g, và $n$ L bằng $n \times 1000$ mL. Theo chiều ngược lại, một số đo bằng mét, gam hoặc mi-li-lít có tận cùng là 000 bằng số đó $\div 1000$ ki-lô-mét, ki-lô-gam hoặc lít.
:::

::: proof (Vì sao điều này đúng)
Mỗi ki-lô-mét là một nhóm 1000 m. Vậy $n$ km là $n$ nhóm 1000 m, tức là $n \times 1000$ m. Ở Chương 4 bạn đã thấy rằng $\times 1000$ dời mỗi chữ số sang trái ba hàng, nên 7 km bằng 7000 m. Theo chiều ngược lại, 7000 m là 7 nhóm 1000 m, vì $7 \times 1000 = 7000$. Vậy 7000 m bằng $7000 \div 1000 = 7$ km. Cũng các nhóm 1000 đó dùng được cho gam và cho mi-li-lít, như các mũi tên trong @fig:kgl-ladder cho thấy.
:::

::: example ex:kgl-change-four (Bốn lần đổi)
Đổi mỗi số đo. (a) 6 kg sang gam. (b) 9000 mL sang lít. (c) 40 km sang mét. (d) $12\,000$ g sang ki-lô-gam.

*Đáp án.* (a) Gam là đơn vị nhỏ, nên hãy nhân: $6 \times 1000 = 6000$ g. (b) Lít là đơn vị lớn, nên hãy chia: $9000 \div 1000 = 9$ L. (c) $40 \times 1000 = 40\,000$ m. (d) $12\,000 \div 1000 = 12$ kg.
:::

## Hai đơn vị trong một số đo

Không phải quãng đường nào cũng là một số tròn ki-lô-mét. Quãng đường đi bộ từ nhà Ben đến hồ dài 2 km và 350 m. Ta viết nó là 2 km 350 m, với hai đơn vị, như bạn đã viết 1 m 50 cm ở S2. Nó bằng bao nhiêu mét? Hãy nhìn @fig:kgl-mixed.

::: figure fig:kgl-mixed {fig=s4-kgl-mixed width=1}
Hai hình về 2 km 350 m. (a) Một đoạn thẳng 2350 m chia thành 1000 m, 1000 m và 350 m. (b) Các chữ số của 2350 trong một bảng giá trị theo hàng: chữ số hàng nghìn đếm số ki-lô-mét, và ba chữ số cuối đếm số mét.
:::

2 km là $2 \times 1000 = 2000$ m. Cộng thêm 350 m: $2000 + 350 = 2350$. Vậy 2 km 350 m bằng 2350 m. Trong bảng của @fig:kgl-mixed (b), chữ số 2 nằm ở hàng nghìn, và 350 điền vào các hàng trăm, chục và đơn vị.

Bảng này cũng dùng được theo chiều ngược lại. Để viết 4075 g thành ki-lô-gam và gam, hãy nhìn chữ số hàng nghìn. Nó là 4, nên có 4 kg. Ba chữ số còn lại là 075, nên có thêm 75 g. Vậy 4075 g bằng 4 kg 75 g.

::: proposition prop:kgl-split (Tách ở hàng nghìn)
Một số đo bằng mét, gam hoặc mi-li-lít tách được thành hai phần. Các chữ số từ hàng nghìn trở sang trái đếm số ki-lô-mét, ki-lô-gam hoặc lít. Ba chữ số cuối đếm số mét, gam hoặc mi-li-lít còn lại, là một số nhỏ hơn 1000.
:::

::: proof (Vì sao điều này đúng)
Lấy $5260$ m. Chữ số hàng nghìn của nó là 5, nên nó có 5 nghìn, tức là $5 \times 1000 = 5000$ m, hay 5 km. Ba chữ số cuối cho 260, nên còn lại 260 m, và $5000 + 260 = 5260$. Phần còn lại luôn nhỏ hơn 1000, vì ba chữ số tạo thành nhiều nhất là 999.
:::

::: example ex:kgl-split (Cả hai chiều)
(a) Viết 3 L 400 mL thành mi-li-lít. (b) Viết 6090 m thành ki-lô-mét và mét. (c) Viết 1 kg 5 g thành gam.

*Đáp án.* (a) $3 \times 1000 + 400 = 3400$ mL. (b) Chữ số hàng nghìn là 6 và ba chữ số cuối là 090, nên 6090 m bằng 6 km 90 m. (c) $1000 + 5 = 1005$ g.
:::

::: pitfall pit:kgl-three-places (Đơn vị nhỏ cần ba chữ số)
Ben viết 2 km 35 m thành 235 m. Nhưng 235 m còn ngắn hơn 1 km. 2 km là 2000 m, nên 2 km 35 m bằng $2000 + 35 = 2035$ m. Trong bảng, 35 m phải điền vào ba hàng, 035, nên có một chữ số 0 ở hàng trăm. Hãy kiểm tra đáp án: một số đo có 2 km phải có chữ số 2 ở hàng nghìn.
:::

## Cái nào nhiều hơn?

Để so sánh hai số đo, trước hết hãy đổi chúng về cùng một đơn vị, như ở S2. Cái nào dài hơn, 3 km hay 2900 m? 3 km là 3000 m, và 3000 lớn hơn 2900. Vậy 3 km dài hơn, dài hơn 100 m.

::: example ex:kgl-order (Theo thứ tự)
Sắp xếp các khối lượng sau theo thứ tự từ nhẹ nhất đến nặng nhất: 1 kg 50 g, 1500 g, 1 kg, 950 g.

*Đáp án.* Đổi tất cả sang gam: 1 kg 50 g là 1050 g, 1500 g giữ nguyên, 1 kg là 1000 g, và 950 g giữ nguyên. Theo thứ tự: 950 g, 1 kg, 1 kg 50 g, 1500 g.
:::

::: check chk:kgl-change
1. Viết 5 km 600 m thành mét, và 7300 mL thành lít và mi-li-lít.
2. Viết 8 kg 8 g thành gam.
3. Cái nào nhiều hơn, 2 L hay 1999 mL? Nhiều hơn bao nhiêu?
:::
