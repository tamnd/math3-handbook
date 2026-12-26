---
title: Lớp kề
source: content/A3-groups/02-subgroups-cosets/04-cos-cosets.md
source_hash: "055f45e8"
translator: agent
reviewed_by: ""
---

Các lớp đồng dư modulo 4 chia các số nguyên thành bốn dải: các bội của 4, các số có số dư 1, và cứ thế. Mỗi dải là nhóm con $4\mathbb{Z}$ được tịnh tiến bởi một số. Điều tương tự đúng trong mọi nhóm. Tịnh tiến một nhóm con $H$ bởi từng phần tử của nhóm, và các bản sao của $H$ lấp đầy nhóm mà không chồng lên nhau. @fig:cos-cosets-d4 cho thấy các bản sao của hai nhóm con của $D_4$ trên đồ thị Cayley của nó.

::: figure fig:cos-cosets-d4 {fig=a3-cos-cosets-d4 width=0.95}
Các lớp kề trái của $\langle s \rangle$ và của $\langle r^2 \rangle$ trên đồ thị Cayley của $D_4$, mỗi lớp kề một màu. Các lớp kề của $\langle s \rangle$ là bốn cặp được nối bởi một đoạn nét đứt cho $s$. Các lớp kề của $\langle r^2 \rangle$ là các cặp đỉnh đối diện.
:::

## Lớp kề trái và lớp kề phải

::: definition def:cos-left-coset (Lớp kề)
Cho $H$ là một nhóm con của một nhóm $G$ và $g$ là một phần tử của $G$. **Lớp kề trái** của $H$ theo $g$ là tập $gH = \{gh : h \in H\}$, và **lớp kề phải** là $Hg = \{hg : h \in H\}$. Trong một nhóm viết với $+$, các lớp kề là $a + H = \{a + h : h \in H\}$.
:::

::: lean def:cos-left-coset
:::

Trong một nhóm abel $gH = Hg$, và ta chỉ nói lớp kề. Lớp kề $eH$ chính là $H$. Trong đồ thị Cayley, $gH$ là tập các điểm cuối của các đường đi từ $g$ chỉ dùng các mũi tên mang nhãn là phần tử của $H$. Vậy các lớp kề trái của $\langle s \rangle$ trong $D_4$ là các cặp $\{r^k, r^k s\}$ được nối bởi các đoạn thẳng cho $s$.

::: example ex:cos-coset-examples (Lớp kề trong các nhóm quen thuộc)
1. Các lớp kề của $4\mathbb{Z}$ trong $\mathbb{Z}$ là $4\mathbb{Z}$, $1 + 4\mathbb{Z}$, $2 + 4\mathbb{Z}$ và $3 + 4\mathbb{Z}$, các lớp đồng dư modulo 4 của F1.
2. Trong $D_n$, gọi $R = \langle r \rangle$ là các phép quay. Các lớp kề trái là $R$ và $sR = \{s, sr, \dots, sr^{n-1}\}$, đó là tập $n$ phép phản xạ. Vậy $D_n$ là hợp của các phép quay và các phép phản xạ.
3. Trong $\mathbb{R}^2$ với phép cộng, cho $L$ là một đường thẳng qua gốc tọa độ. Các lớp kề $\mathbf{v} + L$ của nó là các đường thẳng song song với $L$.
4. Trong $\mathbb{Z}/12$ các lớp kề của $\{0, 4, 8\}$ là $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ và $\{3, 7, 11\}$.
:::

## Các lớp kề tạo thành một phân hoạch

::: proposition prop:cos-cosets-partition (Các lớp kề tạo thành một phân hoạch)
Cho $H \le G$. Quan hệ $a \sim b$, định nghĩa bởi $a^{-1} b \in H$, là một quan hệ tương đương trên $G$, và lớp của $a$ là lớp kề trái $aH$. Vậy:

1. mỗi phần tử $a$ nằm trong đúng một lớp kề trái, cụ thể là $aH$;
2. hai lớp kề trái hoặc bằng nhau hoặc rời nhau;
3. $aH = bH$ khi và chỉ khi $a^{-1}b \in H$, khi và chỉ khi $b \in aH$.
:::

::: proof
Quan hệ này có tính phản xạ, vì $a^{-1}a = e \in H$. Nó có tính đối xứng: nếu $a^{-1}b \in H$ thì $b^{-1}a = (a^{-1}b)^{-1} \in H$. Nó có tính bắc cầu: nếu $a^{-1}b$ và $b^{-1}c$ nằm trong $H$ thì tích $a^{-1}c$ của chúng cũng vậy. Lớp của $a$ là tập các $b$ với $a^{-1}b = h$ cho một $h \in H$ nào đó, tức là với $b = ah$. Đây là $aH$.

Các lớp của một quan hệ tương đương tạo thành một phân hoạch của tập (@thm:equivalence-partition), nên mỗi phần tử nằm trong đúng một lớp, và hai lớp hoặc bằng nhau hoặc rời nhau (@prop:class-equal-or-disjoint). Hai lớp bằng nhau khi và chỉ khi các phần tử của chúng có quan hệ với nhau, đó là khẳng định thứ ba.
:::

::: lean prop:cos-cosets-partition
:::

::: proposition prop:cos-coset-size (Mọi lớp kề có cùng kích thước với nhóm con)
Với mỗi $g$ thuộc $G$, ánh xạ $h \mapsto gh$ là một song ánh từ $H$ tới $gH$. Vậy mỗi lớp kề trái của một nhóm con hữu hạn $H$ có $|H|$ phần tử.
:::

::: proof
Ánh xạ là toàn ánh lên $gH$ theo định nghĩa của $gH$. Nó là đơn ánh nhờ luật giản ước: $gh = gh'$ cho $h = h'$.
:::

::: lean prop:cos-coset-size
:::

Các chứng minh tương tự đúng với lớp kề phải, với quan hệ $ab^{-1} \in H$. Để liệt kê các lớp kề trái của $H$, lấy một phần tử $g_1$ và viết ra $g_1 H$, rồi lấy một phần tử $g_2$ chưa được liệt kê và viết ra $g_2 H$, và cứ thế. Các phần tử $g_1, g_2, \dots$ là các [đại diện lớp kề]{.idx}, mỗi lớp kề một đại diện.

## Lớp kề trái và lớp kề phải khác nhau

Trong một nhóm abel, lớp kề trái và lớp kề phải trùng nhau. Trong $S_3$ thì không nhất thiết. Cho $H = \langle (1\ 2) \rangle = \{e, (1\ 2)\}$. Nhân từ phải sang trái:
$$ (1\ 3)H = \{(1\ 3), (1\ 2\ 3)\}, \qquad H(1\ 3) = \{(1\ 3), (1\ 3\ 2)\} , $$
$$ (2\ 3)H = \{(2\ 3), (1\ 3\ 2)\}, \qquad H(2\ 3) = \{(2\ 3), (1\ 2\ 3)\} . $$
Vậy $(1\ 3)H \neq H(1\ 3)$, và trong ba lớp kề trái chỉ có $H$ là một lớp kề phải. @fig:cos-left-right vẽ cả hai phân hoạch.

::: figure fig:cos-left-right {fig=a3-cos-left-right width=0.9}
Các lớp kề trái (bên trái) và các lớp kề phải (bên phải) của $H = \langle (1\ 2) \rangle$ trong $S_3$. Sáu phần tử nằm ở cùng các vị trí trong cả hai hình, và mỗi lớp kề là một đoạn thẳng có màu riêng. Chỉ có $H$ nằm trong cả hai phân hoạch.
:::

Hai phân hoạch vẫn có cùng số phần, ở đây là ba. Ánh xạ nghịch đảo $x \mapsto x^{-1}$ đưa $gH$ tới $\{h^{-1}g^{-1}\} = Hg^{-1}$, nên nó biến các lớp kề trái một đối một lên các lớp kề phải. Chương 3 nghiên cứu các nhóm con mà với chúng hai phân hoạch trùng nhau.

::: definition def:cos-index (Chỉ số)
**Chỉ số** của một nhóm con $H$ trong $G$, ký hiệu $[G : H]$, là số các lớp kề trái của $H$ trong $G$. Nó có thể vô hạn.
:::

::: lean def:cos-index
:::

Theo lập luận trên, $[G : H]$ cũng là số các lớp kề phải. Chẳng hạn $[\mathbb{Z} : 4\mathbb{Z}] = 4$, $[D_n : \langle r \rangle] = 2$, $[S_3 : \langle (1\ 2) \rangle] = 3$ và $[G : \{e\}] = |G|$. Một đường thẳng $L$ qua gốc tọa độ có chỉ số vô hạn trong $\mathbb{R}^2$, và $\mathbb{Z}$ trong $\mathbb{R}$ cũng vậy.

::: check chk:cos-cosets
1. Hãy liệt kê các lớp kề của $\{0, 6\}$ trong $\mathbb{Z}/12$. Chỉ số bằng bao nhiêu?
2. Trong $D_4$, hãy tìm $r\langle s \rangle$ và $\langle s \rangle r$.
3. Tập $\{1, 3\}$ có phải là một lớp kề của $\langle 3 \rangle$ trong $\mathbb{Z}/6$ không?
:::
