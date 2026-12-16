---
title: Bổ đề đường chéo
source: content/F2-logic/11-incompleteness/04-inc-diagonal.md
source_hash: "791fc25d"
translator: agent
reviewed_by: ""
---

Lập luận đường chéo của Cantor (@thm:cantor-diagonal) liệt kê các dãy $f(0), f(1), \dots$ và đọc bảng dọc theo đường chéo, $f(k)_k$. Cùng ý tưởng đó, với công thức thay cho dãy, cho ta những câu nói về chính số Gödel của chúng. Liệt kê các công thức $\chi(x)$ có một biến tự do theo số của chúng, và áp dụng mỗi công thức cho số hạng số của mọi số. Phần tử trên đường chéo áp dụng công thức có số $m$ cho số hạng số $\bar{m}$, đúng như hàm $\mathrm{diag}$ làm. @fig:inc-diagonal vẽ hai bảng.

::: figure fig:inc-diagonal {fig=f2-inc-diagonal width=0.95}
Hai đường chéo. Bên trái: bảng của lập luận Cantor, với dãy $f(k)$ ở hàng $k$, và các phần tử đường chéo $f(k)_k$ được đánh dấu. Bên phải: bảng các công thức, với công thức $\chi_m(x)$ có số $m$ ở hàng $m$, câu $\chi_m(\bar{n})$ ở cột $n$, và các phần tử đường chéo $\chi_m(\bar{m})$ được đánh dấu. Hàm $\mathrm{diag}$ biến số của $\chi_m$ thành số của $\chi_m(\bar{m})$.
:::

Cantor thay đổi mỗi phần tử đường chéo và tìm ra một hàng bị thiếu. Bổ đề đường chéo thì áp dụng một công thức $\psi$ cho đường chéo, và tìm ra một hàng mà ở đó phần tử đường chéo nói đúng điều $\psi$ nói về nó.

::: theorem thm:inc-diagonal (Bổ đề đường chéo)
Với mỗi công thức $\psi(y)$ của $\mathcal{L}_A$ có một biến tự do $y$, có một câu $\sigma$ với
$$ \mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner}) . $$
:::

Chứng minh dùng công thức $\mathrm{Diag}(x, y)$ của @sec:inc-representable, công thức biểu diễn $\mathrm{diag}$ trong $\mathsf{Q}$. Đây là chỗ duy nhất chứng minh dùng @prop:inc-representability.

::: proof
Đổi tên các biến bị buộc của $\psi$ nếu cần, để $x$ không xuất hiện trong $\psi$. Đặt
$$ \chi(x) = \exists y \, \bigl( \mathrm{Diag}(x, y) \wedge \psi(y) \bigr) , $$
đặt $m = \ulcorner \chi \urcorner$, và đặt $\sigma = \chi(\bar{m})$. Vậy $\sigma$ là câu $\exists y \, (\mathrm{Diag}(\bar{m}, y) \wedge \psi(y))$, và theo định nghĩa của $\mathrm{diag}$,
$$ \mathrm{diag}(m) = \ulcorner \chi(\bar{m}) \urcorner = \ulcorner \sigma \urcorner . $$
Vì $\mathrm{Diag}$ biểu diễn $\mathrm{diag}$,
$$ \mathsf{Q} \vdash \forall y \, \bigl( \mathrm{Diag}(\bar{m}, y) \leftrightarrow y = \overline{\ulcorner \sigma \urcorner} \bigr) . $$
Lập luận trong $\mathsf{Q}$. Giả sử có $\sigma$, và lấy $y$ với $\mathrm{Diag}(\bar{m}, y)$ và $\psi(y)$. Khi đó $y = \overline{\ulcorner \sigma \urcorner}$, nên có $\psi(\overline{\ulcorner \sigma \urcorner})$ theo các quy tắc cho đẳng thức. Ngược lại, giả sử có $\psi(\overline{\ulcorner \sigma \urcorner})$. Khi đó $y = \overline{\ulcorner \sigma \urcorner}$ thỏa mãn $\mathrm{Diag}(\bar{m}, y)$ và $\psi(y)$, nên $\sigma$ đúng theo ${\exists}\mathrm{I}$. Cùng với ${\to}\mathrm{I}$ và ${\wedge}\mathrm{I}$, hai phép suy dẫn này cho $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$.
:::

Câu $\sigma$ được gọi là một *điểm bất động* của $\psi$. Nó không chứa số hạng số của chính số Gödel của nó, và cũng không thể chứa: một xâu chứa số hạng số $\bar{n}$ có nhiều hơn $n$ ký hiệu, nên số Gödel của nó lớn hơn $n$. Thay vào đó, nó chứa số $m$ của $\chi$ và một mô tả, $\mathrm{Diag}$, về cách tính $\ulcorner \sigma \urcorner$ từ $m$. Kết quả này là **bổ đề đường chéo**. Nó đúng với mỗi lý thuyết chứa $\mathsf{Q}$, và nó đúng trong $\mathfrak{N}$: $\mathfrak{N} \models \sigma$ khi và chỉ khi $\mathfrak{N} \models \psi[\ulcorner \sigma \urcorner]$.

Bổ đề đường chéo có một phiên bản cho công thức có nhiều biến tự do hơn, với cùng chứng minh: với mỗi $\psi(y, z_1, \dots, z_j)$ có $\chi(z_1, \dots, z_j)$ với $\mathsf{Q} \vdash \chi \leftrightarrow \psi(\overline{\ulcorner \chi \urcorner}, z_1, \dots, z_j)$. Ta chỉ cần phiên bản một biến.

Một chương trình cũng làm được điều tương tự. Một chương trình có thể in ra chính mã nguồn của nó: nó giữ một khuôn mẫu có một chỗ trống, và in khuôn mẫu đó với chính văn bản của khuôn mẫu, đặt trong dấu ngoặc kép, điền vào chỗ trống. Khuôn mẫu đóng vai trò của $\chi$, và việc điền một trích dẫn vào chỗ trống đóng vai trò của $\mathrm{diag}$.

::: check chk:inc-diagonal
1. Áp dụng bổ đề đường chéo cho $\psi(y) = (y = y)$. Điểm bất động nói gì, và nó có đúng trong $\mathfrak{N}$ không?
2. Chứng minh dùng ${\exists}\mathrm{I}$ một lần. Nó đặt hạng thức nào vào chỗ $y$?
3. Chứng minh dùng ở đâu việc $\mathsf{Q}$ chứng minh được các giá trị của $\mathrm{diag}$, chứ không chỉ việc $\mathrm{Diag}$ định nghĩa đồ thị của nó trong $\mathfrak{N}$?
:::
