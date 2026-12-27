---
title: "Logic trước, lượng từ sau"
source: content/F13-proof-theory/02-cuts-and-herbrand/06-focl-midsequent.md
source_hash: "121cee75"
translator: agent
reviewed_by: ""
---

Phép suy dẫn của câu về người uống rượu trong @sec:focl-skolem có một dạng đặc biệt. Ở trên cùng là một dãy suy diễn không có lượng từ, và ở dưới nó chỉ có các bước cho lượng từ. Gentzen thấy rằng mỗi phép suy dẫn của các công thức dạng tiền tố đều đưa được về dạng này. Ông gọi kết quả này là Hauptsatz tăng cường.

::: theorem thm:focl-midsequent (Định lý dãy suy diễn giữa) {lean="none: Mathlib chưa có phép tính này"}
Cho $\Gamma$ là một tập hữu hạn các công thức dạng tiền tố và giả sử $\Gamma$ suy dẫn được. Khi đó $\Gamma$ có một phép suy dẫn không có cắt chứa một dãy suy diễn $\Delta$ không có lượng từ sao cho

1. ở trên $\Delta$ chỉ có các tiên đề và các bước cho $\wedge$ và $\vee$;
2. ở dưới $\Delta$ chỉ có các bước cho $\forall$ và $\exists$.
:::

Dãy suy diễn $\Delta$ là *dãy suy diễn giữa* (midsequent). Các bước cho lượng từ có một tiền đề, nên ở dưới $\Delta$ phép suy dẫn là một chuỗi. **Định lý dãy suy diễn giữa** đúng cả khi có đẳng thức và có biến tự do. Để chứng minh, ta bắt đầu từ một phép suy dẫn bất kỳ không có cắt, lấy các bước cho lượng từ của nó và thực hiện lần lượt từng bước. Mối nguy duy nhất là điều kiện về các biến riêng, vì vậy thứ tự phải đúng.

::: proof
Theo @thm:focl-cut-elimination, $\Gamma$ có một phép suy dẫn không có cắt. Trước hết ta làm cho nó trở thành *chính quy*: mỗi bước cho $\forall$ có biến riêng của riêng bước đó, và biến này chỉ tự do trong các dãy suy diễn ở trên bước ấy. Để làm như vậy, ta lần lượt xét từng bước cho $\forall$. Theo phần 2 của @lem:focl-inversion, một biến không xuất hiện ở chỗ nào khác có thể thế chỗ của biến riêng trong phép suy dẫn của tiền đề. Cây không thay đổi hình dạng.

Gọi $S_1, \dots, S_N$ là tất cả các bước cho lượng từ, theo một thứ tự sao cho mỗi bước đứng trước mọi bước ở dưới nó. Gọi $E_i$ là công thức phụ của $S_i$ và $F_i$ là công thức chính của $S_i$. Gọi $\Delta_0$ là tập các công thức không có lượng từ trong số các công thức của $\Gamma$ và các $E_i$. Theo @lem:focl-instances, $\Delta_0$ hằng đúng logic, và theo @lem:focl-quantifier-free, nó có một phép suy dẫn chỉ với các bước cho $\wedge$ và $\vee$.

Bây giờ ta định nghĩa $\Delta_i$ với $i = 1, \dots, N$. Nếu $E_i$ không thuộc $\Delta_{i-1}$, đặt $\Delta_i = \Delta_{i-1}$. Trong trường hợp còn lại, ta suy ra $\Delta_i$ từ $\Delta_{i-1}$ bằng quy tắc của $S_i$: đặt $F_i$ vào chỗ của $E_i$, nhưng giữ lại $E_i$ nếu nó thuộc $\Gamma$ hoặc bằng $E_j$ với một $j > i$ nào đó. Ta khẳng định:

> Mỗi công thức của $\Delta_i$ thuộc $\Gamma$ hoặc bằng $E_j$ với một $j > i$ nào đó.

Với $\Delta_0$, điều này rõ ràng theo định nghĩa. Trong bước từ $i - 1$ tới $i$, công thức $E_i$ mất đi, trừ khi khẳng định cho phép nó ở lại. Công thức mới là $F_i$. Trong phép suy dẫn đã cho, $F_i$ thuộc kết luận của $S_i$. Hãy đi theo công thức này xuống tới gốc. Hoặc nó vẫn còn ở cuối, và khi đó nó thuộc $\Gamma$, hoặc nó là công thức phụ của một bước ở dưới $S_i$. Bước đó không phải là bước cho $\wedge$ hoặc $\vee$, vì khi ấy công thức chính của bước đó sẽ là một công thức dạng tiền tố có dạng $A \wedge B$ hoặc $A \vee B$ với một lượng từ ở bên trong. Vậy nó là một bước $S_j$ với $j > i$, và $F_i = E_j$.

Tiếp theo ta kiểm tra điều kiện khi $S_i$ là một bước cho $\forall$ với biến riêng $y$. Ta phải chỉ ra rằng $y$ không tự do trong $\Delta_i$. Biến này không tự do trong $\Gamma$. Nếu $y$ tự do trong $E_j$ với $j > i$ thì tiền đề của $S_j$ sẽ là một dãy suy diễn ở trên $S_i$, vì phép suy dẫn là chính quy. Khi đó $S_j$ cũng sẽ ở trên $S_i$, trái với $j > i$. Vậy theo khẳng định, $y$ không tự do trong công thức nào của $\Delta_i$.

Theo khẳng định cho $i = N$, mọi công thức của $\Delta_N$ thuộc $\Gamma$. Một công thức $F$ thuộc $\Gamma$ có thể còn thiếu, nếu phép suy dẫn đã cho không hề dùng nó. Khi đó ta thêm ma trận của nó vào $\Delta_0$ và vào mọi dãy suy diễn $\Delta_i$, với một biến mới cho mỗi lượng từ. Ở cuối, ta đặt các lượng từ vào trước ma trận này, từ trong ra ngoài. Các biến là mới, nên mỗi bước cho $\forall$ đều đúng.
:::

::: example ex:focl-midsequent (Các bước đổi thứ tự)
Ở cuối @ex:focl-one-cut ta đã có một phép suy dẫn không có cắt của $H, G$, với $H = \exists x \, (\neg P(x) \vee \neg Q(x))$ và $G = P(c) \wedge P(d)$. Bước cuối của nó là bước cho $\wedge$, và hai bước cho $\exists$ đứng ở trên bước này. Các công thức phụ của hai bước đó là $\neg P(c) \vee \neg Q(c)$ và $\neg P(d) \vee \neg Q(d)$. Vậy dãy suy diễn giữa là
$$ \neg P(c) \vee \neg Q(c), \quad \neg P(d) \vee \neg Q(d), \quad P(c) \wedge P(d). $$
Hai bước cho $\exists$ ở dưới nó, trước hết với $c$ rồi với $d$, cho $H, G$. @fig:focl-midsequent cho thấy cả hai phép suy dẫn. Phép suy dẫn cũ rẽ nhánh sớm, và mỗi nhánh cần một trường hợp riêng. Phép suy dẫn mới có mọi trường hợp riêng trong một dãy suy diễn.
:::

::: figure fig:focl-midsequent {fig=f13-focl-midsequent width=1.0}
Phép suy dẫn của @ex:focl-midsequent trước và sau khi đổi thứ tự. Bên trái, bước cho $\wedge$ là bước cuối cùng. Bên phải, bước này đứng ở trên dãy suy diễn giữa, được đánh dấu trong hình, và hai bước cho $\exists$ là các bước cuối cùng. Các công thức $H_c$ và $H_d$ là hai trường hợp riêng của ma trận của $H$.
:::

Nếu các công thức của $\Gamma$ không có lượng từ nào khác $\exists$ thì dãy suy diễn giữa là một tuyển Herbrand. Nếu có cả lượng từ $\forall$ thì nó là một tuyển Herbrand trong đó các biến thay cho các giá trị của các hàm Herbrand. Vì vậy @thm:focl-midsequent là một dạng thứ hai của định lý Herbrand, và nó không cần ký hiệu hàm mới nào.

Định lý sai đối với các công thức không có dạng tiền tố. Lấy $\forall x \, P(x) \vee \exists x \, \neg P(x)$. Trong mỗi phép suy dẫn không có cắt, bước cuối phải là một bước cho $\vee$, và các bước cho lượng từ phải đứng ở trên bước đó. Với những công thức như vậy, trước hết ta lấy một dạng tiền tố.

::: check chk:focl-midsequent

1. Dãy suy diễn giữa của phép suy dẫn của câu về người uống rượu trong @sec:focl-skolem là gì?
2. Trong chứng minh, vì sao ta cần mỗi bước đứng trong danh sách trước mọi bước ở dưới nó?
3. Một dãy suy diễn giữa có thể chứa một công thức của $\Gamma$ hay không?
:::
