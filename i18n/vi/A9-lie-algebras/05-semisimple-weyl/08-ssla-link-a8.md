---
title: "Liên kết: các nhóm hữu hạn"
source: content/A9-lie-algebras/05-semisimple-weyl/08-ssla-link-a8.md
source_hash: "7b467648"
translator: agent
reviewed_by: ""
---

Mục này nối chương với A8, Lý thuyết biểu diễn của nhóm hữu hạn. Không có gì về sau trong tập này phụ thuộc vào nó. Một biểu diễn của một nhóm $G$ trên $V$ là một đồng cấu từ $G$ đến $\operatorname{GL}(V)$.

## Lấy trung bình trên một nhóm hữu hạn {#sec:ssla-link-a8-finite link=A8}

Định lý Maschke trong A8 có cùng dạng với @thm:ssla-weyl. Cho $G$ là một nhóm hữu hạn và cho $V$ là một biểu diễn hữu hạn chiều của $G$ trên $\mathbb{C}$. Khi đó mọi không gian con bất biến $W$ có một phần bù bất biến. Chứng minh bắt đầu với một phép chiếu tuyến tính $\pi$ bất kỳ của $V$ lên $W$, và nó lấy trung bình
$$ \bar\pi = \frac{1}{\lvert G \rvert} \sum_{g \in G} g\pi g^{-1} . $$ {#eq:ssla-average}
Mỗi $g\pi g^{-1}$ đưa $V$ vào $W$ và là ánh xạ đồng nhất trên $W$, nên $\bar\pi$ cũng là một phép chiếu lên $W$. Với $u \in G$, các phần tử $ug$ chạy qua $G$ cùng với $g$, nên $u\bar\pi u^{-1} = \bar\pi$. Vậy $\ker \bar\pi$ là một phần bù bất biến. Đây là bước $V = W \oplus \ker \psi$ của @thm:ssla-weyl, nhưng phép chiếu bất biến đến từ một tổng trên nhóm (@fig:ssla-averaging).

::: figure fig:ssla-averaging {fig=a9-ssla-averaging width=0.95}
Hai con đường đến một phần bù bất biến của $W$. Bên trái, một nhóm tác động, và trung bình của các phép chiếu $g\pi g^{-1}$ là một phép chiếu bất biến. Bên phải, một đại số Lie nửa đơn tác động, và bổ đề dựng trên phần tử Casimir cho một $\psi$ bất biến trong $\mathcal{V}$.
:::

## Lấy trung bình trên một nhóm compact {#sec:ssla-link-a8-compact link=A8}

Một đại số Lie không có nhóm hữu hạn nào để lấy trung bình. Chứng minh năm 1925 của Weyl dùng một nhóm compact thay vào đó [@weyl1925]. Ta mô tả nó cho $\mathfrak{sl}_2$ và phát biểu các sự kiện mà không chứng minh. Chúng có trong [@hall2015].

Nhóm $\operatorname{SU}(2)$ gồm các ma trận $\begin{bmatrix} a & -\bar b \\ b & \bar a \end{bmatrix}$ với $\lvert a \rvert^2 + \lvert b \rvert^2 = 1$. Vậy nó là một mặt cầu có số chiều $3$, một tập compact, và trung bình của một hàm liên tục trên nó được xác định bởi một tích phân bất biến. Công thức @eq:ssla-average, với tích phân này thay cho tổng, cho một phần bù bất biến với mỗi biểu diễn liên tục của $\operatorname{SU}(2)$.

Làm sao đi từ nhóm đến đại số Lie? Đại số Lie của $\operatorname{SU}(2)$ là đại số thực $\mathfrak{su}_2$ gồm các ma trận phản Hermite có vết $0$. Mọi ma trận của $\mathfrak{sl}_2(\mathbb{C})$ là $x + iy$ với $x, y \in \mathfrak{su}_2$ duy nhất, tức là
$$ \mathfrak{sl}_2(\mathbb{C}) = \mathfrak{su}_2 \oplus i\,\mathfrak{su}_2 . $$ {#eq:ssla-su2}
Trên một môđun phức $V$, một không gian con phức bất biến dưới $\mathfrak{sl}_2(\mathbb{C})$ khi và chỉ khi nó bất biến dưới $\mathfrak{su}_2$. Vì $\operatorname{SU}(2)$ đơn liên, mọi môđun hữu hạn chiều của $\mathfrak{su}_2$ đến từ một biểu diễn của nhóm này, với cùng các không gian con bất biến. Vậy định lý cho nhóm compact cho định lý cho $\mathfrak{sl}_2(\mathbb{C})$.

Cách đi từ $\mathfrak{sl}_2(\mathbb{C})$ đến một nhóm compact này là thủ thuật unita của Weyl. Nó dùng được cho mọi đại số nửa đơn trên $\mathbb{C}$, vì mỗi đại số có một dạng thực như $\mathfrak{su}_2$ thuộc về một nhóm compact. Chứng minh của sự kiện đó cần lý thuyết cấu trúc của các chương sau.

## Hai chứng minh đặt cạnh nhau {#sec:ssla-link-a8-compare link=A8}

| | nhóm hữu hạn hoặc nhóm compact | đại số Lie nửa đơn |
| --- | --- | --- |
| toán tử bất biến | trung bình của $g\pi g^{-1}$ | phần tử Casimir $\sum_i x_iy_i$ |
| vì sao nó bất biến | $ug$ chạy qua $G$ cùng với $g$ | dạng $\beta_V$ bất biến |
| cái gì không được bằng $0$ | $\lvert G \rvert$ trong trường | $\dim L$ trong trường |
| nơi nó có thể sai | đặc số $p$ chia hết $\lvert G \rvert$ | đặc số $p$ |

Chứng minh đại số chỉ cần các vết và các phương trình tuyến tính. Trong @exr:ssla-weyl-su2 bạn thực hiện việc lấy trung bình cho $\mathfrak{sl}_2$.

::: check chk:ssla-link-a8
1. Cho nhóm hai phần tử tác động lên $\mathbb{C}^2$ bằng cách đổi chỗ $e_1$ và $e_2$. Lấy trung bình phép chiếu lên $W = \mathbb{C}(e_1 + e_2)$ có hạt nhân $\mathbb{C}e_2$.
2. Viết $e$ thành $x + iy$ với $x, y \in \mathfrak{su}_2$.
3. @eq:ssla-average hỏng ở đâu với một nhóm $p$ phần tử trong đặc số $p$?
:::
