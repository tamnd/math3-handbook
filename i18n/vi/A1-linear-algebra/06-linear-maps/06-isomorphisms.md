---
title: Đẳng cấu
source: content/A1-linear-algebra/06-linear-maps/06-isomorphisms.md
source_hash: "f531a3b9"
translator: agent
reviewed_by: ""
---

Đa thức $3 - x + 2x^2$ và vectơ $(3, -1, 2)$ là hai đối tượng khác nhau. Nhưng mỗi phép tính với tổng và bội trong $\mathcal{P}_2$ đều có một phép tính song sinh trong $\mathbb{R}^3$, thực hiện trên các hệ số. Chương 5 đã dùng điều này để kiểm tra tính độc lập tuyến tính của các đa thức bằng phép khử. Mục này đặt tên cho sự tương ứng ấy, và chỉ ra rằng nó tồn tại giữa hai không gian bất kỳ có cùng số chiều hữu hạn.

::: definition def:isomorphism (Đẳng cấu)
Một **đẳng cấu** là một ánh xạ tuyến tính $T \colon V \to W$ vừa là đơn ánh vừa là toàn ánh. Hai không gian vectơ $V$ và $W$ là đẳng cấu nếu có một đẳng cấu từ $V$ vào $W$, và khi đó ta viết $V \cong W$.
:::

::: lean def:isomorphism
:::

Một đẳng cấu ghép mỗi vectơ của $V$ với đúng một vectơ của $W$, và nó tôn trọng tổng và bội. Vì vậy hai không gian có cùng cấu trúc: mỗi khẳng định về tổng và bội trong $V$ trở thành một khẳng định đúng trong $W$, với các vectơ được ghép tương ứng. Từ này bắt nguồn từ tiếng Hy Lạp, nghĩa là “cùng hình dạng”.

Một song ánh có ánh xạ ngược $T^{-1} \colon W \to V$ hoàn tác nó, với $T^{-1}(T\mathbf{v}) = \mathbf{v}$ và $T(T^{-1}\mathbf{w}) = \mathbf{w}$. Với một đẳng cấu, ánh xạ ngược lại là tuyến tính, nên sự tương ứng đi theo cả hai chiều.

::: proposition prop:inverse-linear (Ánh xạ ngược là tuyến tính)
Nếu $T \colon V \to W$ là một đẳng cấu thì ánh xạ ngược $T^{-1} \colon W \to V$ của nó là tuyến tính, và là một đẳng cấu. Vậy $S = T^{-1}$ là một ánh xạ tuyến tính với $S \circ T = I$ trên $V$ và $T \circ S = I$ trên $W$.
:::

::: proof
Cho $\mathbf{w}_1$, $\mathbf{w}_2$ thuộc $W$, và đặt $\mathbf{v}_i = T^{-1}\mathbf{w}_i$. Khi đó $T(\mathbf{v}_1 + \mathbf{v}_2) = \mathbf{w}_1 + \mathbf{w}_2$ theo tính tuyến tính của $T$. Vậy $\mathbf{v}_1 + \mathbf{v}_2$ là vectơ mà $T$ biến thành $\mathbf{w}_1 + \mathbf{w}_2$, tức là $T^{-1}(\mathbf{w}_1 + \mathbf{w}_2) = T^{-1}\mathbf{w}_1 + T^{-1}\mathbf{w}_2$. Tương tự, $T(c\mathbf{v}_1) = c\mathbf{w}_1$ cho $T^{-1}(c\mathbf{w}_1) = c\,T^{-1}\mathbf{w}_1$. Ánh xạ ngược của một song ánh là một song ánh, nên $T^{-1}$ là một đẳng cấu.
:::

::: lean prop:inverse-linear
:::

::: example ex:isomorphisms (Các đẳng cấu)
1. Cho $\mathcal{B}$ là một cơ sở gồm $n$ vectơ của $V$. Theo @prop:coordinates-linear, ánh xạ tọa độ $\mathbf{v} \mapsto [\mathbf{v}]_{\mathcal{B}}$ từ $V$ vào $\mathbb{R}^n$ là tuyến tính và song ánh, nên nó là một đẳng cấu. Ánh xạ ngược của nó biến $(c_1, \dots, c_n)$ thành $c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$.
2. Ánh xạ hệ số $a_0 + a_1x + \dots + a_nx^n \mapsto (a_0, a_1, \dots, a_n)$ cho thấy $\mathcal{P}_n \cong \mathbb{R}^{n+1}$. Viết các phần tử của một ma trận thành một hàng, hết hàng này đến hàng khác, cho thấy $\mathbb{R}^{m \times n} \cong \mathbb{R}^{mn}$.
3. Mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$ đẳng cấu với $\mathbb{R}^2$: ánh xạ $(s, t) \mapsto (s, t, -s - t)$ là tuyến tính, là đơn ánh, và đạt tới mọi điểm của mặt phẳng.
4. Mỗi ma trận khả nghịch $A$ cỡ $n \times n$ cho một đẳng cấu từ $\mathbb{R}^n$ vào chính nó, với ánh xạ ngược là ánh xạ của $A^{-1}$.
:::

Một đẳng cấu giữ nguyên mọi điều mà tổng và bội có thể diễn đạt. Nó biến một danh sách độc lập tuyến tính thành một danh sách độc lập tuyến tính, một hệ sinh thành một hệ sinh, và một cơ sở thành một cơ sở. Nó biến mỗi không gian con thành một không gian con có cùng số chiều. @exr:isomorphism-basis yêu cầu chứng minh các điều này. Đó là lý do ánh xạ tọa độ biến các câu hỏi về $V$ thành các câu hỏi về $\mathbb{R}^n$ mà không làm thay đổi câu trả lời.

## Phân loại theo số chiều

Khi nào hai không gian đẳng cấu với nhau? Với các không gian hữu hạn chiều, chỉ một con số quyết định điều đó.

::: theorem thm:isomorphic-iff-dimension (Các không gian đẳng cấu)
Hai không gian vectơ hữu hạn chiều $V$ và $W$ đẳng cấu với nhau khi và chỉ khi $\dim V = \dim W$.
:::

::: proof
Cho $T \colon V \to W$ là một đẳng cấu. Hạt nhân của nó là $\{\mathbf{0}\}$ và ảnh của nó là $W$, nên @eq:rank-nullity-maps cho $\dim V = 0 + \dim W$. Ngược lại, cho $\dim V = \dim W = n$, với các cơ sở $\mathbf{v}_1, \dots, \mathbf{v}_n$ của $V$ và $\mathbf{w}_1, \dots, \mathbf{w}_n$ của $W$. Theo @prop:map-from-basis, có một ánh xạ tuyến tính $T$ với $T\mathbf{v}_i = \mathbf{w}_i$. Ảnh của nó là một không gian con chứa mọi $\mathbf{w}_i$, nên bằng $W$. Vậy $T$ là toàn ánh, và theo @cor:injective-iff-surjective, nó cũng là đơn ánh.
:::

::: lean thm:isomorphic-iff-dimension
:::

Như vậy, sai khác một đẳng cấu, với mỗi số chiều hữu hạn $n$ chỉ có một không gian vectơ thực, và $\mathbb{R}^n$ là một mô hình của nó. Các không gian $\mathcal{P}_5$, $\mathbb{R}^{2 \times 3}$ và $\mathbb{R}^6$ là ba gương mặt của cùng một không gian. Đó là lý do các phép tính ma trận của Chương 2 và Chương 3 áp dụng được cho mọi không gian hữu hạn chiều.

Đẳng cấu trong chứng minh phụ thuộc vào việc chọn hai cơ sở. Nói chung không có lựa chọn nào tốt nhất, và các lựa chọn khác nhau cho các đẳng cấu khác nhau. Một không gian $V$ có số chiều $n$ không bằng $\mathbb{R}^n$: nó chỉ trở thành $\mathbb{R}^n$ sau khi ta chọn một cơ sở.

::: pitfall pit:isomorphic-not-equal
Các không gian đẳng cấu không phải là cùng một không gian. Mặt phẳng $z = 0$ trong $\mathbb{R}^3$ đẳng cấu với $\mathbb{R}^2$, nhưng các vectơ của nó có ba thành phần, và nó không phải là $\mathbb{R}^2$. Cũng vậy, $\mathbb{R}^2$ không phải là không gian con của $\mathbb{R}^3$, mặc dù $\mathbb{R}^3$ có nhiều không gian con đẳng cấu với nó.
:::

::: pitfall pit:bijection-not-isomorphism
Một song ánh chỉ là đẳng cấu nếu nó tuyến tính. Ánh xạ $x \mapsto x^3$ từ $\mathbb{R}$ vào chính nó là song ánh, nhưng không tuyến tính, nên nó không phải là đẳng cấu. Các định lý của mục này không nói gì về nó.
:::

Khi không có giả thiết hữu hạn chiều, một không gian có thể đẳng cấu với một không gian con thực sự của chính nó. Phép dịch phải $R$ trên không gian mọi dãy số là đơn ánh, nên nó là một đẳng cấu từ không gian đó lên ảnh của nó, gồm các dãy bắt đầu bằng 0. Theo @prop:subspace-dimension, không có không gian hữu hạn chiều nào có tính chất này.

## Định lý ma trận khả nghịch

Một ma trận $A$ cỡ $n \times n$ cho một toán tử trên $\mathbb{R}^n$. Toán tử này là một đẳng cấu khi và chỉ khi ánh xạ có ánh xạ ngược, và khi đó theo @prop:inverse-linear, ánh xạ ngược là tuyến tính, nên theo @thm:matrix-of-map, nó có một ma trận. Vậy $A$ khả nghịch khi và chỉ khi ánh xạ của nó là một đẳng cấu. Các kết quả của chương này và của Chương 5 cho thêm nhiều dạng khác của tính chất này. Ta tập hợp chúng trong một định lý, mở rộng @thm:invertible-elementary của Chương 3.

::: theorem thm:invertible-matrix (Định lý ma trận khả nghịch)
Với một ma trận $A$ cỡ $n \times n$, các khẳng định sau là tương đương:

1. $A$ khả nghịch;
2. hệ $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{x} = \mathbf{0}$;
3. các cột của $A$ độc lập tuyến tính;
4. các cột của $A$ sinh ra $\mathbb{R}^n$;
5. hạng của $A$ bằng $n$;
6. dạng bậc thang rút gọn của $A$ là $I$;
7. $A$ là tích của các ma trận sơ cấp.
:::

::: proof
Theo @thm:invertible-elementary, các khẳng định 1, 2, 6 và 7 tương đương. Khẳng định 2 nói rằng tổ hợp $x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n$ duy nhất của các cột cho ra $\mathbf{0}$ là tổ hợp có mọi $x_j = 0$, đó chính là khẳng định 3. Khẳng định 2 cũng nói rằng ánh xạ của $A$ có hạt nhân $\{\mathbf{0}\}$, tức là nó là đơn ánh. Khẳng định 4 nói rằng không gian cột là $\mathbb{R}^n$, tức là ánh xạ là toàn ánh. Theo @cor:injective-iff-surjective, hai điều này tương đương. Cuối cùng, hạng là số chiều của không gian cột, và theo @prop:subspace-dimension, một không gian con của $\mathbb{R}^n$ có số chiều $n$ khi và chỉ khi nó bằng $\mathbb{R}^n$. Vậy các khẳng định 4 và 5 tương đương.
:::

Để chứng minh một ma trận khả nghịch, chỉ cần kiểm tra một khẳng định bất kỳ trong bảy khẳng định, và khi đó mọi khẳng định còn lại đều đúng. Danh sách này còn dài thêm ở các chương sau. Chương 7 bổ sung khẳng định $\det A \neq 0$, và Chương 8 bổ sung khẳng định 0 không phải là trị riêng của $A$. Các hàng của $A$ cũng có thể góp mặt trong danh sách, vì $A$ khả nghịch khi và chỉ khi $A^{\mathsf T}$ khả nghịch: các hàng của $A$ độc lập tuyến tính, và chúng sinh ra $\mathbb{R}^n$.

::: example ex:invertible-matrix (Áp dụng định lý)
Các cột $(1, 2, 3)$, $(0, 1, 4)$ và $(5, 6, 0)$ sinh ra $\mathbb{R}^3$ khi và chỉ khi chúng độc lập tuyến tính. Phép khử trên ma trận có các cột này cho ba phần tử trụ, nên hạng bằng 3, và theo @thm:invertible-matrix, các cột lập thành một cơ sở của $\mathbb{R}^3$. Ta không cần chứng minh riêng rằng chúng sinh ra $\mathbb{R}^3$.
:::

Trong thư viện Lean của cuốn sách này, định lý ma trận khả nghịch là một mệnh đề duy nhất ở dạng `TFAE` của Mathlib: một danh sách bảy mệnh đề đôi một tương đương. Chứng minh của nó dùng bốn mệnh đề của Chương 3 mà thư viện đã chứng minh, cùng với các kết quả của Mathlib về hạng và các cột của một ma trận.

::: lean thm:invertible-matrix
:::

::: check chk:isomorphisms
1. Những không gian nào sau đây đẳng cấu với nhau: $\mathbb{R}^6$, $\mathcal{P}_5$, $\mathcal{P}_6$, $\mathbb{R}^{2 \times 3}$, $\mathbb{R}^{3 \times 3}$?
2. Chứng minh rằng $(x, y) \mapsto (x + y,\ x - y)$ là một đẳng cấu của $\mathbb{R}^2$, và tìm ánh xạ ngược của nó.
3. Các cột của $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ có sinh ra $\mathbb{R}^2$ không? Hãy dùng @thm:invertible-matrix.
:::
