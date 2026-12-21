---
title: Bài tập
source: content/G1-topology/09-tychonoff/exercises.md
source_hash: "b692b7ff"
translator: agent
reviewed_by: ""
---

::: exercise exr:tych-basic-open {level=1}
Trong $[0, 1]^{\mathbb{N}}$ với tôpô tích, tập nào trong các tập sau là mở?

1. $\{ x : x_0 < \tfrac12 \text{ và } x_3 > \tfrac13 \}$.
2. $\{ x : x_n < \tfrac12 \text{ với mọi } n \}$.
3. $\{ x : x_n > 0 \text{ với một } n \}$.
:::

::: exercise exr:tych-no-subcover {level=1}
Hãy cho một phủ mở của $\mathbb{R}^{\mathbb{N}}$ không có phủ con hữu hạn. Nhân tử nào gây ra sự thất bại này?
:::

::: exercise exr:tych-cantor-words {level=1}
Trong $\{ 0, 1 \}^{\mathbb{N}}$, có bao nhiêu tập mở cơ sở cố định các tọa độ $a_0, a_1, a_2, a_3$ và không cố định tọa độ nào khác? Chứng tỏ rằng mỗi tập đó cũng đóng. Tìm ảnh qua ánh xạ $h$ của @thm:tych-cantor-cube của tập với $a_0 = 0$, $a_1 = 1$, $a_2 = 1$ và $a_3 = 0$.
:::

::: exercise exr:tych-factors-compact {level=2}
Cho $\prod_i X_i$ là một tích compact của các không gian khác rỗng. Chứng tỏ rằng mỗi $X_i$ compact. Chứng minh của bạn dùng ở đâu việc tích khác rỗng?
:::

::: exercise exr:tych-cantor-set {level=2}
Hoàn thành chứng minh của @thm:tych-cantor-cube. Chứng tỏ rằng $h$ liên tục và là một song ánh lên tập Cantor $C$.
:::

::: exercise exr:tych-decreasing {level=2}
Chứng tỏ rằng tập các dãy giảm, $\{ x \in [0, 1]^{\mathbb{N}} : x_n \ge x_{n + 1} \text{ với mọi } n \}$, là compact.
:::

::: exercise exr:tych-pointwise {level=2}
Một lưới trong một tích hội tụ khi và chỉ khi mỗi lưới tọa độ hội tụ, theo phần 1 của @thm:fil-nets-filters và @lem:tych-projection. Vậy hội tụ trong $[0, 1]^{[0, 1]}$ là hội tụ điểm của các hàm. Cho $f_n(x) = x^n$. Tìm giới hạn của $(f_n)$ trong $[0, 1]^{[0, 1]}$, và chứng tỏ rằng tập các hàm liên tục không đóng trong đó.
:::

::: exercise exr:tych-hausdorff-needed {level=2}
Hãy cho hai ánh xạ liên tục từ $[0, 1]$ tới không gian Sierpiński $\{ 0, 1 \}$, với các tập mở $\varnothing$, $\{ 1 \}$ và $\{ 0, 1 \}$, trùng nhau trên một tập trù mật nhưng không bằng nhau. Bước nào của chứng minh của @thm:tych-stone-cech cần tính chất Hausdorff?
:::

::: exercise exr:tych-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy phát biểu và chứng minh định lý Tychonoff cho một tích của các tập con compact: nếu $s_i \subseteq X_i$ compact với mỗi $i$ thì tập $\prod_i s_i$ compact. Sau đó chứng tỏ rằng tích của các không gian compact là một không gian compact, và in ra các tiên đề mà chứng minh dùng.
:::

::: lean exr:tych-lean
:::

::: exercise exr:tych-alexander-proof {level=3}
Chứng minh @thm:tych-alexander. Giả sử $X$ không compact.

1. Dùng bổ đề Zorn để tìm một phủ mở tối đại $\mathcal{C}$ không có phủ con hữu hạn.
2. Chứng tỏ rằng $\mathcal{C} \cap \mathcal{S}$ không phủ $X$. Nếu có thì nó sẽ có một phủ con hữu hạn.
3. Lấy $x$ nằm ngoài mọi phần tử của $\mathcal{C} \cap \mathcal{S}$, và $U \in \mathcal{C}$ với $x \in U$. Chọn $S_1, \dots, S_n \in \mathcal{S}$ với $x \in S_1 \cap \dots \cap S_n \subseteq U$. Dùng tính tối đại để tìm ra một mâu thuẫn.
:::

::: exercise exr:tych-beta-n-extension {level=3}
Chứng minh rằng ánh xạ $\bar{f}$ trong phần 3 của @thm:tych-beta-n liên tục. Dùng một lân cận đóng $W$ của $\bar{f}(\mathcal{U})$ nằm trong một tập mở cho trước (@prop:sax-regular-nbhd), và tập mở cơ sở $\hat{A}$ với $A = f^{-1}(W)$.
:::

::: exercise exr:tych-linear-extension {level=3}
Chứng minh lại @thm:cho-szpilrajn bằng tính compact: mỗi thứ tự bộ phận $\le$ trên một tập $P$ mở rộng được thành một thứ tự tuyến tính. Làm việc trong $\{ 0, 1 \}^{P \times P}$, và dùng sự kiện mỗi thứ tự bộ phận trên một tập hữu hạn có một mở rộng tuyến tính.
:::

::: exercise exr:tych-not-sequential {level=3}
Cho $X = \{ 0, 1 \}^{\mathcal{P}(\mathbb{N})}$, và cho $f_n \in X$ là hàm với $f_n(A) = 1$ khi $n \in A$ và $f_n(A) = 0$ trong trường hợp còn lại. Chứng tỏ rằng không dãy con nào của $(f_n)$ hội tụ. Vậy $X$ compact nhưng không compact theo dãy.
:::

::: exercise exr:tych-bounded-sequences {level=3}
Chứng tỏ rằng mỗi hàm liên tục $\beta \mathbb{N} \to \mathbb{R}$ bị chặn và thu hẹp của nó lên $\mathbb{N}$ là một dãy bị chặn. Chứng tỏ rằng điều này cho một song ánh giữa các hàm liên tục $\beta \mathbb{N} \to \mathbb{R}$ và các dãy bị chặn các số thực.
:::

::: exercise exr:tych-tychonoff-papers {level=4 source=tychonoff1935}
Hãy đọc bài báo năm 1935 của Tychonoff. Tìm chỗ ông phát biểu định lý cho các tích của các không gian compact tùy ý, và phát biểu lại nó bằng lời của chương này. Sau đó cho biết bài báo nghiên cứu không gian hàm nào, và tại sao không gian đó compact.
:::

::: exercise exr:tych-kelley-note {level=4 source=kelley1950}
Hãy đọc ghi chú của Kelley. So sánh tôpô của ông trên các tập $X_i \cup \{ \infty \}$ với tôpô trong chứng minh của @thm:tych-kelley, và kiểm tra rằng chứng minh của ông đúng với cả hai tôpô.
:::

::: exercise exr:tych-cech {level=4 source=cech1937}
Čech dựng $\beta X$ như một bao đóng trong một khối lập phương, như trong chứng minh của @thm:tych-stone-cech. Hãy đọc phần đầu bài báo của ông. Sau đó chứng minh rằng khi $X$ compact địa phương và là một không gian Hausdorff thì ảnh của $X$ mở trong $\beta X$.
:::
