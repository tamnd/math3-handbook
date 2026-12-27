---
title: "Dàn trong lý thuyết số"
source: content/C9-cryptography/10-learning-with-errors/10-latw-link-t2.md
source_hash: "21cbc0ff"
translator: agent
reviewed_by: ""
---

## Hình học số trong T2 {#sec:latw-link-geometry link=T2}

Mục này nối chương với T2, và phần còn lại của sách không phụ thuộc vào mục này. Mục 10.2 đã phát biểu bổ đề Blichfeldt và định lý Minkowski bằng lời. T2 chứng minh hai kết quả này và dùng chúng trong lý thuyết số. Ở đây ta so sánh hai cuốn sách và cho một ứng dụng của T2 chạy qua các thuật toán của Mục 10.3.

T2 gọi một dàn trong $\mathbb{R}^n$ là một [[euclidean-lattice|dàn Euclid]] (@def:geon-lattice), và viết cơ sở của dàn thành các cột của một ma trận $B$. [[lattice-covolume|Đối thể tích của dàn]] $\operatorname{covol}(\Lambda) = \lvert \det B \rvert$ trong @def:geon-covolume là số mà chương này viết là $\det L$, với cơ sở nằm trong các hàng. Hai quy ước khác nhau một phép chuyển vị, và phép chuyển vị không làm thay đổi dàn cũng như giá trị tuyệt đối của định thức.

T2 chứng minh [[blichfeldt-lemma|bổ đề Blichfeldt]] (@lem:geon-blichfeldt) bằng lập luận của @fig:latw-blichfeldt: cắt tập thành các mảnh theo các ô của dàn và chuyển các mảnh vào một ô. Sau đó T2 chứng minh [[minkowski-convex-body-theorem|định lý Minkowski về vật lồi]] (@thm:geon-minkowski) bằng cách áp dụng bổ đề cho $\frac12 C$. Với một tập compact, bất đẳng thức không ngặt $v(C) \ge 2^n \operatorname{covol}(\Lambda)$ là đủ (@cor:geon-compact). Hình lập phương $\lvert x_i \rvert \le (\det L)^{1/n}$ là compact, lồi và đối xứng, với thể tích $2^n \det L$. Vậy @cor:geon-compact cho một vectơ khác $0$ của dàn nằm trong hình lập phương đó, có độ dài không quá $\sqrt n\, (\det L)^{1/n}$. Đây là @cor:latw-shortest, và @exr:latw-shortest yêu cầu chứng minh này.

T2 dùng định lý Minkowski cho lý thuyết số. Một trong các ứng dụng là: mọi số nguyên tố $p \equiv 1 \pmod 4$ là tổng của hai bình phương (@prop:geon-squares). Chứng minh dựng một dàn cùng loại với dàn xuyên suốt của chương này. Cho $r^2 \equiv -1 \pmod p$ và
$$ L_p = \{ (x, y) \in \mathbb{Z}^2 : y \equiv r x \pmod p \} , $$
với cơ sở $(1, r)$, $(0, p)$ và $\det L_p = p$. Với $(x, y) \in L_p$, ta có $x^2 + y^2 \equiv x^2 (1 + r^2) \equiv 0 \pmod p$. Đĩa $x^2 + y^2 < 2p$ có diện tích $2\pi p > 4p$, nên đĩa chứa một điểm khác $0$ của $L_p$. Bình phương độ dài của điểm này là một bội của $p$ nằm trong $(0, 2p)$, nên nó bằng $p$.

Chứng minh cho thấy điểm đó tồn tại nhưng không nói cách tìm nó. Mục 10.3 thì nói. Chạy @alg:latw-lll trên $L_p$ với $\delta = 0.99$. Theo điều 2 của Mục 10.3, $\lambda_1(L_p) \ge \min(\lvert b_1 \rvert, \lvert b_2^* \rvert)$. Điều kiện đổi chỗ ở cuối cho $\lvert b_2^* \rvert^2 \ge (\delta - \mu_{21}^2) \lvert b_1 \rvert^2 \ge 0.74 \lvert b_1 \rvert^2$. Vậy $\lvert b_1 \rvert^2 \le \lambda_1(L_p)^2/0.74 < 2p$, và vectơ đầu tiên của đầu ra là một nghiệm.

::: example ex:latw-two-squares (Hai bình phương bằng rút gọn dàn)
Cho $p = 29$ và $r = 12$, vì $144 = 5 \cdot 29 - 1$. Cơ sở là $b_1 = (1, 12)$, $b_2 = (0, 29)$. Khi đó $\mu_{21} = 348/145 = 2.4$, nên $b_2 := b_2 - 2 b_1 = (-2, 5)$. Bây giờ $\mu_{21} = 58/145 = 0.4$ và $\lvert b_2^* \rvert^2 = 29 - 0.16 \cdot 145 = 5.8$, nhỏ hơn $(0.99 - 0.16) \cdot 145$. Vậy hai vectơ được đổi chỗ. Với $b_1 = (-2, 5)$ và $b_2 = (1, 12)$, ta có $\mu_{21} = 58/29 = 2$, nên $b_2 := (5, 2)$. Bây giờ $\mu_{21} = 0$ và thuật toán dừng. Đầu ra $(-2, 5)$, $(5, 2)$ là trực giao, và $29 = 2^2 + 5^2$.
:::

Với một số nguyên tố $p$ lớn, cả hai bước đều nhanh. Một căn bậc hai của $-1$ theo môđun $p$ là $a^{(p-1)/4} \bmod p$ với mọi $a$ không phải là số chính phương, và một nửa số các $a$ không phải là số chính phương. Số bước của phép rút gọn trong mặt phẳng tăng như $\log p$, giống như với thuật toán Euclid. Với số nguyên tố $p \equiv 1 \pmod 4$ đầu tiên lớn hơn $10^{999}$, một chương trình Python ngắn tìm được hai bình phương sau $658$ bước rút gọn, trong chưa đến sáu giây trên một máy tính xách tay. Trong hai chiều, hình học số mang tính kiến thiết. Trong hàng trăm chiều, cùng câu hỏi đó, tìm vectơ mà định lý Minkowski hứa hẹn, chính là bài toán mà các hệ mã của chương này dựa vào.

T2 cũng gắn bổ đề Blichfeldt và định lý Minkowski với Mathlib, và @exr:latw-lean dùng điều đó cho dàn xuyên suốt.

::: check chk:latw-link-t2
1. Với dàn xuyên suốt, T2 gọi số nào là $\operatorname{covol}(\Lambda)$, và vì sao phép chuyển vị không làm thay đổi số đó?
2. Với $p = 13$ và $r = 5$, tìm vectơ ngắn nhất của $L_p$ và viết $13$ thành tổng của hai bình phương.
3. Vì sao lập luận với $\delta = 0.99$ không còn đúng nếu $\delta = \frac34$, khi đó ta chỉ biết $\lvert b_1 \rvert^2 \le 2\lambda_1^2$?
:::
