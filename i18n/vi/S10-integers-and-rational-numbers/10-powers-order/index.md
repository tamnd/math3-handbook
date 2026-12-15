---
title: "Lũy thừa và thứ tự thực hiện các phép tính"
source: content/S10-integers-and-rational-numbers/10-powers-order/index.md
source_hash: "03ddd11f"
translator: agent
reviewed_by: ""
---

Một tế bào trong đĩa nuôi cấy cứ mỗi giờ lại tách thành hai tế bào. Mỗi tế bào mới lại tách đôi một giờ sau đó. Bắt đầu với một tế bào. Sau 1 giờ có 2 tế bào, sau 2 giờ có $2 \times 2 = 4$, và sau 3 giờ có $2 \times 2 \times 2 = 8$. @fig:pwr-opening cho thấy năm giờ đầu tiên. Sau 10 giờ có bao nhiêu tế bào? Và làm sao viết đáp số mà không cần một hàng dài các số 2?

::: figure fig:pwr-opening {fig=s10-pwr-opening width=0.95}
Sau mỗi giờ, số tế bào tăng gấp đôi. Sau 5 giờ có $2 \times 2 \times 2 \times 2 \times 2 = 2^{5} = 32$ tế bào.
:::

Toán học có một cách viết ngắn gọn cho một tích các thừa số bằng nhau. Ta viết $2^{5}$ thay cho $2 \times 2 \times 2 \times 2 \times 2$. Sau 10 giờ có $2^{10} = 1024$ tế bào. Bạn đã gặp cách viết này ở Chương 7, trong các phân tích ra thừa số nguyên tố như $72 = 2^{3} \times 3^{2}$. Chương này đặt tên cho nó và đưa ra các quy tắc của nó, cả với số âm và với phân số.

Một câu hỏi thứ hai đi kèm. $2 + 3 \times 4$ bằng bao nhiêu? Có người nói 20, vì $2 + 3 = 5$ và $5 \times 4 = 20$. Người khác nói 14, vì $3 \times 4 = 12$ và $2 + 12 = 14$. Chỉ một đáp số có thể đúng, nếu không thì một phép tính sẽ mang nghĩa khác nhau với những người đọc khác nhau. Nửa sau của chương đưa ra các quy tắc mà mọi người đều dùng. Nó cho thấy vì sao $-3^{2}$ bằng $-9$ chứ không phải 9.

::: note {for=teachers}
Chương này định nghĩa lũy thừa với số mũ là số tự nhiên lớn hơn hoặc bằng 1 như một phép nhân lặp lại. Số mũ 0 và số mũ âm để dành cho S15. Dấu của một lũy thừa của số âm suy ra từ việc đếm các thừa số âm ở Chương 5. Thứ tự thực hiện các phép tính là một quy ước, và chương này nói rõ điều đó. Nó không phải là một quy luật tự nhiên, mà là một thỏa thuận chung giúp mỗi biểu thức chỉ mang nghĩa một số. Các chứng minh ở nửa sau nói về những gì suy ra từ quy ước, chẳng hạn $-a^{2} = (-1) \times a^{2}$. Các lỗi thường gặp là đọc $2^{5}$ thành $2 \times 5$, tính $-3^{2}$ ra 9, và tính từ trái sang phải mà không để ý đến các phép tính. Người học cũng hay bỏ mất các dấu ngoặc mà một gạch phân số hoặc một chiếc máy tính bỏ túi cần đến.
:::

## Mục tiêu

Sau chương này bạn có thể:

- viết một tích các thừa số bằng nhau dưới dạng lũy thừa, và gọi tên cơ số và số mũ của nó;
- tính lũy thừa của số tự nhiên, của số âm, của phân số và của 10;
- xác định dấu của một lũy thừa của số âm từ số mũ của nó;
- dùng thứ tự thực hiện các phép tính, với dấu ngoặc, lũy thừa và bốn phép tính;
- phân biệt $-3^{2}$ với $(-3)^{2}$, và nhập đúng các phép tính dài vào máy tính bỏ túi.

## Trước khi bắt đầu

Bạn cần các quy tắc dấu của phép nhân ở Chương 5, và đặc biệt là sự kiện một tích có số lẻ thừa số âm thì là số âm. Bạn cần [[factorization-into-primes|phân tích ra thừa số nguyên tố]] ở Chương 7, và [[rational-number-on-line|các số hữu tỉ]] ở Chương 9. Từ các cuốn sách trước, bạn cần bốn phép tính với số tự nhiên, phân số và số thập phân, và cách dùng dấu ngoặc.
