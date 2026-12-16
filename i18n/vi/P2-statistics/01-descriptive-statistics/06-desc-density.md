---
title: Biểu đồ tần số ghép nhóm và ước lượng mật độ hạt nhân
source: content/P2-statistics/01-descriptive-statistics/06-desc-density.md
source_hash: "5f8a23c7"
translator: agent
reviewed_by: ""
---

Khi $F$ có một hàm mật độ $f$, hình vẽ của $f$ cho thấy nhiều hơn hình vẽ của $F$: các giá trị dồn lại ở đâu, có một đỉnh hay hai đỉnh, các đuôi giảm nhanh đến đâu. Hàm phân phối thực nghiệm không có mật độ, nên ta phải làm trơn nó. Mục này nghiên cứu hai cách thường dùng, biểu đồ tần số ghép nhóm và ước lượng mật độ hạt nhân. Mỗi cách có một con số quyết định mức độ làm trơn, và mỗi cách đánh đổi độ chệch lấy phương sai.

## Biểu đồ tần số ghép nhóm như một ước lượng

Biểu đồ tần số ghép nhóm của S13 đếm các giá trị trong các khoảng chia có độ rộng bằng nhau. Để biến nó thành một ước lượng của $f$, ta chia số đếm cho $n$ và cho độ rộng khoảng chia $h$. Cho các khoảng chia là các khoảng $B_j = (a + (j-1)h, \, a + jh]$ với $j$ nguyên, và gọi $N_j$ là số giá trị của mẫu nằm trong $B_j$. Ước lượng bằng biểu đồ tần số ghép nhóm là
$$ \hat{f}(x) = \frac{N_j}{nh} \quad \text{với } x \in B_j . $$
Nó là một hàm bậc thang có tổng diện tích $\sum_j h \frac{N_j}{nh} = 1$, nên nó là một hàm mật độ.

Cố định $x$ trong khoảng chia $B_j$, và gọi $p_j = F(a + jh) - F(a + (j-1)h)$ là xác suất của khoảng chia đó. Số đếm $N_j$ có phân phối nhị thức với các tham số $n$ và $p_j$, như trong @prop:desc-ecdf-moments. Vậy
$$ \mathbb{E}[\hat{f}(x)] = \frac{p_j}{h}, \qquad \operatorname{Var}(\hat{f}(x)) = \frac{p_j (1 - p_j)}{n h^2} . $$
Kỳ vọng $\frac{p_j}{h}$ là trung bình của $f$ trên khoảng chia, không phải $f(x)$. Nếu $f$ có đạo hàm bị chặn, kỳ vọng này khác $f(x)$ không quá $h \sup \lvert f' \rvert$. Với $h$ nhỏ, $p_j \approx f(x) h$, và phương sai xấp xỉ $\frac{f(x)}{nh}$.

Hai sai số kéo về hai phía ngược nhau. Một khoảng chia hẹp có độ chệch nhỏ và ít giá trị, nên chiều cao nhảy lên xuống từ khoảng chia này sang khoảng chia khác. Một khoảng chia rộng có nhiều giá trị và độ chệch lớn, nên nó làm phẳng các đỉnh. Sai số bình phương trung bình xấp xỉ $C_1 h^2 + \frac{C_2}{nh}$, nhỏ nhất khi $h$ có cỡ $n^{-1/3}$. @fig:desc-histogram-bins cho thấy ba trường hợp trên cùng một mẫu mô phỏng.

::: figure fig:desc-histogram-bins {fig=p2-desc-histogram-bins width=1}
Ba biểu đồ tần số ghép nhóm của cùng một mẫu mô phỏng gồm 200 giá trị từ một hỗn hợp của hai phân phối chuẩn. Các trọng số là 0.6 cho kỳ vọng 0 và 0.4 cho kỳ vọng 2, và cả hai phân phối có độ lệch chuẩn 0.5. Mật độ thật được vẽ nét đứt. (a) Độ rộng khoảng chia 0.1 cho một hình nhiều nhiễu. (b) Độ rộng khoảng chia 0.5 cho thấy cả hai đỉnh. (c) Độ rộng khoảng chia 2 che mất hai đỉnh.
:::

Biểu đồ tần số ghép nhóm còn hai khuyết điểm nữa. Giá trị của nó phụ thuộc vào điểm bắt đầu $a$ của các khoảng chia, và dời $a$ đi $\frac{h}{2}$ có thể làm thay đổi hình dạng. Các bậc của nó tạo ra các bước nhảy trong ước lượng ở những chỗ $f$ không có bước nhảy nào.

## Ước lượng mật độ hạt nhân

Ước lượng hạt nhân đặt một cái bướu nhỏ và trơn tại mỗi giá trị dữ liệu và cộng các bướu lại. Bướu là một hàm mật độ $K$, gọi là hạt nhân, được co giãn theo một độ rộng $h$.

::: definition def:desc-kde (Ước lượng mật độ hạt nhân)
Cho $K$ là một hàm mật độ xác suất trên $\mathbb{R}$ và $h > 0$. **Ước lượng mật độ hạt nhân** từ mẫu $X_1, \ldots, X_n$ với hạt nhân $K$ và **độ rộng băng** $h$ là
$$ \hat{f}_h(x) = \frac{1}{nh} \sum_{i=1}^n K\Bigl( \frac{x - X_i}{h} \Bigr) , \qquad x \in \mathbb{R} . $$
:::

Hạt nhân thường dùng là hàm mật độ chuẩn tắc $K(u) = \frac{1}{\sqrt{2\pi}} e^{-u^2/2}$. Khi đó mỗi bướu là một hàm mật độ chuẩn với kỳ vọng $X_i$ và độ lệch chuẩn $h$, và ước lượng là trung bình của chúng. Murray Rosenblatt và Emanuel Parzen đưa ra các ước lượng này và chứng minh các tính chất đầu tiên của chúng [@rosenblatt1956; @parzen1962].

::: proposition prop:desc-kde-density (Một ước lượng hạt nhân là một hàm mật độ)
Hàm $\hat{f}_h$ là một hàm mật độ xác suất với mọi mẫu. Nếu các $X_i$ có hàm mật độ $f$, thì với mọi $x$
$$ \mathbb{E}[\hat{f}_h(x)] = \int_{\mathbb{R}} K(u) \, f(x - hu) \, du . $$
:::

::: proof
Mỗi số hạng không âm, nên $\hat{f}_h \ge 0$. Với một số hạng, phép đổi biến $u = \frac{x - X_i}{h}$, $dx = h \, du$ cho $\int \frac1h K(\frac{x - X_i}{h}) \, dx = \int K(u) \, du = 1$. Trung bình của $n$ tích phân như vậy bằng 1. Với kỳ vọng, mọi số hạng có cùng phân phối, nên
$$ \mathbb{E}[\hat{f}_h(x)] = \frac1h \int K\Bigl(\frac{x - y}{h}\Bigr) f(y) \, dy = \int K(u) \, f(x - hu) \, du , $$
với phép đổi biến $y = x - hu$.
:::

Kỳ vọng là một trung bình có trọng số của $f$ gần $x$, trên một cửa sổ có độ rộng khoảng $h$. Vậy ước lượng hạt nhân có cùng sự đánh đổi như biểu đồ tần số ghép nhóm. Cho $K$ đối xứng với $\int u^2 K(u) \, du = 1$, như hạt nhân chuẩn, và cho $f$ có đạo hàm cấp hai bị chặn. Khai triển Taylor của $f(x - hu)$ đến cấp hai cho một độ chệch xấp xỉ $\frac{h^2}{2} f''(x)$; số hạng cấp một triệt tiêu vì $K$ đối xứng. Phương sai xấp xỉ $\frac{f(x)}{nh} \int K^2$. Sai số bình phương trung bình xấp xỉ $C_1 h^4 + \frac{C_2}{nh}$, nhỏ nhất khi $h$ có cỡ $n^{-1/5}$.

## Chọn độ rộng băng

Hằng số tốt nhất đứng trước $n^{-1/5}$ phụ thuộc vào $f''$, mà ta không biết. Một quy tắc kinh nghiệm tính hằng số đó cho một $f$ chuẩn với độ lệch chuẩn $\sigma$. Với hạt nhân chuẩn, kết quả là $h = (\frac43)^{1/5} \sigma n^{-1/5} \approx 1.06 \, \sigma n^{-1/5}$. Bernard Silverman đề xuất một phiên bản nhỏ hơn, có tính đến cả các giá trị nằm xa [@silverman1986]:
$$ h = 0.9 \, \min\Bigl( s, \frac{Q_3 - Q_1}{1.34} \Bigr) \, n^{-1/5} . $$
Quy tắc này là một điểm khởi đầu tốt cho một phân phối có một đỉnh. Với một phân phối có hai đỉnh, nó làm trơn quá mức, và nên thử thêm một nửa và gấp đôi giá trị đó.

::: algorithm alg:desc-kde (Ước lượng mật độ hạt nhân)
Đầu vào: dữ liệu $x_1, \ldots, x_n$, một độ rộng băng $h > 0$ và một lưới các điểm $z_1, \ldots, z_m$. Đầu ra: các giá trị của $\hat{f}_h$ tại các điểm lưới.

1. Nếu không cho $h$, tính $s$ và các tứ phân vị, và cho $h$ là giá trị của Silverman.
2. Với mỗi điểm lưới $z$, đặt $S = 0$.
3. Với mỗi giá trị dữ liệu $x_i$, đặt $u = \frac{z - x_i}{h}$ và cộng $\frac{1}{\sqrt{2\pi}} e^{-u^2/2}$ vào $S$.
4. Trả về $\hat{f}_h(z) = \frac{S}{nh}$.
:::

```go file=examples/P2/describe/describe.go region=kde
sum := 0.0
for _, xi := range xs {
    u := (x - xi) / h
    sum += math.Exp(-u*u/2) / math.Sqrt(2*math.Pi)
}
return sum / (float64(len(xs)) * h)
```

Khối lượng công việc là $mn$ lần tính hạt nhân. Với dữ liệu lớn, các bướu trước hết được ghép nhóm trên một lưới mịn rồi được cộng lại bằng biến đổi Fourier nhanh. Việc ghép nhóm làm thay đổi kết quả một lượng nhỏ, và lưới càng mịn thì lượng này càng nhỏ.

::: example ex:desc-kde-sleep (Một ước lượng hạt nhân của dữ liệu giấc ngủ)
Với dữ liệu giấc ngủ, $s = 1.23$ và các tứ phân vị tuyến tính là 1.05 và 1.7, nên $\frac{Q_3 - Q_1}{1.34} = 0.485$. Giá trị nhỏ nhất là 0.485, và $h = 0.9 \cdot 0.485 \cdot 10^{-1/5} = 0.28$. @fig:desc-kde cho thấy mười bướu, mỗi bướu có chiều cao $\frac{1}{10 \cdot 0.28 \sqrt{2\pi}} = 0.14$, và tổng của chúng. Ước lượng có một đỉnh cao gần 1.3, nơi sáu giá trị dồn lại, và một bướu nhỏ tách riêng tại 4.6.
:::

::: figure fig:desc-kde {fig=p2-desc-kde width=1}
(a) Ước lượng hạt nhân của dữ liệu giấc ngủ với hạt nhân chuẩn và $h = 0.28$: mười bướu, vẽ nét mảnh, và tổng của chúng, chính là ước lượng. (b) Các ước lượng hạt nhân của mẫu ở @fig:desc-histogram-bins với các độ rộng băng 0.09 (nét mảnh), 0.34 (nét đậm) và 1.4 (nét gạch chấm). Ước lượng ở giữa dùng giá trị của Silverman; mật độ thật được vẽ nét đứt.
:::

::: pitfall pit:desc-kde-support (Khối lượng nằm ngoài các giá trị có thể có)
Thời gian chờ là số dương, nhưng một hạt nhân chuẩn tại một giá trị gần 0 đặt một phần khối lượng xuống dưới 0. Khi đó ước lượng quá thấp gần 0 và dương ở chỗ $f$ bằng 0. Với dữ liệu có một cận, hãy ước lượng mật độ của một phép biến đổi, như $\ln X$ với $X$ dương, rồi biến đổi ngược lại.
:::

::: check chk:desc-density
1. Một biểu đồ tần số ghép nhóm của 500 giá trị có một khoảng chia độ rộng 0.2 chứa 40 giá trị. Tìm chiều cao của ước lượng trên khoảng chia đó.
2. Tìm độ rộng băng của Silverman với $n = 1000$ giá trị chuẩn có $s = 2$ và $Q_3 - Q_1 = 2.7$.
3. Vì sao ước lượng hạt nhân ở @fig:desc-kde (a) có tổng diện tích bằng 1, dù nó có mười bướu?
:::
