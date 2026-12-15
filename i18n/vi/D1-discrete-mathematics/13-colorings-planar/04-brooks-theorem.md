---
title: Định lý Brooks
source: content/D1-discrete-mathematics/13-colorings-planar/04-brooks-theorem.md
source_hash: "5e0f35d7"
translator: agent
reviewed_by: ""
---

Các đồ thị đầy đủ và các chu trình lẻ đạt cận tham lam $\chi(G) \le \Delta(G) + 1$. Có những đồ thị khác cần $\Delta(G) + 1$ màu không? Năm 1941 R. L. Brooks chứng minh rằng không có, miễn là đồ thị liên thông [@brooks1941]. Ta phát biểu định lý của ông, chứng minh một trường hợp riêng quan trọng, và để chứng minh đầy đủ cho các sách trong phần ghi chú.

## Phát biểu

::: theorem thm:brooks (Định lý Brooks)
Cho $G$ là một đồ thị liên thông. Nếu $G$ không phải là một đồ thị đầy đủ và cũng không phải là một chu trình có độ dài lẻ, thì
$$ \chi(G) \le \Delta(G) . $$ {#eq:col-brooks}
:::

Ta cần cả hai ngoại lệ. Với $K_n$ ta có $\Delta = n - 1$ và $\chi = n$. Với một chu trình lẻ ta có $\Delta = 2$ và $\chi = 3$. Định lý nói rằng đây là các đồ thị liên thông duy nhất đạt cận tham lam.

Với $\Delta \le 2$ định lý là dễ: một đồ thị liên thông có $\Delta \le 1$ là $K_1$ hoặc $K_2$, và một đồ thị liên thông có $\Delta = 2$ là một đường đi hoặc một chu trình. Vậy nội dung nằm ở trường hợp $\Delta \ge 3$.

## Một trường hợp riêng

Khi có một đỉnh có bậc nhỏ hơn $\Delta(G)$, ta dễ tìm một thứ tự tốt cho thuật toán tham lam. Ý tưởng là tô đỉnh đó sau cùng, và tô mọi đỉnh khác khi một trong các đỉnh kề của nó vẫn chưa được tô.

::: proposition prop:col-brooks-nonregular (Định lý Brooks cho các đồ thị không chính quy)
Cho $G$ là một đồ thị liên thông có một đỉnh $r$ với bậc nhỏ hơn $\Delta(G)$. Khi đó $\chi(G) \le \Delta(G)$.
:::

::: proof
Cho $\Delta = \Delta(G)$, và cho $d(v)$ là khoảng cách từ $v$ tới $r$, là một số hữu hạn vì $G$ liên thông. Sắp xếp các đỉnh theo khoảng cách giảm dần, sao cho một đỉnh xa $r$ hơn đứng trước, và đặt $r$ sau cùng. Chạy thuật toán tham lam theo thứ tự này.

Lấy một đỉnh $v \ne r$. Một đường đi ngắn nhất từ $v$ tới $r$ bắt đầu bằng một cạnh tới một đỉnh kề $u$ với $d(u) = d(v) - 1$. Đỉnh $u$ này đứng sau $v$ trong thứ tự, nên nó chưa được tô khi $v$ được tô. Vậy nhiều nhất $\deg(v) - 1 \le \Delta - 1$ đỉnh kề của $v$ được tô trước $v$, và thuật toán tham lam cho $v$ một màu không vượt quá $\Delta$. Đỉnh $r$ đứng sau cùng, và nó có $\deg(r) \le \Delta - 1$ đỉnh kề, nên nó cũng nhận một màu không vượt quá $\Delta$.
:::

Thứ tự trong chứng minh liệt kê các đỉnh của một cây tìm kiếm theo chiều rộng từ $r$, đọc theo chiều ngược lại. Mỗi đỉnh được tô khi đỉnh cha của nó trong cây vẫn còn trống. Ý tưởng này cũng là bước mở đầu của chứng minh định lý đầy đủ. Với một đồ thị chính quy, chứng minh chọn đỉnh cuối cùng và hai đỉnh kề của nó một cách cẩn thận, sao cho hai đỉnh kề này nhận cùng một màu. Khi đó đỉnh cuối cùng vẫn chỉ thấy nhiều nhất $\Delta - 1$ màu. Bạn có thể đọc chứng minh này, của L. Lovász, trong [@west2001, Section 5.1] hoặc [@diestel2017, Section 5.2].

::: example ex:col-brooks-examples (Định lý Brooks khi áp dụng)
1. Đồ thị Petersen liên thông, 3-chính quy, không đầy đủ và không phải là một chu trình. Vậy $\chi \le 3$ theo @thm:brooks, và nó có một chu trình độ dài 5, nên $\chi = 3$.
2. Bánh xe $W_5$ liên thông với $\Delta = 5$, và các đỉnh trên vành của nó có bậc $3 < 5$. @prop:col-brooks-nonregular cho $\chi(W_5) \le 5$. Giá trị thật là 4, nên cận này không nhất thiết sắc.
3. Đồ thị lập phương $Q_3$ là 3-chính quy với $\chi = 2$, thấp hơn nhiều so với $\Delta = 3$.
:::

::: pitfall pit:col-brooks-connected (Hãy đọc kỹ các giả thiết của định lý Brooks)
Định lý nói về các đồ thị liên thông. Một đồ thị có hai thành phần liên thông, một tam giác và một đường đi dài, có $\Delta = 2$ và cần 3 màu. Điều này không mâu thuẫn: tam giác là một thành phần đầy đủ. Ngoài ra, ngoại lệ là một chu trình lẻ, không phải một đồ thị chứa một chu trình lẻ: bánh xe $W_5$ chứa một chu trình độ dài 5, nhưng định lý vẫn áp dụng được cho nó.
:::

::: check chk:col-brooks
1. @thm:brooks nói gì về một đồ thị liên thông 4-chính quy không phải là $K_5$?
2. Vì sao @prop:col-brooks-nonregular không áp dụng được cho chu trình $C_5$?
3. Hãy cho một đồ thị liên thông có $\Delta = 3$ và $\chi = 4$.
:::
