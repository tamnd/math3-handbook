---
title: "Số giao"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/02-rrsf-intersection.md
source_hash: "a67f9897"
translator: agent
reviewed_by: ""
---

## Mặt, đường cong và ước

Cho $k$ là một trường đóng đại số. Trong chương này, một *mặt* là một lược đồ liên thông có số chiều $2$, trơn và xạ ảnh trên $k$. Các vành địa phương của nó là chính quy (@thm:smo-regular), do đó là các miền nguyên, nên một mặt là nguyên.

Cho $X$ là một mặt. Một *đường cong trên $X$* là một lược đồ con đóng nguyên có số chiều $1$. Một *ước hữu hiệu* trên $X$ là một ước Cartier hữu hiệu (@def:lbd-effective), và ước này có thể bằng $0$. Một ước hữu hiệu $C \neq 0$ là một lược đồ xạ ảnh mà mọi thành phần đều có số chiều $1$, nên nó là một đường cong theo nghĩa rộng hơn của Chương 6. Ở chương đó, một đường cong có thể có nhiều thành phần và có các hàm lũy linh, và ta dùng bậc trong @def:rrcv-degree cho $C$.

Mỗi bó khả nghịch trên $X$ là $\mathcal{O}_X(D)$ với một ước $D$, và $\mathcal{O}_X(D) \cong \mathcal{O}_X(D')$ nghĩa là $D \sim D'$ (@thm:lbd-cartier-pic). Một ước hữu hiệu $C$ có dãy khớp
$$ 0 \to \mathcal{O}_X(-C) \to \mathcal{O}_X \to \mathcal{O}_C \to 0 . $$ {#eq:rrsf-divisor-sequence}

## Định nghĩa

Cho $C$ và $D$ là hai ước hữu hiệu gặp nhau tại hữu hạn điểm, với các phương trình địa phương $f$ và $g$. Nếu $f, g$ là một dãy chính quy tại mỗi điểm chung thì phức Koszul cho ta một dãy khớp
$$ 0 \to \mathcal{O}_X(-C - D) \to \mathcal{O}_X(-C) \oplus \mathcal{O}_X(-D) \to \mathcal{O}_X \to \mathcal{O}_{C \cap D} \to 0 . $$
Vậy $\chi(\mathcal{O}_{C \cap D})$, tức là số điểm chung tính cả bội, bằng $\chi(\mathcal{O}_X) - \chi(\mathcal{O}_X(-C)) - \chi(\mathcal{O}_X(-D)) + \chi(\mathcal{O}_X(-C - D))$. Biểu thức này không cần đến đường cong nào.

::: definition def:rrsf-intersection (Số giao) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $X$ là một mặt. **Số giao trên mặt** của hai bó khả nghịch $\mathcal{L}$ và $\mathcal{M}$ là số nguyên
$$ \mathcal{L} \cdot \mathcal{M} = \chi(\mathcal{O}_X) - \chi(\mathcal{L}^{-1}) - \chi(\mathcal{M}^{-1}) + \chi(\mathcal{L}^{-1} \otimes \mathcal{M}^{-1}) . $$ {#eq:rrsf-intersection}
Đối với các ước, ta đặt $D \cdot D' = \mathcal{O}_X(D) \cdot \mathcal{O}_X(D')$. Số $D^2 = D \cdot D$ là **số tự giao của một ước trên mặt**, ở đây là của ước $D$.
:::

Số giao là đối xứng, chỉ phụ thuộc vào các lớp trong $\operatorname{Pic} X$, và ta có $\mathcal{O}_X \cdot \mathcal{M} = 0$. Từ công thức, chưa thể thấy rõ rằng số giao có tính cộng tính.

::: theorem thm:rrsf-pairing (Phép ghép cặp giao) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $X$ là một mặt.

1. Với mỗi ước hữu hiệu $C \neq 0$ và mỗi bó khả nghịch $\mathcal{L}$, ta có $\mathcal{L} \cdot \mathcal{O}_X(C) = \deg(\mathcal{L}|_C)$.
2. Ánh xạ $\operatorname{Pic} X \times \operatorname{Pic} X \to \mathbb{Z}$, $(\mathcal{L}, \mathcal{M}) \mapsto \mathcal{L} \cdot \mathcal{M}$, là đối xứng và cộng tính theo cả hai biến.
:::

::: proof
Kế hoạch gồm bốn bước. Ta tính $\mathcal{L} \cdot \mathcal{O}_X(C)$ bằng dãy khớp của $C$, và kết quả cộng tính theo $\mathcal{L}$. Ta viết ra độ lệch khỏi tính cộng tính và thấy rằng độ lệch này đối xứng theo ba bó. Vậy độ lệch bằng không nếu một bó bất kỳ trong ba bó là $\mathcal{O}_X(C)$. Cuối cùng, ta viết mỗi bó khả nghịch thành hiệu của hai ước hữu hiệu.

*Bước 1.* Xoắn @eq:rrsf-divisor-sequence với $\mathcal{L}^{-1}$. Theo @prop:sfin-euler, ta được $\chi(\mathcal{L}^{-1}) - \chi(\mathcal{L}^{-1}(-C)) = \chi(\mathcal{L}^{-1}|_C)$. Với $\mathcal{L} = \mathcal{O}_X$, đẳng thức này là $\chi(\mathcal{O}_X) - \chi(\mathcal{O}_X(-C)) = \chi(\mathcal{O}_C)$. Vậy
$$ \mathcal{L} \cdot \mathcal{O}_X(C) = \chi(\mathcal{O}_C) - \chi(\mathcal{L}^{-1}|_C) = -\deg(\mathcal{L}^{-1}|_C) = \deg(\mathcal{L}|_C) , $$
vì bậc là một đồng cấu (@thm:rrcv-degree). Đây là phần 1, và biểu thức này cộng tính theo $\mathcal{L}$. Với $C = 0$, số giao bằng $0$.

*Bước 2.* Với ba bó khả nghịch, đặt
$$ s(\mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3) = \mathcal{L}_1 \cdot (\mathcal{L}_2 \otimes \mathcal{L}_3) - \mathcal{L}_1 \cdot \mathcal{L}_2 - \mathcal{L}_1 \cdot \mathcal{L}_3 . $$
Đặt $\mathcal{A}_i = \mathcal{L}_i^{-1}$ và viết $\mathcal{A}_i\mathcal{A}_j$ cho một tích tensor. Định nghĩa cho ta
$$ s = -\chi(\mathcal{O}_X) + \sum_i \chi(\mathcal{A}_i) - \sum_{i < j} \chi(\mathcal{A}_i\mathcal{A}_j) + \chi(\mathcal{A}_1\mathcal{A}_2\mathcal{A}_3) . $$ {#eq:rrsf-defect}
Thật vậy, mỗi số hạng $\chi(\mathcal{O}_X)$ và $\chi(\mathcal{A}_1)$ xuất hiện một lần với dấu của nó trong $\mathcal{L}_1 \cdot (\mathcal{L}_2 \otimes \mathcal{L}_3)$ và bị trừ hai lần. Mỗi số hạng còn lại xuất hiện một lần. Vậy $s$ không đổi khi ta hoán vị ba bó.

*Bước 3.* Cho một trong ba bó là $\mathcal{O}_X(C)$ với một ước hữu hiệu $C$. Do tính đối xứng, ta có thể lấy $\mathcal{L}_1 = \mathcal{O}_X(C)$. Khi đó $s = 0$ theo Bước 1.

*Bước 4.* Cho $\mathcal{M}$ là một bó khả nghịch và $\mathcal{H}$ là một bó rất dồi dào trên $X$. Với một $n \geq 1$ nào đó, bó $\mathcal{M} \otimes \mathcal{H}^n$ được sinh bởi các lát cắt toàn cục (@def:lbd-ample, @thm:lbd-ample), và $\mathcal{H}^n$ cũng vậy. Do đó cả hai bó đều có các lát cắt khác không. Các không điểm của chúng là các ước hữu hiệu $C$ và $C'$ (@prop:lbd-zeros), và $\mathcal{M} \cong \mathcal{O}_X(C - C')$. Theo Bước 3, ta có $s(\mathcal{L}, \mathcal{M}, \mathcal{O}_X(C')) = 0$. Đẳng thức này nói rằng
$$ \mathcal{L} \cdot \mathcal{M} = \mathcal{L} \cdot \mathcal{O}_X(C) - \mathcal{L} \cdot \mathcal{O}_X(C') . $$ {#eq:rrsf-difference}
Cả hai số hạng ở vế phải đều cộng tính theo $\mathcal{L}$. Vậy phép ghép cặp cộng tính theo biến thứ nhất, và do tính đối xứng, nó cũng cộng tính theo biến thứ hai.
:::

Theo cách này, ta di chuyển một đường cong mà không cần một họ đường cong nào (@fig:rrsf-move). Để tính $L^2$, ta thay một bản sao của $L$ bằng $C - C'$ với $L \sim C - C'$, trong đó $C$ và $C'$ không chứa $L$.

::: figure fig:rrsf-move {fig=g14-rrsf-move width=0.95}
Một đường thẳng $L$ trên một mặt bậc ba trơn tương đương tuyến tính với $H - L' - L''$. Thiết diện phẳng $H$ gặp $L$ một lần, và mỗi đường thẳng $L'$ và $L''$ gặp $L$ một lần. Vậy $L^2 = 1 - 2 = -1$.
:::

## Các đường cong không có thành phần chung

::: proposition prop:rrsf-local (Số giao địa phương) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $C$ và $D$ là các ước hữu hiệu không có thành phần chung trên một mặt $X$. Khi đó $C \cap D$ là một tập hữu hạn các điểm đóng. Nếu $f_P$ và $g_P$ là các phương trình địa phương của $C$ và $D$ tại $P$ thì
$$ C \cdot D = \sum_{P \in C \cap D} \dim_k \mathcal{O}_{X, P}/(f_P, g_P) . $$ {#eq:rrsf-local}
Nói riêng, $C \cdot D \geq 0$, và $C \cdot D = 0$ chỉ khi $C \cap D = \emptyset$.
:::

::: proof
Ta có thể giả sử $D \neq 0$. Tập đóng $C \cap D$ không chứa thành phần nào của $D$, nên nó hữu hạn. Cho $P$ là một điểm của tập này và đặt $g = g_P$. Vành chính quy $\mathcal{O}_{X, P}$ là Cohen-Macaulay, và $B = \mathcal{O}_{X, P}/(g)$ cũng vậy theo phần 1 của @prop:sdua-cm-rules. Theo phần 2, các iđêan nguyên tố liên kết của $B$ là các điểm tổng quát của các thành phần của $D$ đi qua $P$. Phương trình $f_P$ không triệt tiêu tại điểm nào trong số đó, nên nó không là ước của không trên $B$ (@thm:pdec-zero-divisors).

Vậy lát cắt chính tắc của $\mathcal{O}_X(C)$ thu hẹp thành một lát cắt chính quy của $\mathcal{O}_X(C)|_D$, và lược đồ không điểm của lát cắt này là $C \cap D$. Theo phần 5 của @thm:rrcv-degree, bậc của $\mathcal{O}_X(C)|_D$ là $\dim_k\Gamma(C \cap D, \mathcal{O})$. Đây là tổng trong @eq:rrsf-local. Mặt khác, bậc này bằng $C \cdot D$ theo @thm:rrsf-pairing.
:::

Trên $\mathbb{P}^2_k$, số hạng tại $P$ là số $i_P(F, G)$ của @def:bzt-number. Ở đó $\operatorname{Pic} = \mathbb{Z}$, và hai đường thẳng khác nhau gặp nhau tại một điểm. Vậy $\mathcal{O}(d) \cdot \mathcal{O}(e) = de\,\mathcal{O}(1) \cdot \mathcal{O}(1) = de$, và đây là định lý Bézout (@thm:bzt-bezout). Trên một mặt phẳng được nổ tại một số điểm, phép ghép cặp này là phép ghép cặp của @thm:blw-classes.

::: corollary cor:rrsf-positive (Các ước dồi dào là dương) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $H$ là một ước dồi dào trên một mặt $X$. Khi đó $H \cdot C > 0$ với mỗi ước hữu hiệu $C \neq 0$, và $H^2 > 0$.
:::

::: proof
Thu hẹp của $\mathcal{O}_X(H)$ lên $C$ là dồi dào (@lem:lbd-ample-rules). Vậy bậc của nó dương trên mỗi thành phần của $C$ (@prop:rrcv-ample), và bậc trên $C$ là một tổng của các bậc này với các bội dương (@thm:rrcv-degree). Đối với khẳng định thứ hai, chọn $m \geq 1$ sao cho $mH$ là rất dồi dào, và dùng ước này để nhúng $X$ vào $\mathbb{P}^N_k$. Một dạng tuyến tính triệt tiêu tại một điểm của $X$ nhưng không triệt tiêu trên toàn bộ $X$ cho ta một ước hữu hiệu $C \sim mH$ với $C \neq 0$. Vậy $mH^2 = H \cdot C > 0$.
:::

::: example ex:rrsf-quadric (Mặt bậc hai)
Cho $X = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$ là mặt bậc hai trơn, với $\mathcal{O}(a, b) = \mathrm{pr}_1^\ast\mathcal{O}(a) \otimes \mathrm{pr}_2^\ast\mathcal{O}(b)$. Đặt $F = \{P\} \times \mathbb{P}^1_k$ và $G = \mathbb{P}^1_k \times \{Q\}$. Khi đó $\mathcal{O}_X(F) = \mathcal{O}(1, 0)$ và $\mathcal{O}_X(G) = \mathcal{O}(0, 1)$. Hai thớ khác nhau của một phép chiếu rời nhau, nên $F^2 = G^2 = 0$. Hơn nữa, $F$ và $G$ cắt nhau tại một điểm mà không tiếp xúc, nên $F \cdot G = 1$. Do đó
$$ \mathcal{O}(a, b) \cdot \mathcal{O}(c, d) = ad + bc . $$ {#eq:rrsf-quadric}
Định nghĩa cho cùng kết quả mà không cần đường cong nào. Theo công thức Künneth (@thm:cech-kunneth), $\chi(\mathcal{O}(a, b)) = (a + 1)(b + 1)$, và
$$ 1 - (1 - a)(1 - b) - (1 - c)(1 - d) + (1 - a - c)(1 - b - d) = ad + bc . $$
Đường chéo là lược đồ không điểm của $x_0y_1 - x_1y_0$, một lát cắt của $\mathcal{O}(1, 1)$. Số tự giao của đường chéo là $2$.
:::

::: check chk:rrsf-intersection

1. Các đường cong $y = 0$ và $y = x^3$ trong mặt phẳng có bậc $1$ và $3$. Kiểm tra định lý Bézout tại gốc tọa độ.
2. Cho $C$ là một ước hữu hiệu trên $X$ sao cho $\mathcal{O}_X(C)|_C$ là tầm thường. Số $C^2$ bằng bao nhiêu? Nêu một ví dụ trên mặt bậc hai.
3. Tính $L^2$ đối với một đường thẳng $L$ trong $\mathbb{P}^2_k$ từ định nghĩa, với $\chi(\mathcal{O}(m)) = \frac{(m + 1)(m + 2)}{2}$.
:::
