---
title: "Bài tập"
source: content/G7-algebraic-varieties/12-spaces-with-functions/exercises.md
source_hash: "26d00d84"
translator: agent
reviewed_by: ""
---

Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:vspc-two-origins {level=1}
Cho $X$ là đường thẳng có hai gốc. Tìm $\mathcal{O}_X(X)$. Dùng @prop:vspc-affine-test để chứng tỏ rằng $X$ không phải là afin.
:::

::: exercise exr:vspc-o-two {level=1}
Viết các hàm chuyển của $\mathcal{O}(2)$ trên $\mathbb{P}^1$ và một cơ sở của các lát cắt của nó trên cả hai trang. Tìm lát cắt triệt tiêu đúng tại $t = 0$ và $t = \infty$.
:::

::: exercise exr:vspc-swap {level=1}
Nhóm có hai phần tử tác động lên $\mathbb{A}^2$ bởi $(x, y) \mapsto (y, x)$. Chứng tỏ rằng vành các bất biến là $k[x + y, xy]$ trong mọi đặc số. Thương là đa tạp nào?
:::

::: exercise exr:vspc-not-prevariety {level=1}
Cho $X$ là một tập vô hạn với tôpô rời rạc, và cho mọi hàm trên mọi tập con đều chính quy. Chứng tỏ rằng $X$ là một không gian với các hàm và không phải là một tiền đa tạp. Sau đó tìm một ví dụ thứ hai mà các tập mở là tập rỗng và các tập có phần bù hữu hạn.
:::

::: exercise exr:vspc-affine-intersection {level=2}
Cho $X$ là một đa tạp, và cho $U$ và $V$ là các tập con mở afin. Chứng tỏ rằng $U \cap V$ là afin. Chứng tỏ rằng mỗi phần tử của $k[U \cap V]$ là một tổng hữu hạn các tích $f|_{U \cap V} \cdot g|_{U \cap V}$ với $f \in k[U]$ và $g \in k[V]$.
:::

::: exercise exr:vspc-plane-two-origins {level=2}
Dán hai bản sao của $\mathbb{A}^2$ dọc theo tập mở $\mathbb{A}^2 \setminus \{ (0, 0) \}$ bằng ánh xạ đồng nhất. Chứng tỏ rằng kết quả có hai tập mở afin mà giao không phải là afin. Điều kiện nào của @exr:vspc-affine-intersection không được thỏa mãn?
:::

::: exercise exr:vspc-same-morphisms {level=2}
Chứng minh @prop:vspc-same-morphisms.
:::

::: exercise exr:vspc-ufd {level=2}
1. Cho $X$ là một đa tạp afin bất khả quy mà $k[X]$ là một miền phân tích duy nhất. Chứng tỏ rằng $X$ là chuẩn tắc.
2. Chứng tỏ rằng điều ngược lại sai: vành của đa tạp chuẩn tắc $V(xz - y^2)$ không phải là một miền phân tích duy nhất.
:::

::: exercise exr:vspc-quartic {level=2}
Tìm phép chuẩn hóa của đường cong $y^2 = x^3(x + 1)$ trong mọi đặc số. Nó có đẳng cấu với $\mathbb{A}^1$ không? Có bao nhiêu điểm nằm trên gốc tọa độ?
:::

::: exercise exr:vspc-products {level=3}
Hoàn thành chứng minh của @prop:vspc-products: xây dựng tích của hai tiền đa tạp, và chứng tỏ rằng nó bất khả quy nếu cả hai nhân tử đều bất khả quy.
:::

::: exercise exr:vspc-cyclic-three {level=3}
Cho $\operatorname{char} k \ne 3$, và cho $\omega \ne 1$ với $\omega^3 = 1$. Nhóm cấp $3$ tác động lên $\mathbb{A}^2$ bởi $(x, y) \mapsto (\omega x, \omega^2y)$. Chứng tỏ rằng thương là mặt $uv = w^3$ trong $\mathbb{A}^3$. Tìm các điểm kỳ dị của nó, và chứng tỏ rằng nó là chuẩn tắc.
:::

::: exercise exr:vspc-picard-pn {level=3}
Cho $n \ge 1$. Chứng tỏ rằng $d \mapsto \mathcal{O}(d)$ là một đẳng cấu $\mathbb{Z} \to \operatorname{Pic}(\mathbb{P}^n)$. Gợi ý: với một dạng bất khả quy $P$, hãy đếm xem $P$ chia hết các hàm hữu tỉ $g_{i1}$ bao nhiêu lần.
:::

::: exercise exr:vspc-line-quotient {level=3}
Một nhóm hữu hạn $G$ tác động lên $\mathbb{P}^1$ bằng các tự đẳng cấu. Chứng tỏ rằng $\mathbb{P}^1/G$ đẳng cấu với $\mathbb{P}^1$. Bạn có thể dùng @exr:vspc-orbit-space cho sự tồn tại của thương. Hãy cho biết ánh xạ thương đối với nhóm $t \mapsto \omega t$, trong đó $\omega$ là một căn nguyên thủy bậc $n$ của $1$ và $\operatorname{char} k \nmid n$.
:::

::: exercise exr:vspc-bijective {level=3}
Cho $\operatorname{char} k = 0$, và cho $\varphi : X \to Y$ là một cấu xạ hữu hạn song ánh giữa các đa tạp bất khả quy với $Y$ chuẩn tắc. Chứng tỏ rằng $\varphi$ là một đẳng cấu. Bằng các ví dụ, chứng tỏ rằng chỉ giả thiết $X$ chuẩn tắc là không đủ, và rằng khẳng định sai trong đặc số $p$.
:::

::: exercise exr:vspc-hironaka {level=4 source=hironaka1962}
Trong $\mathbb{P}^3$ với các tọa độ $x, y, z, w$, gọi $c_1$, $c_2$ và $c_3$ là các đường thẳng $x = w = 0$, $y = w = 0$ và $z = w = 0$. Hai đường bất kỳ trong số đó cắt nhau tại một điểm. Ta xây dựng một đa tạp trơn đầy đủ $X$ với một cấu xạ đến $\mathbb{P}^3$ và chứng tỏ rằng nó không phải là xạ ảnh.

*Phép nổ của một đường thẳng.* Cho $B \subseteq \mathbb{A}^3 \times \mathbb{P}^1$ là tập các điểm $((a_1, a_2, a_3), [u_1 : u_2])$ với $a_1u_2 = a_2u_1$, cùng với phép chiếu $\beta$ của nó lên $\mathbb{A}^3$. Đường thẳng là $a_1 = a_2 = 0$, và $B$ là phép nổ của đường thẳng này trong $\mathbb{A}^3$.

1. Chứng tỏ rằng $B$ được dán từ hai bản sao của $\mathbb{A}^3$, rằng $\beta$ là một đẳng cấu bên ngoài đường thẳng, và rằng mỗi điểm của đường thẳng có thớ là một $\mathbb{P}^1$.
2. Gọi $V_3$ là trang $z \ne 0$. Nó chứa các phần của $c_1$ và $c_2$, và chúng cắt nhau tại điểm $q_3$. Nổ $c_1$ trong $V_3$, rồi nổ bao đóng của nghịch ảnh của $c_2 \setminus \{ q_3 \}$. Làm tương tự trên các trang $V_1 = \{ x \ne 0 \}$ và $V_2 = \{ y \ne 0 \}$: trên $V_1$ với $c_2$ trước và $c_3$ sau, và trên $V_2$ với $c_3$ trước và $c_1$ sau. Chứng tỏ rằng các kết quả và trang $w \ne 0$ có thể được dán thành một đa tạp trơn đầy đủ $X$.
3. Gọi $l_i$ là thớ trong $X$ trên một điểm của $c_i$ không nằm trên đường nào khác. Chứng tỏ rằng thớ trên $q_3$ gồm hai đường cong $m$ và $l_1^0$ đẳng cấu với $\mathbb{P}^1$. Chứng tỏ rằng $m$ là một giới hạn của các đường cong $l_2$, và rằng $m$ và $l_1^0$ cùng nhau là một giới hạn của các đường cong $l_1$.
4. Cho $\mathcal{L}$ là một phân thớ đường trên $X$. Với một đường cong $l \subseteq X$ mà $l \cong \mathbb{P}^1$, gọi $\deg(\mathcal{L}|_l)$ là số $d$ với $\mathcal{L}|_l \cong \mathcal{O}(d)$. Chứng tỏ rằng $\deg(\mathcal{L}|_{l_1})$ không phụ thuộc vào điểm của $c_1$, và rằng $\deg(\mathcal{L}|_{l_1}) = \deg(\mathcal{L}|_{l_1^0}) + \deg(\mathcal{L}|_{l_2})$.
5. Kết luận rằng $X$ không phải là xạ ảnh.
:::

::: exercise exr:vspc-orbit-space {level=4 source=serre1959}
Cho một nhóm hữu hạn $G$ tác động lên một đa tạp tựa xạ ảnh $X$ bằng các tự đẳng cấu. Xét tập $X/G$ các quỹ đạo, với tôpô thương và với các hàm trở thành chính quy trên $X$. Chứng tỏ rằng nó là một đa tạp, và rằng nó có tính chất của phần 4 của @thm:vspc-quotient. Trước hết chứng tỏ rằng mỗi quỹ đạo nằm trong một tập mở afin mà $G$ biến thành chính nó.
:::

::: exercise exr:vspc-sign-invariants {level=2 compute=true}
Cho $\operatorname{char} k \ne 2$. Nhóm $(\mathbb{Z}/2)^2$ tác động lên $\mathbb{A}^3$ bằng cách đổi dấu một số chẵn các tọa độ. Dùng @alg:vspc-invariants để tìm các phần tử sinh của các bất biến. Chúng thỏa mãn hệ thức nào, và vì sao không có hệ thức nào khác? So sánh với nhóm gồm mọi phép đổi dấu.
:::

::: exercise exr:vspc-lean {level=2 lean=true}
Cho một nhóm hữu hạn $G$ tác động lên một vành giao hoán $B$ bằng các tự đẳng cấu. Chứng tỏ rằng mỗi $b \in B$ là một không điểm của một đa thức có hệ số cao nhất $1$ mà các hệ số được $G$ cố định. Sau đó chứng minh điều này trong Lean.

```lean
import Mathlib.RingTheory.Invariant.Basic

example {G B : Type*} [Group G] [Finite G] [CommRing B] [MulSemiringAction G B] (b : B) :
    ∃ f : Polynomial (FixedPoints.subring B G), f.Monic ∧ Polynomial.aeval b f = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao hai trang phẳng có thể tạo thành một đường thẳng xạ ảnh. Vì sao cũng hai trang đó lại có thể tạo thành một đường thẳng có hai gốc?
- Thảo luận với nhóm của bạn: một chương trình biết vành của một đa tạp, nhưng không biết các điểm của nó. Nó vẫn có thể tìm ra điều gì, và câu hỏi nào từ cuốn sách này trở nên khó?
- Dạy lại ý chính bằng lời của bạn: vì sao một phân thức nguyên sửa được một đường cong kỳ dị, và điều gì có thể vẫn kỳ dị trên một mặt?
- Dự án: chọn một nhóm hữu hạn các ma trận phức cỡ $2$, chẳng hạn nhóm sinh bởi $(x, y) \mapsto (y, x)$ và $(x, y) \mapsto (-x, y)$. Tìm các bất biến bậc thấp bằng cách lấy trung bình các đơn thức trên nhóm, và đoán các phần tử sinh và các hệ thức. Cho người khác xem một hình vẽ của thương.
