---
title: "Bốn chữ số tận cùng"
source: content/T3-analytic-number-theory/05-primes-in-progressions/01-anpr-opening.md
source_hash: "14d9942d"
translator: agent
reviewed_by: ""
---

Một số nguyên tố lớn hơn 5 có chữ số tận cùng là 1, 3, 7 hoặc 9. Bảng sau đếm các số nguyên tố không vượt quá $x$ theo chữ số tận cùng.

| $x$ | chữ số 1 | chữ số 3 | chữ số 7 | chữ số 9 |
| --- | --- | --- | --- | --- |
| $10^4$ | 306 | 310 | 308 | 303 |
| $10^5$ | 2 387 | 2 402 | 2 411 | 2 390 |
| $10^6$ | 19 617 | 19 665 | 19 621 | 19 593 |

Nếu bỏ 2 và 5, một phần tư các số nguyên tố tới $10^6$ là $19\,624$, và mỗi số ở hàng cuối khác số này không quá 41.

Chữ số tận cùng chính là lớp modulo 10. Với một môđun $q \ge 1$ và một số nguyên $a$, đặt
$$ \pi(x; q, a) = \sum_{\substack{p \le x \\ p \equiv a \, (q)}} 1 , \qquad \theta(x; q, a) = \sum_{\substack{p \le x \\ p \equiv a \, (q)}} \log p , \qquad \psi(x; q, a) = \sum_{\substack{n \le x \\ n \equiv a \, (q)}} \Lambda(n) . $$ {#eq:anpr-counts}
Nếu $\gcd(a, q) = d > 1$, thì mọi số trong lớp là bội của $d$, nên lớp chứa nhiều nhất một số nguyên tố. Vậy các số nguyên tố không chia hết $q$ nằm trong $\varphi(q)$ lớp có $\gcd(a, q) = 1$. T1 phát biểu định lý nói rằng mỗi lớp trong số này chứa vô hạn số nguyên tố (@thm:cheb-dirichlet), và rằng trong giới hạn chúng có tỉ lệ bằng nhau. Bây giờ ta chứng minh cả hai điều.

## Nơi lập luận của Euclid có tác dụng

Với một số lớp, chỉ cần thay đổi một chút lập luận của Euclid là đủ.

::: example ex:anpr-euclid (Lớp 3 modulo 4)
Lấy các số nguyên tố $p_1, \dots, p_k$ với $p_i \equiv 3 \pmod 4$, và đặt $N = 4 p_1 \cdots p_k - 1$. Khi đó $N \equiv 3 \pmod 4$ và $N \ge 3$. Một tích của các số thuộc lớp 1 lại thuộc lớp 1. Vậy $N$ có một ước nguyên tố $p \equiv 3 \pmod 4$. Số này khác mọi $p_i$, vì $p_i$ là ước của $N + 1$. Vậy không có danh sách hữu hạn nào chứa mọi số nguyên tố của lớp này. Với danh sách $3, 7, 11$ ta được $N = 923 = 13 \cdot 71$, và số nguyên tố mới là $71$.
:::

Lớp 1 modulo $q$ cần một ý tưởng khác. Lấy đa thức $f(n) = n^4 + n^3 + n^2 + n + 1$. Các giá trị đầu tiên của nó là $5$, $31$, $11^2$, $11 \cdot 31$ và $11 \cdot 71$. Mỗi ước nguyên tố là 5 hoặc có chữ số tận cùng là 1. Điều này đúng với mọi $n$, vì $f$ là đa thức chia đường tròn thứ năm, và từ các đa thức như vậy T1 suy ra rằng mỗi lớp 1 modulo $q$ chứa vô hạn số nguyên tố (@thm:cheb-primes-one-mod-n).

## Chỗ lập luận này không còn đủ

Bây giờ lấy lớp 2 modulo 5. Một số $N \equiv 2 \pmod 5$ có thể là tích của các số nguyên tố thuộc những lớp khác, chẳng hạn $57 = 3 \cdot 19$ hoặc $87 = 3 \cdot 29$. Vậy từ lớp của $N$ ta không biết được có số nguyên tố nào của lớp 2 là ước của $N$ hay không.

::: pitfall pit:anpr-euclid
Nói chung, không đúng rằng mỗi số của lớp $a$ có một ước nguyên tố thuộc lớp $a$. Với lớp 3 modulo 4 thì điều này đúng, vì lớp lẻ duy nhất còn lại đóng với phép nhân.
:::

Vậy ta cần một công cụ tách được từng lớp riêng. Công thức @eq:anch-class-sum viết một tổng trên một lớp thành một tổ hợp của $\varphi(q)$ tổng theo mọi $n$, với các đặc trưng làm hệ số. Với $q = 4$, đây là ví dụ đầu tiên của Chương 4: @ex:anch-two-classes chứng tỏ rằng cả hai lớp lẻ chứa vô hạn số nguyên tố. Mục tiếp theo làm như vậy với mọi $q$, và tìm ra điều còn thiếu.

::: check chk:anpr-opening
1. Có bao nhiêu số nguyên tố thuộc lớp 3 modulo 9, và có bao nhiêu số thuộc lớp 6 modulo 9?
2. Chứng tỏ rằng một số $N \equiv 5 \pmod 6$ có một ước nguyên tố $p \equiv 5 \pmod 6$. Vì sao bước này sai với $N \equiv 5 \pmod{12}$ và lớp 5 modulo 12?
3. Viết $\psi(30; 5, 1)$ dưới dạng một tổng các lôgarit.
:::
