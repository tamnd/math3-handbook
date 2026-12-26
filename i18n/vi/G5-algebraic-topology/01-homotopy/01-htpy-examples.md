---
title: Không gian sai khác biến dạng
source: content/G5-algebraic-topology/01-homotopy/01-htpy-examples.md
source_hash: "c65730ae"
translator: agent
reviewed_by: ""
---

Hãy vẽ các chữ cái in hoa của một phông chữ không chân như những hợp của các đoạn thẳng và các cung trong mặt phẳng. N3 đã phân biệt một số chữ sai khác đồng phôi nhờ các điểm cắt của chúng (@ex:mcon-letters). Giờ hãy cho các nét được uốn cong, kéo giãn và co lại, nhưng cấm cắt và dán. Khi đó T và X co được về một điểm, còn O và B có vẻ thì không. Những chữ nào giống nhau theo nghĩa này? Mục 1.3 cho câu trả lời, ba lớp, và Chương 2 chứng minh rằng ba lớp đó khác nhau.

Để làm cho chữ "giống nhau" chính xác, ta cần các ánh xạ biến dạng. Đó là khái niệm đồng luân của G1, Mục 12.4, mà mục này nhắc lại. Trước hết ta nhắc lại các không gian mà cuốn sách tính toán trên đó.

## Sáu không gian

Mỗi bất biến mới của G5 được tính trước tiên trên sáu không gian. Mỗi không gian là một đa giác hoặc một đĩa có các cạnh được dán, nên nó có ít mảnh.

1. Đường tròn $S^1$, đoạn $[0, 1]$ với $0$ được dán vào $1$ (@prop:spq-circle).
2. Hình số tám $S^1 \vee S^1$, hai đường tròn được dán tại một điểm (@def:spq-wedge).
3. Các mặt cầu $S^n = \{ x \in \mathbb{R}^{n+1} : |x| = 1 \}$. Với $n \ge 1$, $S^n$ là compact hóa một điểm của $\mathbb{R}^n$ (@prop:tcpt-sphere). Mỗi $S^n$ là biên của đĩa đóng $D^{n+1} = \{ x \in \mathbb{R}^{n+1} : |x| \le 1 \}$.
4. Xuyến $T^2$, hình vuông với từ $a b a^{-1} b^{-1}$.
5. Mặt phẳng xạ ảnh $\mathbb{R}P^2$, hình vuông với từ $abab$. Nó cũng là đĩa $D^2$ với từ $aa$ trên biên của nó: mỗi điểm biên $z$ được dán vào $-z$.
6. Chai Klein $K$, hình vuông với từ $a b a b^{-1}$.

Các từ được đọc như trong @fig:spq-gluing-words. Hình đó cho chai Klein dưới dạng $a b a^{-1} b$, đọc từ một góc khác: bắt đầu ở cạnh thứ hai của $a b a b^{-1}$ và đổi tên $a$ với $b$, bạn được $a b a^{-1} b$. Vậy hai từ cho cùng một hình vuông. Hình vuông của $\mathbb{R}P^2$ có hai lớp đỉnh, còn các hình vuông của $T^2$ và $K$ có một lớp. Sự khác biệt này quan trọng ở Chương 3, và ở đó đĩa với từ $aa$ là mô hình tốt hơn.

## Các đồng luân

Trong cuốn sách này, một ánh xạ là một ánh xạ liên tục, và $I = [0, 1]$. Một đồng luân từ $f \colon X \to Y$ đến $g \colon X \to Y$ là một ánh xạ $H \colon X \times I \to Y$ với $H(x, 0) = f(x)$ và $H(x, 1) = g(x)$ (@def:fsp-homotopy). Ta viết $H_t = H(\cdot, t)$, và $f \simeq g$ khi $f$ và $g$ đồng luân với nhau. Hãy nghĩ $t$ là thời gian: các ánh xạ $H_t$ tạo thành một cuộn phim bắt đầu ở $f$ và kết thúc ở $g$. Với một không gian Hausdorff compact địa phương $X$, một đồng luân cũng chính là một đường đi từ $f$ đến $g$ trong không gian $C(X, Y)$ với tôpô compact-mở (@prop:fsp-homotopy-paths). Chẳng hạn, hai ánh xạ bất kỳ $f, g \colon X \to \mathbb{R}^n$ đồng luân với nhau qua
$$ H(x, t) = (1 - t) f(x) + t g(x) . $$
Cùng công thức đó dùng được cho các ánh xạ vào một tập lồi, và @sec:htpy-classes dùng nó thường xuyên.

Phần lớn các không gian của chương này là các không gian thương, chẳng hạn sáu không gian ở trên, và một đồng luân trên một không gian thương $Y$ là một ánh xạ trên $Y \times I$. Để kiểm tra rằng nó liên tục, ta muốn $Y \times I$ là một không gian thương của $X \times I$. G1 không chứng minh điều này, nên ta chứng minh nó ở đây, bằng luật mũ (@thm:fsp-exponential-law).

::: lemma lem:htpy-quotient-product (Ánh xạ thương nhân với đoạn đơn vị)
Cho $q \colon X \to Y$ là một ánh xạ thương. Khi đó $q \times \mathrm{id} \colon X \times I \to Y \times I$, $(x, t) \mapsto (q(x), t)$, là một ánh xạ thương.
:::

::: proof
Ánh xạ $p = q \times \mathrm{id}$ liên tục và toàn ánh. Cho $W$ là tập $Y \times I$ với tôpô thương của $p$. Mỗi tập mở của $Y \times I$ là mở trong $W$, vì $p$ liên tục. Ta chứng minh chiều ngược lại: ánh xạ đồng nhất $j \colon Y \times I \to W$ liên tục.

Ánh xạ $p \colon X \times I \to W$ liên tục. Theo phần 1 của @thm:fsp-exponential-law, với $I$ là thừa số thứ hai, ánh xạ $\hat{p} \colon X \to C(I, W)$, $\hat{p}(x)(t) = (q(x), t)$, liên tục. Nó nhận cùng một giá trị tại $x$ và $x'$ khi $q(x) = q(x')$. Vậy theo @thm:spq-quotient-universal có một ánh xạ liên tục $h \colon Y \to C(I, W)$ với $h(y)(t) = (y, t)$. Đoạn $I$ là một không gian Hausdorff compact địa phương, nên phần 2 của @thm:fsp-exponential-law làm cho $(y, t) \mapsto h(y)(t) = (y, t)$ liên tục từ $Y \times I$ vào $W$. Ánh xạ này là $j$.
:::

::: lean lem:htpy-quotient-product
:::

::: corollary cor:htpy-quotient-homotopy (Các đồng luân trên một không gian thương)
Cho $q \colon X \to Y$ là một ánh xạ thương và cho $J \colon X \times I \to Z$ là một ánh xạ với $J(x, t) = J(x', t)$ mỗi khi $q(x) = q(x')$. Khi đó $H(q(x), t) = J(x, t)$ định nghĩa một ánh xạ $H \colon Y \times I \to Z$.
:::

::: proof
$J$ là hằng trên mỗi tập $(q \times \mathrm{id})^{-1}(y, t)$, nên @thm:spq-quotient-universal và @lem:htpy-quotient-product cho ánh xạ liên tục $H$.
:::

::: lean cor:htpy-quotient-homotopy
:::

Vậy để biến dạng xuyến, ta biến dạng hình vuông, bằng một công thức nhận cùng giá trị tại các điểm mà từ dán lại với nhau. Mọi đồng luân của sáu không gian đều được dựng theo cách này.

## Kế hoạch của cuốn sách

Một tương đương đồng luân (@sec:htpy-equivalence) cho thấy hai không gian giống nhau. Để cho thấy hai không gian không giống nhau, ta cần các bất biến, những đối tượng không thay đổi qua tương đương đồng luân. Phần I của cuốn sách xây dựng bất biến đầu tiên, nhóm cơ bản, ở các Chương 2 đến 4. Phần II xây dựng đồng điều từ các ô và từ các đơn hình kỳ dị, ở các Chương 5 đến 8, và Phần III xây dựng đối đồng điều, các tích của nó và đối ngẫu Poincaré, ở các Chương 9 đến 12. Mỗi bất biến phân biệt được một số trong sáu không gian. Trong chương này chỉ các không gian hữu hạn có một chứng minh như vậy: phép thử của Stong quyết định kiểu đồng luân (@sec:htpy-finite).

::: check chk:htpy-examples
1. Hãy viết một đồng luân từ ánh xạ $x \mapsto x^2$ của $\mathbb{R}$ đến ánh xạ hằng $0$.
2. Điểm nào của hình vuông được dán vào góc $(0, 0)$ trong xuyến? Trong mặt phẳng xạ ảnh, với từ $abab$ đọc từ $(0, 0)$ ngược chiều kim đồng hồ thì sao?
3. Cho $q \colon [0, 1] \to S^1$ dán $0$ vào $1$. Theo @cor:htpy-quotient-homotopy, $J(s, t) = (1 - t) s$ có định nghĩa một đồng luân trên $S^1$ không?
:::
