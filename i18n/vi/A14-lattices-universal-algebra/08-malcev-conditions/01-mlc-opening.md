---
title: "Khi hai tương đẳng giao hoán"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/01-mlc-opening.md
source_hash: "edfd41d3"
translator: agent
reviewed_by: ""
---

Cho $G$ là một nhóm có các nhóm con chuẩn tắc $M$ và $N$. Khi đó $MN \subseteq NM$, vì $mn = (mnm^{-1})m$ và $mnm^{-1} \in N$. Do tính đối xứng, $MN = NM$. Chương 6 cho tương ứng giữa các nhóm con chuẩn tắc và các tương đẳng (@exr:alc-group-class), và khi đó sự kiện này có dạng sau.

Cho $\theta, \varphi \in \operatorname{Con} G$, và cho $a \mathrel{\theta} b \mathrel{\varphi} c$. Đặt $d = ab^{-1}c$. Các tương đẳng tương thích với các phép toán, nên
$$ a = ab^{-1}b \mathrel{\varphi} ab^{-1}c = d \qquad\text{và}\qquad d = ab^{-1}c \mathrel{\theta} bb^{-1}c = c . $$
Vậy $a \mathrel{\varphi} d \mathrel{\theta} c$. Một đường đi có một bước $\theta$ rồi một bước $\varphi$ trở thành một đường đi có hai loại bước đó theo thứ tự ngược lại.

Lập luận này chỉ dùng hai sự kiện về biểu thức $xy^{-1}z$. Biểu thức cho $x$ khi $y = z$, và cho $z$ khi $x = y$. Các dàn thì khác.

::: example ex:mlc-chain-three (Hai tương đẳng của xích 3)
Cho $\mathbf{3}$ là dàn $0 < 1 < 2$. Cho $\theta$ có các lớp $\{0, 1\}, \{2\}$, và cho $\varphi$ có các lớp $\{0\}, \{1, 2\}$. Mỗi quan hệ đó là hạt nhân của một toàn ánh bảo toàn thứ tự lên $\mathbf{2}$. Một ánh xạ như thế giữa hai xích bảo toàn $\vee$ và $\wedge$, nên $\theta, \varphi \in \operatorname{Con} \mathbf{3}$.

Bây giờ $0 \mathrel{\theta} 1 \mathrel{\varphi} 2$. Một đường đi $0 \mathrel{\varphi} b \mathrel{\theta} 2$ cần $b = 0$, vì $\{0\}$ là một lớp của $\varphi$. Nhưng $0$ và $2$ nằm trong hai lớp khác nhau của $\theta$. Vậy không có đường đi như thế.
:::

Giả sử có một hạng thức dàn $p(x, y, z)$ cho $x$ khi $y = z$ và cho $z$ khi $x = y$. Khi đó lập luận cho nhóm, với $p$ thay cho $xy^{-1}z$, sẽ cho một đường đi $0 \mathrel{\varphi} d \mathrel{\theta} 2$ trong $\mathbf{3}$. Vậy không có hạng thức dàn nào có hai tính chất đó.

Chương này chứng minh rằng một hạng thức như thế quyết định câu hỏi cho cả một đa tạp các đại số. Định lý Mal'cev nói rằng các tương đẳng của mỗi đại số trong một đa tạp giao hoán với nhau khi và chỉ khi đa tạp đó có một hạng thức như thế. Hagemann và Mitschke mở rộng định lý này cho các đường đi gồm $n$ bước, và Day tìm ra các hạng thức làm cho các dàn tương đẳng là môđula. Mỗi kết quả này biến một tính chất của các tương đẳng thành sự tồn tại của các hạng thức thỏa mãn các đồng nhất thức cho trước. Các phát biểu như thế là các điều kiện Mal'cev trong tên chương.

::: check chk:mlc-opening

1. Trong nhóm $(\mathbb{Z}, +, -, 0)$, hãy viết $d$ cho $a \mathrel{\theta} b \mathrel{\varphi} c$ theo ký hiệu cộng.
2. Trong @ex:mlc-chain-three, có đường đi $2 \mathrel{\theta} b \mathrel{\varphi} 0$ không? Có đường đi $2 \mathrel{\varphi} b \mathrel{\theta} 0$ không?
:::
