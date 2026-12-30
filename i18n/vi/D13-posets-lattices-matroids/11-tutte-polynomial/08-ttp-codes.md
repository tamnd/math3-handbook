---
title: "Trọng số của mã"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/08-ttp-codes.md
source_hash: "d3436587"
translator: agent
reviewed_by: ""
---

Mã sửa lỗi là chủ đề của D5. Mục này chỉ cần một vài thuật ngữ của D5, và ta mô tả chúng ở đây bằng lời đơn giản. Kết quả là các trọng số của một mã là một giá trị của $T$ của một matroid các vectơ, và khi đó các trọng số của mã đối ngẫu của nó suy ra từ @prop:ttp-duality.

## Các mã và matroid của chúng

Cho $p$ là một số nguyên tố và $n \ge 0$. Một *mã tuyến tính* có độ dài $n$ trên $\mathbb{F}_p$ là một không gian con $C$ của $\mathbb{F}_p^n$, và các phần tử của nó là các *từ mã*. *Trọng số* $\operatorname{wt}(c)$ của một vectơ $c$ là số tọa độ khác $0$ của nó. *Đa thức trọng số* của $C$ là đa thức
$$ W_C(z) = \sum_{c \in C} z^{\operatorname{wt}(c)} . $$
*Mã đối ngẫu* $C^{\perp}$ là tập các vectơ $v \in \mathbb{F}_p^n$ có $v \cdot c = 0$ với mọi $c \in C$, trong đó $v \cdot c = \sum_i v_i c_i$. D5 dùng các từ này theo cùng nghĩa.

Cho $C$ có số chiều $r$, và cho $N$ là một ma trận có $r$ hàng lập thành một cơ sở của $C$. Các cột của nó được đánh chỉ số bởi $E = \{1, \dots, n\}$. Matroid của $C$ là $M(C) = M[N]$, matroid của các cột của $N$ (@sec:mtd-independence). Một cơ sở khác của $C$ cho ma trận $QN$ với một ma trận khả nghịch $Q$, và các cột của $QN$ có cùng các quan hệ tuyến tính như các cột của $N$. Vậy $M(C)$ chỉ phụ thuộc vào $C$. Hạng của nó là $r$. Một tọa độ $i$ với $c_i = 0$ cho mọi $c \in C$ cho một cột bằng không, tức là một phần tử khuyên. Mã không $C = \{0\}$ có $r = 0$, và mọi phần tử của $M(C)$ đều là phần tử khuyên.

::: theorem thm:ttp-codes (Định lý Greene) {lean="none: Mathlib has linear codes only as subspaces and no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $C$ là một mã tuyến tính có độ dài $n$ và số chiều $r$ trên $\mathbb{F}_p$. Khi đó
$$ W_C(z) = (1 - z)^{r} \, z^{n - r} \, T \Bigl( M(C); \frac{1 + (p - 1) z}{1 - z}, \frac{1}{z} \Bigr) . $$
:::

::: proof
Mỗi từ mã có dạng $c = uN$ với chính xác một $u \in \mathbb{F}_p^r$, vì các hàng của $N$ lập thành một cơ sở. Cho $a_i$ là cột thứ $i$ của $N$. Khi đó $c_i = u \cdot a_i$. Cho $S \subseteq E$ và cho $r(S)$ là hạng của nó trong $M(C)$. Các từ mã có $c_i = 0$ với mọi $i \in S$ tương ứng với các vectơ $u$ trực giao với không gian sinh bởi các $a_i$ với $i \in S$. Không gian này có số chiều $r(S)$, nên có $p^{r - r(S)}$ từ mã như vậy.

Cho $Z(c)$ là tập các tọa độ tại đó $c$ bằng $0$. Theo định lý nhị thức, ta có
$$ \sum_{S \subseteq Z(c)} (1 - z)^{\lvert S \rvert} z^{n - \lvert S \rvert} = z^{n - \lvert Z(c) \rvert} \bigl( (1 - z) + z \bigr)^{\lvert Z(c) \rvert} = z^{\operatorname{wt}(c)} . $$
Lấy tổng theo $c \in C$ và đổi thứ tự hai tổng, ta được
$$ W_C(z) = \sum_{S \subseteq E} p^{r - r(S)} (1 - z)^{\lvert S \rvert} z^{n - \lvert S \rvert} . $$
Ở vế phải của định lý, $x - 1 = pz/(1 - z)$ và $y - 1 = (1 - z)/z$. Vậy hạng tử của $S$ là
$$ (1 - z)^{r} z^{n - r} \Bigl( \frac{pz}{1 - z} \Bigr)^{r - r(S)} \Bigl( \frac{1 - z}{z} \Bigr)^{\lvert S \rvert - r(S)} = p^{r - r(S)} (1 - z)^{\lvert S \rvert} z^{n - \lvert S \rvert} . $$
Hai tổng bằng nhau theo từng hạng tử, như các hàm hữu tỷ theo $z$. Vế phải của định lý thực ra là một đa thức theo $z$, vì vế trái là một đa thức.
:::

Điểm của $T$ nằm trên hypebol $(x - 1)(y - 1) = p$. Các phép kiểm tra cho các trường hợp đặc biệt đều ngắn. Với mã không, ta có $T = y^n$, và định lý cho $z^n z^{-n} = 1$, tức là trọng số của từ mã duy nhất $0$. Một cột bằng không là một phần tử khuyên, phần tử này cho $T$ thừa số $y = 1/z$, và nó tăng $n - r$ thêm $1$. Vậy nó không thay đổi gì, đúng như phải thế. Johnsen, Roksvold và Verdure phát biểu rằng Greene là người đầu tiên chứng minh hệ thức này, cho các mã trên mọi trường hữu hạn $\mathbb{F}_q$ với $q$ thay cho $p$ [@greene1976; @johnsenroksvoldverdure2016]. Chứng minh của ta cũng áp dụng được ở đó.

## Đồng nhất thức MacWilliams

::: corollary cor:ttp-macwilliams (Đồng nhất thức MacWilliams) {lean="none: Mathlib has no weight enumerators; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $C$ là một mã tuyến tính có độ dài $n$ và số chiều $r$ trên $\mathbb{F}_p$. Khi đó
$$ W_{C^{\perp}}(z) = \frac{(1 + (p - 1) z)^{n}}{p^{r}} \, W_C \Bigl( \frac{1 - z}{1 + (p - 1) z} \Bigr) . $$
:::

::: proof
Một vectơ $v$ thuộc $C^{\perp}$ khi và chỉ khi $N v^{\mathsf{T}} = 0$. Vậy $C^{\perp}$ là không gian null của $N$, có số chiều $n - r$, và theo phần 1 của @prop:mdm-representable-dual, $M(C^{\perp}) = M(C)^{*}$. Theo @thm:ttp-codes và @prop:ttp-duality, ta có
$$ W_{C^{\perp}}(z) = (1 - z)^{n - r} z^{r} \, T \Bigl( M(C); \frac{1}{z}, \frac{1 + (p - 1) z}{1 - z} \Bigr) . $$
Đặt $w = (1 - z)/(1 + (p - 1) z)$. Khi đó $1 - w = pz/(1 + (p - 1) z)$ và $1 + (p - 1) w = p/(1 + (p - 1) z)$. Vậy $(1 + (p - 1) w)/(1 - w) = 1/z$, và $1/w = (1 + (p - 1) z)/(1 - z)$. Theo @thm:ttp-codes tại $w$, ta có
$$ W_C(w) = (1 - w)^{r} w^{n - r} \, T \Bigl( M(C); \frac{1}{z}, \frac{1 + (p - 1) z}{1 - z} \Bigr) = \frac{p^{r} z^{r} (1 - z)^{n - r}}{(1 + (p - 1) z)^{n}} \, T(\dots) , $$
với cùng các đối số của $T$. So sánh hai dòng: chúng cho đồng nhất thức với mọi số thực $z$, trừ một số hữu hạn giá trị. Cả hai vế của đồng nhất thức đều là đa thức theo $z$, vì $(1 + (p - 1) z)^{n} \, W_C(w) = \sum_{c \in C} (1 - z)^{\operatorname{wt}(c)} (1 + (p - 1) z)^{n - \operatorname{wt}(c)}$. Vậy đồng nhất thức đúng với mọi $z$.
:::

MacWilliams đã chứng minh đồng nhất thức này năm 1963 bằng cách khác [@macwilliams1963]. Đây là một ví dụ trên $\mathbb{F}_2$. Cho $N$ là ma trận cỡ $3 \times 7$ có các cột là bảy vectơ khác $0$ của $\mathbb{F}_2^3$, nên $M(C)$ là matroid Fano. Mỗi từ mã $uN$ với $u \neq 0$ có tọa độ $1$ tại bốn cột $a$ có $u \cdot a = 1$. Vậy $W_C(z) = 1 + 7z^4$. Hệ quả với $p = 2$, $n = 7$ và $r = 3$ cho
$$ W_{C^{\perp}}(z) = \tfrac{1}{8} \bigl( (1 + z)^7 + 7 (1 - z)^4 (1 + z)^3 \bigr) = 1 + 7z^3 + 7z^4 + z^7 . $$
Mã $C^{\perp}$ là mã Hamming có độ dài $7$, mã mà D5 nghiên cứu. Chương trình của @sec:ttp-recursion kiểm tra @thm:ttp-codes và @cor:ttp-macwilliams trên các mã ngẫu nhiên trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$, và trên hai đa thức trọng số này.

::: check chk:ttp-codes

1. Cho $C = \mathbb{F}_p^n$. Tìm $M(C)$ và kiểm tra @thm:ttp-codes.
2. Mã lặp có độ dài $3$ trên $\mathbb{F}_2$ là $\{000, 111\}$. Tìm $M(C)$ và đa thức $T$ của nó, và kiểm tra @thm:ttp-codes.
3. Dùng @cor:ttp-macwilliams để tìm đa thức trọng số của mã đối ngẫu của mã lặp có độ dài $3$, và liệt kê các từ mã của nó.
:::
