---
title: Đơn ánh, toàn ánh và song ánh
source: content/F1-proofs/05-functions/04-injective-surjective.md
source_hash: "75f80540"
translator: agent
reviewed_by: ""
---

Trong một lớp có 30 học sinh, mỗi học sinh có một chỗ ngồi. Có hai học sinh nào ngồi chung một chỗ không? Chỗ ngồi nào cũng có người ngồi chứ? Câu hỏi thứ nhất hỏi hàm “học sinh tới chỗ ngồi” có phải là đơn ánh không, và câu hỏi thứ hai hỏi nó có phải là toàn ánh không. Mục này định nghĩa hai tính chất đó, chỉ ra cách chứng minh chúng, và chứng minh rằng phép hợp hàm giữ chúng.

## Đơn ánh

::: definition def:injective (Đơn ánh)
Một hàm $f \colon A \to B$ là một **đơn ánh** nếu các phần tử khác nhau của $A$ có giá trị khác nhau: với mọi $a, a' \in A$,
$$ f(a) = f(a') \implies a = a' . $$
Ta cũng nói $f$ là một hàm đơn ánh, hay một hàm một đối một.
:::

::: lean def:injective
:::

Định nghĩa dùng mệnh đề phản đảo của “nếu $a \neq a'$ thì $f(a) \neq f(a')$”. Theo Chương 3, hai dạng này nói cùng một điều, nhưng dạng với các đẳng thức dễ dùng hơn. Nó cho ta một khuôn mẫu chứng minh.

- Để chứng minh $f$ là đơn ánh: lấy $a, a' \in A$ với $f(a) = f(a')$, rồi suy ra $a = a'$.
- Để chứng minh $f$ không phải là đơn ánh: tìm hai phần tử $a \neq a'$ với $f(a) = f(a')$.

Trong một sơ đồ mũi tên, $f$ là đơn ánh khi không phần tử nào của $B$ nhận hai mũi tên.

::: example ex:fun-injective-linear (Một hàm bậc nhất là đơn ánh)
Cho $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 3x + 2$. Lấy $x, x' \in \mathbb{R}$ với $f(x) = f(x')$. Khi đó $3x + 2 = 3x' + 2$, nên $3x = 3x'$, nên $x = x'$. Do đó $f$ là đơn ánh.
:::

::: example ex:fun-square-not-injective (Phép bình phương không là đơn ánh trên tập số thực)
Cho $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = x^2$. Khi đó $g(-1) = g(1) = 1$ và $-1 \neq 1$, nên $g$ không phải là đơn ánh. Nhưng hàm $h \colon [0, \infty) \to \mathbb{R}$, $h(x) = x^2$, là đơn ánh. Nếu $x, x' \geq 0$ và $x^2 = x'^2$, thì $0 = x^2 - x'^2 = (x - x')(x + x')$. Vậy $x = x'$ hoặc $x + x' = 0$, và trong trường hợp sau $x = x' = 0$, vì cả hai số đều không nhỏ hơn 0.
:::

Ví dụ thứ hai cho thấy tập xác định là quan trọng. Cùng một công thức cho một đơn ánh trên một tập xác định nhỏ hơn.

## Toàn ánh

::: definition def:surjective (Toàn ánh)
Một hàm $f \colon A \to B$ là một **toàn ánh** nếu mỗi phần tử của $B$ là một giá trị của $f$: với mỗi $b \in B$ có một $a \in A$ với $f(a) = b$. Nói cách khác, tập giá trị $f(A)$ là toàn bộ $B$. Ta cũng nói $f$ là một hàm toàn ánh, hay một hàm từ $A$ lên $B$.
:::

::: lean def:surjective
:::

Phát biểu này có dạng “với mọi $b$ tồn tại $a$”, và Chương 2 cho bạn biết cách chứng minh một phát biểu như vậy.

- Để chứng minh $f$ là toàn ánh: lấy một $b \in B$ tùy ý, rồi tìm một $a \in A$ với $f(a) = b$. Thường thì bạn tìm $a$ bằng cách giải phương trình $f(a) = b$ theo ẩn $a$, rồi kiểm tra rằng $a$ này nằm trong $A$ và thỏa mãn.
- Để chứng minh $f$ không phải là toàn ánh: tìm một $b \in B$ sao cho $f(a) \neq b$ với mọi $a \in A$.

Trong một sơ đồ mũi tên, $f$ là toàn ánh khi mỗi phần tử của $B$ nhận ít nhất một mũi tên.

::: example ex:fun-surjective-linear (Giải để tìm đầu vào)
Lại cho $f(x) = 3x + 2$ trên $\mathbb{R}$, và lấy $y \in \mathbb{R}$. Ta cần $x$ với $3x + 2 = y$. Giải ra ta được $x = \tfrac{y - 2}{3}$. Đây là một số thực, và $f(\tfrac{y - 2}{3}) = (y - 2) + 2 = y$. Vậy $f$ là toàn ánh.
:::

::: example ex:fun-integers-maps (Hai ánh xạ trên tập số nguyên)
1. $d \colon \mathbb{Z} \to \mathbb{Z}$, $d(n) = 2n$, là đơn ánh, vì $2n = 2n'$ cho $n = n'$. Nó không phải là toàn ánh, vì tập giá trị của nó là tập các số nguyên chẵn và không chứa $1$.
2. $q \colon \mathbb{Z} \to \mathbb{Z}$, $q(n) = \lfloor n / 2 \rfloor$, trong đó $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$. Nó là toàn ánh, vì $q(2m) = m$ với mỗi $m \in \mathbb{Z}$. Nó không phải là đơn ánh, vì $q(0) = q(1) = 0$.
:::

## Song ánh

::: definition def:bijective (Song ánh)
Một hàm là một **song ánh** nếu nó vừa là đơn ánh vừa là toàn ánh. Ta cũng nói hàm đó là một hàm song ánh, hay một tương ứng một đối một.
:::

::: lean def:bijective
:::

Một song ánh $f \colon A \to B$ ghép cặp các phần tử của $A$ với các phần tử của $B$: mỗi phần tử của $B$ nhận đúng một mũi tên. Hàm $f(x) = 3x + 2$ trên $\mathbb{R}$ là một song ánh, theo @ex:fun-injective-linear và @ex:fun-surjective-linear. @fig:injective-surjective vẽ bốn trường hợp có thể xảy ra.

::: figure fig:injective-surjective {fig=f1-injective-surjective width=1.0}
Bốn hàm. (a) Đơn ánh: không phần tử nào bên phải nhận hai mũi tên, nhưng $b$ không nhận mũi tên nào. (b) Toàn ánh: mỗi phần tử bên phải nhận một mũi tên, và $b$ nhận hai. (c) Song ánh: mỗi phần tử bên phải nhận đúng một mũi tên. (d) Không là đơn ánh, cũng không là toàn ánh.
:::

::: pitfall pit:fun-domain-codomain-matter
Câu hỏi “$x \mapsto x^2$ có phải là đơn ánh không?” chưa có câu trả lời khi bạn chưa cố định tập xác định và tập đích. Từ $\mathbb{R}$ tới $\mathbb{R}$, quy tắc này không là đơn ánh, cũng không là toàn ánh. Từ $[0, \infty)$ tới $\mathbb{R}$, nó là đơn ánh nhưng không là toàn ánh. Từ $\mathbb{R}$ tới $[0, \infty)$, nó là toàn ánh nhưng không là đơn ánh. Từ $[0, \infty)$ tới $[0, \infty)$, nó là song ánh.
:::

Với các tập hữu hạn, hai tính chất này cho ta biết điều gì đó về số phần tử. Nếu $f \colon A \to B$ là đơn ánh, thì giá trị của các phần tử của $A$ đều khác nhau, nên $B$ có ít nhất $\lvert A \rvert$ phần tử. Nếu $f$ là toàn ánh, thì mỗi phần tử của $B$ là giá trị của một phần tử nào đó của $A$, nên $A$ có ít nhất $\lvert B \rvert$ phần tử. Do đó giữa hai tập hữu hạn chỉ có song ánh khi chúng có cùng số phần tử. Phát biểu theo chiều ngược lại, đây là nguyên lý chuồng bồ câu: nếu $\lvert A \rvert > \lvert B \rvert$, thì không có hàm nào từ $A$ tới $B$ là đơn ánh. Chương 10 mở rộng việc so sánh số phần tử sang các tập vô hạn, với công cụ là song ánh.

## Phép hợp hàm giữ các tính chất

::: proposition prop:comp-injective (Hợp của các đơn ánh là đơn ánh)
Nếu $f \colon A \to B$ và $g \colon B \to C$ là đơn ánh, thì $g \circ f$ là đơn ánh.
:::

::: proof
Lấy $a, a' \in A$ với $(g \circ f)(a) = (g \circ f)(a')$, tức là $g(f(a)) = g(f(a'))$. Vì $g$ là đơn ánh, $f(a) = f(a')$. Vì $f$ là đơn ánh, $a = a'$.
:::

::: lean prop:comp-injective
:::

::: proposition prop:comp-surjective (Hợp của các toàn ánh là toàn ánh)
Nếu $f \colon A \to B$ và $g \colon B \to C$ là toàn ánh, thì $g \circ f$ là toàn ánh.
:::

::: proof
Lấy $c \in C$. Vì $g$ là toàn ánh, có một $b \in B$ với $g(b) = c$. Vì $f$ là toàn ánh, có một $a \in A$ với $f(a) = b$. Khi đó $(g \circ f)(a) = g(f(a)) = g(b) = c$.
:::

::: lean prop:comp-surjective
:::

Hai chứng minh đi theo hai hướng ngược nhau. Chứng minh cho đơn ánh bắt đầu ở $C$ và lùi về $A$, dùng $g$ trước. Chứng minh cho toàn ánh cũng bắt đầu ở $C$, rồi chọn một phần tử của $B$, sau đó một phần tử của $A$. Gộp lại, hai mệnh đề cho ta kết quả với song ánh.

::: corollary cor:fun-comp-bijective (Hợp của các song ánh là song ánh)
Nếu $f \colon A \to B$ và $g \colon B \to C$ là song ánh, thì $g \circ f$ là song ánh.
:::

::: proof
Theo @prop:comp-injective, hàm hợp là đơn ánh, và theo @prop:comp-surjective, nó là toàn ánh.
:::

::: lean cor:fun-comp-bijective
:::

::: check chk:fun-inj-surj
1. Xét xem $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$, có phải là đơn ánh không và có phải là toàn ánh không. Dùng sự kiện mỗi số thực có một căn bậc ba thực.
2. Xét câu hỏi tương tự với $g \colon \mathbb{N} \to \mathbb{N}$, $g(n) = n + 1$.
3. Có đơn ánh nào từ $\{1, 2, 3\}$ tới $\{a, b\}$ không? Có toàn ánh nào không?
:::
