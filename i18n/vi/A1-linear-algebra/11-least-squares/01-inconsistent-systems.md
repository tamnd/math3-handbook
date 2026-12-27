---
title: Khi Ax = b không có nghiệm
source: content/A1-linear-algebra/11-least-squares/01-inconsistent-systems.md
source_hash: "da358941"
translator: agent
reviewed_by: ""
---

Một sinh viên đo chiều dài một cái bàn ba lần và đọc được 5.1, 4.9 và 5.3 đềximét. Chiều dài chưa biết $x$ phải thỏa mãn ba phương trình $x = 5.1$, $x = 4.9$ và $x = 5.3$, và không có số nào thỏa mãn cả ba. Thế nhưng sinh viên đã nghĩ sẵn một câu trả lời tốt: giá trị trung bình $5.1$. Mục này cho biết giá trị trung bình là câu trả lời tốt nhất theo nghĩa nào, và áp dụng cùng ý tưởng đó cho mọi hệ $A\mathbf{x} = \mathbf{b}$.

## Quá nhiều phương trình

Bốn điểm $(0, 1)$, $(1, 2)$, $(2, 2)$ và $(3, 4)$ của mặt phẳng nằm gần trên một đường thẳng. Một đường thẳng $y = c + dt$ đi qua cả bốn điểm sẽ thỏa mãn bốn phương trình với hai ẩn $c$ và $d$:
$$ \begin{aligned} c &= 1 \\ c + d &= 2 \\ c + 2d &= 2 \\ c + 3d &= 4 \end{aligned} \qquad\text{hay}\qquad \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} c \\ d \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 2 \\ 4 \end{bmatrix} . $$ {#eq:lsq-four-points}
Hai phương trình đầu cho $c = 1$ và $d = 1$, rồi phương trình thứ ba nói $1 + 2 = 2$, điều này sai. Vậy hệ không có nghiệm: vectơ $\mathbf{b} = (1, 2, 2, 4)$ không thuộc không gian cột của ma trận cỡ $4 \times 2$. Đây là trường hợp thường gặp. Một ma trận có nhiều hàng hơn cột có không gian cột với số chiều không quá $n$ trong $\mathbb{R}^m$, với $m > n$. Một vectơ $\mathbf{b}$ gồm các dữ liệu đo, với những sai số nhỏ của nó, hầu như không bao giờ nằm trong không gian đó.

Khi không có nghiệm, ta vẫn có thể tìm một $\mathbf{x}$ làm cho $A\mathbf{x}$ gần $\mathbf{b}$ nhất có thể. Muốn nói “gần” thì cần một cách đo khoảng cách, và ta dùng độ dài của Chương 1.

::: definition def:residual (Phần dư)
Cho $A$ là ma trận cỡ $m \times n$, $\mathbf{b}$ là một vectơ của $\mathbb{R}^m$ và $\mathbf{x}$ là một vectơ của $\mathbb{R}^n$. **Phần dư** của $\mathbf{x}$ là vectơ $\mathbf{r} = \mathbf{b} - A\mathbf{x}$ của $\mathbb{R}^m$.
:::

::: lean def:residual
:::

::: definition def:least-squares-solution (Nghiệm bình phương tối thiểu)
Một vectơ $\hat{\mathbf{x}}$ của $\mathbb{R}^n$ là một **nghiệm bình phương tối thiểu** của $A\mathbf{x} = \mathbf{b}$ khi phần dư của nó ngắn nhất có thể:
$$ \lVert \mathbf{b} - A\hat{\mathbf{x}} \rVert \le \lVert \mathbf{b} - A\mathbf{x} \rVert \qquad\text{với mọi } \mathbf{x} \text{ thuộc } \mathbb{R}^n . $$
:::

::: lean def:least-squares-solution
:::

Tên gọi đến từ bình phương của độ dài. Thành phần thứ $i$ của phần dư là sai số $r_i = b_i - (A\mathbf{x})_i$ của phương trình thứ $i$, và $\lVert \mathbf{r} \rVert^2 = r_1^2 + \dots + r_m^2$. Vậy một nghiệm bình phương tối thiểu làm cho tổng bình phương các sai số nhỏ nhất. Độ dài và bình phương của nó đạt giá trị nhỏ nhất tại cùng một $\mathbf{x}$.

::: example ex:lsq-mean (Ba lần đo)
Với cái bàn, $A$ là cột $(1, 1, 1)$ và $\mathbf{b} = (5.1, 4.9, 5.3)$. Tổng bình phương các sai số là
$$ (5.1 - x)^2 + (4.9 - x)^2 + (5.3 - x)^2 = 3(x - 5.1)^2 + 0.08 . $$
Để kiểm tra, viết mỗi số hạng dưới dạng $((b_i - 5.1) - (x - 5.1))^2$ rồi khai triển. Các số hạng chéo bằng $-2(x - 5.1)$ nhân với $(0 + (-0.2) + 0.2) = 0$, và còn lại các bình phương $0^2 + 0.2^2 + 0.2^2 = 0.08$. Tổng nhỏ nhất khi $x = 5.1$, tức là giá trị trung bình. Tổng nhỏ nhất bằng $0.08$, và phần dư là $(0, -0.2, 0.2)$.
:::

Cùng phép tính đó đúng cho $m$ số bất kỳ $b_1, \dots, b_m$: nghiệm bình phương tối thiểu của $x = b_1, \dots, x = b_m$ là trung bình của chúng. @exr:lsq-mean-minimizes yêu cầu bạn chứng minh điều này.

::: example ex:lsq-not-unique (Một nghiệm không duy nhất)
Cho $A$ có hai cột bằng nhau $(1, 1)$ và $(1, 1)$, và cho $\mathbf{b} = (1, 3)$. Khi đó $A\mathbf{x} = (x_1 + x_2)(1, 1)$, và bình phương sai số $(1 - s)^2 + (3 - s)^2$ với $s = x_1 + x_2$ nhỏ nhất khi $s = 2$. Mọi $\mathbf{x}$ có $x_1 + x_2 = 2$ đều là nghiệm bình phương tối thiểu, chẳng hạn $(2, 0)$, $(1, 1)$ và $(0, 2)$. Chúng có cùng phần dư $(-1, 1)$.
:::

::: example ex:lsq-other-measures (Những cách khác để đo khoảng cách)
Bình phương tối thiểu là một lựa chọn trong nhiều lựa chọn.

1. Tổng các giá trị tuyệt đối $|r_1| + \dots + |r_m|$ cho phương pháp độ lệch tuyệt đối nhỏ nhất. Với các số $1$, $2$ và $9$, nó chọn trung vị $2$, còn bình phương tối thiểu chọn trung bình $4$. Giá trị lớn $9$ kéo trung bình mạnh hơn nhiều so với trung vị.
2. Sai số lớn nhất $\max |r_i|$ cho phép khớp minimax. Với $1$, $2$ và $9$, nó chọn $5$, điểm giữa của khoảng giá trị.
3. Không cách nào trong hai cách này là độ dài sinh bởi một tích trong, nên hình học của Chương 10 không áp dụng được, và $\mathbf{x}$ tốt nhất không đến từ các phương trình tuyến tính.
:::

Bình phương tối thiểu thắng thế trong hầu hết các ngành khoa học vì lý do thứ ba. Bình phương độ dài đến từ tích vô hướng, nên $\mathbf{x}$ tốt nhất được cho bởi một phép chiếu, và một phép chiếu là nghiệm của các phương trình tuyến tính.

## Hình ảnh hình học

Khi $\mathbf{x}$ chạy khắp $\mathbb{R}^n$, vectơ $A\mathbf{x}$ chạy khắp không gian cột $C(A)$. Vậy một nghiệm bình phương tối thiểu làm cho $A\hat{\mathbf{x}}$ là điểm của $C(A)$ gần $\mathbf{b}$ nhất. Chương 10 đã tìm ra điểm đó.

::: proposition prop:lsq-projection (Bình phương tối thiểu và phép chiếu)
Cho $\mathbf{p}$ là hình chiếu trực giao của $\mathbf{b}$ lên $C(A)$. Một vectơ $\hat{\mathbf{x}}$ là nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ khi và chỉ khi $A\hat{\mathbf{x}} = \mathbf{p}$. Nghiệm bình phương tối thiểu luôn tồn tại, và mọi nghiệm như vậy có cùng phần dư $\mathbf{b} - \mathbf{p}$, nằm trong $C(A)^{\perp}$.
:::

::: proof
Không gian cột là một không gian con hữu hạn chiều của $\mathbb{R}^m$, nên theo @cor:orth-basis-exists nó có một cơ sở trực chuẩn, và theo @prop:orth-projection-formula hình chiếu $\mathbf{p}$ tồn tại. Vì $\mathbf{p}$ thuộc $C(A)$, có một $\hat{\mathbf{x}}$ với $A\hat{\mathbf{x}} = \mathbf{p}$. Theo @thm:best-approximation, $\lVert \mathbf{b} - \mathbf{w} \rVert > \lVert \mathbf{b} - \mathbf{p} \rVert$ với mọi $\mathbf{w} \neq \mathbf{p}$ thuộc $C(A)$. Với $\mathbf{w} = A\mathbf{x}$, điều này cho ta hai điều. Nếu $A\hat{\mathbf{x}} = \mathbf{p}$ thì $\hat{\mathbf{x}}$ là một nghiệm bình phương tối thiểu. Nếu $A\hat{\mathbf{x}} \neq \mathbf{p}$ thì phần dư của $\hat{\mathbf{x}}$ dài hơn phần dư của một vectơ $\mathbf{x}$ có $A\mathbf{x} = \mathbf{p}$, nên $\hat{\mathbf{x}}$ không phải là nghiệm bình phương tối thiểu. Theo @def:orthogonal-projection, phần dư $\mathbf{b} - \mathbf{p}$ nằm trong $C(A)^{\perp}$.
:::

::: lean prop:lsq-projection
:::

Nếu $\mathbf{b}$ thuộc $C(A)$ thì $\mathbf{p} = \mathbf{b}$, và các nghiệm bình phương tối thiểu chính là các nghiệm thông thường, với phần dư $\mathbf{0}$. Vậy bình phương tối thiểu không thay đổi câu trả lời khi hệ có nghiệm. Nó chỉ cho một câu trả lời khi hệ không có nghiệm.

::: example ex:lsq-opening (Ví dụ mở đầu)
Với các cột $\mathbf{a}_1 = (1, 1, 0)$, $\mathbf{a}_2 = (0, 1, 1)$ và $\mathbf{b} = (1, 0, 0)$ của @fig:least-squares-opening, mặt phẳng $C(A)$ có vectơ pháp tuyến $\mathbf{n} = (1, -1, 1)$, vì $\mathbf{n} \cdot \mathbf{a}_1 = \mathbf{n} \cdot \mathbf{a}_2 = 0$. Vậy $C(A)^{\perp}$ là đường thẳng đi qua $\mathbf{n}$, và phần dư là hình chiếu của $\mathbf{b}$ lên đường thẳng đó:
$$ \mathbf{b} - \mathbf{p} = \frac{\mathbf{b} \cdot \mathbf{n}}{\mathbf{n} \cdot \mathbf{n}}\,\mathbf{n} = \tfrac13(1, -1, 1), \qquad \mathbf{p} = (1, 0, 0) - \tfrac13(1, -1, 1) = (\tfrac23, \tfrac13, -\tfrac13) . $$
Khi đó $\hat x_1\mathbf{a}_1 + \hat x_2\mathbf{a}_2 = (\hat x_1, \hat x_1 + \hat x_2, \hat x_2) = \mathbf{p}$ cho $\hat x_1 = \tfrac23$ và $\hat x_2 = -\tfrac13$. Bình phương sai số nhỏ nhất là $\lVert \mathbf{b} - \mathbf{p} \rVert^2 = \tfrac13$.
:::

Cách đi qua vectơ pháp tuyến này chỉ dùng được khi $C(A)^{\perp}$ là một đường thẳng mà ta đã biết. @sec:normal-equations đưa ra một cách luôn dùng được.

::: pitfall pit:lsq-scaling
Nhân một phương trình với một số không làm thay đổi tập nghiệm của một hệ có nghiệm, nhưng nó làm thay đổi nghiệm bình phương tối thiểu. Hệ $x = 1$, $x = 3$ có nghiệm bình phương tối thiểu $2$. Viết phương trình thứ hai thành $2x = 6$: tổng $(1 - x)^2 + (6 - 2x)^2$ nhỏ nhất tại $x = 2.6$, vì đạo hàm $-2(1 - x) - 4(6 - 2x) = 10x - 26$ của nó bằng 0 tại đó. Giờ đây phương trình thứ hai có sức nặng gấp bốn lần. Hãy chủ động chọn tỉ lệ của mỗi phương trình, như @exr:lsq-weighted làm.
:::

::: pitfall pit:lsq-vertical
Với một đường thẳng $y = c + dt$, các sai số $r_i = y_i - (c + dt_i)$ là các khoảng cách theo phương thẳng đứng giữa các điểm và đường thẳng, không phải khoảng cách từ các điểm tới đường thẳng. Khớp $t$ như một hàm số của $y$ thì dùng các khoảng cách theo phương nằm ngang và cho một đường thẳng khác, trừ khi tất cả các điểm nằm trên một đường thẳng.
:::

::: check chk:inconsistent-systems
1. Tìm nghiệm bình phương tối thiểu của $x = 1$, $x = 2$, $x = 6$, và tổng bình phương sai số nhỏ nhất.
2. Chứng minh rằng hệ $c + dt_i = y_i$ với các điểm $(0, 0)$, $(1, 1)$ và $(2, 1)$ không có nghiệm.
3. Nếu $\mathbf{b}$ trực giao với mọi cột của $A$, thì các nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ là gì?
:::
