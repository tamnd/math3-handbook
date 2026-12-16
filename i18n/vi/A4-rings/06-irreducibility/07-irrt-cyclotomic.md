---
title: Đa thức chia đường tròn trong T1
source: content/A4-rings/06-irreducibility/07-irrt-cyclotomic.md
source_hash: "740ad009"
translator: agent
reviewed_by: ""
---

## Đa thức chia đường tròn trong T1 {#sec:irrt-cyclotomic-link link=T1}

Mục này nối chương với tập sách về lý thuyết số, và phần còn lại của cuốn sách không phụ thuộc vào nó. T1, Chương 10 định nghĩa [[cyclotomic-polynomial|đa thức chia đường tròn]] $\Phi_n$ là tích của $x - \zeta$ trên các căn nguyên thủy bậc $n$ của đơn vị $\zeta$ (@def:cheb-cyclotomic). Nó chỉ ra rằng $x^n - 1 = \prod_{d \mid n} \Phi_d$, và rằng $\Phi_n$ có hệ số nguyên. Sau đó nó dùng các ước nguyên tố của các giá trị $\Phi_n(a)$ để chứng minh rằng có vô hạn số nguyên tố $p \equiv 1 \pmod n$ (@thm:cheb-primes-one-mod-n). T1 không bao giờ hỏi $\Phi_n$ có bất khả quy không, và nó không cần đến điều đó.

Chương này chứng minh tính bất khả quy với $n = p$, bằng tiêu chuẩn Eisenstein sau phép dịch $x \mapsto x + 1$ (@prop:irrt-cyclotomic-prime). Cùng phép dịch đó dùng được với $n = p^k$, vì $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$ (@exr:irrt-phi9). Với $n$ tổng quát, đa thức $\Phi_n$ vẫn bất khả quy trên $\mathbb{Q}$, và chứng minh cần những công cụ khác. Tiêu chuẩn Eisenstein không làm được điều đó khi $n$ có hai ước nguyên tố lẻ khác nhau. Khi đó $\Phi_n$ không bằng một hằng số nhân với $(x - a)^{\varphi(n)}$ modulo bất kỳ số nguyên tố nào, trong khi một đa thức trở thành đa thức Eisenstein sau một phép dịch phải có dạng đó (@sec:irrt-eisenstein). A5 chứng minh tính bất khả quy của mọi $\Phi_n$.

Phép rút gọn modulo một số nguyên tố cho một cái nhìn gọn gàng về lập luận của T1. Cho $q$ là một số nguyên tố không chia hết $n$, và cho $e$ là [[multiplicative-order|cấp nhân]] của $q$ modulo $n$, số $e \geq 1$ nhỏ nhất với $q^e \equiv 1 \pmod n$.

::: proposition prop:irrt-cyclotomic-mod-q (Đa thức chia đường tròn modulo q)
Cho $q$ là một số nguyên tố với $q \nmid n$, và cho $e$ là cấp của $q$ modulo $n$. Khi đó mọi nhân tử bất khả quy của $\Phi_n$ modulo $q$ đều có bậc $e$.
:::

::: proof
Trước hết, $x^n - 1$ không có nhân tử bình phương trong $\mathbb{F}_q[x]$. Đạo hàm của nó là $n x^{n-1}$ với $n \neq 0$ trong $\mathbb{F}_q$, và chỉ các lũy thừa của $x$ chia hết đạo hàm này, trong khi $x$ không chia hết $x^n - 1$. Vậy @lem:irrt-squarefree áp dụng được.

Cho $g$ là một nhân tử monic bất khả quy của $\Phi_n$ modulo $q$, có bậc $d$, và cho $\alpha$ là lớp của $x$ trong trường $K = \mathbb{F}_q[x]/(g)$. Khi đó $\alpha^n = 1$. Giả sử $\alpha^m = 1$ với một ước $m < n$ của $n$. Khi đó $g$ chia hết $x^m - 1$, là tích các $\Phi_c$ với $c \mid m$. Vậy $g$ chia hết $\Phi_n$ và một $\Phi_c$ nào đó với $c \neq n$, và $g^2$ chia hết $x^n - 1$, điều không thể xảy ra. Vậy $\alpha$ có cấp đúng bằng $n$ trong nhóm $K^\times$ có $q^d - 1$ phần tử, và $n \mid q^d - 1$ theo Lagrange. Vậy $e \mid d$.

Ngược lại, $q^e \equiv 1 \pmod n$ và $\alpha^n = 1$ cho $\alpha^{q^e} = \alpha$. Vậy $g$ chia hết $x^{q^e} - x$, và $d \mid e$ theo @prop:irrt-frobenius-product. Vậy $d = e$.
:::

Các bài kiểm thử của gói kiểm tra mệnh đề với mọi $n \leq 30$ và các số nguyên tố $q < 50$ mà phép tìm kiếm chạy nhanh. Chẳng hạn, $\Phi_5 = x^4 + x^3 + x^2 + x + 1$ bất khả quy modulo 2, vì 2 có cấp 4 modulo 5. Nó là tích của hai đa thức bậc hai modulo 19, vì $19 \equiv -1$ có cấp 2, và tích của bốn nhân tử bậc 1 modulo 11, vì $11 \equiv 1$.

Bây giờ nửa sau của bước chính trong T1 (@prop:cheb-cyclotomic-divisors) có một chứng minh ngắn. Nếu $q \mid \Phi_n(a)$ và $q \nmid n$, thì $\Phi_n$ có nghiệm $a$ modulo $q$, nên nó có một nhân tử bậc 1, và $e = 1$. Tức là $q \equiv 1 \pmod n$. Mệnh đề này cũng giải thích @sec:irrt-x4-plus-1, vì $x^4 + 1 = \Phi_8$. Mọi $q$ lẻ đều có $q^2 \equiv 1 \pmod 8$, nên $e$ bằng 1 hoặc 2, và $\Phi_8$ không bao giờ bất khả quy modulo $q$. Trường hợp $e = 1$ là $q \equiv 1 \pmod 8$, khớp với @prop:irrt-x4-plus-1-roots. Tổng quát, $\Phi_n$ bất khả quy modulo $q$ khi và chỉ khi $e = \varphi(n)$, tức là khi $q$ là một căn nguyên thủy modulo $n$. Điều này chỉ có thể xảy ra khi nhóm các phần tử khả nghịch modulo $n$ là nhóm cyclic.

T1 cũng ghi lại rằng các hệ số của $\Phi_n$ là $0$ và $\pm 1$ với $n < 105$, và rằng $\Phi_{105}$ có hệ số $-2$. @fig:irrt-cyclotomic-coeffs cho thấy điều này. Các bài kiểm thử của chương này tính lại $\Phi_n$ bằng gói `zpoly`, bằng phép chia đúng $x^n - 1$ cho các $\Phi_d$ với $d \mid n$, $d < n$, và chúng xác nhận cả hai sự kiện.

::: figure fig:irrt-cyclotomic-coeffs {fig=a4-irrt-cyclotomic-coeffs width=0.95}
Các hệ số của các đa thức chia đường tròn. Trái: giá trị tuyệt đối lớn nhất của một hệ số của $\Phi_n$ với $n = 1, \dots, 105$. Nó bằng 1 với mọi $n < 105$ và bằng 2 với $n = 105 = 3 \cdot 5 \cdot 7$. Phải: 49 hệ số của $\Phi_{105}$, có bậc 48, vẽ thành các cột. Hai hệ số $-2$ nằm ở $x^7$ và $x^{41}$.
:::
