---
title: Khoảng cách từ một điểm đến một đường thẳng
source: content/S23-vectors-and-complex-numbers/04-lines/04-distance.md
source_hash: "08d5c4e9"
translator: agent
reviewed_by: ""
---

Một người đang bơi ở điểm $P$ trên một cái hồ và muốn vào bờ nhanh nhất có thể. Bờ hồ là một đường thẳng. Điểm nào của bờ gần nhất? Bạn đã biết câu trả lời từ hình học: bơi theo đường vuông góc với bờ. Trong mục này, ta tìm điểm đó bằng vectơ và đưa ra một công thức tính khoảng cách. Sau đó ta trả lời các câu hỏi về con tàu ở đầu chương.

## Điểm gần nhất của một đường thẳng

[Khoảng cách từ một điểm đến một đường thẳng]{.idx sub=“từ một điểm đến một đường thẳng”} là khoảng cách nhỏ nhất từ điểm đó đến các điểm của đường thẳng. Mệnh đề sau tìm điểm của đường thẳng tại đó khoảng cách nhỏ nhất này đạt được.

::: proposition prop:line-foot (Chân đường vuông góc)
Cho $\ell$ là đường thẳng $\mathbf{r} = \mathbf{a} + t\mathbf{d}$, và cho $P$ là điểm có vectơ vị trí $\mathbf{p}$. Gọi $F$ là điểm của $\ell$ ứng với tham số
$$ t_0 = \frac{\mathbf{d} \cdot (\mathbf{p} - \mathbf{a})}{\mathbf{d} \cdot \mathbf{d}}. $$ {#eq:line-foot}
Khi đó $\overrightarrow{FP}$ vuông góc với $\mathbf{d}$, và $F$ là điểm của $\ell$ gần $P$ nhất. Mọi điểm $Q$ khác của $\ell$ đều có $PQ > PF$.
:::

::: proof
Điểm $F$ có $\mathbf{f} = \mathbf{a} + t_0\mathbf{d}$. Khi đó
$$ \mathbf{d} \cdot (\mathbf{p} - \mathbf{f}) = \mathbf{d} \cdot (\mathbf{p} - \mathbf{a}) - t_0\,\mathbf{d} \cdot \mathbf{d} = 0 $$
theo cách chọn $t_0$. Vậy $\overrightarrow{FP}$ vuông góc với $\mathbf{d}$. Cho $Q$ là một điểm khác của $\ell$, với $\mathbf{q} = \mathbf{a} + t\mathbf{d}$. Khi đó $\overrightarrow{FQ} = (t - t_0)\mathbf{d}$ vuông góc với $\overrightarrow{FP}$, và tam giác $PFQ$ vuông tại $F$. Theo định lý Pythagoras, $PQ^2 = PF^2 + FQ^2 > PF^2$, vì $FQ > 0$.
:::

::: lean prop:line-foot
:::

Điểm $F$ là [chân đường vuông góc]{.idx} hạ từ $P$ xuống $\ell$ (@fig:line-foot). Nếu $P$ nằm trên $\ell$ thì $F = P$. Vectơ $t_0\mathbf{d}$ là [[vector-projection|hình chiếu]] của $\mathbf{p} - \mathbf{a}$ lên $\mathbf{d}$ ở Chương 3. Vậy chân đường vuông góc là $A$ cộng với hình chiếu của $\overrightarrow{AP}$ lên đường thẳng.

::: figure fig:line-foot {fig=s23-line-foot width=0.55}
Chân $F$ của đường vuông góc hạ từ $P$ xuống đường thẳng $\mathbf{r} = \mathbf{a} + t\mathbf{d}$. Ở đây $\mathbf{a} = (1, 1)$, $\mathbf{d} = (3, 1)$ và $\mathbf{p} = (3, 4)$, nên $t_0 = \tfrac{9}{10}$ và $F = (3.7, 1.9)$.
:::

Trong @fig:line-foot, $\mathbf{p} - \mathbf{a} = (2, 3)$, nên $\mathbf{d} \cdot (\mathbf{p} - \mathbf{a}) = 6 + 3 = 9$ và $\mathbf{d} \cdot \mathbf{d} = 10$. Khi đó $t_0 = \tfrac{9}{10}$, $F = (1 + 2.7, \; 1 + 0.9) = (3.7, 1.9)$, và $\overrightarrow{FP} = (-0.7, 2.1)$. Khoảng cách là $\lVert \overrightarrow{FP} \rVert = \sqrt{0.49 + 4.41} = \sqrt{4.9} = 7 / \sqrt{10} \approx 2.21$.

## Công thức tính khoảng cách

Khi đường thẳng có phương trình $n_1 x + n_2 y = c$, khoảng cách có một công thức ngắn gọn.

::: theorem thm:distance-point-line (Khoảng cách từ một điểm đến một đường thẳng)
Cho $\ell$ là đường thẳng $n_1 x + n_2 y = c$ với $\mathbf{n} = (n_1, n_2) \ne \mathbf{0}$, và cho $P = (x_0, y_0)$. Khoảng cách từ $P$ đến $\ell$ là
$$ \frac{|n_1 x_0 + n_2 y_0 - c|}{\sqrt{n_1^2 + n_2^2}} = \frac{|\mathbf{n} \cdot \mathbf{p} - c|}{\lVert \mathbf{n} \rVert}. $$ {#eq:distance-point-line}
:::

::: proof
Hướng chứng minh: ta đi từ $P$ theo phương của pháp tuyến cho đến khi gặp $\ell$, và chứng minh rằng điểm gặp được là chân đường vuông góc.

Đặt $k = (\mathbf{n} \cdot \mathbf{p} - c) / (\mathbf{n} \cdot \mathbf{n})$, và gọi $F$ là điểm có $\mathbf{f} = \mathbf{p} - k\mathbf{n}$. Khi đó $\mathbf{n} \cdot \mathbf{f} = \mathbf{n} \cdot \mathbf{p} - k\,\mathbf{n} \cdot \mathbf{n} = c$, nên $F$ nằm trên $\ell$. Với mỗi điểm $Q$ của $\ell$ ta có $\mathbf{n} \cdot \mathbf{q} = c$, nên
$$ \overrightarrow{FP} \cdot \overrightarrow{FQ} = k\mathbf{n} \cdot (\mathbf{q} - \mathbf{f}) = k(c - c) = 0. $$
Vậy tam giác $PFQ$ vuông tại $F$, và $PQ^2 = PF^2 + FQ^2 \ge PF^2$. Do đó khoảng cách từ $P$ đến $\ell$ là $PF = \lVert k\mathbf{n} \rVert = |k| \, \lVert \mathbf{n} \rVert$. Vì $\mathbf{n} \cdot \mathbf{n} = \lVert \mathbf{n} \rVert^2$, khoảng cách này bằng $|\mathbf{n} \cdot \mathbf{p} - c| / \lVert \mathbf{n} \rVert$.
:::

::: lean thm:distance-point-line
:::

Khung trên cho thấy định lý theo cách phát biểu của trợ lý chứng minh Lean.

@fig:line-distance cho một cách nhìn thứ hai về công thức. Lấy một điểm $A$ bất kỳ của đường thẳng. Khoảng cách bằng độ dài bóng của $\overrightarrow{AP}$ trên pháp tuyến, và $\mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = \mathbf{n} \cdot \mathbf{p} - c$.

::: example ex:line-distance
Khoảng cách từ $P = (5, 4)$ đến đường thẳng $3x + 4y = 12$ là
$$ \frac{|3 \cdot 5 + 4 \cdot 4 - 12|}{\sqrt{3^2 + 4^2}} = \frac{19}{5} = 3.8. $$
Điểm $(1, 1)$ cho $|3 + 4 - 12| / 5 = 1$. Số $3x_0 + 4y_0 - 12$ dương với $P$ và âm với $(1, 1)$, nên hai điểm nằm ở hai phía khác nhau của đường thẳng.
:::

::: figure fig:line-distance {fig=s23-line-distance width=0.55}
Khoảng cách từ $P = (5, 4)$ đến đường thẳng $3x + 4y = 12$. Hình chữ nhật tô màu cho thấy $PF$ dài bằng bóng $AN$ của $\overrightarrow{AP}$ trên pháp tuyến $\mathbf{n} = (3, 4)$ vẽ qua $A = (4, 0)$. Cả hai đều bằng $3.8$.
:::

::: pitfall pit:line-distance-absolute (Giữ giá trị tuyệt đối, và chia cho độ dài)
Nếu bỏ giá trị tuyệt đối, @eq:distance-point-line có thể cho một số âm, nhưng khoảng cách không bao giờ âm. Dấu chỉ cho biết $P$ nằm ở phía nào của đường thẳng. Lỗi thứ hai là quên chia cho $\lVert \mathbf{n} \rVert$. Trước hết hãy viết đường thẳng dưới dạng $n_1 x + n_2 y = c$, với vế phải chỉ có $c$.
:::

## Con tàu và ngọn hải đăng

Bây giờ ta có thể trả lời các câu hỏi ở đầu chương.

::: example ex:line-lighthouse
Con tàu ở vị trí $\mathbf{r} = (1, 1) + t(2, 1)$, với $t$ tính theo các bước 10 phút kể từ 12:00, và ngọn hải đăng ở $L = (6, 6)$. Theo @eq:line-foot, với $\mathbf{l} - \mathbf{a} = (5, 5)$,
$$ t_0 = \frac{(2, 1) \cdot (5, 5)}{(2, 1) \cdot (2, 1)} = \frac{15}{5} = 3. $$
Vậy tàu ở gần ngọn hải đăng nhất khi $t = 3$, tức là lúc 12:30, tại điểm $C = (7, 4)$ (@fig:line-lighthouse). Khoảng cách là $\lVert (6, 6) - (7, 4) \rVert = \sqrt{1 + 4} = \sqrt{5} \approx 2.24$ km. Công thức của @thm:distance-point-line cho cùng kết quả: đường đi là $x - 2y = -1$, và $|6 - 12 + 1| / \sqrt{5} = 5 / \sqrt{5} = \sqrt{5}$.
:::

::: figure fig:line-lighthouse {fig=s23-line-lighthouse width=0.7}
Con tàu đi qua gần ngọn hải đăng $L$ nhất lúc 12:30, tại điểm $C = (7, 4)$. Tại đó, đường thẳng nối từ $L$ vuông góc với đường đi, và $LC = \sqrt{5} \approx 2.24$ km.
:::

Cách thứ nhất cho biết thời điểm và vị trí. Công thức chỉ cho khoảng cách, nhưng nhanh hơn. Hãy dùng cách trả lời đúng câu hỏi bạn đang có.

::: check chk:distance
1. Tìm khoảng cách từ $(2, 3)$ đến đường thẳng $4x - 3y = 5$.
2. Tìm chân đường vuông góc hạ từ $(0, 5)$ xuống đường thẳng $\mathbf{r} = t(1, 2)$.
3. Một điểm $P$ có khoảng cách đến một đường thẳng bằng 0. Điều này cho biết gì về $P$?
:::
