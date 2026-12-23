---
title: "Một đường thẳng trên mặt xuyến"
source: content/G12-lie-groups/03-closed-subgroups/01-gsub-opening.md
source_hash: "104dcca6"
translator: agent
reviewed_by: ""
---

Cho $T^2 = \mathbb{R}^2/\mathbb{Z}^2$. Đây là một nhóm Lie với phép cộng, và G4 đã gặp các đường thẳng của nó (@prop:sie-dense-line). Với một số thực $a$, cho
$$ L_a = \{ (t, at) \bmod \mathbb{Z}^2 : t \in \mathbb{R} \} . $$ {#eq:gsub-line}
Nó là ảnh của đồng cấu $t \mapsto (t, at)$ từ $\mathbb{R}$ đến $T^2$, nên nó là một nhóm con. Ta hỏi khi nào $L_a$ trở lại điểm xuất phát $(0, 0)$.

**Hệ số góc $2/3$.** Điểm $(t, 2t/3)$ nằm trong $\mathbb{Z}^2$ đúng khi $t$ là một bội của $3$. Vậy $L_{2/3}$ là ảnh của một đường tròn. Đường thẳng đi $3$ vòng theo hướng thứ nhất và $2$ vòng theo hướng thứ hai, rồi nó đóng lại. Trên mặt phẳng, đó là đoạn thẳng từ $(0, 0)$ đến $(3, 2)$, nên độ dài của nó là $\sqrt{9 + 4} = \sqrt{13} \approx 3.606$.

**Hệ số góc $\sqrt 2$.** Bây giờ $(t, \sqrt 2 \, t)$ chỉ nằm trong $\mathbb{Z}^2$ với $t = 0$, vì $\sqrt 2$ không hữu tỉ. Đường thẳng không bao giờ đóng lại. Tại các thời điểm $t = n$, nó gặp đường tròn $\{0\} \times \mathbb{R}/\mathbb{Z}$, cạnh trái của hình vuông, ở độ cao $n\sqrt 2$ modulo $1$. Ta viết độ cao này thành một số giữa $-1/2$ và $1/2$:

| $n$ | $1$ | $2$ | $5$ | $12$ | $29$ | $70$ |
| --- | --- | --- | --- | --- | --- | --- |
| độ cao | $0.4142$ | $-0.1716$ | $0.0711$ | $-0.0294$ | $0.0122$ | $-0.0051$ |

::: example ex:gsub-closures (Bao đóng của hai đường thẳng)
Đường thẳng $L_{2/3}$ là ảnh của một đường tròn compact, nên nó đóng.

Bao đóng của $L_{\sqrt 2}$ là toàn bộ $T^2$. Bao đóng $\bar L$ của một nhóm con là một nhóm con, vì tích và nghịch đảo liên tục. Các độ cao $n\sqrt 2$ modulo $1$ đều khác nhau, và vô hạn điểm khác nhau trên một đường tròn thì gần nhau tùy ý. Lấy hai điểm cách nhau nhỏ hơn $\varepsilon$. Hiệu của chúng là $(0, s) \in L_{\sqrt 2}$ với $0 < |s| < \varepsilon$. Các bội của $(0, s)$ đến gần mỗi điểm của $\{0\} \times \mathbb{R}/\mathbb{Z}$ hơn $\varepsilon$. Vậy $\bar L$ chứa đường tròn này. Nó cũng chứa $(t, \sqrt 2 \, t)$ với mỗi $t$, và do đó chứa tổng của hai tập, tức là $T^2$.
:::

Bây giờ lập các thương. Nhóm $T^2/L_{2/3}$ là một đường tròn: ánh xạ $(u, v) \mapsto 3v - 2u$ từ $T^2$ đến $\mathbb{R}/\mathbb{Z}$ là toàn ánh và có hạt nhân $L_{2/3}$. Nhưng $T^2/L_{\sqrt 2}$ với tôpô thương thì vô dụng xem như một không gian. Một tập mở của $T^2$ là hợp của các lớp kề của $L_{\sqrt 2}$ thì rỗng hoặc là tất cả, vì mỗi lớp kề trù mật. Vậy thương có vô hạn điểm và chỉ có hai tập mở.

Chương này trả lời hai câu hỏi về một nhóm con $H$ của một nhóm Lie $G$.

1. Khi nào chính $H$ là một nhóm Lie, với cấu trúc trơn mà nó có với tư cách một tập con của $G$?
2. Khi nào tập $G/H$ các lớp kề là một đa tạp mà $G$ tác động trơn lên đó?

Câu trả lời cho cả hai là: đúng khi $H$ đóng. Đại số $\mathfrak{g}$ không thấy sự khác nhau. Các đường thẳng $L_{2/3}$ và $L_{\sqrt 2}$ ứng với các đại số con $\mathbb{R}(1, 2/3)$ và $\mathbb{R}(1, \sqrt 2)$ của $\mathbb{R}^2$, và một tự đẳng cấu của đại số Lie $\mathbb{R}^2$ đưa đại số này đến đại số kia.

::: check chk:gsub-opening
1. Đường thẳng có hệ số góc $3/5$ đi bao nhiêu vòng quanh mặt xuyến theo mỗi hướng trước khi nó đóng lại?
2. Số $n \le 12$ nào cho lần trở lại của $L_{\sqrt 2}$ gần điểm xuất phát nhất?
3. Nhóm con $\{ (t, 0) : t \in \mathbb{Q} \}$ của $T^2$ có đóng không? Bao đóng của nó là gì?
:::
