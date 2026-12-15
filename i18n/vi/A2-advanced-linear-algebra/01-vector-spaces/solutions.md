---
title: Lời giải
source: content/A2-advanced-linear-algebra/01-vector-spaces/solutions.md
source_hash: "5028f0a9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fld-fields
1. $5 + 4 = 9 = 2$, $5 \cdot 4 = 20 = 6$, $-3 = 4$, và $3^{-1} = 5$, vì $3 \cdot 5 = 15 = 1$.
2. Theo @eq:fld-inverse-sqrt2, $1/(1 + \sqrt{2}) = -1 + \sqrt{2}$, và $1/(3 - 2\sqrt{2}) = (3 + 2\sqrt{2})/(9 - 8) = 3 + 2\sqrt{2}$.
3. $2 \cdot 3 = 6 = 0$ trong $\mathbb{Z}/6\mathbb{Z}$, nên theo chứng minh của @thm:fld-fp-field phần tử 2 không có nghịch đảo. Các phần tử khả nghịch là các phần tử nguyên tố cùng nhau với 6, cụ thể là 1 và 5, với $5 \cdot 5 = 25 = 1$.
:::

::: answer chk:fld-spaces
1. Các bội $t(1, 3)$ là $(0, 0)$, $(1, 3)$, $(2, 1)$, $(3, 4)$, $(4, 2)$. Mặt phẳng $\mathbb{F}_5^2$ có $5 + 1 = 6$ đường thẳng qua gốc tọa độ.
2. $x^3 - x$, hay $x^3 + 2x$: các giá trị của nó tại 0, 1, 2 là $0$, $0$ và $8 - 2 = 6 = 0$.
3. Định thức bằng $-2$. Hạng bằng 2 trên $\mathbb{Q}$ và trên $\mathbb{F}_3$, nơi $-2 = 1 \neq 0$. Trên $\mathbb{F}_2$ ma trận là $\begin{bmatrix} 1 & 0 \\ 1 & 0 \end{bmatrix}$, có hạng 1.
:::

::: answer chk:fld-families
1. Họ này phụ thuộc tuyến tính, vì $v_1 - v_3 = 0$. Tập $\{v_1, v_2, v_3\}$ là $\{(1, 0), (0, 1)\}$, một tập độc lập tuyến tính.
2. Đặt $p_k = 1 + x + \dots + x^k$. Khi đó $1 = p_0$ và $x^k = p_k - p_{k - 1}$, nên các $p_k$ sinh ra $F[x]$. Trong một tổ hợp có giá hữu hạn $\sum c_k p_k$ với $c_K \neq 0$ cho $K$ lớn nhất như vậy, hệ số của $x^K$ là $c_K$, nên tổ hợp đó khác không.
3. Không. Một tổ hợp hữu hạn của các $e_k$ bằng không kể từ một vị trí nào đó trở đi, còn dãy này thì không.
:::

::: answer chk:fld-zorn
1. Họ thứ nhất là một xích, vì $\{1\} \subseteq \{1, 2\} \subseteq \{1, 2, 3\}$. Họ thứ hai thì không, vì không tập nào trong $\{1\}$ và $\{2\}$ chứa tập kia.
2. Chẳng hạn $(1, 1, 0)$, $(0, 1, 0)$, $(0, 0, 1)$: chúng là một hệ sinh, vì $(1, 0, 0) = (1, 1, 0) - (0, 1, 0)$, và ba vectơ sinh ra $\mathbb{R}^3$ thì lập thành một cơ sở.
3. Chứng minh cần một thành viên của xích chứa một tập hữu hạn cho trước. Các tập $\{(1, 0)\}$ và $\{(2, 0)\}$ độc lập tuyến tính, nhưng hợp của chúng thì phụ thuộc tuyến tính.
:::

::: answer chk:fld-dimension
1. $\dim_{\mathbb{R}} \mathbb{C}^3 = 6$, và $\dim_{\mathbb{Q}} \mathbb{Q}(\sqrt{2})^2 = 2 \cdot 2 = 4$ theo @thm:fld-tower.
2. $(8 - 1)/(2 - 1) = 7$ đường thẳng và $\binom{3}{2}_2 = (7 \cdot 6)/(3 \cdot 2) = 7$ mặt phẳng.
3. Có. Nó là ảnh của $\mathbb{Q} \times \mathbb{Q}$, một tập đếm được theo @prop:card-product-countable.
:::

::: answer chk:fld-hom
1. $3 \cdot 4 = 12$, và $3 \cdot 3 = 9$, vì $\dim \mathcal{P}_2 = 3$.
2. $E_{11} + 2E_{12} - E_{22} + 3E_{23}$.
3. Không. Một ánh xạ tuyến tính $T$ có $T(1, 1) = T(1, 0) + T(0, 1) = 7$.
:::

::: answer chk:fld-change-of-field
1. Cơ sở $(1, 0)$, $(i, 0)$, $(0, 1)$, $(0, i)$. Vì $(1 + i, 2) = 1 \cdot (1, 0) + 1 \cdot (i, 0) + 2 \cdot (0, 1) + 0 \cdot (0, i)$, các tọa độ là $(1, 1, 2, 0)$.
2. Phép nhân với $a + bi$ có ma trận $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, nên ở đây là $\begin{bmatrix} 2 & 3 \\ -3 & 2 \end{bmatrix}$.
3. Không. Nếu $K$ có 4 phần tử nằm trong $F$ có 8 phần tử, thì $F$ sẽ là một không gian trên $K$ có số chiều $d$ nào đó, với $4^d = 8$ phần tử, và không có số nguyên $d$ nào thỏa mãn điều này.
:::

## Bài tập

::: solution exr:fld-arithmetic
1. $3 + 4 = 2$, $3 \cdot 4 = 2$, $3 - 4 = -1 = 4$ và $2^{-1} = 3$. Từ $3x + 4 = 1$ ta được $3x = -3 = 2$, nên $x = 2 \cdot 3^{-1} = 2 \cdot 2 = 4$. Kiểm tra: $12 + 4 = 16 = 1$.
2. $1^{-1} = 1$, $2^{-1} = 4$, $3^{-1} = 5$, $4^{-1} = 2$, $5^{-1} = 3$, $6^{-1} = 6$.
3. $2^6 = 64 = 9 \cdot 7 + 1 = 1$, và $3^6 = 729 = 104 \cdot 7 + 1 = 1$, đúng như định lý Fermat nhỏ (@thm:fermat-little) khẳng định.
:::

::: solution exr:fld-solve-f5
1. Trừ hàng 1 khỏi hàng 2 và hàng 3: $y + 2z = 1$ và $2y + 3z = 2$. Trừ 2 lần phương trình thứ nhất khỏi phương trình thứ hai: $-z = 0$. Vậy $z = 0$, $y = 1$ và $x = -y - z = -1 = 4$. Nghiệm là $(4, 1, 0)$.
2. Phương trình thứ hai cho $x = -2y = y$. Khi đó phương trình thứ nhất cho $z = 1 - 2y = 1 + y$. Với $y$ tự do, có 3 nghiệm: $(0, 0, 1)$, $(1, 1, 2)$ và $(2, 2, 0)$.
3. Hai lần phương trình thứ nhất trừ đi phương trình thứ hai cho $5y = -1$. Trên $\mathbb{Q}$, $y = -\frac15$ và $x = \frac45$. Trên $\mathbb{F}_5$ nó trở thành $0 = -1$, nên không có nghiệm. Trên $\mathbb{F}_7$, $5^{-1} = 3$, nên $y = -3 = 4$ và $2x = 1 - 12 = 3$, nên $x = 3 \cdot 4 = 12 = 5$. Nghiệm $(5, 4)$ là rút gọn modulo 7 của $(\frac45, -\frac15)$.
:::

::: solution exr:fld-plane-design
1. Một đường thẳng là $p + \operatorname{span}(v)$ với $v \neq 0$. Ánh xạ $t \mapsto p + tv$ là đơn ánh, vì $tv = sv$ cho $(t - s)v = 0$ và $t = s$. Vậy đường thẳng có $q$ điểm.
2. Một đường thẳng qua điểm $P$ là $P + \operatorname{span}(v)$, vì một đường thẳng $p + \operatorname{span}(v)$ chứa $P$ thì bằng $P + \operatorname{span}(v)$. Vậy các đường thẳng qua $P$ tương ứng với $q + 1$ đường thẳng qua gốc tọa độ.
3. Với $q = 3$ có $\binom{9}{2} = 36$ cặp điểm. Có 12 đường thẳng, mỗi đường chứa $\binom{3}{2} = 3$ cặp, nên $12 \cdot 3 = 36$, đúng như phải thế khi mỗi cặp nằm trên đúng một đường thẳng.
:::

::: solution exr:fld-euclid-inverses
1. Các số dư là $101, 17, 16, 1, 0$ với các thương $5, 1, 16$. Các hệ số là $s = 0, 1, -5, 6$, nên nghịch đảo là 6. Kiểm tra: $17 \cdot 6 = 102 = 101 + 1$.
2. $7^{-1} = 9$, vì $7 \cdot 9 = 63 = 2 \cdot 31 + 1$.
3. Lúc bắt đầu $r_0 = n \equiv 0 \cdot a$ và $r_1 = a = 1 \cdot a$. Nếu $r_0 \equiv s_0a$ và $r_1 \equiv s_1a$, thì $r_0 - qr_1 \equiv (s_0 - qs_1)a$, chính là hệ thức cho cặp mới.
:::

::: solution exr:fld-dim-hom
1. $\dim \mathcal{P}_3 = 4$, nên $\dim \operatorname{Hom}(\mathbb{R}^2, \mathcal{P}_3) = 2 \cdot 4 = 8$. $\dim \mathbb{R}^{2 \times 2} = 4$, nên $\dim \operatorname{End}(\mathbb{R}^{2 \times 2}) = 16$.
2. Mỗi ma trận $3 \times 2$ trên $\mathbb{F}_2$ cho một ánh xạ: $2^6 = 64$.
3. Một toán tử khả nghịch khi hai cột của nó độc lập tuyến tính. Cột thứ nhất là một trong 3 vectơ khác không, và cột thứ hai là một vectơ bất kỳ nằm ngoài bao tuyến tính của cột thứ nhất, có $4 - 2 = 2$ cách chọn. Vậy 6 trong số 16 toán tử là khả nghịch. Trên $\mathbb{F}_q$ cách đếm tương tự cho $(q^2 - 1)(q^2 - q)$.
:::

::: solution exr:fld-q-sqrt2-field
1. $\dfrac{1}{3 + \sqrt{2}} = \dfrac{3 - \sqrt{2}}{9 - 2} = \dfrac37 - \dfrac17\sqrt{2}$.
2. Hai số này sinh ra $\mathbb{Q}(\sqrt{2})$ theo định nghĩa của nó. Nếu $a + b\sqrt{2} = 0$ với $b \neq 0$, thì $\sqrt{2} = -a/b$ sẽ là số hữu tỉ. Vậy $b = 0$, và khi đó $a = 0$.
3. Giả sử $c^2 = a + bc$ với $a$, $b$ hữu tỉ. Nhân với $c$: $2 = ac + bc^2 = ac + b(a + bc) = ab + (a + b^2)c$. Nếu $a + b^2 \neq 0$, thì $c = (2 - ab)/(a + b^2)$ là số hữu tỉ, điều này sai. Vậy $a = -b^2$ và $ab = 2$, từ đó $b^3 = -2$ và $b = -c$, lại là số vô tỉ. Vậy $c^2$ không có dạng $a + bc$, và trường sinh bởi $c$ cần cơ sở $1$, $c$, $c^2$.
:::

::: solution exr:fld-rank-mod-p
1. $\det A = 1(50 - 48) - 2(40 - 42) + 3(32 - 35) = 2 + 4 - 9 = -3$, nên hạng trên $\mathbb{Q}$ bằng 3.
2. Hạng chỉ giảm khi $p$ chia hết $\det A = -3$, nên chỉ với $p = 3$. Modulo 3 các hàng là $(1, 2, 0)$, $(1, 2, 0)$ và $(1, 2, 1)$. Hai hàng đầu bằng nhau, hàng thứ nhất và hàng thứ ba độc lập tuyến tính, nên hạng bằng 2.
3. Gọi hạng trên $\mathbb{F}_p$ là $s$. Khi đó có $s$ hàng nào đó mà modulo $p$ trở thành $s$ hàng độc lập tuyến tính, và ma trận $s \times n$ của chúng có một ma trận con $s \times s$ với định thức khác không modulo $p$. Định thức đó là một số nguyên không phải bội của $p$, nên nó khác không. Vậy $s$ hàng đó cũng độc lập tuyến tính trên $\mathbb{Q}$, và hạng trên $\mathbb{Q}$ ít nhất là $s$.
:::

::: solution exr:fld-gaussian-binomial
1. Viết $q^n - q^i = q^i(q^{n - i} - 1)$ và $q^k - q^i = q^i(q^{k - i} - 1)$. Các lũy thừa $q^i$ triệt tiêu nhau, và với $[m]! = (q - 1)(q^2 - 1) \cdots (q^m - 1)$,
$$ \binom{n}{k}_q = \frac{(q^n - 1) \cdots (q^{n - k + 1} - 1)}{(q^k - 1) \cdots (q - 1)} = \frac{[n]!}{[k]!\,[n - k]!} , $$
biểu thức này không đổi khi $k$ và $n - k$ đổi chỗ cho nhau.
2. Các không gian con nằm trong $H$, một bản sao của $\mathbb{F}_q^{n - 1}$, có $\binom{n - 1}{k}_q$ cái. Nếu $W \not\subseteq H$, ánh xạ $x \mapsto x_n$ trên $W$ là toàn ánh lên $\mathbb{F}_q$, nên $U = W \cap H$ có số chiều $k - 1$ theo định lý hạng và số khuyết. Cố định một $U$ như vậy trong $H$. Một $W$ có số chiều $k$ với $W \cap H = U$ là $U + \operatorname{span}(v)$ với một $v$ nằm ngoài $H$. Có $q^n - q^{n - 1}$ vectơ $v$ như vậy, và mỗi $W$ chứa $q^k - q^{k - 1}$ vectơ trong số đó, là các vectơ của $W$ nằm ngoài $U$. Vậy mỗi $U$ nằm trong $q^{n - 1}(q - 1)/(q^{k - 1}(q - 1)) = q^{n - k}$ không gian $W$ như vậy, và tổng là $\binom{n - 1}{k}_q + q^{n - k}\binom{n - 1}{k - 1}_q$.
3. $1 + 7 + 7 + 1 = 16$.
:::

::: solution exr:fld-r-over-q
1. Theo @ex:fld-tower-sqrt2-sqrt3, $1$, $\sqrt{2}$, $\sqrt{3}$, $\sqrt{6}$ là một cơ sở của một trường trên $\mathbb{Q}$. Một phần của một họ độc lập tuyến tính thì độc lập tuyến tính.
2. Giả sử $a\ln 2 + b\ln 3 = 0$ với $a$, $b$ hữu tỉ. Nhân với một mẫu số chung để $a$, $b$ thành số nguyên. Khi đó $2^a3^b = 1$, và tính phân tích duy nhất cho $a = b = 0$.
3. Một tổ hợp hữu hạn $\sum c_p \ln p = 0$ với các $c_p$ nguyên cho $\prod p^{c_p} = 1$, nên mọi $c_p = 0$ theo tính phân tích duy nhất. Có vô hạn số nguyên tố, nên $\mathbb{R}$ có một họ độc lập tuyến tính vô hạn trên $\mathbb{Q}$. Theo bổ đề trao đổi, không có danh sách hữu hạn nào sinh ra nó.
:::

::: solution exr:fld-four-elements
1. Viết $b = a + 1$. Trong đặc số 2, $a \cdot a = a + 1 = b$, $a \cdot b = a^2 + a = 1$, và $b \cdot b = a^2 + 2a + 1 = a^2 + 1 = a$. Cùng với $1 \cdot x = x$ và $0 \cdot x = 0$, đây là toàn bộ bảng, và các nghịch đảo là $1^{-1} = 1$, $a^{-1} = b$, $b^{-1} = a$. Các quy tắc còn lại đúng vì đây là tích của các đa thức theo $a$ trong đó $a^2$ được thay bằng $a + 1$ (A4 Vành).
2. $2 \cdot 2 = 0$ trong $\mathbb{Z}/4\mathbb{Z}$, nên 2 không có nghịch đảo (@thm:fld-fp-field).
3. Một trường có $2^m$ phần tử có bậc $m$ trên $\mathbb{F}_2$, theo chứng minh của @prop:fld-finite-field-size. Nếu $K \subseteq L$ với $[L : \mathbb{F}_2] = 3$ và $[K : \mathbb{F}_2] = 2$, thì công thức tháp sẽ cho $3 = [L : K] \cdot 2$. Tương tự, $4 = [L : K] \cdot 3$ là không thể.
:::

::: solution exr:fld-complements
1. Cho $(u_j)_{j \in J}$ là một cơ sở của $U$. Theo @thm:fld-basis-exists, nó được bổ sung thành một cơ sở $(u_j)_{j \in J} \cup (w_k)_{k \in K}$ của $V$. Gọi $W$ là bao tuyến tính của các $w_k$. Khi đó $U + W = V$, vì cả cơ sở nằm trong $U + W$. Nếu $v$ thuộc $U \cap W$, thì $v = \sum a_ju_j = \sum b_kw_k$, và tính độc lập tuyến tính của cả cơ sở cho mọi $a_j = b_k = 0$, nên $v = 0$.
2. Mỗi đường thẳng qua gốc tọa độ khác $U$ chỉ cắt $U$ tại 0, và cùng với $U$ nó sinh ra $\mathbb{R}^2$. Có vô hạn đường thẳng như vậy.
3. $\mathbb{F}_2^2$ có 3 đường thẳng, nên một đường thẳng có 2 phần bù. $\mathbb{F}_q^2$ có $q + 1$ đường thẳng, nên một đường thẳng có $q$ phần bù.
:::

::: solution exr:fld-hamel-cauchy
1. $f(0) = f(0 + 0) = 2f(0)$, nên $f(0) = 0$, và khi đó $f(-x) = -f(x)$. Bằng quy nạp $f(nx) = nf(x)$ với mọi số nguyên $n \ge 0$, và cùng với số đối thì đúng với mọi số nguyên $n$. Với $q = n/m$, $mf(qx) = f(mqx) = f(nx) = nf(x)$, nên $f(qx) = qf(x)$.
2. Theo phần 1, $f(q) = qf(1) = cq$ với $q$ hữu tỉ. Mỗi số thực $x$ là giới hạn của một dãy số hữu tỉ $q_k$, và tính liên tục cho $f(x) = \lim f(q_k) = \lim cq_k = cx$.
3. Một ánh xạ $\mathbb{Q}$-tuyến tính thì cộng tính. Các giá trị của nó là số hữu tỉ, vì $f(x)$ là tọa độ của $x$ tại $h_1$. Nếu $f$ liên tục, phần 2 sẽ cho $f(x) = f(1)x = x$, và $f(\sqrt{2}) = \sqrt{2}$ sẽ không phải là số hữu tỉ.
4. Nếu $f$ liên tục tại $x_0$, thì với mọi $y$, $f(x) - f(y) = f(x - y + x_0) - f(x_0)$, tiến tới 0 khi $x \to y$. Vậy $f$ liên tục tại mọi điểm, và phần 3 loại trừ điều này.
:::

::: solution exr:fld-dehn
1. Nếu $a\pi + b\theta = 0$ với $a$, $b$ hữu tỉ và $b \neq 0$, thì $\theta = -(a/b)\pi$, một bội hữu tỉ của $\pi$, điều này sai. Vậy $b = 0$, và khi đó $a = 0$. Theo @thm:fld-basis-exists, $\{\pi, \theta\}$ được bổ sung thành một cơ sở của $\mathbb{R}$ trên $\mathbb{Q}$. Theo @thm:fld-free-on-basis, có một ánh xạ $\mathbb{Q}$-tuyến tính $f$ với $f(\pi) = 0$, $f(\theta) = 1$ và $f = 0$ trên các vectơ cơ sở còn lại. Các giá trị của nó là số hữu tỉ.
2. Cả 12 góc nhị diện của một hình lập phương đều bằng $\pi/2$, và $f(\pi/2) = \frac12 f(\pi) = 0$. Vậy $D_f = 0$ với mọi hình lập phương.
3. Tứ diện có 6 cạnh độ dài 1, tất cả đều có góc $\theta$, nên $D_f = 6f(\theta) = 6$. Vì $6 \neq 0$, không có cách cắt tứ diện thành các mảnh đa diện nào có thể ghép lại thành một hình lập phương.
:::

::: solution exr:fld-count-subspaces-f2
Hai hàm cho cùng kết quả. Số không gian con có số chiều $k = 0, \dots, n$ là:

| $n$ | theo số chiều | tổng |
| --- | --- | --- |
| 1 | 1, 1 | 2 |
| 2 | 1, 3, 1 | 5 |
| 3 | 1, 7, 7, 1 | 16 |
| 4 | 1, 15, 35, 15, 1 | 67 |
| 5 | 1, 31, 155, 155, 31, 1 | 374 |
| 6 | 1, 63, 651, 1395, 651, 63, 1 | 2825 |

Phép vét cạn chạy qua $2^{nk}$ danh sách, nên với $k = n/2$ thời gian của nó tăng như $2^{n^2/2}$. Với $n = 6$ và $k = 3$ đó là $2^{18}$ danh sách, mất vài giây. Với $n = 8$ và $k = 4$ sẽ là $2^{32}$, quá nhiều. Công thức chỉ cần $k$ bước với mọi $n$.
:::

::: solution exr:fld-lean-zmod5
Mỗi mệnh đề nói về hữu hạn phần tử, nên `decide` kiểm tra nó bằng tính toán.

```lean
import Mathlib

example : (3 : ZMod 5) * 2 = 1 := by decide
example : (3 : ZMod 5) + 4 = 2 := by decide
example : ∀ a : ZMod 5, a ≠ 0 → ∃ b : ZMod 5, a * b = 1 := by decide
example : ¬ ∀ a : ZMod 4, a ≠ 0 → ∃ b : ZMod 4, a * b = 1 := by decide
example : ∀ a : ZMod 5, a ^ 5 = a := by decide
```

Dòng thứ ba kiểm tra 4 phần tử, và với mỗi phần tử, 5 ứng viên cho $b$. Trong `ZMod 4` phần tử 2 không có nghịch đảo, vì $2b$ bằng 0 hoặc 2. Dòng cuối là định lý Fermat nhỏ với $p = 5$.
:::
