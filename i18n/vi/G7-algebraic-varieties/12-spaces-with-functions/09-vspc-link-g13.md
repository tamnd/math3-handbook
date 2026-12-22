---
title: "Liên kết: các lược đồ thêm vào điều gì"
source: content/G7-algebraic-varieties/12-spaces-with-functions/09-vspc-link-g13.md
source_hash: "cfc50a05"
translator: agent
reviewed_by: ""
---

Mục này dành cho những bạn đọc sẽ học tiếp G13 Lược đồ. Nó không có chứng minh nào, và không có gì khác trong cuốn sách này phụ thuộc vào nó.

## Ba điều mà một đa tạp không thấy {#sec:vspc-g13-link}

Quy tắc cho mỗi tập mở $U$ vành $\mathcal{O}_X(U)$, cùng với các điều kiện về thu hẹp và về các mảnh địa phương, là một *bó* các hàm trên $X$. F6 Lý thuyết phạm trù định nghĩa các bó một cách tổng quát, và các phần tử của chúng không nhất thiết là các hàm. Một *lược đồ*, đối tượng của G13, là một không gian với một bó các vành được dán từ các mảnh afin. Các mảnh là các phổ $\operatorname{Spec} A$ của các vành, với tôpô mà ta biết từ A7 (@def:prsp-spectrum). Có ba khác biệt so với một đa tạp.

*Nhiều điểm hơn.* Các điểm của $\operatorname{Spec} A$ là tất cả các iđêan nguyên tố của $A$. Các điểm của một đa tạp là các iđêan tối đại (@prop:avar-closed-points). Khi đó một đường cong trong một mặt cũng là một điểm của mặt đó, và một đa tạp bất khả quy có một điểm mà bao đóng là cả đa tạp.

*Nhiều hàm hơn.* Vành $A$ có thể có các phần tử lũy linh. Cho $\operatorname{char} k \ne 2$, và lấy ánh xạ $\varphi : \mathbb{A}^1 \to \mathbb{A}^1$, $x \mapsto x^2$. Thớ của nó trên $a$ có phương trình $x^2 = a$, và vành tự nhiên cho thớ này là $k[x]/(x^2 - a)$, có số chiều $2$ trên $k$. Với $a \ne 0$ đây là vành $k \times k$ của hai điểm. Với $a = 0$ nó là $k[x]/(x^2)$. Xem như một đa tạp, thớ trên $0$ là một điểm với vành $k$, và số $2$ bị mất. Xem như một lược đồ, nó là một điểm với vành $k[x]/(x^2)$, một điểm có bội $2$ (@fig:vspc-scheme). Hàm $x$ trên nó có giá trị $0$ tại điểm duy nhất, nhưng nó khác $0$. Vậy một hàm không còn được xác định bởi các giá trị của nó.

*Nhiều vành cơ sở hơn.* Mọi vành giao hoán đều có thể thay cho $k[X]$. Không gian $\operatorname{Spec} \mathbb{Z}$ có một điểm cho mỗi số nguyên tố và một điểm cho iđêan $0$, và một số $n$ là một hàm trên nó, với giá trị $n \bmod p$ tại $p$. Phương trình $y^2 = x^3 - x$ cho một không gian trên $\operatorname{Spec} \mathbb{Z}$, mà các phần trên các điểm $p$ là các đường cong modulo $p$.

::: figure fig:vspc-scheme {fig=g7-vspc-scheme width=0.95}
Đường parabol $a = x^2$ và các thớ của nó. Trên $a \ne 0$ có hai điểm. Trên $a = 0$, một đa tạp thấy một điểm với vành $k$, và một lược đồ thấy một điểm với vành $k[x]/(x^2)$ có số chiều $2$. Mũi tên biểu thị hàm $x$ với $x^2 = 0$.
:::

Phương pháp vẫn như cũ. Một lược đồ được dán như trong @thm:vspc-gluing, một ánh xạ vào một lược đồ afin là một đồng cấu vành như trong @prop:vspc-to-affine, và các lược đồ tách có một đường chéo đóng.
