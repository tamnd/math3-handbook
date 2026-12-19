---
title: Bổ đề Fodor
source: content/F3-set-theory/09-filters-clubs/06-club-fodor.md
source_hash: "1b846e7e"
translator: agent
reviewed_by: ""
---

Một hàm trên một tập các số thứ tự gửi mỗi điểm xuống dưới chính nó thì đẩy các điểm xuống. Trên một tập dừng, nó không thể đẩy chúng xuống nhiều giá trị khác nhau. Đây là bổ đề Fodor, và đó là lý do các tập dừng quan trọng.

::: definition def:club-regressive (Hàm lùi)
Cho $S \subseteq \kappa$. Một hàm $f : S \to \kappa$ là **hàm lùi** nếu $f(\alpha) < \alpha$ với mỗi $\alpha \in S$ có $\alpha > 0$.
:::

::: lean def:club-regressive
:::

Chẳng hạn, trên các số thứ tự giới hạn nhỏ hơn $\omega_1$, ánh xạ gửi $\omega \cdot \beta + \omega$ tới $\beta$ và gửi mỗi số thứ tự giới hạn khác tới $0$ là hàm lùi. Trên $\omega$, ánh xạ $n \mapsto n - 1$ trên các số dương là hàm lùi và đơn ánh. Định lý sau nói rằng trên một tập con dừng của một bản số chính quy không đếm được, không có hàm lùi nào là đơn ánh, và còn nhiều hơn thế.

::: theorem thm:club-fodor (Bổ đề Fodor)
Cho $\kappa$ là một bản số chính quy không đếm được, cho $S \subseteq \kappa$ là tập dừng, và cho $f : S \to \kappa$ là hàm lùi. Khi đó có $\gamma < \kappa$ sao cho tập $\{\alpha \in S : f(\alpha) = \gamma\}$ là tập dừng.
:::

Ta gọi định lý này là **bổ đề Fodor**, hay *bổ đề đẩy xuống*.

::: proof
Giả sử điều ngược lại. Khi đó với mỗi $\gamma < \kappa$, tập $A_\gamma = \{\alpha \in S : f(\alpha) = \gamma\}$ không phải là tập dừng, và có một tập club $C_\gamma$ với $C_\gamma \cap A_\gamma = \emptyset$. Nhờ tiên đề chọn, ta cố định một tập club như thế cho mỗi $\gamma$. Đặt $C = \Delta_{\gamma < \kappa} C_\gamma$. Nó là một tập club theo @prop:club-diagonal, và $C \setminus \{0\}$ cũng vậy. Vì $S$ là tập dừng, có $\alpha \in S \cap C$ với $\alpha > 0$. Đặt $\gamma = f(\alpha)$. Khi đó $\gamma < \alpha$, vì $f$ là hàm lùi, nên $\alpha \in C_\gamma$, theo định nghĩa của $C$. Nhưng $\alpha \in A_\gamma$, và $C_\gamma \cap A_\gamma = \emptyset$. Đây là một mâu thuẫn.
:::

::: lean thm:club-fodor
:::

Chứng minh ngắn vì giao chéo làm phần việc chính. @fig:club-opening ở đầu chương minh họa phát biểu. Định lý không đúng với $\kappa = \omega$, như ánh xạ $n \mapsto n - 1$ cho thấy. Ở đó chứng minh hỏng tại @prop:club-diagonal, vốn cần $\operatorname{cf} \kappa > \omega$.

*Các hệ quả trên* $\omega_1$. Một tập dừng không bị chặn (@exr:club-stationary-unbounded), và một tập con không bị chặn của $\omega_1$ là không đếm được. Vậy bổ đề Fodor cho các phát biểu sau.

1. Nếu $f$ là một hàm lùi trên các số thứ tự giới hạn đếm được khác không thì $f$ nhận một giá trị $\gamma$ nào đó trên một tập không đếm được.
2. Không có hàm lùi nào trên một tập con dừng của $\omega_1$ là đơn ánh.
3. Cho $S \subseteq \omega_1$ là tập dừng, và cho $S = \bigcup_{\gamma < \omega_1} S_\gamma$ với mỗi $S_\gamma \subseteq \{\alpha : \alpha > \gamma\}$. Khi đó có một $S_\gamma$ là tập dừng. Với $\alpha \in S$, gọi $f(\alpha)$ là $\gamma$ nhỏ nhất có $\alpha \in S_\gamma$, và áp dụng định lý cho $f$.

Chẳng hạn, với mỗi số thứ tự giới hạn đếm được $\alpha > 0$, hãy chọn một số thứ tự $f(\alpha) < \alpha$. Dù bạn chọn thế nào, sẽ có không đếm được $\alpha$ nhận cùng một $f(\alpha)$. Hãy so sánh với trường hợp đếm được: mỗi $n > 0$ có thể nhận $n - 1$ riêng của nó.

Chiều ngược lại cũng đúng. Nếu $S$ không phải là tập dừng thì có một hàm lùi trên $S$ không là hằng trên tập dừng nào (@exr:club-fodor). Vậy bổ đề Fodor đặc trưng các tập dừng. Để tìm hiểu thêm về tập dừng, xem sách của Jech [@jech2003] và của Kunen [@kunen2011].

::: check chk:club-fodor
1. Ánh xạ $\alpha \mapsto 0$ có phải là hàm lùi trên các số thứ tự đếm được khác không không? Giá trị nào có một tập dừng các đối số?
2. Cho $f$ là hàm lùi của ví dụ ở trên. Hãy tìm $f(\omega \cdot 5)$, $f(\omega^2 + \omega)$ và $f(\omega^2)$.
3. Bước nào của chứng minh @thm:club-fodor dùng việc $S$ là tập dừng, và bước nào dùng việc $f$ là hàm lùi?
:::
