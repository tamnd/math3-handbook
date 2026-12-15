---
title: "Phần trăm của một đại lượng"
source: content/S9-ratio-and-rate/06-percent/03-percent-of-a-quantity.md
source_hash: "b0fd8e5f"
translator: agent
reviewed_by: ""
---

Một túi có 240 g gạo, và Mai nấu 30 % số gạo đó. Mai nấu bao nhiêu gam? Đáp số là một phần của một tổng thể mà bạn đã biết. Thanh phần trăm cho thấy phần, tổng thể và các phần trăm trên một hình.

## Thanh phần trăm

::: definition def:pct-percent-bar (Thanh phần trăm) {lean="none: the name of a picture; the propositions of this chapter state the facts about the numbers"}
Một **thanh phần trăm** là một thanh cho một tổng thể, với một trục số kép dọc theo nó. Các phần trăm từ 0 % đến 100 % nằm ở trên thanh, và các lượng từ 0 đến tổng thể nằm ở dưới thanh. Phần được tô màu từ 0 đến phần trăm của nó.
:::

Một thanh phần trăm là một trục số kép, nên các quy tắc của @sec:two-scales vẫn đúng. 0 % nằm trên 0, 100 % nằm trên tổng thể, và các bước phần trăm bằng nhau nằm trên các bước lượng bằng nhau. @fig:pct-bar cho thấy túi gạo.

::: figure fig:pct-bar {fig=s9-pct-bar width=1}
Thanh phần trăm cho một túi 240 g gạo. 100 % nằm trên 240 g. 10 % là một phần mười của thanh, nằm trên 24 g. Phần được tô màu là 30 %, ba bước 10 %, nằm trên 72 g.
:::

10 % là một phần mười của tổng thể, nên 10 % của 240 g là $240 \div 10 = 24$ g. 30 % là 3 bước 10 %, nên nó là $3 \times 24 = 72$ g. Mai nấu 72 g gạo.

## Theo các bước

Các bước 10 %, 5 % và 1 % đưa bạn tới mọi phần trăm nguyên. 10 % là tổng thể chia cho 10, 5 % là một nửa của 10 %, và 1 % là tổng thể chia cho 100. @fig:pct-steps tìm 35 % của 60 theo cách này.

::: figure fig:pct-steps {fig=s9-pct-steps width=1}
35 % của 60 theo các bước. 10 % của 60 là 6, nên 30 % là 18. 5 % là một nửa của 10 %, tức là 3. Vậy 35 % là $18 + 3 = 21$.
:::

Các bước dùng @prop:dnl-add: một bước 30 % và một bước 5 % nối tiếp nhau nằm trên 18 và 3, nên 35 % nằm trên $18 + 3 = 21$. Các bước cũng cho một cách kiểm tra độ lớn: 35 % lớn hơn một phần ba một chút, và 21 lớn hơn một phần ba của 60 một chút.

::: example ex:pct-steps-tip (Một phần của giá tiền)
Một chiếc áo khoác có giá 80. Một cửa hàng trả lại 15 % của giá tiền dưới dạng một thẻ quà tặng. Thẻ quà tặng trị giá bao nhiêu?

10 % của 80 là 8. 5 % là một nửa của số đó, 4. Vậy 15 % là $8 + 4 = 12$. Thẻ quà tặng trị giá 12.
:::

::: example ex:pct-steps-one (Các bước 1 %)
Hãy tìm 23 % của 300 kg.

1 % của 300 kg là $300 \div 100 = 3$ kg. 10 % là 30 kg, nên 20 % là 60 kg. 3 % là $3 \times 3 = 9$ kg. Vậy 23 % là $60 + 9 = 69$ kg.
:::

## Bằng một phép nhân

Các bước dùng được, nhưng một quy tắc nhanh hơn khi các số khó tính.

::: proposition prop:pct-of (Phần trăm của một đại lượng)
$p\,\%$ của một đại lượng $x$ là $\tfrac{p}{100} \times x$.
:::

::: proof
Vẽ thanh phần trăm của $x$. Đó là một trục số kép với cặp đã biết 100 trên $x$. Theo @prop:dnl-same-ratio, lượng nằm dưới phần trăm $p$ là $\tfrac{x}{100} \times p$. Đây cũng là số $\tfrac{p}{100} \times x$, vì cả hai đều là $p \times x \div 100$.
:::

Vậy 30 % của 240 g là $\tfrac{30}{100} \times 240 = 0.3 \times 240 = 72$ g, giống như các bước đã cho. Với một số thập phân: 17 % của 450 g là $0.17 \times 450 = 76.5$ g.

::: example ex:pct-over-100 (Nhiều hơn tổng thể)
Một cái cây trước đây cao 40 cm. Bây giờ nó cao bằng 125 % chiều cao đó. Bây giờ cây cao bao nhiêu?

125 % của 40 cm là $1.25 \times 40 = 50$ cm. Phần trăm lớn hơn 100, nên đáp số lớn hơn 40 cm, đúng như phải thế.
:::

## Đổi chỗ phần trăm

Đây là một sự thật làm cho một số bài toán trở nên dễ. 8 % của 50 là bao nhiêu? Hãy nhìn theo cách khác: 50 % của 8 là bao nhiêu? Một nửa của 8 là 4. @fig:pct-swap cho thấy hai đáp số bằng nhau.

::: figure fig:pct-swap {fig=s9-pct-swap width=1}
Hai thanh phần trăm có cùng một phần. Trên: tổng thể là 50, và 8 % của nó là 4. Dưới: tổng thể là 8, và 50 % của nó là 4.
:::

::: proposition prop:pct-swap (Đổi chỗ phần trăm và đại lượng)
Với mọi số $p$ và $x$, $p\,\%$ của $x$ bằng $x\,\%$ của $p$.
:::

::: proof
Theo @prop:pct-of, $p\,\%$ của $x$ là $\tfrac{p}{100} \times x = \tfrac{p \times x}{100}$, và $x\,\%$ của $p$ là $\tfrac{x}{100} \times p = \tfrac{x \times p}{100}$. Các tích $p \times x$ và $x \times p$ bằng nhau, nên hai số đó bằng nhau.
:::

Vậy 4 % của 75 là 75 % của 4, tức là 3. Và 12 % của 25 là 25 % của 12, một phần tư của 12, tức là 3.

::: pitfall pit:pct-not-subtract (Một phần trăm không phải là một số để trừ)
Leo muốn tìm 20 % của 60 và viết $60 - 20 = 40$. Điều này sai. Một phần trăm là một tỉ số với 100, không phải một lượng của đại lượng. 20 % của 60 là $\tfrac{20}{100} \times 60 = 12$. Nếu Leo muốn tìm phần còn lại sau khi bớt đi 20 %, thì đó là $60 - 12 = 48$, tức là 80 % của 60.
:::

::: check chk:pct-of
1. Hãy tìm 10 %, 5 % và 15 % của 140.
2. Hãy tìm 36 % của 250 m.
3. Hãy dùng phép đổi chỗ để tìm 16 % của 50.
4. Một hộp gạch lát có khối lượng 12 kg. 150 % của khối lượng đó là bao nhiêu?
:::
