---
title: Từ lời nói đến chữ cái
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/01-ltr-words.md
source_hash: "f35af7ff"
translator: agent
reviewed_by: ""
---

Ben kể cách bạn ấy đếm số que của một hàng hình vuông: “Lấy số hình vuông. Nhân nó với 3. Rồi cộng thêm 1.” Quy tắc này đúng với mọi hàng. @fig:ltr-words cho thấy quy tắc đó với 1, 2 và 3 hình vuông.

::: figure fig:ltr-words {fig=s8-ltr-words width=1}
Quy tắc của Ben cho các hàng 1, 2 và 3 hình vuông. Số hình vuông thay đổi, còn quy tắc giữ nguyên.
:::

Trong mỗi phép tính ở @fig:ltr-words, phần $\times$ 3 và phần + 1 giữ nguyên. Chỉ có số hình vuông thay đổi. Vì vậy Ben viết quy tắc một lần, với một ô trống cho số hình vuông:

$$\square \times 3 + 1.$$

Để dùng quy tắc, hãy đặt số hình vuông vào ô trống. Với 4 hình vuông: $4 \times 3 + 1 = 13$.

Các nhà toán học dùng một chữ cái thay cho ô trống. Ben chọn chữ cái $n$ cho số hình vuông. Khi đó số que là

$$n \times 3 + 1, \quad \text{hoặc} \quad 3 \times n + 1.$$

Chữ cái $n$ là một số. Nó là số thứ tự của bước trong mẫu, nên nó có thể là 1, 2, 3, 100 hay bất kỳ số thứ tự nào khác. Một quy tắc cho biết số lượng ở một bước bất kỳ từ số thứ tự của bước đó là một **quy tắc tổng quát** của mẫu.

::: example ex:ltr-crosses (Các hình chữ thập của Lan)
Các hình chữ thập của Lan ở @sec:grw-steps có một viên gạch ở giữa và 4 nhánh, mỗi nhánh $n$ viên gạch, ở bước $n$. Bằng lời: “nhân số thứ tự của bước với 4, rồi cộng 1”. Bằng chữ cái: $4 \times n + 1$.
:::

::: example ex:ltr-corners (Các hình góc của Kim)
Các hình góc của Kim có một chấm ở góc và 2 nhánh, mỗi nhánh $n$ chấm. Quy tắc tổng quát là $2 \times n + 1$.
:::

Một quy tắc tổng quát không giống một quy tắc bước. Quy tắc bước của các que nói “bắt đầu từ 4 và mỗi lần cộng 3”. Nó cho bước tiếp theo từ bước ngay trước nó. Quy tắc tổng quát $3 \times n + 1$ cho một bước bất kỳ từ số thứ tự của bước đó, không cần đến các bước trước nó.

::: pitfall pit:ltr-jump-only (Bước nhảy chưa phải là cả quy tắc)
Ben viết quy tắc của các que là “$+ 3$”. Đây chỉ là bước nhảy của dãy. Nó không cho biết dãy bắt đầu từ đâu, và không cho ngay bước 100. Quy tắc tổng quát $3 \times n + 1$ cho biết cả hai điều đó.
:::

::: check chk:ltr-words
1. Hãy nói quy tắc $5 \times n + 2$ bằng lời.
2. Viết quy tắc “nhân số thứ tự của bước với 6, rồi trừ đi 1” bằng chữ cái $n$.
3. Một hàng hình tam giác xếp bằng que cần $2 \times n + 1$ que. 4 hình tam giác cần bao nhiêu que?
:::
