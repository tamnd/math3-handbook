---
title: "Xa hơn số mũ"
source: content/T8-diophantine-approximation/08-roth/09-drot-beyond.md
source_hash: "dc99fdbe"
translator: agent
reviewed_by: ""
---

Về số mũ, một số vô tỉ đại số giống như hầu mọi số thực. Các câu hỏi tinh hơn hỏi liệu điều này có đúng cho cả các thừa số nhỏ hơn hay không. Người ta hầu như chưa biết gì.

## Câu hỏi của Lang

Với hầu mọi số thực $\alpha$, bất đẳng thức $\lvert\alpha - p/q\rvert < 1/(q^2\log q)$ có vô hạn nghiệm, và $\lvert\alpha - p/q\rvert < 1/(q^2(\log q)^{1+\varepsilon})$ chỉ có hữu hạn nghiệm (@exr:drot-almost-all và Chương 11). Lang hỏi liệu khẳng định thứ hai có đúng với mọi số vô tỉ đại số $\alpha$ và mọi $\varepsilon > 0$ hay không [@lang1991].

::: remark rem:drot-lang-open (Một câu hỏi mở)
Tính đến ngày 24 tháng 12 năm 2026, theo như ta biết, câu hỏi của Lang còn mở với mọi số đại số bậc ít nhất $3$. Với các số bậc hai, câu trả lời là có, vì các thương riêng của chúng bị chặn (@exr:drot-quadratic).
:::

## Liên phân số của căn bậc ba của 2

Theo các thương riêng, định lý Roth nói rằng $\log a_{n+1}/\log q_n \to 0$. Câu hỏi của Lang là: có phải $a_{n+1} \leq (\log q_n)^{1+\varepsilon}$ với mọi $\varepsilon > 0$ và mọi $n$ đủ lớn hay không.

Chương trình `examples/T8/roth/drot_cfrac.go` tính một trăm thương riêng đầu tiên của $\sqrt[3]2$ bằng các số nguyên. Từ đa thức $f = x^3 - 2$, nó lấy phần nguyên $a$ của nghiệm thực, rồi tiếp tục với $x^3f(a + 1/x)$. Thương riêng lớn nhất là $a_{35} = 534$. Trong một trăm thương riêng này, $39$ thương bằng $1$. Luật Gauss-Kuzmin (@prop:cfr-gauss-kuzmin) dự đoán tỉ lệ $\log_2\frac43 \approx 41.5\%$ cho hầu mọi số. @fig:drot-cube-root so sánh các tần suất.

::: figure fig:drot-cube-root {fig=t8-drot-cube-root width=0.85}
Tần suất của các giá trị trong một trăm thương riêng đầu tiên của $\sqrt[3]2$ (các cột): các giá trị $1, 2, \dots, 9$ và các giá trị từ $10$ trở lên. Các điểm là các xác suất $\log_2(1 + 1/(k(k + 2)))$ của luật Gauss-Kuzmin.
:::

Người ta không biết các thương riêng của $\sqrt[3]2$ có bị chặn hay không (@rem:drot-bounded).

::: example ex:drot-exponent-tenth (Một số có số mũ 2.1)
Cách dựng của Chương 2 với $\mu = 2.1$ lấy $a_0 = 0$, $a_1 = 2$ và $a_{n+1} = \lfloor q_n^{1/10}\rfloor$. Nó cho
$$ \xi = [0; 2, 1, \dots, 1, 2, 2, 2, 2, 2, 3, 3, 4, 4, 5, 6, 7, 9, 11, 15, 19, 26, 37, \dots] , $$
với mười bốn số một, vì $q_{14} < 2^{10} \leq q_{15}$. Theo @thm:dcfr-exponent, số mũ của nó là $2.1$. Theo định lý Roth, nó không phải là số đại số: một số đại số bậc $1$ có số mũ $1$, và một số đại số vô tỉ có số mũ $2$. Định lý Liouville không chứng tỏ được điều này, vì nó cho phép số mũ $n$ với bậc $n$.
:::

## Giả thuyết Vojta

Vojta tìm ra một từ điển giữa xấp xỉ Diophantus và lý thuyết về các giá trị của hàm phân hình. Giả thuyết của ông mở rộng định lý Roth từ đường thẳng sang mọi đa tạp xạ ảnh trơn [@vojta1987].

Một bản thảo ngày 11 tháng 12 năm 2026 [@openai2026al] khẳng định một dạng hữu hiệu của giả thuyết Vojta về độ cao với hàm đếm cắt cụt trên các trường số. Tính đến ngày 24 tháng 12 năm 2026, nó chưa qua phản biện. @rem:drot-ineffective nói điều này sẽ cho gì đối với định lý Roth. Khẳng định đó không nói gì về các thương riêng bị chặn và về câu hỏi của Lang. Không có chứng minh nào trong sách này dựa vào nó.

Chương 9 đưa phương pháp này sang nhiều số cùng một lúc. Một định lý khác của Roth, về các cấp số cộng độ dài ba trong các tập trù mật gồm các số nguyên, có trong N16 Chương 11 và D7 Chương 5.

::: check chk:drot-beyond
1. Theo @thm:dcfr-exponent, thương riêng nào của $\sqrt[3]2$ cho phân số hội tụ $p_{34}/q_{34}$ số mũ $2.16$ của nó?
2. Nếu $a_{n+1} \leq (\log q_n)^3$ với mọi $n$ đủ lớn, thì điều đó cho số mũ nào của $\log q$ trong $\lvert\alpha - p_n/q_n\rvert > 1/(q_n^2(\log q_n)^k)$?
3. Vì sao số $\xi$ của @ex:drot-exponent-tenth vô tỉ?
:::
