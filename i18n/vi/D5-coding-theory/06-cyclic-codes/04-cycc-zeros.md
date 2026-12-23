---
title: "Không điểm của mã cyclic"
source: content/D5-coding-theory/06-cyclic-codes/04-cycc-zeros.md
source_hash: "7acdad93"
translator: agent
reviewed_by: ""
---

Trong mục này, $\gcd(n, q) = 1$, và $\alpha$ là một phần tử cấp $n$ trong mở rộng $\mathbb{F}_{q^m}$, với $m$ là cấp của $q$ modulo $n$. Khi đó $x^n - 1$ là tích của các nhân tử phân biệt $x - \alpha^i$ (@eq:ffc-xn-linear).

::: definition def:cycc-defining-set (Tập xác định)
Cho $C$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với đa thức sinh $g$. **Tập xác định của mã cyclic** $C$ đối với $\alpha$ là $T = \{ i \in \mathbb{Z}/n\mathbb{Z} : g(\alpha^i) = 0 \}$.
:::

::: lean def:cycc-defining-set
:::

Các phần tử $\alpha^i$ với $i \in T$ được gọi là các không điểm của $C$.

::: theorem thm:cycc-zeros (Xác định mã từ các không điểm) {lean="none: dựa trên prop:ffc-coset-degree"}
Cho $\gcd(n, q) = 1$, và cho $C$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với tập xác định $T$.

1. Tập $T$ là hợp của các lớp kề chia đường tròn của $q$ modulo $n$, $g = \prod_{i \in T} (x - \alpha^i)$, và $\dim C = n - \lvert T \rvert$.
2. Một từ $v \in \mathbb{F}_q^n$ thuộc $C$ đúng khi $V_j = v(\alpha^j) = 0$ với mọi $j \in T$.
3. Mỗi hợp của các lớp kề chia đường tròn là tập xác định của đúng một mã cyclic.
:::

::: proof
1. Theo @thm:ffc-xn-factor, $g$ là tích của các đa thức $M_s$ phân biệt. Các nghiệm của $M_s$ là các $\alpha^i$ với $i \in K_s$, mỗi nghiệm xuất hiện một lần (@prop:ffc-coset-degree). Vậy $T$ là hợp của các $K_s$ này, và $g$ là tích của các $x - \alpha^i$ với $i \in T$. Số chiều bằng $n - \deg g$.
2. Nếu $g$ chia hết $v(x)$ thì mỗi nghiệm của $g$ là một nghiệm của $v(x)$. Ngược lại, giả sử $V_j = 0$ với mọi $j \in T$. Theo @thm:pring-roots, tích $g$ chia hết $v(x)$ trong $\mathbb{F}_{q^m}[x]$. Phép chia cho đa thức monic $g$ trong $\mathbb{F}_q[x]$ cho một số dư, và vì số dư là duy nhất, đó cũng là số dư trong $\mathbb{F}_{q^m}[x]$. Vậy số dư bằng 0, và $v \in C$ theo @thm:cycc-generator.
3. Hợp của các lớp kề $K_s$ với $s \in S'$ là tập xác định của mã có $g = \prod_{s \in S'} M_s$. Theo phần 1, $T$ xác định $g$, và do đó xác định $C$.
:::

Với một từ trên $\mathbb{F}_q$, giá trị $V_s = 0$ kéo theo $V_j = 0$ trên toàn bộ lớp kề $K_s$ (@prop:ffc-conjugate-spectrum). Vậy chỉ cần một phương trình $v(\alpha^s) = 0$ trên $\mathbb{F}_{q^m}$ cho mỗi lớp kề trong $T$. Trong @ex:cycc-seven, $T = \{1, 2, 4\}$ và phương trình duy nhất là $v(\alpha) = 0$.

Tập xác định phụ thuộc vào $\alpha$. Nếu $\alpha' = \alpha^u$ với $\gcd(u, n) = 1$ thì $g(\alpha'^i) = 0$ đúng khi $ui \in T$. Vậy tập xác định đối với $\alpha'$ là $u^{-1} T$. Với mã trong @ex:cycc-seven và $\alpha' = \alpha^3$, tập này là $5 \cdot \{1, 2, 4\} = \{3, 5, 6\}$.

## Mã Hamming

::: proposition prop:cycc-hamming-cyclic (Mã Hamming nhị phân là mã cyclic) {lean="none: dựa trên thm:cycc-zeros"}
Cho $m \ge 2$, $n = 2^m - 1$, và cho $\alpha$ là một phần tử sinh của $\mathbb{F}_{2^m}^\times$. Mã cyclic nhị phân độ dài $n$ với tập xác định $K_1 = \{1, 2, 4, \dots, 2^{m-1}\}$ tương đương với $\operatorname{Ham}(m, 2)$.
:::

::: proof
Theo @thm:cycc-zeros, một từ $c$ thuộc mã đúng khi $c(\alpha) = \sum_i c_i \alpha^i = 0$. Lấy một cơ sở của $\mathbb{F}_{2^m}$ trên $\mathbb{F}_2$ và viết $\alpha^i$ thành một cột $m$ bit. Khi đó phương trình là $H c^{\mathsf T} = 0$, trong đó $H$ có các cột $\alpha^0, \dots, \alpha^{n-1}$. Vì $\alpha$ là một phần tử sinh, các cột này là mọi vectơ khác không của $\mathbb{F}_2^m$, mỗi vectơ một lần. Vậy $H$ là một ma trận như trong @def:hgol-hamming, và một thứ tự khác của các cột cho một mã tương đương.
:::

Đa thức sinh là $M_1$, một đa thức nguyên thủy. Với $m = 4$, ta có thể lấy $1 + x + x^4$. Với $q > 2$, cùng lập luận đó cần một điều kiện cho $m$ (@exr:cycc-hamming-q).

## Mã Golay nhị phân

Modulo 23, các lớp kề của 2 là $\{0\}$, $K_1$ và $K_5$, với 1, 11 và 11 phần tử. Vậy có hai mã cyclic nhị phân $[23, 12]$. Một trong hai mã có đa thức sinh
$$ g = 1 + x^2 + x^4 + x^5 + x^6 + x^{10} + x^{11} . $$ {#eq:cycc-golay-g}
Cho $\alpha$ là một nghiệm của đa thức $g$ này. Khi đó tập xác định của mã là $K_1 = \{1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18\}$ (@fig:cycc-zeros).

::: figure fig:cycc-zeros {fig=d5-cycc-zeros width=1}
Các số mũ $i$ của các nghiệm $\alpha^i$ của $x^{15} - 1$ (trái) và của $x^{23} - 1$ (phải). Các điểm tô đậm tạo thành tập xác định của mã Hamming độ dài 15 và của mã Golay cyclic. Đường khép kín đi theo phép nhân với 2.
:::

::: proposition prop:cycc-golay-cyclic (Mã Golay nhị phân là mã cyclic) {lean="none: chứng minh cần một hoán vị tường minh của 23 vị trí đưa mã này thành mã kia; môđun không có hoán vị đó"}
Mã cyclic nhị phân độ dài 23 với đa thức sinh trong @eq:cycc-golay-g tương đương với mã Golay $\mathcal{G}_{23}$ của @def:hgol-golay.
:::

::: proof
Đánh số các vị trí của $\mathcal{G}_{23}$ từ 1 đến 23. Với $i = 0, 1, \dots, 22$, chuyển chữ cái của $x^i$ tới vị trí là số hạng thứ $i + 1$ của danh sách
$$ \begin{gathered} 1, 2, 3, 4, 5, 12, 17, 21, 19, 18, 14, 10, \\ 16, 22, 20, 9, 7, 15, 8, 6, 13, 11, 23 . \end{gathered} $$
Các từ $g, xg, \dots, x^{11} g$ tạo thành một cơ sở của mã cyclic. Phép thử `TestGolay` trong `examples/D5/cyclic` kiểm tra rằng phép hoán vị đưa cả mười hai từ này vào $\mathcal{G}_{23}$. Vậy nó đưa mã cyclic vào $\mathcal{G}_{23}$. Hai mã đều có số chiều 12, nên chúng tương đương.
:::

Vậy mã cyclic này là một mã hoàn hảo $[23, 12, 7]$ (@thm:hgol-golay23-perfect). Một thanh ghi có 11 ô nhớ mã hóa được nó.

Tập xác định chứa bốn số mũ liên tiếp 1, 2, 3, 4. Chương 7 chứng minh rằng khi đó $d \ge 5$, và Mục 6.6 chứng minh rằng các trọng số lẻ ít nhất là 7.

::: check chk:cycc-zeros
1. Cho $\alpha \in \mathbb{F}_{16}$ với $\alpha^4 = \alpha + 1$. Hãy cho tập xác định và số chiều của mã cyclic nhị phân độ dài 15 với $g = (1 + x)(1 + x + x^4)$. Mã này chứa những từ nào của mã Hamming?
2. Cho $\gcd(n, q) = 1$. Điều kiện $0 \in T$ nói gì về các từ mã?
3. Có bao nhiêu mã cyclic nhị phân độ dài 23, và số chiều của chúng là bao nhiêu?
:::
