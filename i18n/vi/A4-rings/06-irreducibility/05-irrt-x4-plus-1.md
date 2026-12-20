---
title: Một đa thức phân tích được modulo mọi số nguyên tố
source: content/A4-rings/06-irreducibility/05-irrt-x4-plus-1.md
source_hash: "7f3c1868"
translator: agent
reviewed_by: ""
---

Theo @thm:irrt-mod-p, một đa thức monic bất khả quy modulo một số nguyên tố thì bất khả quy trên $\mathbb{Q}$. Người ta có thể hy vọng điều ngược lại: một đa thức bất khả quy phải còn bất khả quy modulo một số nguyên tố nào đó. Mục này chỉ ra rằng hy vọng đó đã thất bại ngay với $x^4 + 1$.

## Khẳng định

Chứng minh cần một sự kiện về các bình phương trong $\mathbb{F}_p$.

::: lemma lem:irrt-squares (Tích của các phần tử không chính phương)
Cho $p$ là một số nguyên tố lẻ. Nếu $a$ và $b$ trong $\mathbb{F}_p$ khác không và không phải bình phương, thì $ab$ là một bình phương.
:::

::: proof
Ánh xạ $s(c) = c^2$ là một đồng cấu từ nhóm $\mathbb{F}_p^\times$ các phần tử khác không vào chính nó. Hạt nhân của nó gồm các nghiệm của $x^2 - 1$, tức là $1$ và $-1$, và hai phần tử này khác nhau vì $p$ lẻ. Vậy ảnh $H$, nhóm các bình phương khác không, có $(p - 1)/2$ phần tử, và nó có chỉ số 2 trong $\mathbb{F}_p^\times$. Vậy $H$ chỉ có một lớp kề khác, là tập các phần tử không chính phương. Vì cả $a$ và $b$ đều nằm trong đó, $b = ah$ với một $h \in H$ nào đó. Khi đó $ab = a^2 h$ là tích của hai bình phương, và do đó là một bình phương.
:::

::: lean lem:irrt-squares
:::

::: proposition prop:irrt-x4-plus-1 (Đa thức $x^4 + 1$)
Đa thức $x^4 + 1$ bất khả quy trên $\mathbb{Q}$. Với mọi số nguyên tố $p$, rút gọn của nó modulo $p$ khả quy trong $\mathbb{F}_p[x]$.
:::

Phần thứ nhất là một phép dịch và tiêu chuẩn Eisenstein. Phần thứ hai dùng @lem:irrt-squares.

::: proof
*Trên $\mathbb{Q}$.* Theo định lý nhị thức,
$$ (x + 1)^4 + 1 = x^4 + 4x^3 + 6x^2 + 4x + 2 . $$
Đây là một đa thức Eisenstein tại 2: số nguyên tố 2 chia hết $4, 6, 4, 2$, hệ số cao nhất bằng 1, và $4 \nmid 2$. Vậy nó bất khả quy theo @thm:irrt-eisenstein, và $x^4 + 1$ cũng vậy theo @prop:irrt-shift.

*Modulo 2.* Ánh xạ Frobenius cho $(x + 1)^4 = x^4 + 1$ trong $\mathbb{F}_2[x]$.

*Modulo một số nguyên tố lẻ $p$.* Theo @lem:irrt-squares, một trong các số $-1$, $2$ và $-2$ là một bình phương trong $\mathbb{F}_p$. Thật vậy, nếu $-1$ và $2$ đều không chính phương, thì tích $-2$ của chúng là một bình phương. Trong mỗi trường hợp ta viết ra một phân tích:

1. nếu $-1 = a^2$, thì $x^4 + 1 = x^4 - a^2 = (x^2 - a)(x^2 + a)$;
2. nếu $2 = b^2$, thì $x^4 + 1 = (x^2 + 1)^2 - 2x^2 = (x^2 + bx + 1)(x^2 - bx + 1)$;
3. nếu $-2 = c^2$, thì $x^4 + 1 = (x^2 - 1)^2 + 2x^2 = (x^2 + cx - 1)(x^2 - cx - 1)$.

Trong mỗi trường hợp $x^4 + 1$ là tích của hai đa thức bậc hai trong $\mathbb{F}_p[x]$, nên nó khả quy.
:::

::: lean prop:irrt-x4-plus-1
:::

Chẳng hạn, modulo 3 ta có $-1 \equiv 2$, và cả hai đều không chính phương, nhưng $-2 \equiv 1 = 1^2$. Vậy $c = 1$, và
$$ x^4 + 1 \equiv (x^2 + x - 1)(x^2 - x - 1) = (x^2 + x + 2)(x^2 + 2x + 2) \pmod 3 . $$
Modulo 5 ta có $-1 \equiv 4 = 2^2$, và $x^4 + 1 \equiv (x^2 - 2)(x^2 + 2)$. Modulo 7 ta có $2 \equiv 9 = 3^2$, và $x^4 + 1 \equiv (x^2 + 3x + 1)(x^2 - 3x + 1)$. Các bài kiểm thử của gói phân tích $x^4 + 1$ modulo mọi số nguyên tố dưới 100, và chúng xác nhận rằng nó không bao giờ bất khả quy.

## Khi các nhân tử là bậc 1

Với một số số nguyên tố, các đa thức bậc hai còn tách tiếp. Modulo 17, phần tử $2$ có $2^4 = 16 = -1$, nên $2$ là một nghiệm của $x^4 + 1$, và
$$ x^4 + 1 \equiv (x - 2)(x - 8)(x - 9)(x - 15) \pmod{17} . $$
Các nghiệm là $2, 2^3, 2^5, 2^7$ modulo 17. Mệnh đề tiếp theo cho biết những số nguyên tố nào hành xử giống 17.

::: proposition prop:irrt-x4-plus-1-roots (Nghiệm của $x^4 + 1$ modulo $p$)
Cho $p$ là một số nguyên tố lẻ. Khi đó $x^4 + 1$ có một nghiệm trong $\mathbb{F}_p$ khi và chỉ khi $p \equiv 1 \pmod 8$, và khi đó nó là tích của bốn nhân tử bậc 1 phân biệt.
:::

::: proof
Giả sử $a^4 = -1$ trong $\mathbb{F}_p$. Khi đó $a^8 = 1$ và $a^4 \neq 1$, vì $-1 \neq 1$ với $p$ lẻ. Vậy cấp của $a$ chia hết 8 nhưng không chia hết 4, và nó bằng 8. Theo Lagrange cấp chia hết $p - 1$, nên $p \equiv 1 \pmod 8$.

Ngược lại, cho $8 \mid p - 1$. Nhóm $\mathbb{F}_p^\times$ là nhóm cyclic (@prop:fab-field-cyclic), nên nó có một phần tử $a$ cấp 8. Khi đó $(a^4)^2 = 1$ và $a^4 \neq 1$, nên $a^4 = -1$. Các phần tử $a, a^3, a^5, a^7$ phân biệt, và mỗi phần tử là một nghiệm, vì $(a^k)^4 = (a^4)^k = (-1)^k = -1$ với $k$ lẻ. Một đa thức bậc 4 có bốn nghiệm phân biệt là tích của bốn nhân tử bậc 1 (@thm:pring-roots).
:::

Với các số nguyên tố lẻ khác, @prop:irrt-x4-plus-1 cho hai đa thức bậc hai, và chúng không có nghiệm. Vậy bậc các nhân tử của $x^4 + 1$ modulo $p$ là $1, 1, 1, 1$ khi $p = 2$ hoặc $p \equiv 1 \pmod 8$, và $2, 2$ với mọi số nguyên tố khác. @fig:irrt-x4-plus-1 cho thấy hai mẫu này với các số nguyên tố dưới 50.

::: figure fig:irrt-x4-plus-1 {fig=a4-irrt-x4-plus-1 width=0.95}
Phân tích của $x^4 + 1$ modulo các số nguyên tố $p < 50$. Mỗi số nguyên tố là một ô trên một hàng, ghi nhãn $p \bmod 8$. Một ô có bốn hình vuông nhỏ nghĩa là bốn nhân tử bậc 1, và một ô có hai thanh dài nghĩa là hai đa thức bậc hai bất khả quy. Các số nguyên tố 2, 17 và 41 có bốn nhân tử bậc 1, trong đó $2$ cho nghiệm $1$ bốn lần. Các số nguyên tố khác có hai nhân tử bậc hai. Không số nguyên tố nào để $x^4 + 1$ bất khả quy.
:::

## Ví dụ này dạy ta điều gì

Phép kiểm tra bậc của @prop:irrt-mod-p-degrees không thể chứng minh rằng $x^4 + 1$ bất khả quy. Mọi số nguyên tố đều cho phép một nhân tử bậc 2, và cả hai mẫu đều phù hợp với một phân tích thành hai đa thức bậc hai trên $\mathbb{Q}$. Cần đến tiêu chuẩn Eisenstein sau một phép dịch.

Ba phân tích trong chứng minh cũng giải thích các đa thức bậc hai đến từ đâu. Trên $\mathbb{C}$ các nghiệm của $x^4 + 1$ là $(\pm 1 \pm i)/\sqrt 2$. Nhóm chúng thành từng cặp theo ba cách có thể cho ba phân tích
$$ (x^2 - i)(x^2 + i) , \qquad (x^2 + \sqrt 2 x + 1)(x^2 - \sqrt 2 x + 1) , \qquad (x^2 + \sqrt{-2} x - 1)(x^2 - \sqrt{-2} x - 1) . $$
Chúng cần $\sqrt{-1}$, $\sqrt 2$ hoặc $\sqrt{-2}$. Không số nào trong đó là số hữu tỉ, nên $x^4 + 1$ bất khả quy trên $\mathbb{Q}$. Nhưng modulo mọi số nguyên tố, một trong các số đó tồn tại. A5 chứng minh một dạng tổng quát bằng lý thuyết Galois: một đa thức trên $\mathbb{Q}$ có nhóm Galois không chứa chu trình nào đi qua mọi nghiệm thì khả quy modulo mọi số nguyên tố không chia hết biệt thức của nó. Với $x^4 + 1$ nhóm Galois có bốn phần tử và không có phần tử nào cấp 4.

Điều tương tự xảy ra với $x^4 - 10x^2 + 1$, đa thức có nghiệm $\sqrt 2 + \sqrt 3$ (@exr:irrt-biquadratic). Ngược lại, $x^5 - x - 1$ bất khả quy modulo 3, nên với đa thức đó một số nguyên tố là đủ.

::: check chk:irrt-x4-plus-1
1. Tìm phân tích của $x^4 + 1$ modulo 11 mà chứng minh cho.
2. Tìm bốn nghiệm của $x^4 + 1$ modulo 41.
3. Có số nguyên tố nào mà modulo nó $x^4 + 1$ chia hết cho $x^2 + 1$ không?
4. Chỉ ra rằng $x^4 + 64$ khả quy trên $\mathbb{Q}$. Vì sao cùng đồng nhất thức đó không phân tích được $x^4 + 1$?
:::
