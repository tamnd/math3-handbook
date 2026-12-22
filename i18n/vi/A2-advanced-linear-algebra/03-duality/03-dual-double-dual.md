---
title: Không gian song đối ngẫu
source: content/A2-advanced-linear-algebra/03-duality/03-dual-double-dual.md
source_hash: "901936aa"
translator: agent
reviewed_by: ""
---

Không gian đối ngẫu $V^{*}$ là một không gian vectơ, nên nó có không gian đối ngẫu của riêng nó, $V^{**} = (V^{*})^{*}$, là **không gian song đối ngẫu** của $V$. Các phần tử của nó là các phiếm hàm trên các phiếm hàm. Nghe thì xa xôi, nhưng mỗi vectơ của $V$ cho ta một phần tử như vậy một cách trực tiếp, và trong trường hợp hữu hạn chiều thì đó là tất cả.

## Lấy giá trị tại một vectơ

Một vectơ $v$ có thể được đưa vào mọi phiếm hàm. Quy tắc “đưa $v$ vào $\varphi$” là một hàm của $\varphi$.

::: definition def:dual-evaluation-map (Ánh xạ lấy giá trị)
Với $v$ trong $V$, cho $\operatorname{ev}_v \colon V^{*} \to F$ là ánh xạ $\operatorname{ev}_v(\varphi) = \varphi(v)$. Ánh xạ
$$ E \colon V \to V^{**}, \qquad E(v) = \operatorname{ev}_v $$
là ánh xạ lấy giá trị của $V$.
:::

::: lean def:dual-evaluation-map
:::

Mỗi $\operatorname{ev}_v$ tuyến tính theo $\varphi$, vì các phép toán của $V^{*}$ được định nghĩa bởi $(\varphi + \psi)(v) = \varphi(v) + \psi(v)$ và $(c\varphi)(v) = c\,\varphi(v)$. Vậy $\operatorname{ev}_v$ nằm trong $V^{**}$. Ánh xạ $E$ tuyến tính theo $v$, vì mỗi $\varphi$ là tuyến tính: $\operatorname{ev}_{u + v}(\varphi) = \varphi(u) + \varphi(v)$, và tương tự với các bội.

::: proposition prop:dual-evaluation-injective (Ánh xạ lấy giá trị là đơn ánh)
Với mọi không gian vectơ $V$, với số chiều bất kỳ, ánh xạ lấy giá trị $E \colon V \to V^{**}$ là đơn ánh. Một cách tương đương, với mỗi $v \neq 0$ có một phiếm hàm $\varphi$ với $\varphi(v) \neq 0$.
:::

::: proof
Hai mệnh đề nói cùng một điều, vì $E(v) = 0$ nghĩa là $\varphi(v) = 0$ với mọi $\varphi$. Cho $v \neq 0$. Tập $\{v\}$ độc lập, nên theo @thm:fld-basis-exists nó là một phần của một cơ sở của $V$. Theo @thm:fld-free-on-basis có một phiếm hàm nhận giá trị 1 tại $v$ và 0 tại các vectơ khác của cơ sở.
:::

::: lean prop:dual-evaluation-injective
:::

Trong trường hợp vô hạn chiều, chứng minh dùng bổ đề Zorn, thông qua sự tồn tại của cơ sở. Với $V = F[x]$ thì không cần chọn gì: một đa thức khác không có một hệ số khác không, và phiếm hàm đọc hệ số đó làm được việc.

::: theorem thm:dual-double-dual (Không gian song đối ngẫu)
Nếu $V$ hữu hạn chiều, ánh xạ lấy giá trị $E \colon V \to V^{**}$ là một đẳng cấu.
:::

::: proof
Áp dụng @thm:dual-basis hai lần, $\dim V^{**} = \dim V^{*} = \dim V$. Theo @prop:dual-evaluation-injective, $E$ là đơn ánh, nên hạt nhân của nó là 0. Theo định lý hạng và số khuyết, ảnh của nó có số chiều $\dim V$, nên $E$ là toàn ánh.
:::

::: lean thm:dual-double-dual
:::

## Không cần cơ sở

Định lý nói nhiều hơn $V \cong V^{**}$. Hai không gian bất kỳ có cùng số chiều hữu hạn thì đẳng cấu, và $V \cong V^{*}$ cũng đúng, qua $b_i \mapsto \varphi_i$. Điểm mấu chốt là $E$ được định nghĩa mà không cần cơ sở, còn ánh xạ $V \to V^{*}$ thì không. @fig:dual-double-dual cho thấy ba không gian và ba ánh xạ.

::: figure fig:dual-double-dual {fig=a2-dual-double-dual width=0.8}
Không gian $V$, đối ngẫu $V^{*}$ của nó và song đối ngẫu $V^{**}$ của nó. Ánh xạ $v \mapsto \operatorname{ev}_v$ ở cạnh dưới không cần lựa chọn nào. Các ánh xạ nét đứt $V \to V^{*}$ và $V^{*} \to V^{**}$, gửi một cơ sở tới cơ sở đối ngẫu của nó, cần một cơ sở, và chúng thay đổi khi cơ sở thay đổi.
:::

::: example ex:dual-iso-depends (Ánh xạ từ V vào đối ngẫu của nó phụ thuộc vào cơ sở)
Trong $\mathbb{R}^2$, cơ sở chính tắc gửi $e_1$ tới phiếm hàm $x$. Bây giờ lấy cơ sở $b_1 = (2, 1)$, $b_2 = (1, 1)$ của @ex:dual-skew, với cơ sở đối ngẫu $\varphi_1 = x - y$, $\varphi_2 = -x + 2y$. Ánh xạ $b_i \mapsto \varphi_i$ gửi $e_1 = b_1 - b_2$ tới $\varphi_1 - \varphi_2 = 2x - 3y$. Hai cơ sở cho hai phiếm hàm khác nhau ứng với cùng một vectơ $e_1$.
:::

Với $E$ thì điều này không thể xảy ra. Lấy một cơ sở bất kỳ $b_1, \dots, b_n$ của $V$, cơ sở đối ngẫu $\varphi_1, \dots, \varphi_n$ của nó, và cơ sở đối ngẫu của cơ sở đó, là một cơ sở của $V^{**}$. Ánh xạ lấy giá trị có $E(b_i)(\varphi_j) = \varphi_j(b_i) = \delta_{ij}$, nên nó gửi $b_i$ tới vectơ thứ $i$ của cơ sở đó của $V^{**}$. Trong các tọa độ này, ma trận của nó là $I$, với mọi cơ sở. Các nhà toán học gọi một ánh xạ như $E$ là tự nhiên: nó giao hoán với mọi đẳng cấu, một khái niệm mà lý thuyết phạm trù làm cho chính xác.

Vì vậy, trong trường hợp hữu hạn chiều, ta đồng nhất $v$ với $\operatorname{ev}_v$ và viết $V^{**} = V$. Khi đó một vectơ là một phiếm hàm trên các phiếm hàm: $v(\varphi) = \varphi(v)$. Hai không gian $V$ và $V^{*}$ đóng vai trò ngang nhau, và mỗi mệnh đề về $V$ và $V^{*}$ có một mệnh đề ảnh gương với vai trò đổi cho nhau. Các mục tiếp theo dùng điều này thường xuyên.

## Vô hạn chiều

::: proposition prop:dual-double-dual-infinite (Ánh xạ lấy giá trị không là toàn ánh trong trường hợp vô hạn chiều)
Nếu $V$ vô hạn chiều, ánh xạ lấy giá trị $E \colon V \to V^{**}$ không là toàn ánh.
:::

::: proof
Cho $(b_i)_{i \in I}$ là một cơ sở của $V$, với $I$ vô hạn, và cho $\varphi_i$ là các phiếm hàm tọa độ. Cho $\sigma$ là tổng của mọi tọa độ, $\sigma(v) = \sum_i \varphi_i(v)$. Mỗi $v$ chỉ có hữu hạn tọa độ khác không, nên tổng là hữu hạn, và $\sigma$ là một phiếm hàm. Nó không nằm trong bao tuyến tính $U$ của các $\varphi_i$. Một tổ hợp hữu hạn của các $\varphi_i$ bằng 0 tại mỗi $b_j$ với $j$ nằm ngoài một tập hữu hạn, trong khi $\sigma(b_j) = 1$.

Vậy họ $(\varphi_i)_{i \in I}$ cùng với $\sigma$ là độc lập trong $V^{*}$. Mở rộng nó thành một cơ sở của $V^{*}$ (@thm:fld-basis-exists). Theo @thm:fld-free-on-basis có một $\theta$ trong $V^{**}$ với $\theta(\varphi_i) = 0$ với mọi $i$ và $\theta(\sigma) = 1$. Giả sử $\theta = \operatorname{ev}_v$. Khi đó $\varphi_i(v) = 0$ với mọi $i$, nên mọi tọa độ của $v$ bằng 0 và $v = 0$. Nhưng $\operatorname{ev}_0(\sigma) = 0 \neq 1$. Vậy $\theta$ không nằm trong ảnh của $E$.
:::

::: lean prop:dual-double-dual-infinite
:::

Với $V = F[x]$, phiếm hàm $\sigma$ là $\operatorname{ev}_1$ của @ex:dual-polys-not-basis. Phần tử $\theta$ của $V^{**}$ trong chứng minh không thể viết ra tường minh: nó đến từ bổ đề Zorn. Đây là điều điển hình cho đối ngẫu của các không gian vô hạn chiều trong đại số thuần túy. Giải tích dùng một đối ngẫu nhỏ hơn, gồm các phiếm hàm liên tục trên một không gian định chuẩn. Với nhiều không gian của giải tích, đối ngẫu đó có song đối ngẫu lại bằng chính không gian ban đầu, nhưng đó là một định lý khác, về một đối ngẫu khác.

::: check chk:dual-double-dual
1. Trong $V = \mathbb{R}^2$, vectơ $v = (1, 2)$ cho $\operatorname{ev}_v$ trong $V^{**}$. Tìm $\operatorname{ev}_v(\varphi)$ với $\varphi(x, y) = 3x - y$.
2. Vì sao chứng minh của @thm:dual-double-dual không áp dụng được cho $V = F[x]$?
3. Có phải $\operatorname{ev}_v + \operatorname{ev}_w = \operatorname{ev}_{v + w}$ không? Đây là tính chất nào của $E$?
:::
