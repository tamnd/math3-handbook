---
title: "Các bộ lọc không tuyến tính"
source: content/C6-signal-processing/08-image-processing/04-imgp-nonlinear.md
source_hash: "b21a893f"
translator: agent
reviewed_by: ""
---

Bộ lọc có mặt nạ là tuyến tính. Mục này xét hai phép toán hữu ích không tuyến tính.

## Trải rộng các mức xám

Một bức ảnh chụp tối có hầu hết các giá trị nằm trong một khoảng nhỏ gần $0$. Ta tìm một hàm tăng $T$ sao cho các giá trị $T(f[i,j])$ lấp đầy đều khoảng từ $0$ đến $1$. **Cân bằng biểu đồ tần số** lấy $T(v)$ là tỉ lệ các điểm ảnh có giá trị không vượt quá $v$.

::: proposition prop:imgp-equalization (Các tỉ lệ đều nhau) {lean="none: Mathlib has no theorem that F(X) is uniform for a continuous distribution function F, and the discrete part needs counting of pixels by values that has no short statement there"}
1. Nếu một biến ngẫu nhiên $X$ có hàm phân phối $F$ liên tục, thì $F(X)$ có phân phối đều trên $[0, 1]$.
2. Cho một ảnh có $n$ điểm ảnh, và cho $T(v)$ là $\frac1n$ lần số điểm ảnh có giá trị không vượt quá $v$. Với $0 \le t \le 1$, tỉ lệ các điểm ảnh có $T(f[i,j]) \le t$ không vượt quá $t$. Nó bằng $t$ nếu $t$ là một trong các giá trị $T(f[i,j])$.
:::

Phần 1 là @exr:rv-probability-integral, với [[distribution-function|hàm phân phối]] đóng vai trò của $T$. Phần 2 là cùng lập luận ấy với phép đếm (@exr:imgp-equalization). Trên lưới, kết quả chỉ gần đều, vì các điểm ảnh có giá trị bằng nhau vẫn bằng nhau. Với $16$ giá trị
$$ 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 8 $$
hàm $T$ nhận bốn giá trị $\frac{2}{16}, \frac{7}{16}, \frac{15}{16}, 1$. Khoảng cách giữa $3$ và $8$ thu lại còn $\frac1{16}$, vì chỉ có một điểm ảnh có giá trị lớn hơn $3$.

## Giá trị ở giữa

Một điểm ảnh sai làm hỏng mọi trung bình chứa nó. [[median|Trung vị]] làm tốt hơn. **Bộ lọc trung vị** với một cửa sổ gồm $2r + 1$ điểm ảnh thay mỗi giá trị bằng giá trị ở giữa của cửa sổ đã sắp thứ tự.

::: proposition prop:imgp-median (Trung vị giữ lại những gì) {lean="none: Mathlib has no median of a finite list of reals as a function, so the median filter and its rules have no statement there"}
Xét bộ lọc trung vị với một cửa sổ gồm $2r + 1$ điểm ảnh.

1. Nếu $\varphi \colon \mathbb{R} \to \mathbb{R}$ là hàm không giảm, thì áp dụng bộ lọc trung vị cho $\varphi(f)$ cũng cho kết quả như áp dụng $\varphi$ cho đầu ra của bộ lọc trung vị trên $f$.
2. Trong một chiều, với cửa sổ gồm $2r + 1$ vị trí gần nhất, một dãy đơn điệu không thay đổi.
3. Nếu nhiều nhất $r$ giá trị trong một cửa sổ bị thay đổi, trung vị của cửa sổ vẫn nằm giữa giá trị nhỏ nhất và giá trị lớn nhất trong các giá trị còn lại của cửa sổ.
:::

Chứng minh là @exr:imgp-median. Phần 2 đúng cả ở hai đầu, nơi giá trị gần nhất được lặp lại. Nó giải thích vì sao bộ lọc giữ được một cạnh: một bước nhảy là một dãy đơn điệu. Trung bình của $2r + 1$ vị trí chèn $2r$ giá trị mới vào giữa hai phía của bước nhảy.

::: example ex:imgp-median (Một giá trị sai bên cạnh một bước nhảy)
Lấy hàng $(2, 2, 9, 2, 7, 7, 7)$, một bước nhảy từ $2$ lên $7$ cùng với một giá trị sai $9$. Với năm vị trí ở trong, các cửa sổ gồm ba giá trị là $(2, 2, 9)$, $(2, 9, 2)$, $(9, 2, 7)$, $(2, 7, 7)$ và $(7, 7, 7)$. Các trung vị là $2, 2, 7, 7, 7$, và các trung bình là $4.33, 4.33, 6, 5.33, 7$.

Các trung vị không có số $9$ và có một bước nhảy rõ nét. Nhưng bước nhảy đứng lệch sang trái một vị trí, vì cửa sổ $(9, 2, 7)$ chứa hai giá trị lớn. Trong các trung bình, giá trị sai đã lan ra ba vị trí.
:::

@fig:imgp-median cho thấy hàng này, rồi một bức ảnh có $32 \times 32$ điểm ảnh trong đó cứ mười giá trị thì có khoảng một giá trị sai.

::: figure fig:imgp-median {fig=c6-imgp-median width=0.95}
Bên trái: hàng của @ex:imgp-median vẽ bằng các cột, các trung vị của nó (nét liền) và các trung bình của nó (nét đứt). Tiếp theo là một cạnh có một số giá trị bị thay ngẫu nhiên bằng $0$ hoặc $1$, trung vị của $3 \times 3$ điểm ảnh, và trung bình của $3 \times 3$ điểm ảnh.
:::

Trong bức ảnh này, $104$ trong số $1024$ điểm ảnh sai lệch hơn $0.05$. Sau khi lấy trung vị thì chỉ còn một điểm ảnh, và sau khi lấy trung bình thì có $408$.

Trung vị có hai điểm yếu. Nó làm tròn các góc: tại điểm ảnh ở góc của một góc phần tư sáng, chỉ $4$ trong $9$ điểm ảnh của cửa sổ là sáng, nên điểm ảnh này trở thành tối. Với nhiễu có phân phối chuẩn, nó cũng kém hơn trung bình. Với chín giá trị chuẩn độc lập có phương sai $\sigma^2$, trung bình có phương sai $\frac{\sigma^2}{9} = 0.111 \, \sigma^2$, còn trung vị có phương sai $0.166 \, \sigma^2$.

::: check chk:imgp-nonlinear
1. Ta cân bằng biểu đồ tần số của một ảnh hai lần. Lần thứ hai thay đổi gì?
2. Một cửa sổ $3 \times 3$ điểm ảnh có bốn giá trị sai. Trung vị có thể là một giá trị sai không? Nó có thể nằm ngoài khoảng của các giá trị đúng không?
3. Cho một hàng mà trên đó trung vị của ba giá trị thay đổi một giá trị, dù không có giá trị nào sai.
:::
