---
title: "Tổng đầy đủ"
source: content/T3-analytic-number-theory/09-exponential-sums/08-anex-complete.md
source_hash: "4431acf7"
translator: agent
reviewed_by: ""
---

Một tổng theo mọi lớp modulo $q$ được gọi là *đầy đủ*. Các tổng Gauss của Chương 4 là những tổng đầy đủ, và ta biết chính xác độ lớn của chúng. Với ví dụ tiếp theo, ta chỉ có các cận.

::: definition def:anex-kloosterman (Tổng Kloosterman)
Cho $q \ge 1$, $a$ và $b$ là các số nguyên. **Tổng Kloosterman** là
$$ S(a, b; q) = \sum_{\substack{x \bmod q \\ \gcd(x, q) = 1}} e\Big( \frac{ax + b\bar x}{q} \Big) , \qquad x \bar x \equiv 1 \pmod q . $$ {#eq:anex-kloosterman-sum}
:::

Với $q = 7$, các nghịch đảo của $1, \dots, 6$ là $1, 4, 5, 2, 3, 6$, và $S(1, 1; 7) = 2 \cos \frac{4\pi}{7} + 4 \cos \frac{2\pi}{7} = 2.0489$.

## Một cận nhờ mômen bậc bốn

Ý tưởng của Kloosterman là cộng các lũy thừa bậc bốn của mọi tổng có môđun $p$. Việc này chỉ cần đếm số nghiệm của hai phương trình.

::: theorem thm:anex-kloosterman (Kloosterman)
Cho $p$ là một số nguyên tố, và cho $a$ và $b$ là các số nguyên không cùng chia hết cho $p$. Khi đó
$$ |S(a, b; p)| < 2^{1/4} \, p^{3/4} . $$ {#eq:anex-kloosterman}
:::

::: proof
Nếu $p$ chia hết một trong hai số $a$ và $b$, thì $S(a, b; p)$ là tổng của $e(\frac xp)$ theo $x \not\equiv 0$, và tổng này là $-1$. Với $p = 2$, chỉ có một số hạng. Cho $p$ lẻ và $p \nmid ab$. Khi thay $x$ bằng $ux$, ta được $S(a, b; p) = S(ua, \bar u b; p)$ với $p \nmid u$. Vậy $S(a, b; p) = S(1, ab; p)$, và mỗi giá trị $S(1, c; p)$ đến từ $p - 1$ cặp $(a, b)$.

*Bước 1: đếm.* Khai triển $|S|^4 = S S \bar S \bar S$ và cộng theo mọi $a$ và $b$ modulo $p$. Tổng theo $a$ là $p$ hoặc 0, và tổng theo $b$ cũng vậy. Kết quả là $p^2 A$, trong đó $A$ là số các bộ $(x_1, x_2, x_3, x_4)$ có mọi $x_i \not\equiv 0$, $x_1 + x_2 \equiv x_3 + x_4$ và $\bar x_1 + \bar x_2 \equiv \bar x_3 + \bar x_4$. Đặt $s \equiv x_1 + x_2$. Nếu $s \equiv 0$, thì $x_2 \equiv -x_1$ và $x_4 \equiv -x_3$, và cả hai phương trình đều đúng. Trường hợp này cho $(p - 1)^2$ nghiệm. Nếu $s \not\equiv 0$, phương trình thứ hai nói rằng $\frac{s}{x_1 x_2} \equiv \frac{s}{x_3 x_4}$, nên $x_1 x_2 \equiv x_3 x_4$. Khi đó $x_3, x_4$ là các nghiệm của cùng một đa thức bậc hai với $x_1, x_2$, nên chúng là $x_1, x_2$ theo một trong hai thứ tự. Có $p - 1$ cặp với $x_1 = x_2$, mỗi cặp cho một nghiệm, và $(p - 1)(p - 3)$ cặp khác, mỗi cặp cho hai nghiệm. Tổng cộng $A = 3 (p - 1)(p - 2)$.

*Bước 2: một tổng.* Trong tổng theo $a$ và $b$, cặp $a = b = 0$ cho $(p - 1)^4$. Có $2(p - 1)$ cặp có đúng một số bằng 0, và mỗi cặp cho 1. Các cặp khác cho $(p - 1) \sum_c S(1, c; p)^4$. Vậy
$$ \sum_{c = 1}^{p - 1} |S(1, c; p)|^4 = 3p^2 (p - 2) - (p - 1)^3 - 2 = 2p^3 - 3p^2 - 3p - 1 < 2p^3 . $$ {#eq:anex-fourth-moment}
Mỗi số hạng nhỏ hơn $2p^3$.
:::

Weil đã chứng minh $|S(a, b; p)| \le 2\sqrt p$ với $p \nmid ab$ [@weil1948]. Ta phát biểu điều này mà không chứng minh. Mômen bậc bốn cho thấy số mũ $\frac12$ là tốt nhất có thể. Với $p = 7$, cận này là $2 \sqrt 7 = 5.2915$. Với $p = 1009$, giá trị lớn nhất là $62.92$, còn $2 \sqrt p = 63.53$ (@fig:anex-kloosterman).

::: figure fig:anex-kloosterman {fig=t3-anex-kloosterman width=0.8}
Các số $\frac{S(1, b; p)}{2 \sqrt p}$ với $p = 1009$ và $b = 1, \dots, 1008$ dưới dạng một biểu đồ tần số. Chúng nằm giữa $-1$ và 1, và biểu đồ gần với một nửa elip (nét đứt).
:::

## Từ một tổng đầy đủ tới một tổng ngắn

::: lemma lem:anex-completion (Làm đầy tổng)
Cho $q \ge 2$, cho $g \colon \mathbb{Z} \to \mathbb{C}$ có chu kỳ $q$, và đặt $\hat g(h) = \sum_{n \bmod q} g(n) e(\frac{hn}{q})$. Với một khoảng $I$ chứa nhiều nhất $N$ số nguyên
$$ \Big|\sum_{n \in I} g(n) \Big| \le \frac Nq \, |\hat g(0)| + (1 + \log q) \max_{h \not\equiv 0} |\hat g(h)| . $$ {#eq:anex-completion}
:::

::: proof
Ta có $g(n) = \frac1q \sum_{h \bmod q} \hat g(h) e(-\frac{hn}{q})$. Cộng theo $n \in I$. Lớp $h = 0$ cho số hạng thứ nhất. Với $1 \le |h| \le \frac q2$, tổng của $e(-\frac{hn}{q})$ theo $n \in I$ có giá trị tuyệt đối không vượt quá $\frac{q}{2|h|}$ theo @lem:anex-geometric. Vậy các lớp khác cho nhiều nhất $\max |\hat g(h)| \cdot \sum_{1 \le h \le q/2} \frac1h$, và tổng này không vượt quá $1 + \log q$.
:::

::: example ex:anex-inverses (Nghịch đảo của các số nhỏ)
Cho $p \nmid b$, và cho $g(n) = e(\frac{b \bar n}{p})$ với $p \nmid n$ và $g(n) = 0$ với $p \mid n$. Khi đó $\hat g(h) = S(h, b; p)$ và $\hat g(0) = -1$. Với $N \le p$, ta được $\sum_{n \in I, \, p \nmid n} e(\frac{b \bar n}{p}) = O(p^{3/4} \log p)$. Với cận của Weil, số mũ là $\frac12$.
:::

Với một đặc trưng $g = \chi$, bổ đề cho lại bất đẳng thức Pólya-Vinogradov (@thm:anch-polya-vinogradov). Burgess đã tìm được cận cho các tổng ngắn hơn [@burgess1962]. Cho một số nguyên tố $p$, một đặc trưng $\chi \neq \chi_0$ modulo $p$, một số nguyên $r \ge 1$ và $\varepsilon > 0$. Khi đó tổng của $\chi(n)$ theo $N$ số nguyên liên tiếp $n$ là $O_{\varepsilon, r}(N^{1 - \frac1r} \, p^{\frac{r + 1}{4r^2} + \varepsilon})$. Ta phát biểu điều này mà không chứng minh. Với $N = p^{1/4 + \delta}$ và $r$ lớn, nó tốt hơn cận tầm thường.

::: check chk:anex-complete
1. Tính $S(1, 1; 5)$ từ định nghĩa.
2. Tổng $\hat g(h)$ nào xuất hiện trong @lem:anex-completion với $g(n) = e(\frac{n^2}{q})$, và độ lớn của nó là bao nhiêu khi $q$ là một số nguyên tố lẻ?
:::
