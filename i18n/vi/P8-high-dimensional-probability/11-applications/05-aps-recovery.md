---
title: "Khôi phục và nón giảm"
source: content/P8-high-dimensional-probability/11-applications/05-aps-recovery.md
source_hash: "ea05ed79"
translator: agent
reviewed_by: ""
---

Cho $f$ là một chuẩn trên $\mathbb{R}^n$, và cho $x$ là một vectơ cố định. Khi nào thì $x$ là điểm duy nhất có $f(z)$ nhỏ nhất trên $x + \ker A$? Câu trả lời chỉ phụ thuộc vào các hướng mà theo đó $f$ không tăng tại $x$.

::: definition def:aps-descent-cone (Nón giảm) {lean="none: không có trong Mathlib"}
**Nón giảm** của chuẩn $f$ tại $x$ là
$$ D_x = \{ h \in \mathbb{R}^n : f(x + \tau h) \le f(x) \text{ với một số } \tau > 0 \} . $$ {#eq:aps-descent-cone}
:::

Nếu $\tau$ dùng được cho $h$ thì mỗi số dương nhỏ hơn cũng dùng được, vì $f$ là hàm lồi. Vậy $D_x$ là một nón lồi và chứa $0$. Với $x = 0$, nón này là $\{0\}$. Với $x \ne 0$, nón này chứa $-x$. Nón giảm không phải lúc nào cũng đóng. Với chuẩn Euclid và $x \ne 0$, nón giảm là nửa không gian mở $\langle h, x \rangle < 0$ cùng với điểm $0$.

Với $f = \lVert \cdot \rVert_1$, cho $J$ là giá của $x$. Với $\tau > 0$ nhỏ, ta có $\lvert x_j + \tau h_j \rvert = \lvert x_j \rvert + \tau h_j \operatorname{sgn} x_j$ với $j \in J$. Vậy
$$ D_x = \Big\{ h : \sum_{j \in J} h_j \operatorname{sgn} x_j + \sum_{j \notin J} \lvert h_j \rvert \le 0 \Big\} . $$ {#eq:aps-cone-l1}
Nón này đóng và chỉ phụ thuộc vào dấu của các tọa độ của $x$. Với $x = (1, 0)$, nón này là góc phần tư $\lvert h_2 \rvert \le -h_1$ trong @fig:aps-cone.

::: proposition prop:aps-kernel (Khôi phục và hạt nhân) {lean="none: Mathlib không có phép khôi phục bằng một quy hoạch lồi"}
Cho $A$ là một ma trận $m \times n$. Quy hoạch “cực tiểu hóa $f(z)$ với điều kiện $Az = Ax$” có nghiệm. Vectơ $x$ là nghiệm duy nhất của quy hoạch này khi và chỉ khi $\ker A \cap D_x = \{0\}$.
:::

Chứng minh là @exr:aps-kernel. Trong @fig:aps-cone, hai loại điểm $x$ có góc tại $x$ là $90$ và $180$ độ. Một đường thẳng có hướng ngẫu nhiên tránh được nón thứ nhất với xác suất $\frac12$, và không bao giờ tránh được nón thứ hai.

::: figure fig:aps-cone {fig=p8-aps-cone width=0.85 panels=2}
Hình cầu $\lVert z \rVert_1 \le 1$, một điểm $x$ trên biên của hình cầu, tập $x + D_x$ được tô, và đường thẳng $x + \ker A$. Với mỗi tập không bị chặn, chỉ một phần được vẽ. Các đường mảnh là các trục. (a) Với $x = (1, 0)$, đường thẳng chỉ cắt $x + D_x$ tại $x$. (b) Với $x = (\frac12, \frac12)$, nón là một nửa mặt phẳng. Đường thẳng đi qua phần trong của hình cầu, và $x$ không được khôi phục.
:::

Nón càng lớn thì càng khó tránh. Với một ma trận Gauss, độ rộng của phần nón nằm trên mặt cầu cho biết số phép đo cần dùng.

::: theorem thm:aps-escape-recovery (Khôi phục chính xác từ các phép đo Gauss) {lean="none: dựa trên thm:gcp-escape"}
Cho $x \ne 0$, cho $T$ là tập các vectơ đơn vị trong bao đóng của $D_x$, và cho $t \ge 0$. Cho $A$ là một ma trận $m \times n$ có các phần tử $N(0, 1)$ độc lập. Nếu
$$ m \ge ( w(T) + t )^2 + 1 , $$ {#eq:aps-measurements}
thì $x$ là nghiệm duy nhất của quy hoạch trong @prop:aps-kernel với xác suất ít nhất là $1 - e^{-t^2/2}$.
:::

::: proof
Với $t = 0$, không có gì cần chứng minh. Giả sử $t > 0$. Tập $T$ đóng và chứa $-x/\lvert x \rvert$. Vì $a_m \ge \sqrt{m - 1} \ge w(T) + t$, @thm:gcp-escape cho $\mathbb{P}(\ker A \cap T \ne \emptyset) \le e^{-(a_m - w(T))^2/2} \le e^{-t^2/2}$. Nếu $\ker A \cap T = \emptyset$ thì $\ker A \cap D_x = \{0\}$, vì cả hai tập đều đóng kín với phép nhân với số dương. Bây giờ ta dùng @prop:aps-kernel.
:::

Ở đây $x$ được cố định trước khi chọn ngẫu nhiên $A$. Một ma trận tốt cho một vectơ $x$ có thể không khôi phục được một vectơ khác. @sec:aps-isometry xét mọi vectơ thưa cùng một lúc.

::: lemma lem:aps-descent-width (Độ rộng với các vectơ thưa) {lean="none: không có trong Mathlib"}
Cho $x \in \mathbb{R}^n$ có đúng $s \ge 1$ tọa độ khác $0$, và cho $T$ là tập các vectơ đơn vị trong nón @eq:aps-cone-l1. Khi đó với mọi $\tau \ge 0$
$$ w(T)^2 \le s (1 + \tau^2) + (n - s) \, \mathbb{E} ( \lvert g_1 \rvert - \tau )_+^2 , $$ {#eq:aps-width-tau}
trong đó $u_+ = \max(u, 0)$. Nói riêng,
$$ w(T)^2 \le 2s \log \frac ns + \frac54 s . $$ {#eq:aps-descent-width}
:::

::: proof
Cho $h \in T$, và cho $z$ là một vectơ với $z_j = \tau \operatorname{sgn} x_j$ khi $j \in J$ và $\lvert z_j \rvert \le \tau$ khi $j \notin J$. Theo @eq:aps-cone-l1, ta có $\langle z, h \rangle \le 0$, nên $\langle g, h \rangle \le \langle g - z, h \rangle \le \lvert g - z \rvert$. Với $j \notin J$, ta lấy $z_j$ là điểm của $[-\tau, \tau]$ gần $g_j$ nhất. Khi đó
$$ w(T)^2 \le \mathbb{E} \lvert g - z \rvert^2 = \sum_{j \in J} \mathbb{E} ( g_j - \tau \operatorname{sgn} x_j )^2 + \sum_{j \notin J} \mathbb{E} ( \lvert g_j \rvert - \tau )_+^2 , $$
và đây là @eq:aps-width-tau. Cách chọn $\tau^2 = 2\log(n/s)$ cho @eq:aps-descent-width, xem @exr:aps-width.
:::

::: example ex:aps-count (Mười tọa độ khác $0$ trong số $1000$ tọa độ)
Với $n = 1000$ và $s = 10$, cận @eq:aps-descent-width là $20 \log 100 + 12.5 = 104.6$. Với $t = 3$, điều kiện @eq:aps-measurements đúng khi $m \ge 176$, và xác suất ít nhất là $1 - e^{-9/2} > 0.988$. Số $\tau$ tốt nhất trong @eq:aps-width-tau, do chương trình tìm ra, cho $w(T)^2 \le 61.3$, và khi đó $m = 119$ là đủ. Vectơ thưa này chỉ có $20$ tham số tự do, gồm mười vị trí và mười giá trị. Cái giá phải trả vì không biết các vị trí là nhân tử $2 \log(n/s)$.
:::

@fig:aps-success cho thấy việc khôi phục bắt đầu ra sao khi $m$ tăng. Sự chuyển từ thất bại sang thành công nằm gần cận tốt nhất @eq:aps-width-tau của $w(T)^2$, và @sec:aps-low-rank cho biết vì sao.

::: figure fig:aps-success {fig=p8-aps-success width=0.8}
Tỉ lệ được khôi phục từ $m$ phép đo Gauss trong số $50$ vectơ ngẫu nhiên trong $\mathbb{R}^{200}$, với $s = 5$ (nét liền), $s = 10$ (nét đứt) và $s = 20$ (nét chấm), dùng nhiều nhất $1000$ bước của @alg:aps-l1. Các đoạn thẳng đứng nằm tại các giá trị nhỏ nhất của cận @eq:aps-width-tau, là $24.6$, $40.8$ và $65.8$. Sau ba tỉ lệ $1$ liên tiếp, tỉ lệ $1$ được vẽ mà không chạy chương trình. Trục hoành bắt đầu từ $10$.
:::

::: check chk:aps-recovery
1. Hãy tìm $D_x$ với chuẩn $\lVert \cdot \rVert_1$ trên $\mathbb{R}$ và $x = 1$. Theo @prop:aps-kernel, cần bao nhiêu phép đo?
2. Vì sao định lý dùng bao đóng của $D_x$?
3. Cận @eq:aps-descent-width cho biết gì khi $s = n$, và vì sao kết quả này không có gì lạ?
:::
