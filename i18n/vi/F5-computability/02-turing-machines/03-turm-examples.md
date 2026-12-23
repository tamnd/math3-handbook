---
title: Ví dụ và biểu đồ không-thời gian
source: content/F5-computability/02-turing-machines/03-turm-examples.md
source_hash: "1f0955c6"
translator: agent
reviewed_by: ""
---

Một máy Turing được viết thành một bảng, nhưng các lần chạy của nó dễ thấy hơn khi được vẽ thành hình. Mục này chạy ba máy, một máy cộng $1$ trong hệ nhị phân, một máy sao chép một từ và một máy quyết định các xâu đối xứng. Nó vẽ các lần chạy của chúng thành các biểu đồ không-thời gian, và nó đếm các bước của chúng.

## Số liền sau trong hệ nhị phân

Máy Succ có các trạng thái $\mathit{right}$, $\mathit{carry}$, $\mathit{back}$ và $h$, trạng thái bắt đầu $\mathit{right}$, và chín hàng:

$$ \begin{array}{lll} \mathit{right}, 0 \mapsto 0, \mathrm{R}, \mathit{right} & \mathit{carry}, 1 \mapsto 0, \mathrm{L}, \mathit{carry} & \mathit{back}, 0 \mapsto 0, \mathrm{L}, \mathit{back} \\ \mathit{right}, 1 \mapsto 1, \mathrm{R}, \mathit{right} & \mathit{carry}, 0 \mapsto 1, \mathrm{L}, \mathit{back} & \mathit{back}, 1 \mapsto 1, \mathrm{L}, \mathit{back} \\ \mathit{right}, \sqcup \mapsto \sqcup, \mathrm{L}, \mathit{carry} & \mathit{carry}, \sqcup \mapsto 1, \mathrm{L}, \mathit{back} & \mathit{back}, \sqcup \mapsto \sqcup, \mathrm{R}, h \end{array} $$ {#eq:turm-succ}

::: proposition prop:turm-binary-successor (Số liền sau trong hệ nhị phân) {lean="none: chứng minh theo dõi các lần chạy của máy trên mọi đầu vào, và chứng minh này dài"}
Cho $w$ là một từ có độ dài $n \ge 1$ trên $\{ 0, 1 \}$, biểu diễn nhị phân của một số $x$, có thể có các chữ số không ở đầu. Lần chạy của Succ trên $w$ dừng với đầu đọc ở trên ký hiệu đầu tiên của biểu diễn nhị phân của $x + 1$, có độ dài $n$, hoặc độ dài $n + 1$ khi $w = 1^n$, và với mọi ô khác trống. Nó mất $2n + 2$ bước, hoặc $2n + 3$ bước khi $w = 1^n$.
:::

::: proof
Viết $w = u\,0\,1^s$ với $0 \le s < n$, hoặc $w = 1^n$. Ở trạng thái $\mathit{right}$, máy đi qua $n$ ký hiệu trong $n$ bước và quay đầu trên ký hiệu trống trong một bước nữa, nên sau $n + 1$ bước nó ở trạng thái $\mathit{carry}$ trên ký hiệu cuối cùng. Ở trạng thái $\mathit{carry}$, mỗi số $1$ trở thành $0$, mỗi lần một bước, và đây là phép nhớ của phép cộng ở trường: $x$ tận cùng bằng $s$ chữ số một, và $x + 1$ tận cùng bằng $s$ chữ số không. Nếu $w = u\,0\,1^s$, bước tiếp theo biến $0$ thành $1$, và biểu diễn bây giờ là $u\,1\,0^s$, biểu diễn của $x + 1$. Khi đó đầu đọc ở trên ký hiệu cuối cùng của $u$, và $\mathit{back}$ đi qua $|u| = n - s - 1$ ký hiệu của $u$ và quay đầu trên ký hiệu trống, $n - s$ bước. Tổng là $(n + 1) + (s + 1) + (n - s) = 2n + 2$. Nếu $w = 1^n$, $n$ chữ số một trở thành các chữ số không, ký hiệu trống bên trái chúng trở thành $1$, biểu diễn là $1\,0^n$, và $\mathit{back}$ quay đầu ngay trên ký hiệu trống tiếp theo: $(n + 1) + (n + 1) + 1 = 2n + 3$ bước.
:::

Trên $1011$, mười một, lần chạy mất $2 \cdot 4 + 2 = 10$ bước và để lại $1100$, mười hai, như @fig:turm-opening cho thấy. Các cấu hình của nó là
$$ \mathit{right}\,1011,\ 1\,\mathit{right}\,011,\ 10\,\mathit{right}\,11,\ \dots,\ 1011\,\mathit{right}\,\sqcup,\ 101\,\mathit{carry}\,1,\ \dots,\ \mathit{back}\,\sqcup 1100,\ h\,1100 . $$
Phép thử `TestPrint` của gói in ra toàn bộ vết và biểu đồ. Số bước của Succ tăng tuyến tính theo độ dài của đầu vào, tức là tuyến tính theo $\log x$. Một máy cộng $1$ trong hệ đơn phân chỉ cần đi tới cuối một lần, nhưng từ cho $x$ trong hệ đơn phân có độ dài $x$, dài hơn biểu diễn nhị phân của nó theo cấp mũ.

## Biểu đồ không-thời gian

Một cấu hình là một hàng ô với một đầu đọc ở trên một ô trong số đó, nên một lần chạy là một danh sách các hàng. Vẽ chúng hàng này dưới hàng kia, với thời gian đi xuống dưới trang, cho ta một **biểu đồ không-thời gian**. Hàng $t$ là băng sau $t$ bước, với ô dưới đầu đọc được đánh dấu và trạng thái ở cạnh hàng. @fig:turm-opening là biểu đồ không-thời gian của Succ trên $1011$. Đường đi của đầu đọc qua biểu đồ cho thấy ngay kế hoạch của máy: sang phải tới cuối, sang trái với phép nhớ, sang trái tới đầu.

Một biểu đồ cũng cho thấy chi phí của một lần chạy. Chiều cao của nó là số bước, và chiều rộng của nó là số ô mà lần chạy ghé qua. @fig:turm-copy là biểu đồ của máy Copy, máy biến một từ $w$ trên $\{ 0, 1 \}$ thành $w \sqcup w$. Trong mỗi vòng, nó đánh dấu ký hiệu tiếp theo của $w$ bằng $X$ cho $0$ hoặc $Y$ cho $1$, và mang ký hiệu đó trong trạng thái của nó tới cuối bản sao. Nó viết ký hiệu vào đó rồi đi ngược lại tới dấu đánh dấu, và khôi phục dấu đó. Mỗi vòng vượt qua khoảng trống giữa từ và bản sao của nó hai lần, nên đầu đọc đi zíc zắc qua biểu đồ, và mỗi vòng trên một từ độ dài $n$ tốn $2n + 3$ bước. Với $n$ vòng và một lần đi ngược lại ở cuối, lần chạy mất $2(n + 1)^2$ bước (@exr:turm-copy-count).

::: figure fig:turm-copy {fig=f5-turm-copy width=1.0}
Biểu đồ không-thời gian của Copy trên $011$, chia thành hai cột: các bước từ $0$ tới $16$ và từ $17$ tới $32$. Mỗi vòng bắt đầu ở $q_0$, tại các hàng $0$, $9$ và $18$, đánh dấu một ký hiệu của $w$ bằng $X$ hoặc $Y$ và mang nó sang phải qua khoảng trống. Nó viết ký hiệu đó ở cuối bản sao, đi ngược lại và khôi phục dấu đánh dấu. Lần chạy dừng sau $32 = 2 (3 + 1)^2$ bước với $011 \sqcup 011$, đầu đọc ở trên ký hiệu đầu tiên.
:::

## Các xâu đối xứng

Một xâu đối xứng là một từ đọc ngược cũng như đọc xuôi, như $0110$ hoặc $10101$. Để quyết định xem một từ có là xâu đối xứng không, máy Pal so sánh ký hiệu đầu tiên và ký hiệu cuối cùng của nó, xóa cả hai, rồi tiếp tục với từ còn lại. @fig:turm-state-diagram vẽ bảng của nó thành một sơ đồ trạng thái: một vòng tròn cho mỗi trạng thái và một mũi tên cho mỗi hàng, được ghi nhãn $a / b, D$ với nghĩa “đọc $a$, viết $b$, dịch theo $D$”.

::: figure fig:turm-state-diagram {fig=f5-turm-state-diagram width=1.0}
Sơ đồ trạng thái của Pal. Ở $q_0$, máy xóa ký hiệu đầu tiên và nhớ nó trong trạng thái $r_0$ hoặc $r_1$, các trạng thái này đi sang phải tới cuối. Ở $t_0$ hoặc $t_1$, nó so sánh ký hiệu cuối cùng: nếu khớp, nó xóa ký hiệu đó và đi ngược lại ở $b$, và nếu không khớp, nó xóa phần còn lại ở $x$ và viết $0$. Khi không còn ký hiệu nào, nó viết $1$. Trạng thái $f$ dịch đầu đọc lên câu trả lời và chuyển sang trạng thái dừng $h$.
:::

::: proposition prop:turm-palindromes (Các xâu đối xứng là quyết định được) {lean="none: chứng minh theo dõi các lần chạy của máy trên mọi đầu vào, và chứng minh này dài"}
Trên mọi từ $w$ trên $\{ 0, 1 \}$, máy Pal dừng với $1$ dưới đầu đọc nếu $w$ là một xâu đối xứng, với $0$ nếu không, và với mọi ô khác trống. Trên một từ độ dài $n$, lần chạy mất nhiều nhất $\frac{(n + 1)(n + 2)}{2} + 1$ bước, với dấu bằng khi $w$ là một xâu đối xứng.
:::

::: proof
Cho $T(m)$ là số bước từ trạng thái $q_0$ trên ký hiệu đầu tiên của một từ độ dài $m$, với các ký hiệu trống ở cả hai bên, cho tới khi dừng. Nếu $m = 0$, máy viết $1$ và dừng trong $2$ bước. Nếu $m = 1$, nó xóa ký hiệu, quay đầu, viết $1$ lên ký hiệu trống và dừng, trong $4$ bước. Một xâu đối xứng độ dài $0$ hoặc $1$ được chấp nhận.

Cho $m \ge 2$ và $w = a\,u\,c$. Máy xóa $a$, đi qua $m - 1$ ký hiệu $u\,c$, quay đầu trên ký hiệu trống, và đọc $c$ ở trạng thái $t_a$, $m + 1$ bước. Nếu $c = a$, nó xóa $c$, đi sang trái qua $u$ và quay đầu trên ký hiệu trống, thêm $m$ bước, và nó ở $q_0$ trên ký hiệu đầu tiên của $u$. Vậy $T(m) = 2m + 1 + T(m - 2)$, và $w$ được chấp nhận đúng khi $u$ được chấp nhận, và điều này đúng, vì $w$ là một xâu đối xứng đúng khi $a = c$ và $u$ là một xâu đối xứng. Nếu $c \ne a$, máy xóa $c$ và $m - 2$ ký hiệu của $u$ ở trạng thái $x$, viết $0$ lên ký hiệu trống và dừng, trong thêm $m + 1$ bước, và $w$ bị từ chối, đúng như phải thế. Khi đó $T(m) = 2m + 2 \le 2m + 1 + T(m - 2)$.

Các giá trị $T(0) = 2$, $T(1) = 4$ và $T(m) = 2m + 1 + T(m - 2)$ với các xâu đối xứng cho $T(n) = \frac{(n + 1)(n + 2)}{2} + 1$ bằng quy nạp, vì $\frac{(n + 1)(n + 2)}{2} - \frac{(n - 1) n}{2} = 2n + 1$. Các từ khác mất ít bước hơn.
:::

Vậy Pal quyết định các xâu đối xứng trong khoảng $n^2/2$ bước: trên $0^{40}$ nó mất $862$ bước. Bình phương đến từ các lần đi: mỗi vòng vượt qua phần còn lại của từ hai lần. Với một băng, ta không thể làm tốt hơn nhiều. Hennie đã chứng minh rằng mọi máy một băng quyết định các xâu đối xứng đều mất cỡ $n^2$ bước trên một số từ độ dài $n$ [@hennie1965]. Với một băng thứ hai, bình phương biến mất, như @sec:turm-variants cho thấy.

::: check chk:turm-examples
1. Succ mất bao nhiêu bước trên $0111$ và trên $111$? Nó để lại gì trên băng?
2. Vẽ sáu hàng đầu tiên của biểu đồ không-thời gian của Pal trên $0110$.
3. Trên những từ độ dài $5$ nào thì Pal mất ít bước nhất, và bao nhiêu bước?
:::
