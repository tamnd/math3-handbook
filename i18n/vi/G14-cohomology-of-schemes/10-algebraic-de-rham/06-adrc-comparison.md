---
title: "So sánh với tôpô"
source: content/G14-cohomology-of-schemes/10-algebraic-de-rham/06-adrc-comparison.md
source_hash: "7419d4cb"
translator: agent
reviewed_by: ""
---

## Hai định lý mà ta phát biểu

Cho $X$ trơn trên $\mathbb{C}$, và như mọi khi, tách và có kiểu hữu hạn. Các điểm phức của nó tạo thành một đa tạp phức $X^{\mathrm{an}}$ với tôpô thông thường. Một dạng đại số cũng là một dạng chỉnh hình. Vậy với một bó mạch lạc $\mathcal{F}$ trên $X$, có một bó giải tích mạch lạc $\mathcal{F}^{\mathrm{an}}$ trên $X^{\mathrm{an}}$, và có các ánh xạ tự nhiên
$$ H^q(X, \mathcal{F}) \to H^q(X^{\mathrm{an}}, \mathcal{F}^{\mathrm{an}}) . $$ {#eq:adrc-analytic}
Với $\mathcal{F} = \Omega^p_X$, bó $\mathcal{F}^{\mathrm{an}}$ là bó $\Omega^p_{X^{\mathrm{an}}}$ các dạng chỉnh hình.

::: theorem thm:adrc-gaga (Định lý so sánh của Serre) {lean="none: Mathlib không có không gian giải tích của một lược đồ trên các số phức"}
Cho $X$ là một lược đồ xạ ảnh trơn trên $\mathbb{C}$ và $\mathcal{F}$ là một bó mạch lạc trên $X$. Khi đó các ánh xạ @eq:adrc-analytic là đẳng cấu với mọi $q \geq 0$.
:::

Định lý này được phát biểu không kèm chứng minh ở đây. Serre đã chứng minh nó cho mọi đa tạp xạ ảnh trên $\mathbb{C}$ [@serre1956, Mục 12, Théorème 1]. Với $X = \mathbb{A}^1$, nó sai: hàm $e^z$ chỉnh hình và không phải là một đa thức.

::: theorem thm:adrc-grothendieck (Định lý so sánh của Grothendieck) {lean="none: Mathlib không có không gian giải tích của một lược đồ trên các số phức"}
Cho $X$ là một lược đồ trơn trên $\mathbb{C}$. Có các đẳng cấu tự nhiên
$$ H^n_{\mathrm{dR}}(X/\mathbb{C}) \cong H^n(X^{\mathrm{an}}, \mathbb{C}) \qquad \text{với mọi } n \geq 0 . $$ {#eq:adrc-grothendieck}
:::

Vế phải là đối đồng điều kỳ dị của G5. Định lý này cũng được phát biểu không kèm chứng minh ở đây. Nó là Định lý 1' trong bài báo của Grothendieck [@grothendieck1966a, tr. 96]. Chứng minh ở đó dùng phép giải kỳ dị của Hironaka. Với $X$ afin, định lý nói rằng các dạng đại số đóng modulo các dạng khớp cho ta toàn bộ đối đồng điều của đa tạp.

Theo @ex:adrc-surfaces, một mặt trơn bậc bốn trên $\mathbb{C}$ có số Betti thứ hai là $22$.

## Trường hợp xạ ảnh

Với $X$ xạ ảnh, ta có thể suy ra định lý thứ hai từ định lý thứ nhất, như Grothendieck nhận xét trên cùng trang đó. Ta cần một kết quả từ giải tích, là *bổ đề Poincaré chỉnh hình*. Dãy
$$ 0 \to \mathbb{C} \to \mathcal{O}_{X^{\mathrm{an}}} \xrightarrow{\ d\ } \Omega^1_{X^{\mathrm{an}}} \xrightarrow{\ d\ } \Omega^2_{X^{\mathrm{an}}} \to \cdots $$ {#eq:adrc-poincare-lemma}
gồm các bó trên $X^{\mathrm{an}}$ là khớp. Bổ đề này được chứng minh giống như @prop:adrc-homotopy. Ở gần một điểm, một dạng chỉnh hình được cho bởi các chuỗi lũy thừa hội tụ, và ta lấy tích phân lần lượt theo từng biến bằng @eq:adrc-homotopy. Các chuỗi mới lại hội tụ [@hartshorne1975, Chương II, Mệnh đề 7.1 và nhận xét sau đó].

*Cách suy ra.* Cho $X$ trơn và xạ ảnh trên $\mathbb{C}$.

- Theo @eq:adrc-poincare-lemma, ánh xạ từ $\mathbb{C}$ đến phức $\Omega^\bullet_{X^{\mathrm{an}}}$ là một tựa đẳng cấu. Vậy $H^n(X^{\mathrm{an}}, \mathbb{C}) \cong H^n(X^{\mathrm{an}}, \Omega^\bullet_{X^{\mathrm{an}}})$.
- Các ánh xạ từ các dạng đại số đến các dạng chỉnh hình giao hoán với $d$. Vậy chúng cho ta các ánh xạ $H^n(X, \Omega^{\geq p}_X) \to H^n(X^{\mathrm{an}}, \Omega^{\geq p}_{X^{\mathrm{an}}})$ với mọi $p$, và các ánh xạ giữa các dãy khớp dài của @eq:adrc-truncation.
- Trên các số hạng thứ ba, đây là các ánh xạ $H^{n-p}(X, \Omega^p_X) \to H^{n-p}(X^{\mathrm{an}}, \Omega^p_{X^{\mathrm{an}}})$. Chúng là đẳng cấu theo @thm:adrc-gaga, mà ta dùng cho từng bó $\Omega^p_X$ một. Bản thân phức này không phải là một phức các bó mạch lạc với các ánh xạ $\mathcal{O}_X$-tuyến tính, nên không áp dụng ngay được định lý cho nó.
- Bằng quy nạp giảm theo $p$ và bổ đề năm (@thm:chcx-five), mọi ánh xạ đối với $\Omega^{\geq p}_X$ đều là đẳng cấu. Với $p = 0$, đây là @eq:adrc-grothendieck.

Lập luận này không nói gì về các $X$ mở. Ở đó, các nhóm $H^q(X, \Omega^p_X)$ và các nhóm giải tích tương ứng có thể khác nhau, thế nhưng đối đồng điều toàn phần vẫn trùng nhau.

## Các chu kỳ

::: example ex:adrc-period (Mặt phẳng thủng)
Cho $X = \mathbb{G}_m$ trên $\mathbb{C}$, nên $X^{\mathrm{an}} = \mathbb{C}^\times$. Một lớp trong $H^1(\mathbb{C}^\times, \mathbb{C})$ được xác định bởi giá trị của nó trên một vòng $\gamma$ quanh $0$. Theo @eq:adrc-line, vế trái của @eq:adrc-grothendieck có cơ sở $\bigl[\frac{dz}{z}\bigr]$, và
$$ \oint_\gamma \frac{dz}{z} = 2\pi i \neq 0 . $$ {#eq:adrc-period}
Vậy ở đây ta thấy trực tiếp đẳng cấu này.
:::

Lược đồ $\mathbb{G}_m$ được xác định trên $\mathbb{Q}$. Khi đó $H^1_{\mathrm{dR}}(\mathbb{G}_m/\mathbb{Q})$ cho ta một đường thẳng hữu tỉ $\mathbb{Q} \cdot \bigl[\frac{dz}{z}\bigr]$ trong $H^1(\mathbb{C}^\times, \mathbb{C})$. Đối đồng điều $H^1(\mathbb{C}^\times, \mathbb{Q})$ là một đường thẳng hữu tỉ khác. Hai đường thẳng này sai khác nhau một nhân tử $2\pi i$. Nói chung, với $X$ trên $\mathbb{Q}$, các tích phân của các lớp đại số trên các chu trình là *các chu kỳ* của $X$. Một đường cong eliptic có bốn chu kỳ, hai của $dx/y$ và hai của $x\,dx/y$. @exr:adrc-periods chỉ ra hệ thức giữa bốn số này.

::: check chk:adrc-comparison

1. Từ các kết quả của chương này, tìm các số Betti của $\mathbb{C}$ bỏ đi $r$ điểm và của một đường cong xạ ảnh trơn giống $g$ trên $\mathbb{C}$.
2. Vì sao cách suy ra cho $X$ xạ ảnh không dùng được với $X = \mathbb{G}_m$?
:::
