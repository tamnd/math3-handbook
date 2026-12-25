---
title: "Bài tập"
source: content/F9-forcing/05-forcing-theorem/exercises.md
source_hash: "2fb8453d"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $M$ là một mô hình bắc cầu đếm được của ZFC, $\mathbb{P} \in M$ là một poset forcing, và $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Poset $\{\mathbb{1}, a, b\}$ có $a \perp b$, với các bộ lọc generic $G_a = \{\mathbb{1}, a\}$ và $G_b = \{\mathbb{1}, b\}$.

::: exercise exr:fnam-level-three {level=1}
Trên $\{\mathbb{1}, a, b\}$, đặt $\sigma = \{(\emptyset, b)\}$, $\rho = \{(\sigma, \mathbb{1}), (\emptyset, a)\}$ và $\tau = \{(\rho, \mathbb{1}), (\sigma, a), (\check{1}, b)\}$. Tìm tầng của ba tên này và giá trị của chúng đối với $G_a$ và đối với $G_b$.
:::

::: exercise exr:fnam-check-two {level=1}
Viết tên chính tắc $\check{2}$ dưới dạng một tập, chỉ dùng $\emptyset$, $\mathbb{1}$, dấu ngoặc nhọn và các cặp. Ký hiệu $\mathbb{1}$ xuất hiện bao nhiêu lần trong đó?
:::

::: exercise exr:fnam-other-name {level=1}
Giả sử $\mathbb{P}$ có một điều kiện $p \ne \mathbb{1}$. Đưa ra một tên khác $\check{1}$ và có giá trị $\{0\}$ đối với mỗi bộ lọc generic. Đưa ra thêm một tên thứ hai như vậy mà mọi mục đều có điều kiện khác $\mathbb{1}$, với poset $\{\mathbb{1}, a, b\}$.
:::

::: exercise exr:fnam-old-membership {level=1}
Cho $x, y \in M$. Chỉ ra rằng $\mathbb{1} \Vdash \check{x} \in \check{y}$ nếu $x \in y$, và $\mathbb{1} \Vdash \check{x} \notin \check{y}$ nếu $x \notin y$. Chỉ dùng các giá trị, không dùng phần 6 của @lem:fnam-forces-rules.
:::

::: exercise exr:fnam-dense-decision {level=2}
Cho $\varphi$ là một phát biểu của ngôn ngữ forcing. Chỉ ra rằng $D = \{p \in \mathbb{P} : p \Vdash \varphi \text{ hoặc } p \Vdash \neg \varphi\}$ thuộc $M$ và là một tập mở và trù mật. Phần nào của chứng minh cần đến @thm:fnam-definability?
:::

::: exercise exr:fnam-or {level=2}
1. Chỉ ra rằng nếu $p \Vdash \varphi$ hoặc $p \Vdash \psi$, thì $p \Vdash \varphi \vee \psi$.
2. Đưa ra một poset, một điều kiện và hai phát biểu sao cho chiều ngược lại là sai.
3. Giả sử $p$ không có hai mở rộng nào không tương thích với nhau. Chỉ ra rằng $p$ cưỡng bức $\varphi \vee \psi$ chỉ khi nó cưỡng bức một trong hai phát biểu.
:::

::: exercise exr:fnam-union {level=2}
Cho $\tau \in M^{\mathbb{P}}$. Tên dùng cho tiên đề hợp trong chứng minh của @thm:fnam-zfc có thể có giá trị quá lớn.

1. Đưa ra một ví dụ với $\{\mathbb{1}, a, b\}$ mà điều này xảy ra.
2. Chỉ ra rằng tên
$$ \nu = \{(\rho, p) : \text{có } (\sigma, r) \in \tau \text{ và } (\rho, s) \in \sigma \text{ với } p \le r \text{ và } p \le s\} $$
có giá trị $\nu_G = \bigcup \tau_G$ với mỗi bộ lọc generic $G$. Vì sao chỉ đòi hỏi $p = r = s$ thì không đủ?
:::

::: exercise exr:fnam-ordinals {level=2}
1. Cho $\tau$ là một tên có tầng $\alpha$. Chỉ ra rằng $\operatorname{rank}(\tau_G) \le \alpha$.
2. Chỉ ra rằng có một tên có tầng $\alpha$ với mỗi số thứ tự $\alpha \in M$. Từ đó suy ra rằng các số thứ tự của $M[G]$ là các tầng của các tên trong $M^{\mathbb{P}}$.
3. Chỉ ra rằng $\bigl( V_\alpha \bigr)^M \subseteq \bigl( V_\alpha \bigr)^{M[G]}$ với mỗi $\alpha \in M$. Với những $\alpha$ nào thì đây là một đẳng thức cho mọi poset?
:::

::: exercise exr:fnam-old-filter {level=2}
1. Chỉ ra rằng $M[G] = M$ nếu $G \in M$.
2. Chỉ ra rằng $M[G] = M$ khi và chỉ khi $G \in M$.
3. Từ đó suy ra rằng $M[G] \ne M$ nếu mỗi điều kiện của $\mathbb{P}$ có hai mở rộng không tương thích.
:::

::: exercise exr:fnam-function {level=2}
Cho $A, B \in M$, cho $C$ là một phản xích tối đại với $C \in M$, và với mỗi $q \in C$ cho $f_q: A \to B$ là một hàm, với $(f_q)_{q \in C} \in M$. Viết một tên $\dot{f}$ gồm các mục $(\operatorname{op}(\check{x}, \check{y}), q)$ có giá trị là $f_q$, trong đó $q$ là phần tử duy nhất của $C \cap G$. Sau đó viết một tên như vậy trong trường hợp với mỗi $x \in A$, ta có một phản xích tối đại riêng $C_x$ và các giá trị $y_{x, q}$ với $q \in C_x$. Trong trường hợp thứ hai, giá trị có luôn thuộc $M$ không?
:::

::: exercise exr:fnam-count-nice {level=2}
Ta làm việc trong $M$. Cho $\mathbb{P}$ là một poset vô hạn với $|\mathbb{P}| = \lambda$, và giả sử mỗi phản xích của $\mathbb{P}$ là đếm được.

1. Chỉ ra rằng có không quá $\lambda^{\aleph_0}$ tên đẹp cho các tập con của $\omega$.
2. Cho $\kappa$ là một bản số vô hạn của $M$. Chỉ ra rằng có không quá $\lambda^\kappa$ tên đẹp cho các tập con của $\kappa$.
3. Chặn trên trong phần 1 là gì nếu ta chỉ biết $|\mathbb{P}| = \lambda$?
:::

::: exercise exr:fnam-trivial-poset {level=2}
Cho $\mathbb{P} = \{\mathbb{1}\}$.

1. Tìm các bộ lọc generic và $M[G]$. Khi đó $\mathbb{1} \Vdash \varphi(\tau)$ có nghĩa là gì?
2. Chỉ ra rằng với mỗi tên $\tau$, ta có $\mathbb{1} \Vdash \tau = \check{x}$ với đúng một $x$.
3. Bây giờ cho $\mathbb{P}$ là một poset bất kỳ mà trong đó hai điều kiện bất kỳ đều tương thích. Chỉ ra rằng $M[G] = M$, và mỗi phát biểu được $\mathbb{1}$ quyết định.
:::

::: exercise exr:fnam-minimal {level=3}
Cho $N$ là một mô hình bắc cầu của ZF với $M \subseteq N \subseteq M[G]$ và $G \in N$.

1. Chỉ ra rằng $N = M[G]$. Bạn cần những tiên đề nào trong $N$?
2. Cho $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, cho $c$ là tập mới của @ex:fnam-cohen-name, và cho $N$ là một mô hình bắc cầu của ZF với $M \subseteq N$ và $c \in N$. Chỉ ra rằng $M[G] \subseteq N$. Vậy viết $M[c]$ thay cho $M[G]$ là có nghĩa.
3. Đặt $g = \bigcup G$, và đặt $c_0 = \{n \in \omega : g(2n) = 1\}$. Chỉ ra rằng $c_0 \notin M$.
:::

::: exercise exr:fnam-well-order {level=3}
Cho $\tau \in M^{\mathbb{P}}$ và cho $\operatorname{dom}(\tau) = \{\sigma_\xi : \xi < \alpha\}$ là một danh sách trong $M$, với $\alpha$ là một số thứ tự.

1. Với $x \in \tau_G$, đặt $\xi(x)$ là $\xi < \alpha$ nhỏ nhất thỏa mãn $(\sigma_\xi)_G = x$. Chỉ ra rằng $x \prec y \iff \xi(x) < \xi(y)$ định nghĩa một thứ tự tốt trên $\tau_G$.
2. Viết một tên $\dot{R} \in M^{\mathbb{P}}$ có giá trị là thứ tự tốt này, xem như một tập các cặp có thứ tự. Các điều kiện trong các mục của tên này có thể được định nghĩa bằng quan hệ cưỡng bức.
3. Giả sử $M$ chỉ thỏa mãn ZF, và $\operatorname{dom}(\tau)$ có một thứ tự tốt trong $M$. Phần 1 và phần 2 cho thấy điều gì về $M[G]$?
:::

::: exercise exr:fnam-maximum-choice {level=3}
Ta làm việc trong ZF. Cho $(X_i)_{i \in I}$ là một họ các tập khác rỗng đôi một rời nhau, với $I \ne \emptyset$. Cho $\mathbb{P}$ là poset gồm các phần tử của $I$ và thêm một phần tử $\mathbb{1}$, trong đó $i \le \mathbb{1}$ với mọi $i \in I$ và không có quan hệ nào khác ngoài $p \le p$. Quan hệ $\Vdash^*$ là quan hệ của @def:fnam-star, đối với lớp mọi tập.

1. Đặt $\tau = \{(\check{x}, i) : i \in I, x \in X_i\}$. Chỉ ra rằng $\mathbb{1} \Vdash^* \exists x\, (x \in \tau)$.
2. Giả sử có một tên $\pi$ với $\mathbb{1} \Vdash^* \pi \in \tau$. Chỉ ra rằng với mỗi $i \in I$ có đúng một $x \in X_i$ thỏa mãn $i \Vdash^* \pi = \check{x}$.
3. Từ đó suy ra: nếu nguyên lý cực đại đúng cho mọi poset, thì tiên đề chọn đúng.
:::

::: exercise exr:fnam-delta-zero {level=4 source=kunen2011}
Sau đây là một định nghĩa của quan hệ cưỡng bức cho tất cả các công thức $\Delta_0$ cùng một lúc. Cho $\ulcorner \varphi \urcorner$ là mã của một công thức $\Delta_0$, được xây dựng từ $=$, $\in$, $\neg$, $\wedge$ và $\forall x \in y$, và cho $s$ là một hàm hữu hạn từ các biến đến các $\mathbb{P}$-tên. Ta tìm một công thức $F(\mathbb{P}, p, \ulcorner \varphi \urcorner, s)$ nói rằng $p \Vdash^* \varphi(s)$, trong đó lượng từ bị chặn có điều khoản như trong @prop:fnam-bounded.

1. Với một tập bắc cầu $T$ gồm các tên, ta gọi một hàm $h$ là một *bảng cưỡng bức* cho $T$ nếu miền xác định của nó là $T \times T$ và
$$ h(\sigma, \tau) = \{p \in \mathbb{P} : p \Vdash^* \sigma = \tau\} . $$
Ở đây “bắc cầu” nghĩa là $\sigma \in \operatorname{dom}(\tau)$ và $\tau \in T$ kéo theo $\sigma \in T$. Viết một điều kiện cho “$h$ là một bảng cưỡng bức cho $T$” chỉ nói về các phần tử của $h$, $T$ và $\mathbb{P}$. Chỉ ra rằng đó là một công thức $\Delta_0$ theo $h$, $T$, $\mathbb{P}$, và có đúng một $h$ thỏa mãn công thức này.
2. Làm tương tự cho các công thức. Với một tập $C$ gồm các mã và đóng với phép lấy công thức con, hãy định nghĩa một bảng cho mọi $\ulcorner \varphi \urcorner \in C$ và mọi phép gán $s$ có giá trị trong $T$.
3. Từ đó suy ra rằng $F$ có thể được viết thành một công thức $\Sigma_1$ và thành một công thức $\Pi_1$, và ZFC chứng minh được rằng hai công thức này tương đương. Vậy $F$ là $\Delta_1$ trong ZFC, và tuyệt đối đối với các mô hình bắc cầu của ZFC.
4. Chỉ ra rằng: với $\varphi$ là một công thức $\Delta_0$, quan hệ “$p \Vdash \varphi(\bar{\tau})$” là như nhau đối với mọi mô hình bắc cầu đếm được $M$ của ZFC có $\mathbb{P}, \bar{\tau} \in M$.
5. Vì sao lập luận này không cho một công thức dùng cho mọi công thức $\varphi$?
:::

::: exercise exr:fnam-behaviours {level=2 compute=true}
Hai tên trên $\{\mathbb{1}, a, b\}$ có cùng kiểu biểu hiện nếu chúng có cùng giá trị đối với $G_a$ và cùng giá trị đối với $G_b$.

1. Có bao nhiêu tên có tầng không vượt quá $2$?
2. Viết một chương trình tìm số các cặp giá trị $(\tau_{G_a}, \tau_{G_b})$ xuất hiện với các tên này. Đừng duyệt qua từng tên một.
3. Có bao nhiêu tên có các giá trị $(\emptyset, \emptyset)$, và có bao nhiêu tên có các giá trị $(2, 2)$? Giải thích con số thứ nhất.
:::

::: exercise exr:fnam-lean {level=2 lean=true}
Định nghĩa trong Lean một kiểu quy nạp `Name P` gồm các tên trên một kiểu `P` các điều kiện. Định nghĩa cả giá trị của một tên đối với một tập `G` các điều kiện, là một phần tử của `ZFSet`. Chứng minh rằng một tên có các mục $(\emptyset, p)$ với $p \in s$ có giá trị $\{\emptyset\}$ nếu $s$ gặp $G$, và có giá trị $\emptyset$ trong trường hợp còn lại. Sau đó kiểm tra ba hàng của bảng trong Mục 5.1.
:::

## Cùng trao đổi

- Giải thích cho một người bạn làm sao một người có thể viết ra danh sách cho một tập mà không biết đó là tập nào. Dùng một trò chơi với một đồng xu thay cho bộ lọc.
- “Một người trong $M$ có thể nói điều gì đúng trong $M[G]$.” Câu này đúng theo nghĩa nào, và sai theo nghĩa nào?
- *Dạy lại.* Dùng poset $\{\mathbb{1}, a, b\}$ để cho thấy vì sao “$p$ không cưỡng bức $\varphi$” và “$p$ cưỡng bức $\neg \varphi$” là khác nhau.
- Dự án: mở rộng chương trình của Mục 5.9 bằng phát biểu “$x$ là một hàm”. Chọn một poset có sáu điều kiện và tìm hai tên của các hàm trên tập $2$ có cùng giá trị đối với một số bộ lọc generic và có giá trị khác nhau đối với các bộ lọc generic khác.
