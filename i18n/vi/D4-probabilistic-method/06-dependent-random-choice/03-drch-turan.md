---
title: Số Turán của đồ thị hai phía
source: content/D4-probabilistic-method/06-dependent-random-choice/03-drch-turan.md
source_hash: "4f09642b"
translator: agent
reviewed_by: ""
---

[[extremal-number|Số cực trị]] $\operatorname{ex}(n, H)$ là số cạnh lớn nhất của một đồ thị có $n$ đỉnh và không có [[subgraph|đồ thị con]] nào đẳng cấu với $H$ (@def:tur-extremal-number). Với $H$ hai phía, nó là $o(n^2)$. Cận của Kővári, Sós và Turán (@thm:tur-kst) cho
$$ \operatorname{ex}(n, K_{s,t}) \le \frac{1}{2} (t - 1)^{1/s} \, n^{2 - 1/s} + \frac{(s - 1) \, n}{2} , $$
và với chu trình độ dài 4, $\operatorname{ex}(n, C_4) = (\frac{1}{2} + o(1)) \, n^{3/2}$ (@thm:tur-c4). Lựa chọn ngẫu nhiên phụ thuộc cho số mũ $2 - 1/r$ với mọi đồ thị hai phía trong đó các đỉnh ở một phần có bậc không quá $r$.

::: theorem thm:drch-turan-bipartite (Đồ thị hai phía có bậc bị chặn ở một phía) {lean="none: rests on lem:drch-embedding and subgraph containment; the proof is long"}
Cho $H$ là một đồ thị hai phía với hai phần $A$ và $B$, trong đó $a = \lvert A \rvert \ge 1$ và $b = \lvert B \rvert$, và đặt $h = a + b$. Cho $r \ge 1$, và giả sử mỗi đỉnh của $B$ có không quá $r$ đỉnh kề. Khi đó mỗi đồ thị có $n$ đỉnh và ít nhất $h \, n^{2 - 1/r}$ cạnh đều chứa $H$. Vậy
$$ \operatorname{ex}(n, H) < h \, n^{2 - 1/r} . $$
:::

Chứng minh dùng @lem:drch-embedding: nếu mỗi $r$ đỉnh của một tập $U$ với $\lvert U \rvert \ge \max(a, r)$ có ít nhất $a + b$ đỉnh kề chung thì $G$ chứa $H$. Chứng minh tham lam của bổ đề này ở @sec:drch-embedding không dùng định lý.

::: proof
Trước hết giả sử $r > a$. Mỗi đỉnh của $B$ có không quá $a$ đỉnh kề, và $h \, n^{2 - 1/r} \ge h \, n^{2 - 1/a}$. Vậy trường hợp với $a$ thay cho $r$ cho ta khẳng định. Từ đây trở đi $r \le a$.

Cho $G$ có $n$ đỉnh và ít nhất $h \, n^{2 - 1/r}$ cạnh. Bậc trung bình của nó là $d \ge 2h \, n^{1 - 1/r}$. Áp dụng @thm:drch-lemma với $t = r$ và $m = h$. Khi đó $d^r / n^{r - 1} \ge (2h)^r$, và $\binom{n}{r} \le n^r / r!$ cho
$$ \frac{d^r}{n^{r-1}} - \binom{n}{r} \left( \frac{h}{n} \right)^r \ge (2h)^r - \frac{h^r}{r!} = h^r \left( 2^r - \frac{1}{r!} \right) \ge h^r \ge h . $$
Vậy $G$ có một tập $U$ với $\lvert U \rvert \ge h \ge a \ge r$ trong đó mỗi $r$ đỉnh có ít nhất $h = a + b$ đỉnh kề chung. Theo @lem:drch-embedding, $G$ chứa $H$.
:::

Định lý cũng suy ra từ một kết quả trước đó của Füredi [@furedi1991]. Chứng minh trên, bằng lựa chọn ngẫu nhiên phụ thuộc, là của Alon, Krivelevich và Sudakov [@alonkrivelevichsudakov2003]. Số mũ là tốt nhất có thể với mỗi $r$. Với $H = K_{r, r! + 1}$, mỗi đỉnh của $B$ có bậc $r$, và các đồ thị chuẩn của Kollár, Rónyai và Szabó cho thấy $\operatorname{ex}(n, H)$ có cấp $n^{2 - 1/r}$ [@foxsudakov2011, Section 3.1].

::: example ex:drch-turan-small (Ba đồ thị nhỏ)
Chu trình độ dài 4 là $K_{2,2}$, với $a = b = 2$ và $r = 2$. Định lý cho $\operatorname{ex}(n, C_4) < 4 n^{3/2}$, gấp 8 lần giá trị thật. Hình lập phương $Q_3$ có hai phần 4 đỉnh, mỗi đỉnh bậc 3, nên $\operatorname{ex}(n, Q_3) < 8 n^{5/3}$. Chu trình độ dài 6 có hai phần 3 đỉnh, mỗi đỉnh bậc 2, nên $\operatorname{ex}(n, C_6) < 6 n^{3/2}$.
:::

@fig:drch-turan cho thấy định lý cách cận của Kővári, Sós và Turán bao xa. Số mũ như nhau, và tỉ số dần tới một hằng số.

::: figure fig:drch-turan {fig=d4-drch-turan width=1}
Tỉ số giữa cận của @thm:drch-turan-bipartite và cận của @thm:tur-kst, theo $\log_{10} n$. Với $K_{2,2}$, tỉ số là $4 n^{3/2} / (\frac{1}{2} n^{3/2} + \frac{1}{2} n)$, và nó tăng từ $6.08$ tại $n = 10$ về phía 8. Với $K_{3,3}$, tỉ số là $6 n^{5/3} / (\frac{1}{2} 2^{1/3} n^{5/3} + n)$, và nó tăng từ $7.10$ về phía $9.52$.
:::

## Lại cận của Kővári, Sós và Turán

Với $K_{s,t}$, bổ đề cho cận một cách trực tiếp, không cần bước nhúng, và với một hằng số gần với hằng số của @thm:tur-kst.

::: proposition prop:drch-kst-again (Đồ thị hai phía đầy đủ bằng lựa chọn ngẫu nhiên phụ thuộc) {lean="none: rests on thm:drch-lemma with real estimates; the proof is long"}
Cho $1 \le s \le t$. Mỗi đồ thị có $n$ đỉnh và ít nhất
$$ \frac{1}{2} \left( \frac{t^s}{s!} + s \right)^{1/s} n^{2 - 1/s} $$
cạnh đều chứa $K_{s,t}$.
:::

::: proof
Đặt $c = (t^s / s! + s)^{1/s}$. Bậc trung bình là $d \ge c \, n^{1 - 1/s}$, nên $d^s / n^{s - 1} \ge c^s = t^s / s! + s$. Áp dụng @thm:drch-lemma với $s$ đỉnh ngẫu nhiên, $r = s$, $m = t$ và $a = s$. Vì $\binom{n}{s} (t/n)^s \le t^s / s!$, điều kiện @eq:drch-condition được thỏa. Vậy $G$ có một tập $U$ gồm ít nhất $s$ đỉnh trong đó mỗi $s$ đỉnh có ít nhất $t$ đỉnh kề chung. Lấy $s$ đỉnh của $U$, và $t$ đỉnh kề chung của chúng. Không đỉnh nào kề với chính nó, nên các đỉnh kề chung nằm ngoài $s$ đỉnh kia. Các $s + t$ đỉnh này cùng các cạnh giữa hai nhóm tạo thành một $K_{s,t}$.
:::

Với $s = t = 2$, hằng số là $1$, so với $\frac{1}{2}$ trong @thm:tur-kst, và với $s = t = 3$ nó là $0.979$, so với $0.630$. Vậy mệnh đề mất một thừa số khoảng 2, trong khi @thm:drch-turan-bipartite có $s + t$ ở chỗ hằng số.

::: check chk:drch-turan
1. Vì sao chứng minh của @thm:drch-turan-bipartite lấy $m = a + b$ mà không lấy $m = a$?
2. Chứng minh của @prop:drch-kst-again dùng $a = s$, chứ không phải $a = 1$, ở đâu?
3. Áp dụng @thm:drch-turan-bipartite cho đường đi có 3 đỉnh, với đỉnh giữa nằm trong $A$. Định lý cho cận nào, và giá trị thật là bao nhiêu?
:::
