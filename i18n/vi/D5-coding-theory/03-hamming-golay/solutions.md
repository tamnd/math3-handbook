---
title: "Lời giải"
source: content/D5-coding-theory/03-hamming-golay/solutions.md
source_hash: "fd7e7aa8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hgol-opening
1. Độ dài 6 là không thể, vì $1 + 6 = 7$ không chia hết $2^6$. Với độ dài 31, các quả cầu có 32 từ, và $\operatorname{Ham}(5, 2)$ của mục tiếp theo là một mã như vậy. Nó có $2^{31}/2^5 = 2^{26}$ từ.
2. Từ $2 V_2(9, t) = 2^9$ ta được $V_2(9, t) = 256$, tức là một nửa không gian, nên $t = 4$ và $d = 9$. Mã này tương đương với mã lặp.
3. Lấy $t$ chữ cái 0, $t$ chữ cái 1 và một chữ cái 2. Không chữ cái nào xuất hiện quá $t$ lần, vì $t \ge 1$. Vậy từ này khác mỗi từ $aa \dots a$ ở ít nhất $t + 1$ vị trí.
:::

::: answer chk:hgol-hamming
1. Mã $\operatorname{Ham}(2, 7)$ là một mã $[8, 6, 3]_7$, và một quả cầu có $1 + 8 \cdot 6 = 49$ từ. Mã $\operatorname{Ham}(5, 2)$ là một mã $[31, 26, 3]$, và một quả cầu có 32 từ.
2. Có $15 \cdot 14/6 = 35$ từ.
3. Hội chứng là $(2 + 0 + 1 + 0, \ 0 + 0 + 1 + 0) = (0, 1)$. Đây là cột thứ hai với $a = 1$, nên ta trừ 1 khỏi chữ cái 0 tại vị trí 2. Kết quả là $2210$. Hội chứng của nó là $(2 + 0 + 1, \ 2 + 1) = (0, 0)$.
:::

::: answer chk:hgol-modify
1. Mã mở rộng là $[6, 1, 6]$ và mã đục lỗ là $[4, 1, 4]$. Mã rút ngắn là $\{0000\}$, không có khoảng cách tối thiểu, vì $k = 1$.
2. Một mã $[16, 7, 6]$.
3. Tại vị trí 3, các từ trở thành $00$ và $11$, nên số chiều giảm xuống 1, vì $001$ là một từ mã trọng số 1. Tại vị trí 1, chúng trở thành $00$, $01$, $10$, $11$, và số chiều vẫn là 2.
:::

::: answer chk:hgol-simplex
1. Đó là một mã $[13, 3, 9]_3$. Nó sửa được $4$ lỗi.
2. Ta có $aH = (1, 1, 2, 0)$, có trọng số $3 = q^{r-1}$.
3. Một mã $[6, 3, 3]$. Bốn từ có chữ số 1 tại vị trí đó có trọng số 3, còn ba từ kia vẫn có trọng số 4, nên mã không cách đều.
:::

::: answer chk:hgol-golay
1. Các thặng dư $j - 2$ phải thuộc $D$. Vậy $j = 2, 3, 5, 6, 7$ và $j \equiv 11$, tức là $j = 2, 3, 5, 6, 7, 11$.
2. Đó là $2^{12} = 4096$, số các từ mã.
3. Với $\operatorname{wt}(u) = 3$ và $\operatorname{wt}(v) = 1$, ma trận thứ nhất sẽ đòi hỏi tổng của mọi bộ ba hàng của $B$. Ma trận thứ hai có $c$ là một hàng.
:::

::: answer chk:hgol-ternary
1. Ta có $1 \cdot 1 + 0 \cdot 1 + 1 \cdot 0 + 2 \cdot 1 + 2 \cdot 2 + 1 \cdot 2 = 9 = 0$.
2. Tổng là $(1, 1, 0, 0, 0, 0 \mid 1, 1, 2, 0, 0, 2)$, có trọng số 6.
3. Có $3^5 = 243$ hội chứng. Hội chứng không không ứng với lỗi nào, 22 hội chứng ứng với một lỗi trọng số 1, và 220 hội chứng ứng với một lỗi trọng số 2.
:::

::: answer chk:hgol-perfect
1. Bộ thứ nhất là của $\operatorname{Ham}(3, 3)$, và bộ thứ ba là của mã lặp. Bộ thứ hai và bộ thứ tư có $d$ chẵn, nên chúng không hoàn hảo.
2. Chỉ với $r = 2$, khi đó nó là mã lặp độ dài 3.
3. Cả 759 từ có tổng cộng $759 \cdot 8 = 6072$ chữ số 1, và $6072/24 = 253$.
:::

## Bài tập

::: solution exr:hgol-decode-seven
Cộng các số thứ tự của các vị trí có chữ số 1 trong cơ số hai, không nhớ. Với $1011001$, các vị trí $1, 3, 4, 7$ cho hội chứng 1, nên lỗi ở vị trí 1, và kết quả là $0011001$. Với $0101010$, các vị trí $2, 4, 6$ cho 0, nên đây là một từ mã. Với $1111110$, các vị trí từ 1 đến 6 cho 7, nên kết quả là $1111111$.
:::

::: solution exr:hgol-ham-three-three
Các cột là $100$; $010$, $110$, $210$; $001$, $101$, $201$, $011$, $111$, $211$, $021$, $121$, $221$. Mã có $3^{10}$ từ và một quả cầu có $1 + 13 \cdot 2 = 27 = 3^3$ từ, và $3^{10} \cdot 3^3 = 3^{13}$. Hội chứng của từ đã cho là $2 \cdot (1, 0, 0) + (2, 2, 1) = (1, 2, 1)$, chính là cột 12 với $a = 1$. Vậy ta trừ 1 khỏi chữ cái 0 tại vị trí 12, và chữ cái này trở thành 2.
:::

::: solution exr:hgol-simplex-distribution
Cả 7 từ khác không đều có trọng số 4. Các trọng số đều chẵn, nên mã mở rộng thêm chữ số 0 vào mỗi từ và có cùng các trọng số. Tại vị trí 1, có bốn từ có chữ số 1. Vậy mã đục lỗ có một từ trọng số 0, bốn từ trọng số 3 và ba từ trọng số 4. Mã rút ngắn có một từ trọng số 0 và ba từ trọng số 4.
:::

::: solution exr:hgol-football
Tetracode $\operatorname{Ham}(2, 3)$ có 9 từ, và các quả cầu bán kính 1 của nó lấp đầy $\mathbb{F}_3^4$. Vậy kết quả thật khác một lần đặt cược nào đó ở nhiều nhất một trận đấu. Mã $\operatorname{Ham}(3, 3)$ cho $3^{10} = 59049$ lần đặt cược cho 13 trận đấu. Mã $\mathcal{G}_{11}$ cho $3^6 = 729$ lần đặt cược cho 11 trận đấu với nhiều nhất 2 kết quả sai.
:::

::: solution exr:hgol-hamming-order
Giả sử $y$ có hội chứng $s$. Các từ có khoảng cách không quá 1 tới $y$ là $y$ và $y - a e_j$ với $a \ne 0$, với các hội chứng $s$ và $s - a h_j$. Nếu $s = 0$ thì chỉ $y$ là từ mã, vì $a h_j \ne 0$. Nếu $s \ne 0$ thì theo cách chọn các cột, $s = a h_j$ với đúng một cặp $(j, a)$. Vậy mỗi từ nằm trong đúng một quả cầu, và mã hoàn hảo với bán kính 1. Một quả cầu có $1 + n(q - 1) = q^r$ từ, nên có $q^{n-r}$ từ mã. Có ít nhất hai từ mã, vì $n > r$, nên $d = 2 \cdot 1 + 1 = 3$ theo @sec:hgol-opening.
:::

::: solution exr:hgol-modify-many
Một từ mã bằng không bên ngoài $s$ vị trí bị xóa có trọng số không quá $s < d$, nên nó bằng 0. Vậy phép xóa là đơn ánh trên $C$, và số chiều vẫn là $k$. Trọng số của một từ khác không giảm nhiều nhất $s$.

Các từ mã bằng không tại $s$ vị trí cho trước là các nghiệm trong $C$ của $s$ phương trình tuyến tính, nên số chiều của chúng ít nhất là $k - s \ge 1$. Các chữ cái bị xóa bằng 0, nên ánh xạ là đơn ánh và giữ mọi trọng số. Các từ này là từ mã của $C$, nên các trọng số khác không của chúng ít nhất là $d$. Với $s = 1$, đây là các phần chính của @prop:hgol-modify. Phần 1 và các trường hợp xảy ra dấu bằng được suy ra như trong bài.
:::

::: solution exr:hgol-simplex-induction
Bắt đầu tại $r = 1$ với ma trận $[\, 1 \,]$, trong đó mỗi từ khác không có trọng số $1 = q^0$. Ma trận có $r + 1$ hàng có đúng một cột từ mỗi lớp: một lớp có phần tử cuối bằng 0 đến từ loại thứ nhất, và mọi lớp khác có đúng một vectơ có phần tử cuối bằng 1. Cho $(a, b) \ne 0$ với $a \in \mathbb{F}_q^r$. Nếu $a \ne 0$ thì theo giả thiết quy nạp, loại thứ nhất cho trọng số $q^{r-1}$. Ở loại thứ hai, phương trình $a \cdot v + b = 0$ có $q^{r-1}$ nghiệm $v$, nên nó cho trọng số $q^r - q^{r-1}$. Tổng là $q^r$. Nếu $a = 0$ thì $b \ne 0$, loại thứ nhất cho 0, và loại thứ hai cho $q^r$. Vậy mọi trọng số khác không đều bằng $q^r$. Đặc biệt, các hàng độc lập, và số chiều là $r + 1$.
:::

::: solution exr:hgol-extend-converse
Bit chẵn lẻ làm mọi trọng số thành chẵn và thêm nhiều nhất 1. Vậy một từ có trọng số lẻ $d$ có trọng số mới $d + 1$, và mọi từ khác không khác có trọng số ít nhất $d$ và chẵn, nên ít nhất là $d + 1$. Nếu $d$ chẵn thì một từ trọng số $d$ giữ trọng số của nó. Điều này chứng minh mệnh đề, và một chiều của khẳng định. Với chiều kia, lấy một mã $[n + 1, k, d + 1]$ và một từ mã trọng số $d + 1$. Đục lỗ tại một vị trí mà từ đó có chữ số 1. Theo @prop:hgol-modify, kết quả là một mã $[n, k, d]$, vì $d + 1 \ge 2$.
:::

::: solution exr:hgol-shorten-dual
Cho $x$ có độ dài $n - 1$, và gọi $x^0$ là từ thu được từ $x$ khi chèn chữ cái 0 vào vị trí $i$. Khi đó $x$ trực giao với mọi từ của mã đục lỗ khi và chỉ khi $x^0 \cdot c = 0$ với mọi $c \in C$, tức là khi $x^0 \in C^{\perp}$. Điều này nói rằng $x$ thuộc mã rút ngắn của $C^{\perp}$. Áp dụng điều này cho $C^{\perp}$ thay cho $C$, rồi lấy đối ngẫu cả hai vế. Ta được khẳng định thứ hai. Mã $[7, 3, 4]$ rút ngắn có ba từ khác không trọng số 4, nên nó là một mã $[6, 2, 4]$. Mã $[7, 4]$ đục lỗ là một mã $[6, 4, 2]$, và $2 + 4 = 6$.
:::

::: solution exr:hgol-hats
Đánh số các người chơi theo các vị trí của $\operatorname{Ham}(r, 2)$. Các chiếc mũ tạo thành một từ $y$. Nếu một trong hai giá trị của mũ của chính mình làm cho $y$ thành một từ mã thì người chơi nói giá trị còn lại. Nếu không, người chơi bỏ qua. Nếu $y$ không phải từ mã thì có đúng một từ mã ở khoảng cách 1, nên có đúng một người chơi lên tiếng, và người đó đoán đúng. Nếu $y$ là một từ mã thì mọi người lên tiếng đều đoán sai. Cả nhóm thua với xác suất $2^{n-r}/2^n = 1/(n + 1)$.

Với một chiến lược bất kỳ, hãy ghép cặp các từ chỉ khác nhau ở mũ của một người chơi có lên tiếng. Người chơi đó nói cùng một điều cho cả hai từ và đoán đúng ở một trong hai. Vậy trên toàn bộ các từ, số câu trả lời đúng bằng số câu trả lời sai. Giả sử có $W$ từ thắng. Chúng có ít nhất $W$ câu trả lời đúng, còn các từ khác có không quá $n(2^n - W)$ câu trả lời sai. Vậy $W \le n (2^n - W)$, và $W/2^n \le n/(n + 1)$.
:::

::: solution exr:hgol-golay-from-eight
*Số chiều.* Nếu từ bằng 0 thì $x = a \in A \cap A'$ và $x = b$, nên $a + b = 0$ và $x = a + b + x = 0$. Vậy $a = b = x = 0$, ánh xạ là đơn ánh, và số chiều là $4 + 4 + 4 = 12$.

*Trọng số.* Các từ $(a, 0, a)$, $(0, b, b)$ và $(x, x, x)$ sinh ra mã. Trọng số của chúng là $2 \operatorname{wt}(a)$, $2 \operatorname{wt}(b)$ và $3 \operatorname{wt}(x)$, đều chia hết cho 4. Tích của hai phần tử sinh là tổng của các tích trong $A$ hoặc trong $A'$, hoặc là $a \cdot x$ lấy hai lần. Vậy mọi tích đều bằng 0. Mã là tự đối ngẫu, và theo @prop:lcod-even-weights, mọi trọng số đều chia hết cho 4.

*Không có trọng số 4.* Ba phần đều có trọng số chẵn, nên trong một từ trọng số 4 có một phần bằng 0. Nếu $a + x = 0$, $b + x = 0$ hoặc $a + b + x = 0$ thì $x \in A$, nên $x$ là 0 hoặc $11 \dots 1$. Khi đó cả ba phần đều thuộc $A$ và có trọng số 0, 4 hoặc 8. Vậy hai phần bằng 0 và một phần có trọng số 4. Nhưng tổng của ba phần là $x$, có trọng số 0 hoặc 8. Đây là một mâu thuẫn. Từ $(a, 0, a)$ với $\operatorname{wt}(a) = 4$ có trọng số 8, nên $d = 8$.
:::

::: solution exr:hgol-golay-cover
Cho $y \in \mathbb{F}_2^{24}$. Khi bỏ chữ cái cuối cùng, nó nằm trong khoảng cách 3 của một từ thuộc $\mathcal{G}_{23}$, nên $y$ nằm trong khoảng cách 4 của một từ thuộc $\mathcal{G}_{24}$. Mọi từ mã đều có trọng số chẵn, nên các khoảng cách từ $y$ có cùng tính chẵn lẻ với $\operatorname{wt}(y)$. Với trọng số lẻ, khoảng cách không quá 3, và chỉ có một từ mã gần như vậy, vì $d = 8$.

Giả sử trọng số chẵn. Nếu có một từ mã ở khoảng cách không quá 2 thì nó là từ duy nhất như vậy, và mọi từ mã khác ở khoảng cách ít nhất 6. Nếu không, có một số từ mã $c$ ở khoảng cách 4. Các từ $y - c$ có trọng số 4 và đôi một có khoảng cách ít nhất 8, nên các chữ số 1 của chúng nằm ở các vị trí rời nhau. Vậy có không quá $24/4 = 6$ từ như vậy. Có $2^{23} - 2^{12}(1 + 276) = 7254016$ từ $y$ như vậy, và có $2^{12} \binom{24}{4} = 43524096 = 6 \cdot 7254016$ cặp $(y, c)$ ở khoảng cách 4. Vậy giá trị trung bình là 6, và mỗi $y$ có đúng 6 từ mã như vậy.
:::

::: solution exr:hgol-golay-size
Số từ là $2^{23}/V_2(23, 3) = 2^{23}/2^{11} = 2^{12}$. Giả sử $0 \in C$. Ta có $d = 7$, nên mọi từ khác đều có trọng số ít nhất 7. Một từ $z$ trọng số 4 không nằm trong quả cầu tâm 0, nên nó nằm trong khoảng cách 3 của đúng một từ mã $c \ne 0$. Khi đó $\operatorname{wt}(c) \le 7$, nên $\operatorname{wt}(c) = 7$, và mọi chữ số 1 của $z$ đều nằm ở các chữ số 1 của $c$. Ngược lại, một từ mã trọng số 7 có khoảng cách 3 tới $\binom{7}{4} = 35$ từ trọng số 4 nằm dưới nó. Vậy có $\binom{23}{4}/35 = 8855/35 = 253$ từ mã trọng số 7.
:::

::: hint exr:hgol-golay-note
1. Việc tìm kiếm chỉ cho $n = 90$ với $t = 2$ và $n = 23$ với $t = 3$.
2. Ma trận kiểm tra có 12 hàng độc lập, nên một nửa trong $2^{12}$ hội chứng có trọng số lẻ. Mã sẽ là hoàn hảo, nên mỗi hội chứng ứng với một lỗi trọng số không quá 2. Tổng của hai cột có trọng số lẻ khi và chỉ khi đúng một trong hai cột có trọng số lẻ. Vậy $\rho + \rho(90 - \rho) = 2^{11}$, tức là $\rho(91 - \rho) = 2^{11}$. Một trong hai thừa số là số lẻ, nên nó bằng 1, và khi đó tích bằng 90. Đây là một mâu thuẫn.
3. Với độ dài 23, phương trình là $\rho + \rho(23 - \rho) + \binom{\rho}{3} + \rho \binom{23 - \rho}{2} = 2^{10}$. Nó có các nghiệm 8, 12 và 16.
:::

::: solution exr:hgol-golay-words
Các lời gọi `BinaryWeights(Golay24(), 24)` và `BinaryWeights(Golay23(), 23)` trong `examples/D5/golay` in ra các số của bảng trong @sec:hgol-golay. Với phần cuối, hãy duyệt qua 56 tập năm vị trí của mỗi từ trong 759 từ trọng số 8, và đếm mỗi tập trong một bảng ánh xạ. Bảng ánh xạ có 42504 khóa, và mọi số đếm đều bằng 1.
:::

::: solution exr:hgol-lean-ball
```lean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Choose.Basic

/-- The ball of radius 3 in the binary words of length 23, by evaluation. -/
example : ∑ i ∈ Finset.range 4, Nat.choose 23 i = 2 ^ 11 := by decide

/-- The same sum, term by term: 1 + 23 + 253 + 1771 = 2048. -/
example : ∑ i ∈ Finset.range 4, Nat.choose 23 i = 2 ^ 11 := by
  rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ,
    Finset.sum_range_one]
  rfl
```
:::
