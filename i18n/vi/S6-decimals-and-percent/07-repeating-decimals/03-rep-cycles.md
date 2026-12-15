---
title: "Vì sao các chữ số lặp lại"
source: content/S6-decimals-and-percent/07-repeating-decimals/03-rep-cycles.md
source_hash: "3c554697"
translator: agent
reviewed_by: ""
---

Với $\frac{1}{3}$, cùng một chữ số đến lặp đi lặp lại. Các phân số khác lặp lại một nhóm chữ số dài hơn. Kim chia 1 cho 7 và viết các số dư bằng một màu khác. Hãy nhìn @fig:rep-long-seven.

::: figure fig:rep-long-seven {fig=s6-rep-long-seven width=0.42}
Phép chia theo cột $1 \div 7$. Các số dư là 3, 2, 6, 4, 5 và rồi 1. Số dư 1 là số mà Kim bắt đầu.
:::

## Theo dõi các số dư

Sau sáu bước, số dư lại là 1. Lúc đầu Kim có 1 đơn vị, tức là 10 phần mười. Bây giờ bạn ấy có 1 phần triệu, tức là 10 phần mười triệu. Bạn ấy lại chia 10 cho 7, nên bước này giống bước đầu, nên chữ số tiếp theo lại là 1, rồi 4, 2, 8, 5 và 7. Vậy
$$\frac{1}{7} = 0.142857142857\ldots = 0.\overline{142857}.$$

Ta có thể vẽ các số dư trên một vòng tròn. Hãy nhìn @fig:rep-cycle.

::: figure fig:rep-cycle {fig=s6-rep-cycle width=0.42}
Các số dư của $1 \div 7$ trên một vòng tròn. Mỗi mũi tên là một bước của phép chia theo cột. Số trên mũi tên là chữ số mà bước đó viết vào thương.
:::

Mỗi bước đi từ một số dư đến số dư tiếp theo. Hãy bắt đầu ở 1 và đi vòng quanh: các mũi tên cho các chữ số 1, 4, 2, 8, 5, 7, và rồi bạn trở lại 1.

::: proposition prop:rep-repeat (Một phép chia theo cột kết thúc hoặc lặp lại)
Hãy chia một số tự nhiên cho một số tự nhiên $n$ bằng phép chia theo cột, và chia tiếp qua dấu thập phân. Khi đó các chữ số của thương hoặc kết thúc, hoặc lặp lại. Nhóm chữ số lặp lại có nhiều nhất $n - 1$ chữ số.
:::

::: proof (Vì sao lại như vậy)
Sau khi ta dùng hết các chữ số của số bị chia, mỗi bước viết một chữ số 0 bên cạnh số dư và chia cho $n$. Vậy mỗi bước chỉ phụ thuộc vào số dư trước nó. Một số dư luôn nhỏ hơn $n$: nó là một trong các số $0, 1, 2, \ldots, n - 1$. Nếu một số dư bằng 0, phép chia kết thúc. Nếu không, chỉ có $n - 1$ số dư có thể xuất hiện. Vậy sau nhiều nhất $n - 1$ bước, một số dư xuất hiện lần thứ hai. Từ đó, các bước giống như trước, nên các chữ số lặp lại. Ở giữa có nhiều nhất $n - 1$ bước, nên nhóm chữ số lặp lại có nhiều nhất $n - 1$ chữ số.
:::

Với $n = 7$, nhóm có nhiều nhất 6 chữ số, và $\frac{1}{7}$ dùng hết cả 6. Với $n = 3$, nhóm có nhiều nhất 2 chữ số, và $\frac{1}{3}$ chỉ dùng 1.

## Các phần bảy khác

Vòng tròn cũng cho các phần bảy khác. Với $\frac{2}{7}$, phép chia theo cột bắt đầu với số dư 2 ở bước đầu tiên. Hãy bắt đầu ở 2 trên vòng tròn và đi vòng quanh.

::: example ex:rep-two-sevenths (Hai phần bảy)
Với $\frac{2}{7}$, hãy bắt đầu ở 2 trên @fig:rep-cycle. Các mũi tên cho các chữ số 2, 8, 5, 7, 1, 4, và rồi bạn trở lại 2. Vậy $\frac{2}{7} = 0.\overline{285714}$. Nó có cùng sáu chữ số như $\frac{1}{7}$, theo cùng thứ tự quanh vòng tròn, nhưng bắt đầu ở một chỗ khác.
:::

## Khi nhóm chữ số bắt đầu muộn hơn

Nhóm chữ số lặp lại không phải lúc nào cũng bắt đầu ngay sau dấu thập phân.

Hãy nhìn phép chia theo cột 1 cho 6 ở @fig:rep-sixth.

::: figure fig:rep-sixth {fig=s6-rep-sixth width=0.42}
Phép chia theo cột $1 \div 6$. Số dư đầu tiên là 4, và rồi ở mỗi bước số dư lại là 4.
:::

::: example ex:rep-sixth (Một phần sáu)
Hãy tìm $\frac{1}{6}$. 10 phần mười chia cho 6 được 1 phần mười, dư 4 phần mười. 40 phần trăm chia cho 6 được 6 phần trăm, dư 4 phần trăm. Số dư 4 lại xuất hiện, nên chữ số 6 lặp lại. Vậy $\frac{1}{6} = 0.1666\ldots = 0.1\overline{6}$. Gạch ngang chỉ ở trên chữ số 6, vì chữ số 1 không lặp lại. Chú ý rằng $0.\overline{16}$ là một số khác: $0.161616\ldots$
:::

::: example ex:rep-eleventh (Một phần mười một)
Hãy tìm $\frac{1}{11}$. 10 phần mười chia cho 11 được 0 phần mười, dư 10 phần mười. 100 phần trăm chia cho 11 được 9 phần trăm, dư 1 phần trăm. Số dư 1 lại là điểm bắt đầu. Vậy $\frac{1}{11} = 0.090909\ldots = 0.\overline{09}$. Nhóm chữ số lặp lại là 09, có hai chữ số.
:::

::: pitfall pit:rep-stop-early (Đừng dừng quá sớm)
Ben chia 1 cho 7 và được 0.142. “Không có chữ số nào xuất hiện lại,” bạn ấy nói, “vậy số thập phân này không lặp lại.” Nhưng bạn ấy đã dừng sau ba bước. Nhóm chữ số lặp lại của $\frac{1}{7}$ có sáu chữ số. Để tìm nhóm đó, đừng nhìn các chữ số. Hãy nhìn các số dư, và chia tiếp cho đến khi một số dư xuất hiện lần thứ hai.
:::

::: check chk:rep-cycles
1. Hãy tìm $\frac{1}{12}$ bằng một phép chia theo cột. Số dư nào xuất hiện lại? Viết số thập phân với gạch ngang trên.
2. Dùng @fig:rep-cycle để viết $\frac{5}{7}$ thành một số thập phân vô hạn tuần hoàn.
3. Khi bạn chia cho 9, nhóm chữ số lặp lại có thể có nhiều nhất bao nhiêu chữ số?
:::
