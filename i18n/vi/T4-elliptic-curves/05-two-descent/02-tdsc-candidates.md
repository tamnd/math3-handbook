---
title: Các ứng viên và các phủ
source: content/T4-elliptic-curves/05-two-descent/02-tdsc-candidates.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{Q}$, nhóm $(\mathbb{Q}^\times/\mathbb{Q}^{\times 2})^2$ là vô hạn. Mục này chứng tỏ rằng ảnh của $\delta$ nằm trong một tập hữu hạn, và biến mỗi phần tử của tập đó thành một câu hỏi về một đường cong.

## Một danh sách hữu hạn

Từ đây trở đi $K = \mathbb{Q}$ và $e_1, e_2, e_3$ là các số nguyên. Ký hiệu $S$ là tập các số nguyên tố chia hết $(e_1 - e_2)(e_1 - e_3)(e_2 - e_3)$.

::: theorem thm:tdsc-image-finite (Ảnh là hữu hạn)
Cho $E$ là đường cong @eq:tdsc-full-two với các số nguyên phân biệt $e_1$, $e_2$, $e_3$. Với mọi $P \in E(\mathbb{Q})$, viết $\delta(P) = (d_1, d_2)$ với các số nguyên không có ước chính phương $d_1$ và $d_2$. Khi đó mọi ước nguyên tố của $d_1$ chia hết $(e_1 - e_2)(e_1 - e_3)$, và mọi ước nguyên tố của $d_2$ chia hết $(e_2 - e_1)(e_2 - e_3)$. Nói riêng, $\delta(E(\mathbb{Q}))$ là hữu hạn.
:::

::: proof
Với $O$ và các $T_i$, khẳng định đọc được từ các giá trị $\delta(T_i)$. Cho $P = (x, y)$ với $y \neq 0$, và cho $p$ là một số nguyên tố với $v_p(x - e_1)$ lẻ. Ta chứng tỏ rằng $p$ chia hết $(e_1 - e_2)(e_1 - e_3)$.

Nếu $v_p(x) < 0$ thì $v_p(x - e_i) = v_p(x)$ với mỗi $i$, vì các $e_i$ là số nguyên. Vậy $2v_p(y) = 3v_p(x)$, và $v_p(x)$ chẵn, trái với cách chọn $p$. Vậy $v_p(x) \geq 0$, và $v_p(x - e_1) \geq 1$. Nếu $p$ không chia hết cả $e_1 - e_2$ lẫn $e_1 - e_3$, thì $x - e_2 = (x - e_1) + (e_1 - e_2)$ sẽ có $v_p = 0$, và $x - e_3$ cũng vậy. Khi đó $2v_p(y) = v_p(x - e_1)$ sẽ lẻ, điều này không thể.

Các ước nguyên tố của $d_1$ là các số nguyên tố $p$ với $v_p(x - e_1)$ lẻ, nên chúng chia hết $(e_1 - e_2)(e_1 - e_3)$. Cùng lập luận với $e_2$ thay cho $e_1$ cho khẳng định về $d_2$.
:::

Vậy $d_1$ chạy trên các ước không có ước chính phương của $(e_1 - e_2)(e_1 - e_3)$ với dấu bất kỳ, và $d_2$ chạy trên các ước như vậy của $(e_2 - e_1)(e_2 - e_3)$. Các cặp này là các ứng viên. Nếu hai tích có $s_1$ và $s_2$ ước nguyên tố phân biệt, thì có $2^{s_1 + 1} \cdot 2^{s_2 + 1}$ ứng viên. Với $y^2 = x^3 - 36x$ các tích là $-36$ và $72$, nên $d_1, d_2 \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$, và có 64 ứng viên.

Chứng minh không dùng gì ngoài định giá $v_p$. Nó đúng nguyên văn cho các điểm trên các số $p$-adic, một sự kiện mà @sec:tdsc-selmer sẽ cần.

## Hạng từ ảnh

Kích thước của ảnh cho hạng. Nhắc lại từ @thm:mord-mordell rằng $E(\mathbb{Q})$ hữu hạn sinh, và từ @def:mord-rank rằng hạng $r$ của nó là số nhân tử $\mathbb{Z}$.

::: theorem thm:tdsc-rank-formula (Công thức hạng)
Cho $E$ là đường cong @eq:tdsc-full-two với các số nguyên phân biệt $e_i$, và cho $r$ là hạng của $E(\mathbb{Q})$. Khi đó $\delta(E(\mathbb{Q}))$ có đúng $2^{r + 2}$ phần tử.
:::

::: proof
Theo @thm:fab-structure, $E(\mathbb{Q}) \cong \mathbb{Z}^r \times T$ với $T$ hữu hạn. Vậy $E(\mathbb{Q})/2E(\mathbb{Q}) \cong (\mathbb{Z}/2\mathbb{Z})^r \times T/2T$. Trong một nhóm abel hữu hạn, ánh xạ $t \mapsto 2t$ có hạt nhân $T[2]$ và ảnh $2T$, nên $|T/2T| = |T|/|2T| = |T[2]|$. Ở đây $T[2] = E(\mathbb{Q})[2]$ có bốn phần tử, theo @prop:tors-order-two. Vậy $E(\mathbb{Q})/2E(\mathbb{Q})$ có $2^r \cdot 4$ phần tử, và @thm:tdsc-descent-hom ánh xạ nó song ánh lên $\delta(E(\mathbb{Q}))$.
:::

Ảnh của nhóm con xoắn, $\delta(E(\mathbb{Q})_{\mathrm{tors}})$, luôn có đúng bốn phần tử. Một điểm $P$ với $2P$ thuộc $T$ thì chính nó thuộc $T$, nên $T \cap 2E(\mathbb{Q}) = 2T$, và @thm:tdsc-descent-hom cho $\delta(T) \cong T/2T$. Phép đếm trong chứng minh trên chỉ dùng việc $T$ là một nhóm abel hữu hạn với $T[2]$ có cấp 4, và cho $|T/2T| = 4$. Khi $E(\mathbb{Q})$ không có điểm cấp 4, bốn phần tử đó là $\delta(O)$, $\delta(T_1)$, $\delta(T_2)$, $\delta(T_3)$, và khi đó chúng phân biệt. Vậy hạng 0 có nghĩa là ảnh không lớn hơn $\delta(E(\mathbb{Q})_{\mathrm{tors}})$, và mỗi điểm độc lập thêm vào làm nó gấp đôi.

## Các phủ cấp 2

Những ứng viên nào là giá trị của $\delta$? Cho $(d_1, d_2)$ là một ứng viên và giả sử $\delta(P) = (d_1, d_2)$ với một điểm $P = (x, y)$ có $y \neq 0$. Khi đó $x - e_1 = d_1u^2$ và $x - e_2 = d_2v^2$ với các số hữu tỉ $u$, $v$ nào đó. Vì $(x - e_1)(x - e_2)(x - e_3) = y^2$, cũng có $x - e_3 = d_1d_2w^2$ với một số hữu tỉ $w$ nào đó. Khử $x$ cho hai phương trình theo $u$, $v$, $w$.

::: definition def:tdsc-covering (Phủ cấp 2)
Cho $d_1, d_2 \in \mathbb{Q}^\times$. **Phủ cấp 2** $C_{d_1, d_2}$ của $E$ là đường cong trong không gian xạ ảnh $\mathbb{P}^3$, với tọa độ $[u : v : w : t]$, cho bởi
$$ d_1u^2 - d_2v^2 = (e_2 - e_1)t^2 , \qquad d_1u^2 - d_1d_2w^2 = (e_3 - e_1)t^2 . $$ {#eq:tdsc-covering}
Ánh xạ của nó vào $E$ gửi một điểm có $t = 1$ tới $(x, y) = (e_1 + d_1u^2, \; d_1d_2uvw)$.
:::

Mỗi phương trình là một mặt bậc hai trong $\mathbb{P}^3$, và $C_{d_1, d_2}$ là giao của chúng (@fig:tdsc-covering). Kiểm tra trực tiếp cho thấy ánh xạ rơi vào $E$: $x - e_1 = d_1u^2$, $x - e_2 = d_2v^2$, $x - e_3 = d_1d_2w^2$, và $y^2$ là tích của ba số đó.

::: figure fig:tdsc-covering {fig=t4-tdsc-covering width=0.95}
Phủ cấp 2 $C_{-3,-1}$ của $y^2 = x^3 - 36x$, trong không gian $t = 1$. Bên trái: các mặt bậc hai $v^2 - 3u^2 = 6$ và $u^2 + w^2 = 2$ cắt nhau theo hai đường cong đóng, một đường với $v > 0$ và một đường với $v < 0$. Điểm hữu tỉ $(u, v, w) = (1, 3, 1)$ được đánh dấu. Bên phải: ánh xạ $(u, v, w) \mapsto (-3u^2, 3uvw)$ gửi cả hai đường cong lên hình bầu dục của $E$, và gửi $(1, 3, 1)$ tới $P = (-3, 9)$.
:::

::: proposition prop:tdsc-covering-point (Điểm của các phủ và giá trị của ánh xạ xuống thang)
Cho $d_1, d_2$ là các số hữu tỉ khác không. Khi đó $(d_1, d_2) \in \delta(E(\mathbb{Q}))$ khi và chỉ khi $C_{d_1, d_2}$ có một điểm hữu tỉ. Các điểm có $t = 0$ chỉ tồn tại khi $(d_1, d_2) = (1, 1)$, và chúng đi tới $O$. Các điểm có $u = 0$, $v = 0$ hoặc $w = 0$ đi tới $T_1$, $T_2$ hoặc $T_3$.
:::

::: proof
Cho $P = (x, y) \in E(\mathbb{Q})$ với $\delta(P) = (d_1, d_2)$ và $y \neq 0$. Như trên, $x - e_1 = d_1u^2$ và $x - e_2 = d_2v^2$ với $u, v \neq 0$, và khi đó $w = y/(d_1d_2uv)$ cho $x - e_3 = d_1d_2w^2$. Vậy $[u : v : w : 1] \in C_{d_1, d_2}(\mathbb{Q})$. Nếu $P = T_1$, các lớp cho biết $d_2 = (e_1 - e_2)s^2$ và $d_1d_2 = (e_1 - e_3)s'^2$ với các số hữu tỉ $s, s'$. Khi đó $[0 : 1/s : 1/s' : 1]$ là một điểm. Các trường hợp $T_2$, $T_3$ cũng vậy, với $v = 0$, $w = 0$. Nếu $P = O$ thì $(d_1, d_2) = (1, 1)$ và $[1 : 1 : 1 : 0]$ là một điểm.

Ngược lại, cho $[u : v : w : t]$ là một điểm hữu tỉ. Nếu $t = 0$ thì $d_1u^2 = d_2v^2$ và $u^2 = d_2w^2$. Ở đây $u \neq 0$, vì nếu không mọi tọa độ đều triệt tiêu. Vậy $d_2$ là một bình phương, và khi đó $d_1$ cũng vậy. Nếu $t \neq 0$, chuẩn hóa về $t = 1$ và cho $P = (x, y)$ là ảnh. Nhiều nhất một trong $u$, $v$, $w$ bằng 0, vì các $e_i$ phân biệt. Nếu không số nào bằng 0, thì $y \neq 0$ và $\delta(P) = (d_1u^2, d_2v^2) = (d_1, d_2)$. Nếu $u = 0$ thì $P = T_1$, và các phương trình cho $d_2 = e_1 - e_2$ và $d_1d_2 = e_1 - e_3$ trong $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$, nên $(d_1, d_2) = \delta(T_1)$. Các trường hợp $v = 0$ và $w = 0$ cũng vậy.
:::

Cùng với @thm:tdsc-image-finite, điều này cho một phương pháp. **Phép xuống thang 2 đầy đủ** của $E$ liệt kê các ứng viên, quyết định với mỗi ứng viên xem phủ của nó có điểm hữu tỉ hay không, và đếm các ứng viên có. Số đếm được là $2^{r+2}$.

Việc tìm điểm là nửa dễ lập trình.

::: algorithm alg:tdsc-search (Tìm điểm trên một phủ)
Đầu vào: các nghiệm $e_1, e_2, e_3$, một ứng viên $(d_1, d_2)$, và một cận $B$.

1. Với mỗi cặp số nguyên nguyên tố cùng nhau $a$, $b$ với $0 \leq a \leq B$ và $1 \leq b \leq B$, đặt $u = a/b$ và $x = e_1 + d_1u^2$.
2. Nếu $x - e_2$ bằng $d_2$ nhân một bình phương khác không và $x - e_3$ bằng $d_1d_2$ nhân một bình phương khác không, trả về điểm $(x, y)$ của $E$ với $y = \sqrt{(x - e_1)(x - e_2)(x - e_3)}$.
3. Nếu $x = e_i$ với một $i$ nào đó và $\delta(T_i)$ bằng $(d_1, d_2)$, trả về $T_i$.
4. Nếu không $u$ nào thành công, báo rằng việc tìm kiếm thất bại.
:::

Một lần thành công chứng minh rằng $(d_1, d_2)$ nằm trong ảnh. Một lần thất bại không chứng minh được gì: điểm có thể nằm ngoài cận, hoặc có thể không có điểm nào cả. Nửa còn lại, chứng minh rằng một phủ không có điểm hữu tỉ, cần các phép thử địa phương của mục sau.

::: check chk:tdsc-candidates
1. Hãy liệt kê các ứng viên $d_1$ cho $y^2 = x^3 - x$ với $e_1 = 0$, $e_2 = 1$, $e_3 = -1$, và các ứng viên $d_2$.
2. Một đường cong có $|\delta(E(\mathbb{Q}))| = 16$. Hạng của nó là bao nhiêu?
3. Hãy viết ra phủ $C_{-1,-1}$ của $y^2 = x^3 - x$ và tìm một điểm hữu tỉ trên nó.
:::
