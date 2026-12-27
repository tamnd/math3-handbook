---
title: "Bài tập"
source: content/F13-proof-theory/08-fragments/exercises.md
source_hash: "9716b91d"
translator: agent
reviewed_by: ""
---

::: exercise exr:frag-six-classes {level=1}
Cho $\theta$ và $\eta$ là các công thức bị chặn. Với mỗi công thức sau, tìm các lớp $\Sigma_s$ và $\Pi_p$ nhỏ nhất mà các quy tắc của @sec:frag-principles cho ta. Bạn cần phép thu thập ở đâu?

1. Công thức $\exists y \, ( y \cdot y = x )$
2. Công thức $\forall y \, \exists z \, ( y < z \wedge \theta )$
3. Công thức $\neg \forall y \, \exists z \, \theta$
4. Công thức $\exists y \, \theta \rightarrow \exists z \, \eta$
5. Công thức $\exists x < a \; \forall y \, \theta$
6. Công thức $\forall x < a \; \forall y \, \theta$
:::

::: exercise exr:frag-zero-plus {level=1}
Suy ra $0 + x = x$ rồi $S(y) + x = S(y + x)$ từ $x + 0 = x$ và $x + S(y) = S(x + y)$. Chỉ dùng phép quy nạp cho các đẳng thức, và nêu tên biến quy nạp.
:::

::: exercise exr:frag-power-three {level=1}
Viết ra một công thức $\Sigma_1$ của $\mathcal{L}_A$ cho “$y$ là lũy thừa bậc $x$ của 3”. Kiểm tra rằng $c = 484$ và $d = 6$ là các nhân chứng cho $x = 2$ và $y = 9$.
:::

::: exercise exr:frag-omega-three {level=1}
Lý thuyết $\mathsf{I}\Sigma_n$ đầu tiên chứng minh rằng $F_{\omega \cdot 3}$ toàn phần là lý thuyết nào? Trả lời cùng câu hỏi ấy cho $F_7$, $F_{\omega^5 + 7}$ và $F_{\omega^{\omega^\omega}}$.
:::

::: exercise exr:frag-least-pi {level=2}
Cho $\theta(x, z)$ là một công thức bị chặn, và cho $A(x)$ là $\forall z \, \theta(x, z)$. Giả sử $A(a)$ đúng và không có số $x$ nhỏ nhất với $A(x)$. Suy ra một mâu thuẫn trong $\mathsf{I}\Sigma_1$ từ một phép quy nạp cho công thức $\exists w \, \forall y < x \, \exists z \le w \, \neg \theta(y, z)$. Không dùng phép thu thập.
:::

::: exercise exr:frag-two-bounds {level=2}
Cho $\theta$ là một công thức bị chặn.

1. Chỉ ra rằng $\forall x \le a \, \exists u \le b \, \exists y \, \theta(x, u, y)$ là $\Sigma_1$ trong $\mathsf{B}\Sigma_1$. Viết ra công thức ấy.
2. Cho $a = 3$, $b = 2$, và cho $\theta$ là $y + u = x \cdot x$. Tìm số $w$ nhỏ nhất sao cho với mỗi $x$ có một nhân chứng $y \le w$.
:::

::: exercise exr:frag-pigeonhole-map {level=2}
Cho $\theta(x, y)$ là một công thức $\Sigma_1$. Giả sử với mỗi $x \le a$ có đúng một $y$ với $\theta(x, y)$, và $y$ này nhỏ hơn $a$. Chỉ ra trong $\mathsf{I}\Sigma_1$ rằng có hai số khác nhau $x, x' \le a$ có cùng một $y$. *Gợi ý.* Mã hóa ánh xạ bằng @lem:frag-coding. Sau đó dùng quy nạp $\Pi_1$ theo $m$ cho “không mã nào cho ta một đơn ánh từ các số cho đến $m$ vào các số nhỏ hơn $m$”.
:::

::: exercise exr:frag-power-total {level=2}
Cho $P$ như trong @eq:frag-power.

1. Chỉ ra trong $\mathsf{I}\Sigma_1$ rằng $\forall x \, \exists y \, P(x, y)$. Viết bước quy nạp với các mã: @lem:frag-coding mã hóa dãy nào?
2. Đặt $T(0) = 1$ và $T(S(x)) = 2^{T(x)}$. Hàm $T$ có toàn phần chứng minh được trong $\mathsf{I}\Sigma_1$ không? Phép quy nạp là cho công thức nào?
:::

::: exercise exr:frag-power-parity {level=2}
Cho $E(x)$ là công thức “$2^x$ có số dư 1 khi chia cho 3”, với $P$ của @eq:frag-power. Chỉ ra rằng $E$ là $\Delta_1$ trong $\mathsf{I}\Sigma_1$. Sau đó chỉ ra trong $\mathsf{I}\Sigma_1$ rằng $E(x)$ đúng khi và chỉ khi $x$ chẵn.
:::

::: exercise exr:frag-one-cut {level=2}
Cho hai dãy suy diễn.
$$ \exists v \, ( v + v = x ), \; \exists u \, ( S(u + u) = x ) \qquad \text{và} \qquad \forall v \, \neg ( v + v = x ), \; \exists w \, ( w + w = x \cdot S(x) ) $$
Tìm các hàm nhân chứng cho cả hai. Sau đó tính các hàm $f_u$ và $f_w$ mà @eq:frag-witness-cut cho ta đối với kết luận của phép cắt. Giá trị của chúng với $x = 6$ và $x = 5$ là gì, và những giá trị nào trong đó là nhân chứng?
:::

::: exercise exr:frag-own-consistency {level=2}
Chỉ ra rằng $\mathsf{I}\Sigma_1$ không chứng minh $\mathrm{Con}_{\mathsf{I}\Sigma_1}$. Bạn cần những tính chất nào của $\mathsf{I}\Sigma_1$, và chúng được chứng minh ở đâu? Bước nào trong chứng minh của @thm:frag-consistency thất bại nếu ta thử thực hiện nó trong $\mathsf{I}\Sigma_1$?
:::

::: exercise exr:frag-pa-no-fragment {level=2}
Chỉ ra rằng với mỗi $n$ có một định lý của $\mathsf{PA}$ mà $\mathsf{I}\Sigma_n$ không chứng minh. Định lý ấy có thể có dạng $\forall x \, \theta(x)$ với $\theta$ bị chặn không?
:::

::: exercise exr:frag-boolean-least {level=3}
Cho $n \ge 1$, và cho $B(x)$ được tạo bằng $\neg$, $\wedge$ và $\vee$ từ các công thức $\Sigma_n$ là $A_1(x), \dots, A_k(x)$. Chỉ ra rằng $\mathsf{I}\Sigma_n$ chứng minh nguyên lý số nhỏ nhất cho $B$. Hãy đi theo hai bước.

1. Cho $A$ thuộc $\Sigma_n$. Chỉ ra rằng với mỗi $a$ có một số $s$ sao cho với mọi $x \le a$, chữ số của $s$ ứng với $2^x$ trong cơ số 2 là 1 khi và chỉ khi $A(x)$. *Gợi ý.* Xét các số $s < 2^{a + 1}$ mà mọi chữ số 1 của chúng đứng ở các vị trí $x$ với $A(x)$, và lấy số lớn nhất trong đó.
2. Thay $A_1, \dots, A_k$ bằng các số như vậy.
:::

::: exercise exr:frag-finite-extension {level=3}
Cho $\sigma$ là một câu đúng của $\mathcal{L}_A$. Chỉ ra rằng $\mathsf{PA} + \sigma$ không có danh sách tiên đề hữu hạn nào. *Gợi ý.* Chọn $n$ với $\sigma$ thuộc $\Sigma_n$, và chỉ ra rằng $\mathsf{I}\Sigma_{n + 1} + \sigma$ chứng minh tính phi mâu thuẫn của $\mathsf{I}\Sigma_n + \sigma$.
:::

::: exercise exr:frag-pi-one-gap {level=3}
Tìm một câu $\Pi_1$ mà $\mathsf{I}\Sigma_2$ chứng minh còn $\mathsf{I}\Sigma_1$ thì không. Lý thuyết $\mathsf{B}\Sigma_2$ có chứng minh câu ấy không? Có hàm nào mà tính toàn phần của nó cho thấy được cùng sự khác nhau ấy giữa $\mathsf{I}\Sigma_1$ và $\mathsf{I}\Sigma_2$ không?
:::

::: exercise exr:frag-pra-no-induction {level=4}
Ta chỉ ra rằng $\mathsf{PRA}$ với toàn bộ logic bậc nhất không chứng minh phép quy nạp cho mọi công thức $\Sigma_1$. Cho $N$ là một cấu trúc có một phần tử $a$ lớn hơn mọi số hạng số, sao cho mọi câu của ngôn ngữ của $\mathsf{PRA}$ đúng trong $\mathbb{N}$ cũng đúng trong cấu trúc ấy. Một $N$ như vậy tồn tại theo tính compact. Gọi $M$ là tập mọi $f(a)$, trong đó $f$ là một ký hiệu hàm có một đối số.

1. Chỉ ra rằng $M$ đóng đối với mọi hàm của $N$ và $\mathsf{PRA}$ đúng trong $M$.
2. Cho $f_0, f_1, \dots$ là một danh sách tính được của mọi hàm đệ quy nguyên thủy có một đối số. Cho $T(e, x, w)$ là quan hệ đệ quy nguyên thủy “có một phép tính đầy đủ của $f_e(x)$, cùng với giá trị của nó, có mã nhiều nhất bằng $w$”. Chỉ ra rằng $f_e(x) \le w$ nếu $T(e, x, w)$ đúng, và với mỗi số $e$ cố định có một hàm đệ quy nguyên thủy $t_e$ với $T(e, x, t_e(x))$ cho mọi $x$.
3. Cho $C(k)$ là $\exists w \, \forall e \le k \; T(e, a, w)$. Chỉ ra rằng $C(k)$ đúng trong $M$ nếu $k$ là một số hạng số, và $C(a)$ sai trong $M$.
4. Chỉ ra rằng một trường hợp riêng của quy nạp $\Sigma_1$ sai trong $M$. Vì sao điều này không mâu thuẫn với @thm:frag-parsons?
:::

::: exercise exr:frag-third-program {level=2 compute=true}
Cho $D(x, w)$ nói rằng $w$ là thương của $x$ khi chia cho 3, tức là $3 w \le x < 3 w + 3$. Chứng minh $\forall x \, \exists w \, D(x, w)$ bằng quy nạp. Bước quy nạp có hai trường hợp, nên phép suy dẫn của bạn có một phép cắt trên một công thức không có lượng từ. Tìm bằng tay hàm $g(y, v)$ của bước quy nạp. Sau đó viết phép suy dẫn bằng gói `fragments` và tính các nhân chứng cho $x = 0, \dots, 7$ và $x = 100$.
:::

::: exercise exr:frag-lean-least {level=2 lean=true}
Cho `Γ` là một tập các vị từ trên `ℕ`. Giả sử `Γ` đóng đối với phép phủ định, nếu chứa `P` thì nó cũng chứa vị từ `fun x => ∀ y < x, P y`, và phép quy nạp đúng cho mỗi vị từ thuộc `Γ`. Từ ba giả thiết này, chứng minh trong Lean rằng mỗi `A` thuộc `Γ` mà đúng với một số nào đó thì đúng với một số nhỏ nhất. Giả thiết nào không đúng cho lớp $\Sigma_1$, và @thm:frag-induction-least xử lý điều đó như thế nào?
:::
