---
title: "Định lý Scott"
source: content/F9-forcing/10-measurable-cardinals/06-msbl-scott.md
source_hash: "f749ede9"
translator: agent
reviewed_by: ""
---

Lớp $\mathbf{L}$ của Gödel thỏa mãn ZFC và GCH, và nó là mô hình trong nhỏ nhất. Trong Mục 3.5, ta đã hỏi có nên lấy $\mathbf{V} = \mathbf{L}$ làm một tiên đề hay không. Năm 1961, Dana Scott tìm ra một lập luận mạnh chống lại điều đó [@scott1961]. Mọi việc chuẩn bị đã xong, nên chứng minh rất ngắn.

::: theorem thm:msbl-scott (Scott)
Nếu có một bản số đo được, thì $\mathbf{V} \ne \mathbf{L}$.
:::

::: proof
Giả sử có một bản số đo được và $\mathbf{V} = \mathbf{L}$. Cho $\kappa$ là bản số đo được *nhỏ nhất*. Lấy một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$, và cho $j : \mathbf{V} \to M$ là phép nhúng của @thm:msbl-embedding.

Lớp $M$ là một mô hình trong. Theo @thm:cstr-minimal, ta có $\mathbf{L} \subseteq M$. Vậy $\mathbf{V} = \mathbf{L} \subseteq M \subseteq \mathbf{V}$, và $M = \mathbf{V}$.

Câu “$\kappa$ là bản số đo được nhỏ nhất” đúng trong $\mathbf{V}$. Theo tính sơ cấp, “$j(\kappa)$ là bản số đo được nhỏ nhất” đúng trong $M$. Nhưng $M = \mathbf{V}$. Vậy $j(\kappa)$ là bản số đo được nhỏ nhất, và $j(\kappa) = \kappa$. Điều này mâu thuẫn với $j(\kappa) > \kappa$.
:::

@fig:msbl-scott cho thấy hai cách nhìn $M$, và vì sao hai cách này không khớp với nhau. Cũng có thể kết thúc chứng minh theo một cách khác: $M = \mathbf{V}$ mâu thuẫn với $U \notin M$ trong @prop:msbl-closure. Cách này không cần bản số nhỏ nhất, nhưng cần chứng minh dài hơn của mệnh đề đó.

::: figure fig:msbl-scott {fig=f9-msbl-scott width=0.8}
Mâu thuẫn. Với $\mathbf{V} = \mathbf{L}$, không có chỗ cho một mô hình trong nào khác $\mathbf{V}$, nên $M = \mathbf{V}$. Khi đó cả $\kappa$ lẫn $j(\kappa)$ đều là bản số đo được nhỏ nhất, trong khi $\kappa < j(\kappa)$.
:::

Chứng minh này dùng hữu hạn trường hợp của tính sơ cấp: việc $M$ thỏa mãn hữu hạn tiên đề của ZF mà chứng minh của $\mathbf{L} \subseteq M$ cần đến, và một phát biểu về các bản số đo được.

## Định lý nói gì về L

Định lý này nói về $\mathbf{V}$, nhưng nó có một hệ quả cho $\mathbf{L}$ mà không cần giả thiết nào.

::: corollary cor:msbl-l (Không có bản số đo được trong L)
ZF chứng minh rằng câu “không có bản số đo được nào” đúng trong $\mathbf{L}$. Vậy nếu ZFC phi mâu thuẫn, thì ZFC với tiên đề “không có bản số đo được nào” phi mâu thuẫn.
:::

::: proof
Các tiên đề của ZFC và câu $\mathbf{V} = \mathbf{L}$ đều đúng trong $\mathbf{L}$. Vậy mọi điều mà ZFC chứng minh từ $\mathbf{V} = \mathbf{L}$ đều đúng trong $\mathbf{L}$, và @thm:msbl-scott là một kết quả như vậy. Khẳng định thứ hai suy ra từ @thm:absm-relative-consistency.
:::

Bây giờ giả sử $\kappa$ đo được trong $\mathbf{V}$, với siêu lọc chuẩn tắc $U$. Khi đó $\kappa$ là một số thứ tự của $\mathbf{L}$, và theo @prop:gchl-inaccessible, nó không đạt tới được trong $\mathbf{L}$. Tính không đạt tới được đi xuống $\mathbf{L}$, còn tính đo được thì không. Cái gì đã mất? Tập $U \cap \mathbf{L}$ có các tính chất của một siêu lọc không chính đối với các tập con của $\kappa$ trong $\mathbf{L}$. Nhưng tập này không phải là một phần tử của $\mathbf{L}$. Nếu muốn có một mô hình trong với một bản số đo được, ta phải đưa $U$ vào mô hình đó: $\kappa$ đo được trong $\mathbf{L}[U]$ (@exr:msbl-l-of-u).

::: example ex:msbl-l-of-real (Các tập nhỏ không giúp được gì)
Cho $\kappa$ là một bản số đo được, và cho $a$ là một số thực, hoặc một tập bất kỳ khác trong $V_\kappa$. Khi đó $\mathbf{V} \ne \mathbf{L}[a]$. Để thấy điều này, cho $j : \mathbf{V} \to M$ là phép nhúng ứng với một siêu lọc trên $\kappa$. Theo phần 3 của @lem:msbl-critical, ta có $a = j(a) \in M$. Theo @thm:cstr-l-of-a, mỗi mô hình trong chứa $a$ như một phần tử thì chứa mọi phần tử của $\mathbf{L}[a]$. Vậy nếu $\mathbf{V} = \mathbf{L}[a]$, thì $M = \mathbf{V}$, trái với phần 3 của @prop:msbl-closure.
:::

Vậy một bản số đo được nằm rất xa $\mathbf{L}$. Ta không thể đi từ $\mathbf{L}$ đến $\mathbf{V}$ bằng cách thêm một số thực, hay một tập trong $V_\kappa$. Mục sau chỉ ra rằng ta có thể thấy khoảng cách này ở một chỗ thấp hơn nhiều, trong tập các số thực.

Định lý Scott không nói rằng $\mathbf{V} = \mathbf{L}$ sai. Định lý nói rằng hai phát biểu loại trừ nhau, và ta chỉ có thể chấp nhận một trong hai. Nếu bạn chấp nhận các bản số đo được, thì bạn bác bỏ $\mathbf{V} = \mathbf{L}$. Nếu bạn chấp nhận $\mathbf{V} = \mathbf{L}$, thì câu hỏi của Ulam có câu trả lời là “không”.

::: check chk:msbl-scott
1. Chứng minh lấy bản số đo được nhỏ nhất. Giả sử bạn lấy một bản số đo được $\kappa$ bất kỳ. Chứng minh không còn đúng ở chỗ nào?
2. Cho $N$ là một mô hình trong. Có thể nào có một bản số đo được trong $\mathbf{V}$ mà không có bản số nào như vậy trong $N$ không? Còn ngược lại thì sao?
3. Giả sử $\mathbf{V} = \mathbf{L}$. Những siêu lũy thừa $\operatorname{Ult}(\mathbf{V}, U)$ nào bị chặn dưới tốt?
:::
