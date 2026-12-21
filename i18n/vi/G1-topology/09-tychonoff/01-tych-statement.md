---
title: Phát biểu
source: content/G1-topology/09-tychonoff/01-tych-statement.md
source_hash: "34bab00e"
translator: agent
reviewed_by: ""
---

Cho $(X_i)_{i \in I}$ là một họ không gian, và trang bị cho $\prod_{i \in I} X_i$ tôpô tích của @def:spq-product. Một tập mở cơ sở là một tập $\prod_i U_i$ với mỗi $U_i$ mở trong $X_i$ và $U_i = X_i$ với mọi $i$ trừ hữu hạn chỉ số. Tập chỉ số $I$ có thể hữu hạn, đếm được hoặc không đếm được.

::: theorem thm:tych-tychonoff (Định lý Tychonoff)
Một tích của các không gian compact là compact.
:::

::: lean thm:tych-tychonoff
:::

Mục 2 đưa ra chứng minh. Nếu một $X_i$ nào đó rỗng thì tích rỗng và do đó compact. Trong trường hợp còn lại, tích khác rỗng, nhưng điều này đã cần đến tiên đề chọn: một điểm của $\prod_i X_i$ là một hàm chọn cho họ $(X_i)$.

## Trường hợp hữu hạn và giới hạn của nó

Với hai nhân tử, Chương 5 đã chứng minh định lý bằng bổ đề ống (@thm:tcpt-tube). Cho $\mathcal{C}$ là một phủ mở của $X \times Y$. Mỗi lát cắt $\{ x \} \times Y$ là compact, nên hữu hạn phần tử của $\mathcal{C}$ phủ nó, và theo bổ đề ống, hợp của chúng chứa một ống $W_x \times Y$. Hữu hạn tập mở $W_x$ phủ $X$, và do đó hữu hạn phần tử của $\mathcal{C}$ phủ $X \times Y$. Khi đó quy nạp cho @thm:tcpt-finite-product.

Quy nạp không đi tới được một tích vô hạn. Nó cho mỗi tích hữu hạn $X_1 \times \dots \times X_n$, nhưng một tích vô hạn không phải là bước cuối của một chuỗi các tích hữu hạn. Ta có thể viết $[0, 1]^{\mathbb{N}}$ thành $[0, 1] \times Y$, với $Y$ là tích của các tọa độ $n \ge 1$. Khi đó bổ đề ống cần $Y$ compact, và $Y$ lại là một tích của vô hạn đoạn, nên lập luận đi thành một vòng tròn (@fig:tych-tube).

::: figure fig:tych-tube {fig=g1-tych-tube width=1.0}
(a) Bổ đề ống trong $X \times Y$ với $Y$ compact: một tập mở chứa lát cắt $\{ x \} \times Y$ thì chứa một ống $W \times Y$. (b) Khối lập phương $[0, 1]^{\mathbb{N}}$ viết thành $[0, 1] \times Y$, với $Y$ là tích của các tọa độ còn lại. Bổ đề ống cần $Y$ compact, và $Y$ là một khối lập phương cùng loại.
:::

Chứng minh của Mục 2 dùng siêu lọc thay vào đó. Nó xử lý mọi tọa độ cùng lúc, nên kích thước của $I$ không đóng vai trò gì.

## Tôpô hộp

Tôpô hộp của @def:spq-box có nhiều tập mở hơn tôpô tích. Với nhiều tập mở hơn thì có nhiều phủ mở hơn, và tính compact có thể mất.

::: proposition prop:tych-box (Tôpô hộp quá mịn)
Với tôpô hộp, tích $\{ 0, 1 \}^{\mathbb{N}}$ của các bản sao của không gian rời rạc $\{ 0, 1 \}$ là rời rạc, và $[0, 1]^{\mathbb{N}}$ không compact.
:::

::: proof
Với $x \in \{ 0, 1 \}^{\mathbb{N}}$, hộp $\prod_n \{ x_n \}$ là mở và bằng $\{ x \}$. Vậy mỗi điểm là mở, và không gian là rời rạc. Nó vô hạn, nên phủ bởi các điểm của nó không có phủ con hữu hạn nào. Một tích của các tập đóng là đóng trong tôpô hộp, vì phần bù của nó là một hợp của các hộp. Vậy $\{ 0, 1 \}^{\mathbb{N}}$ là một không gian con đóng của $[0, 1]^{\mathbb{N}}$ với tôpô hộp, và không gian con này có tôpô hộp của $\{ 0, 1 \}^{\mathbb{N}}$. Nếu $[0, 1]^{\mathbb{N}}$ compact thì không gian con đóng này sẽ compact theo @thm:tcpt-closed-subset. Nó không compact, nên $[0, 1]^{\mathbb{N}}$ không compact.
:::

Vậy tôpô tích là lựa chọn đúng theo hai nghĩa. Nó làm cho các ánh xạ vào một tích liên tục khi các tọa độ của chúng liên tục (@thm:spq-product-universal), và nó làm cho các tích của các không gian compact là compact. Trong một tích của hữu hạn không gian, hai tôpô này trùng nhau.

::: check chk:tych-statement
1. Tập $\prod_n (0, 1)$ có mở trong $[0, 1]^{\mathbb{N}}$ với tôpô tích không? Với tôpô hộp thì sao?
2. Tại sao quy nạp theo $n$ không chứng minh được rằng $[0, 1]^{\mathbb{N}}$ compact?
3. Không gian $\{ 0, 1 \}^{\mathbb{N}}$ với tôpô tích có rời rạc không?
:::
