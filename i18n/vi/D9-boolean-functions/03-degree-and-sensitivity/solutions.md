---
title: "Lời giải"
source: content/D9-boolean-functions/03-degree-and-sensitivity/solutions.md
source_hash: "5153d9e8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsen-opening

1. Lấy bốn điểm chẵn và thêm $(-1, 1, 1)$. Ba đỉnh kề của nó, $(1, 1, 1)$, $(-1, -1, 1)$ và $(-1, 1, -1)$, đều là điểm chẵn, nên cả ba đều thuộc tập.
2. Đỉnh còn thiếu của hình vuông đối diện với một trong ba đỉnh đã chọn. Cả hai đỉnh kề của đỉnh đó đều được chọn. Vậy $h(2) = 2$, vì $2^{2-1} + 1 = 3$.
3. $\lceil \sqrt{16} \rceil = 4$ và $\frac{1}{2} \log_2 16 = 2$.
:::

::: answer chk:dsen-trees

1. $\mathrm{AND}_2$ chỉ bằng $-1$ tại $(-1, -1)$, và tại đó cần cả hai bit, nên $C^1 = 2$. Tại một điểm có $f = 1$, một bit $x_i = 1$ cố định giá trị, nên $C^0 = 1$. Một cây độ sâu 1 tính một hàm của một bit, nên $D = 2$.
2. $\{2, 3\}$: hai phiếu $-1$ cố định giá trị $-1$. Không tập nào có kích thước 1 dùng được, vì hai phiếu còn lại có thể bằng $1$.
3. Không quá 3, vì $\deg f \le D(f)$. $\mathrm{Maj}_3$ và hàm chẵn lẻ $x_1 x_2 x_3$ đạt giá trị đó.
:::

::: answer chk:dsen-sensitivity

1. Tại $(-1, -1, -1)$, cả ba bit đều nhạy. Tại ba điểm có đúng một tọa độ bằng $1$, tọa độ đó nhạy. Tại bốn điểm còn lại, không bit nào nhạy. Trung bình là $\frac{3 + 3}{8} = \frac{3}{4} = \mathbf{I}[\mathrm{AND}_3]$.
2. $\{1\}$ và $\{2\}$. Giá trị tại $(1, 1, -1)$ là $x_2 = 1$. Đổi $x_2$ cho $-1$, và đổi $x_1$ cho $x_3 = -1$.
3. $\mathrm{bs} \le C \le s \cdot \mathrm{bs}$ cho $3 \le C(f) \le 6$.
:::

::: answer chk:dsen-degree

1. $\mathrm{AND}_3 = 1 - \frac{1}{4} (1 - x_1)(1 - x_2)(1 - x_3)$, nên các hệ số là $\frac{3}{4}$, rồi $\frac{1}{4}$ tại các tập một phần tử, $-\frac{1}{4}$ tại các cặp và $\frac{1}{4}$ tại $\{1, 2, 3\}$. Bậc bằng 3, và mọi hệ số đều là bội của $2^{1-3} = \frac{1}{4}$.
2. Không. Theo @thm:dsen-nisan-szegedy, hàm đó phụ thuộc vào không quá $2 \cdot 2^{1} = 4$ tọa độ.
3. Các giá trị là $2, 0, 0, -2$, nên $p \ne 0$ trên một nửa số điểm, và $\frac{1}{2} \ge 2^{-1}$.
:::

::: answer chk:dsen-markov

1. Các giá trị tại $k = 0, 1, 2, 3$ là $1, 1, -1, -1$. Với $t = k - \frac{3}{2}$, các giá trị là hàm lẻ theo $t$, nên $P = at + bt^3$. Các điều kiện tại $t = -\frac{1}{2}$ và $t = -\frac{3}{2}$ cho $b = \frac{2}{3}$ và $a = -\frac{13}{6}$. Vậy $P(k) = \frac{2}{3} (k - \frac{3}{2})^3 - \frac{13}{6} (k - \frac{3}{2})$, bậc $3 = \deg \mathrm{Maj}_3$.
2. $T_2 = 2x^2 - 1$ và $T_3 = 4x^3 - 3x$. Khi đó $T_2'(1) = 4$ và $T_3'(1) = 12 - 3 = 9$.
3. $\mathrm{bs}(f) \le 8$. @thm:dsen-nisan-szegedy cho không quá 4 tọa độ thiết yếu. Mỗi khối nhạy trong các khối nhạy rời nhau chứa một tọa độ thiết yếu, nên $\mathrm{bs}(f) \le 4$, và cận này tốt hơn.
:::

::: answer chk:dsen-signs

1. Các số $5$ và $7$ có $u = (1, 0, 1)$ và $(1, 1, 1)$. Chúng khác nhau ở tọa độ 2, và $u_3 = 1$, nên dấu là $-1$. Trong $A_3$, hàng của số $5$ có $-1$ ở cột của số $7$.
2. $2$ và $-2$, mỗi trị riêng $8$ lần.
3. $A_2 v = (2, 1 + \sqrt{2}, 1 + \sqrt{2}, 0)$, và vectơ này không phải là một bội của $v$: tỉ số của hai thành phần đầu khác nhau. Vectơ $(\sqrt{2}, 1, 1, 0)$ biến thành $(2, \sqrt{2}, \sqrt{2}, 0)$, tức là $\sqrt{2}$ lần chính nó.
:::

::: answer chk:dsen-huang

1. $2^3 + 1 = 9$ đỉnh, và có một đỉnh có ít nhất $\sqrt{4} = 2$ đỉnh kề trong $H$.
2. $\lambda_{8 - 5 + 1}(A) = \lambda_4(A)$.
3. Hai điểm chẵn bất kỳ khác nhau ở hai tọa độ, nên các phần tử giữa bốn điểm đều bằng $0$. Ở đây $m = 4$, nên bổ đề chỉ cho $\lambda_1(A_H) = 0 \ge \lambda_5(A_3) = -\sqrt{3}$.
:::

::: answer chk:dsen-equivalence

1. $g = \chi_{[n]}^2 = 1$, nên $H$ là cả hình lập phương, với $2^n \ne 2^{n-1}$ điểm. Điều này phù hợp với $\deg \chi_{[n]} = n$.
2. $\deg f \le 9$ và $\mathrm{bs}(f) \le 2 \cdot 81 = 162$. Với cận của Tal, $\mathrm{bs}(f) \le 81$.
3. $\mathrm{OR}_n = -1 + 2 \cdot 1_{\{(1, \dots, 1)\}}$ cho $\sum_x f \chi_{[n]} = 2$, nên $|H| = 2^{n-1} + 1$. Điểm $(1, \dots, 1)$ có $g = 1$. Mỗi đỉnh kề $y$ có $f(y) = -1$ và $\chi_{[n]}(y) = -1$, nên $g(y) = 1$, và cả $n$ đỉnh kề đều thuộc $H$.
:::

## Bài tập

::: solution exr:dsen-and
Tại $(-1, \dots, -1)$, mỗi bit đều nhạy, nên $s = \mathrm{bs} = n$, vì $s \le \mathrm{bs} \le n$. Điểm “đúng” duy nhất cần cả $n$ bit, nên $C^1 = n$, và tại một điểm “sai”, một tọa độ bằng $1$ là đủ, nên $C^0 = 1$. Khi đó $n = C \le D \le n$. Từ $\mathrm{AND}_n = 1 - 2^{1-n} \prod_i (1 - x_i)$, hệ số bậc cao nhất là $(-1)^{n+1} 2^{1-n} \ne 0$, nên $\deg = n$.
:::

::: solution exr:dsen-parity
Đặt $k = |S|$. Tại mọi điểm, mỗi $i \in S$ đều nhạy và không $i$ nào khác nhạy, nên $s = k$. Một khối nhạy phải chứa một phần tử của $S$, nên $\mathrm{bs} \le k$, và $\mathrm{bs} = k$. Một tập $T$ là một chứng chỉ khi và chỉ khi $T \supseteq S$, nên $C^0 = C^1 = C = k$. Đọc các bit của $S$ cho $D \le k$, và $D \ge C = k$. Cuối cùng, $\deg \chi_S = k$, và $\mathbf{I}[\chi_S] = k$.
:::

::: solution exr:dsen-address
Tại một điểm bất kỳ, chỉ $k$ bit địa chỉ và bit dữ liệu $y_a$ được đọc là có thể nhạy, nên $s \le k + 1$. Lấy $y_a = 1$ và mọi bit dữ liệu khác bằng $-1$. Đổi một bit địa chỉ thì chọn một bit dữ liệu bằng $-1$, và đổi $y_a$ thì đổi giá trị, nên $s = k + 1$. Đọc địa chỉ rồi đọc $y_a$ cho $D \le k + 1$, và $D \ge s$. Phép thử `TestTextNumbers` xác nhận $s = D = \deg = k + 1$ với $k = 1, 2, 3$.
:::

::: solution exr:dsen-influence-sensitivity
$\mathbf{I}[f]$ là trung bình của các số $s(f, x)$, và mọi số này đều không quá $s(f)$. Trung bình của các số không quá $M$ bằng $M$ khi và chỉ khi mọi số đều bằng $M$. Với $\chi_S$, $s(\chi_S, x) = |S|$ tại mọi điểm. Với $\mathrm{Maj}_3$, $s(f, (1, 1, 1)) = 0 < 2 = s(f)$, và quả thật $\mathbf{I} = \frac{3}{2}$.
:::

::: solution exr:dsen-tree-coefficients
Với một lá $\ell$ có giá trị $b_\ell$, đặt $P_\ell(x) = \prod (1 + a x_i)/2$, lấy tích theo các câu hỏi $x_i$ với các câu trả lời $a$ trên đường đi đến lá đó. Khi đó $P_\ell(x) = 1$ nếu $x$ đi theo đường đi này và bằng $0$ trong trường hợp ngược lại, và $f = \sum_\ell b_\ell P_\ell$. Một tích của $d_\ell \le d$ thừa số, mỗi thừa số có các hệ số trong $\frac{1}{2} \mathbb{Z}$, có các hệ số trong $2^{-d_\ell} \mathbb{Z} \subseteq 2^{-d} \mathbb{Z}$, kể cả sau khi dùng quy tắc $x_i^2 = 1$. @prop:dsen-granularity mạnh hơn: nó cho các bội của $2^{1 - \deg f}$, và $\deg f \le d$.
:::

::: solution exr:dsen-equal
Tại một điểm mà không phải mọi bit đều bằng nhau, hai tọa độ có giá trị khác nhau tạo thành một chứng chỉ. Một tọa độ thì không đủ, vì mọi tọa độ khác đều có thể nhận giá trị của nó. Vậy $C^0 = 2$. Tại một điểm có mọi bit bằng nhau, một tập thiếu một tọa độ $i$ không phải là chứng chỉ: hãy đổi $x_i$. Vậy $C^1 = n$, và $C = n$. Khi đó $n = C \le D \le n$.
:::

::: solution exr:dsen-degree-one
Viết $f = a + \sum_i b_i x_i$. Theo @prop:dsen-granularity với $d = 1$, các hệ số là số nguyên. Theo @thm:wcub-parseval, $a^2 + \sum_i b_i^2 = 1$. Vậy đúng một hệ số bằng $\pm 1$ và các hệ số khác bằng $0$. Vì $\deg f = 1$, hệ số đó là một $b_i$ nào đó, và $f = \pm x_i$.
:::

::: solution exr:dsen-degree-two
Viết $f = \frac{1}{2} \big( x_1 (x_2 + x_3) + x_4 (x_2 - x_3) \big)$. Nếu $x_2 = x_3$ thì $f = x_1 x_2$. Nếu $x_2 = -x_3$ thì $f = x_2 x_4$. Vậy $f = \pm 1$. Một vòng lặp qua cả $2^{16}$ bảng với `Degree` và `Relevant` tìm được 24 hàm như vậy; phép thử `TestTextNumbers` kiểm tra số đếm này.
:::

::: solution exr:dsen-minimal-blocks
1. Cho $i \in B$. Khi đó $(x^{\oplus B})^{\oplus \{i\}} = x^{\oplus (B \setminus \{i\})}$, và tại đó $f$ có giá trị $f(x)$. Giá trị này khác $f(x^{\oplus B})$, nên $i$ nhạy tại $x^{\oplus B}$. Do đó $|B| \le s(f, x^{\oplus B}) \le s(f)$.
2. Cho $f = -1$ chỉ tại $(-1, 1, 1)$ và $(-1, -1, -1)$. Tại $x = (1, 1, 1)$, các khối nhạy là $\{1\}$ và $\{1, 2, 3\}$. Không cặp nào nhạy, nên $\{1, 2, 3\}$ là tối tiểu địa phương. Nó chứa $\{1\}$, nên nó không tối tiểu.
:::

::: solution exr:dsen-smallest-degree
Chương trình in ra $1, 2, 2, 2$, và $\lceil \sqrt{n} \rceil = 1, 2, 2, 2$ với $n = 1, 2, 3, 4$. Phép thử `TestSmallestMaxDegree` kiểm tra các giá trị này. Phép duyệt cố định một đỉnh trong tập, vì mọi đỉnh đều có vai trò như nhau.
:::

::: solution exr:dsen-adjacency
$(A \chi_S)(x) = \sum_i \chi_S(x^{\oplus \{i\}})$. Đổi $x_i$ với $i \in S$ thì đổi dấu của $\chi_S$, còn các thay đổi khác thì không, nên tổng bằng $(n - 2|S|) \chi_S(x)$. Có $2^n$ đặc trưng và chúng trực giao với nhau, nên trị riêng $n - 2k$ có bội $\binom{n}{k}$. Với $n$ lẻ, các trị riêng ít nhất bằng $1$ là các trị riêng có $k \le \frac{n-1}{2}$, và có $2^{n-1}$ trị riêng như vậy, nên $\lambda_{2^{n-1}}(A) = 1$. Với $n$ chẵn, có ít hơn $2^{n-1}$ trị riêng ít nhất bằng $2$, và có nhiều hơn $2^{n-1}$ trị riêng ít nhất bằng $0$, nên $\lambda_{2^{n-1}}(A) = 0$. Vậy tính đan xen và cận theo tổng của một hàng chỉ cho một đỉnh có bậc ít nhất 1 hoặc 0. Kết quả này còn xa $\sqrt{n}$.
:::

::: solution exr:dsen-monotone
Ta luôn có $s \le \mathrm{bs} \le C$, nên ta chỉ ra $C \le s$. Cho $f(x) = 1$; trường hợp $f(x) = -1$ suy ra khi xét $-f(-x)$, một hàm tăng có cùng các số đo. Đặt $T = \{i : x_i = 1\}$. Nếu $S$ là một chứng chỉ tại $x$ thì $S \cap T$ cũng vậy. Thật vậy, cho $y$ trùng với $x$ trên $S \cap T$, và đặt các tọa độ của $y$ trong $S \setminus T$ bằng $-1$. Ta được một điểm $y' \le y$ trùng với $x$ trên $S$, nên $1 = f(y') \le f(y)$. Vậy một chứng chỉ nhỏ nhất $S$ nằm trong $T$.

Cho $z$ bằng $1$ trên $S$ và bằng $-1$ ở các chỗ khác. Khi đó $f(z) = 1$. Với $i \in S$, tập $S \setminus \{i\}$ không phải là chứng chỉ, nên có một $y$ trùng với $x$ trên $S \setminus \{i\}$ và có $f(y) = -1$. Lúc này $z^{\oplus \{i\}} \le y$, nên $f(z^{\oplus \{i\}}) = -1$. Vậy mỗi $i \in S$ đều nhạy tại $z$, và $s(f) \ge |S| = C(f, x)$.
:::

::: solution exr:dsen-rubinstein
1. Cho một khối là “sai”, với tập $T$ gồm các tọa độ bằng $-1$. Đổi $i$ làm khối thành “đúng” khi $T \triangle \{i\}$ là một cặp $P$. Nếu $|T| = 1$ thì $P$ là cặp chứa phần tử của $T$, và $i$ là phần tử còn lại của cặp đó. Nếu $|T| = 3$ thì $T$ chứa đúng một cặp, và $i$ là phần tử thứ ba. Trong các trường hợp khác, không $i$ nào dùng được. Vậy mỗi khối có không quá một tọa độ nhạy.
2. Nếu hai khối là “đúng” thì không thay đổi nào của một bit làm $f$ thành “sai”, nên $s(f, x) = 0$. Nếu một khối là “đúng” thì chỉ $2k$ tọa độ của nó có thể nhạy, và mọi tọa độ đó đều nhạy.
3. Mỗi khối trong $2k$ khối có $k$ cặp, và đổi một cặp tại $(1, \dots, 1)$ làm khối của cặp đó thành “đúng”. Đó là $2k^2$ khối nhạy rời nhau. Cùng với phần 1 và phần 2, $s(f) = 2k$, nên $\mathrm{bs}(f) \ge 2k^2 = s(f)^2 / 2$. Phép thử `TestRubinstein` tìm được đúng $\mathrm{bs} = 2k^2$ với $k = 1, 2$.
:::

::: solution exr:dsen-second-signing
1. Một hình vuông theo các hướng $i < j$ có các đỉnh $u$, $u + e_i$, $u + e_j$ và $u + e_i + e_j$. Hai cạnh theo hướng $i$ xuất phát từ $u$ và $u + e_j$. Các số mũ $u_1 + \dots + u_{i-1}$ của chúng bằng nhau, vì $j > i$. Hai cạnh theo hướng $j$ xuất phát từ $u$ và $u + e_i$, và các số mũ của chúng khác nhau $1$ đơn vị, vì $i < j$. Vậy tích của bốn dấu bằng $-1$.
2. Phần tử của $B^2$ tại $(u, w)$ là $\sum_v B_{uv} B_{vw}$. Với $u = w$, nó là số đỉnh kề, tức là $n$. Nếu $u$ và $w$ khác nhau ở một số lẻ tọa độ, hoặc ở nhiều hơn 2 tọa độ, thì chúng không có đỉnh kề chung. Nếu chúng khác nhau ở hai tọa độ thì chúng có hai đỉnh kề chung, và bốn đỉnh tạo thành một hình vuông. Hai tích các dấu trái dấu nhau, vì tích của bốn dấu bằng $-1$. Vậy phần tử bằng $0$.
:::

::: solution exr:dsen-symmetric
Đặt $f(x) = F(k)$ tại các điểm có $k$ tọa độ bằng $-1$. Vì $F$ không phải hàm hằng, $F(k) \ne F(k + 1)$ với một $k$ nào đó. Tại một điểm có $k$ tọa độ bằng $-1$, $n - k$ tọa độ bằng $1$ đều nhạy. Tại một điểm có $k + 1$ tọa độ bằng $-1$, $k + 1$ tọa độ này đều nhạy. Vậy $s(f) \ge \max(n - k, k + 1) \ge \frac{n + 1}{2}$.
:::

::: solution exr:dsen-subcube
1. Hình lập phương con là một bản sao của $Q_k$, và ma trận con có $\pm 1$ đúng trên các cạnh của nó. Mỗi hình vuông của hình lập phương con là một hình vuông của $Q_n$, nên nó có một số lẻ dấu trừ theo lập luận trước @fig:dsen-signs. Theo phần 2 của @exr:dsen-second-signing cho $Q_k$, bình phương của ma trận con bằng $kI$.
2. Cho $z$ có phần trên là $y$ và phần dưới là $0$. Theo @eq:dsen-signed, $A_n z$ có phần trên là $A_{n-1} y$ và phần dưới là $y$. Nếu $A_n z = \sqrt{n} z$ thì các phần dưới cho $y = 0$. Không gian của các $z$ như vậy có số chiều $2^{n-1}$, và không gian riêng cũng vậy. Hai không gian con có các số chiều này trong một không gian số chiều $2^n$ không nhất thiết có chung một vectơ khác không. Thêm một điểm thì tổng các số chiều bằng $2^n + 1$, và khi đó chúng phải có chung một vectơ khác không.
:::

::: solution exr:dsen-prime
1. $k! \binom{p-1}{k} = \prod_{j=1}^k (p - j) \equiv (-1)^k k! \pmod{p}$, và $k!$ khả nghịch theo môđun $p$ với $k < p$.
2. $\chi_{[n]}(x) = (-1)^k$ tại các điểm có $k$ tọa độ bằng $-1$. Vậy $2^n \hat{f}([n]) = \sum_x f(x) \chi_{[n]}(x) = \sum_k (-1)^k \binom{n}{k} F(k)$, một số nguyên. Theo phần 1, $(-1)^k \binom{n}{k} \equiv 1$, nên tổng $\equiv \sum_{k=0}^{p-1} F(k)$.
3. Nếu $m$ trong $p$ giá trị bằng $-1$ thì tổng bằng $p - 2m$ với $1 \le m \le p - 1$. Vì $p$ lẻ, $p$ chia hết $p - 2m$ chỉ khi $p$ chia hết $m$, mà điều này sai. Vậy $\hat{f}([n]) \ne 0$ và $\deg f = n$.

Buhrman và de Wolf phát biểu kết quả này như một phần của Định lý 19 của họ, do J. von zur Gathen và J. Roche [@buhrmandewolf2002], [@vonzurgathenroche1997]. Cùng định lý đó cho $\deg f = n - O(n^{0.548})$ với mọi hàm đối xứng $f$ không phải hàm hằng. Các bước ở trên là của chúng tôi.
:::

::: solution exr:dsen-lean-signed
So sánh hai ma trận theo từng phần tử. Mỗi phần tử của tích là một tổng của bốn tích.

```lean
example : A2 * A2 = (2 : ℤ) • (1 : Matrix (Fin 4) (Fin 4) ℤ) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [A2, Matrix.mul_apply, Fin.sum_univ_four]
```
:::
