---
title: "Những phủ có thể thu nhỏ"
source: content/G27-dimension-and-continua/02-paracompact-spaces/01-pcpt-opening.md
source_hash: "3d28247a"
translator: agent
reviewed_by: ""
---

Một không gian compact cho phép thay một phủ mở bằng một phủ hữu hạn. Một không gian paracompact cho phép thay nó bằng một phủ hữu hạn địa phương. Mục này chỉ ra hai không gian mà ở đó điều này không làm được.

G1 đã chứng minh rằng mọi không gian mêtric là paracompact (@thm:metz-stone). Vậy các không gian của mục này không phải là không gian mêtric.

## Các số thứ tự đếm được và đường thẳng dài

Cho $\omega_1$ là số thứ tự không đếm được đầu tiên. G1 đã chứng minh rằng không gian $[0, \omega_1)$ với tôpô thứ tự là compact dãy và không compact (@prop:tcpt-omega-one). Các tập $[0, \alpha)$ với $\alpha < \omega_1$ là mở và phủ không gian này, vì mỗi số thứ tự đếm được $\beta$ nằm trong $[0, \beta + 1)$.

::: proposition prop:pcpt-omega-one (Không gian các số thứ tự đếm được không paracompact) {lean="none: Mathlib has the order topology on ordinals but not this cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Không phủ mịn hơn nào của phủ $\{ [0, \alpha) : \alpha < \omega_1 \}$ của $[0, \omega_1)$ là hữu hạn địa phương. Vậy $[0, \omega_1)$ không paracompact, và đường thẳng dài $L$ cũng vậy.
:::

::: proof
Trước hết ta chỉ ra rằng trong một không gian compact dãy $X$, mỗi họ hữu hạn địa phương gồm các tập khác rỗng đều hữu hạn. Giả sử $A_1, A_2, \dots$ là các tập phân biệt của một họ như vậy, và chọn $x_n \in A_n$. Một dãy con của $(x_n)$ hội tụ tới một điểm $p \in X$ nào đó. Mỗi lân cận của $p$ chứa $x_n$ với vô hạn $n$, nên nó giao vô hạn tập của họ. Điều này mâu thuẫn với tính hữu hạn địa phương tại $p$.

Bây giờ cho $\mathcal{V}$ là một phủ mịn hơn hữu hạn địa phương của phủ trên, và bỏ tập rỗng ra khỏi nó. Theo bước đầu, $\mathcal{V}$ hữu hạn, chẳng hạn $\mathcal{V} = \{ V_1, \dots, V_k \}$ với $V_i \subseteq [0, \alpha_i)$. Cho $\alpha$ là số lớn nhất trong các $\alpha_i$. Khi đó $\bigcup \mathcal{V} \subseteq [0, \alpha)$, nên $\mathcal{V}$ không phủ điểm $\alpha$. Đây là một mâu thuẫn.

Với $L$, nhắc lại từ @fig:metz-long-line rằng các điểm $(\alpha, 0)$ tạo thành một không gian con đóng $C$ của $L$, đồng phôi với $[0, \omega_1)$. Các tập mở $L_\alpha = \{ p \in L : p < (\alpha, 0) \}$ phủ $L$ (@fig:pcpt-opening). Nếu $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương của phủ này, thì các tập $V \cap C$ sẽ tạo thành một phủ mịn hơn hữu hạn địa phương của phủ của $C$ bởi các tập $L_\alpha \cap C$, và các tập này ứng với các tập $[0, \alpha)$. Phần đầu không cho phép điều đó.
:::

## Mặt phẳng Sorgenfrey

Mặt phẳng Sorgenfrey $\mathbb{R}_{\ell}^2$ là Hausdorff và chính quy, và nó không chuẩn tắc (@prop:sax-sorgenfrey-plane). Theo định lý Dieudonné (@thm:metz-paracompact-normal), một không gian Hausdorff paracompact là chuẩn tắc. Vậy $\mathbb{R}_{\ell}^2$ không paracompact.

Ta có thể chỉ ra tường minh phủ không thỏa điều kiện. Đường chéo phụ $A = \{ (x, -x) \}$ đóng và rời rạc trong $\mathbb{R}_{\ell}^2$. Mỗi điểm $(x, -x)$ có hộp mở $[x, x + 1) \times [-x, -x + 1)$, và hộp này chỉ giao $A$ tại chính điểm đó. Các hộp này cùng với tập $\mathbb{R}_{\ell}^2 \setminus A$ tạo thành một phủ mở. Giả sử $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương, và cho $C \subseteq A$. Mỗi tập của $\mathcal{V}$ giao $C$ đều nằm trong một hộp, và mỗi hộp cũng là một tập đóng. Vậy hợp $W$ của các tập này là một tập mở chứa $C$, và theo @lem:metz-closure-union bao đóng của nó chỉ giao $A$ trong $C$. Khi đó với mỗi $C$, hai tập $C$ và $A \setminus C$ có các lân cận rời nhau, nhưng phép đếm trong chứng minh của bổ đề Jones (@thm:sax-jones) chỉ ra rằng có một $C$ không có các lân cận như vậy.

## Vì sao phân hoạch đơn vị cần tính hữu hạn địa phương

Một phân hoạch đơn vị $(\varphi_i)_{i \in I}$ có họ các giá hữu hạn địa phương, và gần mỗi điểm, tổng $\sum_i \varphi_i$ chỉ có hữu hạn số hạng khác không. Ngược lại, một phân hoạch đơn vị cho ta một phủ mở hữu hạn địa phương.

Giả sử mỗi phủ mở $(U_i)_{i \in I}$ của $X$ có một phân hoạch đơn vị $(\varphi_i)_{i \in I}$ phụ thuộc nó. Đặt $V_i = \{ x : \varphi_i(x) > 0 \}$. Mỗi $V_i$ mở và nằm trong $\operatorname{supp} \varphi_i \subseteq U_i$. Các tập $V_i$ phủ $X$, vì các giá trị tại $x$ có tổng bằng $1$. Chúng tạo thành một họ hữu hạn địa phương, vì họ các giá cũng vậy. Vậy $X$ paracompact.

Do đó, với một không gian Hausdorff, mỗi phủ mở có một phân hoạch đơn vị phụ thuộc nó khi và chỉ khi không gian đó paracompact. Trên $[0, \omega_1)$ và trên $\mathbb{R}_{\ell}^2$ có một phủ mở không có phân hoạch đơn vị nào phụ thuộc nó.

::: check chk:pcpt-opening
1. Vì sao phủ $\{ [0, n) : n \in \mathbb{N} \}$ của $[0, \omega)$ có một phủ mịn hơn mở hữu hạn địa phương, dù nó không có phủ con hữu hạn nào?
2. Bước nào của chứng minh của @prop:pcpt-omega-one dùng sự kiện $\omega_1$ không phải là hợp của một họ đếm được các số thứ tự đếm được?
3. Không gian $[0, \omega_1]$ có paracompact không?
:::
