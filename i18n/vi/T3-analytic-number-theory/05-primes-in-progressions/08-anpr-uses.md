---
title: "Ứng dụng"
source: content/T3-analytic-number-theory/05-primes-in-progressions/08-anpr-uses.md
source_hash: "d1b3e7d6"
translator: agent
reviewed_by: ""
---

Ta tìm một số nguyên tố $p$ mà không số nào trong các số $-1$, $3$ và $5$ là bình phương modulo $p$. Những số đầu tiên là $7$, $43$, $67$, $103$ và $127$. Chúng đều $\equiv 7$ hoặc $43 \pmod{60}$. Luật thuận nghịch biến một câu hỏi về các bình phương modulo $p$ thành một câu hỏi về lớp của $p$ (@fig:anpr-symbols).

## Các ký hiệu cho trước

::: proposition prop:anpr-prescribed-symbols (Số nguyên tố với các ký hiệu Legendre cho trước)
Cho $\ell_1, \dots, \ell_r$ là các số nguyên tố khác nhau, $\varepsilon_0, \varepsilon_1, \dots, \varepsilon_r$ là các dấu, và $Q = 4 \ell_1 \cdots \ell_r$. Một số nguyên tố $p \nmid Q$ thỏa mãn
$$ \Big( \frac{-1}{p} \Big) = \varepsilon_0 , \qquad \Big( \frac{\ell_i}{p} \Big) = \varepsilon_i \quad (1 \le i \le r) $$ {#eq:anpr-symbols}
khi và chỉ khi $p$ thuộc một trong $\frac{\varphi(Q)}{2^{r + 1}}$ lớp xác định modulo $Q$, và các lớp này nguyên tố cùng nhau với $Q$. Vậy có vô hạn số nguyên tố như thế, và tỉ lệ của chúng trong mọi số nguyên tố tiến tới $\frac{1}{2^{r + 1}}$.
:::

::: proof
*Các ký hiệu của $-1$ và $2$.* Điều kiện thứ nhất nói rằng $p \equiv \varepsilon_0 \pmod 4$. Đây là một trong hai lớp khả nghịch modulo 4. Nếu 2 là một trong các $\ell_i$, thì $8 \mid Q$. Theo các luật bổ sung (@thm:qres-supplements), cặp ký hiệu của $-1$ và $2$ là $(1, 1)$, $(-1, -1)$, $(1, -1)$ và $(-1, 1)$ với $p \equiv 1, 3, 5, 7 \pmod 8$. Vậy hai điều kiện chỉ giữ lại một trong bốn lớp khả nghịch modulo 8.

*Ký hiệu của một $\ell$ lẻ.* Theo luật thuận nghịch (@thm:rcp-reciprocity)
$$ \Big( \frac{\ell}{p} \Big) = \Big( \frac p\ell \Big) (-1)^{\frac{\ell - 1}{2} \cdot \frac{p - 1}{2}} = \Big( \frac p\ell \Big) \varepsilon_0^{(\ell - 1)/2} . $$
Vậy điều kiện này cho $\big( \frac p\ell \big)$ một giá trị cố định. Theo @prop:qres-half, điều đó giữ lại $\frac{\ell - 1}{2}$ trong $\ell - 1$ lớp khả nghịch modulo $\ell$.

*Kết hợp lại.* Số $Q$ là tích của $4$ hoặc $8$ và các $\ell_i$ lẻ. Theo định lý số dư Trung Hoa (@thm:zn-crt-map), các lớp khả nghịch modulo $Q$ là các bộ lớp khả nghịch modulo các thừa số này. Mỗi điều kiện trong $r + 1$ điều kiện giữ lại một nửa. Vậy còn lại $\frac{\varphi(Q)}{2^{r + 1}}$ lớp. Số này ít nhất là 1, và @thm:anpr-dirichlet cho vô hạn số nguyên tố trong mỗi lớp. Theo @thm:anpr-prime-number, mỗi lớp có tỉ lệ $\frac{1}{\varphi(Q)}$.
:::

::: figure fig:anpr-symbols {fig=t3-anpr-symbols width=0.95}
Có 16 lớp khả nghịch modulo 60, mỗi lớp ứng với một cột. Ba hàng cho các ký hiệu của $-1$, $3$ và $5$ với các số nguyên tố trong lớp: ô vuông tô đặc là $1$ và ô vuông rỗng là $-1$. Mỗi mẫu trong 8 mẫu xuất hiện ở hai cột.
:::

Các lớp 7 và 43 có ba ô rỗng, và các lớp 1 và 49 có ba ô tô đặc. Số nguyên tố đầu tiên trong hai lớp sau là 61, và đúng là $11^2 \equiv -1$, $8^2 \equiv 3$ và $26^2 \equiv 5 \pmod{61}$.

## Bình phương modulo mọi số nguyên tố

Số 10 là bình phương modulo 3, 13, 31, 37, 41 và 43. Nếu một số là bình phương modulo mọi số nguyên tố, thì nó có nhất thiết là số chính phương không?

::: corollary cor:anpr-squares (Một tiêu chuẩn địa phương cho số chính phương)
Cho $n$ là một số nguyên.

1. Nếu $n$ là bình phương modulo $p$ với mọi số nguyên tố $p$, trừ nhiều nhất một số hữu hạn ngoại lệ, thì $n$ là số chính phương.
2. Nếu $n$ không phải là số chính phương, thì $\big( \frac np \big) = -1$ với một nửa các số nguyên tố: số các $p \le x$ như vậy, chia cho $\pi(x)$, tiến tới $\frac12$.
:::

::: proof
Phần 1 được suy ra từ phần 2, và 0 là số chính phương. Vì thế ta xét một số nguyên $n$ không phải là số chính phương. Viết $n = \pm m^2 \ell_1 \cdots \ell_r$ với $m \ge 1$, các số nguyên tố $\ell_i$ khác nhau và $r \ge 0$. Vì $n$ không phải là số chính phương nên dấu là $-$ hoặc $r \ge 1$.

Lấy một số nguyên tố $p$ không chia hết $2n$. Gọi $\varepsilon_0$ là ký hiệu của $-1$, và $\varepsilon_i$ là ký hiệu của $\ell_i$. Khi đó $\big( \frac np \big)$ là tích của một số dấu trong các dấu $\varepsilon_0, \dots, \varepsilon_r$: tất cả các $\varepsilon_i$ với $i \ge 1$, và cả $\varepsilon_0$ nếu $n < 0$. Có ít nhất một dấu xuất hiện trong tích này. Vậy với đúng một nửa trong $2^{r + 1}$ cách chọn các dấu, tích bằng $-1$: khi ta đổi một dấu xuất hiện trong tích, tích đổi dấu. Theo @prop:anpr-prescribed-symbols, các số nguyên tố của mỗi cách chọn có tỉ lệ $\frac{1}{2^{r + 1}}$. Tất cả $2^r$ cách chọn có tích $-1$ cộng lại có tỉ lệ $\frac12$.
:::

::: example ex:anpr-ten (Số 10)
Ở đây $n = 2 \cdot 5$, và $\big( \frac{10}{p} \big) = 1$ với $p \equiv \pm 1, \pm 3, \pm 9, \pm 13 \pmod{40}$. Đó là 8 trong 16 lớp khả nghịch modulo 40. Tới $10^6$ có $78\,496$ số nguyên tố khác 2 và 5, và 10 là bình phương modulo $39\,223$ số trong đó. Một nửa của tổng số là $39\,248$.
:::

Với một tích các đa thức, hệ quả này sai: $(X^2 + 1)(X^2 - 2)(X^2 + 2)$ có nghiệm modulo mọi số nguyên tố, nhưng không có nghiệm hữu tỉ (@exr:anpr-local-root).

## Một định lý lớn hơn

Lấy một đa thức $f$ bất kỳ với hệ số nguyên, và hỏi xem với những số nguyên tố $p$ nào nó phân tích được thành các nhân tử tuyến tính modulo $p$. Ta bỏ qua hữu hạn số nguyên tố. Khi đó, với $X^2 - n$, câu trả lời phụ thuộc vào lớp của $p$ modulo $4n$, nhưng với $X^3 - 2$ thì không môđun nào quyết định được điều đó. Định lý Chebotarev trả lời câu hỏi này với mọi $f$, và với $X^q - 1$ thì đó là các số nguyên tố $p \equiv 1 \pmod q$. Cuốn A5 phát biểu định lý này nhưng không chứng minh.

::: check chk:anpr-uses
1. Tìm số nguyên tố $p$ nhỏ nhất với $\big( \frac{-1}{p} \big) = 1$, $\big( \frac 2p \big) = -1$ và $\big( \frac 3p \big) = -1$.
2. Tỉ lệ các số nguyên tố $p$ mà $-3$ là bình phương modulo $p$ là bao nhiêu? Các số đó thuộc những lớp nào?
3. Vì sao phần 2 của @cor:anpr-squares cần @thm:anpr-prime-number, chứ không chỉ @thm:anpr-dirichlet?
:::
