---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/08-symmetric-group/solutions.md
source_hash: "b1f6a485"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:symr-opening
1. Các phân hoạch là $(6)$, $(5, 1)$, $(4, 2)$, $(4, 1, 1)$, $(3, 3)$, $(3, 2, 1)$, $(3, 1^3)$, $(2, 2, 2)$, $(2, 2, 1, 1)$, $(2, 1^4)$ và $(1^6)$. Các hoán vị có những kiểu này là $(1\ 2\ 3\ 4\ 5\ 6)$, $(1\ 2\ 3\ 4\ 5)$, $(1\ 2\ 3\ 4)(5\ 6)$, $(1\ 2\ 3\ 4)$, $(1\ 2\ 3)(4\ 5\ 6)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3)$, $(1\ 2)(3\ 4)(5\ 6)$, $(1\ 2)(3\ 4)$, $(1\ 2)$ và $1$.
2. Ở đây $m_3 = 1$ và $m_1 = 3$, nên $z_{(3, 1^3)} = 3 \cdot 1! \cdot 1^3 \cdot 3! = 18$. Lớp của $(1\ 2\ 3)$ có $720/18 = 40$ phần tử.
3. Các cột của $(4, 2, 1)$ có độ dài $3, 2, 1, 1$, nên $(4, 2, 1)' = (3, 2, 1, 1)$.
:::

::: answer chk:symr-young-modules
1. Một tabloid có dạng $(3, 2)$ được xác định bởi hàng thứ hai của nó, nên $\dim M^{(3, 2)} = \binom{5}{2} = 10$. Tabloid được $(1\ 2)$ giữ cố định khi hàng thứ hai của nó là $\{1, 2\}$ hoặc một cặp lấy từ $\{3, 4, 5\}$. Vậy $\xi^{(3, 2)}((1\ 2)) = 1 + 3 = 4$.
2. Ở đây $\xi^{(n - 1, 1)} = \pi$, đặc trưng hoán vị của $S_n$ trên $n$ điểm. Với $n \ge 2$, $S_n$ đưa một cặp điểm phân biệt bất kỳ tới mọi cặp như thế khác, nên tác động này bắc cầu kép. Theo @thm:indr-doubly-transitive, $\chi = \pi - 1$ bất khả quy.
3. Một tabloid được $\sigma$ giữ cố định thì mỗi chu trình của $\sigma$ nằm trọn trong một hàng. Một chu trình dài hơn $\lambda_1$ không vừa với hàng nào, nên không có tabloid nào bất động.
:::

::: answer chk:symr-dominance
1. Các cột của $(4, 1, 1)$ có độ dài $3, 1, 1, 1$, nên $(4, 1, 1)' = (3, 1, 1, 1)$. Các tổng riêng của $(3, 3)$ là $3, 6$, và của $(3, 1, 1, 1)$ là $3, 4, 5, 6$. Vậy $(3, 3) \trianglerighteq (4, 1, 1)'$. Theo @prop:symr-dominance-transpose, điều này tương đương với $(4, 1, 1) \trianglerighteq (3, 3)' = (2, 2, 2)$, với các tổng riêng $4, 5, 6$ so với $2, 4, 6$.
2. Không có. Hàng đầu tiên của $t$ có $3$ số, và chúng phải nằm trong $3$ cột khác nhau của $s$. Nhưng $s$ chỉ có $2$ cột. Điều này khớp với phần 1 của @lem:symr-row-column, vì $(2, 2) \not\trianglerighteq (3, 1)$.
3. Cho $\lambda \ne (n)$. Khi đó $\lambda_1 \le n - 1$, và $\lambda_1 + \dots + \lambda_i \le n$ với mỗi $i$. Các tổng riêng của $(n - 1, 1)$ là $n - 1$ rồi đến $n$. Vậy mỗi tổng riêng của $(n - 1, 1)$ ít nhất bằng tổng riêng tương ứng của $\lambda$.
:::

::: answer chk:symr-characters
1. Ở đây $(2, 1, 1) = (3, 1)'$, nên phần 3 của @thm:symr-unique-common cho $\langle \xi^{(3, 1)}, \varepsilon\xi^{(2, 1, 1)} \rangle = 1$. Tiếp theo $(3, 1) = (2, 1, 1)'$, và $(2, 1, 1) \not\trianglerighteq (2, 2)$, nên phần 2 cho $\langle \xi^{(2, 2)}, \varepsilon\xi^{(3, 1)} \rangle = 0$.
2. Theo @prop:symr-conjugate, $\chi^\lambda$ triệt tiêu tại mọi hoán vị lẻ đúng khi $\chi^\lambda = \varepsilon\chi^\lambda = \chi^{\lambda'}$, tức là khi $\lambda = \lambda'$. Phân hoạch tự liên hợp duy nhất của $5$ là $(3, 1, 1)$.
3. Các cột của $(n - 1, 1)$ có độ dài $2, 1, \dots, 1$, nên $(n - 1, 1)' = (2, 1^{n - 2})$. Theo @prop:symr-conjugate, $\chi^{(2, 1^{n - 2})} = \varepsilon\chi^{(n - 1, 1)} = \varepsilon(\pi - 1)$.
:::

::: answer chk:symr-tables
1. Các ma trận có các hàng $(2, 0, 0), (0, 1, 1)$, các hàng $(1, 1, 0), (1, 0, 1)$, các hàng $(1, 0, 1), (1, 1, 0)$ và các hàng $(0, 1, 1), (2, 0, 0)$. Vậy có $4$ ma trận, và $\langle \xi^{(2, 2)}, \xi^{(2, 1, 1)} \rangle = 4$ theo @prop:symr-gram.
2. Chỉ các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$ cho số hạng khác không, nên $\langle \xi^{(3, 1, 1)}, \chi^{(4, 1)} \rangle = \frac{1}{120}(20 \cdot 4 + 10 \cdot 6 \cdot 2 + 20 \cdot 2 \cdot 1) = \frac{240}{120} = 2$.
3. Vì $(2, 2, 1) = (3, 2)'$, @prop:symr-conjugate cho $\chi^{(2, 2, 1)}((1\ 2)) = -\chi^{(3, 2)}((1\ 2)) = -1$.
:::

::: answer chk:symr-lattice
1. Các góc của $(3, 2, 1)$ cho $f^{(3, 2, 1)} = f^{(3, 2)} + f^{(3, 1, 1)} + f^{(2, 2, 1)} = 5 + 6 + 5 = 16$.
2. Với hàng đầu tiên viết trước vạch ngăn, các cách điền là $1\,2\,3 \mid 4\,5$, $1\,2\,4 \mid 3\,5$, $1\,2\,5 \mid 3\,4$, $1\,3\,4 \mid 2\,5$ và $1\,3\,5 \mid 2\,4$.
3. Một hoán vị có bình phương bằng $1$ là tích của các chuyển vị rời nhau. Có $1$ hoán vị không có chuyển vị nào, $\binom{5}{2} = 10$ hoán vị có một chuyển vị, và $15$ hoán vị có hai chuyển vị, vì có $5$ cách chọn điểm bất động và $3$ cách ghép cặp bốn điểm còn lại. Vậy có $26$ hoán vị như thế.
:::

::: answer chk:symr-alternating
1. Các phân hoạch của $8$ thành các phần lẻ đôi một khác nhau là $(7, 1)$ và $(5, 3)$. Móc có độ dài $7$ có tay $3$ và chân $3$, và móc tiếp theo có độ dài $1$ là một ô. Vậy $(7, 1)$ cho $(4, 2, 1, 1)$. Tương tự $(5, 3)$ cho $(3, 3, 2)$. Cả hai đều tự liên hợp.
2. Các phân hoạch của $7$ thành các phần lẻ đôi một khác nhau chỉ có $(7)$, nên $(4, 1, 1, 1)$ là phân hoạch tự liên hợp duy nhất của $7$. $14$ phân hoạch còn lại của $7$ tạo thành $7$ cặp. Vậy $A_7$ có $7 + 2 = 9$ đặc trưng bất khả quy.
3. Phân hoạch $(3, 2, 1)$ tự liên hợp, nên $\chi^{(3, 2, 1)} = \varepsilon\chi^{(3, 2, 1)}$ theo @prop:symr-conjugate. Tại $(1\ 2)$ điều này nói rằng $\chi^{(3, 2, 1)}((1\ 2)) = -\chi^{(3, 2, 1)}((1\ 2))$, nên giá trị đó bằng $0$.
:::

## Bài tập

::: solution exr:symr-five-classes
Các phân hoạch của $5$ và cỡ lớp $120/z_\lambda$ như sau: $(5)$ với $120/5 = 24$; $(4, 1)$ với $120/4 = 30$; $(3, 2)$ với $120/6 = 20$; $(3, 1, 1)$ với $120/6 = 20$; $(2, 2, 1)$ với $120/8 = 15$; $(2, 1, 1, 1)$ với $120/12 = 10$; và $(1^5)$ với $120/120 = 1$. Tổng các cỡ là $120$. Một chu trình độ dài $k$ có dấu $(-1)^{k - 1}$, nên một hoán vị là chẵn khi nó có một số chẵn chu trình độ dài chẵn. Các lớp nằm trong $A_5$ là $(5)$, $(3, 1, 1)$, $(2, 2, 1)$ và $(1^5)$, với $24 + 20 + 15 + 1 = 60$ phần tử.
:::

::: solution exr:symr-z-221
Ở đây $m_2 = 2$ và $m_1 = 1$, nên $z_{(2, 2, 1)} = 2^2 \cdot 2! \cdot 1 = 8$. Một hoán vị giao hoán với $\sigma = (1\ 2)(3\ 4)$ đúng khi nó đưa mỗi chu trình của $\sigma$ tới một chu trình của $\sigma$ có cùng độ dài. Vậy nó giữ cố định $5$ và hoán vị hai tập $\{1, 2\}$ và $\{3, 4\}$. Tâm hóa tử là
$$ \{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3), (1\ 3\ 2\ 4), (1\ 4\ 2\ 3)\}, $$
với $8$ phần tử. Lớp của $\sigma$ có $120/8 = 15$ phần tử.
:::

::: solution exr:symr-dim-m32
Một tabloid có dạng $(3, 2)$ được xác định bởi hàng thứ hai của nó, là một tập gồm $2$ trong $5$ số. Vậy $\dim M^{(3, 2)} = \binom{5}{2} = 10$. Một tabloid được $\sigma$ giữ cố định đúng khi hàng thứ hai của nó là hợp của các chu trình của $\sigma$. Ta đếm các hợp có tổng độ dài $2$ như vậy theo thứ tự $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3\ 4)$, $(1\ 2\ 3\ 4\ 5)$.

- Với $1$, cả $10$ cặp.
- Với $(1\ 2)$, cặp $\{1, 2\}$ và $3$ cặp lấy từ $\{3, 4, 5\}$, nên có $4$.
- Với $(1\ 2)(3\ 4)$, các cặp $\{1, 2\}$ và $\{3, 4\}$, nên có $2$.
- Với $(1\ 2\ 3)$ và với $(1\ 2\ 3)(4\ 5)$, cặp $\{4, 5\}$, nên có $1$.
- Với $(1\ 2\ 3\ 4)$ và $(1\ 2\ 3\ 4\ 5)$, không có cặp nào.

Vậy $\xi^{(3, 2)} = 10, 4, 2, 1, 1, 0, 0$, như trong @sec:symr-tables.
:::

::: solution exr:symr-incomparable
Theo thứ tự từ điển giảm dần, các phân hoạch của $5$ là $(5)$, $(4, 1)$, $(3, 2)$, $(3, 1, 1)$, $(2, 2, 1)$, $(2, 1, 1, 1)$ và $(1^5)$. Mỗi phân hoạch trội hơn phân hoạch đứng sau nó: hãy so sánh các tổng riêng, chẳng hạn $3, 5$ với $3, 4, 5$, và $3, 4, 5$ với $2, 4, 5$. Quan hệ trội có tính bắc cầu, nên danh sách này là một xích, và hai phân hoạch bất kỳ của $5$ đều so sánh được.

Với $6$, ta so sánh các tổng riêng của từng cặp. Có hai cặp không so sánh được. Cặp thứ nhất là $(4, 1, 1)$ và $(3, 3)$, với các tổng riêng $4, 5, 6$ và $3, 6$. Cặp thứ hai là $(3, 1, 1, 1)$ và $(2, 2, 2)$, với các tổng riêng $3, 4, 5, 6$ và $2, 4, 6$. Đây là các liên hợp của cặp thứ nhất, đúng như @prop:symr-dominance-transpose dự đoán. Mọi cặp khác đều so sánh được.
:::

::: solution exr:symr-centralizer-count
Một cách điền các cặp ngoặc cho một hoán vị kiểu $\lambda$, và mỗi hoán vị kiểu $\lambda$ đều đến từ một cách điền nào đó. Hai cách điền cho cùng một hoán vị khi cách này nhận được từ cách kia bằng các thay đổi sau:

- một phép xoay vòng các số bên trong một cặp ngoặc độ dài $i$, với $i$ lựa chọn cho mỗi cặp ngoặc;
- một hoán vị $m_i$ cặp ngoặc độ dài $i$ với nhau, với $m_i!$ lựa chọn.

Các thay đổi này tác động tự do trên các cách điền, và chúng cho mọi cách điền của một hoán vị, vì một hoán vị xác định tập các chu trình của nó và mỗi chu trình có đúng $i$ cách viết. Vậy mỗi hoán vị kiểu $\lambda$ đến từ đúng $\prod_i i^{m_i}m_i! = z_\lambda$ cách điền. Có $n!$ cách điền, nên lớp có $n!/z_\lambda$ phần tử, và tâm hóa tử có cấp $z_\lambda$ theo định lý quỹ đạo và nhóm con ổn định.
:::

::: solution exr:symr-transpose-min
Số $\lambda'_1 + \dots + \lambda'_j$ đếm các ô trong $j$ cột đầu tiên của $\lambda$. Hàng $i$ có $\min(\lambda_i, j)$ ô như thế, nên
$$ \lambda'_1 + \dots + \lambda'_j = \sum_i \min(\lambda_i, j). $$
Với mỗi $r \ge 0$, $\min(\lambda_i, j) \le j$ với $i \le r$ và $\min(\lambda_i, j) \le \lambda_i$ với $i > r$. Vậy tổng không quá $rj + \sum_{i > r}\lambda_i$. Đẳng thức xảy ra khi $r$ là số phần $\lambda_i \ge j$. Điều này chứng minh công thức.

Bây giờ cho $\mu \trianglerighteq \lambda$. Khi đó $\sum_{i > r}\mu_i = n - (\mu_1 + \dots + \mu_r) \le n - (\lambda_1 + \dots + \lambda_r) = \sum_{i > r}\lambda_i$ với mỗi $r$. Vậy $rj + \sum_{i > r}\mu_i \le rj + \sum_{i > r}\lambda_i$, và các giá trị nhỏ nhất theo $r$ thỏa mãn $\mu'_1 + \dots + \mu'_j \le \lambda'_1 + \dots + \lambda'_j$. Điều này đúng với mỗi $j$, nên $\lambda' \trianglerighteq \mu'$. Chiều ngược lại suy ra từ chiều này áp dụng cho $\lambda'$ và $\mu'$, vì $\lambda'' = \lambda$.
:::

::: solution exr:symr-hook-character
Các cột của $(n - 1, 1)$ có độ dài $2, 1, \dots, 1$, nên $(2, 1^{n - 2}) = (n - 1, 1)'$. Theo @prop:symr-conjugate, $\chi^{(2, 1^{n - 2})} = \varepsilon\chi^{(n - 1, 1)} = \varepsilon(\pi - 1)$.

Một chuyển vị giữ cố định $n - 2$ điểm và có dấu $-1$, nên giá trị là $-(n - 3) = 3 - n$. Một $n$-chu trình không giữ cố định điểm nào và có dấu $(-1)^{n - 1}$, nên giá trị là $(-1)^{n - 1}(0 - 1) = (-1)^n$. Với $n = 5$ các giá trị này là $-2$ và $-1$, như trong hàng $\chi^{(2, 1^3)}$ của @fig:symr-s5-table.
:::

::: solution exr:symr-rational-powers
Cho $c$ là một chu trình của $\sigma$ có độ dài $l$. Khi đó $l$ chia hết $m$, nên $k$ nguyên tố cùng nhau với $l$, và $c^k$ lại là một chu trình độ dài $l$ trên cùng các điểm đó. Vậy $\sigma^k$ có cùng kiểu chu trình với $\sigma$, và nó liên hợp với $\sigma$ theo A3, @thm:alt-conjugacy.

Cho $\chi$ là đặc trưng của một biểu diễn $\rho$. Vì $\rho(\sigma)^m = I$, ma trận $\rho(\sigma)$ chéo hóa được với các trị riêng $\eta_1, \dots, \eta_d$ là các căn bậc $m$ của đơn vị. Khi đó $\chi(\sigma^k) = \sum_i \eta_i^k$, và $\chi(\sigma^k) = \chi(\sigma)$ với $k$ nguyên tố cùng nhau với $m$. Gọi $\varphi(m)$ là số các $k \in \{0, \dots, m - 1\}$ nguyên tố cùng nhau với $m$. Vậy
$$ \varphi(m)\chi(\sigma) = \sum_{i = 1}^{d} \; \sum_{\gcd(k, m) = 1} \eta_i^k . $$
Chỉ cần chứng minh rằng $S(\eta) = \sum_{\gcd(k, m) = 1}\eta^k$ là một số nguyên với mỗi căn bậc $m$ của đơn vị $\eta$. Với một ước $e$ của $m$, đặt $A(e) = \sum_{0 \le k < m,\ e \mid k}\eta^k$. Đây là tổng của một cấp số nhân theo $\eta^e$ với $m/e$ số hạng, nên $A(e) = m/e$ nếu $\eta^e = 1$ và $A(e) = 0$ nếu ngược lại. Cho $p_1, \dots, p_r$ là các số nguyên tố chia hết $m$. Theo nguyên lý bao hàm và loại trừ trên các số nguyên tố này,
$$ S(\eta) = \sum_{I \subseteq \{1, \dots, r\}} (-1)^{|I|}A\Bigl(\prod_{i \in I}p_i\Bigr), $$
đây là một số nguyên. Vậy $\chi(\sigma)$ là một số nguyên chia cho $\varphi(m)$, nên nó hữu tỉ. Theo @prop:bpq-character-values, $\chi(\sigma)$ cũng là một số nguyên đại số, nên @prop:bpq-rational lại cho các giá trị nguyên của @cor:symr-rational.
:::

::: solution exr:symr-sum-z
Lớp kiểu $\lambda$ có $n!/z_\lambda$ phần tử, và các lớp lấp đầy $S_n$. Vậy $\sum_\lambda n!/z_\lambda = n!$, điều này cho tổng thứ nhất. Với tổng thứ hai, $\sum_\lambda \varepsilon(\lambda)\,n!/z_\lambda = \sum_{\sigma \in S_n}\varepsilon(\sigma)$. Với $n \ge 2$, phép nhân với $(1\ 2)$ là một song ánh từ các hoán vị chẵn sang các hoán vị lẻ, nên tổng bằng $0$. Theo ngôn ngữ đặc trưng, hai tổng là $\langle 1, 1 \rangle = 1$ và $\langle \varepsilon, 1 \rangle = 0$.
:::

::: solution exr:symr-s4-matrices
Sắp các phân hoạch theo thứ tự $(4), (3, 1), (2, 2), (2, 1, 1), (1^4)$. Đếm các ma trận cho bảng đối xứng của các $\langle \xi^\lambda, \xi^\mu \rangle$ với các hàng
$$ (1, 1, 1, 1, 1), \quad (1, 2, 2, 3, 4), \quad (1, 2, 3, 4, 6), \quad (1, 3, 4, 7, 12), \quad (1, 4, 6, 12, 24) . $$
Chẳng hạn, các ma trận có tổng hàng $(3, 1)$ và tổng cột $(2, 1, 1)$ có hàng thứ hai là $(1, 0, 0)$, $(0, 1, 0)$ hoặc $(0, 0, 1)$, nên có $3$ ma trận. Hàng cuối là $\xi^\mu(1) = 24/|S_\mu|$.

Viết $\xi^\lambda = \sum_\mu m_{\lambda\mu}\chi^\mu$, với $m_{\lambda\lambda} = 1$ và $m_{\lambda\mu} = 0$ trừ khi $\mu \trianglerighteq \lambda$ (@prop:symr-triangular). Khi đó $\langle \xi^\lambda, \xi^\mu \rangle = \sum_\nu m_{\lambda\nu}m_{\mu\nu}$, và các hàng của $m$ lần lượt suy ra từng hàng một.

- $\xi^{(4)} = \chi^{(4)}$.
- $\langle \xi^{(3, 1)}, \xi^{(4)} \rangle = 1$ và chuẩn bằng $2$, nên $\xi^{(3, 1)} = \chi^{(4)} + \chi^{(3, 1)}$.
- Tích trong của $\xi^{(2, 2)}$ với hai hàng đã có là $1$ và $2$, nên các hệ số của nó tại $\chi^{(4)}$ và $\chi^{(3, 1)}$ là $1$ và $1$. Chuẩn $3 = 1 + 1 + 1$ để lại $\chi^{(2, 2)}$ một lần.
- Với $\xi^{(2, 1, 1)}$ các tích trong $1, 3, 4$ cho các hệ số $1, 2, 1$, và chuẩn $7 = 1 + 4 + 1 + 1$ để lại $\chi^{(2, 1, 1)}$ một lần.
- Với $\xi^{(1^4)}$ các tích trong $1, 4, 6, 12$ cho các hệ số $1, 3, 2, 3$, và chuẩn $24 = 1 + 9 + 4 + 9 + 1$ để lại $\chi^{(1^4)}$ một lần.

Vậy $\xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)}$, và $\xi^{(1^4)} = \chi^{(4)} + 3\chi^{(3, 1)} + 2\chi^{(2, 2)} + 3\chi^{(2, 1, 1)} + \chi^{(1^4)}$. Đặc trưng cuối cùng là đặc trưng chính quy, trong đó mỗi $\chi^\mu$ xuất hiện số lần bằng bậc của nó.
:::

::: solution exr:symr-lean-inverse
```lean
import Mathlib.GroupTheory.Perm.Cycle.Type

example {n : ℕ} (σ : Equiv.Perm (Fin n)) : IsConj σ σ⁻¹ :=
  Equiv.Perm.isConj_iff_cycleType_eq.mpr (Equiv.Perm.cycleType_inv σ).symm
```
Bổ đề `Equiv.Perm.cycleType_inv` nói rằng `σ⁻¹.cycleType = σ.cycleType`, vì nghịch đảo của một chu trình là một chu trình trên cùng các điểm đó. Sau đó `isConj_iff_cycleType_eq` biến hai kiểu chu trình bằng nhau thành một phép liên hợp. Với một đặc trưng $\chi$ của $S_n$, $\chi(\sigma^{-1}) = \overline{\chi(\sigma)}$, và $\chi(\sigma^{-1}) = \chi(\sigma)$ vì $\sigma^{-1}$ liên hợp với $\sigma$. Vậy $\chi(\sigma)$ là số thực.
:::

::: solution exr:symr-s6-table
Phép kiểm thử `TestS6` trong `examples/A8/symmetric/symmetric_test.go` gọi `Table(6)` và kiểm tra các bậc cùng với việc $(3, 2, 1)$ là phân hoạch tự liên hợp duy nhất của $6$. Cùng với phép kiểm tra $\chi^{\lambda'} = \varepsilon\chi^\lambda$ của `TestTables`, điều này cho các hàng triệt tiêu tại các hoán vị lẻ. `TestTables` kiểm tra rằng các hàng trực chuẩn. Lấy các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2)(3\ 4)(5\ 6)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3)(4\ 5\ 6)$, $(1\ 2\ 3\ 4)$, $(1\ 2\ 3\ 4)(5\ 6)$, $(1\ 2\ 3\ 4\ 5)$ và $(1\ 2\ 3\ 4\ 5\ 6)$. Bảng như sau.

| | $1$ | $2$ | $2^2$ | $2^3$ | $3$ | $3\,2$ | $3^2$ | $4$ | $4\,2$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cỡ | $1$ | $15$ | $45$ | $15$ | $40$ | $120$ | $40$ | $90$ | $90$ | $144$ | $120$ |
| $(6)$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $(5, 1)$ | $5$ | $3$ | $1$ | $-1$ | $2$ | $0$ | $-1$ | $1$ | $-1$ | $0$ | $-1$ |
| $(4, 2)$ | $9$ | $3$ | $1$ | $3$ | $0$ | $0$ | $0$ | $-1$ | $1$ | $-1$ | $0$ |
| $(4, 1, 1)$ | $10$ | $2$ | $-2$ | $-2$ | $1$ | $-1$ | $1$ | $0$ | $0$ | $0$ | $1$ |
| $(3, 3)$ | $5$ | $1$ | $1$ | $-3$ | $-1$ | $1$ | $2$ | $-1$ | $-1$ | $0$ | $0$ |
| $(3, 2, 1)$ | $16$ | $0$ | $0$ | $0$ | $-2$ | $0$ | $-2$ | $0$ | $0$ | $1$ | $0$ |
| $(3, 1^3)$ | $10$ | $-2$ | $-2$ | $2$ | $1$ | $1$ | $1$ | $0$ | $0$ | $0$ | $-1$ |
| $(2, 2, 2)$ | $5$ | $-1$ | $1$ | $3$ | $-1$ | $-1$ | $2$ | $1$ | $-1$ | $0$ | $0$ |
| $(2, 2, 1, 1)$ | $9$ | $-3$ | $1$ | $-3$ | $0$ | $0$ | $0$ | $1$ | $1$ | $-1$ | $0$ |
| $(2, 1^4)$ | $5$ | $-3$ | $1$ | $1$ | $2$ | $0$ | $-1$ | $-1$ | $-1$ | $0$ | $1$ |
| $(1^6)$ | $1$ | $-1$ | $1$ | $-1$ | $1$ | $-1$ | $1$ | $-1$ | $1$ | $1$ | $-1$ |

Các lớp lẻ là các cột $2$, $2^3$, $3\,2$, $4$ và $6$. Chỉ có hàng của $(3, 2, 1)$ bằng $0$ tại tất cả các cột đó, và $(3, 2, 1)$ là phân hoạch tự liên hợp duy nhất của $6$. Tổng bình phương các bậc là $1 + 25 + 81 + 100 + 25 + 256 + 100 + 25 + 81 + 25 + 1 = 720$.
:::

::: solution exr:symr-row-column-sort
Ta nói một số có mức $j$ khi nó nằm trong hàng $j$ của $t$. Theo giả thiết, mỗi cột của $s$ chứa nhiều nhất một số ở mỗi mức. Ta thay đổi $s$ bên trong từng cột, từng bước với $i = 1, 2, \dots$. Ở bước $i$, trong mỗi cột, chuyển số có mức $i$, nếu có, lên vị trí cao nhất nằm dưới các số có mức $1, \dots, i - 1$. Việc này giữ nguyên tập các số trong mỗi cột, nên giả thiết vẫn đúng.

Sau bước $i$, cột chứa các số có mức $1, \dots, i$ ở các vị trí trên cùng của nó, và có nhiều nhất $i$ số như vậy. Vậy chúng nằm trong $i$ hàng đầu tiên của cách điền mới. Tất cả $\lambda_1 + \dots + \lambda_i$ số của $i$ hàng đầu tiên của $t$ giờ nằm trong $i$ hàng đầu tiên của một cách điền của $\mu$, có $\mu_1 + \dots + \mu_i$ vị trí. Vậy $\mu_1 + \dots + \mu_i \ge \lambda_1 + \dots + \lambda_i$ với mỗi $i$, và $\mu \trianglerighteq \lambda$.
:::

::: solution exr:symr-unique-orbits
Vì $\varepsilon\operatorname{Ind}_{S_{\lambda'}}1 = \operatorname{Ind}_{S_{\lambda'}}\operatorname{Res}\varepsilon$, luật thuận nghịch cho $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = \langle \operatorname{Res}_{S_{\lambda'}}\xi^\lambda, \varepsilon \rangle$. Đặc trưng $\operatorname{Res}_{S_{\lambda'}}\xi^\lambda$ là đặc trưng hoán vị của $S_{\lambda'}$ trên các tabloid có dạng $\lambda$. Nó là tổng của các $\operatorname{Ind}_K^{S_{\lambda'}}1$ trên các quỹ đạo, trong đó $K$ là nhóm con ổn định của một tabloid trong quỹ đạo. Theo luật thuận nghịch, $\langle \operatorname{Ind}_K 1, \varepsilon \rangle = \langle 1, \operatorname{Res}_K\varepsilon \rangle_K$, bằng $1$ khi $\varepsilon$ tầm thường trên $K$ và bằng $0$ nếu ngược lại.

Lấy một cách điền $s$ của $\lambda$, và cho $S_{\lambda'}$ là nhóm các hoán vị đưa mỗi cột của $s$ lên chính nó. Các cột có độ dài $\lambda'_1, \lambda'_2, \dots$, nên nhóm này liên hợp với nhóm con Young $S_{\lambda'}$, và cảm sinh từ nhóm nào cũng cho cùng một đặc trưng. Nhóm con ổn định của một tabloid $\{t\}$ trong nhóm này là nhóm các hoán vị đưa mỗi tập (hàng $i$ của $t$) $\cap$ (cột $j$ của $s$) lên chính nó. Nếu một trong các tập này có hai số, thì $K$ chứa chuyển vị của chúng và $\varepsilon$ không tầm thường trên $K$. Nếu không, $K = 1$. Vậy tích trong bằng số quỹ đạo của các tabloid $\{t\}$ mà không có hai số nào trong cùng một hàng của $t$ nằm trong cùng một cột của $s$.

Theo phần 2 của @lem:symr-row-column, hàng $i$ của một $t$ như thế có một số trong mỗi cột $1, \dots, \lambda_i$ của $s$. Vậy $\{t\}$ cho, với mỗi cột $j$, một song ánh giữa các số của cột $j$ và các hàng $i$ có $\lambda_i \ge j$. Nhóm cột tác động tự do và bắc cầu trên các song ánh này. Một phần tử của quỹ đạo này là chính tabloid của $s$. Vậy có đúng một quỹ đạo, và $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = 1$.
:::

::: solution exr:symr-split-direct
Đặt $\chi = \chi^\lambda$. Hàm $\frac{1}{2}(1 + \varepsilon)$ bằng $1$ trên $A_n$ và bằng $0$ bên ngoài, nên
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_{A_n} = \frac{2}{n!}\sum_{\sigma \in S_n}\frac{1 + \varepsilon(\sigma)}{2}|\chi(\sigma)|^2 = \langle \chi, \chi \rangle + \langle \chi, \varepsilon\chi \rangle = 1 + \langle \chi, \varepsilon\chi \rangle . $$
Ở đây $\varepsilon\chi = \chi^{\lambda'}$ bất khả quy theo @prop:symr-conjugate. Nếu $\lambda' \ne \lambda$, thì $\langle \chi, \varepsilon\chi \rangle = 0$, nên $\operatorname{Res}\chi$ có chuẩn $1$ và bất khả quy. Nó bằng $\operatorname{Res}\chi^{\lambda'}$, vì $\varepsilon = 1$ trên $A_n$. Đây là phần 1.

Nếu $\lambda' = \lambda$, thì $\operatorname{Res}\chi$ có chuẩn $2$, nên $\operatorname{Res}\chi = \theta_1 + \theta_2$ với các đặc trưng bất khả quy phân biệt $\theta_1, \theta_2$ của $A_n$. Đặt $\tau = (1\ 2)$, và ${}^\tau\theta(a) = \theta(\tau^{-1}a\tau)$. Với $a \in A_n$, công thức của đặc trưng cảm sinh cho $(\operatorname{Ind}\theta_1)(a) = \theta_1(a) + {}^\tau\theta_1(a)$, và $\operatorname{Ind}\theta_1 = 0$ bên ngoài $A_n$. Theo luật thuận nghịch, $\langle \operatorname{Ind}\theta_1, \chi \rangle = \langle \theta_1, \operatorname{Res}\chi \rangle = 1$. Vậy $\operatorname{Ind}\theta_1 = \chi + \psi$ với $\psi$ là một đặc trưng hoặc $\psi = 0$.

Đặc trưng $\chi$ là một hàm lớp trên $S_n$, nên ${}^\tau\theta_1 + {}^\tau\theta_2 = \operatorname{Res}\chi = \theta_1 + \theta_2$, và ${}^\tau\theta_1$ bằng $\theta_1$ hoặc $\theta_2$. Giả sử ${}^\tau\theta_1 = \theta_1$. Khi đó ${}^\tau\theta_2 = \theta_2$, và thu hẹp của $\operatorname{Ind}\theta_1$ là $2\theta_1$. Nhưng thu hẹp đó cũng chứa $\operatorname{Res}\chi = \theta_1 + \theta_2$, điều này không thể xảy ra. Vậy ${}^\tau\theta_1 = \theta_2$. Khi đó $\theta_1(1) = \theta_2(1) = \chi(1)/2$, và $\theta_1$ và $\theta_2$ liên hợp dưới $S_n$. Đây là phần 2.
:::

::: solution exr:symr-s5-gram-schmidt
Dùng thứ tự các lớp của @sec:symr-tables. Đếm số cách đặt các chu trình vào các hàng cho
$$ \xi^{(2, 2, 1)} = 30, 6, 2, 0, 0, 0, 0, \qquad \xi^{(2, 1^3)} = 60, 6, 0, 0, 0, 0, 0, \qquad \xi^{(1^5)} = 120, 0, 0, 0, 0, 0, 0 . $$
Với các cỡ lớp $1, 10, 15, 20, 20, 30, 24$, các tích trong của $\xi^{(2, 2, 1)}$ với $\chi^{(5)}, \chi^{(4, 1)}, \chi^{(3, 2)}, \chi^{(3, 1, 1)}$ là $1, 2, 2, 1$. Chẳng hạn, $\langle \xi^{(2, 2, 1)}, \chi^{(4, 1)} \rangle = \frac{1}{120}(30 \cdot 4 + 10 \cdot 6 \cdot 2) = 2$. Vậy
$$ \chi^{(2, 2, 1)} = \xi^{(2, 2, 1)} - 1 - 2\chi^{(4, 1)} - 2\chi^{(3, 2)} - \chi^{(3, 1, 1)} = 5, -1, 1, -1, -1, 1, 0 . $$
Tiếp theo $\langle \xi^{(2, 1^3)}, \chi \rangle = \frac{1}{2}(\chi(1) + \chi((1\ 2)))$, điều này cho $1, 3, 3, 3, 2$ với năm hàng đã có. Vậy
$$ \chi^{(2, 1^3)} = \xi^{(2, 1^3)} - 1 - 3\chi^{(4, 1)} - 3\chi^{(3, 2)} - 3\chi^{(3, 1, 1)} - 2\chi^{(2, 2, 1)} = 4, -2, 0, 1, 1, 0, -1 . $$
Cuối cùng, $\langle \xi^{(1^5)}, \chi \rangle = \chi(1)$, điều này cho $1, 4, 5, 6, 5, 4$, và
$$ \chi^{(1^5)} = \xi^{(1^5)} - \sum_{\mu \ne (1^5)}\chi^\mu(1)\chi^\mu = 1, -1, 1, 1, -1, -1, 1 . $$
Dấu $\varepsilon$ là $1, -1, 1, 1, -1, -1, 1$. Vậy ba hàng này là $\varepsilon\chi^{(3, 2)}$, $\varepsilon\chi^{(4, 1)}$ và $\varepsilon$, đúng như @prop:symr-conjugate khẳng định, vì $(2, 2, 1) = (3, 2)'$, $(2, 1^3) = (4, 1)'$ và $(1^5) = (5)'$.
:::

::: solution exr:symr-frobenius-formula
1. Cho $\alpha_i \ge 0$. Các tabloid với các cỡ hàng $\alpha_1, \dots, \alpha_k$ tạo thành một cơ sở của một môđun hoán vị đẳng cấu với $M^\mu$: đánh số lại các hàng theo thứ tự của các cỡ. Một tabloid như thế được $\sigma$ giữ cố định đúng khi mỗi chu trình của $\sigma$ nằm trọn trong một hàng. Vậy $\xi^\alpha(\sigma)$ là số cách đặt mỗi chu trình vào một hàng $i$, sao cho tổng các độ dài trong hàng $i$ bằng $\alpha_i$. Khi khai triển tích $\prod_j (x_1^{\rho_j} + \dots + x_k^{\rho_j})$, việc chọn số hạng $x_i^{\rho_j}$ trong thừa số $j$ đặt chu trình $j$ vào hàng $i$. Vậy hệ số của $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$ đếm đúng các cách đặt đó. Khi có $\alpha_i < 0$, cả hai vế đều bằng $0$.
2. Cho $w \ne 1$, và cho $\alpha = \lambda + \delta - w(\delta)$ với mọi $\alpha_i \ge 0$. Với mỗi $r$,
$$ \alpha_1 + \dots + \alpha_r = \lambda_1 + \dots + \lambda_r + (\delta_1 + \dots + \delta_r) - (\delta_{w(1)} + \dots + \delta_{w(r)}) \ge \lambda_1 + \dots + \lambda_r , $$
vì $\delta_1, \dots, \delta_r$ là $r$ phần tử lớn nhất của $\delta$. Bất đẳng thức là ngặt với một $r$ nào đó, vì $w$ không đưa $\{1, \dots, r\}$ lên chính nó với mọi $r$. Cho $\mu$ là $\alpha$ sau khi sắp xếp. Việc sắp xếp chỉ có thể làm tăng tổng của $r$ phần tử đầu tiên, nên $\mu \trianglerighteq \lambda$ và $\mu \ne \lambda$. Vậy $\omega_\lambda = \xi^\lambda + \sum_{\mu \triangleright \lambda} b_\mu\xi^\mu$ với các số nguyên $b_\mu$. Theo @prop:symr-triangular, $\xi^\lambda = \chi^\lambda$ cộng với các đặc trưng $\chi^\nu$ với $\nu \triangleright \lambda$, và mỗi $\xi^\mu$ với $\mu \triangleright \lambda$ là tổng của các đặc trưng $\chi^\nu$ với $\nu \trianglerighteq \mu \triangleright \lambda$. Điều này cho dạng của $\omega_\lambda$.
3. Dùng các phân tích của @prop:symr-triangular cho $S_4$ và của @exr:symr-s4-matrices. Với $\lambda = (4)$, $\omega = \xi^{(4)} = \chi^{(4)}$. Với $(3, 1)$ và $(2, 2)$, với $\delta = (1, 0)$, $\omega_{(3, 1)} = \xi^{(3, 1)} - \xi^{(4)} = \chi^{(3, 1)}$ và $\omega_{(2, 2)} = \xi^{(2, 2)} - \xi^{(3, 1)} = \chi^{(2, 2)}$. Với $(2, 1, 1)$, với $\delta = (2, 1, 0)$, bốn số hạng khác không cho $\omega = \xi^{(2, 1, 1)} - \xi^{(2, 2)} - \xi^{(3, 1)} + \xi^{(4)} = \chi^{(2, 1, 1)}$. Với $(1^4)$, với $\delta = (3, 2, 1, 0)$, tám trong $24$ số hạng khác không, và chúng cho
$$ \omega_{(1^4)} = \xi^{(1^4)} - 3\xi^{(2, 1, 1)} + \xi^{(2, 2)} + 2\xi^{(3, 1)} - \xi^{(4)} . $$
Hệ số của $\chi^{(4)}$ là $1 - 3 + 1 + 2 - 1 = 0$, của $\chi^{(3, 1)}$ là $3 - 6 + 1 + 2 = 0$, của $\chi^{(2, 2)}$ là $2 - 3 + 1 = 0$, và của $\chi^{(2, 1, 1)}$ là $3 - 3 = 0$. Vậy $\omega_{(1^4)} = \chi^{(1^4)}$.
:::

::: solution exr:symr-column-sums
1. Một hoán vị $q$ đưa mỗi cột của $t$ lên chính nó đúng khi $\sigma q\sigma^{-1}$ đưa mỗi cột của $\sigma t$ lên chính nó. Vì $\varepsilon(\sigma q\sigma^{-1}) = \varepsilon(q)$ và $\sigma\{qt\} = \{(\sigma q\sigma^{-1})\sigma t\}$, tổng cho $\sigma e_t$ chính là tổng cho $e_{\sigma t}$.
2. Viết một tabloid bằng hai hàng của nó, với một vạch ngăn giữa chúng. Các cột của $t_1$ là $\{1, 3\}$ và $\{2, 4\}$, và các cột của $t_2$ là $\{1, 2\}$ và $\{3, 4\}$. Vậy
$$ e_1 = e_{t_1} = \{12|34\} - \{14|23\} - \{23|14\} + \{34|12\}, \qquad e_2 = e_{t_2} = \{13|24\} - \{14|23\} - \{23|14\} + \{24|13\} . $$
Chúng độc lập tuyến tính, vì chỉ $e_1$ chứa tabloid $\{12|34\}$. Nếu $q$ đưa mỗi cột của $t$ lên chính nó, thì $e_{qt} = \varepsilon(q)e_t$. Theo phần 1, $(1\ 2)e_2 = e_{(1\ 2)t_2} = -e_2$, và tương tự $(3\ 4)e_2 = -e_2$. Cách điền $(1\ 2)t_1$ có các cột $\{2, 3\}$ và $\{1, 4\}$, và $e_{(1\ 2)t_1} = \{12|34\} - \{13|24\} - \{24|13\} + \{34|12\} = e_1 - e_2$. Điều tương tự đúng với $(3\ 4)t_1$. Cuối cùng, $(2\ 3)t_1 = t_2$ và $(2\ 3)t_2 = t_1$. Vậy các ma trận là
$$ (1\ 2), (3\ 4) \mapsto \begin{pmatrix} 1 & 0 \\ -1 & -1 \end{pmatrix}, \qquad (2\ 3) \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Ba chuyển vị này sinh ra $S_4$, nên không gian con sinh bởi $e_1$ và $e_2$ là một môđun con.
3. Cho $A$ và $B$ là ma trận của $(1\ 2)$ và $(2\ 3)$. Vết tại $1$ và $(1\ 2)$ là $2$ và $0$. Ma trận của $(3\ 4)$ cũng là $A$, và $A^2 = I$, nên $(1\ 2)(3\ 4)$ có vết $2$. Các tích $AB$ và $ABA$ là ma trận của $(1\ 2)(2\ 3)$ và $(1\ 2)(2\ 3)(3\ 4)$, một $3$-chu trình và một $4$-chu trình. Vết của chúng là $-1$ và $0$. Vậy đặc trưng là $2, 0, 2, -1, 0$ trên các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4)$. Đây là $\chi^{(2, 2)}$, đặc trưng bậc $2$ của @sec:ctab-opening.
:::
