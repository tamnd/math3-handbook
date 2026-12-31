---
title: Tỉ lệ thức
source: content/S9-ratio-and-rate/02-equal-ratios/05-proportion.md
source_hash: "f4dccc25"
translator: agent
reviewed_by: ""
---

Cho một bữa tiệc ở trường, Mai pha siro loãng hơn siro thường ngày, với 3 cốc siro cho mỗi 5 cốc nước. Mai có một cái âu lớn, và bạn ấy muốn dùng 40 cốc nước. Bạn ấy phải cho vào bao nhiêu cốc siro? Mai cần một tỉ số ? : 40 có cùng cách pha với $3 : 5$. Một khẳng định rằng hai tỉ số bằng nhau có một tên riêng.

## Hai tỉ số bằng nhau

::: definition def:eqr-proportion (Tỉ lệ thức) {lean="none: school language for the statement that two ratios are equivalent; the proposition below gives the test"}
Một **tỉ lệ thức** là một khẳng định rằng hai tỉ số bằng nhau, $a : b = c : d$. Ta đọc là “$a$ so với $b$ như $c$ so với $d$”.
:::

Khẳng định $2 : 3 = 4 : 6$ là một tỉ lệ thức, và nó đúng. Khẳng định $2 : 3 = 4 : 5$ cũng là một tỉ lệ thức, nhưng nó sai, vì hai tỉ số không bằng nhau. Cái âu của Mai cho tỉ lệ thức $3 : 5 = ? : 40$, với một số hạng còn thiếu. Việc của Mai là tìm số làm cho nó đúng.

Bốn số của một tỉ lệ thức có những chỗ cố định. Trong $a : b = c : d$, các số $a$ và $c$ là lượng của đại lượng thứ nhất, còn $b$ và $d$ là lượng của đại lượng thứ hai. Nếu $a$ là siro, thì $c$ cũng phải là siro.

## Một phép kiểm tra bằng tích

Có một cách kiểm tra nhanh một tỉ lệ thức. Hãy nhìn $2 : 3 = 4 : 6$. Nhân số hạng thứ nhất của tỉ số thứ nhất với số hạng thứ hai của tỉ số thứ hai: $2 \times 6 = 12$. Nhân hai số hạng còn lại: $3 \times 4 = 12$. Hai tích bằng nhau. @fig:eqr-cross cho thấy chúng là hai hình chữ nhật 12 ô vuông.

::: figure fig:eqr-cross {fig=s9-eqr-cross width=0.85}
Hai tích của tỉ lệ thức $2 : 3 = 4 : 6$. (a) Một hình chữ nhật 2 nhân 6 có 12 ô vuông. (b) Một hình chữ nhật 3 nhân 4 cũng có 12 ô vuông.
:::

::: proposition prop:eqr-products (Phép kiểm tra bằng tích)
Cho $a$, $b$, $c$ và $d$ là các số lớn hơn 0. Khi đó $a : b = c : d$ là một tỉ lệ thức đúng khi và chỉ khi $a \times d = b \times c$.
:::

::: proof
Theo @prop:eqr-values, tỉ lệ thức đúng khi và chỉ khi hai giá trị bằng nhau, $\tfrac{a}{b} = \tfrac{c}{d}$. Hãy viết cả hai phân số với mẫu số chung $b \times d$. Nhân tử số và mẫu số của $\tfrac{a}{b}$ với $d$ để được $\tfrac{a \times d}{b \times d}$. Nhân tử số và mẫu số của $\tfrac{c}{d}$ với $b$ để được $\tfrac{b \times c}{b \times d}$. Hai phân số có cùng mẫu số bằng nhau khi và chỉ khi tử số của chúng bằng nhau. Vậy hai giá trị bằng nhau khi và chỉ khi $a \times d = b \times c$.
:::

Hai tích này là tích của các ngoại tỉ, $a$ và $d$, và tích của các trung tỉ, $b$ và $c$. Trong S11 phép kiểm tra này trở lại dưới tên [[cross-multiplication>]].

::: example ex:eqr-product-test (Kiểm tra một tỉ lệ thức)
$6 : 8 = 9 : 12$ có đúng không?

Bước 1. Nhân các ngoại tỉ. $6 \times 12 = 72$.

Bước 2. Nhân các trung tỉ. $8 \times 9 = 72$.

Bước 3. So sánh. Hai tích bằng nhau, nên tỉ lệ thức đúng.
:::

Với $3 : 4 = 5 : 6$, tích các ngoại tỉ là $3 \times 6 = 18$ và tích các trung tỉ là $4 \times 5 = 20$. Hai tích không bằng nhau, nên tỉ lệ thức này sai. Đây lại là phản ví dụ của @sec:same-mix.

## Tìm một số hạng còn thiếu

Bây giờ bạn có ba cách để tìm số hạng còn thiếu của một tỉ lệ thức: một bảng tỉ số, giá trị của một tỉ số, và phép kiểm tra bằng tích. Hãy dùng chúng cho cái âu của Mai, $3 : 5 = ? : 40$.

Bằng một bảng tỉ số: đặt 3 và 5 vào cột thứ nhất và 40 dưới ô trống, như trong @fig:eqr-missing. Từ 5 đến 40 là $\times 8$. Cùng bước chuyển đó ở hàng trên cho $3 \times 8 = 24$. Vậy Mai cần 24 cốc siro.

::: figure fig:eqr-missing {fig=s9-eqr-missing width=0.7}
Tìm một số hạng còn thiếu bằng một bảng tỉ số. Từ 5 cốc nước đến 40 cốc là $\times 8$, nên siro đi từ 3 cốc đến $3 \times 8 = 24$ cốc.
:::

Bằng giá trị: giá trị của $3 : 5$ là 0.6, nên có 0.6 cốc siro cho mỗi cốc nước. Với 40 cốc nước bạn cần $40 \times 0.6 = 24$ cốc siro.

Bằng các tích: tích các ngoại tỉ $3 \times 40 = 120$ phải bằng tích các trung tỉ, tức là 5 nhân với số hạng còn thiếu. Vậy số hạng còn thiếu là $120 \div 5 = 24$.

::: example ex:eqr-missing (Bản vẽ một căn phòng)
Trên một bản vẽ, 4 cm ứng với 6 m. Một bức tường dài 10 cm trên bản vẽ. Bức tường thật dài bao nhiêu?

Bước 1. Viết tỉ lệ thức theo thứ tự cm với m. $4 : 6 = 10 : ?$.

Bước 2. Tìm thừa số bên trong tỉ số thứ nhất. Số hạng thứ hai gấp $6 \div 4 = 1.5$ lần số hạng thứ nhất.

Bước 3. Dùng cùng thừa số đó trong tỉ số thứ hai. $10 \times 1.5 = 15$, nên bức tường thật dài 15 m.

Bước 4. Thử lại bằng các tích. $4 \times 15 = 60$ và $6 \times 10 = 60$.
:::

Ví dụ này dùng một thừa số bên trong một tỉ số, 1.5, còn bảng tỉ số dùng một thừa số giữa hai tỉ số, 8. Cả hai cách đều đúng. Hãy chọn thừa số là một số tự nhiên hay một số thập phân dễ tính.

::: pitfall pit:eqr-places (Giữ các đại lượng ở đúng chỗ)
Leo viết cái âu của Mai thành $3 : 5 = 40 : ?$. Như vậy là đặt nước vào chỗ của siro, và đáp số khoảng 66.7 cốc của Leo là sai. Trước khi viết một tỉ lệ thức, hãy nói tên các đại lượng theo thứ tự, “siro với nước như siro với nước”, và đặt mỗi số vào đúng chỗ của nó.
:::

::: check chk:eqr-proportion
1. $5 : 7 = 15 : 21$ có phải là một tỉ lệ thức đúng không? Hãy dùng phép kiểm tra bằng tích.
2. $4 : 9 = 6 : 13$ có phải là một tỉ lệ thức đúng không?
3. Tìm số hạng còn thiếu: $2 : 5 = ? : 35$.
4. Một công thức dùng 250 g bột mì cho mỗi 2 quả trứng. 7 quả trứng cần bao nhiêu bột mì?
:::
