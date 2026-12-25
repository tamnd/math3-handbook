---
title: "Tính đối xứng"
source: content/F9-forcing/04-forcing-posets/08-fpos-homogeneous.md
source_hash: "6a9afed7"
translator: agent
reviewed_by: ""
---

Trong $\operatorname{Fn}(\omega, 2)$, các giá trị 0 và 1 đóng vai trò như nhau. Mục này dùng những đối xứng như vậy để so sánh các điều kiện không tương thích.

## Một phép đổi chỗ

Đặt $p = \{(0, 1), (2, 0)\}$ và $q = \{(0, 0), (2, 0), (3, 1)\}$. Hai điều kiện này không tương thích, vì vị trí 0. Bây giờ hãy đổi chỗ hai giá trị 0 và 1 tại vị trí 0, trong mọi điều kiện. Điều kiện $p$ trở thành $i(p) = \{(0, 0), (2, 0)\}$, và điều kiện này tương thích với $q$. @fig:fpos-swap cho thấy một trường hợp nhỏ hơn.

::: figure fig:fpos-swap {fig=f9-fpos-swap width=0.95}
Phép đổi chỗ 0 và 1 tại vị trí 0, xem như một ánh xạ từ $\operatorname{Fn}(2, 2)$ đến chính nó. Các điều kiện $p = 1{\cdot}$ và $q = 01$ không tương thích. Ảnh $i(p) = 0{\cdot}$ tương thích với $q$. Các mũi tên cho thấy các điều kiện di chuyển thế nào. Những điều kiện không nằm ở đầu hay cuối một mũi tên thì đứng yên.
:::

::: definition def:fpos-homogeneous (Poset thuần nhất yếu)
Một *tự đẳng cấu* của một poset forcing $\mathbb{P}$ là một song ánh $i: \mathbb{P} \to \mathbb{P}$ sao cho $i(\mathbb{1}) = \mathbb{1}$ và sao cho $p \le q \iff i(p) \le i(q)$ với mọi $p, q \in \mathbb{P}$. Một poset forcing $\mathbb{P}$ là một **poset thuần nhất yếu** nếu với mọi $p, q \in \mathbb{P}$ có một tự đẳng cấu $i$ của $\mathbb{P}$ sao cho $i(p)$ và $q$ tương thích.
:::

Có từ “yếu” vì ta không đòi hỏi $i(p) = q$. Đòi hỏi như vậy là quá nhiều: không có tự đẳng cấu nào gửi $\mathbb{1}$ đến một điều kiện khác.

::: proposition prop:fpos-cohen-homogeneous (Các hàm bộ phận tạo thành poset thuần nhất)
Cho $I$ và $J \ne \emptyset$ là các tập, và cho $\kappa$ là một bản số vô hạn. Khi đó $\operatorname{Fn}(I, J, \kappa)$ là thuần nhất yếu. Nếu $I$, $J$ và $\kappa$ thuộc $M$ và $\kappa$ là một bản số vô hạn trong $M$, thì có thể tìm được các tự đẳng cấu cho $\operatorname{Fn}(I, J, \kappa)^M$ ngay trong $M$.
:::

::: proof
Cho $p$ và $q$ là hai điều kiện. Với $x \in \operatorname{dom}(p) \cap \operatorname{dom}(q)$, đặt $\pi_x: J \to J$ là ánh xạ đổi chỗ $p(x)$ và $q(x)$ và giữ nguyên mọi giá trị khác. Với các $x \in I$ còn lại, đặt $\pi_x$ là ánh xạ đồng nhất. Với một điều kiện $r$, đặt $i(r)$ là hàm có cùng miền xác định và với $i(r)(x) = \pi_x(r(x))$. Khi đó $i(r)$ là một điều kiện, vì nó có cùng số phần tử với $r$. Ánh xạ $i$ giữ $\supseteq$ và $\emptyset$, và $i(i(r)) = r$, vì $\pi_x \circ \pi_x$ là ánh xạ đồng nhất. Vậy $i$ là một tự đẳng cấu. Tại mỗi vị trí chung $x$ của $p$ và $q$, ta có $i(p)(x) = \pi_x(p(x)) = q(x)$. Vậy $i(p)$ và $q$ tương thích.

Khẳng định thứ nhất là một định lý của ZFC, nên nó đúng trong $M$. Đây chính là khẳng định thứ hai. Công thức của $i$ chỉ dùng $p$, $q$, $I$ và $J$.
:::

## Tính đối xứng cho ta điều gì

::: proposition prop:fpos-invariant (Các tập điều kiện bất biến)
Cho $\mathbb{P}$ là một poset thuần nhất yếu, và cho $U \subseteq \mathbb{P}$ là một tập mở khác rỗng sao cho $i[U] = U$ với mỗi tự đẳng cấu $i$ của $\mathbb{P}$. Khi đó $U$ trù mật.
:::

::: proof
Lấy $p \in U$, và cho $q \in \mathbb{P}$. Có một tự đẳng cấu $i$ sao cho $i(p)$ và $q$ có một mở rộng chung $r$. Ta có $i(p) \in U$, và $U$ mở, nên $r \in U$ và $r \le q$.
:::

Cho $\sigma$ là một phát biểu về đối tượng generic mà không nhắc đến điều kiện đặc biệt nào, và đặt $U$ là tập các điều kiện bảo đảm $\sigma$. Các tự đẳng cấu không làm thay đổi $U$. Vậy nếu có một điều kiện bảo đảm $\sigma$ thì $U$ trù mật, mỗi bộ lọc generic gặp $U$, và $\sigma$ đúng với *mọi* bộ lọc generic. Chương 5 làm cho từ “bảo đảm” trở nên chính xác, và Chương 6 dùng lập luận này.

Một tự đẳng cấu $i \in M$ là một phép nhúng trù mật từ $\mathbb{P}$ vào $\mathbb{P}$. Vậy nếu $G$ generic trên $M$ thì $i[G]$ cũng generic trên $M$ (@lem:fpos-dense-embedding). Ví dụ, cho $s: \omega \to 2$ thuộc $M$, và đổi chỗ 0 và 1 tại mỗi vị trí $k$ với $s(k) = 1$. Nếu $g$ là hàm của một bộ lọc generic thì hàm $g'$ với $g'(k) = g(k) + s(k) \bmod 2$ cũng vậy. Nói riêng, bạn có thể thay đổi hữu hạn giá trị của một số thực generic, và số thực đó vẫn generic.

::: example ex:fpos-not-homogeneous (Một poset có hai phía khác nhau)
Đặt $\mathbb{P} = \{\mathbb{1}, a, b, a_1, a_2\}$ với $a_1, a_2 < a$, trong đó $a \perp b$ và $a_1 \perp a_2$. Một tự đẳng cấu phải gửi $a$ đến $a$, vì chỉ có $a$ và $\mathbb{1}$ có hai mở rộng không tương thích. Vậy $i(a) = a$ không tương thích với $b$ với mỗi tự đẳng cấu $i$, và $\mathbb{P}$ không thuần nhất yếu. Tập $\{a, a_1, a_2\}$ là mở và bất biến, nhưng không trù mật. Có những bộ lọc generic chứa $a$, và có một bộ lọc generic chứa $b$.
:::

::: pitfall
Tính thuần nhất yếu không nói rằng mọi bộ lọc generic đều bằng nhau, hay rằng mọi bộ lọc đó cho cùng một giá trị $g(0)$. Phát biểu “$g(0) = 1$” nhắc đến vị trí đặc biệt 0 và giá trị 1. Một tự đẳng cấu có thể thay đổi phát biểu này.
:::

::: check chk:fpos-homogeneous
1. Đặt $p = \{(0, 1), (1, 1), (4, 0)\}$ và $q = \{(1, 0), (4, 0), (5, 1)\}$. Hãy mô tả tự đẳng cấu trong chứng minh, và cho $i(p)$ và $i(q)$.
2. Poset $\{\mathbb{1}, a, b\}$ với $a \perp b$ có thuần nhất yếu không?
3. Trong các tập sau, tập nào bất biến dưới mọi tự đẳng cấu của $\operatorname{Fn}(\omega, 2)$: $\{p : |p| \ge 3\}$, $\{p : 0 \in \operatorname{dom}(p)\}$?
:::
