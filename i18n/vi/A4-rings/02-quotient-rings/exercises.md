---
title: Bài tập
source: content/A4-rings/02-quotient-rings/exercises.md
source_hash: "6f6d4938"
translator: agent
reviewed_by: ""
---

::: exercise exr:rquo-tables-z2x {level=1}
Cho $R = \mathbb{Z}[x]/(2, x^2)$, và viết $\alpha$ cho lớp của $x$.

1. Chứng minh rằng $R$ có đúng bốn phần tử, $0$, $1$, $\alpha$ và $1 + \alpha$.
2. Viết các bảng của phép cộng và phép nhân.
3. Tìm các phần tử khả nghịch, các ước của không và các phần tử lũy linh của $R$.
4. $R$ đẳng cấu với $\mathbb{Z}/4$, hay với trường $\mathbb{F}_4$ của @ex:rquo-f4?
:::

::: exercise exr:rquo-x2-plus-1 {level=1}
Xác định xem $(x^2 + 1)$ có phải là một iđêan tối đại của $\mathbb{R}[x]$, của $\mathbb{C}[x]$, của $\mathbb{F}_2[x]$, của $\mathbb{F}_3[x]$ và của $\mathbb{F}_5[x]$ không. Trong mỗi trường hợp nó không tối đại, hãy chỉ ra một ước của không của thương.
:::

::: exercise exr:rquo-order-zi-3 {level=1}
Cho $n \geq 1$ là một số nguyên. Chứng minh rằng mỗi lớp của $\mathbb{Z}[i]$ modulo $(n)$ có đúng một đại diện $a + bi$ với $0 \leq a, b \leq n - 1$. Suy ra rằng $\mathbb{Z}[i]/(n)$ có $n^2$ phần tử, và đối chiếu trường hợp $n = 3$ với @fig:rquo-gaussian-classes.
:::

::: exercise exr:rquo-zx-mod-x {level=2}
1. Chứng minh rằng $\mathbb{Z}[x]/(x - a) \cong \mathbb{Z}$ với mỗi số nguyên $a$.
2. Chứng minh rằng $\mathbb{Z}[x]/(x^2)$ không phải là một miền nguyên, và tìm các phần tử lũy linh của nó.
3. $\mathbb{Z}[x]/(x^2 - x)$ có phải là một miền nguyên không?
:::

::: exercise exr:rquo-primes-zn {level=2}
Cho $n \geq 2$. Dùng @thm:rquo-correspondence và @prop:rquo-third-isomorphism để chứng minh rằng các iđêan nguyên tố của $\mathbb{Z}/n$ là các iđêan $(\bar p)$ với các số nguyên tố $p$ chia hết $n$, và mỗi iđêan đó là tối đại. Liệt kê chúng với $n = 60$.
:::

::: exercise exr:rquo-zi-mod-1-plus-i {level=2}
Chứng minh rằng $\varphi(a + bi) = \overline{a + b}$ là một đồng cấu vành từ $\mathbb{Z}[i]$ lên $\mathbb{F}_2$ với hạt nhân $(1 + i)$. Suy ra rằng $\mathbb{Z}[i]/(1 + i) \cong \mathbb{F}_2$, và $(1 + i)$ là một iđêan tối đại của $\mathbb{Z}[i]$.
:::

::: exercise exr:rquo-build-f8 {level=2}
Cho $K = \mathbb{F}_2[x]/(x^3 + x^2 + 1)$, và viết $\beta$ cho lớp của $x$.

1. Chứng minh rằng $K$ là một trường có tám phần tử.
2. Liệt kê các lũy thừa $\beta^0, \dots, \beta^6$ dưới dạng $a + b\beta + c\beta^2$, và kiểm tra rằng $\beta$ có cấp 7.
3. Cho $\alpha$ là lớp của $x$ trong trường $\mathbb{F}_2[x]/(x^3 + x + 1)$ của @ex:rquo-f8. Chứng minh rằng $\gamma = \alpha^2 + 1$ là một nghiệm của $x^3 + x^2 + 1$, và suy ra rằng $a + b\beta + c\beta^2 \mapsto a + b\gamma + c\gamma^2$ là một đẳng cấu từ $K$ lên trường đó.
:::

::: exercise exr:rquo-third-proof {level=2}
Chứng minh @prop:rquo-third-isomorphism. Trước hết chứng minh rằng $J/I$ là một iđêan của $R/I$. Sau đó áp dụng @prop:rquo-universal cho ánh xạ thương $R \to R/J$, và dùng @thm:rquo-first-isomorphism.
:::

::: exercise exr:rquo-preimage-prime {level=2}
Cho $\varphi : R \to S$ là một đồng cấu của các vành giao hoán.

1. Chứng minh rằng tạo ảnh của một iđêan nguyên tố của $S$ là một iđêan nguyên tố của $R$.
2. Chứng minh rằng nếu $\varphi$ là toàn ánh thì tạo ảnh của một iđêan tối đại của $S$ là một iđêan tối đại của $R$.
3. Dùng phần 1 để chứng minh rằng $\{f \in \mathbb{Z}[x] : f(i) \in (2 + i)\}$ là một iđêan nguyên tố của $\mathbb{Z}[x]$.
:::

::: exercise exr:rquo-prime-maximal-proof {level=3}
Chứng minh phần 2 của @thm:rquo-prime-maximal mà không dùng định lý tương ứng.

1. Cho $M$ tối đại và $a \notin M$. Chứng minh rằng $M + (a) = R$, nên $1 = m + ra$ với một $m \in M$ và một $r \in R$ nào đó. Suy ra rằng $\bar a$ có nghịch đảo trong $R/M$.
2. Cho $R/M$ là một trường và cho $J$ là một iđêan với $M \subsetneq J$. Chọn $a \in J$ với $a \notin M$, và chứng minh rằng $1 \in J$.
:::

::: exercise exr:rquo-finite-prime-maximal {level=3}
1. Dùng @exr:rng-finite-domain để chứng minh rằng trong một vành giao hoán hữu hạn mọi iđêan nguyên tố đều tối đại.
2. Chỉ ra một iđêan nguyên tố của $\mathbb{Z} \times \mathbb{Z}$ không tối đại.
:::

::: exercise exr:rquo-sum-quotient {level=3}
Cho $I$ và $J$ là các iđêan của một vành giao hoán $R$.

1. Chứng minh rằng ảnh của $J$ trong $R/I$ là iđêan $(I + J)/I$, và $R/(I + J) \cong (R/I)/((I + J)/I)$.
2. Suy ra rằng $\mathbb{Z}/(m) \big/ (\bar n) \cong \mathbb{Z}/(\gcd(m, n))$.
3. Nhận diện $\mathbb{Z}[x]/(x^2 + 1, x - 2)$ theo hai cách: triệt tiêu $x^2 + 1$ trước, và triệt tiêu $x - 2$ trước. So sánh với @ex:rquo-gaussian-z5.
:::

::: exercise exr:rquo-2x-not-principal {level=3}
Chứng minh rằng iđêan $(2, x)$ của $\mathbb{Z}[x]$ không phải là iđêan chính. Gợi ý: nếu $(2, x) = (g)$ thì $g$ chia hết $2$ và $x$. Tìm các $g$ có thể, và dùng @ex:rquo-zx-chain để loại từng trường hợp.
:::

::: exercise exr:rquo-kronecker {level=4 source=kronecker1887}
Kronecker dựng nghiệm của các đa thức bằng cách tính toán với đa thức đồng thời modulo một số nguyên tố và modulo một đa thức, mà không có sẵn một trường chứa nghiệm cho trước. Cho $p$ là một số nguyên tố và $f \in \mathbb{Z}[x]$ là một đa thức đơn khởi mà phép rút gọn $\bar f$ modulo $p$ của nó bất khả quy trên $\mathbb{F}_p$, có bậc $n$.

1. Chứng minh rằng $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar f)$. Suy ra rằng $(p, f)$ là một iđêan tối đại của $\mathbb{Z}[x]$, và thương là một trường có $p^n$ phần tử.
2. Chứng minh rằng $\mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1)$.
3. Chứng minh rằng $x^2 + 1$ bất khả quy trên $\mathbb{F}_p$ khi và chỉ khi $p \equiv 3 \pmod 4$. Gợi ý: với $p \equiv 1 \pmod 4$, dùng định lý Wilson $(p - 1)! \equiv -1 \pmod p$ để chứng minh rằng $\bigl(\tfrac{p - 1}{2}\bigr)!$ là một căn bậc hai của $-1$. Với $p \equiv 3 \pmod 4$, một nghiệm của $x^2 + 1$ sẽ có cấp 4 trong nhóm $\mathbb{F}_p^{\times}$ cấp $p - 1$.
4. Suy ra rằng $(p)$ là một iđêan tối đại của $\mathbb{Z}[i]$ khi và chỉ khi $p \equiv 3 \pmod 4$.
:::

::: exercise exr:rquo-primes-zx {level=4 source=dummitfoote2004}
Bài tập này tìm các iđêan nguyên tố của $\mathbb{Z}[x]$. Cho $P$ là một trong số chúng.

1. Chứng minh rằng $P \cap \mathbb{Z}$ là một iđêan nguyên tố của $\mathbb{Z}$, nên nó là $(0)$ hoặc $(p)$ với một số nguyên tố $p$.
2. Chứng minh rằng mọi iđêan của $\mathbb{F}_p[x]$ đều là $(g)$ với một $g$ nào đó. Gợi ý: lấy một phần tử khác không có bậc nhỏ nhất và chia cho nó.
3. Giả sử $P \cap \mathbb{Z} = (p)$. Dùng phần 2, @thm:rquo-correspondence và @prop:rquo-irreducible-maximal để chứng minh rằng $P = (p)$, hoặc $P = (p, f)$ với $f$ đơn khởi và bất khả quy modulo $p$. Những iđêan nào trong số này là tối đại?
4. Giả sử $P \cap \mathbb{Z} = (0)$ và $P \neq (0)$. Chấp nhận sự kiện, từ bổ đề Gauss ở Chương 5, rằng $P = (f)$ với một đa thức $f$ bất khả quy trong $\mathbb{Z}[x]$ và có bậc ít nhất 1. Chứng minh rằng $P$ không tối đại. Gợi ý: tìm một số nguyên tố $p$ sao cho $(p, f)$ là một iđêan thực sự.
:::

::: exercise exr:rquo-compute-tables {level=2 compute=true}
Viết một chương trình nhận một số nguyên tố $p$ và một đa thức đơn khởi $f$ trên $\mathbb{F}_p$, in ra các bảng của phép cộng và phép nhân của $\mathbb{F}_p[x]/(f)$, và kiểm tra xem mọi phần tử khác không có nghịch đảo hay không. Bạn có thể dùng gói `examples/A4/fpoly`.

1. Chạy nó cho $x^2 + 1$ với $p = 2, 3, 5, 7, 11, 13$. Với những $p$ nào thì thương là một trường? So sánh với @exr:rquo-kronecker.
2. Chạy nó cho tám đa thức đơn khởi bậc 3 trên $\mathbb{F}_2$. Những đa thức nào cho trường?
:::
