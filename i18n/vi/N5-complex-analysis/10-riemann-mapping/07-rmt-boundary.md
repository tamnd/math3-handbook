---
title: Dáng điệu tại biên và hàm Koebe
source: content/N5-complex-analysis/10-riemann-mapping/07-rmt-boundary.md
source_hash: "d53087ed"
translator: agent
reviewed_by: ""
---

Định lý ánh xạ không nói gì về biên. Mục này phát biểu điều xảy ra tại biên khi biên là một đường cong, và sau đó đưa ra một cận cho kích thước ảnh của một ánh xạ đơn diệp.

## Miền Jordan

Cho $J$ là một đường cong Jordan. Theo định lý đường cong Jordan (@thm:jordan-curve), phần bù của nó có hai thành phần, một phần trong bị chặn $U$ và một phần ngoài không bị chặn, và $J$ là biên của mỗi thành phần. Phần bù của $U$ là $J$ cùng với phần ngoài. Tập này đóng, liên thông và không bị chặn, nên $U$ đơn liên theo @ex:rmt-complement. Vậy phần trong của một đường cong Jordan có một ánh xạ Riemann.

::: theorem thm:rmt-caratheodory (Carathéodory) {lean="none: the theorem of Caratheodory on the boundary is not in Mathlib; the proof is long"}
Cho $U$ là phần trong của một đường cong Jordan $J$, và cho $f \colon U \to \mathbb{D}$ là ánh xạ bảo giác. Khi đó $f$ thác triển thành một phép đồng phôi từ $\bar U = U \cup J$ lên đĩa đóng $\bar{\mathbb{D}}$.
:::

Ở đây ta không chứng minh định lý. Bước chính chứng tỏ rằng $f^{-1}$ liên tục đều trên $\mathbb{D}$, với một đánh giá về độ dài ảnh của các cung tròn nhỏ, và @exr:rmt-caratheodory dẫn qua bước này.

Phép thác triển ánh xạ $J$ lên đường tròn đơn vị và giữ thứ tự của các điểm dọc theo nó. Vậy một ánh xạ Riemann của một miền Jordan được xác định bởi ba giá trị biên. Chọn ba điểm của $J$ theo thứ tự dương và ba điểm của đường tròn đơn vị theo thứ tự dương. Khi đó có đúng một ánh xạ bảo giác từ $U$ lên $\mathbb{D}$ đưa bộ ba thứ nhất thành bộ ba thứ hai, vì các tự đẳng cấu của đĩa tác động lên các bộ ba điểm biên giống như các ánh xạ Möbius trong @thm:conf-disc-automorphisms.

Với một đa giác $P$, định lý cho giả thiết của công thức Schwarz-Christoffel (@thm:conf-schwarz-christoffel). Hợp một ánh xạ Riemann của $P$ với ánh xạ Cayley. Kết quả là một ánh xạ bảo giác từ phần trong của $P$ lên $\mathbb{H}$ thác triển được tới biên, và ánh xạ ngược của nó đưa một số điểm $x_1 < \dots < x_n$ của đường thẳng thực tới các đỉnh. Vậy mọi đa giác là ảnh của $\mathbb{H}$ qua một tích phân Schwarz-Christoffel. Định lý chứng minh rằng các tiền đỉnh $x_k$ thích hợp tồn tại, nhưng nó không tính chúng.

## Hàm Koebe

Kích thước của một miền đơn liên, khi nhìn từ một điểm, được đo bằng bán kính bảo giác. Với các miền lồi bị chặn, số này gần với khoảng cách tới biên. Hàm tiếp theo cho thấy hai số này có thể khác nhau đến mức nào.

::: definition def:rmt-koebe-function (Hàm Koebe)
**Hàm Koebe** là
$$ k(z) = \frac{z}{(1 - z)^2} = \sum_{n=1}^{\infty} n z^n, \qquad z \in \mathbb{D}. $$ {#eq:rmt-koebe}
:::

::: lean def:rmt-koebe-function
:::

::: proposition prop:rmt-koebe-image (Ảnh của hàm Koebe) {lean="none: thư viện này chỉ có giá trị và đạo hàm tại 0, chưa có ảnh của hàm"}
Hàm Koebe đơn diệp trên $\mathbb{D}$, với $k(0) = 0$ và $k'(0) = 1$, và $k(\mathbb{D}) = \mathbb{C} \setminus (-\infty, -\frac14]$.
:::

::: proof
Với $z \in \mathbb{D}$ ta có
$$ k(z) = \frac14 \left( \left( \frac{1 + z}{1 - z} \right)^2 - 1 \right). $$
Ánh xạ Möbius $z \mapsto \frac{1 + z}{1 - z}$ đưa $\mathbb{D}$ song ánh lên nửa mặt phẳng phải $\{ \operatorname{Re} w > 0 \}$. Ánh xạ $w \mapsto w^2$ đưa nửa mặt phẳng phải song ánh lên $\mathbb{C} \setminus (-\infty, 0]$. Bước cuối $v \mapsto \frac14 (v - 1)$ đưa $\mathbb{C} \setminus (-\infty, 0]$ lên $\mathbb{C} \setminus (-\infty, -\frac14]$. Hợp thành của các ánh xạ đơn ánh là đơn ánh. Chuỗi lũy thừa cho $k(0) = 0$ và $k'(0) = 1$.
:::

@fig:rmt-koebe-function cho thấy ảnh của các đường tròn và các bán kính. Các đường tròn gần biên gấp lại quanh vết cắt, và bán kính từ $0$ tới $-1$ kết thúc tại đầu mút $-\frac14$ của vết cắt.

::: figure fig:rmt-koebe-function {fig=n5-rmt-koebe-function width=1}
Hàm Koebe ánh xạ các đường tròn $|z| = 0.2, 0.4, 0.6, 0.8$ và mười hai bán kính của đĩa đơn vị lên mặt phẳng bỏ đi tia $(-\infty, -\frac14]$. Đường tròn nét đứt có bán kính $\frac14$; ảnh của bán kính từ $0$ tới $-1$ kết thúc tại điểm $-\frac14$ của nó.
:::

Vậy hàm Koebe là một ánh xạ đơn diệp chuẩn hóa có ảnh chứa $D(0, \frac14)$ và không chứa đĩa nào tâm $0$ lớn hơn. Định lý tiếp theo nói rằng đây là trường hợp xấu nhất.

::: theorem thm:rmt-koebe-quarter (Định lý một phần tư Koebe) {lean="none: the area theorem and the bound of Bieberbach are not in Mathlib; the proof is long"}
Cho $f$ đơn diệp trên $\mathbb{D}$ với $f(0) = 0$ và $f'(0) = 1$. Khi đó $f(\mathbb{D}) \supseteq D(0, \frac14)$. Hàm Koebe cho thấy hằng số $\frac14$ không thể làm lớn hơn.
:::

Ta gọi @thm:rmt-koebe-quarter là **định lý một phần tư Koebe**. Koebe chứng minh rằng có một hằng số như vậy, và Bieberbach tìm ra giá trị $\frac14$. Chứng minh dùng một đánh giá diện tích cho các hệ số của ánh xạ đơn diệp, và @exr:rmt-quarter dẫn qua nó. Ta chỉ dùng định lý này trong hệ quả tiếp theo.

::: corollary cor:rmt-conformal-radius (Bán kính bảo giác và khoảng cách) {lean="none: rests on thm:rmt-koebe-quarter"}
Cho $U \ne \mathbb{C}$ đơn liên, $a \in U$, $d$ là khoảng cách từ $a$ tới $\mathbb{C} \setminus U$, và $f$ là ánh xạ Riemann của $U$ với điểm gốc $a$. Khi đó
$$ \frac{1}{4d} \le f'(a) \le \frac{1}{d}. $$ {#eq:rmt-conformal-radius}
Vậy bán kính bảo giác $R = 1/f'(a)$ thỏa mãn $d \le R \le 4d$.
:::

::: proof
Đĩa $D(a, d)$ nằm trong $U$. Ánh xạ $z \mapsto f(a + dz)$ đưa $\mathbb{D}$ vào $\mathbb{D}$ và đưa $0$ tới $0$, nên đạo hàm $d f'(a)$ của nó tại $0$ không quá $1$ theo bổ đề Schwarz (@thm:conf-schwarz-lemma). Điều này cho $f'(a) \le 1/d$.

Ánh xạ ngược $g = f^{-1}$ ánh xạ $\mathbb{D}$ lên $U$, với $g(0) = a$ và $g'(0) = R$. Ánh xạ $(g - a)/R$ đơn diệp và chuẩn hóa, nên ảnh của nó chứa $D(0, \frac14)$ theo @thm:rmt-koebe-quarter. Vậy $U$ chứa $D(a, \frac{R}{4})$, và $d \ge \frac{R}{4}$.
:::

Cả hai cận đều đạt được. Với một đĩa tâm $a$ ta có $R = d$. Với mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$ và $a = 1$ ta có $d = 1$, và ánh xạ Riemann $\frac{\sqrt{z} - 1}{\sqrt{z} + 1}$ có đạo hàm $\frac14$ tại $1$, nên $R = 4 = 4d$.

::: check chk:rmt-boundary
Một ánh xạ đơn diệp $f$ trên $\mathbb{D}$ có $f(0) = 0$ và $f'(0) = 2$. Ảnh $f(\mathbb{D})$ phải chứa đĩa nào tâm $0$?
:::
