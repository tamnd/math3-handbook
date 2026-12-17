---
title: Sàng Eratosthenes
source: content/S4-big-numbers/09-prime-numbers/03-prime-sieve.md
source_hash: "81d043a1"
translator: agent
reviewed_by: ""
---

Kiểm tra từng số một thì mất nhiều thời gian. Có một cách nhanh hơn để tìm mọi số nguyên tố đến 100. Cách đó gọi là sàng Eratosthenes. Cái sàng là một dụng cụ nhà bếp có các lỗ nhỏ: bột lọt qua, còn các cục vón ở lại trong sàng. Trong cái sàng này, các hợp số rơi ra ngoài, còn các số nguyên tố ở lại.

## Sàng đến 30

Hãy bắt đầu với một cái sàng nhỏ, trên các số từ 1 đến 30. @fig:prime-sieve-steps vẽ các bước.

::: figure fig:prime-sieve-steps {fig=s4-prime-sieve-steps width=1}
Sàng trên các số từ 1 đến 30. (a) Gạch bỏ 1, khoanh tròn 2, và gạch bỏ các bội khác của 2. (b) Khoanh tròn 3 và gạch bỏ các bội của nó. (c) Khoanh tròn 5 và gạch bỏ 25. (d) Các số còn lại là các số nguyên tố.
:::

1. Gạch bỏ 1, vì nó không phải là số nguyên tố.
2. Số đầu tiên còn lại là 2. Hãy khoanh tròn nó: nó là số nguyên tố. Rồi cứ cách một số lại gạch bỏ một số sau nó: 4, 6, 8, và cứ thế. Đó là các bội của 2, và chúng không phải là số nguyên tố.
3. Số tiếp theo còn lại là 3. Hãy khoanh tròn nó. Cứ cách hai số lại gạch bỏ một số sau nó: 6, 9, 12, và cứ thế. Có những số đã bị gạch bỏ rồi, chẳng hạn 6 và 12.
4. Số tiếp theo còn lại là 5, vì 4 đã bị gạch bỏ. Hãy khoanh tròn nó, và gạch bỏ các bội của nó. Chỉ có 25 là số mới.
5. Số tiếp theo còn lại là 7. Bội mới đầu tiên của nó là $7 \times 7 = 49$, đã vượt quá 30. Vậy bạn có thể dừng lại. Mọi số còn lại đều là số nguyên tố.

Các số nguyên tố đến 30 là 2, 3, 5, 7, 11, 13, 17, 19, 23 và 29. Có mười số như vậy.

Vì sao mỗi số được khoanh tròn phải là số nguyên tố? Khi bạn đi đến nó, nó chưa bị gạch bỏ. Vậy nó không phải là bội của số nhỏ hơn nào còn lại. Nó không có thừa số nào nằm giữa 1 và chính nó, nên nó là số nguyên tố.

## Sàng đến 100

Hãy vẽ một bảng 100 số và làm như vậy. Gạch bỏ 1. Rồi gạch bỏ các bội của 2, của 3, của 5 và của 7. @fig:prime-sieve cho thấy kết quả.

::: figure fig:prime-sieve {fig=s4-prime-sieve width=0.8}
Sàng Eratosthenes trên các số từ 1 đến 100. 25 số nguyên tố được tô màu, còn các số khác bị gạch bỏ.
:::

Có 25 số nguyên tố đến 100:

$$
2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97.
$$

Hãy nhìn các cột của bảng. Sau hàng đầu tiên, các số nguyên tố chỉ nằm trong các cột của 1, 3, 7 và 9. Các cột khác chứa các số chẵn hoặc các bội của 5.

## Vì sao ta có thể dừng lại sau 7

Vì sao chỉ cần gạch bỏ các bội của 2, 3, 5 và 7 là đủ? Còn các bội của 11 hoặc 13 thì sao? Hãy nhìn @fig:prime-square-10.

::: figure fig:prime-square-10 {fig=s4-prime-square-10 width=1}
(a) 91 viên gạch của $7 \times 13$: cạnh ngắn là 7. (b) Một hình vuông 10 nhân 10 có 100 viên gạch. Một hình vuông 11 nhân 11, vẽ bằng nét đứt, có 121 viên gạch, nhiều hơn 100.
:::

::: proposition prop:prime-stop-at-7 (Dừng lại sau 7)
Mọi hợp số đến 100 đều là bội của 2, 3, 5 hoặc 7.
:::

::: proof (Vì sao điều này đúng)
Lấy một hợp số đến 100. Các viên gạch của nó xếp được một hình chữ nhật có từ 2 hàng trở lên. Hãy nhìn cạnh ngắn của hình chữ nhật. Nếu cả hai cạnh đều từ 11 trở lên thì hình chữ nhật có ít nhất $11 \times 11 = 121$ viên gạch, như trong @fig:prime-square-10 (b). Như vậy là nhiều hơn 100. Vậy cạnh ngắn nhỏ hơn hoặc bằng 10, và nó ít nhất là 2. Số đó là một bội của cạnh ngắn này. Nếu cạnh ngắn là 2, 3, 5 hoặc 7 thì ta xong. Ví dụ, 91 xếp được 7 hàng, mỗi hàng 13 viên, nên nó là một bội của 7. Nếu nó là 4, 6, 8 hoặc 10 thì cạnh ngắn là 2 nhân với một số, nên cả số đó là một bội của 2. Ví dụ, $4 \times 13 = 2 \times 2 \times 13$. Nếu cạnh ngắn là 9 thì theo cách tương tự, số đó là một bội của 3. Vậy số đó là một bội của 2, 3, 5 hoặc 7, và cái sàng gạch bỏ nó.
:::

::: example ex:prime-91 (91 có phải là số nguyên tố không?)
Nhiều người nghĩ rằng 91 là số nguyên tố. Có đúng không?

*Đáp án.* 91 là số lẻ, nên 2 không phải là thừa số. $91 \div 3 = 30$ dư 1, nên 3 không phải là thừa số. Nó không có chữ số tận cùng là 0 hoặc 5, nên 5 không phải là thừa số. Nhưng $91 \div 7 = 13$, không có dư. Vậy $91 = 7 \times 13$, và 91 là hợp số. Cái sàng đã gạch bỏ nó vì nó là một bội của 7.
:::

::: pitfall pit:prime-cross-too-early (Đừng gạch bỏ số được khoanh tròn)
Khi gạch bỏ các bội của 3, Lan gạch bỏ luôn cả số 3. Nhưng 3 là số nguyên tố. Khi bạn gạch bỏ các bội của một số nguyên tố, hãy bắt đầu từ 2 nhân với số nguyên tố đó, chứ không phải từ chính số nguyên tố đó.
:::

::: check chk:prime-sieve
1. Viết các số nguyên tố nằm giữa 30 và 50.
2. 77 có phải là số nguyên tố không? Bước nào của cái sàng gạch bỏ nó?
3. 97 có phải là bội của 2, 3, 5 hoặc 7 không? Điều đó cho bạn biết gì?
:::
