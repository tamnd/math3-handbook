---
title: "Các bộ lọc generic"
source: content/F9-forcing/04-forcing-posets/03-fpos-generic.md
source_hash: "5f149582"
translator: agent
reviewed_by: ""
---

Cùng một tập $b$ có thể đến từ nhiều dãy điều kiện. Mục này thay dãy điều kiện bằng tập *mọi* điều kiện đúng với $b$.

## Từ một tập đến một bộ lọc

Lấy $b = \{0, 2, 3\}$ và hàm $g: \omega \to 2$ của nó, với $g(k) = 1$ khi và chỉ khi $k \in b$. Các điều kiện của $\operatorname{Fn}(\omega, 2)$ đúng với $b$ tạo thành tập $G_b = \{p : p \subseteq g\}$. Ví dụ, $\{(0, 1), (1, 0)\} \in G_b$ và $\{(1, 1)\} \notin G_b$. Tập $G_b$ có ba tính chất. Điều kiện không nói gì là đúng. Nếu $p$ đúng với $b$ thì mỗi điều kiện yếu hơn cũng đúng với $b$. Và nếu $p$ và $q$ đúng với $b$ thì $p \cup q$ cũng đúng với $b$.

::: definition def:fpos-generic (Bộ lọc và bộ lọc generic)
Cho $\mathbb{P}$ là một poset forcing. Một *bộ lọc* trên $\mathbb{P}$ là một tập $G \subseteq \mathbb{P}$ sao cho

1. ta có $\mathbb{1} \in G$;
2. nếu $p \in G$ và $p \le q$ thì $q \in G$;
3. nếu $p, q \in G$ thì có một $r \in G$ với $r \le p$ và $r \le q$.

Cho $\mathcal{D}$ là một tập gồm các tập con trù mật của $\mathbb{P}$. Bộ lọc $G$ là *$\mathcal{D}$-generic* nếu $G \cap D \ne \emptyset$ với mỗi $D \in \mathcal{D}$.

Cho $M$ là một mô hình bắc cầu của ZFC với $\mathbb{P} \in M$. Một **bộ lọc generic** trên $\mathbb{P}$ đối với $M$ là một bộ lọc $G$ trên $\mathbb{P}$ với $G \cap D \ne \emptyset$ cho mỗi tập con trù mật $D$ của $\mathbb{P}$ thỏa mãn $D \in M$. Ta cũng nói rằng $G$ là $\mathbb{P}$-generic trên $M$.
:::

@fig:fpos-filter cho thấy tính chất thứ hai và thứ ba. Chú ý rằng mở rộng chung $r$ phải *thuộc* $G$. Vậy hai phần tử bất kỳ của một bộ lọc là tương thích, và một bộ lọc có nhiều nhất là một phần tử chung với mỗi phản xích.

::: figure fig:fpos-filter {fig=f9-fpos-filter width=0.8}
Một bộ lọc, được tô màu. Cùng với $p$ và $q$, bộ lọc chứa một mở rộng chung $r$, và cùng với $r$, bộ lọc chứa mọi điều kiện ở phía trên $r$. Các điều kiện $s$ và $t$ không thuộc bộ lọc: $s$ không tương thích với $r$, còn $t$ mạnh hơn $r$, nhưng không có gì đòi hỏi $t$ phải thuộc bộ lọc.
:::

Bạn đã biết từ bộ lọc trong F3. Một [[set-filter|bộ lọc]] trên một tập $S$ (@def:club-filter) chính là một bộ lọc trên poset gồm các tập con khác rỗng của $S$, với thứ tự là quan hệ bao hàm và phần tử lớn nhất là $S$.

## Mô hình nhìn thấy được gì

Trong phần còn lại của chương này, $M$ là một [[countable-transitive-model|mô hình bắc cầu đếm được]] của ZFC. Như trong Mục 1.7, đây là một mô hình của một danh sách hữu hạn các tiên đề, đủ dài cho lập luận đang xét (@rem:absm-finite-list). Poset $\mathbb{P}$ và thứ tự của nó là các phần tử của $M$.

Có hai cách hiểu câu “$D$ trù mật”: câu này có thể đúng trong $\mathbf{V}$ hoặc đúng trong $M$. Với $D \in M$, hai cách hiểu này như nhau. Thật vậy, “$D$ trù mật trong $\mathbb{P}$” là công thức $\forall p \in \mathbb{P}\ \exists d \in D\ (d \le p)$, trong đó $d \le p$ nói rằng cặp $(d, p)$ là một phần tử của quan hệ. Mọi lượng từ đều bị chặn, nên đây là một công thức $\Delta_0$, và nó tuyệt đối đối với $M$ theo @thm:absm-delta-zero và @prop:absm-basic-notions. Theo cùng cách đó, các khái niệm “poset forcing”, “tương thích”, “phản xích”, “phản xích tối đại” (dùng phần 2 của @lem:fpos-maximal-antichain), “tiền trù mật”, “mở” và “bộ lọc” đều tuyệt đối. Nhưng *họ* các tập trù mật thì không tuyệt đối. Mô hình chỉ có đếm được tập con trù mật của $\mathbb{P}$, và $\mathbf{V}$ có thể có nhiều hơn.

Poset $\operatorname{Fn}(I, J)$ có thuộc $M$ không? Cho $I, J \in M$. Mỗi tập con hữu hạn của $I \times J$ thuộc $M$, vì $M$ đóng với phép lấy cặp và phép lấy hợp của hai tập. Vậy $M$ và $\mathbf{V}$ có cùng các hàm bộ phận hữu hạn, và $\operatorname{Fn}(I, J)^M = \operatorname{Fn}(I, J)$. Với $\kappa > \omega$, nói chung đẳng thức tương ứng không đúng: $\operatorname{Fn}(I, J, \kappa)^M$ chỉ chứa những hàm bộ phận nhỏ là phần tử của $M$.

## Sự tồn tại

::: lemma lem:fpos-rasiowa-sikorski (Rasiowa và Sikorski)
Cho $\mathbb{P}$ là một poset forcing, cho $p \in \mathbb{P}$, và cho $D_0, D_1, D_2, \dots$ là các tập con trù mật của $\mathbb{P}$. Khi đó có một bộ lọc $G$ trên $\mathbb{P}$ với $p \in G$ và với $G \cap D_n \ne \emptyset$ cho mỗi $n$.
:::

Đây là **bổ đề Rasiowa-Sikorski**. Chứng minh chính là phép dựng của Mục 4.1.

::: proof
Đặt $p_0 = p$. Nếu $p_n$ đã được chọn, ta chọn $p_{n + 1} \in D_n$ với $p_{n + 1} \le p_n$. Việc chọn này làm được, vì $D_n$ trù mật. Vô hạn lần chọn liên tiếp cần đến tiên đề chọn phụ thuộc (@def:cho-dependent-choice). Nếu $\mathbb{P}$ đếm được, ta lấy điều kiện thích hợp đầu tiên trong một danh sách cố định của $\mathbb{P}$, và không cần tiên đề chọn nào. Ta nhận được $p = p_0 \ge p_1 \ge p_2 \ge \cdots$. Đặt $G = \{q \in \mathbb{P} : p_n \le q \text{ với một } n\}$. Khi đó $p \in G$, và $p_{n + 1} \in G \cap D_n$. Tập $G$ chứa $\mathbb{1}$, và $G$ đóng lên trên vì $\le$ có tính bắc cầu. Nếu $p_m \le q$ và $p_n \le q'$ với $m \le n$, thì $p_n \le p_m \le q$, nên $p_n$ là một mở rộng chung của $q$ và $q'$ trong $G$.
:::

::: corollary cor:fpos-generic-exists (Bộ lọc generic tồn tại)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC, cho $\mathbb{P} \in M$ là một poset forcing, và cho $p \in \mathbb{P}$. Khi đó có một bộ lọc generic $G$ trên $\mathbb{P}$ đối với $M$ với $p \in G$.
:::

::: proof
Tập gồm các tập con trù mật của $\mathbb{P}$ là phần tử của $M$ là một tập con của $M$, nên tập này đếm được. Ta liệt kê các phần tử của nó thành $D_0, D_1, \dots$ và dùng @lem:fpos-rasiowa-sikorski.
:::

Danh sách $D_0, D_1, \dots$ tồn tại trong $\mathbf{V}$, và nói chung không tồn tại trong $M$. Vậy chứng minh này không nói rằng $G$ thuộc $M$, và thường thì $G$ không thuộc $M$.

::: example ex:fpos-run (Năm yêu cầu)
Ta làm việc trong $\operatorname{Fn}(\omega, 2)$ với năm tập trù mật $D_1, \dots, D_5$ sau đây:

1. Số 3 thuộc miền xác định.
2. Giá trị 1 xuất hiện ở một vị trí $\ge 5$.
3. Các giá trị 1, 1, 0 xuất hiện ở ba vị trí liên tiếp.
4. Điều kiện không phải là một phần của hàm của tập các số chẵn.
5. Giá trị 0 và giá trị 1 xuất hiện với số lần bằng nhau.

Ta viết một điều kiện thành một dãy dấu, với một dấu chấm ở mỗi vị trí chưa có giá trị. Các bước được vẽ trong @fig:fpos-run.

| $n$ | $p_n$ | Vì sao |
|---|---|---|
| 0 | $\emptyset$ | điểm bắt đầu |
| 1 | ${\cdot}{\cdot}{\cdot}0$ | số 3 thuộc miền xác định |
| 2 | ${\cdot}{\cdot}{\cdot}0{\cdot}1$ | giá trị tại 5 là 1 |
| 3 | $1100{\cdot}1$ | khối 1, 1, 0 bắt đầu ở vị trí 0 |
| 4 | $1100{\cdot}1$ | không phải làm gì: giá trị tại 1 là 1, và 1 không phải số chẵn |
| 5 | $110001$ | ba lần 0 và ba lần 1 |

Tập $D_5$ không mở, nên một bước sau đó có thể phá mất sự cân bằng. Điều này không ảnh hưởng gì: bộ lọc vẫn chứa $p_5$.
:::

::: figure fig:fpos-run {fig=f9-fpos-run width=0.95}
Một dãy giảm các điều kiện đi vào năm tập trù mật. Các thanh trong hàng của $D_k$ phủ những điều kiện thuộc $D_k$, và vòng tròn đánh dấu $p_k$. Bốn tập đầu là mở, nên dãy ở lại trong các tập này. Tập $D_5$ không mở: $p_2$ thuộc tập này còn $p_3$ thì không.
:::

::: example ex:fpos-misses-one (Ba tập trù mật, và một tập thứ tư)
Đặt $r = \{(0, 1), (1, 0), (2, 1)\}$ và $G = \{p : p \subseteq r\}$. Đây là một bộ lọc trên $\operatorname{Fn}(\omega, 2)$ có 8 phần tử. Bộ lọc này gặp các tập trù mật $D_n = \{p : n \in \operatorname{dom}(p)\}$ với $n = 0, 1, 2$, và không gặp $D_3$. Vậy $G$ là $\{D_0, D_1, D_2\}$-generic và không là $\{D_0, D_1, D_2, D_3\}$-generic.

Bây giờ đặt $a$ là hàm của tập các số chẵn và $G_a = \{p : p \subseteq a\}$. Bộ lọc này gặp mỗi $D_n$. Nhưng nó không gặp tập trù mật gồm các điều kiện khác $a$ ở một vị trí nào đó. Vì $a \in M$, tập trù mật này thuộc $M$, và $G_a$ không generic trên $M$.
:::

## Bộ lọc generic có thuộc mô hình không?

::: example ex:fpos-three-conditions (Một poset không có gì để quyết định hai lần)
Đặt $\mathbb{P} = \{\mathbb{1}, a, b\}$ với $a \perp b$. Một tập trù mật phải chứa $a$ và $b$, vì $a$ là mở rộng duy nhất của $a$. Vậy các tập trù mật là $\{a, b\}$ và $\mathbb{P}$. Có ba bộ lọc: $\{\mathbb{1}\}$, $\{\mathbb{1}, a\}$ và $\{\mathbb{1}, b\}$. Bộ lọc đầu tiên không gặp tập trù mật $\{a, b\}$. Hai bộ lọc còn lại generic trên $M$, và cả hai là phần tử của $M$. Một poset như vậy không thêm gì vào $M$.
:::

Nếu luôn còn một điều gì đó để quyết định thì kết quả sẽ khác.

::: proposition prop:fpos-not-in-model (Một bộ lọc generic là mới)
Cho $\mathbb{P} \in M$ là một poset forcing mà mỗi điều kiện có hai mở rộng không tương thích, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Khi đó $G \notin M$.
:::

::: proof
Giả sử $G \in M$. Khi đó tập $D = \mathbb{P} \setminus G$ thuộc $M$. Tập này trù mật: cho $p \in \mathbb{P}$, và cho $q, r$ là hai mở rộng không tương thích của $p$. Hai phần tử của một bộ lọc luôn tương thích, nên $q$ và $r$ không cùng thuộc $G$. Do đó $q \in D$ hoặc $r \in D$. Vì $G$ generic trên $M$, ta có $G \cap D \ne \emptyset$. Nhưng $G$ và $\mathbb{P} \setminus G$ không có phần tử chung. Đây là một mâu thuẫn.
:::

Yêu cầu $D$ nói rằng “hãy khác $G$”, như trong Mục 4.1. Chứng minh này cũng cho thấy rằng không có bộ lọc nào trên một poset như vậy gặp *mọi* tập con trù mật trong $\mathbf{V}$: ta lấy $\mathbf{V}$ thay cho $M$.

Giả thiết này là cần thiết. Nếu $p \in \mathbb{P}$ không có hai mở rộng nào không tương thích, thì các điều kiện tương thích với $p$ tạo thành một bộ lọc thuộc $M$ và gặp mọi tập trù mật (@exr:fpos-minimal).

::: pitfall
Câu “$G$ gặp mọi tập trù mật” không phải là định nghĩa. Với một poset không có nguyên tử, không có bộ lọc nào làm được như vậy. Một bộ lọc generic trên $M$ gặp các tập trù mật *là phần tử của $M$*. Vậy trước hết hãy kiểm tra rằng tập trù mật của bạn thuộc $M$. Muốn vậy, chỉ cần định nghĩa tập này trong $M$ từ các phần tử của $M$.
:::

::: check chk:fpos-generic
1. Có bao nhiêu bộ lọc trên $\operatorname{Fn}(2, 2)$, và bao nhiêu trong số đó generic trên $M$?
2. Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega, 2)$ đối với $M$. Có một $p \in G$ với đúng 1000 phần tử không? Có một $p \in G$ mà trong đó giá trị 1 xuất hiện ở 1000 vị trí liên tiếp không?
3. Cho $D \in M$ là một tập trù mật và mở, và cho $G$ là một bộ lọc generic trên $M$. Chỉ ra rằng $G \cap D$ có vô hạn phần tử nếu $\mathbb{P}$ không có nguyên tử.
:::
