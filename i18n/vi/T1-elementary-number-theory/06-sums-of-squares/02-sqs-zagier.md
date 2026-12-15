---
title: Chứng minh một câu của Zagier
source: content/T1-elementary-number-theory/06-sums-of-squares/02-sqs-zagier.md
source_hash: "d76b526c"
translator: agent
reviewed_by: ""
---

Năm 1990, Don Zagier công bố một chứng minh của định lý hai bình phương chỉ trong một câu [@zagier1990]. Chứng minh này không cần căn bậc hai của $-1$. Nó đếm số nghiệm của một phương trình modulo 2, và dựa trên một sự kiện đơn giản về các ánh xạ cấp hai.

## Phép đối hợp và điểm bất động

Một ánh xạ $f$ từ một tập hữu hạn $S$ vào chính nó là một phép đối hợp nếu $f(f(s)) = s$ với mọi $s$. Một điểm với $f(s) = s$ là một điểm bất động. Các điểm còn lại chia thành các cặp $\{s, f(s)\}$ với $f(s) \neq s$. Vậy số điểm bất động có cùng tính chẵn lẻ với $|S|$. Đặc biệt, nếu $|S|$ lẻ, thì mọi phép đối hợp của $S$ đều có một điểm bất động.

## Tập cối xay gió

Cố định một số nguyên tố $p \equiv 1 \pmod 4$ và đặt
$$
S = \{ (x, y, z) : x, y, z \text{ positive integers}, \ x^2 + 4 y z = p \} .
$$
Tập $S$ hữu hạn, vì $x, y, z < p$. Nó khác rỗng, vì nó chứa $(1, 1, (p - 1)/4)$. Phép đổi chỗ $(x, y, z) \mapsto (x, z, y)$ là một phép đối hợp của $S$, và các điểm bất động của nó có $y = z$, tức là $p = x^2 + (2y)^2$. Vậy chỉ cần chứng minh $|S|$ lẻ. Để làm điều đó, Zagier dùng một phép đối hợp thứ hai.

::: proposition prop:sqs-zagier-involution (Phép đối hợp Zagier)
Ánh xạ
$$
\iota(x, y, z) = \begin{cases} (x + 2z, \ z, \ y - x - z) & \text{if } x < y - z, \\ (2y - x, \ y, \ x - y + z) & \text{if } y - z < x < 2y, \\ (x - 2y, \ x - y + z, \ y) & \text{if } x > 2y \end{cases}
$$
là một phép đối hợp của $S$ có đúng một điểm bất động, $(1, 1, (p - 1)/4)$.
:::

::: proof
Trước hết, ba trường hợp phủ hết $S$. Nếu $x = y - z$, thì $p = (y - z)^2 + 4yz = (y + z)^2$ là số chính phương. Nếu $x = 2y$, thì $p = 4y(y + z)$ là số chẵn. Không điều nào xảy ra được với một số nguyên tố $p \equiv 1 \pmod 4$.

Tiếp theo, $\iota$ ánh xạ $S$ vào $S$. Trong trường hợp thứ nhất, $(x + 2z)^2 + 4z(y - x - z) = x^2 + 4yz$, và các tọa độ mới dương vì $y - x - z > 0$. Hai trường hợp còn lại được kiểm tra theo cùng cách. Kiểm tra trực tiếp ba trường hợp cho thấy $\iota(\iota(s)) = s$ (@exr:sqs-zagier).

Cuối cùng, các điểm bất động. Trong trường hợp thứ nhất, $x$ mới lớn hơn, và trong trường hợp thứ ba nó nhỏ hơn, nên một điểm bất động thuộc trường hợp thứ hai, trong đó $2y - x = x$ nghĩa là $x = y$. Khi đó $p = x^2 + 4xz = x(x + 4z)$. Vì $p$ là số nguyên tố và $x < x + 4z$, ta được $x = 1$, nên $y = 1$ và $z = (p - 1)/4$.
:::

Bây giờ là chứng minh của @thm:sqs-two-squares-prime trong một dòng. Phép đối hợp $\iota$ có một điểm bất động, nên $|S|$ lẻ. Khi đó phép đổi chỗ cũng có một điểm bất động, và điểm này cho $p = x^2 + (2y)^2$.

@fig:sqs-zagier-windmill cho thấy vì sao $S$ được gọi là tập cối xay gió. Số $x^2 + 4yz$ là diện tích của một hình vuông cạnh $x$ cùng bốn hình chữ nhật $y \times z$ quanh nó, như các cánh của một cối xay gió. Ánh xạ $\iota$ giữ nguyên đường viền của cối xay gió và vẽ lại hình vuông ở giữa bên trong nó. Zagier ghi chú rằng chứng minh này là một dạng rút gọn của một lập luận của Heath-Brown [@zagier1990].

::: figure fig:sqs-zagier-windmill {fig=t1-sqs-zagier-windmill width=0.95}
Ba điểm của $S$ với $p = 13$, mỗi điểm được vẽ thành một hình vuông cạnh $x$ (màu cam) cùng bốn hình chữ nhật $y \times z$ (màu xanh). (a) Điểm bất động $(1, 1, 3)$. (b) và (c) Các điểm $(1, 3, 1)$ và $(3, 1, 1)$ có cùng đường viền, và $\iota$ đổi chỗ chúng. Phép đổi chỗ giữ cố định $(3, 1, 1)$, và điểm này cho $13 = 3^2 + 2^2$.
:::

Chứng minh cho thấy có một nghiệm, nhưng không tìm ra nghiệm đó nhanh. Lặp lại lần lượt hai phép đối hợp thì đến được điểm bất động của phép đổi chỗ, sau nhiều nhất $|S|$ bước.
