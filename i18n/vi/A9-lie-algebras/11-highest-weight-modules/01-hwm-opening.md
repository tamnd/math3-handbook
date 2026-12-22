---
title: "Các hình vẽ của môđun"
source: content/A9-lie-algebras/11-highest-weight-modules/01-hwm-opening.md
source_hash: "22532c4b"
translator: agent
reviewed_by: ""
---

Cho $\mathfrak{g} = \mathfrak{sl}_3$. Một trọng là một hàm tuyến tính trên $H$, và $\dim H = 2$. Vậy ta có thể vẽ các trọng của một môđun như các điểm của một mặt phẳng. Ba hàm $\varepsilon_1, \varepsilon_2, \varepsilon_3$ có tổng bằng $0$ trên $H$. Ta vẽ chúng với độ dài bằng nhau và các góc $120$ độ, như trong @ex:rtsp-hexagon.

## Hai tam giác

Trên $\mathbb{C}^3$ vectơ $e_i$ có trọng $\varepsilon_i$, vì $he_i = h_ie_i$ với $h = \operatorname{diag}(h_1, h_2, h_3)$. Các trọng là các đỉnh của một tam giác, ở bên trái trong @fig:hwm-opening.

Môđun đối ngẫu có tác động $(xf)(v) = -f(xv)$ (@prop:lalg-new-modules). Cho $e_1^*, e_2^*, e_3^*$ là cơ sở đối ngẫu. Khi đó $he_i^* = -h_ie_i^*$, và các trọng là $-\varepsilon_1, -\varepsilon_2, -\varepsilon_3$. Chúng là các đỉnh của tam giác ngược lại. Các môđun đẳng cấu có cùng các trọng, nên hai môđun này không đẳng cấu.

Một vectơ nghiệm dời các điểm. Nếu $v$ có trọng $\mu$, thì $E_{ij}v$ bằng $0$ hoặc có trọng $\mu + \varepsilon_i - \varepsilon_j$. Vậy các bước giữa các điểm là các nghiệm.

## Một hình lục giác có tâm

Môđun phụ hợp có sáu nghiệm làm trọng, với bội $1$. Trọng thứ bảy là $0$, và không gian trọng của nó là $H$, có số chiều $2$ (@fig:hwm-adjoint-sl3).

::: figure fig:hwm-adjoint-sl3 {fig=a9-hwm-adjoint-sl3 width=0.8}
Các trọng của môđun phụ hợp của $\mathfrak{sl}_3$. Mỗi đỉnh của hình lục giác có bội $1$, và tâm có bội $2$. Các mũi tên trừ đi các nghiệm đơn $\alpha_1$ và $\alpha_2$, trước hết từ trọng cao nhất $\alpha_1 + \alpha_2$.
:::

## Sáu điểm trên một tam giác

[[symmetric-power|Lũy thừa đối xứng]] bậc hai $S^2\mathbb{C}^3$ có cơ sở gồm sáu tích $e_ie_j$ với $i \leq j$ (@thm:wedge-symmetric-basis). Một phần tử $x$ tác động bởi $x(vw) = (xv)w + v(xw)$. Vậy $e_ie_j$ có trọng $\varepsilon_i + \varepsilon_j$. Đó là ba điểm $2\varepsilon_i$ và ba điểm
$$ \varepsilon_1 + \varepsilon_2 = -\varepsilon_3, \qquad \varepsilon_1 + \varepsilon_3 = -\varepsilon_2, \qquad \varepsilon_2 + \varepsilon_3 = -\varepsilon_1 . $$
Ba điểm đầu là các đỉnh của một tam giác lớn gấp đôi tam giác của $\mathbb{C}^3$. Các điểm còn lại là trung điểm các cạnh của nó (@fig:hwm-sym2). Cả sáu bội đều là $1$.

::: figure fig:hwm-sym2 {fig=a9-hwm-sym2 width=0.7}
Sáu trọng của $S^2\mathbb{C}^3$, mỗi trọng kèm vectơ cơ sở của nó. Chúng là các đỉnh và các trung điểm của các cạnh của một tam giác. Ba trung điểm cũng là các trọng của đối ngẫu của $\mathbb{C}^3$.
:::

## Một đỉnh trong mỗi hình

Trong mỗi hình hãy tìm một vectơ trọng mà $E_{12}$, $E_{23}$ và $E_{13}$ triệt tiêu.

| môđun | số chiều | vectơ | trọng |
|---|---|---|---|
| $\mathbb{C}^3$ | $3$ | $e_1$ | $\varepsilon_1$ |
| $(\mathbb{C}^3)^*$ | $3$ | $e_3^*$ | $-\varepsilon_3$ |
| phụ hợp | $8$ | $E_{13}$ | $\varepsilon_1 - \varepsilon_3$ |
| $S^2\mathbb{C}^3$ | $6$ | $e_1^2$ | $2\varepsilon_1$ |

Với hàng thứ hai, $(E_{ij}e_3^*)(v) = -e_3^*(E_{ij}v)$, và $E_{ij}v$ có tọa độ thứ ba chỉ khi $i = 3$. Trong mỗi môđun vectơ này là duy nhất sai khác một thừa số. Mọi trọng khác có được từ trọng của nó bằng cách trừ đi $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2 - \varepsilon_3$ một số lần. Với $\mathbb{C}^3$ chúng là $\varepsilon_1$, $\varepsilon_1 - \alpha_1$ và $\varepsilon_1 - \alpha_1 - \alpha_2$.

Một tổng trực tiếp đặt hai hình chồng lên nhau, nên ta hỏi về các môđun bất khả quy. Theo định lý Weyl (@thm:ssla-weyl) chúng là những viên gạch xây nên mọi môđun hữu hạn chiều. Bảng gợi ra hai câu hỏi.

- Điều gì cố định một hình? Trọng ở cột cuối có xác định môđun bất khả quy, cùng với mọi trọng và mọi bội của nó, hay không?
- Những hình nào xuất hiện? Những $\lambda \in H^*$ nào có thể đứng ở cột cuối?

Với $\mathfrak{sl}_2$ Chương 2 đã cho các câu trả lời. Trọng ở cột cuối là một số nguyên $m \geq 0$, mỗi $m$ đều xuất hiện, và $m$ xác định môđun $V(m)$. Nếu ta cho phép các môđun vô hạn chiều, thì mọi $\lambda \in H^*$ đều xuất hiện.

::: check chk:hwm-opening
1. Tìm các trọng của tích tensor $\mathbb{C}^3 \otimes (\mathbb{C}^3)^*$ cùng các bội của chúng. So sánh chúng với môđun phụ hợp.
2. Tìm các trọng của $S^3\mathbb{C}^3$ và vẽ chúng. $E_{12}$, $E_{23}$ và $E_{13}$ triệt tiêu vectơ nào?
3. Chứng tỏ rằng mọi vectơ của $S^2\mathbb{C}^3$ mà $E_{12}$ và $E_{23}$ triệt tiêu là một bội của $e_1^2$.
:::
