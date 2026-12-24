---
title: "Các đường cong trên một mặt"
source: content/G17-geometric-group-theory/10-mapping-class-groups/02-mcgs-curves.md
source_hash: "1ed2d560"
translator: agent
reviewed_by: ""
---

Trong chương này, $S$ là một mặt compact, liên thông, có định hướng, có thể có biên, cùng với một tập hữu hạn $P$ gồm các điểm đánh dấu ở phần trong của nó. Ký hiệu $S_g$ là mặt đóng có giống $g$ không có điểm đánh dấu, và $S_{g,n}$ là cùng mặt đó với $n$ điểm đánh dấu.

Một đường cong là ảnh của một ánh xạ liên tục đơn ánh $S^1 \to S'$, trong đó $S'$ là $S$ bỏ đi $\partial S$ và $P$. Nó không có hướng, trừ khi ta nói nó có định hướng. Một đường cong là *tầm thường* nếu nó là biên của một đĩa trong $S$ có nhiều nhất một điểm đánh dấu. Nó là *ngoại biên* (peripheral) nếu nó cùng với một đường tròn của $\partial S$ là biên của một hình vành khăn không có điểm đánh dấu. Mọi đường cong khác là *cốt yếu*. Một đường cong là tách nếu nó cắt $S$ thành hai mảnh (@fig:mcgs-curves).

::: figure fig:mcgs-curves {fig=g17-mcgs-curves width=0.95}
Các đường cong trên mặt có giống $2$. Đường cong $s$ là tách, và ở mỗi phía của nó là một mặt xuyến có một lỗ. Các đường cong khác không tách, và các đường cong rời nhau $b_1, b_2, c_1$ cắt mặt thành hai mặt cầu có ba lỗ.
:::

::: definition def:mcgs-isotopy (Phép đẳng luân của các đường cong)
Một **phép đẳng luân của các đường cong** từ $a$ đến $a'$ là một họ liên tục các đường cong $a_s$, $0 \leq s \leq 1$, trong $S'$ với $a_0 = a$ và $a_1 = a'$. Nếu có một họ như vậy, thì $a$ và $a'$ đẳng luân với nhau. Một phép đẳng luân của mặt là một họ liên tục các phép đồng phôi $f_s \colon S \to S$ cố định mỗi điểm của $\partial S$ và của $P$.
:::

Một phép đồng luân có thể cho một đường cong tự cắt trên đường đi. Trên các mặt, điều này không tạo ra khác biệt, nhưng ta không trình bày các chứng minh dài.

::: theorem thm:mcgs-homotopy-isotopy (Đồng luân và đẳng luân, phát biểu mà không chứng minh) {lean="none: not in Mathlib"}
1. Hai đường cong không tầm thường và đồng luân trong $S'$ thì đẳng luân với nhau. Điều này cũng đúng với hai cung nhúng có cùng các đầu mút trong $\partial S$ và có phần trong nằm trong $S'$, nếu các đầu mút giữ cố định.
2. Một đường cong đồng luân với một điểm trong $S'$ là biên của một đĩa không có điểm đánh dấu. Hai đường cong không tầm thường, rời nhau và đẳng luân với nhau là biên của một hình vành khăn không có điểm đánh dấu.
3. Với một phép đẳng luân $a_s$ của các đường cong, hoặc của các cung có đầu mút cố định, có một phép đẳng luân $f_s$ của mặt với $f_0 = \mathrm{id}$ và $f_s(a_0) = a_s$.
:::

Hai kết quả đầu là của Baer [@baer1928], và Epstein chứng minh chúng mà không cần giả thiết nào về tính trơn [@epstein1966; @farbmargalit2012].

## Số giao điểm

Hai đường cong là hoành nếu chúng gặp nhau tại hữu hạn điểm và cắt qua nhau tại các điểm đó. Một phép đẳng luân nhỏ làm cho hai đường cong bất kỳ trở thành hoành.

::: definition def:mcgs-intersection (Số giao hình học)
**Số giao hình học** $i(a, b)$ của hai đường cong là số giao điểm nhỏ nhất của các đường cong hoành $a'$ và $b'$ đẳng luân với $a$ và $b$.
:::

Theo phần 3 của định lý, chỉ cần di chuyển $a$. Một bản sao song song của $a$ cho thấy $i(a, a) = 0$. Một *đa giác hai đỉnh* (bigon) của $a$ và $b$ là một đĩa đóng trong $S$ không có điểm đánh dấu. Biên của nó gồm một cung của $a$ và một cung của $b$ chỉ gặp nhau tại các đầu mút (@fig:mcgs-bigon). Ta nói $a$ và $b$ *căng* (tight) với nhau nếu chúng là hoành và không có đa giác hai đỉnh nào.

::: figure fig:mcgs-bigon {fig=g17-mcgs-bigon width=0.95}
(a) Các đường cong $a$ và $b$ cắt nhau tại bốn điểm, và đĩa tô màu là một đa giác hai đỉnh. (b) Ở đây $a$ được đẩy qua đĩa đó, và còn lại hai giao điểm. (c) Đĩa giữa hai cung chứa một điểm đánh dấu, nên nó không phải là một đa giác hai đỉnh.
:::

::: theorem thm:mcgs-bigon (Tiêu chuẩn đa giác hai đỉnh) {lean="none: not in Mathlib"}
Các đường cong hoành $a$ và $b$ có $i(a, b)$ giao điểm khi và chỉ khi chúng căng với nhau. Trong trường hợp này, mỗi đường cong đóng đồng luân với $a$ trong $S'$, dù nó tự cắt, gặp $b$ ít nhất $i(a, b)$ lần.
:::

Chứng minh của **tiêu chuẩn đa giác hai đỉnh** này dùng phủ phổ dụng của $S'$, là một mặt phẳng nếu $S'$ không phải là mặt cầu. Một đường cong không tầm thường có cấp vô hạn trong $\pi_1(S')$. Vậy các nâng của nó là các đường rời nhau, và mỗi đường chia mặt phẳng thành hai phía.

::: proof
*Kế hoạch.* Có thể khử một đa giác hai đỉnh. Với chiều ngược lại, ta chứng tỏ rằng các nâng của hai đường cong căng với nhau gặp nhau nhiều nhất một lần, rồi ta đếm trong một hình vành khăn.

*Nếu có một đa giác hai đỉnh*, hãy chọn một đa giác $D$ không chứa đa giác nào nhỏ hơn. Một cung của $a$ hoặc $b$ ở phần trong của $D$ sẽ cắt ra một đa giác hai đỉnh nhỏ hơn. Vậy ta có thể đẩy cạnh của $D$ trên $a$ qua $D$. Việc này khử hai giao điểm và không tạo ra giao điểm mới.

*Nếu $a$ hoặc $b$ tầm thường, chẳng hạn $a$, và chúng căng với nhau*, thì hai đường cong rời nhau. Nếu không, các cung của $b$ cắt đĩa của $a$ thành các mảnh, và ít nhất hai mảnh có biên gồm một cung của mỗi đường cong. Một trong hai mảnh đó không có điểm đánh dấu, nên nó là một đa giác hai đỉnh.

*Các nâng của những đường cong không tầm thường, căng với nhau, gặp nhau nhiều nhất một lần.* Giả sử một nâng của $a$ và một nâng của $b$ gặp nhau hai lần. Khi đó trong mặt phẳng có một đĩa $D$ có biên gồm một cung $\alpha$ của một nâng của $a$ và một cung $\beta$ của một nâng của $b$. Chọn $D$ sao cho nó chứa ít giao điểm của các nâng nhất có thể. Như trước, không nâng nào gặp phần trong của nó hoặc cắt qua một cạnh ở giữa hai đỉnh. Ta chứng tỏ rằng ánh xạ phủ $p$ là đơn ánh trên $D$. Khi đó $p(D)$ là một đa giác hai đỉnh, mâu thuẫn.

Cho $g \neq 1$ là một phép biến đổi phủ. Phần trong của $D$ và của $gD$ là các mảnh của mặt phẳng bị cắt dọc theo mọi nâng, nên chúng bằng nhau hoặc rời nhau. Nếu chúng bằng nhau, thì $g$ có một điểm bất động trong $D$ theo @thm:fgrp-brouwer, nhưng nó không có điểm nào như vậy. Vậy chúng rời nhau. Bây giờ cho $x$ và $gx$ nằm trong $\alpha$. Khi đó $g$ bảo toàn đường chứa $\alpha$ và di chuyển mọi điểm của đường này theo cùng một hướng. Vậy một đỉnh của $D$ hoặc $gD$ nằm ở bên trong $g\alpha$ hoặc $\alpha$, hoặc $g$ biến một đỉnh của $D$ thành đỉnh kia. Điều thứ nhất không thể xảy ra, vì không nâng nào cắt qua ở đó. Điều thứ hai cũng không thể xảy ra: nếu ta cho $a$ và $b$ các hướng, thì hai giao điểm tại hai đỉnh có dấu ngược nhau, và $g$ bảo toàn dấu. Điều tương tự đúng với $\beta$. Nếu $x \in \alpha$ và $gx \in \beta$, thì cả hai là đỉnh, và điều này đã bị loại trừ ở trên. Vậy $p$ là đơn ánh trên $D$.

*Đếm.* Cho $A_a \to S'$ là phủ ứng với nhóm con của $\pi_1(S')$ sinh bởi $a$. Nó là một hình vành khăn mở, và $a$ nâng thành lõi $\hat a$ của nó. Trong mặt phẳng, nghịch ảnh của $\hat a$ là một đường $\tilde a$. Một thành phần $\hat b$ của nghịch ảnh của $b$ nâng thành một đường gặp $\tilde a$ nhiều nhất một lần. Nếu $\hat b$ đóng, thì một phép tịnh tiến bảo toàn đường này và $\tilde a$, nên một giao điểm sẽ cho vô hạn giao điểm, và vì vậy không có giao điểm nào. Nếu $\hat b$ là một đường cắt $\hat a$, thì nó cắt đúng một lần, nên nó nối hai đầu của $A_a$. Các giao điểm của $a$ và $b$ tương ứng với các giao điểm trên $\hat a$. Vậy có $|a \cap b|$ thành phần nối hai đầu. Nếu $a'$ đồng luân với $a$, thì phép đồng luân nâng lên được, và $a'$ có một nâng đóng đồng luân với $\hat a$. Nâng này gặp mỗi thành phần đó. Vậy $|a' \cap b| \geq |a \cap b|$.
:::

::: lemma lem:mcgs-tight-family (Các họ căng) {lean="none: not in Mathlib"}
Có thể di chuyển hữu hạn đường cong bằng các phép đẳng luân sao cho hai đường bất kỳ trong chúng căng với nhau. Nếu lúc đầu một số đường đã đôi một căng với nhau, thì không cần di chuyển những đường này.
:::

::: proof
Làm cho các đường cong trở thành hoành, và không có điểm nào nằm trên ba đường. Nếu có các đa giác hai đỉnh, cho $D$ là một đa giác không chứa đa giác nào khác. Một đường cong thứ ba đi qua $D$ theo các cung từ cạnh này sang cạnh kia, vì các cung khác sẽ cắt ra những đa giác hai đỉnh nhỏ hơn. Đẩy một cạnh của $D$ được phép di chuyển qua $D$. Khi đó hai đường cong của $D$ mất hai giao điểm, và số giao điểm với các đường cong khác không đổi. Vậy quá trình này kết thúc.
:::

Cho $X$ là một mảnh của $S$ bị cắt dọc theo một đường cong không tầm thường $c$. Hai đường cong căng với nhau trong $X$ cũng căng với nhau trong $S$, vì một đa giác hai đỉnh không chứa đường cong không tầm thường $c$.

## Các đường cong trên mặt xuyến

Cho $\mathbb{T} = \mathbb{R}^2/\mathbb{Z}^2$. Ta viết các điểm thành cột $\binom uv$, và vẽ $u$ hướng lên trên, $v$ hướng sang phải. Cho $a$ là đường cong có định hướng đi lên, và $b$ là đường cong đi sang phải. Trong $H_1(\mathbb{T}) = \mathbb{Z}^2$, ta có $a = \binom10$ và $b = \binom01$. Khi $\gcd(p, q) = 1$, một đường thẳng có hướng $\binom pq$ cho một đường cong trong $\mathbb{T}$ có hệ số góc $\frac pq$: nó đi lên $p$ trong khi đi sang phải $q$. Vậy $a$ có hệ số góc $\frac10$ và $b$ có hệ số góc $\frac01$.

Số giao đại số $x \cdot y$ của hai đường cong hoành có định hướng đếm mỗi giao điểm với $+1$ nếu $y$ cắt $x$ từ phải sang trái, và với $-1$ trong trường hợp còn lại. Nó chỉ phụ thuộc vào các lớp đồng điều, và nó song tuyến tính với $y \cdot x = -x \cdot y$. Vậy $b \cdot a = 1$ và
$$ \binom pq \cdot \binom rs = qr - ps . $$ {#eq:mcgs-algebraic}
Hai đỉnh của một đa giác hai đỉnh có dấu ngược nhau. Vậy các đường cong hoành mà mọi giao điểm có cùng dấu thì căng với nhau.

::: proposition prop:mcgs-torus-curves (Các đường cong trên mặt xuyến) {lean="none: not in Mathlib"}
Cho $S$ là $\mathbb{T}$, không có điểm đánh dấu hoặc với điểm đánh dấu $0$. Mỗi đường cong không tầm thường đẳng luân với một đường cong có hệ số góc $\frac pq$ với đúng một cặp $\pm\binom pq$ có $\gcd(p, q) = 1$. Với các hệ số góc $\frac pq$ và $\frac rs$, ta có $i = |ps - qr|$.
:::

::: proof
*Không có điểm đánh dấu.* Cho $c$ không tầm thường. Nếu $c$ tách $\mathbb{T}$, thì một mảnh sẽ có giống $0$ và một đường tròn biên, nên nó là một đĩa. Vậy có một đường cong cắt $c$ đúng một lần, và lớp $\binom pq$ của $c$ có $\gcd(p, q) = 1$. Cho $c'$ là đường cong có hệ số góc $\frac pq$, căng với $c$. Giả sử chúng gặp nhau. Vì $c \cdot c' = 0$, có hai giao điểm liên tiếp dọc theo $c$ có dấu ngược nhau. Cung của $c$ giữa hai điểm đó rời $c'$ và quay lại từ cùng một phía. Nhưng $\mathbb{T}$ bị cắt dọc theo $c'$ là một hình vành khăn, và ở đó một cung như vậy cắt ra một đĩa. Đĩa này là một đa giác hai đỉnh, mâu thuẫn. Vậy $c$ nằm trong hình vành khăn này và không tầm thường, nên $c$ và $c'$ đẳng luân với nhau.

*Có điểm đánh dấu.* Một đường cong không tầm thường $c$ cũng không tầm thường trong $\mathbb{T}$. Cho $f_t$ là một phép đẳng luân của $\mathbb{T}$ di chuyển $c$ đến một đường cong thẳng. Khi đó $f_t(x) - f_t(0)$ xác định một phép đẳng luân cố định $0$, và nó di chuyển $c$ đến một đường cong thẳng song song. Hai đường cong thẳng song song tránh $0$ thì đẳng luân với nhau ở phía không chứa $0$.

*Các giao điểm.* Mọi giao điểm của hai đường cong thẳng có cùng dấu. Vậy hai đường cong này căng với nhau, và số giao điểm của chúng là giá trị tuyệt đối của @eq:mcgs-algebraic.
:::

::: example ex:mcgs-slopes (Ba hệ số góc)
Các hệ số góc $\frac10$ và $\frac21$ cho $i = 1$. Với $\frac10$ và $\frac35$ ta được $5$, và với $\frac21$ và $\frac35$ ta được $|2 \cdot 5 - 1 \cdot 3| = 7$ (@fig:mcgs-torus).
:::

::: figure fig:mcgs-torus {fig=g17-mcgs-torus width=0.9}
Mặt xuyến là một hình vuông có các cạnh đối diện được dán với nhau. (a) Các đường cong $a$ và $b$. (b) Các đường cong có hệ số góc $\frac21$ và $\frac35$ với $7$ giao điểm, tất cả có cùng dấu.
:::

::: check chk:mcgs-curves
1. Một đường cong có hệ số góc $\frac{3}{2}$ có ít nhất bao nhiêu giao điểm với $a$, và với $b$?
2. Những đường cong nào trên mặt cầu có ba điểm đánh dấu là cốt yếu?
:::
