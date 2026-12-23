---
title: "Tập chấp nhận được"
source: content/A9-lie-algebras/09-dynkin-classification/04-dynk-admissible.md
source_hash: "4886e58a"
translator: agent
reviewed_by: ""
---


Bây giờ ta quên các độ dài và chỉ giữ lại các góc. Việc này bỏ đi các mũi tên, và câu hỏi còn lại là một câu hỏi của hình học euclid.

## Các vectơ đơn vị với ít góc

::: definition def:dynk-admissible (Tập chấp nhận được)
Một **tập chấp nhận được** là một tập hữu hạn độc lập tuyến tính $U$ gồm các vectơ có độ dài $1$ trong một không gian euclid sao cho với mọi $u \neq v$ trong $U$
$$ (u, v) \in \left\{0, \ -\tfrac12, \ -\tfrac{\sqrt2}{2}, \ -\tfrac{\sqrt3}{2}\right\} . $$
Đồ thị của nó có các phần tử của $U$ làm đỉnh, với $4(u, v)^2$ cạnh giữa $u$ và $v$.
:::

::: lean def:dynk-admissible
:::

Vậy hai đỉnh được nối bằng $0$, $1$, $2$ hoặc $3$ cạnh. Cho $\alpha_1, \dots, \alpha_n$ là một cơ sở nghiệm của $\Phi$. Các vectơ $\alpha_i/|\alpha_i|$ tạo thành một tập chấp nhận được, theo (B1), @lem:rsys-obtuse và @prop:rsys-pairs. Đồ thị của nó là đồ thị Coxeter của cơ sở nghiệm.

Những đồ thị nào thuộc về các tập chấp nhận được? Các vectơ độc lập, nên mọi tổ hợp của chúng có một hệ số khác không đều có độ dài dương. Nếu một đồ thị có quá nhiều cạnh, ta có thể tìm một tổ hợp mà độ dài của nó sẽ bằng không hoặc là số ảo. Các quy tắc dưới đây đến từ những cách chọn tổ hợp thích hợp.

::: lemma lem:dynk-admissible-rules (Các quy tắc cho tập chấp nhận được) {lean="none: a geometric argument on admissible sets with long case work; Mathlib does not state it"}
Cho $U$ là một tập chấp nhận được có $n \geq 1$ phần tử và đồ thị $\Gamma$.

1. Mọi tập con của $U$ đều chấp nhận được. Đồ thị của nó là phần của $\Gamma$ trên các đỉnh này.
2. Số cặp đỉnh được nối nhỏ hơn $n$.
3. $\Gamma$ không có chu trình, trong đó một chu trình có ít nhất ba đỉnh khác nhau.
4. Tại mỗi đỉnh có nhiều nhất ba cạnh, trong đó một cạnh kép tính là hai và một cạnh ba tính là ba.
5. Cho $v_1, \dots, v_k \in U$ là một xích gồm các cạnh đơn: $v_i$ và $v_{i+1}$ được nối bằng một cạnh với $1 \leq i < k$. Hãy thay $k$ vectơ ấy bằng một vectơ $v = v_1 + \dots + v_k$. Tập mới chấp nhận được. Đồ thị của nó là $\Gamma$ với xích ấy co lại thành một đỉnh $v$, và mọi cạnh từ xích đến một đỉnh khác $u$ trở thành một cạnh từ $v$ đến $u$.
:::

::: proof
1. Mọi điều kiện chỉ liên quan đến các phần tử của tập con.

2. Vectơ $w = \sum_{u \in U} u$ khác $0$, vì $U$ độc lập tuyến tính. Vậy
$$ 0 < (w, w) = n + \sum_{\{u, u'\}} 2(u, u'), $$ {#eq:dynk-sum-length}
trong đó tổng lấy theo các cặp phần tử khác nhau. Với một cặp được nối $2(u, u') \leq -1$, và với các cặp khác nó là $0$. Vậy có ít hơn $n$ cặp được nối.

3. Theo quy tắc 1, $k$ đỉnh của một chu trình tạo thành một tập chấp nhận được. Nó có ít nhất $k$ cặp được nối, trái với quy tắc 2.

4. Cho $v_1, \dots, v_k$ là các đỉnh được nối với $u$. Theo quy tắc 3 không có hai đỉnh nào trong đó được nối với nhau, vì $u, v_i, v_j$ sẽ tạo thành một chu trình. Vậy $v_1, \dots, v_k$ trực chuẩn. Vì $u$ không thuộc không gian sinh của chúng, hình chiếu trực giao của nó xuống không gian sinh ấy ngắn hơn $u$. Vậy $\sum_i (u, v_i)^2 < (u, u) = 1$. Số cạnh tại $u$ là $\sum_i 4(u, v_i)^2 < 4$.

5. Tập mới độc lập tuyến tính. Theo quy tắc 3 các đỉnh $v_i$ và $v_j$ với $j > i + 1$ không được nối, vì xích giữa chúng sẽ khép lại thành một chu trình. Vậy $(v, v) = k + 2(k - 1)(-\tfrac12) = 1$. Cho $u \in U$ nằm ngoài xích. Nếu $u$ được nối với hai đỉnh của xích, sẽ có một chu trình. Vậy $u$ được nối với nhiều nhất một $v_i$. Khi đó $(u, v) = (u, v_i)$, hoặc $(u, v) = 0$ nếu không có đỉnh nào như vậy. Trong cả hai trường hợp nó là một trong bốn số trên, và $u$ có số cạnh đến $v$ bằng số cạnh đến xích.
:::

@fig:dynk-contraction cho thấy hai quy tắc cuối phối hợp với nhau như thế nào. Một đồ thị có thể thỏa mãn quy tắc 4 tại mỗi đỉnh. Nếu ta co một xích lại, các cạnh ở hai đầu của nó gặp nhau tại một đỉnh, và có thể có quá nhiều cạnh ở đó.

::: figure fig:dynk-contraction {fig=a9-dynk-contraction width=0.95}
Quy tắc 5: xích $v_1, v_2, v_3$ gồm các cạnh đơn ở bên trái co lại thành một đỉnh $v = v_1 + v_2 + v_3$ ở bên phải. Các cạnh đến những đỉnh $a$, $b$, $c$ và $d$ vẫn còn, và $v$ có bốn cạnh. Vậy theo quy tắc 4 không đồ thị nào trong hai đồ thị này thuộc về một tập chấp nhận được.
:::

## Các đồ thị bị cấm

@fig:dynk-forbidden cho thấy bốn đồ thị vi phạm các quy tắc.

::: figure fig:dynk-forbidden {fig=a9-dynk-forbidden width=1}
Bốn đồ thị mà không tập chấp nhận được nào có: (a) một chu trình, (b) một đỉnh có bốn cạnh, (c) hai đỉnh rẽ nhánh, (d) hai cạnh kép. Trong (c) và (d) xích được tô màu co lại thành một đỉnh có bốn cạnh.
:::

::: example ex:dynk-forbidden (Bốn đồ thị bị cấm)
Các đồ thị của @fig:dynk-forbidden bị loại vì những lý do sau.

- Một chu trình mâu thuẫn với quy tắc 3.
- Một đỉnh có bốn cạnh đơn mâu thuẫn với quy tắc 4. Một đỉnh có hai cạnh kép, hoặc có một cạnh ba và thêm một cạnh nữa, cũng vậy.
- Một đỉnh rẽ nhánh là một đỉnh có ba đỉnh kề. Nếu có hai đỉnh như vậy mà giữa chúng chỉ có các cạnh đơn, hãy lấy hai đỉnh gần nhau nhất. Xích giữa chúng có thêm hai cạnh ở mỗi đầu. Theo quy tắc 5 ta co nó lại thành một đỉnh có bốn cạnh, trái với quy tắc 4.
- Nếu có hai cạnh kép, hãy lấy hai cạnh kép gần nhau nhất, và co xích giữa chúng lại. Ta được một đỉnh có hai cạnh kép, tức là lại có bốn cạnh.
:::

Ta cũng có thể thấy mâu thuẫn trong một vectơ. Cho $u$ có bốn đỉnh kề $v_1, \dots, v_4$ với các cạnh đơn, trong đó không có hai đỉnh nào được nối với nhau. Khi đó
$$ (2u + v_1 + v_2 + v_3 + v_4, \ 2u + v_1 + v_2 + v_3 + v_4) = 4 + 4 + 2 \cdot 2 \cdot 4 \cdot (-\tfrac12) = 0 . $$
Nhưng $2u + v_1 + v_2 + v_3 + v_4 \neq 0$ nếu các vectơ độc lập. @exr:dynk-rules tìm một vectơ như vậy cho mỗi đồ thị bị cấm, và điều này cho một chứng minh thứ hai.

Các quy tắc không loại ra mọi đồ thị sai. Một xích gồm năm đỉnh với cạnh kép nằm giữa đỉnh thứ hai và đỉnh thứ ba thỏa mãn cả năm quy tắc. Một đỉnh rẽ nhánh với ba nhánh dài cũng vậy. Với hai dạng này ta cần giá trị chính xác của một góc, và mục tiếp theo tính nó.

::: check chk:dynk-admissible
1. Một tập chấp nhận được có một cạnh ba giữa $u$ và $v$ và một đồ thị liên thông. Nó có bao nhiêu phần tử?
2. Dùng quy tắc 2 để chứng tỏ rằng đồ thị của một tập chấp nhận được có $n$ phần tử và $n - 1$ cặp được nối là liên thông.
3. Co một xích lại để chứng tỏ rằng một đồ thị liên thông có một cạnh kép và một đỉnh rẽ nhánh không phải là đồ thị của một tập chấp nhận được.
:::
