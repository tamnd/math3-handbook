---
title: Các hệ quả
source: content/F5-computability/06-halting-problem/05-halt-consequences.md
source_hash: "eac53361"
translator: agent
reviewed_by: ""
---

Mỗi kết quả của mục này nói rằng một đối tượng tự nhiên nào đó không tính được, bằng một phép quy dẫn về @thm:halt-halting hoặc bằng lập luận đường chéo.

## Không có cận cho thời gian chạy

Một chương trình dừng trên $e$ thì dừng sau một số bước nào đó. Nếu số bước đó có thể được chặn trước, chương trình phổ dụng chỉ phải chờ chừng ấy bước.

::: proposition prop:halt-time-bound (Không có cận tính được cho thời gian)
Không có hàm toàn phần tính được $b$ nào sao cho với mọi $e \in K$, lần chạy của $P_e$ trên $e$ dừng trong vòng $b(e)$ bước.
:::

::: proof
Giả sử $b$ là một hàm như vậy. Để quyết định xem $e \in K$ hay không, ta tính $b(e)$, chạy $P_e$ trên $e$ trong $b(e)$ bước, và trả lời $1$ nếu lần chạy đã dừng tới lúc đó và $0$ nếu chưa. Lần chạy $b(e)$ bước là tính được: bắt đầu từ $\operatorname{init}_1(e, e)$ và áp dụng $\operatorname{step}$ nhiều nhất $b(e)$ lần, mỗi lần kiểm tra $\operatorname{Halt}$ (@thm:murec-step-primitive). Nếu $e \in K$, lần chạy dừng trong vòng $b(e)$ bước và câu trả lời là $1$. Nếu $e \notin K$, lần chạy không bao giờ dừng và câu trả lời là $0$. Vậy $\chi_K$ tính được, điều này mâu thuẫn với @thm:halt-halting.
:::

::: lean prop:halt-time-bound
:::

Bản thân thời gian chạy của $P_e$ trên $e$ là bộ phận tính được, với miền xác định $K$; điều mà mệnh đề loại trừ là một cận toàn phần tính được.

## Hải ly bận rộn

Chương 2 đã định nghĩa hàm $\Sigma(n)$ của Radó, số lớn nhất các chữ số $1$ mà một máy với $n$ trạng thái để lại trên băng trống khi nó dừng (@def:turm-busy-beaver). Phép tìm kiếm của Chương 2 chỉ cho các cận dưới, và Lin đã chứng minh chúng là chính xác với $n = 3$. Một phép tìm kiếm không thể làm hơn, vì nó không thể phân biệt một máy dừng muộn với một máy không bao giờ dừng. Định lý tiếp theo nói rằng không phương pháp nào làm được.

::: theorem thm:halt-busy-beaver (Radó) {lean="none: thư viện này chưa có hàm hải ly bận rộn"}
Với mọi hàm toàn phần tính được $f \colon \mathbb{N} \to \mathbb{N}$ có một $n_0$ với $\Sigma(n) > f(n)$ với mọi $n \ge n_0$. Nói riêng, $\Sigma$ không tính được, và $S$ cũng vậy.
:::

::: proof
Đặt $F(x) = x^2 + \sum_{i \le x} f(i)$. Khi đó $F$ toàn phần và tính được, bằng một vòng lặp theo $i \le x$. Nó thỏa mãn $F(x) \ge f(x)$ và $F(x) \ge x^2$, và nó tăng, vì $F(x + 1) - F(x) = 2x + 1 + f(x + 1) > 0$.

Theo @thm:turm-equivalence và @exr:turm-two-symbols-proof, có một máy $M_F$ với bảng chữ cái băng $\{ \sqcup, 1 \}$ tính $F$ theo nghĩa của @def:turm-computable. Ta có thể giả sử rằng $M_F$ chỉ dừng bằng cách đi vào một trạng thái $h$ không có hàng nào: thay mỗi hàng thiếu $q, a$ bằng $q, a \mapsto a, \mathrm{R}, h'$, trong đó $h'$ là một trạng thái mới với các hàng $h', b \mapsto b, \mathrm{L}, h$. Gọi $C$ là số trạng thái của $M_F$ khác $h$.

Với $x \ge 1$, gọi $\mathrm{Wr}_x$ là máy với các trạng thái $A_1, \dots, A_x, B$ và các hàng $A_i, \sqcup \mapsto 1, \mathrm{L}, A_{i + 1}$ với $i < x$, $A_x, \sqcup \mapsto 1, \mathrm{L}, B$ và $B, \sqcup \mapsto \sqcup, \mathrm{R}, h$. Trên băng trống, nó viết $1^x$ từ phải sang trái và dừng với đầu đọc trên chữ số $1$ đầu tiên, sau $x + 1$ bước. Với $x = 0$, $\mathrm{Wr}_0$ có một trạng thái duy nhất $B$. Ghép ba máy thành một máy $M$: $\mathrm{Wr}_x$, rồi một bản sao của $M_F$ bắt đầu tại chỗ $\mathrm{Wr}_x$ đi vào $h$, rồi một bản sao thứ hai của $M_F$ bắt đầu tại chỗ bản thứ nhất đi vào $h$. Trên băng trống, $M$ viết $1^x$, biến nó thành $1^{F(x)}$ rồi thành $1^{F(F(x))}$, mỗi lần với mọi ô khác đều trống, như @def:turm-computable đòi hỏi.

Theo dạng của @def:turm-busy-beaver, trạng thái dừng của $M$ là $H$, và mỗi hàng mà $M$ thiếu, vốn không bao giờ được lần chạy của nó dùng tới, viết lại cái nó đọc, di chuyển sang phải và đi tới $H$. Vậy $M$ có $n = x + 1 + 2C$ trạng thái, và
$$ \Sigma(x + 1 + 2C) \ge F(F(x)). $$ {#eq:halt-beaver-bound}
Bây giờ lấy $x$ đủ lớn để $x^2 > x + 1 + 2C$. Vì $F$ tăng và $F(x) \ge x^2$,
$$ F(F(x)) \ge F(x^2) > F(x + 1 + 2C) \ge f(x + 1 + 2C). $$
Cùng với @eq:halt-beaver-bound, điều này cho $\Sigma(n) > f(n)$ với $n = x + 1 + 2C$, với mọi $x$ như vậy, nên với mọi $n$ từ một $n_0$ nào đó trở đi.

Nếu $\Sigma$ tính được thì định lý với $f = \Sigma$ sẽ cho $\Sigma(n) > \Sigma(n)$. Vì $S(n) \ge \Sigma(n)$, hàm $S$ cũng vượt mọi hàm toàn phần tính được, và nó không tính được.
:::

@fig:halt-busy-beaver so sánh các giá trị đã biết với hai hàm tăng nhanh. Cho tới $n = 4$ các giá trị còn nhỏ: $\Sigma(4) = 13$ nhỏ hơn $2^4 = 16$. Tại $n = 5$, $\Sigma(5) = 4098$ lớn hơn $34$ lần $5! = 120$, và $S(5)$ gấp khoảng $393\,000$ lần số đó.

::: figure fig:halt-busy-beaver {fig=f5-halt-busy-beaver width=0.85}
Các hàm hải ly bận rộn $\Sigma(n)$ và $S(n)$ với $n \le 5$, bên cạnh $2^n$ và $n!$, trên thang lôgarit. Các giá trị của $\Sigma$ và $S$ là các giá trị trong bảng ở Chương 2.
:::

## Các hàm không có mở rộng toàn phần

Một hàm bộ phận tính được có thể không xác định theo một cách cốt yếu. Nó có thể hoàn toàn không có mở rộng toàn phần tính được nào.

::: theorem thm:halt-no-extension (Một hàm không có mở rộng tính được)
Hàm bộ phận $\psi(e) \simeq \varphi_e(e) + 1$ là bộ phận tính được, miền xác định của nó là $K$, và không có hàm toàn phần tính được $g$ nào có $g(e) = \psi(e)$ với mọi $e \in K$.
:::

::: proof
$\psi(e) \simeq \Phi(e, e) + 1$ là bộ phận tính được theo @thm:halt-universal, và nó xác định đúng khi $\varphi_e(e) \downarrow$. Cho $g$ là toàn phần tính được, và gọi $d$ là một chỉ số của $g$. Khi đó $\varphi_d(d) = g(d)$ xác định, nên $d \in K$. Nếu $g$ mở rộng $\psi$ thì $g(d) = \psi(d) = \varphi_d(d) + 1 = g(d) + 1$, điều này sai.
:::

::: lean thm:halt-no-extension
:::

Tập $\{ e : \varphi_e \text{ total} \}$ cũng không quyết định được (@exr:halt-total-set), và Chương 8 chứng minh rằng nó thậm chí không liệt kê được.

::: check chk:halt-consequences
1. Hãy viết các hàng của máy $\mathrm{Wr}_2$ trong chứng minh của @thm:halt-busy-beaver, và lần chạy của nó trên băng trống.
2. Hãy áp dụng chứng minh của @thm:halt-no-extension cho chính $\psi$, vốn là bộ phận tính được. Vì sao không có mâu thuẫn?
3. Trong chứng minh của @thm:halt-busy-beaver, vì sao cần $F$? Điều gì hỏng với $\Sigma(x + 1 + 2C) \ge f(f(x))$ khi $f(x) = 0$?
:::
