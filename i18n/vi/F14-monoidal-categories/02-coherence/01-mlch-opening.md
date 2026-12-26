---
title: Mười bốn cách đặt dấu ngoặc
source: content/F14-monoidal-categories/02-coherence/01-mlch-opening.md
source_hash: "3526c2c5"
translator: agent
reviewed_by: ""
---

Lấy năm vật $a$, $b$, $c$, $d$, $e$ của một phạm trù monoidal. Trong mục này ta bỏ dấu $\otimes$. Ta muốn đi từ $(((ab)c)d)e$, trong đó mọi dấu ngoặc ở bên trái, tới $a(b(c(de)))$, trong đó mọi dấu ngoặc ở bên phải. Một phép kết hợp thay một phần $(xy)z$ bằng $x(yz)$, và ta gọi đó là một bước.

## Hai đường đi

Một đường đi có ba bước:
$$ (((ab)c)d)e \to ((ab)c)(de) \to (ab)(c(de)) \to a(b(c(de))) . $$ {#eq:mlch-short-route}
Bước đầu của nó là $\alpha_{(ab)c, d, e}$. Ở đây $(ab)c$ di chuyển như một khối. Một đường đi khác dời các khối nhỏ trước và cần sáu bước:
$$ \begin{aligned} (((ab)c)d)e &\to ((a(bc))d)e \to (a((bc)d))e \to (a(b(cd)))e \\ &\to a((b(cd))e) \to a(b((cd)e)) \to a(b(c(de))) . \end{aligned} $$ {#eq:mlch-long-route}
Mỗi đường đi cho một đẳng cấu từ vật đầu tới vật cuối. Hai đẳng cấu này có bằng nhau không?

Với các tập hợp thì có. Một phần tử của $(((AB)C)D)E$ có dạng $((((a, b), c), d), e)$. Mỗi bước dời các dấu ngoặc và giữ thứ tự của năm thành phần. Vậy cả hai đường đi gửi phần tử này tới $(a, (b, (c, (d, e))))$. Lập luận này dùng các phần tử, mà các vật của một phạm trù tổng quát không có phần tử.

Các tiên đề của một phạm trù monoidal nói về bốn nhân tử, còn ở đây ta có năm.

## Đồ thị của mọi cách đặt dấu ngoặc

Có 14 cách đặt dấu ngoặc cho năm nhân tử (@sec:mnct-opening). Vẽ một đỉnh cho mỗi cách, và nối hai đỉnh bằng một cạnh nếu có một bước dẫn từ đỉnh thứ nhất tới đỉnh thứ hai. Chương trình của @sec:mlch-rewriting tìm được 21 cạnh. Kết quả là @fig:mlch-associahedron ở trang đầu của chương này. Các đỉnh và các cạnh là của một khối đa diện có chín mặt, gồm sáu ngũ giác và ba hình vuông.

Hình này trả lời câu hỏi cho năm nhân tử. Đi một vòng quanh một mặt có năm cạnh: đó là tiên đề ngũ giác, với một khối ở chỗ của một nhân tử, hoặc được nhân thêm với một nhân tử nữa. Đi quanh một hình vuông: hai bước của nó thay đổi hai phần tách rời của từ, nên thứ tự của chúng không quan trọng. Nếu mỗi mặt giao hoán, thì hai đường đi quanh một hợp của các mặt cũng cho cùng một đẳng cấu.

Ta có thể làm như thế cho mọi từ không? Với sáu nhân tử có 42 đỉnh và 84 cạnh. Một máy tính có thể kiểm tra từng đồ thị này, nhưng không thể kiểm tra tất cả. Vật đơn vị làm cho việc này khó hơn. Các từ $a$, $Ia$, $I(Ia)$ và $(II)(aI)$ đều chỉ vật $a$, sai khác một đẳng cấu, nên ngay với một chữ đã có vô hạn từ.

Ta cần một lập luận xử lý mọi từ cùng một lúc. Trước hết ta nói chính xác một biểu đồ gồm các phép kết hợp và các phép đơn vị là gì (@sec:mlch-formal). Sau đó ta thay phạm trù bằng một phạm trù tương đương trong đó dấu ngoặc không quan trọng.

::: check chk:mlch-opening
1. Bước thứ ba của @eq:mlch-long-route dời ba khối nào, và bằng phép kết hợp nào?
2. Từ $(ab)(c(de))$ có ba cạnh trong đồ thị. Tìm ba cách đặt dấu ngoặc ở đầu kia của chúng.
:::
