---
title: Các lý thuyết kiểu yếu hơn
source: content/F7-type-theory/13-strength/05-tstr-weak.md
source_hash: "7f42b58a"
translator: agent
reviewed_by: ""
---

Dưới Lean trên chiếc thang của @fig:tstr-opening là các lý thuyết kiểu có ít vũ trụ hơn, không có `Prop` phi vị từ, hoặc không có vũ trụ nào. Mục này xác định vị trí của một số lý thuyết như vậy, và phát biểu phép diễn giải của Aczel cho một lý thuyết tập hợp trong một lý thuyết kiểu.

## Lý thuyết kiểu không có vũ trụ

Lý thuyết kiểu Martin-Löf có các kiểu Π, các kiểu Σ, các tổng, các kiểu đồng nhất, các số tự nhiên, kiểu đơn vị và kiểu rỗng [@martinlof1984]. Số học Heyting, dạng trực giác của số học Peano, được diễn giải trong lý thuyết này bằng cách đọc mệnh đề là kiểu, trừ tiên đề thứ tư của Peano. Cách đọc này lấy $\forall$ là Π, $\exists$ là Σ, $\vee$ là một tổng và $=$ là một kiểu đồng nhất. Một tiên đề quy nạp trở thành hàm đệ quy nguyên thủy của `Nat` với một họ kiểu làm động cơ. Smith đã chỉ ra rằng lý thuyết không có vũ trụ không chứng minh được tiên đề thứ tư $\neg(0 = n + 1)$ [@smith1988]. Với một vũ trụ $U$, phép đệ quy theo $n$ định nghĩa một họ kiểu trong $U$, bằng kiểu đơn vị tại $0$ và bằng $\bot$ tại $n + 1$. Khi đó một chứng minh của $0 = n + 1$ mang phần tử của kiểu đơn vị tới $\bot$. Vậy phép diễn giải cần một vũ trụ, hoặc cần tiên đề thứ tư như một quy tắc mới.

Một vũ trụ thêm độ mạnh. Các kiểu W trên $U$ cho các cây bị chặn dưới tốt với các nhánh được đánh chỉ số bởi một kiểu nhỏ bất kỳ. Với $U$ và các kiểu W, lý thuyết này chứng minh được tính phi mâu thuẫn của một hệ con cổ điển mạnh của số học bậc hai, hệ con có tiên đề hiểu $\Delta^1_2$ và quy nạp thanh [@griffor1994]. Mọi lý thuyết này đều là vị từ: không kiểu nào lượng hóa trên một vũ trụ chứa chính nó. F13 đo chúng bằng các số thứ tự. Lean có `Prop` phi vị từ, thứ mà Hệ F đã cho thấy là mạnh (@thm:girsn-unprovable).

## Các tập hợp của Aczel

Aczel diễn giải một lý thuyết tập hợp kiến thiết trong lý thuyết kiểu Martin-Löf có một vũ trụ $U$ và các kiểu W [@aczel1978]. Một tập hợp là một cây bị chặn dưới tốt: một kiểu $A$ trong $U$ gồm các nhánh, và với mỗi nhánh, một tập hợp nằm dưới nhánh đó. Kiểu các tập hợp là kiểu W của @def:indt-w-type
$$ V = \mathrm{W}_{A : U}\,A , \qquad \mathrm{sup}\,A\,f : V \quad \text{với } A : U \text{ và } f : A \to V . $$ {#eq:tstr-aczel-v}
Đẳng thức của các tập hợp được định nghĩa bằng đệ quy trên cả hai cây. Hai tập hợp $\mathrm{sup}\,A\,f$ và $\mathrm{sup}\,B\,g$ bằng nhau khi mỗi $f\,a$ bằng một $g\,b$ nào đó, và mỗi $g\,b$ bằng một $f\,a$ nào đó. Quan hệ thuộc được định nghĩa như sau: $x \in \mathrm{sup}\,B\,g$ khi $x$ bằng một $g\,b$ nào đó. @fig:tstr-aczel cho thấy ba tập hợp.

::: figure fig:tstr-aczel {fig=f7-tstr-aczel width=1.0}
Các tập hợp như các cây bị chặn dưới tốt trong phép diễn giải của Aczel. Tập rỗng là $\mathrm{sup}\,\bot\,f$, một gốc không có nhánh nào. Tập $\{\emptyset\}$ có một nhánh, được đánh chỉ số bởi kiểu đơn vị, đi tới tập rỗng. Tập $\{\emptyset, \{\emptyset\}\}$ có hai nhánh, được đánh chỉ số bởi `Bool`. Thứ tự của các nhánh không quan trọng, và một nhánh lặp lại cho ra một tập hợp bằng tập ban đầu.
:::

::: theorem thm:tstr-aczel (Phép diễn giải của Aczel) {lean="none: Lean không định nghĩa lý thuyết tập hợp kiến thiết CZF và cách diễn giải nó trong lý thuyết kiểu"}
Với đẳng thức và quan hệ thuộc ở trên, mọi tiên đề của lý thuyết tập hợp kiến thiết CZF đều đúng trong $V$. Vậy CZF phi mâu thuẫn tương đối với lý thuyết kiểu Martin-Löf có một vũ trụ và các kiểu W.
:::

Ta phát biểu định lý mà không chứng minh. CZF là một lý thuyết tập hợp trên logic trực giác. Nó không có tiên đề tập lũy thừa, và tiên đề tách của nó được thu hẹp vào các công thức có các lượng từ bị chặn bởi các tập hợp. Cách mã hóa của Werner trong @thm:tstr-werner là cùng loại cây đó với `Type` thay cho $U$. Khi đó `Prop` phi vị từ cho tập lũy thừa, và luật bài trung cùng với TTDA và TTCA cho phần còn lại của ZFC.

::: check chk:tstr-weak
1. Trong @eq:tstr-aczel-v, vì sao $A$ phải nằm trong $U$ chứ không thể là một kiểu bất kỳ?
2. Vì sao $\mathrm{sup}\,\bot\,f$ bằng $\mathrm{sup}\,\bot\,g$ với hai hàm bất kỳ $f, g : \bot \to V$?
:::
