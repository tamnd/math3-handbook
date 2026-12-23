---
title: "Chuẩn trên một lưới"
source: content/P8-high-dimensional-probability/06-random-matrices/03-rmn-upper.md
source_hash: "457c7620"
translator: agent
reviewed_by: ""
---

Chuẩn của một ma trận $m \times n$ là giá trị lớn nhất của $\langle Ax, y \rangle$ khi $x$ và $y$ chạy trên hai mặt cầu. Nếu chấp nhận sai khác một nhân tử, ta chỉ cần xét các lưới của hai mặt cầu để tìm chuẩn này.

::: lemma lem:rmn-net-norm (Chuẩn trên một lưới) {lean="none: một liên kết mới, dự định cho chương này"}
Cho $0 < \varepsilon < \frac12$. Cho $\mathcal N$ là một $\varepsilon$-lưới của $S^{n-1}$ gồm các điểm của $S^{n-1}$, và $\mathcal M$ là một $\varepsilon$-lưới của $S^{m-1}$ gồm các điểm của $S^{m-1}$.

1. Với mọi ma trận thực $A$ cỡ $m \times n$
$$ \sup_{x \in \mathcal N, \, y \in \mathcal M} \lvert \langle Ax, y \rangle \rvert \le \lVert A \rVert \le \frac{1}{1 - 2 \varepsilon} \sup_{x \in \mathcal N, \, y \in \mathcal M} \lvert \langle Ax, y \rangle \rvert . $$ {#eq:rmn-net-norm}
2. Với mọi ma trận thực đối xứng $S$ cỡ $n \times n$
$$ \sup_{x \in \mathcal N} \lvert \langle Sx, x \rangle \rvert \le \lVert S \rVert \le \frac{1}{1 - 2 \varepsilon} \sup_{x \in \mathcal N} \lvert \langle Sx, x \rangle \rvert . $$ {#eq:rmn-net-symmetric}
:::

Ý tưởng là như sau: nếu ta dời một trong hai vectơ đơn vị đi một khoảng không quá $\varepsilon$ đến một điểm của lưới, thì giá trị của dạng thay đổi không quá $\varepsilon \lVert A \rVert$. @exr:rmn-net-norm yêu cầu bạn viết chứng minh. Phần 2 sai đối với các ma trận không đối xứng. Phép quay mặt phẳng một góc $90$ độ có chuẩn $1$, nhưng $\langle Sx, x \rangle = 0$ với mọi $x$. @fig:rmn-net-norm minh họa phần 2 cho đường tròn.

::: figure fig:rmn-net-norm {fig=p8-rmn-net-norm width=0.85}
Dạng $\langle Sx, x \rangle$ trên đường tròn đơn vị, với $x = (\cos \varphi, \sin \varphi)$ và ma trận đối xứng $S$ có các hàng $(2, 0.8)$ và $(0.8, -1)$. Các chấm là các giá trị của dạng trên một lưới với $\varepsilon = \frac14$. Đường nét đứt phía trên nằm tại $\lVert S \rVert = 2.2$, đường nét đứt phía dưới nằm tại giá trị lớn nhất trên lưới, là $2.06$.
:::

::: theorem thm:rmn-upper (Chuẩn của một ma trận ngẫu nhiên) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Cho $A$ là một ma trận $m \times n$ có các phần tử độc lập với kỳ vọng $0$, và cho $\lVert a_{ij} \rVert_{\psi_2} \le K$ với mọi $i$ và $j$. Khi đó với mọi $t \ge 0$
$$ \mathbb{P}\big( \lVert A \rVert \le C K ( \sqrt m + \sqrt n + t ) \big) \ge 1 - 2 e^{-t^2} . $$ {#eq:rmn-upper}
Hằng số $C = 6$ là đủ.
:::

::: proof
Ta có thể giả sử $K > 0$. *Một cặp.* Với các vectơ đơn vị $x$ và $y$, biến $\langle Ax, y \rangle = \sum_{i,j} a_{ij} y_i x_j$ là một tổng của các số hạng độc lập với các trọng số $y_i x_j$. Tổng các bình phương của các trọng số là $\lvert x \rvert^2 \lvert y \rvert^2 = 1$. Vậy @eq:sgv-hoeffding-weights cho $\mathbb{P}( \lvert \langle Ax, y \rangle \rvert \ge u ) \le 2 e^{-u^2/(4K^2)}$ với $u \ge 0$.

*Mọi cặp của một lưới.* Theo @prop:rmn-volume, với $\varepsilon = \frac14$ có các lưới $\mathcal N$ và $\mathcal M$ của hai mặt cầu, lần lượt gồm không quá $9^n$ và $9^m$ điểm. Đặt $u = 2K \sqrt{(m + n) \log 9 + t^2}$. Áp dụng cận hợp cho $9^{m+n}$ cặp, ta được
$$ \mathbb{P}\Big( \max_{x \in \mathcal N, \, y \in \mathcal M} \lvert \langle Ax, y \rangle \rvert \ge u \Big) \le 9^{m+n} \cdot 2 e^{-u^2/(4K^2)} = 2 e^{-t^2} . $$ {#eq:rmn-union}

*Mọi cặp.* Ở ngoài biến cố này, $\lVert A \rVert \le 2u$ theo @lem:rmn-net-norm. Vì $m + n \le (\sqrt m + \sqrt n)^2$ và $\log 9 > 1$, ta có $2u \le 4 \sqrt{\log 9} \, K (\sqrt m + \sqrt n + t)$, và $4 \sqrt{\log 9} < 6$.
:::

Cỡ của cận này là đúng. Nếu các phần tử có phương sai $1$ thì $\mathbb{E} \lvert A e_1 \rvert^2 = m$ và $\mathbb{E} \lvert A^{\mathsf T} e_1 \rvert^2 = n$. Vậy $\mathbb{E} \lVert A \rVert^2 \ge \max(m, n) \ge \frac14 (\sqrt m + \sqrt n)^2$. Kỳ vọng của chuẩn được xét trong @exr:rmn-mean-norm và @exr:rmn-lower.

::: example ex:rmn-union-cost (Cái giá của cận hợp)
Với ma trận $1000 \times 250$ gồm các dấu, hai lưới cho nhiều nhất $9^{1250}$ cặp, một số có $1193$ chữ số. Với một cặp, @eq:sgv-signs cho đuôi $2e^{-u^2/2}$. Tích $9^{1250} \cdot 2 e^{-u^2/2}$ lớn hơn $1$ khi $u = 74.1$, và nhỏ hơn $0.01$ khi $u = 74.2$. Vậy $\lVert A \rVert \le 148.4$ với xác suất ít nhất là $0.99$. Hợp của hơn $10^{1000}$ biến cố chỉ làm mất một nhân tử hằng số: cận này lớn gấp $3.1$ lần giá trị $47.4$ của @ex:rmn-signs.
:::

::: pitfall pit:rmn-independence (Cần có tính độc lập)
Cho mọi phần tử của $A$ bằng cùng một dấu ngẫu nhiên $\varepsilon_1$. Mỗi phần tử có cùng phân phối như trong @ex:rmn-signs. Nhưng $A = \varepsilon_1 e f^{\mathsf T}$ với $e = (1, \ldots, 1) \in \mathbb{R}^m$ và $f = (1, \ldots, 1) \in \mathbb{R}^n$, nên $\lVert A \rVert = \lvert e \rvert \lvert f \rvert = \sqrt{mn}$ trong mọi trường hợp. Với $m = 1000$ và $n = 250$, giá trị này là $500$.
:::

Nếu các phần tử độc lập và nằm trong $[-1, 1]$ thì chuẩn lệch khỏi trung vị của nó từ $t$ trở lên với xác suất không vượt quá $4e^{-t^2/16}$ (@cor:tcd-matrix-norm). Kết quả này không cho biết trung vị nằm ở đâu, còn @thm:rmn-upper chặn trung vị đó.

::: check chk:rmn-upper
1. Vì sao chứng minh chọn một lưới dùng chung cho mọi ma trận, mà không chọn một lưới cho riêng ma trận $A$ đã cho?
2. Nếu các lưới có $\varepsilon = \frac18$ thì chứng minh cho hằng số nào thay cho $6$?
3. Với những $t$ nào thì @eq:rmn-upper cho ta thông tin?
:::
