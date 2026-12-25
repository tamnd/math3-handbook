---
title: "Mã Golay tam phân"
source: content/D5-coding-theory/03-hamming-golay/06-hgol-ternary.md
source_hash: "58128fc1"
translator: agent
reviewed_by: ""
---

Phép đếm đặc biệt thứ hai là trên bảng chữ cái có ba chữ cái:
$$ V_3(11, 2) = 1 + 11 \cdot 2 + 55 \cdot 4 = 1 + 22 + 220 = 243 = 3^5 . $$ {#eq:hgol-ball-11}
Vậy $3^6$ từ mã với $d = 5$ sẽ lấp đầy $\mathbb{F}_3^{11}$. Cách xây dựng có cùng các bước như trong trường hợp nhị phân.

## Một ma trận từ các bình phương modulo 5

Các bình phương khác không modulo 5 là 1 và 4. Gán cho các thặng dư các dấu $\chi(0) = 0$, $\chi(1) = \chi(4) = 1$ và $\chi(2) = \chi(3) = -1$. Gọi $S$ là ma trận cỡ $6 \times 6$ có các hàng và các cột được đánh số $0, \dots, 5$, với $s_{00} = 0$, $s_{0j} = s_{i0} = 1$ và $s_{ij} = \chi(j - i)$ với $i, j \ge 1$. Trong $\mathbb{F}_3$ ta có $-1 = 2$, nên
$$ S = \begin{bmatrix} 0 & 1 & 1 & 1 & 1 & 1 \\ 1 & 0 & 1 & 2 & 2 & 1 \\ 1 & 1 & 0 & 1 & 2 & 2 \\ 1 & 2 & 1 & 0 & 1 & 2 \\ 1 & 2 & 2 & 1 & 0 & 1 \\ 1 & 1 & 2 & 2 & 1 & 0 \end{bmatrix} . $$ {#eq:hgol-ternary-matrix}

::: definition def:hgol-ternary-golay (Các mã Golay tam phân)
**Mã Golay tam phân mở rộng** $\mathcal{G}_{12}$ là mã trên $\mathbb{F}_3$ có ma trận sinh $[\, I_6 \mid S \,]$. **Mã Golay tam phân** $\mathcal{G}_{11}$ là mã thu được từ $\mathcal{G}_{12}$ bằng cách đục lỗ tại vị trí 12.
:::

::: lean def:hgol-ternary-golay
:::

::: proposition prop:hgol-ternary-self-dual (Mã Golay tam phân mở rộng là tự đối ngẫu)
Ma trận $S$ đối xứng, và $S S^{\mathsf T} = -I_6$ trên $\mathbb{F}_3$. Mã $\mathcal{G}_{12}$ là một mã $[12, 6]_3$ tự đối ngẫu, và mọi trọng số của nó đều chia hết cho 3.
:::

::: proof
Ma trận đối xứng vì $\chi(-a) = \chi(a)$ với mọi $a$ modulo 5.

Hãy tính tích của các hàng, xem các phần tử $0, 1, -1$ là số nguyên. Mỗi hàng có năm phần tử khác không, nên tích của nó với chính nó bằng 5. Tích của hàng 0 với một hàng $i \ge 1$ là $\chi(0) + \dots + \chi(4) = 0$. Với hai hàng $i \ne i'$ có $i, i' \ge 1$, cột đầu tiên cho 1. Phần còn lại cho $\sum_x \chi(x) \chi(x + a)$ với $a = i - i'$. Các giá trị $\chi(0), \dots, \chi(4)$ là $0, 1, -1, -1, 1$. Với $a = 1$, tổng là $0 - 1 + 1 - 1 + 0 = -1$. Với $a = 2$, tổng là $0 - 1 - 1 + 0 + 1 = -1$. Các tổng với $a = 4$ và $a = 3$ cũng như vậy, nhờ phép thế $x \mapsto x - a$. Vậy tích của hai hàng là $1 - 1 = 0$. Gộp lại, $S S^{\mathsf T} = 5 I$, và $5 = -1$ trong $\mathbb{F}_3$.

Vậy ma trận sinh $G = [\, I \mid S \,]$ có $G G^{\mathsf T} = I + S S^{\mathsf T} = 0$, và $k = 6 = 12/2$. Mã là tự đối ngẫu. Mỗi chữ cái khác không có bình phương bằng 1 trong $\mathbb{F}_3$, nên $c \cdot c$ bằng $\operatorname{wt}(c)$ modulo 3. Tích này bằng 0, nên 3 chia hết trọng số.
:::

::: lean prop:hgol-ternary-self-dual
:::

## Các khoảng cách 6 và 5

::: theorem thm:hgol-ternary-perfect (Các mã Golay tam phân)
Mã $\mathcal{G}_{12}$ là một mã $[12, 6, 6]_3$. Mã $\mathcal{G}_{11}$ là một mã $[11, 6, 5]_3$, và nó hoàn hảo với bán kính 2.
:::

::: proof
Mọi trọng số của $\mathcal{G}_{12}$ đều chia hết cho 3, và mỗi hàng của $G$ có trọng số $1 + 5 = 6$. Vậy ta phải loại trừ trọng số 3. Vì $S S^{\mathsf T} = -I$ và $S$ đối xứng, ta có $-S \, [\, I \mid S \,] = [\, -S \mid I \,]$, và $-S$ khả nghịch. Vậy các từ mã là các từ $(u, uS)$, và cũng là các từ $(-vS, v)$. Giả sử $c = (u, v)$ là một từ mã trọng số 3.

- Trường hợp $\operatorname{wt}(u) = 0$ cho $v = uS = 0$ và $c = 0$.
- Trường hợp $\operatorname{wt}(u) = 1$ làm cho $c$ là một bội khác không của một hàng của $[\, I \mid S \,]$, có trọng số 6.
- Trường hợp $\operatorname{wt}(u) = 2$ cho $\operatorname{wt}(v) = 1$, nên $c$ là một bội khác không của một hàng của $[\, -S \mid I \,]$, có trọng số 6.
- Trường hợp $\operatorname{wt}(u) = 3$ cho $v = 0$, nên $u = -vS = 0$ và $c = 0$.

Mỗi trường hợp đều dẫn đến mâu thuẫn, nên $d = 6$. Hàng đầu tiên $(1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1)$ của $G$ có trọng số 6 và khác không tại vị trí 12. Vậy mã $\mathcal{G}_{11}$ là một mã $[11, 6, 5]_3$ theo @prop:hgol-modify. Theo @eq:hgol-ball-11, ta có $3^6 \cdot V_3(11, 2) = 3^6 \cdot 3^5 = 3^{11}$, chính là @eq:hgol-perfect-count với $t = 2$.
:::

::: lean thm:hgol-ternary-perfect
:::

## Các trọng số

@alg:hgol-weights với $p = 3$ duyệt qua $3^6 = 729$ từ của mỗi mã. Ở đây các số đếm là kết quả của chương trình, và Chương 10 sẽ chứng minh chúng.

| trọng số | 0 | 5 | 6 | 8 | 9 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{G}_{12}$ | 1 | | 264 | | 440 | | 24 |
| $\mathcal{G}_{11}$ | 1 | 132 | 132 | 330 | 110 | 24 | |

::: example ex:hgol-ternary-extend (Phép kiểm tra cho khoảng cách 6)
Chữ cái cuối cùng của một từ thuộc $\mathcal{G}_{12}$ được xác định bởi mười một chữ cái kia, nên $\mathcal{G}_{12}$ thêm một chữ cái kiểm tra vào $\mathcal{G}_{11}$. Chữ cái này không phải là $-(c_1 + \dots + c_{11})$. Chương trình mở rộng $\mathcal{G}_{11}$ bằng tổng thông thường này, và kết quả có 30 từ trọng số 5. Vậy ở đây $\widehat{d} = d = 5$, như trong @pit:hgol-extend-q. Phép kiểm tra của $\mathcal{G}_{12}$ chẳng hạn là chính hàng đầu tiên của nó: $c_1 + c_8 + c_9 + c_{10} + c_{11} + c_{12} = 0$.
:::

::: pitfall pit:hgol-signs (Dấu là quan trọng)
Trên $\mathbb{F}_3$, không thể thay các phần tử 2 của $S$ bằng 1. Nếu mọi phần tử 2 của @eq:hgol-ternary-matrix đều được thay bằng 1 thì các hàng 0 và 1 có tích $4 = 1$, và mã không còn tự đối ngẫu.
:::

::: check chk:hgol-ternary
1. Hãy kiểm tra bằng tay rằng các hàng 1 và 2 của @eq:hgol-ternary-matrix có tích bằng 0 trong $\mathbb{F}_3$.
2. Tìm trọng số của tổng hai hàng đầu tiên của $[\, I_6 \mid S \,]$.
3. Mã $\mathcal{G}_{11}$ có bao nhiêu hội chứng, và chúng ứng với bao nhiêu lỗi trọng số 1 và bao nhiêu lỗi trọng số 2?
:::
