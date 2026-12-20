---
title: Đồng cấu vành
source: content/A4-rings/01-rings-ideals/05-rng-homomorphisms.md
source_hash: "676d28dd"
translator: agent
reviewed_by: ""
---

Phép rút gọn modulo $5$ gửi mỗi số nguyên tới lớp đồng dư của nó, và nó tôn trọng cả hai phép toán: phần dư của một tổng là tổng các phần dư, và điều tương tự đúng với tích. A3 gọi một ánh xạ tôn trọng một phép toán là một [[group-homomorphism|đồng cấu]]. Một ánh xạ giữa các vành nên tôn trọng cả hai phép toán và phần tử đơn vị.

## Định nghĩa

::: definition def:rng-homomorphism (Đồng cấu vành)
Cho $R$ và $S$ là các vành. Một **đồng cấu vành** là một ánh xạ $\varphi : R \to S$ sao cho, với mọi $a, b \in R$,
$$ \varphi(a + b) = \varphi(a) + \varphi(b), \qquad \varphi(ab) = \varphi(a)\varphi(b), \qquad \varphi(1) = 1 . $$
:::

::: lean def:rng-homomorphism
:::

Quy tắc thứ nhất nói rằng $\varphi$ là một đồng cấu của các nhóm cộng. Vậy $\varphi(0) = 0$ và $\varphi(-a) = -\varphi(a)$ theo A3 (@def:hom-homomorphism). Quy tắc thứ ba không suy ra từ hai quy tắc kia. Ánh xạ $\mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}$, $a \mapsto (a, 0)$, tôn trọng tổng và tích, nhưng nó gửi $1$ tới $(1, 0)$, không phải phần tử đơn vị $(1, 1)$. Ta không coi nó là một đồng cấu vành.

Một đồng cấu vành gửi phần tử khả nghịch tới phần tử khả nghịch: nếu $ab = 1$, thì $\varphi(a)\varphi(b) = \varphi(1) = 1$. Vậy $\varphi$ thu hẹp thành một đồng cấu nhóm $R^{\times} \to S^{\times}$.

## Ví dụ

::: example ex:rng-homomorphisms (Đồng cấu vành)
1. Phép rút gọn $\mathbb{Z} \to \mathbb{Z}/n$, $a \mapsto a \bmod n$, là một đồng cấu vành, theo @prop:pc-congruence-arithmetic. @fig:rng-reduction cuộn đường thẳng các số nguyên quanh một đường tròn năm điểm với $n = 5$.
2. Cho $R$ là một vành giao hoán và cho $c \in R$. Phép tính giá trị tại $c$ là ánh xạ $R[x] \to R$, $f \mapsto f(c)$. Nó là một đồng cấu vành, vì $(f + g)(c) = f(c) + g(c)$ và $(fg)(c) = f(c)g(c)$. Quy tắc thứ hai dùng $ab = ba$ trong $R$. @fig:rng-evaluation cho thấy phép tính giá trị tại $2$ trên các đa thức thực.
3. Phép liên hợp phức $\mathbb{C} \to \mathbb{C}$, $z \mapsto \bar z$, là một đồng cấu vành: $\overline{z + w} = \bar z + \bar w$ và $\overline{zw} = \bar z \bar w$. Nó ánh xạ $\mathbb{Z}[i]$ vào chính nó.
4. Phép nhúng $S \to R$ của một vành con là một đồng cấu vành.
5. Ánh xạ $\mathbb{Z}[i] \to \mathbb{Z}/5$, $a + bi \mapsto a + 2b \bmod 5$, là một đồng cấu vành. Nó tôn trọng tổng. Với tích, $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$ đi tới $ac - bd + 2(ad + bc)$, và $(a + 2b)(c + 2d) = ac + 2(ad + bc) + 4bd$. Hai kết quả trùng nhau modulo $5$, vì $4bd \equiv -bd$. Lý do là $2^2 = 4 = -1$ trong $\mathbb{Z}/5$, nên $2$ đóng vai trò của $i$.
6. Định thức $M_n(\mathbb{R}) \to \mathbb{R}$ tôn trọng tích và phần tử đơn vị, nhưng với $n \geq 2$ nó không tôn trọng tổng: $\det(I_2 + I_2) = 4$ nhưng $\det I_2 + \det I_2 = 2$. Vậy nó không là một đồng cấu vành.
:::

::: figure fig:rng-reduction {fig=a4-rng-reduction width=0.55}
Phép rút gọn $\mathbb{Z} \to \mathbb{Z}/5$ như một phép cuộn. Các số nguyên $0, 1, \dots, 19$ nằm trên một đường xoắn ốc quay một vòng sau mỗi năm số nguyên. Mỗi tia từ tâm mang một lớp đồng dư tới điểm $\bar 0, \bar 1, \dots, \bar 4$ trên đường tròn ngoài. Các số nguyên $0, 5, 10, 15$ trên tia hướng lên đều đi tới $\bar 0$, và chúng là các số nguyên của hạt nhân trong hình.
:::

::: figure fig:rng-evaluation {fig=a4-rng-evaluation width=0.8}
Phép tính giá trị tại $2$ trên các đa thức thực. Các đường cong đậm là đồ thị của $x - 2$, $x^2 - 4$ và $(x - 2)(x^2 - 1)$, và chúng đều đi qua điểm được khoanh tròn $(2, 0)$: các đa thức này nằm trong hạt nhân. Các đường cong mảnh của $x^2 + 1$ và $x$ cắt đường nét đứt $x = 2$ ở các độ cao $5$ và $2$, đó là ảnh của chúng.
:::

## Đồng cấu từ các số nguyên

Các số nguyên có một vị trí đặc biệt giữa các vành. Với mọi vành $R$ có đúng một cách gửi $\mathbb{Z}$ vào $R$.

::: proposition prop:rng-from-z (Đồng cấu từ Z)
Với mọi vành $R$, có đúng một đồng cấu vành $\mathbb{Z} \to R$. Nó gửi $k$ tới bội $k \cdot 1$ của phần tử đơn vị của $R$.
:::

::: proof
Cho $\varphi : \mathbb{Z} \to R$ là một đồng cấu vành. Khi đó $\varphi(1) = 1$, nên $\varphi(k) = \varphi(1 + \dots + 1) = k \cdot 1$ với $k \geq 1$, $\varphi(0) = 0$ và $\varphi(-k) = -(k \cdot 1)$. Vậy có nhiều nhất một đồng cấu. Ngược lại, ánh xạ $k \mapsto k \cdot 1$ tôn trọng tổng theo các luật bội trong nhóm $(R, +)$. Nó tôn trọng tích, vì $(j \cdot 1)(k \cdot 1) = jk \cdot (1 \cdot 1) = jk \cdot 1$ theo các luật phân phối, và nó gửi $1$ tới $1$.
:::

::: lean prop:rng-from-z
:::

Với $R = \mathbb{Z}/n$ đồng cấu này là phép rút gọn modulo $n$. Với $R = M_2(\mathbb{R})$ nó gửi $k$ tới ma trận vô hướng $kI_2$. Chương 3 dùng hạt nhân của nó để định nghĩa đặc số của một vành.

## Hạt nhân và ảnh

::: definition def:rng-kernel (Hạt nhân của một đồng cấu vành)
Tập $\ker \varphi = \{a \in R : \varphi(a) = 0\}$ là **hạt nhân của đồng cấu vành** $\varphi : R \to S$. Ảnh của đồng cấu là $\operatorname{im} \varphi = \{\varphi(a) : a \in R\}$.
:::

::: lean def:rng-kernel
:::

Hạt nhân là hạt nhân của $\varphi$ như một đồng cấu của các nhóm cộng (@def:hom-kernel). Vậy $\varphi$ đơn ánh đúng khi $\ker \varphi = \{0\}$, theo @prop:hom-injective-kernel. Ảnh là một vành con của $S$: nó chứa $\varphi(1) = 1$, và $\varphi(a) - \varphi(b) = \varphi(a - b)$ và $\varphi(a)\varphi(b) = \varphi(ab)$ nằm trong nó.

Hạt nhân không là một vành con, trừ khi $S$ là vành không. Nó chứa $1$ chỉ khi $\varphi(1) = 0$, tức là khi $1 = 0$ trong $S$. Nhưng hạt nhân có một tính chất đóng mạnh hơn, mà mục sau lấy làm định nghĩa.

::: example ex:rng-kernels (Hạt nhân)
1. Hạt nhân của phép rút gọn $\mathbb{Z} \to \mathbb{Z}/n$ là $n\mathbb{Z}$, các bội của $n$. Ảnh là toàn bộ $\mathbb{Z}/n$.
2. Hạt nhân của phép tính giá trị tại $2$ trên $\mathbb{R}[x]$ chứa $x - 2$, $x^2 - 4 = (x - 2)(x + 2)$ và mọi bội $(x - 2)g$. Ngược lại, nếu $f(2) = 0$, thì $x - 2$ chia hết $f$ theo định lý về nghiệm và nhân tử. Vậy hạt nhân là tập các bội của $x - 2$. Ảnh là $\mathbb{R}$, vì các hằng số đi tới chính chúng.
3. Hạt nhân của phép liên hợp phức là $\{0\}$, và ảnh của nó là $\mathbb{C}$.
4. Hạt nhân của ánh xạ $\mathbb{Z}[i] \to \mathbb{Z}/5$ trong @ex:rng-homomorphisms chứa $5$ và $2 - i$, và $(2 + i)(2 - i) = 5$. Chương 2 chỉ ra rằng hạt nhân là tập các bội của $2 - i$.
:::

## Đẳng cấu

::: definition def:rng-isomorphism (Đẳng cấu vành)
Một **đẳng cấu vành** là một đồng cấu vành mà là một song ánh. Hai vành $R$ và $S$ là **các vành đẳng cấu** khi có một đẳng cấu vành $R \to S$, và khi đó ta viết $R \cong S$.
:::

::: lean def:rng-isomorphism
:::

Ánh xạ ngược của một đẳng cấu vành $\varphi$ là một đẳng cấu vành. Thật vậy, với $x = \varphi(a)$ và $y = \varphi(b)$ ta có $\varphi(ab) = xy$, nên $\varphi^{-1}(xy) = ab = \varphi^{-1}(x)\varphi^{-1}(y)$. Với tổng cũng vậy. Các vành đẳng cấu có cùng cấu trúc: cùng số phần tử khả nghịch, số ước của không và số phần tử lũy linh, và cùng các iđêan theo nghĩa của mục sau.

::: example ex:rng-isomorphisms (Các vành đẳng cấu)
1. Ánh xạ $\mathcal{P}(S) \to (\mathbb{Z}/2)^S$, $A \mapsto \chi_A$, của @sec:rng-examples là một đẳng cấu vành.
2. Ánh xạ $a + bi \mapsto \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ là một đẳng cấu vành từ $\mathbb{C}$ lên một vành con của $M_2(\mathbb{R})$. Tích của hai ma trận như vậy là ma trận của tích các số phức.
3. Ánh xạ $\mathbb{Z}/6 \to \mathbb{Z}/2 \times \mathbb{Z}/3$, $a \mapsto (a \bmod 2, a \bmod 3)$, là một đồng cấu vành. Nó đơn ánh, vì một số chia hết cho $2$ và cho $3$ thì chia hết cho $6$. Cả hai vành có sáu phần tử, nên nó là một song ánh, và $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$.
4. $\mathbb{Z}/4$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$ không đẳng cấu. Cả hai có bốn phần tử, nhưng $\mathbb{Z}/4$ có phần tử lũy linh khác không $2$, còn trong $\mathbb{Z}/2 \times \mathbb{Z}/2$ mọi phần tử thỏa mãn $a^2 = a$.
:::

::: check chk:rng-homomorphisms
1. $\mathbb{Z} \to \mathbb{Z}$, $a \mapsto 2a$ có là một đồng cấu vành không? Còn $\mathbb{Z}/6 \to \mathbb{Z}/3$, $a \mapsto a \bmod 3$?
2. Tìm hạt nhân và ảnh của phép tính giá trị tại $0$ trên $\mathbb{Z}[x]$.
3. Có đồng cấu vành nào $\mathbb{Z}/6 \to \mathbb{Z}$ không?
4. Chứng tỏ rằng $\mathbb{Z}[i] \to \mathbb{Z}/5$, $a + bi \mapsto a + 3b \bmod 5$, cũng là một đồng cấu vành.
:::
