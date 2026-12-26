---
title: Điều định lý không nói
source: content/F14-monoidal-categories/02-coherence/06-mlch-limits.md
source_hash: "c30af309"
translator: agent
reviewed_by: ""
---

"Trong một phạm trù monoidal, mọi biểu đồ gồm các phép kết hợp đều giao hoán." Người ta hay nói như vậy, và điều đó sai. Lấy $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ với dấu của @prop:mnct-z2, và giả sử ta đã làm cho nó thành một phạm trù khung, để các vật đẳng cấu thì bằng nhau. Cho $T$ là vật $K_1$. Khi đó $(T \otimes T) \otimes T$ và $T \otimes (T \otimes T)$ đều là vật $T$. Phép kết hợp $\alpha_{T, T, T}$ là một ánh xạ $T \to T$, và $1_T$ cũng vậy. Nếu ta đồng nhất $K_1 \otimes K_1$ với $K_0$, và $K_0 \otimes K_1$ và $K_1 \otimes K_0$ với $K_1$, bằng $x \otimes y \mapsto xy$, thì $\alpha_{T, T, T}$ là phép nhân với $-1$. Vậy hai mũi tên khác nhau nếu $1 \neq -1$ trong $K$.

Điều này không mâu thuẫn với định lý nhất quán. Hai từ $(t \otimes t) \otimes t$ và $t \otimes (t \otimes t)$ tình cờ có cùng giá trị, và các mũi tên không phải là giá trị của hai cấu xạ hình thức giữa cùng hai từ. Một biểu đồ cũng có thể nằm ngoài định lý theo một cách khác: nó có một ánh xạ không lập từ $\alpha$, $\lambda$ và $\rho$.

::: example ex:mlch-not-formal (Một biểu đồ không phải là hình thức)
Cho $V$ là một $K$-không gian có số chiều ít nhất là $2$. Ánh xạ đổi chỗ $\sigma \colon V \otimes V \to V \otimes V$, $x \otimes y \mapsto y \otimes x$, là một đẳng cấu cho bởi một công thức. Dù vậy $\sigma \neq 1$, vì $\sigma(e_1 \otimes e_2) = e_2 \otimes e_1$. Cấu xạ hình thức duy nhất $a \otimes a \to a \otimes a$ là ánh xạ đồng nhất, nên $\sigma$ không phải là hình thức. Nó đổi chỗ hai chữ, còn các cấu xạ hình thức giữ thứ tự. Các ánh xạ đổi chỗ cần các tiên đề khác và một định lý khác, và đó là chủ đề của Chương 5.
:::

## Một khung không ngặt

Trong @ex:mlch-matrices, một khung của các không gian hữu hạn chiều là ngặt. Có phải lúc nào ta cũng chọn được một khung và làm cho tích tensor trên nó có tính kết hợp ngặt không? Phản ví dụ đầu tiên nói về các tập vô hạn. Sách của Mac Lane có ví dụ này với tên của John Isbell [@maclane1998, Chapter VII].

Cho $\mathcal{S}$ là một khung của phạm trù mọi tập hữu hạn hoặc đếm được. Nó có một vật vô hạn $N$, và ta có thể lấy $N = \mathbb{N}$. Tập $N \times N$ đếm được và vô hạn. Vậy trong $\mathcal{S}$, mỗi tích của $N$ với chính nó lại là vật $N$, với một lựa chọn nào đó của các phép chiếu.

::: proposition prop:mlch-isbell (Ví dụ của Isbell)
Chọn các tích trong $\mathcal{S}$: với mọi vật $A$ và $B$, một vật $A \times B$ với các phép chiếu tới $A$ và tới $B$. Khi đó có các ánh xạ $f, g, h \colon N \to N$ với $f \times (g \times h) \neq (f \times g) \times h$. Vậy không có lựa chọn nào của các tích và của phép kết hợp làm cho $(\mathcal{S}, \times)$ là một phạm trù monoidal ngặt.
:::

::: proof
Ở đây $N \times N = N$. Cho $p, q \colon N \to N$ là các phép chiếu đã chọn của tích này. Với $f, g \colon N \to N$, ánh xạ $f \times g \colon N \to N$ là ánh xạ duy nhất có $p \circ (f \times g) = f \circ p$ và $q \circ (f \times g) = g \circ q$. Các ánh xạ $p$ và $q$ là toàn ánh, vì mỗi cặp phần tử đến từ một phần tử của $N$.

Giả sử $f \times (g \times h) = (f \times g) \times h$ với mọi $f$, $g$ và $h$. Ta hợp thành với $p$. Vế trái cho $f \circ p$ và vế phải cho $(f \times g) \circ p$. Vì $p$ là toàn ánh, $f = f \times g$. Bây giờ ta hợp thành với $q$. Vế trái cho $(g \times h) \circ q$ và vế phải cho $h \circ q$. Vậy $g \times h = h$ với mọi $g$ và $h$. Kết hợp lại, $f = f \times g = g$ với mọi $f, g \colon N \to N$. Điều này sai, vì có các ánh xạ $N \to N$ khác nhau.

Nếu $\alpha$ là ánh xạ đồng nhất, thì tính tự nhiên của nó là đẳng thức $f \times (g \times h) = (f \times g) \times h$. Vậy $\alpha$ không thể là ánh xạ đồng nhất với bất kỳ lựa chọn nào.
:::

::: example ex:mlch-isbell-numbers (Một chỗ mà hai vế khác nhau)
Ta chọn một song ánh. Mỗi số $k + 1 \ge 1$ bằng $2^m (2n + 1)$ với đúng một cặp $(m, n)$. Cho $k = 2^m(2n + 1) - 1$ là số của cặp $(m, n)$. Vậy $0$ là số của $(0, 0)$, $1$ là số của $(1, 0)$, và $2$ là số của $(0, 1)$. Cho $f(n) = n + 1$ và $g(n) = 2n$. Số $2$ là số của $(0, 1)$, và $f \times g$ gửi cặp này tới $(1, 2)$. Số của $(1, 2)$ là $2 \cdot 5 - 1 = 9$. Nhưng $f(2) = 3$ và $g(2) = 4$, nên $f \times g$ không phải là $f$ và cũng không phải là $g$. Nửa trái của @fig:mlch-isbell cho thấy bước này.

Bây giờ lấy $h = 1$ và lại xét số $2$. Với $f \times (g \times 1)$, ta áp dụng $f$ cho $0$ và $g \times 1$ cho $1$. Số $1$ là số của $(1, 0)$, và $g \times 1$ gửi cặp này tới $(2, 0)$, có số $3$. Vậy ta được $(1, 3)$, tức số $13$. Với $(f \times g) \times 1$, ta áp dụng $f \times g$ cho $0$, là số của $(0, 0)$. Điều này cho $(1, 0)$, tức số $1$. Thành phần thứ hai vẫn là $1$. Vậy ta được $(1, 1)$, tức số $5$.
:::

::: figure fig:mlch-isbell {fig=f14-mlch-isbell width=0.95}
Ví dụ của Isbell với $f(n) = n + 1$ và $g(n) = 2n$. Bên trái: số ở cột $m$ và hàng $n$ là số của cặp $(m, n)$, và nó bằng $2^m(2n + 1) - 1$. Ánh xạ $f \times g$ dời sang phải một cột và nhân đôi số thứ tự của hàng, nên nó gửi $2$ tới $9$. Bên phải: hai tích của $f$, $g$ và $1$ tại số $2$. Một tích cho $13$ và tích kia cho $5$.
:::

## Vừa ngặt vừa là khung

Với phản ví dụ thứ hai, ta chỉ cần các không gian có số chiều $1$ và một dấu. Theo @thm:mlch-strictification, phạm trù $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ tương đương với một phạm trù ngặt. Nó cũng tương đương với một phạm trù khung, như mọi phạm trù (@thm:eqv-skeleton). Đòi hỏi cả hai cùng lúc là quá nhiều.

::: proposition prop:mlch-skeletal (Ngặt hoặc khung)
Cho $K$ là một trường có đặc số khác $2$, và cho $\omega$ là 3-đối chu trình chuẩn hóa của $\mathbb{Z}/2$ với $\omega(1, 1, 1) = -1$ của @prop:mnct-z2. Khi đó $\mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ không tương đương monoidal với một phạm trù monoidal vừa ngặt vừa là phạm trù khung.
:::

::: proof
Cho $(F, \varphi, \varphi_0)$ là một tương đương monoidal từ $\mathcal{C} = \mathsf{Vect}_K(\mathbb{Z}/2, \omega)$ tới một phạm trù khung ngặt $\mathcal{D}$. Ta chứng minh rằng $\omega$ là một đối bờ, trái với @prop:mnct-z2.

Cho $m_{a, b} \colon K_a \otimes K_b \to K_{a + b}$ là đẳng cấu $x \otimes y \mapsto xy$. Theo định nghĩa của $\alpha^\omega$,
$$ m_{a, b + c} \circ (1 \otimes m_{b, c}) \circ \alpha = \omega(a, b, c) \; m_{a + b, c} \circ (m_{a, b} \otimes 1) $$ {#eq:mlch-m-omega}
như các ánh xạ $(K_a \otimes K_b) \otimes K_c \to K_{a + b + c}$. Đặt $D_a = F(K_a)$. Đẳng cấu $\mu_{a, b} = F(m_{a, b}) \circ \varphi_{K_a, K_b}$ đi từ $D_a \otimes D_b$ tới $D_{a + b}$. Vì $\mathcal{D}$ là phạm trù khung, $D_a \otimes D_b = D_{a + b}$, và $\mu_{a, b}$ là một tự đẳng cấu của $D_{a + b}$. Hàm tử $F$ là đầy đủ và trung thành, và các tự đồng cấu của $K_{a + b}$ là các vô hướng. Vậy $\mu_{a, b} = F(\beta(a, b) \cdot 1)$ với đúng một $\beta(a, b) \in K^\times$. Ta viết $[t]$ cho $F(t \cdot 1)$, một tự đồng cấu của bất kỳ $D_a$ nào. Khi đó $[s] \circ [t] = [st]$.

*Các vô hướng đi qua tích.* Ta khẳng định rằng $[t] \otimes 1 = [t]$ và $1 \otimes [t] = [t]$ như các tự đồng cấu của $D_a \otimes D_b = D_{a + b}$. Tính tự nhiên của $\varphi$ đối với $t \cdot 1_{K_a}$ cho
$$ \mu_{a, b} \circ ([t] \otimes 1) = F(m_{a, b} \circ (t \cdot 1)) \circ \varphi_{K_a, K_b} = [t] \circ \mu_{a, b} . $$
Mọi tự đồng cấu của $D_{a + b}$ có dạng $[s]$, nên chúng giao hoán. Ta giản ước $\mu_{a, b}$ và được khẳng định thứ nhất. Khẳng định thứ hai được chứng minh tương tự.

*Đẳng thức cho $\beta$.* Ta áp dụng $F$ cho @eq:mlch-m-omega và hợp thành với các ánh xạ $\varphi$. Đẳng thức thứ nhất của @def:mcc-monoidal-functor với $\alpha = 1$ trong $\mathcal{D}$, và tính tự nhiên của $\varphi$ đối với các ánh xạ $m$, biến đẳng thức này thành
$$ \mu_{a, b + c} \circ (1 \otimes \mu_{b, c}) = [\omega(a, b, c)] \circ \mu_{a + b, c} \circ (\mu_{a, b} \otimes 1) . $$
Theo khẳng định trên, điều này nói rằng $\beta(a, b + c) \, \beta(b, c) = \omega(a, b, c) \, \beta(a + b, c) \, \beta(a, b)$. Vậy
$$ \omega(a, b, c) = \frac{\beta(b, c) \, \beta(a, b + c)}{\beta(a + b, c) \, \beta(a, b)} , $$
và đây là đối bờ của $\beta$. Theo @prop:mnct-z2, $\omega$ không phải là một đối bờ nếu đặc số của $K$ khác $2$.
:::

Trong đặc số $2$ ta có $-1 = 1$, nên $\omega$ là hằng $1$ và không có mâu thuẫn. Phạm trù ngặt của @ex:mlch-graded-strict có $T \otimes T$ và vật đơn vị là hai vật khác nhau, và dấu nằm trong đẳng cấu $\theta$ giữa chúng. Một phạm trù khung không có chỗ cho dấu.

::: pitfall pit:mlch-strict
"Mỗi phạm trù monoidal là ngặt" chỉ đúng nếu ta xét sai khác một tương đương. Bạn có thể thay $\mathcal{C}$ bằng một phạm trù ngặt khi chứng minh một phát biểu mà các tương đương monoidal bảo toàn. Bạn không được giả sử rằng một phạm trù cho trước với các vật cho trước là ngặt, và bạn không được đồng thời làm cho nó thành phạm trù khung.
:::

::: check chk:mlch-limits
1. Trong chứng minh của @prop:mlch-isbell, vì sao lập luận không dùng được cho một khung của các tập hữu hạn?
2. Dùng cách đánh số của @ex:mlch-isbell-numbers. Tìm $(f \times g)(5)$.
3. Chứng minh của @prop:mlch-skeletal dùng tính chất $\mathcal{D}$ là ngặt ở đâu, và dùng tính chất nó là phạm trù khung ở đâu?
:::
