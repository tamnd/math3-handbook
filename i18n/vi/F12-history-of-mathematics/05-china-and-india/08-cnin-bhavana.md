---
title: Phép hợp của Brahmagupta và phương pháp vòng
source: content/F12-history-of-mathematics/05-china-and-india/08-cnin-bhavana.md
source_hash: "a2ad4635"
translator: agent
reviewed_by: ""
---

Chương XVIII của Brahmagupta có một mục về “bình phương chịu tác động của hệ số” [@colebrooke1817, p. 363]. Nó đòi các số nguyên $x, y \ge 1$ với $x^2 - Ny^2 = 1$, với một số không chính phương $N \ge 2$. Ở Colebrooke, $y$ là căn “nhỏ nhất”, $x$ là căn “lớn nhất” và vế phải là “số cộng”. Một bộ ba $(x, y, k)$ là một nghiệm nguyên của $x^2 - Ny^2 = k$.

## Phép hợp

Các khổ thơ 65 và 66 kết hợp hai bộ ba (p. 363). “Số nhân” là $N$, và các căn “đầu” và “cuối” là $y$ và $x$:

> “Tích của [cặp] đầu, nhân với số nhân, cộng thêm tích của [cặp] cuối, là một căn ‘cuối’. Tổng các tích của phép nhân chéo là một căn ‘đầu’.”

Số cộng mới là tích của hai số cộng. Ta gọi bộ ba mới là **bhavana (phép hợp)** của hai bộ ba. Colebrooke dịch từ tiếng Phạn này sang tiếng Anh là “composition” (phép hợp), trong một ghi chú cho *Bijaganita* của Bhaskara mà ông lấy từ nhà chú giải Krishna (p. 171).

::: proposition prop:cnin-bhavana (Phép hợp) {lean="none: an identity of polynomials, checked by expanding both sides"}
Với mọi số $x_1, y_1, x_2, y_2$ và $N$,
$$ (x_1^2 - Ny_1^2)(x_2^2 - Ny_2^2) = (x_1x_2 + Ny_1y_2)^2 - N(x_1y_2 + x_2y_1)^2. $$ {#eq:cnin-bhavana}
:::

::: proof
Khai triển vế phải. Hai số hạng $\pm 2Nx_1x_2y_1y_2$ triệt tiêu nhau, và bốn số hạng còn lại là các số hạng của vế trái đã khai triển.
:::

Rồi các căn, “chia cho số cộng [ban đầu]”, cho lời giải “với số cộng bằng đơn vị” (p. 363). Bhavana của $(x, y, k)$ với chính nó là $(x^2 + Ny^2, 2xy, k^2)$, và ta chia cho $|k|$. Các kết quả không nhất thiết là số nguyên, nhưng với $k$ nhỏ thì chúng là số nguyên.

::: proposition prop:cnin-brahmagupta-lemmas (Các bổ đề của Brahmagupta) {lean="none: one use of the composition identity and a parity argument"}
Cho $(x, y, k)$ là một bộ ba với $x, y \ge 1$ và $k \in \{-1, 2, -2\}$. Khi đó $X = (x^2 + Ny^2)/|k|$ và $Y = 2xy/|k|$ là các số nguyên dương với $X^2 - NY^2 = 1$.
:::

::: proof
Theo @prop:cnin-bhavana, $(x^2 + Ny^2)^2 - N(2xy)^2 = k^2$. Chia cho $k^2$ để được $X^2 - NY^2 = 1$. Nếu $k = -1$, thì $X$ và $Y$ là các số nguyên. Nếu $|k| = 2$, thì $Y = xy$, và $x^2 + Ny^2 = 2Ny^2 + k$ là số chẵn, nên $X$ là một số nguyên.
:::

Trang 365 cho một quy tắc với $k = 4$, và @exr:cnin-four bàn về $k = \pm 4$.

::: example ex:cnin-ninety-two (Các ví dụ của Brahmagupta)
Câu hỏi ở p. 364 đòi điều này với $N = 92$ và $N = 83$, và hứa rằng người giải “trong vòng một năm [là] một nhà toán học”. Với 92, lời giải mẫu sau câu hỏi bắt đầu từ $10^2 - 92 \cdot 1^2 = 8$. Bhavana với chính nó cho $(192, 20, 64)$. Chia cho 8 ta được $(24, 5/2, 1)$, có một phân số. Bhavana của bộ ba này với chính nó cho $(1151, 120, 1)$. Với 83, lời giải bắt đầu từ $9^2 - 83 \cdot 1^2 = -2$, và @prop:cnin-brahmagupta-lemmas cho $(82, 9)$ (p. 364).
:::

@fig:cnin-pell cho thấy con đường với 92. Mỗi bộ ba là một điểm gần đường của $k$ của nó, và phép chia cho 8 giữ nguyên tỉ số $x/y$.

::: figure fig:cnin-pell {fig=f12-cnin-pell width=0.8}
Các bộ ba trong ví dụ của Brahmagupta với $N = 92$. Một bộ ba được vẽ tại $\log_{10} y$ theo chiều ngang và $\log_{10}|x/y - \sqrt{92}|$ theo chiều dọc. Các đường xiên là $|k|/(2\sqrt{92}\,y^2)$ với $k = 1, 8, 64$. Các chấm là $A = (10, 1, 8)$, $B = (192, 20, 64)$, $C = (24, 5/2, 1)$ và $D = (1151, 120, 1)$. Đoạn chấm chấm là phép chia cho 8.
:::

## Phương pháp vòng

Bhaskara II hoàn thành công trình của mình năm 1150 (p. iii). *Bijaganita* của ông bắt đầu từ một bộ ba bất kỳ và lặp lại một bước (p. 175): “Các nhà toán học gọi phương pháp này là phương pháp của vòng tròn.” Một ghi chú cho tên tiếng Phạn, *chakravala*. Bước này tìm một số nhân $m$ bằng kuttaka của @sec:cnin-kuttaka, với $|m^2 - N|$ nhỏ.

::: proposition prop:cnin-chakravala-step (Một bước của phương pháp vòng) {lean="none: congruences and one use of the composition identity, written out in full here"}
Cho $(x, y, k)$ là một bộ ba với $k \ne 0$ và $\gcd(x, y) = 1$. Khi đó:

1. $\gcd(y, k) = 1$, nên có một số nguyên $m$ làm cho $k$ chia hết $x + ym$;
2. với $m$ như vậy, $X = (xm + Ny)/|k|$, $Y = (x + ym)/|k|$ và $K = (m^2 - N)/k$ là các số nguyên, và $X^2 - NY^2 = K$;
3. $xY - yX = \pm 1$, nên $\gcd(X, Y) = 1$ và bước này có thể lặp lại.
:::

::: proof
Với 1, một số nguyên tố chia hết $y$ và $k$ thì chia hết $x^2 = k + Ny^2$, nên nó chia hết $x$, điều này sai. Vậy $y$ khả nghịch theo môđun $|k|$, và $m \equiv -xy^{-1}$ dùng được (@prop:div-linear-solvable).

Với 2, $|k|$ chia hết $x + ym$ theo cách chọn $m$. Theo môđun $|k|$ ta có $x \equiv -ym$, nên $y^2(m^2 - N) \equiv x^2 - Ny^2 = k \equiv 0$. Vì $\gcd(y, k) = 1$, $k$ chia hết $m^2 - N$. Tiếp theo, $m(x + ym) - (xm + Ny) = y(m^2 - N)$, nên $|k|$ cũng chia hết $xm + Ny$. Bhavana của $(x, y, k)$ và $(m, 1, m^2 - N)$ là $(xm + Ny, x + ym, k(m^2 - N))$ theo @prop:cnin-bhavana. Chia cho $k^2$ để được $X^2 - NY^2 = K$.

Với 3, $|k|(xY - yX) = x^2 + xym - xym - Ny^2 = k$.
:::

::: example ex:cnin-sixty-seven (Các ví dụ của Bhaskara)
Bhaskara hỏi với $N = 67$ và $N = 61$ (p. 176). Ông thêm: “Hãy nói ra, bạn ơi, nếu phương pháp của bình phương chịu tác động đã được trải khắp tâm trí bạn, như một dây leo.” Với 67, ông bắt đầu từ $(8, 1, -3)$. Các số nhân 7, 5 và 9 cho $(41, 5, 6)$, $(90, 11, -7)$ và $(221, 27, -2)$ (pp. 176-177). Bhavana của bộ ba cuối với chính nó cho $(97684, 11934, 4)$. Chia các căn cho 2, căn của số cộng 4, cho $48842^2 - 67 \cdot 5967^2 = 1$ (pp. 177-178), như trong @prop:cnin-brahmagupta-lemmas. Với 61, số nhân 7 đưa $(8, 1, 3)$ tới $(39, 5, -4)$. Chia cho 2 ta được $(39/2, 5/2, -1)$, và hai phép hợp với bộ ba này cho $(29718, 3805, -1)$, bộ ba của @exr:cnin-four. Bhavana của bộ ba đó với chính nó cho (p. 178)
$$ 1766319049^2 - 61 \cdot 226153980^2 = 1. $$
:::

*Phát biểu lại mất đi những gì.* Ta không chứng minh rằng phương pháp luôn đi tới số cộng 1. Colebrooke kể rằng Lagrange là người đầu tiên chứng minh phương trình luôn có nghiệm trong các số nguyên (p. xv), và rằng Fermat đặt bài toán tổng quát như một lời thách đố năm 1657 (p. xviii). Chúng tôi chưa mở các công trình của Lagrange hay Fermat. Tập T1 cho một chứng minh. Các câu thơ làm việc với các con số, mỗi lần một bài toán, và bộ ba là ký hiệu của chúng ta. Các quy tắc về dấu trong các ghi chú trở thành một công thức cho $K$.

::: check chk:cnin-bhavana

1. Tính bhavana của $(1151, 120, 1)$ với chính nó với $N = 92$.
2. Với $N = 67$ và bộ ba $(41, 5, 6)$, những $m$ nào thỏa mãn đồng dư, và vì sao Bhaskara lấy 5?
3. Vì sao @prop:cnin-brahmagupta-lemmas sai với $k = 3$? Thử $(8, 1, 3)$ với $N = 61$.

:::
