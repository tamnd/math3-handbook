---
title: Số và hình
source: content/S11-expressions-and-equations/09-word-problems/03-numbers-and-shapes.md
source_hash: "8ee9a5fa"
translator: agent
reviewed_by: ""
---

Có những bài toán nói về các số theo một quy luật, hoặc về các cạnh và các góc của một hình. Những điều bạn biết về các số hay về hình cho ta phương trình.

## Các số liên tiếp

Ba số tự nhiên [[consecutive-integers|liên tiếp]] có tổng là 72. Đó là những số nào? @fig:wor-consecutive biểu diễn chúng trên trục số.

::: figure fig:wor-consecutive {fig=s11-wor-consecutive width=0.75}
Ba số liên tiếp là ba số đứng cạnh nhau trên trục số: $n$, $n + 1$ và $n + 2$. Với tổng 72, đó là 23, 24 và 25.
:::

::: example ex:wor-consecutive (Ba số liên tiếp)
Bước 1. Gọi $n$ là số nhỏ nhất trong ba số. Khi đó hai số kia là $n + 1$ và $n + 2$.

Bước 2. Tổng của chúng là 72, nên $n + (n + 1) + (n + 2) = 72$, tức là $3n + 3 = 72$.

Bước 3. Trừ 3: $3n = 69$. Chia cho 3: $n = 23$.

Bước 4. Ba số đó là 23, 24 và 25. Thử lại: $23 + 24 + 25 = 72$.
:::

Bạn được chọn số nào để đặt tên. Nếu $m$ là số ở giữa thì ba số là $m - 1$, $m$ và $m + 1$. Tổng của chúng là $3m = 72$, nên $m = 24$. Mô hình này ngắn hơn, và nó cho cùng ba số đó.

Phương trình $n + n + n = 72$ không phải là mô hình của câu chuyện này. Nó nói rằng cả ba số đều bằng nhau. Nghiệm $n = 24$ của nó cho $24 + 24 + 24$, và các số này không liên tiếp.

## Chu vi

Một hình chữ nhật có chiều dài hơn chiều rộng 4 cm, và chu vi là 40 cm. Chiều rộng và chiều dài của nó là bao nhiêu? @fig:wor-rectangle vẽ hình chữ nhật đúng tỉ lệ.

::: figure fig:wor-rectangle {fig=s11-wor-rectangle width=0.5}
Hình chữ nhật có chiều rộng $w = 8$ cm và chiều dài $w + 4 = 12$ cm. Bốn cạnh cộng lại bằng chu vi, 40 cm.
:::

::: example ex:wor-rectangle (Hình chữ nhật biết chu vi)
Bước 1. Gọi $w$ là chiều rộng, tính bằng xăng-ti-mét. Khi đó chiều dài là $w + 4$ xăng-ti-mét.

Bước 2. Chu vi gồm hai chiều rộng và hai chiều dài, nên $2w + 2(w + 4) = 40$.

Bước 3. Khai triển và thu gọn: $4w + 8 = 40$. Trừ 8: $4w = 32$. Chia cho 4: $w = 8$.

Bước 4. Hình chữ nhật rộng 8 cm và dài 12 cm. Thử lại: $8 + 12 + 8 + 12 = 40$.
:::

## Góc

Tổng các góc của một tam giác là 180 độ. Trong một tam giác, góc thứ hai gấp đôi góc thứ nhất, và góc thứ ba lớn hơn góc thứ nhất 20 độ. @fig:wor-triangle vẽ tam giác với các góc mà ta tìm được.

::: figure fig:wor-triangle {fig=s11-wor-triangle width=0.6}
Một tam giác có các góc $x$, $2x$ và $x + 20$ độ, vẽ với $x = 40$. Ba góc là 40, 80 và 60 độ.
:::

::: example ex:wor-triangle (Ba góc)
Bước 1. Gọi $x$ là số đo góc thứ nhất, tính bằng độ. Hai góc kia là $2x$ và $x + 20$ độ.

Bước 2. Tổng các góc là 180 độ, nên $x + 2x + (x + 20) = 180$, tức là $4x + 20 = 180$.

Bước 3. Trừ 20: $4x = 160$. Chia cho 4: $x = 40$.

Bước 4. Các góc là 40, 80 và 60 độ. Thử lại: $40 + 80 + 60 = 180$.
:::

::: pitfall pit:wor-impossible (Mô hình có thể cho thấy câu chuyện không thể xảy ra)
Một hình chữ nhật có chiều dài hơn chiều rộng 12 cm, và chu vi là 20 cm. Mô hình $2w + 2(w + 12) = 20$ cho $4w + 24 = 20$ và $w = -1$. Chiều rộng không thể là $-1$ cm, nên không có hình chữ nhật nào hợp với câu chuyện. Tương tự, ba số tự nhiên liên tiếp không thể có tổng là 70: mô hình $3n + 3 = 70$ cho $n = \frac{67}{3}$, không phải là số tự nhiên. Hãy nói “câu chuyện không có đáp số” và nêu lý do.
:::

::: check chk:wor-shapes
1. Hai số liên tiếp có tổng là 91. Tìm hai số đó.
2. Một hình vuông có chu vi 52 cm. Mỗi cạnh dài bao nhiêu?
3. Một tam giác có hai góc bằng nhau, và góc thứ ba là 30 độ. Tìm hai góc bằng nhau đó.
4. Ba số tự nhiên liên tiếp có thể có tổng là 100 không? Nêu lý do.
:::
