---
title: Khớp đường thẳng và đường cong
source: content/A1-linear-algebra/11-least-squares/03-fitting.md
source_hash: "c78a403e"
translator: agent
reviewed_by: ""
---

Một lò xo giãn ra khi bạn treo vật nặng vào nó. Bạn treo 0, 1, 2 và 3 đơn vị khối lượng và đọc được các độ dài 1, 2, 2 và 4. Định luật Hooke nói rằng độ dài là $c + dt$ với khối lượng $t$, nhưng các số đo có sai số, và không có đường thẳng nào đi qua cả bốn điểm. Bạn muốn tìm đường thẳng được dữ liệu ủng hộ nhiều nhất. Đây là bài toán của @eq:lsq-four-points, và câu trả lời là đường thẳng $y = 0.9 + 0.9t$ của @ex:lsq-normal-line. Mục này khớp đường thẳng, đa thức, đường tròn và quỹ đạo theo cùng một cách.

## Đường hồi quy

::: definition def:regression-line (Đường hồi quy)
Cho $(t_1, y_1), \dots, (t_m, y_m)$ là các điểm của mặt phẳng, trong đó không phải mọi $t_i$ đều bằng nhau. **Đường hồi quy** của các điểm này là đường thẳng $y = \hat c + \hat d\,t$, trong đó $(\hat c, \hat d)$ là nghiệm bình phương tối thiểu của hệ $c + d\,t_i = y_i$ với $i = 1, \dots, m$.
:::

::: lean def:regression-line
:::

Ma trận của hệ có các cột $\mathbf{1} = (1, \dots, 1)$ và $\mathbf{t} = (t_1, \dots, t_m)$. Hai cột này độc lập tuyến tính vì không phải mọi $t_i$ đều bằng nhau, nên theo @thm:least-squares-unique, đường hồi quy là duy nhất. Hệ số góc và tung độ gốc của nó có công thức ngắn gọn theo các trung bình $\bar t = (t_1 + \dots + t_m)/m$ và $\bar y = (y_1 + \dots + y_m)/m$.

::: proposition prop:regression-line (Công thức của đường hồi quy)
Đường hồi quy của các điểm $(t_1, y_1), \dots, (t_m, y_m)$ đi qua điểm trung bình $(\bar t, \bar y)$, và hệ số góc của nó là
$$ \hat d = \frac{\sum_{i=1}^{m} (t_i - \bar t)(y_i - \bar y)}{\sum_{i=1}^{m} (t_i - \bar t)^2}, \qquad \hat c = \bar y - \hat d\,\bar t . $$ {#eq:lsq-regression-line}
Tổng các phần dư $r_i = y_i - \hat c - \hat d\,t_i$ bằng $0$.
:::

::: proof
Hệ phương trình chuẩn nói rằng $\mathbf{1} \cdot \mathbf{r} = 0$ và $\mathbf{t} \cdot \mathbf{r} = 0$ với phần dư $\mathbf{r}$. Phương trình thứ nhất nói rằng tổng các phần dư bằng 0. Nó có dạng $\sum y_i - m\hat c - \hat d \sum t_i = 0$, và chia cho $m$ ta được $\hat c + \hat d\,\bar t = \bar y$. Vậy đường thẳng đi qua $(\bar t, \bar y)$. Lấy phương trình thứ hai trừ đi $\bar t$ lần phương trình thứ nhất, ta được $\sum (t_i - \bar t)\,r_i = 0$. Với $\hat c = \bar y - \hat d\,\bar t$, phần dư là $r_i = (y_i - \bar y) - \hat d\,(t_i - \bar t)$, nên
$$ \sum_{i=1}^{m} (t_i - \bar t)(y_i - \bar y) - \hat d \sum_{i=1}^{m} (t_i - \bar t)^2 = 0 . $$
Tổng thứ hai dương vì không phải mọi $t_i$ đều bằng $\bar t$, và chia cho nó ta được $\hat d$.
:::

::: lean prop:regression-line
:::

::: example ex:lsq-regression (Lò xo)
Với các điểm $(0, 1)$, $(1, 2)$, $(2, 2)$ và $(3, 4)$, các trung bình là $\bar t = 1.5$ và $\bar y = 2.25$. Các độ lệch $t_i - \bar t$ là $-1.5, -0.5, 0.5, 1.5$, và các độ lệch $y_i - \bar y$ là $-1.25, -0.25, -0.25, 1.75$. Vậy
$$ \hat d = \frac{1.875 + 0.125 - 0.125 + 2.625}{2.25 + 0.25 + 0.25 + 2.25} = \frac{4.5}{5} = 0.9, \qquad \hat c = 2.25 - 0.9 \cdot 1.5 = 0.9 . $$
Các phần dư là $0.1$, $0.2$, $-0.7$ và $0.4$. Tổng của chúng bằng 0, và tổng bình phương của chúng là $0.70$. @fig:regression-line vẽ đường thẳng và các phần dư.
:::

::: figure fig:regression-line {fig=a1-regression-line width=0.7}
Đường hồi quy $y = 0.9 + 0.9t$ của bốn điểm $(0, 1)$, $(1, 2)$, $(2, 2)$ và $(3, 4)$. Các đoạn thẳng đứng là các phần dư $0.1$, $0.2$, $-0.7$ và $0.4$. Đường thẳng đi qua điểm trung bình $(\bar t, \bar y) = (1.5, 2.25)$.
:::

Tên gọi “bình phương tối thiểu” có một hình ảnh. Dựng trên mỗi phần dư một hình vuông có một cạnh là phần dư đó. Bình phương độ dài $\lVert \mathbf{r} \rVert^2$ là tổng diện tích các hình vuông, và đường hồi quy làm cho diện tích này nhỏ nhất. Mọi đường thẳng khác đều cho diện tích lớn hơn, như @fig:residuals-squares cho thấy với đường thẳng $y = 1 + 0.8t$, có các phần dư $0$, $0.2$, $-0.6$ và $0.6$.

::: figure fig:residuals-squares {fig=a1-residuals-squares width=0.95}
Các hình vuông dựng trên các phần dư. Bên trái: đường hồi quy, tổng diện tích $0.70$. Bên phải: đường thẳng $y = 1 + 0.8t$, tổng diện tích $0.76$. Không có đường thẳng nào có tổng diện tích nhỏ hơn đường hồi quy.
:::

::: example ex:lsq-regression-nonexample (Các điểm nằm trên cùng một đường thẳng đứng)
Nếu mọi $t_i$ đều bằng nhau, chẳng hạn $t_i = 2$, thì các cột $\mathbf{1}$ và $\mathbf{t} = 2\cdot\mathbf{1}$ phụ thuộc tuyến tính. Mọi đường thẳng đi qua điểm $(2, \bar y)$ đều là một phép khớp bình phương tối thiểu, vì giá trị của nó tại $t = 2$ là $\bar y$, và theo @ex:lsq-mean, trung bình là giá trị đơn lẻ tốt nhất. Vậy không có một đường hồi quy duy nhất. Dữ liệu không chứa thông tin nào về hệ số góc.
:::

## Đa thức

Một đường thẳng có thể không khớp với dữ liệu. Mô hình $y = c_0 + c_1 t + \dots + c_d t^d$ với $d + 1$ hệ số chưa biết vẫn tuyến tính theo các ẩn, dù nó không tuyến tính theo $t$. Mỗi điểm cho một phương trình $c_0 + c_1 t_i + \dots + c_d t_i^d = y_i$, và ma trận của hệ có các hàng $(1, t_i, t_i^2, \dots, t_i^d)$. Đây là một [ma trận Vandermonde]{.idx}.

::: proposition prop:lsq-vandermonde (Đa thức khớp là duy nhất)
Nếu có ít nhất $d + 1$ số khác nhau trong các số $t_1, \dots, t_m$ thì ma trận cỡ $m \times (d + 1)$ với các hàng $(1, t_i, \dots, t_i^d)$ có các cột độc lập tuyến tính. Khi đó có đúng một đa thức bậc không quá $d$ khớp với các điểm $(t_i, y_i)$ theo bình phương tối thiểu.
:::

::: proof
Giả sử $A\mathbf{c} = \mathbf{0}$. Khi đó đa thức $c_0 + c_1 t + \dots + c_d t^d$ nhận giá trị 0 tại mỗi $t_i$, nên nó có ít nhất $d + 1$ nghiệm khác nhau. Một đa thức khác không có bậc không quá $d$ có nhiều nhất $d$ nghiệm, nên mọi $c_j$ đều bằng 0. Do đó $N(A) = \{\mathbf{0}\}$, và @thm:least-squares-unique cho phần còn lại.
:::

::: lean prop:lsq-vandermonde
:::

::: algorithm alg:polyfit (Khớp đa thức)
1. nếu $m \le d$: dừng, quá ít điểm
2. với $i = 1, \dots, m$ và $j = 0, \dots, d$:
3. | $a_{ij} \leftarrow t_i^{\,j}$
4. trả về nghiệm bình phương tối thiểu của $A\mathbf{c} = \mathbf{y}$ bằng QR (@alg:lsq-qr)
:::

Hàm Go `PolyFit` của gói `lsq` làm theo các bước này. Nó gọi hàm `QR` của @sec:least-squares-qr, và phần kiểm thử của nó khớp đường thẳng của @ex:lsq-regression.

```go file=examples/A1/lsq/fit.go region=polyfit
if len(t) <= d {
    return nil, ErrTooFewPoints
}
a := qr.Zero(len(t), d+1)
for i, ti := range t {
    p := 1.0
    for j := 0; j <= d; j++ {
        a[i][j] = p // the entry t_i^j of the matrix
        p *= ti
    }
}
return QR(a, y)
```

Bậc cao hơn luôn khớp với dữ liệu tốt không kém, vì các đa thức bậc $d$ nằm trong số các đa thức bậc $d + 1$. Với $m$ điểm và bậc $m - 1$, ma trận Vandermonde vuông khả nghịch, và đa thức đi qua mọi điểm, với phần dư $\mathbf{0}$. @fig:polyfit-degrees cho thấy đó không phải lúc nào cũng là điều bạn muốn.

::: figure fig:polyfit-degrees {fig=a1-polyfit-degrees width=1}
Mười mẫu có nhiễu của $\sin 2\pi t$ trên $[0, 1]$, được khớp bằng các đa thức bậc 1, 3 và 9. Tổng bình phương các phần dư lần lượt là $2.48$, $0.18$ và $0$. Đa thức bậc 9 đi qua mọi điểm, nhưng giữa các điểm nó dao động rất xa đường cong.
:::

::: pitfall pit:lsq-overfitting
Phần dư nhỏ không chứng tỏ rằng một mô hình là tốt. Phép khớp bậc 9 trong @fig:polyfit-degrees có phần dư $\mathbf{0}$, vậy mà nó bám theo nhiễu, và nó dự đoán các giá trị giữa các điểm kém hơn đa thức bậc ba. Hãy giữ số ẩn nhỏ hơn hẳn số điểm dữ liệu, và kiểm tra một mô hình trên dữ liệu mà bạn không dùng để khớp nó.
:::

## Đường tròn và quỹ đạo

Một mô hình có thể trở thành tuyến tính theo các ẩn sau một phép đổi ẩn. Đường tròn tâm $(a, b)$ bán kính $\rho$ là tập các điểm thỏa mãn $(x - a)^2 + (y - b)^2 = \rho^2$. Phương trình này không tuyến tính theo $a$, $b$ và $\rho$. Khai triển nó và chuyển vế các số hạng:
$$ 2a\,x + 2b\,y + c = x^2 + y^2, \qquad c = \rho^2 - a^2 - b^2 . $$
Giờ các ẩn $a$, $b$ và $c$ xuất hiện một cách tuyến tính. Mỗi điểm $(x_i, y_i)$ cho một phương trình có hàng $(2x_i, 2y_i, 1)$ và vế phải $x_i^2 + y_i^2$.

::: example ex:lsq-circle (Một đường tròn qua năm điểm)
Khớp một đường tròn với các điểm $(1, 0)$, $(-1, 0)$, $(0, 1)$, $(0, -1)$ và $(1, 1)$. Hệ và hệ phương trình chuẩn của nó là
$$ \begin{bmatrix} 2 & 0 & 1 \\ -2 & 0 & 1 \\ 0 & 2 & 1 \\ 0 & -2 & 1 \\ 2 & 2 & 1 \end{bmatrix} \begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \\ 2 \end{bmatrix}, \qquad \begin{bmatrix} 12 & 4 & 2 \\ 4 & 12 & 2 \\ 2 & 2 & 5 \end{bmatrix} \begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 4 \\ 4 \\ 6 \end{bmatrix} . $$
Lấy phương trình chuẩn thứ nhất trừ đi phương trình thứ hai, ta được $8a - 8b = 0$, nên $a = b$. Khi đó $16a + 2c = 4$ và $4a + 5c = 6$ cho $a = \tfrac19$ và $c = \tfrac{10}{9}$. Tâm là $(\tfrac19, \tfrac19)$, và $\rho^2 = c + a^2 + b^2 = \tfrac{92}{81}$, nên $\rho = \sqrt{92}/9 \approx 1.066$. Điểm thứ năm kéo đường tròn lệch một chút lên trên và sang phải so với đường tròn đơn vị đi qua bốn điểm đầu, như @fig:circle-fit cho thấy.
:::

::: figure fig:circle-fit {fig=a1-circle-fit width=0.6}
Đường tròn bình phương tối thiểu của năm điểm $(\pm 1, 0)$, $(0, \pm 1)$ và $(1, 1)$, có tâm $(\tfrac19, \tfrac19)$ và bán kính $\sqrt{92}/9 \approx 1.066$. Đường nét đứt là đường tròn đơn vị đi qua bốn điểm đầu.
:::

Phép khớp này làm cho các sai số $x_i^2 + y_i^2 - 2a x_i - 2b y_i - c$ nhỏ. Mỗi sai số như vậy bằng $d_i^2 - \rho^2$, trong đó $d_i$ là khoảng cách từ điểm đến tâm. Đó không phải là khoảng cách $|d_i - \rho|$ từ điểm đến đường tròn, và hai phép khớp hơi khác nhau. Cực tiểu hóa các khoảng cách thật dẫn đến những phương trình không tuyến tính. Phép khớp tuyến tính là một câu trả lời đầu tiên tốt, và máy tính có thể cải thiện nó.

Cùng ý tưởng đó tìm ra một quỹ đạo. Một hành tinh chuyển động trên một elip, và một elip là một đường cônic
$$ a\,x^2 + b\,xy + c\,y^2 + d\,x + e\,y = 1 $$
khi nó không đi qua gốc tọa độ. Mỗi vị trí quan sát được $(x_i, y_i)$ cho một phương trình tuyến tính theo năm ẩn $a, b, c, d, e$. Với hơn năm lần quan sát, bình phương tối thiểu cho ta đường cônic. Đây là loại bài toán mà Gauss đã giải cho hành tinh lùn Ceres năm 1801. Phần ghi chú kể lại câu chuyện đó. @fig:orbit-fit khớp một đường cônic với 15 lần quan sát mô phỏng dọc theo một phần của quỹ đạo.

::: figure fig:orbit-fit {fig=a1-orbit-fit width=0.7}
Một đường cônic được khớp bằng bình phương tối thiểu với 15 lần quan sát mô phỏng, có sai số nhỏ, dọc theo 150 độ của quỹ đạo $r = 2/(1 + 0.25\cos\theta)$ quanh Mặt Trời đặt tại gốc tọa độ. Elip khớp được (nét liền) cách quỹ đạo thật (nét đứt) không quá $0.02$ dọc theo các lần quan sát, và lệch đến $0.09$ ở phía bên kia, nơi không có dữ liệu.
:::

::: check chk:fitting
1. Tìm đường hồi quy của các điểm $(0, 0)$, $(1, 1)$ và $(2, 1)$.
2. Vì sao đường hồi quy luôn đi qua $(\bar t, \bar y)$?
3. Bạn dùng ma trận nào để khớp $y = c_0 + c_1 t + c_2 t^2$ với các điểm $(-1, 2)$, $(0, 0)$, $(1, 1)$ và $(2, 5)$?
4. Viết hệ phương trình tuyến tính cho một đường tròn đi qua các điểm $(0, 0)$, $(2, 0)$, $(0, 2)$ và $(2, 2)$.
:::
