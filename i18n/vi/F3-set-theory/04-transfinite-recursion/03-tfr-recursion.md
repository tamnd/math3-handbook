---
title: Định lý đệ quy siêu hạn
source: content/F3-set-theory/04-transfinite-recursion/03-tfr-recursion.md
source_hash: "532259dd"
translator: agent
reviewed_by: ""
---

Định lý đệ quy của Chương 2 định nghĩa một hàm trên $\omega$ từ một giá trị ban đầu và một quy tắc cho giá trị tiếp theo. Trên các số thứ tự ta muốn nhiều hơn: giá trị tại $\alpha$ có thể phụ thuộc vào mọi giá trị dưới $\alpha$. Các giá trị cũng có thể là những tập tùy ý, nên hàm là một lớp, và trước hết ta làm rõ điều này.

## Hàm lớp

::: definition def:tfr-class-function (Hàm lớp)
Một *hàm lớp* $F$ được cho bởi một công thức $\psi(x, y)$, có thể có tham số, sao cho với mỗi $x$ có nhiều nhất một $y$ thỏa $\psi(x, y)$. *Tập xác định* của $F$ là lớp các $x$ mà một $y$ như thế tồn tại, và $F(x)$ là $y$ đó. Ta nói $F$ là một hàm lớp trên một lớp $D$ khi tập xác định của nó là $D$.
:::

::: lean def:tfr-class-function
:::

Chương 1 đã dùng hàm lớp trong tiên đề thay thế (@def:zfc-replacement): với một tập $A$ nằm trong tập xác định của $F$, ảnh $F[A] = \{F(x) : x \in A\}$ là một tập. Cùng tiên đề đó cho thu hẹp $F \restriction A = \{(x, F(x)) : x \in A\}$, là một tập và là một hàm theo nghĩa của @def:zrel-function. Một hàm lớp như $x \mapsto \{x\}$ trên mọi tập không là một tập, vì tập xác định của nó không là một tập.

Với một hàm lớp $F$ trên các số thứ tự và một số thứ tự $\alpha$, tập $F \restriction \alpha$ là hàm liệt kê các giá trị của $F$ dưới $\alpha$. Định lý đệ quy nói rằng ta có thể cho $F(\alpha)$ như một quy tắc áp dụng lên danh sách này.

## Định lý

::: theorem thm:tfr-recursion (Đệ quy siêu hạn)
Cho $G$ là một hàm lớp trên mọi tập. Có một hàm lớp $F$ trên các số thứ tự sao cho
$$ F(\alpha) = G(F \restriction \alpha) \quad \text{với mỗi số thứ tự } \alpha . $$ {#eq:tfr-recursion}
:::

Nguyên lý mà định lý cho là **đệ quy siêu hạn**. Ví dụ, đặt $G(g)$ là tập giá trị của $g$ khi $g$ là một hàm, và $\emptyset$ trong trường hợp khác. Khi đó $F(\alpha) = \{F(\beta) : \beta < \alpha\}$, và theo @thm:tfr-induction thì $F(\alpha) = \alpha$ với mọi $\alpha$.

::: proof
Gọi một hàm $g$ là một *$\alpha$-xấp xỉ* nếu tập xác định của nó là số thứ tự $\alpha$ và $g(\beta) = G(g \restriction \beta)$ với mọi $\beta < \alpha$. Nó là một mảnh của $F$ dưới $\alpha$. Ta chứng minh ba khẳng định.

*Khẳng định 1: hai xấp xỉ trùng nhau ở nơi cả hai cùng xác định.* Cho $g$ là một $\alpha$-xấp xỉ và $h$ là một $\gamma$-xấp xỉ, với $\alpha \le \gamma$. Ta chứng tỏ $g(\beta) = h(\beta)$ với $\beta < \alpha$ bằng @thm:tfr-induction trên thứ tự tốt $\alpha$. Nếu $g$ và $h$ trùng nhau dưới $\beta$, thì $g \restriction \beta = h \restriction \beta$, nên $g(\beta) = G(g \restriction \beta) = G(h \restriction \beta) = h(\beta)$. Nói riêng, với mỗi $\alpha$ có nhiều nhất một $\alpha$-xấp xỉ.

*Khẳng định 2: với mỗi số thứ tự $\alpha$ có một $\alpha$-xấp xỉ.* Ta dùng phần 2 của @thm:tfr-induction. Giả sử với mỗi $\beta < \alpha$ có một $\beta$-xấp xỉ $g_\beta$, duy nhất theo Khẳng định 1. Quy tắc $\beta \mapsto g_\beta$ là một hàm lớp trên tập $\alpha$, nên theo tiên đề thay thế
$$ g = \{(\beta, G(g_\beta)) : \beta < \alpha\} $$
là một tập, và là một hàm có tập xác định $\alpha$. Cho $\gamma < \beta < \alpha$. Khi đó $g_\beta \restriction \gamma$ là một $\gamma$-xấp xỉ, nên nó là $g_\gamma$, và $g_\beta(\gamma) = G(g_\beta \restriction \gamma) = G(g_\gamma) = g(\gamma)$. Vậy $g \restriction \beta = g_\beta$, và $g(\beta) = G(g_\beta) = G(g \restriction \beta)$. Do đó $g$ là một $\alpha$-xấp xỉ.

*Khẳng định 3: định nghĩa của $F$.* Đặt $\psi(\alpha, y)$ nói rằng: $\alpha$ là một số thứ tự, và có một $\alpha$-xấp xỉ $g$ với $y = G(g)$. Theo Khẳng định 1 và 2, công thức này định nghĩa một hàm lớp $F$ trên các số thứ tự, với $F(\alpha) = G(g_\alpha)$. Với $\beta < \alpha$ hàm $g_\alpha \restriction \beta$ là $g_\beta$, nên $g_\alpha(\beta) = G(g_\beta) = F(\beta)$. Do đó $F \restriction \alpha = g_\alpha$, và $F(\alpha) = G(F \restriction \alpha)$.
:::

::: lean thm:tfr-recursion
:::

@fig:tfr-approximations vẽ các xấp xỉ. Mỗi xấp xỉ là một hàm trên một số thứ tự, và một xấp xỉ dài hơn kéo dài mỗi xấp xỉ ngắn hơn. Vậy hợp của chúng là một hàm trên mọi số thứ tự, và hợp này là $F$. Nhưng hợp của một lớp các tập nói chung là một lớp chứ không là một tập, và chứng minh không lập nó như một tập. Chứng minh cho $F$ bằng công thức $\psi$.

::: figure fig:tfr-approximations {fig=f3-tfr-approximations width=0.9}
Các xấp xỉ $g_3$, $g_\omega$ và $g_{\omega + 2}$ của một hàm $F$ định nghĩa bằng đệ quy siêu hạn. Xấp xỉ $g_\alpha$ có một giá trị tại mỗi $\beta < \alpha$. Các đường dọc nhạt nối các giá trị tại cùng một $\beta$: hai xấp xỉ trùng nhau ở nơi cả hai có giá trị, nên mỗi hàng kéo dài các hàng phía trên nó. Hàm $F$, tô màu, là hợp của chúng.
:::

## Chỗ tiên đề thay thế xuất hiện

Khẳng định 2 lập tập $g$ từ các xấp xỉ $g_\beta$ với $\beta < \alpha$. Với một số thứ tự kế tiếp $\alpha = \delta + 1$, ta có thể thay vào đó thêm một cặp vào $g_\delta$. Tuy nhiên, tại một giới hạn $\lambda$, $g_\lambda$ là hợp của vô hạn xấp xỉ, và các tiên đề của hệ Zermelo năm 1908 nói chung không chứng minh được rằng có một tập chứa tất cả chúng. Tiên đề thay thế cho tập $\{g_\beta : \beta < \lambda\}$, và đây là bước mà định lý không thể thiếu. Chương 1 đã chỉ ra một tập cần tiên đề thay thế (@ex:zfc-replacement-tower), và chứng minh của nó là một phép đệ quy loại này.

## Tính duy nhất

::: proposition prop:tfr-recursion-unique (Nghiệm là duy nhất)
Cho $F$ và $F'$ là các hàm lớp trên các số thứ tự với $F(\alpha) = G(F \restriction \alpha)$ và $F'(\alpha) = G(F' \restriction \alpha)$ với mọi số thứ tự $\alpha$. Khi đó $F(\alpha) = F'(\alpha)$ với mọi $\alpha$.
:::

::: proof
Theo phần 2 của @thm:tfr-induction. Nếu $F(\beta) = F'(\beta)$ với mọi $\beta < \alpha$, thì $F \restriction \alpha = F' \restriction \alpha$, nên $F(\alpha) = G(F \restriction \alpha) = G(F' \restriction \alpha) = F'(\alpha)$.
:::

::: lean prop:tfr-recursion-unique
:::

## Đệ quy trên một quan hệ bị chặn dưới tốt

Cùng chứng minh đó đúng trên một quan hệ bị chặn dưới tốt $R$ trên một tập $A$. Khi đó một giá trị $F(x)$ có thể phụ thuộc vào $x$ và vào các giá trị tại các phần tử đứng trước $x$. Thu hẹp $F \restriction \operatorname{pred}_R(x)$ thay cho $F \restriction \alpha$, và @prop:tfr-well-founded-induction thay cho @thm:tfr-induction.

::: theorem thm:tfr-recursion-wf (Đệ quy trên một quan hệ bị chặn dưới tốt)
Cho $R$ là một quan hệ bị chặn dưới tốt trên một tập $A$, và $G$ là một hàm lớp hai biến trên mọi cặp tập. Có đúng một hàm $F$ với tập xác định $A$ sao cho
$$ F(x) = G(x, F \restriction \operatorname{pred}_R(x)) \quad \text{với mỗi } x \in A . $$
:::

::: lean thm:tfr-recursion-wf
:::

Hạng của @sec:tfr-well-founded là một ví dụ: $G(x, g)$ là giá trị lớn nhất của $g$ cộng một, hoặc $0$ khi $g$ rỗng. Ở đây $F$ là một tập, vì tập xác định của nó là tập $A$. Trong @exr:tfr-recursion-proof bạn viết chứng minh, với các xấp xỉ xác định trên các tập con của $A$ đóng xuống dưới theo $R$.

::: check chk:tfr-recursion
1. Đặt $G(g) = \bigcup \operatorname{ran} g$ với một hàm $g$, và $G(x) = \emptyset$ với mọi tập $x$ khác. Hàm $F$ của @thm:tfr-recursion là gì?
2. Đặt $G(g) = \{\operatorname{ran} g\}$ với một hàm $g$. Tính $F(0)$, $F(1)$ và $F(2)$.
3. Trong Khẳng định 2 của chứng minh, tiên đề nào cho tập $g$? Vì sao chứng minh không thể lập hợp của mọi xấp xỉ?
:::
