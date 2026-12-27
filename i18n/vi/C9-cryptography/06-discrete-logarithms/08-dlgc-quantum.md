---
title: "Tấn công lượng tử"
source: content/C9-cryptography/06-discrete-logarithms/08-dlgc-quantum.md
source_hash: "db26208d"
translator: agent
reviewed_by: ""
---

Mọi tấn công trong chương này cho đến giờ đều tốn thời gian tăng nhanh hơn mọi lũy thừa của $\log q$. Năm 1994, Shor chỉ ra rằng một máy tính lượng tử sẽ tìm được lôgarit rời rạc trong thời gian đa thức [@shor1997]. Mục này trình bày nửa cổ điển của phương pháp của Shor. Một lôgarit rời rạc ẩn trong các chu kỳ của một hàm hai biến, và các chu kỳ tạo thành một dàn mà từ đó ta đọc ra được lôgarit. Nửa lượng tử tìm dàn này, và ta chỉ phát biểu nửa đó.

## Các chu kỳ của một hàm hai biến

Cho $\mathbb{G}$ là một nhóm cấp nguyên tố $q$ với phần tử sinh $g$, và cho $h = g^x$ là phần tử mà ta muốn tìm lôgarit. Đặt
$$ f : \mathbb{Z}^2 \to \mathbb{G}, \qquad f(s, t) = g^s h^{-t} . $$ {#eq:dlgc-two-variables}
Bất kỳ ai cũng tính được $f$ từ $g$ và $h$, với $O(\log q)$ phép toán nhóm cho mỗi giá trị, mà không cần biết $x$. Vì $f(s, t) = g^{s - tx}$, giá trị của hàm chỉ phụ thuộc vào $s - tx$ modulo $q$. Vậy $f$ không đổi dọc theo các bước giữ nguyên $s - tx$, và các bước này che giấu $x$.

::: proposition prop:dlgc-period-lattice (Dàn chu kỳ)
Cho $g$ có cấp nguyên tố $q$, cho $h = g^x$, và cho $f$ là ánh xạ @eq:dlgc-two-variables. Đặt
$$ L = \{ (s, t) \in \mathbb{Z}^2 : s \equiv t x \pmod q \} . $$

1. Với mọi $(s, t)$ và $(s', t')$ trong $\mathbb{Z}^2$, ta có $f(s, t) = f(s', t')$ khi và chỉ khi $(s - s', t - t') \in L$.
2. Tập $L$ là một nhóm con của $\mathbb{Z}^2$ với cơ sở $(q, 0)$ và $(x, 1)$, và có chỉ số $q$ trong $\mathbb{Z}^2$.
3. Nếu $(s, t) \in L$ và $q \nmid t$, thì $x \equiv s t^{-1} \pmod q$.
4. Các cặp $(c, d) \in (\mathbb{Z}/q\mathbb{Z})^2$ với $cs + dt \equiv 0 \pmod q$ cho mọi $(s, t) \in L$ là $q$ cặp $(c, -cx)$. Với mỗi cặp như vậy có $c \ne 0$, ta có $x \equiv -d c^{-1} \pmod q$.
:::

::: proof
1. Ta có $f(s, t) = g^{s - tx}$ và $f(s', t') = g^{s' - t'x}$. Vì $g$ có cấp $q$, hai lũy thừa của $g$ bằng nhau khi và chỉ khi hai số mũ đồng dư modulo $q$. Vậy hai giá trị bằng nhau khi và chỉ khi $(s - s') \equiv (t - t') x \pmod q$, tức là $(s - s', t - t') \in L$.

2. Ánh xạ $\phi : \mathbb{Z}^2 \to \mathbb{Z}/q\mathbb{Z}$, $\phi(s, t) = (s - tx) \bmod q$, là một đồng cấu, và $L$ là hạt nhân của đồng cấu này, nên $L$ là một nhóm con. Ánh xạ là toàn ánh, vì $\phi(s, 0) = s \bmod q$. Vậy $\mathbb{Z}^2 / L \cong \mathbb{Z}/q\mathbb{Z}$ và $L$ có chỉ số $q$. Cả $(q, 0)$ và $(x, 1)$ đều thuộc $L$. Nếu $(s, t) \in L$, thì $s - tx = kq$ với một số nguyên $k$, và $(s, t) = k (q, 0) + t (x, 1)$. Các hệ số là duy nhất, vì tọa độ thứ hai xác định $t$ và sau đó tọa độ thứ nhất xác định $k$. Vậy hai vectơ này là một cơ sở.

3. Nếu $s \equiv tx$ và $t$ khả nghịch modulo số nguyên tố $q$, ta nhân hai vế với $t^{-1}$.

4. Một cặp $(c, d)$ trực giao với toàn bộ $L$ modulo $q$ khi và chỉ khi cặp đó trực giao với hai vectơ cơ sở. Điều kiện thứ nhất là $cq \equiv 0$, luôn đúng. Điều kiện thứ hai là $cx + d \equiv 0$, nên $d \equiv -cx$. Điều này cho một cặp với mỗi $c \in \mathbb{Z}/q\mathbb{Z}$. Nếu $c \ne 0$, thì $c$ khả nghịch và $x \equiv -d c^{-1}$.
:::

Phần 3 và phần 4 cho hai cách đọc ra $x$. Phần 3 cần một chu kỳ khác không với $q \nmid t$. Phần 4 cần một cặp khác không từ tập các cặp trực giao, và tập này được gọi là đối ngẫu của $L$ modulo $q$. Phương pháp của Shor cho loại thông tin thứ hai: một cặp phân phối đều trong đối ngẫu. Khi đó $c \ne 0$ với xác suất $1 - 1/q$.

::: example ex:dlgc-period-lattice (Một dàn có chỉ số 11)
Số 2 có cấp 11 modulo 23, vì $2^{11} = 2048 = 89 \cdot 23 + 1$. Lấy $g = 2$ và $h = 8 = 2^3$, vậy $x = 3$. Khi đó $f(5, 1) = 2^5 \cdot 8^{-1} = 4$ và $f(8, 2) = 2^8 \cdot 8^{-2} = 2^2 = 4$, và hiệu $(3, 1)$ là một chu kỳ. Theo phần 3, chu kỳ này cho $x = 3 \cdot 1^{-1} = 3$. Các cặp đối ngẫu là $(c, -3c)$ modulo 11, chẳng hạn $(1, 8)$ và $(2, 5)$. Từ $(2, 5)$, phần 4 cho $x = -5 \cdot 2^{-1} = -5 \cdot 6 = -30 \equiv 3 \pmod{11}$. @fig:dlgc-lattice cho thấy dàn này.
:::

::: figure fig:dlgc-lattice {fig=c9-dlgc-lattice width=0.95}
Dàn chu kỳ của $f(s, t) = 2^s \cdot 8^{-t}$ modulo 23, một nhóm cấp $q = 11$ với $x = 3$. Các điểm đậm là các chu kỳ, tại đó $f = 1$: trong mỗi hàng, các điểm này dịch sang phải 3 đơn vị khi $t$ tăng thêm 1. Các mũi tên là cơ sở $(11, 0)$, $(3, 1)$, và hình bình hành tô bóng có diện tích $11$, bằng chỉ số của $L$. Hai điểm rỗng có cùng giá trị $f = 4$, và hiệu $(3, 1)$ của hai điểm là một chu kỳ.
:::

## Máy tính lượng tử làm gì

Một thuật toán cổ điển tính được giá trị của $f$, nhưng chỉ thấy một chu kỳ khi hai giá trị trùng nhau, và theo @thm:dlgc-generic-bound, một thuật toán tổng quát cần khoảng $\sqrt{q}$ phép toán cho việc đó. Một máy tính lượng tử tính $f$ trên một chồng chập của mọi cặp $(s, t)$ cùng một lúc, và một phép biến đổi Fourier biến các chu kỳ ẩn thành một mẫu hình đo được.

::: theorem thm:dlgc-shor (Thuật toán Shor, chỉ phát biểu)
Có một thuật toán lượng tử với tính chất sau. Với đầu vào là một số nguyên tố $p$, một căn nguyên thủy $r$ modulo $p$ và một phần tử khả nghịch $y$, thuật toán trả về chỉ số của $y$ theo cơ số $r$ với xác suất ít nhất là một hằng số dương. Thời gian chạy của thuật toán, gồm cả các bước lượng tử và các bước cổ điển, là đa thức theo $\log p$ [@shor1997].
:::

Với nhóm mẫu, như vậy là đủ. Nếu $g$ có cấp $q$ và $h = g^x$, hai lượt chạy cho $\log_r g$ và $\log_r h$. Khi đó $\log_r h \equiv x \log_r g \pmod{p - 1}$, và ta suy ra $x$ bằng phép chia ở cuối @ex:dlgc-index-calculus.

Ở dạng lý tưởng hóa hợp với mục này, mỗi lượt chạy tính $f$ một lần trên một chồng chập và trả về một cặp $(c, d)$ phân phối đều trong đối ngẫu của $L$ modulo $q$. Khi đó phần 4 của @prop:dlgc-period-lattice làm nốt phần còn lại. Ta không đưa ra chứng minh, vì chứng minh cần mô hình tính toán lượng tử, và tập sách này không xây dựng mô hình đó. Phương pháp chỉ dùng phép toán nhóm của $\mathbb{G}$ và tính chất mỗi phần tử chỉ có một mã, nên cũng áp dụng được cho các nhóm đường cong của Chương 7. Proos và Zalka đã trình bày chi tiết các bước cho các đường cong trên trường nguyên tố [@prooszalka2003]. Cùng ý tưởng đó tìm được cấp của một phần tử khả nghịch modulo $N$, nên phân tích được $N$ ra thừa số và phá được bài toán RSA của Chương 5.

Vậy cả hai bài toán của phần này của tập sách đều bị một máy tính lượng tử lớn phá được. Tính đến năm 2026, chưa có máy tính lượng tử nào được công khai biết đến có thể chạy thuật toán này ở các kích thước của @sec:dlgc-index-calculus. Đây là một nhận định gắn với một thời điểm. Một cuộc trao đổi được ghi lại hôm nay vẫn có thể bị phá bởi một chiếc máy được chế tạo về sau, nên một bí mật phải được giữ kín trong nhiều năm cần được bảo vệ trước tấn công này ngay từ bây giờ. Chương 11 trình bày các tiêu chuẩn được làm ra cho mục đích này.

::: check chk:dlgc-quantum
Trong @ex:dlgc-period-lattice, cặp $(14, 1)$ có phải là một chu kỳ không? Một lượt chạy của phương pháp của Shor trả về một cặp đối ngẫu với $c = 4$. Giá trị $d$ là bao nhiêu, và phần 4 của @prop:dlgc-period-lattice cho kết quả gì?
:::
