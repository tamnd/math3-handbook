---
title: "Lộn mặt trong của một mặt cầu ra ngoài"
source: content/G9-differential-topology/11-immersions-h-principle/01-hpri-opening.md
source_hash: "78396fc3"
translator: agent
reviewed_by: ""
---

Có thể lộn mặt trong của một đường cong đóng trong mặt phẳng ra ngoài, sao cho phía bên trái của nó trở thành phía bên phải, hay không? Với một mặt cầu trong không gian thì sao? Mục này nói các câu hỏi đó có nghĩa là gì và tại sao những lần thử đầu tiên thất bại.

## Luật chơi

Một đường cong $c \colon \mathbb{R} \to \mathbb{R}^2$ có chu kỳ $1$ là *chính quy* nếu $c'(s) \neq 0$ với mọi $s$. Ta di chuyển nó qua các đường cong chính quy $c_t$ phụ thuộc trơn vào $s$ và $t$. Đường cong được phép tự cắt, nhưng đạo hàm theo $s$ không bao giờ bằng $0$. Luật này loại trừ một điểm góc, và nó cũng loại trừ một vòng co lại thành một điểm.

Với một mặt, luật chơi cũng như vậy, chỉ thêm một chiều. Ta di chuyển mặt cầu $S^2 \subset \mathbb{R}^3$ qua các ánh xạ trơn $f_t \colon S^2 \to \mathbb{R}^3$. Hai tờ được phép xuyên qua nhau, nhưng mỗi vi phân $d(f_t)_x$ phải đơn ánh. Nói cách khác, mỗi $f_t$ là một [[immersion|phép dìm]]. Một điểm $x$ mà tại đó $d(f_t)_x$ không đơn ánh là một *nếp gãy* của $f_t$. Tại một nếp gãy, mặt không có mặt phẳng tiếp xúc nào nhận được từ ánh xạ.

Hãy sơn mặt ngoài của $S^2$ màu đỏ. Lớp sơn di chuyển như thế nào? Cho $(u, v)$ là một cơ sở dương của $T_xS^2$, nghĩa là $\det(x, u, v) > 0$. Với một phép dìm $f$, vectơ
$$ \nu_f(x) = \frac{df_x(u) \times df_x(v)}{|df_x(u) \times df_x(v)|} $$ {#eq:hpri-normal}
không phụ thuộc vào cách chọn cơ sở dương. Nó là một vectơ pháp tuyến đơn vị của mặt tại $f(x)$, và nó phụ thuộc liên tục vào $f$ và các đạo hàm cấp một của $f$. Với phép bao hàm, vectơ này là $\nu(x) = x$. Vậy $\nu_f$ hướng về phía đỏ trong suốt chuyển động.

Với ánh xạ $f(x) = -x$, ta có $\nu_f(x) = (-u) \times (-v) / |u \times v| = x$. Vectơ này đặt tại điểm $-x$, và ở đó nó hướng về tâm của mặt cầu. Vậy bây giờ phía đỏ ở bên trong. *Lộn mặt trong của mặt cầu ra ngoài* có nghĩa là đi từ $x \mapsto x$ đến $x \mapsto -x$ qua các phép dìm.

## Hai lần thử

::: example ex:hpri-flat (Đẩy hai nửa xuyên qua nhau)
Lấy đường tròn đơn vị và ép phương thẳng đứng:
$$ c_t(s) = \bigl( \cos 2\pi s, \ (1 - 2t) \sin 2\pi s \bigr), \qquad 0 \leq t \leq 1 . $$
Đường cong $c_1$ là đường tròn với chiều ngược lại. Nhưng $c_{1/2}$ chạy tới chạy lui trên một đoạn thẳng, và $c_{1/2}'(s) = 0$ với $s = 0$ và $s = 1/2$. Hình (a) của @fig:hpri-opening cho thấy một biến thể chính quy. Hai phần xuyên qua nhau, nhưng hai vòng còn lại, và chúng phải co lại thành các điểm.

Ánh xạ $f_t(x, y, z) = (x, y, (1 - 2t) z)$ làm điều tương tự với mặt cầu. Nó kết thúc với phép phản xạ $(x, y, -z)$, và phép phản xạ này cũng có phía đỏ ở bên trong. Tại $t = 1/2$, mặt cầu bị gấp phẳng lên một đĩa. Tại một điểm của xích đạo, vectơ thẳng đứng $(0, 0, 1)$ tiếp xúc với mặt cầu và được đưa đến $\mathbf{0}$. Vậy toàn bộ xích đạo là một nếp gãy. Hình (b) cho thấy biến thể chính quy cho mặt cầu: hai nửa đã xuyên qua nhau, và một vòng hẹp chạy quanh xích đạo.

Ánh xạ $f_t(x) = (1 - 2t) x$ còn tệ hơn. Nó kết thúc với $-x$, nhưng tại $t = 1/2$ toàn bộ mặt cầu là một điểm.
:::

Với đường tròn, không có lần thử nào khác tốt hơn. Tiếp tuyến của một đường cong đóng chính quy quay một số nguyên lần trọn vòng, và số này không thể nhảy trong khi di chuyển. Số đó là $1$ với đường tròn và là $-1$ với đường tròn có chiều ngược lại. @sec:hpri-regular chứng minh điều này, và cũng chứng minh rằng số này là vật cản duy nhất.

Với mặt cầu cũng có một số tương tự, nhưng nó không thay đổi dưới $x \mapsto -x$. Năm 1959, Smale chứng minh rằng mọi phép dìm từ $S^2$ vào $\mathbb{R}^3$ có thể được di chuyển thành nhau [@smale1959]. Vậy *có thể* lộn mặt trong của mặt cầu ra ngoài. Chứng minh đó không cho hình vẽ nào, và phải mất nhiều năm người ta mới vẽ được các giai đoạn.

## Ý tưởng của chương này

Hãy nhìn lại $f_t(x) = (1 - 2t) x$. Bản thân ánh xạ này hỏng tại $t = 1/2$. Nhưng giả sử với mỗi $x$ ta còn mang theo một mặt phẳng, và một ánh xạ tuyến tính đơn ánh $A_t(x) \colon T_xS^2 \to \mathbb{R}^3$ lên mặt phẳng này. Lúc bắt đầu, $A_0(x)$ là phép bao hàm, và lúc kết thúc, nó là $-1$. Ở giữa hai thời điểm đó, ta có thể quay $T_xS^2$ một góc $\pi t$ quanh trục $x$. Ánh xạ này đơn ánh tại mọi thời điểm. Vậy không có vật cản nào nếu ánh xạ và các mặt phẳng được phép di chuyển độc lập với nhau. Ta gọi một cặp như thế là một phép dìm hình thức.

Sau đó ta phải làm cho các mặt phẳng tiếp xúc với mặt. Việc này được thực hiện bằng *phép tạo nếp gợn* (corrugation): ta thêm vào mặt các sóng nhỏ và nhanh, và chọn độ dốc của chúng sao cho về trung bình thì mặt đi theo các mặt phẳng cho trước. Kết quả chính là @thm:hpri-ample. Kết quả này nói rằng việc đó luôn làm được nếu tập các đạo hàm được phép có một tính chất lồi nào đó. Tính chất này đúng với các phép dìm ngay khi đích có số chiều lớn hơn nguồn.

Với các đường cong đóng trong mặt phẳng, số chiều của đích cũng lớn hơn. Vậy định lý cũng đúng với chúng, và chỉ số quay nói chính xác những phép dìm hình thức nào có thể được di chuyển thành nhau.

::: pitfall pit:hpri-smooth-crease (Một họ trơn có thể có nếp gãy)
Trong @ex:hpri-flat, mỗi $f_t$ là một ánh xạ trơn, và họ này trơn theo $t$. Tính trơn của các ánh xạ không loại trừ nếp gãy. Điều kiện là điều kiện đặt lên hạng của vi phân, với mỗi $x$ và mỗi $t$.
:::

::: check chk:hpri-opening
1. Hãy chứng tỏ rằng với phép phản xạ $f(x, y, z) = (x, y, -z)$, vectơ của @eq:hpri-normal tại cực bắc hướng vào bên trong mặt cầu.
2. Cho đường cong $c_t(s) = (\cos 2\pi s, \sin 2\pi s) + t (\cos 4\pi s, \sin 4\pi s)$ với $0 \leq t \leq 1$. Với những $t$ nào thì nó không chính quy?
3. Tại sao luật “mỗi $f_t$ là đơn ánh” quá mạnh đối với câu hỏi của chương này? Mặt ngoài của một mặt cầu được nhúng làm gì trong một chuyển động qua các phép nhúng?
:::
