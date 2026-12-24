---
title: "Các nhóm tác động lên cây"
source: content/G17-geometric-group-theory/06-bass-serre-theory/01-bsth-opening.md
source_hash: "3ba17bbd"
translator: agent
reviewed_by: ""
---

Nhóm $\mathbb{Z}$ di chuyển đường thẳng theo các bước nguyên. Khi dán các điểm của mỗi quỹ đạo lại với nhau, ta được một đường tròn với một đỉnh và một cạnh. Vậy ta cần các đồ thị có khuyên, và ta cần hướng của các cạnh.

## Đồ thị với các cạnh có hướng

Trong chương này, một *đồ thị* là một đồ thị tôpô liên thông (@def:svk-graph). Mỗi cạnh $e$ có một *điểm đầu* $e_-$ và một *điểm cuối* $e_+$. Hai điểm này có thể trùng nhau, và hai đỉnh có thể được nối bởi nhiều cạnh. Một đồ thị Cayley có một cạnh từ $g$ đến $gs$ cho mỗi cặp $(g, s)$. Một đường đi có thể chạy qua một cạnh theo chiều xuôi hoặc theo chiều ngược. Một đường đi là *rút gọn* nếu nó không bao giờ chạy qua một cạnh rồi ngay sau đó chạy ngược lại qua chính cạnh ấy.

Một *cây* là một đồ thị trong đó không có đường đi khép kín nào có độ dài dương mà các cạnh đôi một khác nhau. Khi đó không có đường đi khép kín nào có độ dài dương là rút gọn. Thật vậy, đoạn khép kín ngắn nhất của một đường đi như vậy đi qua các đỉnh khác nhau và không quay lại, nên các cạnh của nó đôi một khác nhau. Vậy hai đỉnh bất kỳ $v$ và $w$ của một cây là hai đầu mút của đúng một đường đi rút gọn. Ta viết $[v, w]$ cho đường đi này và $d(v, w)$ cho độ dài của nó.

::: lemma lem:bsth-local (Các ánh xạ đơn ánh địa phương đến một cây)
Cho $f \colon X \to T$ là một ánh xạ từ một đồ thị đến một cây. Nó đưa đỉnh đến đỉnh, đưa cạnh đến cạnh và bảo toàn hướng. Giả sử tại mỗi đỉnh của $X$, các cạnh khác nhau bắt đầu tại đó có ảnh khác nhau, và các cạnh khác nhau kết thúc tại đó cũng vậy. Khi đó $f$ là đơn ánh, và $X$ là một cây.
:::

::: proof
Ảnh của một đường đi rút gọn là một đường đi rút gọn. Nếu $f(v) = f(w)$ với hai đỉnh $v \neq w$, thì một đường đi rút gọn từ $v$ đến $w$ có ảnh là một đường đi khép kín rút gọn có độ dài dương. Điều này không thể xảy ra trong $T$. Vậy $f$ là đơn ánh trên các đỉnh. Khi đó hai cạnh có cùng ảnh có cùng điểm đầu, nên chúng bằng nhau. Một đường đi khép kín rút gọn trong $X$ có ảnh là một đường đi khép kín rút gọn, nên độ dài của nó là $0$.
:::

Ta cũng có thể co các phần của một cây. Cho $E'$ là một tập các cạnh của một cây $T$. Xét các thành phần liên thông còn lại khi bỏ các cạnh này, và co mỗi thành phần đó trong $T$ thành một điểm. Các cạnh đã chọn vẫn còn. Kết quả lại là một cây. Thật vậy, với một đường đi khép kín rút gọn của nó, ta có thể chèn các đường đi rút gọn ở bên trong các thành phần đó. Ta được một đường đi khép kín rút gọn trong $T$, nên độ dài của nó là $0$.

## Tác động

::: definition def:bsth-action (Tác động lên một cây)
Một **tác động lên một cây** $T$ của một nhóm $G$ là một tác động trên các đỉnh và các cạnh của $T$. Tác động này phải thỏa mãn điều kiện: $g$ đưa các đầu mút của $e$ đến các đầu mút của $ge$. Một phần tử $g$ *đảo* $e$ nếu $ge = e$ và $g$ đổi chỗ hai đầu mút của $e$. Tác động là *không đảo cạnh* nếu không có phần tử nào đảo một cạnh.
:::

Cho $G$ tác động không đảo cạnh. Khi đó ta có thể chọn hướng của các cạnh sao cho $G$ bảo toàn chúng, với một lựa chọn cho mỗi quỹ đạo. *Đồ thị thương* $G \backslash T$ có các đỉnh là các quỹ đạo đỉnh và có các cạnh là các quỹ đạo cạnh, với điểm đầu và điểm cuối mà chúng thừa hưởng. Nó có thể có khuyên và cạnh bội. Ta viết $G_v$ và $G_e$ cho nhóm con ổn định của một đỉnh và của một cạnh. Nhóm $G_e$ nằm trong $G_{e_-}$ và trong $G_{e_+}$.

Ta dễ dàng loại bỏ việc đảo cạnh. Đặt một đỉnh mới ở giữa mỗi cạnh. Một phần tử trước đó đảo $e$ thì bây giờ cố định đỉnh mới này. Vậy trên cây *được chia nhỏ*, mỗi tác động đều không đảo cạnh.

::: example ex:bsth-three (Ba tác động)
@fig:bsth-opening cho thấy ba cây cùng với các đồ thị thương của chúng.

- **Nhóm $\mathbb{Z}$ trên một đường thẳng.** Số $n$ đưa đỉnh $x \in \mathbb{Z}$ đến $x + n$. Đồ thị thương là một khuyên.
- **Nhóm $F_2$ trên đồ thị Cayley của nó.** Có một quỹ đạo đỉnh, và có một quỹ đạo cạnh cho mỗi chữ cái. Đồ thị thương có một đỉnh và hai khuyên.
- **Nhóm $D_\infty$ trên một đường thẳng.** Các phép phản xạ $x \mapsto -x$ và $x \mapsto 1 - x$ sinh ra nhóm. Phép thứ hai đảo cạnh từ $0$ đến $1$, nên ta chia nhỏ. Đồ thị thương là một cạnh. Hai đỉnh của nó đến từ $0$ và $\frac12$, và các nhóm con ổn định của chúng có cấp $2$.
:::

Trong hai ví dụ đầu, chỉ có phần tử $1$ cố định một đỉnh. Một tác động như vậy được gọi là *tự do*.

## Tác động tự do

Bổ đề tiếp theo nâng một cây tối đại (@def:svk-maximal-tree) của đồ thị thương lên cây.

::: lemma lem:bsth-lift (Một cây các đại diện)
Cho $G$ tác động không đảo cạnh lên một cây $T$. Khi đó có một cây con $T_0 \subseteq T$ chứa đúng một đỉnh của mỗi quỹ đạo. Ánh xạ $T_0 \to G \backslash T$ là đơn ánh, và ảnh của nó là một cây tối đại.
:::

::: proof
Xét các cây con chứa không quá một đỉnh của mỗi quỹ đạo. Hợp của một xích các cây con như vậy lại là một cây con như vậy, nên theo bổ đề Zorn (@thm:cho-zorn), có một cây con tối đại $T_0$. Giả sử nó không gặp một quỹ đạo nào đó. Một đường đi từ $T_0$ đến một đỉnh của quỹ đạo này có một đỉnh đầu tiên $w$ mà quỹ đạo của nó không gặp cây này. Đỉnh ngay trước $w$ là $gx$ với một $x \in T_0$ nào đó. Khi đó có một cạnh nối $g^{-1}w$ với $x$, và ta có thể thêm nó vào $T_0$. Điều này mâu thuẫn với cách chọn $T_0$.

Nếu $e$ và $ge$ là các cạnh của $T_0$, thì các điểm đầu của chúng nằm trong cùng một quỹ đạo, nên chúng bằng nhau. Tương tự, các điểm cuối của chúng bằng nhau, và do đó $ge = e$. Vậy ánh xạ đến đồ thị thương là đơn ánh. Ảnh của nó là một cây chứa mọi đỉnh.
:::

::: theorem thm:bsth-free (Nhóm tự do và cây) {lean="none: Mathlib has no actions on trees"}
Một nhóm $G$ là tự do khi và chỉ khi nó tác động tự do và không đảo cạnh lên một cây. Trong trường hợp này, cho $T_0$ như trong @lem:bsth-lift, và gọi $S$ là tập mọi $s \in G$ với $s \neq 1$ sao cho có một cạnh bắt đầu trong $T_0$ và kết thúc trong $sT_0$. Khi đó $S$ là một cơ sở của $G$. Các phần tử của nó tương ứng với các cạnh của $G \backslash T$ nằm ngoài cây tối đại.
:::

::: proof
Cho $G$ là tự do với cơ sở $S$. Một đường đi khép kín rút gọn trong đồ thị Cayley của $G$ và $S$ đọc lên một từ rút gọn bằng $1$ trong $G$. Theo @thm:pres-reduced-unique, từ này rỗng. Vậy đồ thị Cayley là một cây, và $G$ tác động tự do lên nó và bảo toàn hướng của các cạnh.

Bây giờ cho $G$ tác động tự do và không đảo cạnh lên $T$, với các hướng được $G$ bảo toàn. Các cây con $gT_0$ chứa mọi đỉnh. Chúng rời nhau: nếu $gx = hy$ với $x, y \in T_0$, thì $x$ và $y$ nằm trong cùng một quỹ đạo. Vậy $x = y$, và $g^{-1}h$ cố định $x$, nên $g = h$. Co mỗi $gT_0$ thành một điểm. Kết quả là một cây $T'$, và các đỉnh của nó tương ứng với các phần tử của $G$.

Cho $e$ là một cạnh của $T'$ bắt đầu tại $1$. Nó kết thúc tại một $s \neq 1$ nào đó, và $s \in S$. Các cạnh $e$ khác nhau cho các $s$ khác nhau, vì hai cạnh có cùng các đầu mút sẽ tạo thành một chu trình trong $T'$. Với mỗi $g \in G$, các cạnh bắt đầu tại $g$ đi đến các phần tử $gs$ với $s \in S$. Vậy $T'$ là đồ thị Cayley của $G$ và $S$. Nó liên thông, nên $S$ sinh ra $G$. Không thể có cả một cạnh từ $1$ đến $s$ lẫn một cạnh từ $1$ đến $s^{-1}$. Thật vậy, $s$ sẽ đưa cạnh thứ hai đến một cạnh từ $s$ đến $1$, và sẽ có hai cạnh với các đầu mút $1$ và $s$. Vậy $S$ và $S^{-1}$ rời nhau, và một từ rút gọn khác rỗng theo các chữ cái của $S$ là một đường đi rút gọn trong $T'$. Đường đi này không khép kín, nên từ đó khác $1$ trong $G$. Vậy $S$ là một cơ sở. Mỗi quỹ đạo của các cạnh nằm ngoài các ảnh tịnh tiến của $T_0$ có đúng một cạnh bắt đầu trong $T_0$, và điều này cho khẳng định cuối cùng.
:::

Nếu đồ thị thương hữu hạn với $V$ đỉnh và $E$ cạnh, thì hạng là
$$ E - (V - 1) = E - V + 1 . $$ {#eq:bsth-rank}

::: corollary cor:bsth-nielsen-schreier (Các nhóm con của nhóm tự do) {lean="none: this is a second proof of a theorem of A3"}
Mỗi nhóm con của một nhóm tự do là tự do.
:::

::: proof
Một nhóm tự do tác động tự do và không đảo cạnh lên một cây, và mỗi nhóm con của nó cũng vậy.
:::

Đây là @thm:pres-nielsen-schreier, và @cor:covr-nielsen-schreier chứng minh nó bằng các không gian phủ. Trong phần còn lại của chương, các nhóm con ổn định không tầm thường.

::: check chk:bsth-opening
1. Cho $\mathbb{Z}/2$ tác động lên một cây có một cạnh bằng cách đổi chỗ hai đỉnh. Phép chia nhỏ làm thay đổi điều gì?
2. Nhóm $F_2$ tác động lên đồ thị Cayley của nó. Gọi $H$ là nhóm con gồm các từ có số chữ cái chẵn. Đồ thị $H \backslash T$ có bao nhiêu đỉnh và bao nhiêu cạnh, và hạng của $H$ là bao nhiêu?
3. Nhóm $\mathbb{Z}/3$ có thể tác động tự do lên một cây không?
:::
