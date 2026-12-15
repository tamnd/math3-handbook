---
title: "Tìm tổng thể từ một phần"
source: content/S9-ratio-and-rate/06-percent/04-whole-from-a-part.md
source_hash: "7ce26d79"
translator: agent
reviewed_by: ""
---

Trong một trường học, 30 % học sinh đi bộ đến trường, và có 42 học sinh đi bộ. Trường có bao nhiêu học sinh? Ở đây bạn biết một phần và phần trăm của nó, và bạn cần tìm tổng thể. Bạn có thể làm ngược lại trên thanh phần trăm.

## Làm ngược lại trên thanh

@fig:pct-whole cho thấy thanh phần trăm. Phần 42 nằm dưới 30 %, và tổng thể nằm dưới 100 % là số chưa biết.

::: figure fig:pct-whole {fig=s9-pct-whole width=1}
Tìm tổng thể từ một phần. 30 % số học sinh là 42 học sinh. 10 % là một phần ba của 30 %, nên nó là một phần ba của 42, tức là 14. Tổng thể, nằm dưới 100 %, là 10 bước 14.
:::

Đi về 10 %: 30 % là 3 bước 10 %, nên một bước là $42 \div 3 = 14$ học sinh. Tổng thể là 10 bước 10 %, nên nó là $10 \times 14 = 140$ học sinh. Kiểm tra: 30 % của 140 là $0.3 \times 140 = 42$.

[[ratio-table|Bảng tỉ số]] của @fig:pct-table cho thấy cùng các bước đi đó. Bảng có ích khi thanh sẽ quá chật.

::: figure fig:pct-table {fig=s9-pct-table width=0.8}
Cùng bài toán đó trong một bảng tỉ số. Chia cả hai hàng cho 3 để đi từ 30 % đến 10 %, rồi nhân cả hai hàng với 10 để đi từ 10 % đến 100 %.
:::

## Quy tắc

::: proposition prop:pct-whole (Tìm tổng thể từ một phần)
Một phần $a$ là $p\,\%$ của một tổng thể $w$, với $p$ lớn hơn 0. Khi đó $w = a \times \tfrac{100}{p}$, tức là $a \div \tfrac{p}{100}$.
:::

::: proof
Theo @prop:pct-of, $a = \tfrac{p}{100} \times w$. Nhân cả hai vế với $\tfrac{100}{p}$: $a \times \tfrac{100}{p} = \tfrac{100}{p} \times \tfrac{p}{100} \times w = w$. Nhân với $\tfrac{100}{p}$ cũng là chia cho $\tfrac{p}{100}$, nên ta có dạng thứ hai.
:::

Với trường học: $w = 42 \times \tfrac{100}{30} = 42 \div 0.3 = 140$. Các bước trên thanh làm cùng việc đó bằng hai bước đi: chia cho 3, rồi nhân với 10.

::: example ex:pct-whole-1 (Một bể nước)
Một bể đầy 40 %, và nó chứa 18 L nước. Khi đầy, bể chứa bao nhiêu nước?

Trên thanh, 40 % nằm trên 18 L. 10 % là một phần tư của 40 %, nên nó là $18 \div 4 = 4.5$ L. Bể đầy là 10 bước, $10 \times 4.5 = 45$ L. Bằng quy tắc: $18 \div 0.4 = 45$ L.
:::

::: example ex:pct-whole-2 (Phần còn lại)
Leo đã đọc 65 % một cuốn sách, và còn 84 trang chưa đọc. Cuốn sách có bao nhiêu trang?

Các trang còn lại là $100 - 65 = 35$ % của cuốn sách. Vậy 35 % là 84 trang. 5 % là một phần bảy của 35 %, nên nó là $84 \div 7 = 12$ trang. Cuốn sách là 20 bước 5 %, nên nó có $20 \times 12 = 240$ trang. Kiểm tra: 65 % của 240 là 156, và $156 + 84 = 240$.
:::

Trong @ex:pct-whole-2, con số trong câu chuyện thuộc về các trang còn lại, không phải các trang Leo đã đọc. Trước khi làm ngược lại, hãy ghép mỗi số với phần trăm của nó.

::: pitfall pit:pct-wrong-whole (Đừng lấy phần trăm của phần)
30 % số học sinh đi bộ, và có 42 học sinh đi bộ. Mai tìm 30 % của 42, tức là 12.6, và cộng nó vào 42. Điều này sai: 42 là phần, không phải tổng thể, nên không phải là số để lấy 30 %. Tổng thể là số chưa biết. Hãy làm ngược lại: một bước 10 % là $42 \div 3 = 14$, và tổng thể là $10 \times 14 = 140$. Một phép kiểm tra giúp ích: tổng thể phải lớn hơn phần khi phần trăm nhỏ hơn 100.
:::

::: check chk:pct-whole
1. 20 % của một số là 15. Số đó là bao nhiêu?
2. Một cái bình chứa 1.2 L khi nó đầy 60 %. Khi đầy, bình chứa bao nhiêu?
3. Trong một bài kiểm tra, Mai được 75 % số điểm, và Mai mất 10 điểm. Bài kiểm tra có tổng cộng bao nhiêu điểm?
:::
