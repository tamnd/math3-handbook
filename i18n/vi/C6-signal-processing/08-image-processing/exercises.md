---
title: "Bài tập"
source: content/C6-signal-processing/08-image-processing/exercises.md
source_hash: "4ab2212c"
translator: agent
reviewed_by: ""
---

::: exercise exr:imgp-mean {level=1}
Áp dụng phép lấy trung bình của $3 \times 3$ điểm ảnh cho ảnh
$$ \begin{pmatrix} 0 & 0 & 9 & 9 \\ 0 & 0 & 9 & 9 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} $$
với điểm ảnh gần nhất ở ngoài ảnh. Dùng hai lượt, trước hết dọc theo các hàng rồi dọc theo các cột.
:::

::: exercise exr:imgp-median-rows {level=1}
Một ảnh có các hàng $(1, 1, 5, 5)$, $(1, 9, 5, 5)$ và $(1, 1, 5, 5)$. Tính trung vị của cửa sổ $3 \times 3$ cho hai điểm ảnh ở trong của hàng giữa. Tính cả trung bình của các cửa sổ đó.
:::

::: exercise exr:imgp-binomial {level=1}
Mặt nạ có các hàng $(1, 2, 1)$, $(2, 4, 2)$, $(1, 2, 1)$ có tách biến không? Bạn phải chia nó cho số nào để nó giữ nguyên các ảnh hằng?
:::

::: exercise exr:imgp-separable {level=2}
Chứng minh @prop:imgp-separable. Chứng tỏ rằng phần thứ hai cũng đúng ở mép ảnh, với điểm ảnh gần nhất ở ngoài ảnh trong cả hai lượt.
:::

::: exercise exr:imgp-ramp {level=2}
Cho $f[i, j] = \alpha j + \beta i + \gamma$. Tính cả hai đầu ra của các mặt nạ @eq:imgp-sobel tại một điểm ảnh ở trong. Mặt nạ thứ nhất cho gì ở cột đầu tiên?
:::

::: exercise exr:imgp-equalization {level=2}
Chứng minh phần 2 của @prop:imgp-equalization. Cho một ảnh và một $t$ mà tỉ lệ nhỏ hơn $t$.
:::

::: exercise exr:imgp-median {level=2}
Chứng minh @prop:imgp-median. Bằng một ví dụ, chứng tỏ rằng phần 1 sai với một hàm nghịch biến thay cho một hàm không giảm, khi cửa sổ có một số chẵn điểm ảnh và ta lấy giá trị nhỏ hơn trong hai giá trị ở giữa.
:::

::: exercise exr:imgp-square {level=2}
Cho $f$ bằng $1$ trên hình vuông $|x_1| \le \frac12$, $|x_2| \le \frac12$, và bằng $0$ ở ngoài. Tính các hình chiếu ở các góc $0^\circ$ và $45^\circ$. Kiểm tra rằng cả hai có cùng tích phân.
:::

::: exercise exr:imgp-two-pixels {level=2}
Cho $X = (X_1, X_2)$ có ma trận hiệp phương sai với các hàng $(1, \rho)$ và $(\rho, 1)$, trong đó $0 < \rho < 1$. Tìm biến đổi Karhunen-Loève và độ lợi mã hóa của nó. So sánh nó với các côsin khi $N = 2$, và tính độ lợi theo dB với $\rho = 0.95$.
:::

::: exercise exr:imgp-ramp-kernel {level=2}
Tính $K(s) = \int_{-1/(2d)}^{1/(2d)} |\sigma| \, e^{2\pi i s \sigma} \, d\sigma$ tại các điểm $s = ld$, và suy ra @eq:imgp-ramp-kernel.
:::

::: exercise exr:imgp-dct {level=3}
Chứng minh @prop:imgp-dct.
:::

::: exercise exr:imgp-gradient-norm {level=3}
Cho $D$ là ánh xạ của @def:imgp-total-variation.

1. Chứng tỏ rằng $\lVert Du \rVert^2 \le 8 \lVert u \rVert^2$ với mọi ảnh $u$.
2. Dùng @prop:imgp-dct để tìm hằng số nhỏ nhất cho các ảnh có $N \times N$ điểm ảnh, $N \ge 2$.
:::

::: exercise exr:imgp-box {level=3}
Cho $f$ là một hàng gồm $n_1$ số không, rồi $w$ phần tử $h > 0$, rồi $n_2$ số không. Tìm nghiệm của @eq:imgp-rof với $\lambda > 0$ nhỏ, và nói rõ $\lambda$ phải nhỏ đến mức nào. Tính nghiệm đó với $n_1 = n_2 = 4$, $w = 2$, $h = 3$ và $\lambda = 1$.
:::

::: exercise exr:imgp-wiener {level=3}
Chứng minh @prop:imgp-wiener-deconvolution theo các bước sau.

1. Chứng tỏ rằng $\mathbb{E} \, \overline{\hat f[k]} \, \hat f[k']$ là $0$ với hai tần số khác nhau, và là $MN \, S_f[k]$ với hai tần số bằng nhau.
2. Cho $V$ là tích chập với $v$. Chứng tỏ rằng $\mathbb{E} \, (Vg - f)[x] \, g[y] = 0$ với mọi điểm ảnh $x, y$.
3. Suy ra $\mathbb{E} \lVert Bg - f \rVert^2 = \mathbb{E} \lVert (B - V) g \rVert^2 + \mathbb{E} \lVert Vg - f \rVert^2$, và hoàn thành chứng minh.
:::

::: exercise exr:imgp-zero-crossings {level=4 source=marrhildreth1980}
Marr và Hildreth tìm các cạnh tại các không điểm của $\Delta (G_s * f)$. Hãy viết một báo cáo.

1. Tính $\Delta G_s$, và chứng tỏ rằng tích phân của nó là $0$.
2. Vì sao một bộ lọc $\Delta G_s$ là đủ, trong khi gradient cần hai bộ lọc? Nó có tách biến không?
3. So sánh các không điểm với các điểm có độ dốc lớn nhất, cho một bước nhảy dọc theo một đường thẳng và cho một hình tròn bán kính $R$. Với hình tròn, chúng cách nhau bao xa?
4. Một không điểm của $\Delta u$ không nhất thiết là một cạnh. Cho một ví dụ trong một chiều.
:::

::: exercise exr:imgp-scale-axioms {level=4 source=witkin1983}
Những tính chất nào buộc ta phải có hàm Gauss trên một đường thẳng? Cho $k$ là một mật độ xác suất trên $\mathbb{R}$ có kỳ vọng $0$ và phương sai $1$, và cho $k_t(x) = \frac{1}{\sqrt t} k(\frac{x}{\sqrt t})$ với $t > 0$. Giả sử $k_s * k_t = k_{s+t}$ với mọi $s, t > 0$.

1. Chứng tỏ rằng $k$ là mật độ của phân phối chuẩn tắc.
2. Giả thiết nào nói rằng mọi độ rộng được đối xử như nhau, và giả thiết nào nói rằng làm trơn hai lần là làm trơn một lần?
3. Đọc trong bài báo của Witkin xem ông theo dõi các không điểm của đạo hàm cấp hai qua mọi độ rộng thế nào.
:::

::: exercise exr:imgp-compute {level=2 compute=true}
Tính các hình chiếu của các hình elip `Phantom` trong `examples/C6/imaging` ở $8$, $16$, $32$, $64$ và $180$ góc. Dựng lại bức ảnh bằng @alg:imgp-back-projection trên $64 \times 64$ điểm ảnh, và in ra căn của sai số bình phương trung bình. Từ bao nhiêu góc trở đi thì sai số gần như không giảm nữa?
:::

::: exercise exr:imgp-lean {level=2 lean=true}
Chứng minh trong Lean rằng $e^{-x^2} e^{-y^2} = e^{-(x^2 + y^2)}$ với $x$ và $y$ thực. Điều này thuộc về @thm:imgp-gaussian hay thuộc về mệnh đề đảo của nó?
:::

::: lean exr:imgp-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao chương trình tìm hình tròn trước hết lại làm cho bức ảnh kém nét đi.
- Thảo luận với nhóm của bạn: một bức ảnh chụp một trang chữ có nhiễu. Bạn sẽ thử những bộ lọc nào của chương này, và mỗi bộ lọc sẽ làm gì với các nét chữ mảnh?
- Dạy cho ai đó một máy quét nhìn thấy bên trong một vật thể bằng cách nào. Dùng bóng của một cái cốc và một cây bút chì từ ba hướng.
- Dự án: lấy một bức ảnh chụp đen trắng, và chạy các bước của @alg:imgp-jpeg trên mọi khối của nó với nhiều tỉ lệ. Vẽ đồ thị số các hệ số khác $0$ theo sai số.
