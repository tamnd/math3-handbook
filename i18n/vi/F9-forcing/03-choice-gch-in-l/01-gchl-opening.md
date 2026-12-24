---
title: "Một số thực xuất hiện khi nào?"
source: content/F9-forcing/03-choice-gch-in-l/01-gchl-opening.md
source_hash: "bd10477d"
translator: agent
reviewed_by: ""
---

Giả sử $\mathbf{V} = \mathbf{L}$. Khi đó mỗi tập có một ngày sinh: tầng mà tại đó tập ấy xuất hiện trong phân cấp $L_\alpha$. Các tập số tự nhiên cũng vậy. Ngày sinh muộn nhất của một tập như thế là khi nào?

Trong chương này, nếu không nói gì khác, một *số thực* là một tập con của $\omega$. Tập tất cả các số thực là $\mathcal{P}(\omega)$, và lực lượng của tập này là $\mathfrak{c} = 2^{\aleph_0}$ (@prop:crd-continuum).

## Số thực mới xuất hiện mãi

Các tập số hữu hạn thuộc $L_\omega = V_\omega$. Những tập vô hạn đầu tiên xuất hiện trong $L_{\omega + 1}$: tập các số chẵn, tập các số nguyên tố, và mọi tập khác mà số học định nghĩa được (@prop:cstr-arithmetical). Trong $L_{\omega + 2}$ ta tìm thấy tập $\mathrm{Tr}$ các mã của những câu đúng của số học. Tập này không thuộc $L_{\omega + 1}$.

Bây giờ ta đếm. Với một số thứ tự vô hạn $\alpha$, tầng $L_\alpha$ có lực lượng $|\alpha|$ (@prop:cstr-levels). Vậy với $\alpha$ đếm được, tầng $L_\alpha$ đếm được, và nó chỉ chứa đếm được số thực. Theo định lý Cantor, $\mathcal{P}(\omega)$ không đếm được. Vậy sau mỗi tầng đếm được vẫn còn thiếu một số thực nào đó, và số thực ấy phải xuất hiện muộn hơn.

Muộn hơn bao lâu? Phép đếm để ngỏ hai trường hợp.

1. Mỗi số thực xuất hiện ở một tầng đếm được. Khi đó các số thực mới xuất hiện hết lần này đến lần khác ở phía dưới $\omega_1$, và không có số thực mới nào xuất hiện ở $\omega_1$ hay muộn hơn.
2. Có một số thực chỉ xuất hiện sau tầng $\omega_1$. Khi đó nó không thuộc tầng nào trong số $\aleph_1$ tầng đếm được.

Một định nghĩa của một số thực có thể dùng các tham số. Vì vậy trường hợp thứ hai không vô lý. Lấy một tầng lớn, chẳng hạn $L_\alpha$ với $\alpha = \omega_5 + 7$. Một công thức trên $L_\alpha$ có thể nói về các tập không đếm được trong $L_\alpha$, và nhờ các tập đó có thể định nghĩa một tập số tự nhiên. Vì sao tập số này lại phải định nghĩa được ở cả một tầng đếm được?

## Câu trả lời quyết định điều gì

Trong trường hợp 1, mọi số thực đều thuộc $L_{\omega_1}$. Tập này chỉ có $\aleph_1$ phần tử. Vậy $\mathfrak{c} \le \aleph_1$, và [[continuum-hypothesis|giả thuyết continuum]] đúng (@def:cof-ch). Trong trường hợp 2, ta không biết gì về $\mathfrak{c}$.

Câu hỏi ấy cũng xuất hiện ở cao hơn một bậc. Mỗi tập con của $\omega_1$ xuất hiện ở một tầng nào đó. Nếu tất cả chúng xuất hiện trước tầng $\omega_2$ thì có nhiều nhất là $\aleph_2$ tập con như vậy, và $2^{\aleph_1} = \aleph_2$. Vậy một câu trả lời tốt chung cho mọi bản số vô hạn $\kappa$ sẽ chứng minh toàn bộ [[generalized-continuum-hypothesis|giả thuyết continuum suy rộng]] (@def:cof-gch) với giả thiết $\mathbf{V} = \mathbf{L}$.

Gödel tìm ra câu trả lời này vào năm 1938. Ý tưởng ngắn gọn, và nó là công cụ chính của chương này. Một số thực có thể xuất hiện lần đầu trong một thế giới lớn $L_\delta$. Ta chọn một phần đếm được $X$ của thế giới này, sao cho phần này chứa số thực đó, và những câu đúng trong thế giới lớn vẫn đúng trong nó. Sau đó ta dồn $X$ lại để không còn chỗ hổng nào. Số thực không thay đổi, và thế giới nhỏ lại là một trong các tầng.

::: check chk:gchl-opening
1. Có một $\alpha$ đếm được sao cho mỗi số thực trong $\mathbf{L}$ đều thuộc $L_\alpha$ không? Giả sử $\mathbf{V} = \mathbf{L}$.
2. Tầng $L_{\omega_1}$ chứa nhiều nhất là bao nhiêu số thực?
3. Tầng $L_{\omega + 1}$ chứa đếm được số thực. Có thể suy ra điều này từ việc chỉ có đếm được công thức không? Còn các tham số thì sao?
:::
