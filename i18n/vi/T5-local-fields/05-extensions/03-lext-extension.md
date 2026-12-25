---
title: "Thác triển giá trị tuyệt đối"
source: content/T5-local-fields/05-extensions/03-lext-extension.md
source_hash: "6ecc57fb"
translator: agent
reviewed_by: ""
---

Bây giờ ta xây dựng giá trị tuyệt đối trên trường mở rộng. Trường hợp của một trường đầy đủ Archimedes rất ngắn. Theo @thm:labs-archimedean, trường đó là $\mathbb{R}$ hoặc $\mathbb{C}$ với một lũy thừa của giá trị tuyệt đối thông thường. Mở rộng hữu hạn thực sự duy nhất là $\mathbb{C}$ trên $\mathbb{R}$, và $\lvert z \rvert = \lvert z\bar z \rvert^{1/2} = \lvert N_{\mathbb{C}/\mathbb{R}}(z) \rvert^{1/2}$. Vậy công thức đúng trong trường hợp này. Trong phần còn lại của mục, các giá trị tuyệt đối là phi Archimedes.

Ta cần chuẩn của một phần tử không sinh ra $L$. Cho $a \in L$ có đa thức tối tiểu $f(x) = x^m + \dots + a_1x + a_0$ trên $K$, và đặt $n = [L : K]$. Xem như một không gian vectơ trên $K(a)$, trường $L$ là tổng của $n/m$ bản sao của $K(a)$. Vậy phép nhân với $a$ trên $L$ có định thức
$$ N_{L/K}(a) = \bigl( (-1)^ma_0 \bigr)^{n/m} , $$ {#eq:lext-norm-power}
theo phần 4 của @prop:fext-norm-multiplicative.

::: theorem thm:lext-extension (Thác triển một giá trị tuyệt đối)
Cho $K$ là một trường đầy đủ với một giá trị tuyệt đối phi Archimedes, và cho $L$ là một mở rộng của $K$ có bậc hữu hạn $n$. Khi đó
$$ \lvert a \rvert = \lvert N_{L/K}(a) \rvert^{1/n} , \qquad a \in L , $$ {#eq:lext-extension}
là giá trị tuyệt đối duy nhất trên $L$ thác triển giá trị tuyệt đối của $K$. Nó là phi Archimedes, và $L$ đầy đủ. Vành định giá $\mathcal{O}_L$ là [[integral-closure|bao đóng nguyên]] của $\mathcal{O}_K$ trong $L$.
:::

::: proof
**Kế hoạch.** Tính duy nhất và tính đầy đủ là @cor:lext-unique. Để chứng minh sự tồn tại, ta chứng tỏ rằng các phần tử có $\lvert a \rvert \leq 1$ chính là các phần tử nguyên. Chúng tạo thành một vành, và từ đó ta được bất đẳng thức tam giác.

**Các phần tử nguyên.** Gọi $B$ là bao đóng nguyên của $\mathcal{O}_K$ trong $L$. Ta khẳng định rằng với $a \in L$,
$$ a \in B \iff N_{L/K}(a) \in \mathcal{O}_K . $$ {#eq:lext-integral}
Gọi $f(x)$ là đa thức tối tiểu của $a$, với hạng tử tự do $a_0$. Theo @eq:lext-norm-power, chuẩn của $a$ thuộc $\mathcal{O}_K$ khi và chỉ khi $a_0$ thuộc $\mathcal{O}_K$. Nếu $a \in B$ thì $f(x) \in \mathcal{O}_K[x]$ theo @lem:intx-minpoly, vì một vành định giá là đóng nguyên. Vậy $a_0 \in \mathcal{O}_K$. Ngược lại, giả sử $a_0 \in \mathcal{O}_K$. Đa thức $f(x)$ bất khả quy và có hệ số cao nhất 1, nên $f(x) \in \mathcal{O}_K[x]$ theo phần 2 của @cor:lhen-ends. Đây là bước cần một trường đầy đủ. Do đó $a \in B$.

**Giá trị tuyệt đối.** Hàm @eq:lext-extension có tính nhân, chỉ bằng $0$ tại $0$, và với $c \in K$ nó cho $\lvert c^n \rvert^{1/n} = \lvert c \rvert$. Cho $a, b \in L$ với $\lvert a \rvert \leq \lvert b \rvert$ và $b \neq 0$. Khi đó $\lvert a/b \rvert \leq 1$, nên $a/b \in B$ theo @eq:lext-integral. Tập $B$ là một vành, nên $1 + a/b \in B$, và $\lvert 1 + a/b \rvert \leq 1$. Nhân với $\lvert b \rvert$, ta được $\lvert a + b \rvert \leq \lvert b \rvert = \max(\lvert a \rvert, \lvert b \rvert)$. Lại theo @eq:lext-integral, ta có $\mathcal{O}_L = B$.
:::

::: lean thm:lext-extension
:::

Giá trị tuyệt đối không phụ thuộc vào trường $L$ mà ta dùng để tính nó. Nếu $a$ có đa thức tối tiểu $x^m + \dots + a_0$ trên $K$ thì
$$ \lvert a \rvert = \lvert a_0 \rvert^{1/m} , \qquad v(a) = \tfrac1m v(a_0) . $$ {#eq:lext-from-minpoly}
Điều này cũng suy ra từ @eq:lext-norm-power. Vậy giá trị tuyệt đối thác triển lên mọi mở rộng đại số, hữu hạn hay vô hạn.

::: corollary cor:lext-conjugates (Bao đóng đại số)
Cho $K$ là một trường đầy đủ phi Archimedes, và cho $\bar K$ là một [[algebraic-closure|bao đóng đại số]] của $K$.

1. Có đúng một giá trị tuyệt đối trên $\bar K$ thác triển giá trị tuyệt đối của $K$.
2. Cho $M$ và $M'$ là các trường nằm giữa $K$ và $\bar K$, và cho $\sigma \colon M \to M'$ là một đồng cấu có hạn chế lên $K$ là ánh xạ đồng nhất. Khi đó $\lvert \sigma(x) \rvert = \lvert x \rvert$ với mọi $x \in M$. Nói riêng, các phần tử liên hợp trên $K$ có cùng giá trị tuyệt đối.
3. Nếu định giá của $K$ là rời rạc và $v = v_K$ trên $K$ thì $v(\bar K^\times) = \mathbb{Q}$.
:::

::: proof
1. Hai phần tử bất kỳ của $\bar K$ nằm trong một mở rộng hữu hạn của $K$, nên @eq:lext-from-minpoly xác định một giá trị tuyệt đối trên $\bar K$. Nó là duy nhất, vì nó là duy nhất trên mỗi mở rộng hữu hạn.
2. Các phần tử $x$ và $\sigma(x)$ có cùng đa thức tối tiểu trên $K$.
3. Theo @eq:lext-from-minpoly, các giá trị là số hữu tỉ. Một nghiệm của $x^m = \pi$ có định giá $\frac1m$, nên mọi số hữu tỉ đều xuất hiện.
:::

::: lean cor:lext-conjugates
:::

::: example ex:lext-sizes (Bốn độ lớn)
1. Trên $\mathbb{Q}_2$, phần tử $6 + \sqrt2$ có chuẩn $34$. Vậy $\lvert 6 + \sqrt2 \rvert = \lvert 34 \rvert^{1/2} = 2^{-1/2}$.
2. Cho $\zeta$ là một căn của đơn vị có cấp $3$ trong $\bar{\mathbb{Q}}_3$, và đặt $a = \zeta - 1$. Khi đó $a$ là một nghiệm của $(x + 1)^2 + (x + 1) + 1 = x^2 + 3x + 3$. Đa thức này bất khả quy trên $\mathbb{Q}_3$, vì biệt thức $-3$ của nó có định giá lẻ và không phải là một bình phương. Vậy $\lvert \zeta - 1 \rvert = 3^{-1/2}$.
3. Cho $a \in \bar{\mathbb{Q}}_2$ là một nghiệm của $x^2 - x + 8$. Đa thức này khả quy trên $\mathbb{Q}_2$: nó là $x(x - 1)$ modulo $2$, và bổ đề Hensel cho ta hai nghiệm trong $\mathbb{Z}_2$. Tích của chúng là $8$ và tổng của chúng là $1$, nên một nghiệm có độ lớn $\frac18$ và nghiệm kia có độ lớn $1$. Công thức @eq:lext-from-minpoly không dùng được cho đa thức này.
:::

::: pitfall pit:lext-minimal (Trước hết hãy kiểm tra tính bất khả quy)
Ví dụ cuối cho thấy lỗi thường gặp. Hạng tử tự do chỉ cho ta độ lớn của một nghiệm khi đa thức bất khả quy trên $K$. Với một đa thức khả quy, nó chỉ cho tích của các độ lớn của tất cả các nghiệm. @sec:lext-newton-polygon trình bày cách tìm độ lớn của mọi nghiệm mà không cần phân tích đa thức.
:::

::: check chk:lext-extension
1. Tính $\lvert 2 + i \rvert$ trong $\mathbb{Q}_5(i)$. Vì sao chuẩn $5$ của $2 + i$ trên $\mathbb{Q}$ không quyết định câu trả lời?
2. Giả thiết nào của định lý không được thỏa mãn đối với $\mathbb{Q}(\sqrt2)$ và giá trị tuyệt đối $7$-adic, và bước nào của chứng minh không còn đúng?
3. Cho $K$ là một trường đầy đủ phi Archimedes, và cho $a \in \bar K$ với $\lvert a \rvert < 1$. Hãy chứng tỏ rằng mọi hệ số của đa thức tối tiểu của $a$, trừ hệ số cao nhất, đều thuộc $\mathfrak{m}_K$.
:::
