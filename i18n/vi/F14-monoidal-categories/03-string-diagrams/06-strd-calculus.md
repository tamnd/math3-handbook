---
title: Đẳng thức giữa các hình
source: content/F14-monoidal-categories/03-string-diagrams/06-strd-calculus.md
source_hash: "9849fa7b"
translator: agent
reviewed_by: ""
---

Một vật vị nhóm $M$ có một phép nhân $m \colon M \otimes M \to M$ và một đơn vị $i \colon I \to M$ (@def:mcc-monoid-object). Trong các hình, $m$ là một điểm nơi hai sợi nhập lại, và $i$ là một điểm nơi một sợi bắt đầu. Luật kết hợp nói rằng hai cây có ba lá là bằng nhau. Bước hoán đổi không thể thay đổi việc sợi nào nhập với nhau trước, nên ta thêm luật này làm một quy tắc. Ta tính toán thế nào khi dùng cả bước hoán đổi lẫn các quy tắc như thế?

## Biểu đồ với các quy tắc

Cho $R$ là một tập hợp các cặp biểu đồ song song $(d_i, e_i)$ trên $\Sigma$. Ta viết $d \sim_R d'$ nếu ta đi từ $d$ tới $d'$ bằng hữu hạn bước như trong @cor:strd-sound.

::: proposition prop:strd-presentation (Các hộp và các đẳng thức)
Cho $\Sigma$ là một bộ ký hiệu monoidal và $R$ là một tập hợp các cặp biểu đồ song song.

1. Các từ trên $S$ và các lớp biểu đồ theo $\sim_R$ lập thành một phạm trù monoidal ngặt $\mathcal{D}(\Sigma \mid R)$, với các phép toán của $\mathcal{D}(\Sigma)$.
2. Cho $\mathcal{C}$ là một phạm trù monoidal ngặt và $X$ là một phép gán của $\Sigma$ với $d_i(X) = e_i(X)$ cho mỗi cặp trong $R$. Khi đó có đúng một hàm tử monoidal ngặt $\mathcal{D}(\Sigma \mid R) \to \mathcal{C}$ gửi mỗi chữ $a$ tới $X_a$ và mỗi hộp $f$ tới $X_f$. Mỗi hàm tử monoidal ngặt $\mathcal{D}(\Sigma \mid R) \to \mathcal{C}$ đều có được theo cách này.
:::

::: proof
Cho $d \sim_R d'$. Khi đó $e \circ d \sim_R e \circ d'$ và $d \circ h \sim_R d' \circ h$ với các biểu đồ $e$ và $h$ khớp với chúng, vì các bước cho phép có tầng bất kỳ ở trên và ở dưới. Ta cũng có $x \cdot d \cdot y \sim_R x \cdot d' \cdot y$: một phép thay $x' \cdot d_i \cdot y'$ trở thành một phép thay $x \, x' \cdot d_i \cdot y' \, y$, và trường hợp của một bước hoán đổi có trong chứng minh của @thm:strd-free. Vậy $\circ$ và $\otimes$ được định nghĩa trên các lớp theo $\sim_R$. Các tiên đề đúng trong $\mathcal{D}(\Sigma)$, và $\sim_R$ chứa $\sim$, nên chúng đúng cho các lớp lớn hơn. Điều này chứng minh phần 1.

Với phần 2, cho $D \colon \mathcal{D}(\Sigma) \to \mathcal{C}$ là hàm tử của @thm:strd-free cho $X$. Theo @cor:strd-sound, nó có giá trị bằng nhau trên $d$ và $d'$ nếu $d \sim_R d'$. Vậy nó xác định một hàm tử trên $\mathcal{D}(\Sigma \mid R)$, và hàm tử này là monoidal ngặt vì $D$ là thế. Cho $Q \colon \mathcal{D}(\Sigma) \to \mathcal{D}(\Sigma \mid R)$ là hàm tử ngặt gửi một biểu đồ tới lớp của nó. Hai hàm tử như trong khẳng định trùng nhau sau khi hợp thành với $Q$, theo @thm:strd-free. Vì $Q$ là toàn ánh trên các cấu xạ, chúng bằng nhau. Ngược lại, cho $E \colon \mathcal{D}(\Sigma \mid R) \to \mathcal{C}$ là monoidal ngặt. Khi đó $E \circ Q$ đến từ phép gán $X_a = E(a)$, $X_f = E(f)$, và $d_i(X) = E(Q(d_i)) = E(Q(e_i)) = e_i(X)$.
:::

::: example ex:strd-monoid (Các quy tắc của một vị nhóm)
Cho $\Sigma$ là bộ ký hiệu của một vị nhóm, với $m \colon a \, a \to a$ và $i \colon () \to a$. Cho $R$ gồm ba đẳng thức
$$ m \circ (m \otimes 1) = m \circ (1 \otimes m) , \qquad m \circ (i \otimes 1) = 1_a , \qquad m \circ (1 \otimes i) = 1_a . $$
Theo @prop:strd-presentation, một hàm tử monoidal ngặt từ $\mathcal{D}(\Sigma \mid R)$ tới một phạm trù monoidal ngặt $\mathcal{C}$ cũng chính là một vật vị nhóm của $\mathcal{C}$. Vậy một đẳng thức mà ta chứng minh một lần bằng các hình này đúng cho mọi vật vị nhóm.
:::

## Các vô hướng

Chương 1 dùng lập luận Eckmann-Hilton để chứng minh rằng $s \circ t = t \circ s$ trong $\operatorname{End}(I)$ (@cor:mnct-scalars). Trong @fig:strd-scalars, hai hộp đi vòng quanh nhau.

::: figure fig:strd-scalars {fig=f14-strd-scalars width=0.95}
Hai vô hướng giao hoán. Hộp $s$ đi xuống ở phía bên trái của $t$. Hình đầu tiên là $t \circ s$, và hình cuối cùng là $s \circ t$. Ở giữa, $s$ và $t$ đứng cạnh nhau, trước tiên $s$ cao hơn, rồi cùng độ cao, rồi $t$ cao hơn.
:::

Mọi từ đều rỗng, nên chỉ có hai danh sách các tầng. Chúng khác nhau một bước hoán đổi với $u = v = w = ()$.

::: pitfall pit:strd-scalar (Một vô hướng không đi qua một sợi)
Một vô hướng $s$ ở bên trái một sợi $a$ là tầng $((), s, a)$, và ở bên phải là $(a, s, ())$. Không có bước nào dẫn từ tầng này tới tầng kia, vì một biểu đồ có một tầng không có bước nào. Theo @prop:mnct-two-actions, có một phạm trù monoidal trong đó hai giá trị khác nhau: số $i$ ở bên trái $\overline{\mathbb{C}}$ cho ta phép nhân với $i$, và ở bên phải cho ta phép nhân với $-i$. Trong $\mathsf{Vect}_K$, hai giá trị bằng nhau, nhưng đó là một quy tắc thêm trong $R$.
:::

## Tích và phép phản xạ

Quy tắc $(g \otimes k) \circ (f \otimes h) = (g \circ f) \otimes (k \circ h)$ trông như thế nào? Vế trái đọc hình theo từng hàng, là $f, h, g, k$, và vế phải đọc hình theo từng cột, là $f, g, h, k$. Hai danh sách này khác nhau một bước, bước của $h$ và $g$, và hình thì như nhau.

Một hình cũng có thể được phản xạ qua một đường thẳng đứng và qua một đường nằm ngang. Để được ảnh gương, ta đảo ngược mọi từ và đổi trái với phải trong mỗi tầng. Để được hình lộn ngược, ta đổi nguồn với đích của mỗi hộp và đảo ngược thứ tự các tầng. Cả hai phép phản xạ gửi hai cặp của @eq:strd-move tới hai cặp cùng loại. Vậy nếu $d \sim_R d'$, thì ảnh phản xạ của hai biểu đồ liên hệ với nhau bởi ảnh phản xạ của các quy tắc, và một chứng minh cho bốn chứng minh: cho hình, cho ảnh gương của nó, cho hình lộn ngược, và cho hình quay nửa vòng.

Ảnh gương của các quy tắc của một vị nhóm là chính tập hợp quy tắc đó. Khi lộn ngược, chúng trở thành các quy tắc cho một hộp $a \to a \, a$ và một hộp $a \to ()$. Đó là các vật đối vị nhóm của Chương 4.

::: check chk:strd-calculus
1. Vẽ ba quy tắc của @ex:strd-monoid thành hình. Hình nào là vế phải của các quy tắc đơn vị?
2. Một hộp $z \colon a \to a$ thỏa mãn $z \circ z = z$. Rút gọn $(z \otimes z) \circ (z \otimes 1)$ theo quy tắc này.
3. Trong bốn hình của "một vô hướng ở bên trái $a$", những hình nào có vô hướng ở bên phải $a$?
:::
