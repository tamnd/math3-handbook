---
title: Dạng tối giản
source: content/S9-ratio-and-rate/02-equal-ratios/02-simplest-form.md
source_hash: "19364bd3"
translator: agent
reviewed_by: ""
---

Một lớp có 12 bạn nữ và 18 bạn nam. Tỉ số của số bạn nữ với số bạn nam là $12 : 18$. Tỉ số này đúng, nhưng khó hình dung. Chia cả hai số hạng cho 2 thì bạn được $6 : 9$. Chia cả hai số hạng cho 3 thì bạn được $2 : 3$. Bây giờ thì dễ hình dung: cứ 2 bạn nữ thì có 3 bạn nam. Cả ba tỉ số đều bằng nhau, theo @prop:eqr-same-mix, và $2 : 3$ có các số tự nhiên nhỏ nhất.

## Ước chung lớn nhất

Bạn có thể đi từ $12 : 18$ đến $2 : 3$ trong một bước. Ước chung lớn nhất của 12 và 18 là 6. Hãy xếp các bạn nữ vào các ô 6 người và các bạn nam vào các ô 6 người, như trong @fig:eqr-gcf. Có 2 ô bạn nữ và 3 ô bạn nam. Vậy $12 : 18 = 2 : 3$.

::: figure fig:eqr-gcf {fig=s9-eqr-gcf width=0.85}
12 bạn nữ và 18 bạn nam trong các ô 6 người. Có 2 ô bạn nữ và 3 ô bạn nam, nên $12 : 18 = 2 : 3$. Mỗi ô chứa 6 người vì 6 là ước chung lớn nhất của 12 và 18.
:::

::: definition def:eqr-simplest (Dạng tối giản) {lean="none: school language; the proposition below gives the content"}
Một tỉ số của các số tự nhiên ở **dạng tối giản** khi các số hạng của nó không có ước chung nào lớn hơn 1.
:::

Tỉ số $2 : 3$ ở dạng tối giản, vì ước chung duy nhất của 2 và 3 là 1. Tỉ số $6 : 9$ không ở dạng tối giản, vì 3 là một ước chung của 6 và 9. Tỉ số $4 : 9$ ở dạng tối giản, dù cả 4 và 9 đều không phải là số nguyên tố. Các ước của 4 là 1, 2 và 4, các ước của 9 là 1, 3 và 9, và chỉ có 1 nằm trong cả hai danh sách.

::: proposition prop:eqr-gcf (Chia cho ước chung lớn nhất)
Cho $a$ và $b$ là các số tự nhiên lớn hơn 0, và cho $g$ là ước chung lớn nhất của chúng. Khi đó $a \div g : b \div g$ bằng $a : b$, và nó ở dạng tối giản.
:::

::: proof
Tỉ số $a \div g : b \div g$ bằng $a : b$ theo @prop:eqr-same-mix, vì ta đã chia cả hai số hạng cho cùng một số. Bây giờ giả sử các số hạng của nó vẫn có một ước chung $f$ lớn hơn 1. Khi đó $a \div g$ bằng $f$ nhân với một số tự nhiên, nên $a$ bằng $f \times g$ nhân với một số tự nhiên. Tương tự, $b$ bằng $f \times g$ nhân với một số tự nhiên. Vậy $f \times g$ là một ước chung của $a$ và $b$, và nó lớn hơn $g$. Điều đó không thể xảy ra, vì $g$ là ước chung lớn nhất. Vậy các số hạng không có ước chung nào lớn hơn 1.
:::

::: example ex:eqr-simplify (Rút gọn một tỉ số)
Viết $24 : 36$ ở dạng tối giản.

Bước 1. Tìm ước chung lớn nhất. Các ước của 24 là 1, 2, 3, 4, 6, 8, 12, 24. Các ước của 36 là 1, 2, 3, 4, 6, 9, 12, 18, 36. Ước chung lớn nhất là 12.

Bước 2. Chia cả hai số hạng cho nó. $24 \div 12 = 2$ và $36 \div 12 = 3$.

Bước 3. Viết đáp số. $24 : 36 = 2 : 3$.
:::

Bạn cũng có thể chia theo từng bước nhỏ: $24 : 36 = 12 : 18 = 6 : 9 = 2 : 3$. Cách này cũng đúng, nhưng bạn phải tiếp tục cho đến khi không còn ước chung nào.

Một tỉ số có ba số hạng cũng có dạng tối giản. Ước chung lớn nhất của 6, 9 và 15 là 3, nên $6 : 9 : 15 = 2 : 3 : 5$.

## Số thập phân và phân số

Một công thức dùng 1.5 cốc sữa cho mỗi 2 cốc bột mì. Tỉ số $1.5 : 2$ đúng, nhưng một tỉ số của các số tự nhiên dễ đọc hơn. Nhân cả hai số hạng với 2: $1.5 \times 2 = 3$ và $2 \times 2 = 4$. Vậy $1.5 : 2 = 3 : 4$, như trong @fig:eqr-decimals.

::: figure fig:eqr-decimals {fig=s9-eqr-decimals width=0.85}
Đổi một tỉ số thành các số tự nhiên. (a) $1.5 : 2$ nhân với 2 là $3 : 4$. (b) $\tfrac{1}{2} : \tfrac{3}{4}$ nhân với 4 là $2 : 3$.
:::

Với số thập phân, hãy nhân với 10, 100 hay 1000 cho đến khi cả hai số hạng là số tự nhiên, rồi rút gọn. Với phân số, hãy nhân với một mẫu số chung. Trong $\tfrac{1}{2} : \tfrac{3}{4}$, mẫu số chung là 4, và $\tfrac{1}{2} \times 4 = 2$ và $\tfrac{3}{4} \times 4 = 3$. Vậy $\tfrac{1}{2} : \tfrac{3}{4} = 2 : 3$.

::: example ex:eqr-decimals (Một tỉ số của các số thập phân)
Một sợi dây dài 0.6 m và một sợi dây dài 1.5 m. Viết tỉ số của hai chiều dài ở dạng tối giản.

Bước 1. Đổi thành số tự nhiên. Nhân cả hai số hạng với 10: $0.6 : 1.5 = 6 : 15$.

Bước 2. Rút gọn. Ước chung lớn nhất của 6 và 15 là 3, nên $6 : 15 = 2 : 5$.

Bước 3. Thử lại. $0.6 \div 2 = 0.3$ và $1.5 \div 5 = 0.3$, nên cả hai sợi dây đều gồm những đoạn 0.3 m: 2 đoạn và 5 đoạn.
:::

Khi các đại lượng có đơn vị khác nhau, hãy đổi chúng về một đơn vị trước, như trong @sec:order-and-units. Tỉ số của 50 cm với 2 m là $50 : 200$, và ở dạng tối giản là $1 : 4$.

::: pitfall pit:eqr-stop-early (Đừng dừng quá sớm)
Leo rút gọn $18 : 27$ và chia cả hai số hạng cho 3. Bạn ấy được $6 : 9$ và dừng lại. Nhưng 6 và 9 vẫn có ước chung 3, nên $6 : 9$ chưa ở dạng tối giản. Dạng tối giản là $2 : 3$. Hãy chia cho ước chung lớn nhất, hoặc kiểm tra xem đáp số còn ước chung nào không trước khi dừng.
:::

::: check chk:eqr-simplest-form
1. Viết $15 : 25$ và $28 : 42$ ở dạng tối giản.
2. $8 : 15$ có ở dạng tối giản không? Hãy giải thích.
3. Viết $2.5 : 4$ thành một tỉ số của các số tự nhiên ở dạng tối giản.
4. Viết $\tfrac{2}{3} : \tfrac{5}{6}$ thành một tỉ số của các số tự nhiên ở dạng tối giản.
5. Viết tỉ số của 400 g với 1 kg ở dạng tối giản.
:::
