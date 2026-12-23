---
title: Chạy đan xen
source: content/F5-computability/06-halting-problem/06-halt-dovetail.md
source_hash: "4dadedbe"
translator: agent
reviewed_by: ""
---

$K$ không quyết định được, nhưng một nửa của nó tính được. Chương trình phổ dụng, chạy trên $(e, e)$, dừng đúng khi $e \in K$. Vậy $K$ là miền xác định của hàm bộ phận tính được $e \mapsto \Phi(e, e)$, và một chương trình xác nhận mọi phần tử của $K$ trong thời gian hữu hạn, dù nó không nói gì về các số còn lại. Mục này biến các lần xác nhận đó thành một danh sách.

## Chạy mọi đầu vào theo lượt

Lấy một chương trình $P_e$ và tìm một danh sách các đầu vào mà trên đó nó dừng, tức là danh sách của $W_e$. Phương pháp hiển nhiên chạy $P_e$ trên $0$, rồi trên $1$, và cứ thế, và ghi lại mỗi đầu vào có lần chạy dừng. Nó thất bại ở đầu vào đầu tiên có lần chạy kéo dài mãi mãi: các đầu vào sau đó không bao giờ được thử. Cách chữa là cho mỗi lần chạy một ngân sách số bước, và tăng các ngân sách theo lượt.

::: algorithm alg:halt-dovetail (Chạy đan xen)
1. đầu vào: một chương trình $P$ với một đầu vào
2. với $s = 0, 1, 2, \dots$:
3. với $x = 0, 1, \dots, s$: nếu $x$ chưa được liệt kê và lần chạy của $P$ trên $x$ dừng trong vòng $s - x$ bước thì liệt kê $x$
:::

Đây là **chạy đan xen**: các lần chạy trên mọi đầu vào cùng tiến lên, mỗi lần chạy một bước một. Ở giai đoạn $s$, thuật toán chạy $P$ trên $x$ trong $t = s - x$ bước, nên nó thăm các cặp $(x, t)$ với $x + t = s$, mỗi lần một đường chéo, theo thứ tự của các số $\pi(t, x)$ của Chương 1.

Thuật toán không bao giờ dừng; hàm Go `Dovetail` dừng sau một số giai đoạn cho trước. Mỗi giai đoạn tốn hữu hạn bước, nên mọi giai đoạn đều được đạt tới.

::: proposition prop:halt-dovetail (Chạy đan xen liệt kê miền xác định) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mọi chương trình $P$, @alg:halt-dovetail liệt kê mỗi phần tử của miền xác định của hàm mà $P$ tính đúng một lần, và không liệt kê gì khác. Nếu $P$ dừng trên $x$ sau $t$ bước thì $x$ được liệt kê ở giai đoạn $x + t$.
:::

::: proof
Một đầu vào chỉ được liệt kê sau khi một lần chạy trên nó dừng, và chỉ một lần. Nếu $P$ dừng trên $x$ sau $t$ bước thì một lần chạy với ngân sách $b$ bước dừng đúng khi $b \ge t$. Ở giai đoạn $s \ge x$, ngân sách của $x$ là $s - x$, nên giai đoạn đầu tiên mà $x$ được liệt kê là $s = x + t$.
:::

@fig:halt-dovetail chạy thuật toán trên HaltsIfEven của Chương 1, chương trình dừng trên $x$ đúng khi $x$ chẵn. Lần chạy trên $2i$ tốn $3i + 1$ bước, nên $2i$ được liệt kê ở giai đoạn $5i + 1$, còn các đầu vào lẻ, có lần chạy không bao giờ kết thúc, nhận một ngân sách lớn hơn ở mỗi giai đoạn và không chặn gì cả. Phép kiểm thử `TestDovetail` kiểm tra mười hai kết quả tìm được đầu tiên.

::: figure fig:halt-dovetail {fig=f5-halt-dovetail width=0.9}
Chạy đan xen HaltsIfEven với các giai đoạn từ $0$ tới $11$. Cột $x$ là đầu vào và hàng $t$ là ngân sách số bước, thời gian đi xuống. Giai đoạn $s$ thăm các ô của đường chéo $x + t = s$, từ $x = 0$ tới $x = s$. Một ô được tô đậm đánh dấu chỗ dừng của lần chạy trên $x$, tại $(2i, 3i + 1)$, và sau đó cột không còn được thăm. Các cột tô bóng là các đầu vào lẻ, có lần chạy không bao giờ dừng. Các đầu vào $0, 2, 4$ được liệt kê ở các giai đoạn $1, 6, 11$.
:::

Cùng thuật toán đó, với $P_x$ chạy trên $x$ thay cho $P$ trên $x$, liệt kê $K$, theo chứng minh của @prop:halt-dovetail. Trong $61$ giai đoạn, hàm `DovetailK` liệt kê $56$ số, tất cả các số tới $60$ trừ $22$, $30$, $39$, $49$ và $60$, những số có chương trình bắt đầu bằng vòng lặp $\mathrm{dec}(0, 1)$. Danh sách không theo thứ tự tăng: $10$ đứng trước $9$. Không chương trình nào có thể xếp $K$ theo thứ tự tăng, vì một danh sách theo thứ tự tăng quyết định được tính thuộc: $x \in K$ đúng khi $x$ xuất hiện trước phần tử đầu tiên lớn hơn $x$, và $K$ vô hạn.

Một tập mà một thuật toán liệt kê theo cách này là liệt kê được theo nghĩa của F2. Chương 8 chứng minh rằng các tập liệt kê được chính là các miền xác định $W_e$, và rằng một tập quyết định được khi nó và phần bù của nó đều liệt kê được. Vậy không thuật toán nào liệt kê được các chương trình không bao giờ dừng trên số của chính chúng.

::: check chk:halt-dovetail
1. Chạy đan xen liệt kê $x = 6$ cho HaltsIfEven ở giai đoạn nào? Điều gì xảy ra ở giai đoạn $3$?
2. Chạy đan xen $P_{56} = \mathrm{dec}(1, 1)$: những đầu vào nào được liệt kê, và ở những giai đoạn nào?
3. Vì sao $K$ vô hạn? Hãy cho một họ vô hạn các chương trình dừng trên mọi đầu vào.
:::
