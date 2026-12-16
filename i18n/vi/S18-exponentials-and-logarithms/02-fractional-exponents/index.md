---
title: "Căn và số mũ phân số"
source: content/S18-exponentials-and-logarithms/02-fractional-exponents/index.md
source_hash: "aa7c6b55"
translator: agent
reviewed_by: ""
---

Trong S12, Chương 7, bạn đã tìm cạnh của một bể hình lập phương chứa được $2 \text{ m}^3$. Đó là căn bậc ba của 2, viết là $\sqrt[3]{2}$, khoảng 1.26 m. Trong S15 bạn đã học các lũy thừa $2^3$, $2^0$ và $2^{-3}$, với số mũ nguyên. @fig:rtx-opening cho thấy cái bể và các lũy thừa này của 2.

::: figure fig:rtx-opening {fig=s18-rtx-opening width=1}
(a) Một hình lập phương có thể tích $2 \text{ m}^3$ bên cạnh một hình lập phương có thể tích $1 \text{ m}^3$. Cạnh của nó là $\sqrt[3]{2} \approx 1.26$ m. (b) Các điểm $\left(n, 2^n\right)$ với số mũ nguyên $n$ từ $-2$ đến 2. Điểm rỗng tại $x = \frac{1}{3}$ có chiều cao $\sqrt[3]{2}$. Nó có phải là một lũy thừa của 2 không?
:::

Có lũy thừa nào của 2 cho ta $\sqrt[3]{2}$ không? Quy tắc $\left(a^m\right)^n = a^{mn}$ cho ta một gợi ý. Nếu $2^{1/3}$ có nghĩa, thì $\left(2^{1/3}\right)^3 = 2^{1} = 2$. Vậy $2^{1/3}$ phải là cạnh của cái bể.

Trong chương này ta định nghĩa căn ở mọi bậc: căn bậc hai, căn bậc ba, căn bậc bốn và cao hơn nữa. Ta chứng minh các quy tắc về căn. Sau đó ta cho các lũy thừa $a^{1/n}$ và $a^{m/n}$ một nghĩa với cơ số dương $a$, và ta chứng minh rằng các quy tắc về số mũ vẫn đúng. Ở cuối chương ta thấy vì sao một cơ số âm phải đợi.

::: note {for=teachers}
Căn bậc ba của S12, Chương 7, là mẫu. Mục 1 định nghĩa căn bậc $n$ và đếm số nghiệm của $x^n = c$ khi $n$ chẵn và khi $n$ lẻ. Mục 2 chứng minh các quy tắc về căn từ một sự kiện: căn bậc $n$ dương là duy nhất. Mục 3 cho thấy các quy tắc về số mũ buộc $a^{1/n} = \sqrt[n]{a}$, và Mục 4 định nghĩa $a^{m/n}$ và chứng minh các quy tắc cho số mũ hữu tỉ. Sự tồn tại của căn được lấy từ trục số thực, như S15 đã làm với căn bậc hai; mọi mệnh đề khác đều có chứng minh. Lỗi hay gặp với $(-8)^{1/3}$ và $(-8)^{2/6}$ trong Mục 4 là lý do cuốn sách chỉ dùng số mũ hữu tỉ cho các cơ số dương. Hãy dành thời gian cho nó.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm căn bậc ba và căn bậc $n$, kể cả của số âm khi $n$ lẻ;
2. giải những phương trình như $x^4 = 81$ và $x^5 = -32$, và nói phương trình $x^n = c$ có bao nhiêu nghiệm thực;
3. nhân, chia và rút gọn căn, chẳng hạn $\sqrt[3]{54} = 3\sqrt[3]{2}$;
4. tính lũy thừa với số mũ hữu tỉ, chẳng hạn $8^{2/3} = 4$ và $27^{-1/3} = \frac{1}{3}$;
5. dùng các quy tắc về số mũ cho số mũ hữu tỉ, và giải thích vì sao cơ số phải dương.

## Kiến thức cần có

Từ S12, Chương 7, bạn cần căn bậc ba (@def:sqr-cube-root). Từ S15, Chương 1, bạn cần các lũy thừa với số mũ nguyên và các quy tắc của chúng (@thm:exp-laws-integers). Từ S15, Chương 2, bạn cần căn bậc hai, các quy tắc của nó (@prop:surd-product và @prop:surd-quotient) và dạng căn thức tối giản. Từ S17, Chương 6, bạn cần khái niệm đơn ánh.
