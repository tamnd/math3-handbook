---
title: Các phương pháp cho bài toán olympic
source: content/T1-elementary-number-theory/12-olympiad-methods/index.md
source_hash: "7920146a"
translator: agent
reviewed_by: ""
---

Bài 6 của kỳ thi olympic năm 1988 hỏi điều này: nếu $a$ và $b$ là các số nguyên dương và $ab + 1$ chia hết $a^2 + b^2$, hãy chứng tỏ rằng thương là một số chính phương [@imo1988]. Hãy thử $(a, b) = (30, 8)$. Khi đó $a^2 + b^2 = 964 = 4 \cdot 241$ và $ab + 1 = 241$, nên thương là $k = 4$. Cố định $b = 8$ và đọc $a^2 - 32a + (64 - 4) = 0$ như một phương trình bậc hai theo $a$. Tổng các nghiệm của nó là 32, nên $a = 2$ là nghiệm kia, và $(2, 8)$ cho cùng thương. Bây giờ cố định $a = 2$: các nghiệm của $b^2 - 8b + 0 = 0$ là $8$ và $0$. Cặp $(2, 0)$ cho $k = 2^2 + 0^2 = 4$, một số chính phương. @fig:oly-opening vẽ các bước nhảy.

::: figure fig:oly-opening {fig=t1-oly-opening width=0.55}
Các cặp với $(a^2 + b^2)/(ab + 1) = 4$ nằm trên đường cong $a^2 - 4ab + b^2 = 4$. Mỗi mũi tên thay một thành phần bằng nghiệm kia của phương trình bậc hai theo thành phần đó. Từ $(30, 8)$, các bước nhảy dẫn đến $(2, 8)$ và đến $(2, 0)$, và từ $(8, 30)$ đến $(8, 2)$ và đến $(0, 2)$. Ở cuối, một thành phần bằng 0, và thương là bình phương của thành phần kia.
:::

Chương này tập hợp các công cụ mà các bài toán olympic về số học dùng đi dùng lại. Phần lớn chúng làm sắc nét các kết quả của những chương trước. Cấp kiểm soát các ước nguyên tố của $a^n - 1$. Bổ đề nâng lũy thừa cho lũy thừa chính xác của $p$ trong $a^n - b^n$. Bước nhảy Vi-ét chạy một phép xuống thang trên một phương trình bậc hai. Định lý Zsigmondy cho một ước nguyên tố mới của $a^n - b^n$ với mỗi $n$. Một môđun tốt loại một phương trình chỉ trong một dòng. Mục cuối cùng giải chín bài toán của kỳ thi Olympic Toán học Quốc tế bằng các công cụ này.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng cấp của $a$ modulo $p$ để tìm các ước nguyên tố của $a^n \pm 1$;
- tính $v_p(a^n - b^n)$ bằng bổ đề nâng lũy thừa, kể cả với $p = 2$;
- giải các bài toán Diophantus bậc hai bằng bước nhảy Vi-ét, và sinh ra các bộ ba Markov;
- phát biểu định lý Zsigmondy, chứng minh nó cho $a^n - 1$ với $a \geq 3$, và dùng nó;
- chọn một môđun cho một phương trình có các lũy thừa bậc $k$;
- tìm ra các phương pháp mà một bài toán mới cần.

## Kiến thức cần có

Từ F1, bạn cần định lý Fermat (@thm:fermat-little). Từ tập này, bạn cần cấp của một phần tử khả nghịch (@def:ord-order, @prop:ord-divides), hàm Carmichael (@def:ord-carmichael), nguyên lý xuống thang (@prop:dio-descent), định giá $p$-adic (@def:cheb-valuation) và các đa thức chia đường tròn cùng các ước nguyên tố của chúng (@def:cheb-cyclotomic, @prop:cheb-cyclotomic-divisors).
