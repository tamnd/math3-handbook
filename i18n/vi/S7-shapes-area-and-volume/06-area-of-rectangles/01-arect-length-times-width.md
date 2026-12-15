---
title: Chiều dài nhân chiều rộng
source: content/S7-shapes-area-and-volume/06-area-of-rectangles/01-arect-length-times-width.md
source_hash: "f87ee3e8"
translator: agent
reviewed_by: ""
---

Ở S3, bạn đã phủ các hình chữ nhật bằng ô vuông và đếm chúng. Bạn cũng đã tìm ra một cách nhanh: đếm số hàng, đếm số ô vuông trong một hàng, rồi nhân. Trong mục này, các cạnh của hình chữ nhật có thể có độ dài bất kỳ, như 2.5 cm hay $\frac{3}{4}$ m.

## Các hàng ô vuông

Hãy nhìn @fig:arect-decimal (a). Hình chữ nhật dài 5 cm và rộng 3 cm. Nó có 3 hàng, và mỗi hàng có 5 ô vuông 1 cm nhân 1 cm. Vậy nó có $3 \times 5 = 15$ ô vuông, và diện tích của nó là 15 xăng-ti-mét vuông, hay $15\ \text{cm}^2$. Ta gọi một cạnh là chiều dài và cạnh kia là chiều rộng. Thường thì chiều dài là cạnh dài hơn, nhưng cạnh nào là cạnh nào cũng không quan trọng.

::: figure fig:arect-decimal {fig=s7-arect-decimal width=0.95}
(a) Một hình chữ nhật 5 cm nhân 3 cm: 15 ô vuông. (b) Một hình chữ nhật 4 cm nhân 2.5 cm: 8 ô vuông nguyên và 4 nửa ô vuông, được tô đậm hơn. (c) Một xăng-ti-mét vuông được cắt thành 100 mi-li-mét vuông.
:::

Bây giờ hãy nhìn (b). Hình chữ nhật này dài 4 cm và rộng 2.5 cm. Có 2 hàng đủ, mỗi hàng 4 ô vuông, thành 8 ô vuông. Ở trên cùng có một hàng 4 nửa ô vuông, thành 2 ô vuông. Diện tích là $8 + 2 = 10\ \text{cm}^2$. Bây giờ hãy nhân hai độ dài: $4 \times 2.5 = 10$. Ta được cùng một số.

::: proposition prop:arect-area (Diện tích hình chữ nhật)
Diện tích của một hình chữ nhật bằng chiều dài nhân chiều rộng của nó:
$$\text{diện tích} = \text{chiều dài} \times \text{chiều rộng}.$$
Hai độ dài phải cùng một đơn vị. Nếu chúng tính bằng xăng-ti-mét, diện tích tính bằng xăng-ti-mét vuông; nếu chúng tính bằng mét, diện tích tính bằng mét vuông. Với hình vuông, diện tích bằng cạnh nhân cạnh.
:::

::: proof (Vì sao quy tắc đúng)
Với số xăng-ti-mét tròn, hình chữ nhật có số hàng bằng chiều rộng, và mỗi hàng có số ô vuông bằng chiều dài, như ở S3. Bây giờ cho các cạnh có một chữ số thập phân, như 4 cm và 2.5 cm. Hãy đo chúng theo mi-li-mét: 40 mm và 25 mm. Đây là các số tự nhiên, nên hình chữ nhật gồm 25 hàng, mỗi hàng 40 mi-li-mét vuông, và diện tích của nó là $25 \times 40 = 1000\ \text{mm}^2$. @fig:arect-decimal (c) cho thấy $1\ \text{cm}^2$ gồm 10 hàng, mỗi hàng 10 mi-li-mét vuông, tức là $100\ \text{mm}^2$. Vậy diện tích là $1000 \div 100 = 10\ \text{cm}^2$. Ta đã đổi mỗi độ dài thành số mi-li-mét gấp 10 lần, nên số ô vuông nhỏ gấp $10 \times 10 = 100$ lần chiều dài nhân chiều rộng. Rồi ta lại chia cho 100. Kết quả là chiều dài nhân chiều rộng.
:::

Lập luận này cũng dùng được với hai chữ số thập phân: hãy đo bằng các ô vuông có cạnh một phần mười mi-li-mét. Vậy quy tắc đúng với mọi độ dài mà bạn đo được bằng thước.

::: example ex:arect-card (Một tấm bưu thiếp)
Một tấm bưu thiếp dài 15 cm và rộng 10.5 cm. Diện tích của nó là $15 \times 10.5 = 157.5\ \text{cm}^2$. Để nhân, hãy tách 10.5 thành 10 và 0.5: $15 \times 10 = 150$ và $15 \times 0.5 = 7.5$, nên tích là $150 + 7.5 = 157.5$.
:::

::: example ex:arect-square-tile (Một viên gạch vuông)
Một viên gạch vuông có cạnh 1.2 m. Diện tích của nó là $1.2 \times 1.2 = 1.44\ \text{m}^2$. Số này ít hơn một mét vuông rưỡi một chút. Đừng cộng các cạnh: $1.2 + 1.2 = 2.4$ không phải là một diện tích.
:::

## Các cạnh là phân số

Một cạnh cũng có thể là một [[fraction|phân số]] của một mét. Hãy nhìn @fig:arect-fraction (a). Hình vuông lớn có cạnh 1 m, nên diện tích của nó là $1\ \text{m}^2$. Ta cắt nó thành 2 cột bằng nhau và 3 hàng bằng nhau. Như vậy được 6 phần bằng nhau, nên mỗi phần là $\frac{1}{6}\ \text{m}^2$. Hình chữ nhật tô màu ở góc dài $\frac{1}{2}$ m và rộng $\frac{1}{3}$ m, và nó là một trong các phần này. Vậy diện tích của nó là $\frac{1}{6}\ \text{m}^2$, và $\frac{1}{2} \times \frac{1}{3} = \frac{1}{6}$.

::: figure fig:arect-fraction {fig=s7-arect-fraction width=0.8}
Các hình chữ nhật bên trong một mét vuông. (a) $\frac{1}{2}$ m nhân $\frac{1}{3}$ m là 1 trong 6 phần bằng nhau. (b) $\frac{3}{4}$ m nhân $\frac{2}{3}$ m phủ 6 trong 12 phần bằng nhau.
:::

Ở (b), hình vuông được cắt thành 4 cột và 3 hàng, tức là thành 12 phần bằng nhau. Hình chữ nhật tô màu dài $\frac{3}{4}$ m và rộng $\frac{2}{3}$ m. Nó phủ 2 hàng, mỗi hàng 3 phần, tức là 6 trong 12 phần, và diện tích của nó là $\frac{6}{12} = \frac{1}{2}\ \text{m}^2$. Chiều dài nhân chiều rộng cho $\frac{3}{4} \times \frac{2}{3} = \frac{6}{12} = \frac{1}{2}$, cùng kết quả. Đây là hình ảnh “một phần của một phần” ở S5, Chương 9.

::: pitfall pit:arect-units (Dùng cùng một đơn vị cho cả hai cạnh)
Một dải vải dài 2 m và rộng 50 cm. Ben viết $2 \times 50 = 100$. Nhưng 100 cái gì? Hai độ dài tính bằng hai đơn vị khác nhau. Hãy đổi 50 cm thành 0.5 m: diện tích là $2 \times 0.5 = 1\ \text{m}^2$. Hoặc đổi 2 m thành 200 cm: diện tích là $200 \times 50 = 10\,000\ \text{cm}^2$. Cả hai kết quả đều đúng, và Mục 2 cho thấy vì sao chúng là cùng một diện tích.
:::

::: check chk:arect-formula
1. Tìm diện tích của một hình chữ nhật dài 7 cm và rộng 4.5 cm.
2. Tìm diện tích của một hình vuông có cạnh 0.5 m. Nó là bao nhiêu phần của một mét vuông?
3. Một hình chữ nhật dài $\frac{1}{2}$ m và rộng $\frac{1}{4}$ m. Hãy vẽ nó bên trong một mét vuông và tìm diện tích của nó.
4. Một cánh cửa cao 2 m và rộng 80 cm. Tìm diện tích của nó theo mét vuông.
:::
