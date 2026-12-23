---
title: Máy
source: content/F5-computability/02-turing-machines/02-turm-machine.md
source_hash: "edf39ff2"
translator: agent
reviewed_by: ""
---

Mục này biến máy của @fig:turm-machine thành một định nghĩa. Nó định nghĩa các cấu hình và các lần chạy, như Chương 1 đã làm cho máy thanh ghi, và nó nói khi nào một máy tính một hàm bộ phận. Ở cuối mục, ta so sánh máy này với máy của D12.

## Băng, trạng thái và phép chuyển

::: definition def:turm-machine (Máy Turing)
Một **máy Turing** $M$ được cho bởi

1. một tập hữu hạn $\Gamma$, bảng chữ cái băng, chứa một ký hiệu $\sqcup$, ký hiệu trống;
2. một tập hữu hạn $Q$ các trạng thái, với một trạng thái bắt đầu $q_0 \in Q$;
3. một hàm bộ phận $\delta \colon Q \times \Gamma \rightharpoonup \Gamma \times \{ \mathrm{L}, \mathrm{R} \} \times Q$, hàm chuyển.

Bảng chữ cái đầu vào là một tập $\Sigma \subseteq \Gamma \setminus \{ \sqcup \}$. Máy có một băng gồm các ô được đánh số bởi các số nguyên, mỗi ô chứa một ký hiệu của $\Gamma$, và một đầu đọc ở trên một ô. Nếu $\delta(q, a) = (b, D, p)$, thì ở trạng thái $q$ với $a$ dưới đầu đọc, máy viết $b$ vào ô đó, dịch đầu đọc một ô sang trái ($D = \mathrm{L}$) hoặc sang phải ($D = \mathrm{R}$), và chuyển sang trạng thái $p$. Tại chỗ $\delta(q, a)$ không xác định, máy dừng.
:::

::: lean def:turm-machine
:::

Ta viết một phép chuyển $\delta(q, a) = (b, D, p)$ thành một hàng $q, a \mapsto b, D, p$, và bảng của một máy là danh sách các hàng của nó. Phần lớn các máy có một trạng thái $h$ không có hàng nào. Chuyển sang $h$ làm máy dừng, bất kể ký hiệu dưới đầu đọc là gì, nên $h$ đóng vai trò trạng thái dừng. Một máy với $n$ trạng thái và $m$ ký hiệu có nhiều nhất $nm$ hàng, nên một máy là một đối tượng hữu hạn, giống như một chương trình thanh ghi.

Băng không có điểm cuối theo cả hai hướng, nhưng tại mọi thời điểm chỉ có hữu hạn ô chứa một ký hiệu khác $\sqcup$. Đây là bộ nhớ không bị chặn mà một máy thanh ghi có trong các thanh ghi của nó. Ở đây bộ nhớ là một hàng ô với các ký hiệu lấy từ một tập hữu hạn cố định, chứ không phải vài ô với các số có độ lớn bất kỳ.

## Cấu hình và lần chạy

Một băng là một hàm $\tau \colon \mathbb{Z} \to \Gamma$ với $\tau(i) = \sqcup$ với mọi $i$ trừ hữu hạn giá trị.

::: definition def:turm-configuration (Cấu hình, bước, lần chạy)
Cho $M$ là một máy Turing.

1. Một **cấu hình của máy Turing** là một bộ ba $(q, \tau, i)$: trạng thái $q$, băng $\tau$ và ô $i$ dưới đầu đọc.
2. Cấu hình là *cấu hình dừng* nếu $\delta(q, \tau(i))$ không xác định. Trong trường hợp ngược lại, với $\delta(q, \tau(i)) = (b, D, p)$, một *bước* dẫn tới $(p, \tau', i \pm 1)$, trong đó $\tau'$ là $\tau$ với $b$ trong ô $i$, và dấu là $-$ với $\mathrm{L}$ và $+$ với $\mathrm{R}$.
3. *Lần chạy* của $M$ trên từ $w = a_0 a_1 \cdots a_{n - 1}$ trên $\Sigma \cup \{ \sqcup \}$ bắt đầu từ $(q_0, \tau_w, 0)$, trong đó $\tau_w(j) = a_j$ với $0 \le j < n$ và $\tau_w(j) = \sqcup$ ở mọi chỗ khác. Nó thực hiện các bước chừng nào còn có thể, và nó dừng sau $t$ bước nếu cấu hình sau $t$ bước là cấu hình dừng. Danh sách các cấu hình của nó là vết của nó.
:::

::: lean def:turm-configuration
:::

Một cấu hình được viết thành một từ $u\,q\,v$. Ở đây $q$ là trạng thái, và $v$ là nội dung của băng từ đầu đọc tới ô cuối cùng không trống. Từ $u$ là nội dung từ ô đầu tiên không trống tới ô bên trái đầu đọc. Vậy lúc bắt đầu trên $1011$ là $q_0\,1011$, và $10\,q\,11$ nói rằng đầu đọc ở trên ký hiệu thứ ba. Từ $v$ bắt đầu bằng ký hiệu dưới đầu đọc, kể cả khi ký hiệu đó là ký hiệu trống. Một cấu hình được xác định bởi từ của nó, sai khác một phép dịch băng, và phép dịch này không thay đổi gì trong lần chạy.

Giống như một lần chạy của một chương trình thanh ghi, một lần chạy được xác định bởi máy và đầu vào, và nó có thể kéo dài mãi mãi. Một máy quay lại một cấu hình thì không bao giờ dừng, theo lập luận của @sec:rgm-machines. Lần chạy là một thuật toán trên các cấu hình, được gói Go `examples/F5/tm` thực hiện.

::: algorithm alg:turm-run (Chạy một máy Turing)
1. đầu vào: một máy $M$, một từ $w$ và một cận $N$ cho số bước
2. $c \leftarrow (q_0, \tau_w, 0)$, $t \leftarrow 0$
3. trong khi $c$ không là cấu hình dừng: nếu $t = N$ thì dừng và báo rằng lần chạy chưa dừng sau $N$ bước; ngược lại thực hiện một bước trên $c$ và đặt $t \leftarrow t + 1$
4. trả về $t$ và $c$
:::

Gói này giữ băng dưới dạng một slice lớn lên theo cả hai hướng, và hàm `Step` của nó thực hiện một phép chuyển tại chỗ:

```go file=examples/F5/tm/tm.go region=step
a, ok := m.Delta[Key{c.State, c.Tape.Get(c.Head)}]
if !ok {
    return false
}
c.Tape.Set(c.Head, a.Write)
c.Head += int(a.Move)
c.State = a.Next
return true
```

## Một máy cộng

Máy Add có bảng chữ cái đầu vào $\{ 1 \}$ và bảng chữ cái băng $\{ 1, \sqcup \}$. Trên đầu vào $1^x \sqcup 1^y$, hai khối các số $1$ với một ký hiệu trống ở giữa, nó lấp chỗ trống bằng một số $1$, đi tới cuối, xóa số $1$ cuối cùng rồi đi ngược lại. Bảng của nó và lần chạy của nó trên $11 \sqcup 1$ có trong @fig:turm-trace. Lần chạy đi qua $x + y + 1$ ký hiệu hai lần và mất vài bước để quay đầu, tổng cộng $2x + 2y + 4$ bước. @exr:turm-add-proof yêu cầu chứng minh điều này bằng phép đếm.

::: figure fig:turm-trace {fig=f5-turm-trace width=1.0}
Máy Add và lần chạy của nó trên $11 \sqcup 1$, đầu vào $2, 1$ trong hệ đơn phân. Bên trái, bảy hàng của bảng của nó. Bên phải, các cấu hình $u\,q\,v$ sau $0, 1, \dots, 10$ bước, với trạng thái in đậm ngay bên trái ký hiệu dưới đầu đọc. Lần chạy dừng ở $h$ sau $10 = 2 \cdot 2 + 2 \cdot 1 + 4$ bước, với đầu đọc ở trên ký hiệu đầu tiên của $111$.
:::

## Tính một hàm

Một máy Turing đọc và viết các từ. Để tính một hàm trên các số, nó phải viết các số thành các từ, và cách đơn giản nhất là hệ đơn phân: số $x$ là từ $1^x$ gồm $x$ chữ số một.

::: definition def:turm-computable (Hàm tính được bằng máy Turing)
Cho $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ là một hàm bộ phận. Một máy Turing $M$ với $1 \in \Sigma$ *tính* $f$ nếu với mọi $x_1, \dots, x_k$, lần chạy của $M$ trên từ $1^{x_1} \sqcup 1^{x_2} \sqcup \cdots \sqcup 1^{x_k}$

1. dừng đúng khi $f(x_1, \dots, x_k) \downarrow$, và
2. khi đó dừng với $1^{f(x_1, \dots, x_k)}$ trên băng từ đầu đọc tới ký hiệu trống đầu tiên bên phải nó, và với mọi ô khác trống.

Hàm $f$ là **tính được bằng máy Turing** nếu có một máy Turing nào đó tính nó. Tương tự, $M$ tính một hàm bộ phận $g \colon \Sigma^* \rightharpoonup \Sigma^*$ nếu lần chạy của nó trên $w$ dừng đúng khi $g(w) \downarrow$, và khi đó dừng với $g(w)$ từ đầu đọc tới ký hiệu trống đầu tiên và mọi ô khác trống.
:::

::: lean def:turm-computable
:::

Vậy Add tính hàm $(x, y) \mapsto x + y$, và hàm này tính được bằng máy Turing. Điều kiện rằng mọi ô khác phải trống ngăn một máy để lại phần nháp bên cạnh câu trả lời của nó. Nó làm cho các máy dễ ghép với nhau hơn: một máy tính $g$ có thể được khởi động trên đầu ra của một máy tính $f$, và hai máy cùng nhau tính $g \circ f$. Điều kiện này tốn ít, vì một máy có thể đánh dấu các ô nó đã dùng và xóa chúng trước khi dừng. Gói này kiểm tra nó trong hàm `Output`.

Các số cũng có thể được viết trong hệ nhị phân, dưới dạng các từ trên $\{ 0, 1 \}$, và @sec:turm-examples làm như vậy. Việc một hàm trên $\mathbb{N}$ có tính được hay không không phụ thuộc vào lựa chọn này: một máy chuyển hệ đơn phân sang hệ nhị phân và ngược lại (@exr:turm-unary-binary). Lựa chọn này thay đổi số bước, và đó là lý do Chương 14 dùng hệ nhị phân.

## Máy của D12

D12 định nghĩa một máy Turing để đếm số bước (@def:npc-turing-machine), và nó khác máy ở đây ở ba chi tiết. Băng của nó có một đầu bên trái, ô $0$, và một bước sang trái tại ô $0$ giữ đầu đọc ở đó. Hàm chuyển của nó là toàn phần, và nó dừng bằng cách chuyển sang một trong hai trạng thái $q_{\mathrm{acc}}$ và $q_{\mathrm{rej}}$, cho câu trả lời có hoặc không. Nó quyết định các tập từ, còn máy ở đây tính các hàm. Không chi tiết nào trong số này thay đổi những gì tính được. Một máy với $\delta$ bộ phận trở thành một máy với $\delta$ toàn phần bằng cách gửi mỗi cặp còn thiếu tới một trạng thái dừng. Các câu trả lời là các từ $1$ và $0$ trên băng. @thm:turm-one-way chỉ ra rằng mỗi loại băng mô phỏng được loại kia.

::: check chk:turm-machine
1. Viết các cấu hình của lần chạy của Add trên $1 \sqcup$, đầu vào $1, 0$. Nó mất bao nhiêu bước, và số đó có bằng $2x + 2y + 4$ không?
2. Một máy có một hàng duy nhất $q_0, \sqcup \mapsto \sqcup, \mathrm{R}, q_0$. Nó làm gì trên từ rỗng, và trên từ $1$? Nó tính hàm một biến nào?
3. Viết cấu hình trong đó băng chứa $\sqcup 0 1 \sqcup \sqcup$ trên các ô $-1, \dots, 3$, đầu đọc ở trên ô $2$ và trạng thái là $q$.
:::
