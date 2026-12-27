---
title: Quy nạp siêu hạn
source: content/F3-set-theory/04-transfinite-recursion/01-tfr-induction.md
source_hash: "0c8f870b"
translator: agent
reviewed_by: ""
---

Quy nạp mạnh trên $\mathbb{N}$ (@thm:strong-induction) nói rằng: nếu một tính chất đúng với $n$ mỗi khi nó đúng với mọi số nhỏ hơn $n$, thì nó đúng với mọi $n$. Chứng minh chỉ dùng điều sau: mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất. Mọi thứ tự tốt đều có tính chất này, nên cùng chứng minh đó đúng trên mọi thứ tự tốt, và trên lớp mọi số thứ tự.

## Quy nạp trên một thứ tự tốt

Với một thứ tự tốt $(W, <)$ và $a \in W$, đoạn $W_a = \{x \in W : x < a\}$ là tập các điểm nằm dưới $a$, như trong @def:wo-initial-segment.

::: theorem thm:tfr-induction (Quy nạp siêu hạn)
1. Cho $(W, <)$ là một thứ tự tốt và $A \subseteq W$. Giả sử với mỗi $a \in W$, nếu $W_a \subseteq A$ thì $a \in A$. Khi đó $A = W$.
2. Cho $\varphi(x)$ là một công thức. Giả sử với mỗi số thứ tự $\alpha$, nếu $\varphi(\beta)$ đúng với mọi $\beta < \alpha$, thì $\varphi(\alpha)$ đúng. Khi đó $\varphi(\alpha)$ đúng với mọi số thứ tự $\alpha$.
:::

::: proof
1. Giả sử $A \ne W$. Khi đó $W \setminus A$ là một tập con khác rỗng của $W$, nên nó có một phần tử nhỏ nhất $a$. Mỗi $x < a$ thuộc $A$, vì $a$ nhỏ nhất, nên $W_a \subseteq A$. Giả thiết cho $a \in A$, mâu thuẫn.
2. Giả sử $\varphi(\gamma)$ sai với một số thứ tự $\gamma$ nào đó. Theo tiên đề tách, $S = \{\beta \in \gamma + 1 : \neg \varphi(\beta)\}$ là một tập. Đây là một tập khác rỗng các số thứ tự, vì $\gamma \in S$, nên nó có một phần tử nhỏ nhất $\alpha$ theo @prop:wo-sup. Mỗi $\beta < \alpha$ thuộc $\gamma + 1$ và không thuộc $S$, nên $\varphi(\beta)$ đúng. Giả thiết cho $\varphi(\alpha)$, mâu thuẫn.
:::

::: lean thm:tfr-induction
:::

Nguyên lý của định lý này là **quy nạp siêu hạn**. Giả thiết là bước quy nạp, và không có bước cơ sở riêng. Với điểm nhỏ nhất $a$ của $W$, đoạn $W_a$ rỗng, nên bước cho $a$ đòi bạn chứng minh $a \in A$ mà không có gì trợ giúp.

Phần 2 là một mệnh đề về lớp mọi số thứ tự, mà lớp này không là một tập (@thm:wo-burali-forti). Vì vậy nó là một sơ đồ: mỗi công thức $\varphi$ cho một định lý. Chứng minh chuyển sang tập $\gamma + 1$ để tìm một phản ví dụ nhỏ nhất, vì lớp mọi phản ví dụ chưa chắc là một tập.

## Ba trường hợp

Trong thực hành, bước cho $\alpha$ tách thành ba trường hợp, vì mỗi số thứ tự là $0$, một số thứ tự kế tiếp hoặc một số thứ tự giới hạn (@prop:wo-three-kinds).

::: proposition prop:tfr-induction-three (Quy nạp với ba trường hợp)
Cho $\varphi(x)$ là một công thức. Giả sử

1. $\varphi(0)$ đúng;
2. với mỗi số thứ tự $\alpha$, $\varphi(\alpha)$ kéo theo $\varphi(\alpha + 1)$;
3. với mỗi số thứ tự giới hạn $\lambda$, nếu $\varphi(\beta)$ đúng với mọi $\beta < \lambda$, thì $\varphi(\lambda)$ đúng.

Khi đó $\varphi(\alpha)$ đúng với mọi số thứ tự $\alpha$.
:::

::: proof
Ta kiểm tra giả thiết của @thm:tfr-induction. Cho $\alpha$ là một số thứ tự sao cho $\varphi(\beta)$ đúng với mọi $\beta < \alpha$. Nếu $\alpha = 0$, thì $\varphi(\alpha)$ đúng theo 1. Nếu $\alpha = \beta + 1$, thì $\beta < \alpha$, nên $\varphi(\beta)$ đúng, và 2 cho $\varphi(\alpha)$. Nếu $\alpha$ là một số thứ tự giới hạn, 3 cho $\varphi(\alpha)$.
:::

::: lean prop:tfr-induction-three
:::

::: example ex:tfr-increasing (Ánh xạ tăng thì đi lên)
Cho $f$ là một hàm lớp từ các số thứ tự vào các số thứ tự, tăng ngặt: $\alpha < \beta$ kéo theo $f(\alpha) < f(\beta)$. Khi đó $\alpha \le f(\alpha)$ với mọi số thứ tự $\alpha$. Ta chứng minh điều này bằng @thm:tfr-induction. Giả sử $\beta \le f(\beta)$ với mọi $\beta < \alpha$. Với $\beta < \alpha$ ta được $\beta \le f(\beta) < f(\alpha)$. Vậy mỗi phần tử của $\alpha$ nằm dưới $f(\alpha)$, tức là $\alpha \subseteq f(\alpha)$, và $\alpha \le f(\alpha)$. Đây là @lem:wo-increasing cho lớp mọi số thứ tự, và Mục 4.5 sẽ dùng nó.
:::

::: pitfall
Đừng quên trường hợp giới hạn. Cho $\varphi(\alpha)$ nói rằng $\alpha$ hữu hạn. Khi đó $\varphi(0)$ đúng, và $\varphi(\alpha)$ kéo theo $\varphi(\alpha + 1)$. Nhưng $\varphi(\omega)$ sai. Trường hợp 1 và 2 đi đến mọi số tự nhiên, và chỉ trường hợp 3 mới mang một mệnh đề vượt qua $\omega$.
:::

## Quy nạp cần một thứ tự tốt

Chứng minh phần 1 dùng một sự kiện: mỗi tập con khác rỗng của $W$ có một phần tử nhỏ nhất. Không có nó thì nguyên lý sai. Trên $\mathbb{Z}$ với thứ tự thông thường, lấy $A = \emptyset$. Với mỗi $a \in \mathbb{Z}$, tập các số nguyên nhỏ hơn $a$ không là tập con của $A$, nên giả thiết đúng với mọi $a$. Nhưng $A \ne \mathbb{Z}$. Mục sau cho thấy không cần một thứ tự tuyến tính: chỉ cần mỗi tập con khác rỗng có một phần tử tối tiểu.

::: check chk:tfr-induction
1. Cho $W = \omega + 1$. Những phần tử $a$ nào của $W$ có $W_a = \emptyset$? Những phần tử nào có $W_a = \omega$?
2. Cho $F$ là một hàm lớp trên các số thứ tự với $F(\alpha) = \bigcup \{F(\beta) + 1 : \beta < \alpha\}$. Chứng minh bằng quy nạp rằng $F(\alpha) = \alpha$.
3. Chứng minh phần 2 của @thm:tfr-induction dùng tiên đề tách ở đâu? Vì sao nó không lấy lớp mọi phản ví dụ?
:::
