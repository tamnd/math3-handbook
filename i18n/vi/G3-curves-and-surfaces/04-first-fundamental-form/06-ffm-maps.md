---
title: "Bản đồ Trái Đất"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/06-ffm-maps.md
source_hash: "241a82f6"
translator: agent
reviewed_by: ""
---

Một ánh xạ từ một mảnh của một mặt lên một mặt khác được đo tại mỗi điểm bằng vi phân của nó, một ánh xạ tuyến tính giữa hai mặt phẳng tiếp xúc. Đại số tuyến tính mô tả một ánh xạ như vậy bằng hai số, các giá trị kỳ dị của nó. Chúng cho thấy ngay ánh xạ có giữ nguyên góc, diện tích hay độ dài hay không, và nó sai lệch bao nhiêu.

## Độ biến dạng tại một điểm

Cho $\boldsymbol{\varphi} \colon V \to \bar S$ là một vi phôi địa phương và $\mathbf{p} \in V$. Trong các cơ sở trực chuẩn của $T_{\mathbf{p}}S$ và $T_{\boldsymbol{\varphi}(\mathbf{p})}\bar S$, vi phân $d\boldsymbol{\varphi}_{\mathbf{p}}$ có một ma trận $2 \times 2$ khả nghịch $A$. Các cơ sở trực chuẩn khác đổi $A$ thành $QAP$ với các [[orthogonal-matrix|ma trận trực giao]] $P$ và $Q$, và đổi $A^{\mathsf T}A$ thành $P^{\mathsf T}(A^{\mathsf T}A)P$, ma trận có cùng các trị riêng. Vậy [[singular-value|các giá trị kỳ dị]] $\sigma_1 \ge \sigma_2 > 0$ của $A$ (@def:singular-value) chỉ phụ thuộc vào $\boldsymbol{\varphi}$ và $\mathbf{p}$. Theo @prop:ellipse, $d\boldsymbol{\varphi}_{\mathbf{p}}$ biến đường tròn đơn vị của $T_{\mathbf{p}}S$ thành một đường elip với các bán trục $\sigma_1$ và $\sigma_2$. Đường elip này là **chỉ đồ Tissot** của $\boldsymbol{\varphi}$ tại $\mathbf{p}$.

::: proposition prop:ffm-tissot (Độ biến dạng và các giá trị kỳ dị)
Cho $\sigma_1 \ge \sigma_2$ là các giá trị kỳ dị của $d\boldsymbol{\varphi}_{\mathbf{p}}$.

1. Với mọi $\mathbf{w} \ne \mathbf{0}$ trong $T_{\mathbf{p}}S$, $\sigma_2 \le \lVert d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}) \rVert / \lVert \mathbf{w} \rVert \le \sigma_1$, và cả hai cận đều đạt được.
2. Với các bản đồ $\mathbf{x}$ và $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, các số $\sigma_1^2$ và $\sigma_2^2$ là các nghiệm của $\det(\bar M - \sigma^2 M) = 0$, và $\sigma_1 \sigma_2 = \sqrt{\bar E \bar G - \bar F^2} / \sqrt{EG - F^2}$.
3. Ánh xạ $\boldsymbol{\varphi}$ là bảo giác khi và chỉ khi $\sigma_1 = \sigma_2$ tại mọi điểm, và khi đó $\lambda = \sigma_1$. Nó bảo toàn diện tích khi và chỉ khi $\sigma_1 \sigma_2 = 1$ tại mọi điểm. Nó là một phép đẳng cự địa phương khi và chỉ khi $\sigma_1 = \sigma_2 = 1$ tại mọi điểm.
:::

::: proof
1. Trong các tọa độ trực chuẩn, $\lVert A\mathbf{c} \rVert^2 = \mathbf{c}^{\mathsf T} A^{\mathsf T}A \mathbf{c}$ nằm giữa $\sigma_2^2 \lVert \mathbf{c} \rVert^2$ và $\sigma_1^2 \lVert \mathbf{c} \rVert^2$, với dấu bằng tại các vectơ riêng của $A^{\mathsf T}A$.
2. Cho $P$ là ma trận của $\mathbf{x}_u$, $\mathbf{x}_v$ trong một cơ sở trực chuẩn của $T_{\mathbf{p}}S$, nên $M = P^{\mathsf T}P$. Một vectơ có tọa độ $\mathbf{c}$ trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$ có tọa độ trực chuẩn $P\mathbf{c}$. Theo @eq:ffm-push, $\lVert AP\mathbf{c} \rVert^2 = \mathbf{c}^{\mathsf T}\bar M\mathbf{c}$ với mọi $\mathbf{c}$, nên $P^{\mathsf T}A^{\mathsf T}AP = \bar M$. Khi đó
$$ \det(A^{\mathsf T}A - \sigma^2 I) = \det\big( P^{-\mathsf T} (\bar M - \sigma^2 M) P^{-1} \big) = \frac{\det(\bar M - \sigma^2 M)}{\det M} . $$
Tích các nghiệm của vế trái là $\det A^{\mathsf T}A = \det \bar M / \det M$, và @eq:ffm-gram cho khẳng định thứ hai.
3. Ánh xạ là bảo giác tại $\mathbf{p}$ đúng khi $A^{\mathsf T}A = \lambda^2 I$. Một ma trận đối xứng là một bội của $I$ đúng khi hai trị riêng của nó bằng nhau. Khẳng định thứ hai suy ra từ phần 2 và @eq:ffm-equiareal, và khẳng định thứ ba là trường hợp $\lambda = 1$ của khẳng định thứ nhất.
:::

Khi $F = \bar F = 0$, các ma trận $M$ và $\bar M$ là đường chéo và hai nghiệm là $\bar E / E$ và $\bar G / G$. Điều này cho các giá trị kỳ dị của bốn bản đồ của mặt cầu tại vĩ độ $\varphi$.

| bản đồ | công thức | $\sigma$ dọc theo vĩ tuyến | $\sigma$ dọc theo kinh tuyến | loại |
|---|---|---|---|---|
| plate carrée | $(\theta, \varphi)$ | $1/\cos\varphi$ | $1$ | không loại nào |
| Mercator | $(\theta, \psi(\varphi))$ | $1/\cos\varphi$ | $1/\cos\varphi$ | bảo giác |
| Archimedes, Lambert | $(\theta, \sin\varphi)$ | $1/\cos\varphi$ | $\cos\varphi$ | bảo toàn diện tích |
| chiếu nổi | @eq:rsf-stereo | $1/(1 - \sin\varphi)$ | $1/(1 - \sin\varphi)$ | bảo giác |

Bản đồ thứ ba là phép chiếu của @thm:ffm-archimedes tiếp theo là phép trải mặt trụ lên mặt phẳng, phép này giữ nguyên dạng cơ bản thứ nhất. @fig:ffm-tissot vẽ các chỉ đồ của ba bản đồ đầu tiên trên một lưới điểm, mỗi chỉ đồ được thu nhỏ theo cùng một hệ số nhỏ. Trên bản đồ Mercator, các elip là các đường tròn lớn dần về phía hai cực. Trên bản đồ Lambert, chúng là các elip có cùng diện tích và dẹt dần về phía hai cực. Bản đồ plate carrée từ bỏ cả hai tính chất, và đổi lại nó giữ nguyên độ dài của các kinh tuyến.

::: figure fig:ffm-tissot {fig=g3-ffm-tissot width=1.0}
Các chỉ đồ Tissot tại các vĩ độ $0^\circ$, $\pm 30^\circ$ và $\pm 60^\circ$ trên ba bản đồ của mặt cầu. Bên trái: bản đồ plate carrée. Ở giữa: bản đồ Mercator. Bên phải: bản đồ bảo toàn diện tích của Lambert, tức phép chiếu Archimedes được trải phẳng. Mỗi elip là ảnh của một đường tròn nhỏ cùng bán kính trên mặt cầu.
:::

## Tọa độ đẳng nhiệt

Một bản đồ là một ánh xạ từ một tập mở của mặt phẳng lên một mảnh của $S$. Nó là bảo giác khi các đường tọa độ trực giao và hai tọa độ đo như nhau.

::: definition def:ffm-isothermal (Tọa độ đẳng nhiệt)
Một tham số hóa $\mathbf{x} \colon U \to S$ có **tọa độ đẳng nhiệt** nếu $E = G$ và $F = 0$ trên $U$.
:::

::: lean def:ffm-isothermal
:::

Theo @thm:ffm-conformal-criterion, với bản đồ $(u, v, 0)$ của mặt phẳng, các tọa độ của $\mathbf{x}$ là đẳng nhiệt đúng khi $\mathbf{x}^{-1}$ là một ánh xạ bảo giác từ $\mathbf{x}(U)$ lên $U$. Bản đồ chiếu nổi, mặt dây xích và mặt đinh ốc của @ex:ffm-catenoid có tọa độ đẳng nhiệt. Trên mặt cầu, các tọa độ Mercator $(\theta, \psi)$ với $\varphi = 2\arctan e^{\psi} - \pi/2$ là đẳng nhiệt, với $E = G = \cos^2\varphi$. Kinh độ và vĩ độ thì không.

::: theorem thm:ffm-isothermal-existence (Sự tồn tại của tọa độ đẳng nhiệt)
Mỗi điểm của một mặt chính quy nằm trong ảnh của một tham số hóa có tọa độ đẳng nhiệt.
:::

Ta không chứng minh định lý này trong trường hợp tổng quát. Nó đòi hỏi giải một phương trình đạo hàm riêng, phương trình Beltrami, và chứng minh dùng giải tích vượt ra ngoài cuốn sách này. Chương 11 chứng minh nó cho các mặt cực tiểu, nơi nghiệm là tường minh. Năm 1822, Gauss đã tìm ra tọa độ đẳng nhiệt cho các mặt giải tích bằng số phức (@exr:ffm-gauss1825).

Định lý này có một hệ quả cho các ánh xạ. Cho $\mathbf{p} \in S$ và $\bar{\mathbf{p}} \in \bar S$, với các bản đồ đẳng nhiệt $\mathbf{x}$ và $\bar{\mathbf{x}}$ trên cùng một đĩa. Khi đó $\bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ là bảo giác, theo @thm:ffm-conformal-criterion với $\mu^2 = \bar E / E$. Vậy hai mặt chính quy bất kỳ đều bảo giác địa phương với nhau. Với độ dài thì tình hình ngược lại: Chương 7 tìm ra một số, độ cong Gauss, mà một phép đẳng cự địa phương phải giữ nguyên.

::: check chk:ffm-maps
1. Ánh xạ $(u, v) \mapsto (2u, v)$ của mặt phẳng có các giá trị kỳ dị nào? Vẽ chỉ đồ Tissot của nó.
2. Tìm các giá trị kỳ dị của bản đồ plate carrée tại vĩ độ $60^\circ$, và hệ số mà nó nhân diện tích tại đó.
:::
