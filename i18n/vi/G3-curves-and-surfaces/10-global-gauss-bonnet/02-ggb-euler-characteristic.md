---
title: Đặc trưng Euler
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/02-ggb-euler-characteristic.md
source_hash: "9edd725d"
translator: agent
reviewed_by: ""
---

Đếm các đỉnh, các cạnh và các mặt của một hình lập phương: $8$, $12$ và $6$. Khi đó $8 - 12 + 6 = 2$. Với tứ diện của @sec:ggb-triangulations ta được $4 - 6 + 4 = 2$, và với khối bát diện $6 - 12 + 8 = 2$. Với lưới trên mặt xuyến ta được $mn - 3mn + 2mn = 0$, và với mặt xuyến bảy đỉnh $7 - 21 + 14 = 0$. Số $V - E + F$ dường như không quan tâm ta cắt một mặt thế nào. Nó dường như chỉ quan tâm đến bản thân mặt.

## Định nghĩa

::: definition def:ggb-euler-characteristic (Đặc trưng Euler)
Cho $\mathcal{T}$ là một phép tam giác phân của một miền chính quy $R$ với $V$ đỉnh, $E$ cạnh và $F$ tam giác. **Đặc trưng Euler** của $\mathcal{T}$ là số nguyên
$$ \chi(\mathcal{T}) = V - E + F . $$ {#eq:ggb-chi}
:::

Ta viết $\chi$ cho chữ cái Hy Lạp chi. Trong @sec:ggb-consequences ta chứng minh rằng mọi phép tam giác phân của $R$ có cùng đặc trưng Euler, và khi đó ta viết $\chi(R)$. Cho tới lúc đó, số này thuộc về phép tam giác phân. Sau đây là các giá trị ta biết cho tới giờ.

::: example ex:ggb-chi-values (Các giá trị đầu tiên)
1. Mặt cầu: tứ diện, khối bát diện và khối hai mươi mặt của @sec:ggb-triangulations cho $4 - 6 + 4$, $6 - 12 + 8$ và $12 - 30 + 20$, đều bằng $2$.
2. Mặt xuyến: lưới cho $mn - 3mn + 2mn = 0$, và mặt xuyến bảy đỉnh cho $7 - 21 + 14 = 0$.
3. Một tam giác: một tam giác là một phép tam giác phân của chính nó, với $\chi = 3 - 3 + 1 = 1$. Cắt nó thành ba tam giác từ một điểm bên trong, ta lại được $4 - 6 + 3 = 1$.
4. Một dải trên mặt trụ $x^2 + y^2 = 1$, $0 \le z \le 1$: đặt $m \ge 3$ đỉnh trên mỗi đường tròn biên trong hai đường tròn biên của nó, đỉnh $k$ nằm dưới đỉnh $k'$, và lấy các tam giác $\{k, k + 1, (k + 1)'\}$ và $\{k, (k + 1)', k'\}$. Khi đó $V = 2m$, $E = 4m$ và $F = 2m$, nên $\chi = 0$.
:::

Một phản ví dụ cho thấy phép đếm cần các điều kiện của @def:ggb-triangulation. Cắt hình vuông $[0, 1]^2$ thành hai tam giác bằng một đường chéo. Cắt hình vuông $[1, 2] \times [0, 1]$ bên cạnh thành ba tam giác bằng các đoạn thẳng từ điểm $(1, \frac12)$ tới các góc $(2, 0)$ và $(2, 1)$. Năm mảnh phủ hình chữ nhật $[0, 2] \times [0, 1]$. Nhưng đỉnh $(1, \frac12)$ của các tam giác bên phải nằm ở giữa một cạnh của một tam giác bên trái, điều mà điều kiện 2 cấm. Khi đó phép đếm $V - E + F$ không có nghĩa rõ ràng. Có $7$ điểm và $5$ tam giác, và đoạn thẳng từ $(1, 0)$ tới $(1, 1)$ là một cạnh ở bên trái và hai cạnh ở bên phải. Với $12$ cạnh phép đếm cho $0$, và với $11$ cạnh nó cho $1$.

## Làm mịn

Lý do đầu tiên khiến $V - E + F$ không thay đổi là các cách đơn giản nhất để cắt một phép tam giác phân mịn hơn không làm thay đổi nó. @fig:ggb-refinement cho thấy ba bước biến đổi.

::: figure fig:ggb-refinement {fig=g3-ggb-refinement width=1.0}
Ba bước biến đổi làm mịn một phép tam giác phân. Bên trái: một đỉnh mới bên trong một tam giác, nối với ba đỉnh của nó. Ở giữa: một đỉnh mới bên trong một cạnh giữa hai tam giác, nối với các đỉnh đối diện của chúng. Bên phải: một đỉnh mới bên trong một cạnh trên biên của $R$, nối với đỉnh đối diện. Dưới mỗi hình là các thay đổi của $V$, $E$ và $F$. Trong mỗi trường hợp, thay đổi của $V - E + F$ là $0$.
:::

::: theorem thm:ggb-refinement (Làm mịn không làm thay đổi đặc trưng Euler)
Cho $\mathcal{T}$ là một phép tam giác phân của một miền chính quy $R$, và cho $\mathcal{T}'$ là một phép tam giác phân của $R$ nhận được từ $\mathcal{T}$ bằng một trong các bước biến đổi sau:

1. chọn một điểm $\mathbf{p}$ bên trong một tam giác $T$, và thay $T$ bằng ba tam giác, mỗi tam giác được bao bởi một cạnh của $T$ và hai cạnh mới từ $\mathbf{p}$ tới hai đầu mút của cạnh đó;
2. chọn một điểm $\mathbf{p}$ bên trong một cạnh $e$ nằm trong hai tam giác $T_1$ và $T_2$, và thay mỗi $T_i$ bằng hai tam giác, được cắt bởi một cạnh mới từ $\mathbf{p}$ tới đỉnh của $T_i$ không nằm trên $e$;
3. chọn một điểm $\mathbf{p}$ bên trong một cạnh $e$ trên biên của $R$, trong tam giác $T$, và thay $T$ bằng hai tam giác, được cắt bởi một cạnh mới từ $\mathbf{p}$ tới đỉnh của $T$ không nằm trên $e$.

Khi đó $\chi(\mathcal{T}') = \chi(\mathcal{T})$. Vậy mọi phép tam giác phân nhận được từ $\mathcal{T}$ bằng hữu hạn bước biến đổi đều có đặc trưng Euler của $\mathcal{T}$.
:::

::: proof
Ta đếm những gì mỗi bước thêm vào và bớt đi.

1. Một đỉnh mới $\mathbf{p}$. Ba cạnh mới, từ $\mathbf{p}$ tới các đỉnh của $T$, và không mất cạnh nào. Mất một tam giác và có ba tam giác mới. Vậy $V$, $E$ và $F$ thay đổi $+1$, $+3$ và $+2$, và $V - E + F$ thay đổi $1 - 3 + 2 = 0$.
2. Một đỉnh mới. Cạnh $e$ trở thành hai cạnh, thêm một cạnh, và hai đường cắt thêm hai cạnh nữa. Mất hai tam giác và có bốn tam giác mới. Vậy các thay đổi là $+1$, $+3$ và $+2$, và lại có $1 - 3 + 2 = 0$.
3. Một đỉnh mới. Cạnh $e$ trở thành hai cạnh, và đường cắt thêm một cạnh nữa. Mất một tam giác và có hai tam giác mới. Vậy các thay đổi là $+1$, $+2$ và $+1$, và $1 - 2 + 1 = 0$.

Khẳng định cuối suy ra bằng quy nạp theo số bước biến đổi.
:::

Định lý giả thiết rằng các cạnh mới có thể được chọn sao cho $\mathcal{T}'$ là một phép tam giác phân. Trong một bản đồ mà ở đó tam giác lồi, các đoạn thẳng làm được điều này.

Định lý chưa cho thấy mọi phép tam giác phân của $R$ có cùng đặc trưng Euler. Để có điều đó, chỉ cần chứng tỏ rằng hai phép tam giác phân có một phép làm mịn chung, là một phép tam giác phân thứ ba nhận được từ mỗi phép bằng các bước biến đổi. Điều này đúng, nhưng chứng minh tinh tế, vì các cạnh của hai phép tam giác phân có thể cắt nhau vô hạn lần. Ta đi theo một con đường khác. Trong @sec:ggb-consequences, định lý Gauss-Bonnet cho ngay tính bất biến.

## Công thức Euler cho khối đa diện lồi

Một khối đa diện lồi là một tập bị chặn $P \subseteq \mathbb{R}^3$ là giao của hữu hạn nửa không gian đóng và có một điểm trong. Biên của nó được tạo từ các đa giác lồi, gọi là các mặt của nó, gặp nhau dọc theo các cạnh và tại các đỉnh. Euler phát biểu năm 1758 rằng $V - E + F = 2$ với mọi khối đa diện lồi [@euler1758]. Chứng minh đầu tiên đúng cho tất cả các khối đó là của Legendre [@legendre1794], và đó là một chứng minh bằng diện tích. Ta trình bày nó bằng ngôn ngữ của chương trước.

::: theorem thm:ggb-euler-polyhedra (Công thức Euler cho khối đa diện lồi)
Cho $P$ là một khối đa diện lồi với $V$ đỉnh, $E$ cạnh và $F$ mặt. Khi đó
$$ V - E + F = 2 . $$ {#eq:ggb-euler-polyhedra}
:::

::: proof
Tịnh tiến $P$ để gốc tọa độ là một điểm trong của $P$. Cho $\pi(\mathbf{p}) = \mathbf{p}/\lVert \mathbf{p} \rVert$ là phép chiếu xuyên tâm lên mặt cầu đơn vị $S^2$. Mỗi tia từ gốc tọa độ gặp biên của $P$ tại đúng một điểm: nó rời tập bị chặn $P$ tại một điểm nào đó, và mỗi điểm của đoạn mở từ một điểm trong tới một điểm của một tập lồi là một điểm trong. Vậy $\pi$ ánh xạ biên của $P$ một đối một lên $S^2$.

Cho $f$ là một mặt có $n_f$ cạnh. Nó nằm trong một mặt phẳng $\mathbf{n} \cdot \mathbf{p} = c$ với $c > 0$, vì gốc tọa độ nằm bên trong $P$ nên không nằm trên mặt phẳng này. Một cạnh của $f$ nằm trong một mặt phẳng qua gốc tọa độ, nên $\pi$ ánh xạ nó lên một cung của một đường tròn lớn, một đường trắc địa của $S^2$. Cắt $f$ thành $n_f - 2$ tam giác bằng các đường chéo từ một đỉnh của nó. Chúng nằm trong $f$, vì $f$ lồi. Ảnh của mỗi tam giác này là một tam giác trắc địa của $S^2$, và nó nằm trong nửa mặt cầu mở $\mathbf{n} \cdot \mathbf{p} > 0$. Trên nửa mặt cầu này, phép chiếu xuyên tâm lên mặt phẳng của $f$ là một bản đồ trong đó ảnh là một tam giác có các cạnh thẳng, nên ảnh là một miền đơn. Trên mặt cầu đơn vị $K = 1$, và @thm:lgb-angle-sum nói rằng các góc trong của một tam giác trắc địa $\Delta$ có tổng bằng $\pi + \iint_{\Delta} K\,dA = \pi + \operatorname{area}(\Delta)$. Các góc của $n_f - 2$ tam giác cộng lại bằng các góc của $\pi(f)$, vì các góc tại đỉnh chung cộng lại bằng góc của $\pi(f)$ tại đó. Vậy
$$ \operatorname{area}(\pi(f)) = (\text{tổng các góc trong của } \pi(f)) - (n_f - 2)\pi . $$
Bây giờ cộng trên mọi mặt. Ảnh của các mặt phủ $S^2$ và chỉ chồng lên nhau dọc theo các cung, có diện tích $0$, nên các diện tích cộng lại bằng $4\pi$. Tại mỗi đỉnh $\mathbf{v}$ của $P$, các mặt chứa đỉnh $\mathbf{v}$ phủ một lân cận của $\mathbf{v}$ trong biên của $P$, nên ảnh của chúng phủ một lân cận của $\pi(\mathbf{v})$, và các góc của chúng tại $\pi(\mathbf{v})$ cộng lại bằng $2\pi$. Vậy tổng của mọi góc trong là $2\pi V$. Mỗi cạnh là cạnh của đúng hai mặt, nên $\sum_f n_f = 2E$. Do đó
$$ 4\pi = 2\pi V - \pi \sum_f n_f + 2\pi F = 2\pi V - 2\pi E + 2\pi F , $$
và $V - E + F = 2$.
:::

Chứng minh không dùng phép tam giác phân nào của các mặt trong phép đếm: một mặt có $n_f$ cạnh được đếm một lần. Nếu ta cắt mỗi mặt thành các tam giác bằng các đường chéo, mỗi đường chéo thêm một cạnh và một mặt, và $V - E + F$ vẫn bằng $2$. Vậy phép chiếu xuyên tâm của khối đa diện đã cắt là một phép tam giác phân của $S^2$ với $\chi = 2$, như trong @ex:ggb-chi-values.

::: example ex:ggb-chi-worked (Một phép đếm cụ thể: khối lập phương cụt)
Cắt mỗi góc của một hình lập phương bằng một mặt phẳng cắt ba cạnh tại góc đó ở một phần ba độ dài của chúng. Khối mới có $8$ tam giác, mỗi tam giác ở một góc cũ, và $6$ hình bát giác, mỗi hình trong một mặt cũ, nên $F = 14$. Mỗi tam giác có $3$ đỉnh, và mỗi đỉnh của khối mới nằm trên đúng một tam giác, nên $V = 8 \cdot 3 = 24$. Mỗi đỉnh nằm trên $3$ cạnh và mỗi cạnh có $2$ đầu mút, nên $E = 24 \cdot 3/2 = 36$. Khi đó $V - E + F = 24 - 36 + 14 = 2$, như @thm:ggb-euler-polyhedra khẳng định. Một phép đếm các cạnh theo các mặt kiểm tra điều này: các mặt có $8 \cdot 3 + 6 \cdot 8 = 72$ cạnh, và mỗi cạnh là cạnh của hai mặt.
:::

::: pitfall pit:ggb-nonconvex
Công thức $V - E + F = 2$ cần khối đa diện lồi, hoặc ít nhất có hình dạng của một mặt cầu. Một khung tranh làm từ bốn thanh dầm vuông có một lỗ. Cắt mặt của nó thành $16$ mặt lồi: bốn hình thang ở mặt trên, bốn ở mặt dưới và tám hình chữ nhật ở các mặt bên. Có $16$ đỉnh và $32$ cạnh. Khi đó $V - E + F = 16 - 32 + 16 = 0$, giá trị của mặt xuyến. Định lý Gauss-Bonnet giải thích điều này: chính độ cong toàn phần quyết định.
:::

## Mặt xuyến kép

Các giá trị $2$ cho mặt cầu và $0$ cho mặt xuyến có một người bạn đồng hành thứ ba. @sec:ggb-genus dựng một mặt có hai lỗ, mặt xuyến kép, và tìm được $\chi = -2$ cho nó. Cùng phép đếm đó dùng được cho mặt của một khối có hai lỗ vuông, làm từ các hình lập phương đơn vị: chương trình của @sec:ggb-discrete đếm được $48$ đỉnh, $150$ cạnh và $100$ tam giác, và $48 - 150 + 100 = -2$. Mỗi lỗ mới làm $V - E + F$ giảm đi $2$.

::: check chk:ggb-euler-characteristic
1. Một hình chóp có đáy vuông. Tìm $V$, $E$ và $F$, và kiểm tra @eq:ggb-euler-polyhedra.
2. Áp dụng bước biến đổi ở mục 1 của @thm:ggb-refinement cho mỗi tam giác của tứ diện trên $S^2$. $V$, $E$ và $F$ mới là bao nhiêu?
3. Một khối đa diện lồi chỉ có các mặt tam giác. Chứng tỏ rằng $3F = 2E$, và tìm $E$ và $F$ theo $V$.
:::
